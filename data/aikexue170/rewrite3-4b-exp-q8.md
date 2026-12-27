# aikexue170/rewrite3-4b-exp-q8

## Resumen

rewrite3-4b-exp-q8 es una cuantizacion GGUF Q8_0 del modelo rewrite3-exp-4B, un modelo de lenguaje de 4.326 millones de parametros desarrollado por el usuario aikexue170 (con backend asociado del proyecto bei-leng/rewrite) y orientado a una tarea muy concreta: reescribir texto de novelas web generado por IA para reducir el estilo "AIGC" (frases formularias, relleno explicativo, paralelismos forzados) y acercarlo a la escritura humana. El modelo parte del Qwen3.5-4B, se afina con LoRA SFT y genera una cadena de razonamiento interna antes de producir el texto reescrito.

Su relevancia practica radica en dos decisiones de diseno: el chain-of-thought se ha entrenado de forma nativa (no como prompt), con un analisis por frases basado en scores de un modelo juez de 27B, y el objetivo de la tarea del lote experimental es "acortar": el texto de salida debe quedar entre 0.4 y 1.0 veces el de entrada (mediana ~0.7). El repositorio publica el MTP head embebido en el mismo GGUF para decodificacion especulativa, y se distribuye como archivo unico de 4.6 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder de la familia Qwen3.5 con modulo MTP (multi-token prediction) para decodificacion especulativa |
| Parametros totales | 4.326.350.848 (4.326 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible oficialmente; en el ejemplo de despliegue se usa `-c 8192` |
| Tipos de cuantizacion | Q8_0 (archivo único) |
| Idiomas soportados | No disponibles explicitamente; la model card y los ejemplos estan en chino |
| Licencia | Heredada de la del Qwen3.5 base ("权重遵循 Qwen3.5 基座的许可") |
| Formato de pesos | GGUF |
| Capacidades adicionales | MTP head embebido (`block_count=33`, `nextn_predict_layers=1`), tags de conversacion y `endpoints_compatible` en el Hub |
| Tamano del repositorio | 4.6 GB |
| Temperatura / top_p recomendados | `temperature=0.9`, `top_p=0.95`, `repetition_penalty=1.05`, `max_tokens=6144` |

## Arquitectura y entrenamiento

El modelo parte del Qwen3.5-4B y se ha ajustado con LoRA SFT para una tarea muy especifica de reescritura de novelas web. Ademas, el autor anade al bloque principal un MTP head entrenado por separado (con `teacher-forced top1 sitúa 72.8%`, `accept_proxy 83.7%`) que se incrusta en los pesos, de modo que un unico archivo GGUF habilita decodificacion especulativa con `--spec-type draft-mtp`. Segun la model card, el entrenamiento incluye un CoT generado nativamente: el modelo analiza primero "que frase es mala y como de mala es" y luego produce la version reescrita.

La tuberia de datos es la parte mas distintiva: se parten de 20.000 novelas web humanas bien valoradas; se identifica una taxonomia de mas de 100 patrones de estilo AIGC; se "degradan" las buenas novelas con un modelo de terceros (deepseek v4.1 flash 1017) siguiendo cada patron; se utilizan puntuaciones por frase del modelo juez jevnovel3 27B para asignar una probabilidad de "mal escrita"; y finalmente se compone la traza de analisis (con un modelo llamado gemini 4 argon) que enlaza texto degradado, tipo de vicio estilistico, score de jevnovel y texto humano original. Esa traza mas la reescritura esperada forman la senal de entrenamiento. El autor aclara explicitamente que este lote ("exp") es la variante "de acortado": el modelo produce sistematicamente menos texto que la entrada (0.4-1.0x, mediana ~0.7).

## Capacidades

- Reescritura de texto que suaviza patrones "AIGC" (fraseologia, relleno explicativo, paralelismos, exceso de modalidad), manteniendo la idea original.
- Generacion de un analisis previo (CoT) por frases, alineado con una puntuacion `【x.xx】` por frase o `【NA】` cuando no hay score, procesado antes que el texto reescrito.
- Separacion determinista de analisis y salida mediante etiquetas think (campo `reasoning_content` en llama.cpp server; campo `content` para la reescritura).
- Generalizacion de longitud mucho mejor que rewrite2-4b: segun el autor, "varios miles de caracteres" pueden pasarse de golpe sin segmentar.
- Modo conversacional (tag `conversational`), compatible con `--jinja` para plantillas de chat.
- Decodificacion especulativa nativa via MTP head embebido.
- Integracion con el backend `bei-leng/rewrite`, que aporta localizacion del cuerpo (`locate`) y preprocesado JEVnovel, y expone una API HTTP.
- No se documentan capacidades de vision, audio, tool calling ni function calling.

## Casos de uso

- **Redaccion de novela web asistida**: el modelo se integra en el flujo de un autor que dispone de un borrador AIGC; se anaden scores `【0.00】` por frase obtenidos con `beileng/jev-novel-3-0.8b-fp8` y el modelo devuelve una version reescrita mas corta y menos "formularia". El backend `bei-leng/rewrite` gestiona la interaccion con el editor.
- **Aceleracion de revision editorial**: el campo `reasoning_content` proporciona por si solo un informe frase a frase con el motivo del cambio; la redaccion puede revisarlo antes que la version final sin coste adicional.
- **Saneado masivo de catalogos generados**: para plataformas que almacenan borradores sinteticos, un pipeline batch con `llama-server` y `--spec-type draft-mtp` procesa capitulos completos (hasta unos miles de caracteres por llamada) con `max_tokens=6144`.
- **Preprocesado para entrenamiento de modelos**: la salida de reescritura, junto con el score de JEVnovel, permite limpiar corpus generados antes de usarlos en fine-tuning.
- **API interna de reescritura**: el backend `bei-leng/rewrite` expone endpoints HTTP, por lo que puede residir detras de un editor propio sin integracion adicional.
- **Integracion con SillyTavern**: el backend soporta "one-click" SillyTavern (mencionado como "酒馆" en la model card), de modo que el modelo puede usarse como postprocesador de salidas en sesiones de roleplay o escritura asistida.
- **Sustitucion de rewrite2 en instalaciones existentes**: el repo mantiene los artefactos de `rewrite2-4b-gguf`; este `exp` permite migrar un backend ya existente cambiando el prompt de sistema.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de evaluacion (MMLU, HumanEval, GSM8K u otras) en la informacion disponible. La unica metrica de rendimiento interno que se reporta es del MTP head para decodificacion especulativa: `teacher-forced top1 = 72.8%` y `accept_proxy = 83.7%`.

## Requisitos de hardware

- El archivo GGUF Q8_0 pesa 4.6 GB; con un contexto de 8192 tokens la VRAM cargada se situa aproximadamente en 5-6 GB dependiendo del backend y del KV cache.
- Cabe en GPUs de consumo con 8 GB o mas (RTX 3060 8 GB, 4060 Ti 8 GB, 4070, 4080, 4090) siempre que se use `-ngl 99` para descargar todas las capas a la GPU.
- En consumer pequeñas (6 GB o menos), habra que reducir el contexto o descargar capas a CPU.
- Despliegue recomendado: `llama.cpp`/`llama-server` (b11946 o posterior para soportar el MTP de Qwen3.5) con `--spec-type draft-mtp --spec-draft-n-max 3 --jinja -ngl 99 -c 8192 --port 8080`.
- El MTP head esta integrado en el propio archivo, por lo que no se necesita el archivo `draft` especulativo de los modelos sin esta caracteristica.
- No se reportan latencias ni throughput concretos; el autor recomienda `max_tokens=6144` porque el CoT suele consumir entre 3000 y 4000 tokens antes de que empiece la reescritura.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Task | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| rewrite3-4b-exp-q8 | 4.326 M (Q8_0 GGUF) | No disponible (ejemplo 8192) | Reescritura estilo + CoT por frases | Heredada de Qwen3.5 | Hugging Face (este repo) |
| rewrite2-4b GGUF ([beileng/rewrite2-4b-gguf](https://huggingface.co/beileng/rewrite2-4b-gguf)) | 4B | No disponible | Reescritura sin CoT | Segun repo | Hugging Face |
| jev-novel-3-0.8b-fp8 ([beileng/jev-novel-3-0.8b-fp8](https://huggingface.co/beileng/jev-novel-3-0.8b-fp8)) | 0.8B | No disponible | Puntuar "mal escritura" por frase (no reescribe) | Segun repo | Hugging Face |
| Qwen3.5-4B base | 4B | No disponible | Uso general | Licencia Qwen3.5 | Hugging Face (base del modelo) |

La comparativa se apoya en la documentacion proporcionada; otros modelos de la misma "familia" (como rewrite3正式版) no estan disponibles en los datos compartidos.

## Limitaciones y advertencias

- **Lote experimental y congelado**: la model card avisa de que esta es la version exp, "deja de actualizarse", y que la版本正式 (`rewrite3` oficial) traera mejoras apreciables. No es recomendable para nuevos desarrollos en produccion.
- **El output siempre es mas corto**: el objetivo del lote es reducir el texto a 0.4-1.0x (mediana 0.7). Si se necesita mantener longitud, esta variante no lo consigue. Esto es intencionado, no un fallo de truncado.
- **Depende de los scores externos**: sin `【x.xx】` por frase, el modelo pasa a usar `【NA】` en todas y se muestra menos agresivo; la calidad depende significativamente del juez JEVnovel (0.8B suficiente, pero el score no es opcional).
- **Prompt de sistema obligatorio**: el backend requiere introducir el prompt de sistema especifico del modelo, que ha cambiado entre versiones (rewrite2, rewrite3-exp, rewrite3 oficial). Una configuracion incorrecta degrada el resultado.
- **Idiomas**: no hay declaracion explicita de idiomas soportados; la documentacion esta integramente en chino y los datos de entrenamiento son novelas web chinas, por lo que el rendimiento en castellano no esta verificado.
- **Riesgo de alucinacion**: al reescribir, el modelo puede introducir cambios de matiz o inventar detalles al tratar de "mejorar" la prosa; conviene revisar la reescritura con la traza de analisis como comprobacion.
- **Sesgos de licencia**: la licencia hereda la del Qwen3.5 base y no aparece detallada en el repo; hay que verificar el texto de la licencia de Qwen3.5 antes de uso comercial.
- **Confusion con etiquetas think**: la salida del modelo debe separarse explicitamente en analisis y reescritura; el campo `reasoning_content` solo lo proporciona `llama.cpp server` con `--jinja`. En integraciones propias hay que trocear la salida por la etiqueta de cierre think.

## Enlaces

- Hugging Face: https://huggingface.co/aikexue170/rewrite3-4b-exp-q8
- Backend asociado (GitHub): https://github.com/bei-leng/rewrite
- Modelo juez por frases: https://huggingface.co/beileng/jev-novel-3-0.8b-fp8
- Generacion anterior: https://huggingface.co/beileng/rewrite2-4b-gguf
- Base: familia Qwen3.5 (4B) — referencia indirecta en la model card, sin URL explicita.
