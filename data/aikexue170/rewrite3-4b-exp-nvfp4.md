# aikexue170/rewrite3-4b-exp-nvfp4

## Resumen

rewrite3-exp-4B es un modelo de lenguaje de 4.000 millones de parametros especializado en la reescritura de texto narrativo generado por IA ("网文", novela web china) para eliminar patrones estilisticos tipicos de AIGC y acercar el resultado a la escritura humana. Lo desarrolla el usuario aikexue170 (repositorio asociado beileng) y esta construido sobre la base Qwen3.5-4B mediante LoRA SFT fusionado.

Su principal innovacion es un razonamiento en cadena (CoT) entrenado, no inyectado por prompt: el modelo analiza frase a frase la gravedad del estilo "de plantilla" antes de reescribir. La version exp corresponde a un lote experimental previo a la version estable de rewrite3, con un objetivo de tarea definido como "modo compresion": la salida es siempre de menor longitud que la entrada (ratio objetivo 0,4-1,0, mediana en torno a 0,7).

Este repositorio concreto contiene los pesos cuantizados con ModelOpt NVFP4 (W4A4 con calibracion AWQ), en un unico archivo safetensors de 4,2 GB, e incluye un cabezal MTP (multi-token prediction) en bf16 para decodificacion especulativa acelerada en vLLM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only basado en Qwen3.5-4B, con cabezal MTP adicional para decodificacion especulativa |
| Parametros totales | 4B (segun nombre del modelo y model card; el recuento no esta verificado) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens (configuracion recomendada en el comando de vLLM; la model card no indica el maximo nativo del base) |
| Tipos de cuantizacion | NVFP4 W4A4 (ModelOpt, calibracion AWQ); cabezal MTP en bf16 sin cuantizar |
| Idiomas soportados | no disponible (la model card esta en chino y el caso de uso es narrativa en chino; no se declara lista de idiomas) |
| Licencia | no disponible como licencia propia; la model card indica que los pesos siguen la licencia del base Qwen3.5 |
| Formato de pesos | safetensors (un unico archivo), cuantizacion 8-bit/nvfp4 segun tags del repositorio |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-4B, sobre el que se aplico LoRA SFT y posterior fusion de pesos. Se entreno por separado un cabezal MTP (multi-token prediction) para decodificacion especulativa, con metricas reportadas de teacher-forced top-1 del 72,8 % y accept_proxy del 83,7 %; este cabezal se mantiene en bf16 y viaja dentro de los pesos.

La construccion del dataset parte de 20.000 textos originales de narrativa web humana de calidad (dominios convencionales y marginales). Sobre ellos se sintetizaron degradaciones AIGC aplicando mas de 100 patrones de "estilo de plantilla" (sintaxis, ritmo, tono, imagenes, transiciones, mania explicativa) mediante el modelo deepseek v4.1 flash 1017, generando pares (bueno, degradado). Un modelo profesor jevnovel3 27B puntuo cada frase degradada con una probabilidad de "frase arruinada". Finalmente, gemini 4 argon encadeno texto degradado, tipo de patron, puntuacion jevnovel y texto bueno en una traza de analisis (CoT) que se entreno junto con la reescritura. El resultado es un modelo que aprende tanto a reconocer patrones AIGC como a usar la puntuacion jevnovel para decidir la agresividad de la reescritura. No se menciona RLHF ni DPO.

## Capacidades

- Reescritura de texto narrativo en chino con preservacion del significado original y reorganizacion del lenguaje.
- Razonamiento en cadena entrenado (etiquetas think): primero analiza frase a frase, luego produce la reescritura; la salida se separa por la etiqueta de cierre think.
- Analisis de gravedad estilistica a partir de puntuaciones jevnovel insertadas por frase en la entrada (formato 【0.04】; 【NA】 si no hay puntuacion).
- Generalizacion de longitud mejorada respecto a rewrite2-4b: admite textos de varios miles de caracteres sin trocear.
- Modo compresion: reduce la longitud del texto (ratio 0,4-1,0, mediana ~0,7) eliminando relleno y explicaciones redundantes.
- Decodificacion especulativa mediante cabezal MTP integrado.
- No se documentan capacidades de codigo, matematicas, vision, audio, tool calling ni function calling.

## Casos de uso

- Limpieza de manuscritos generados por IA en editoriales o plataformas de novela web: se pasa el capitulo con las puntuaciones jevnovel por frase y el modelo devuelve una version mas humana y mas corta, reduciendo el trabajo de edicion manual posterior.
- Integracion en el backend bei-leng/rewrite: el proyecto incluye localizacion automatica de cuerpo de texto, puntuacion jevnovel a nivel de frase y exposicion de API de reescritura, de modo que el modelo se conecta sin configuracion manual.
- Conexion con SillyTavern (酒馆) para reescritura interactiva de respuestas de rol o narrativa: el backend ya soporta el enganche directo y la reescritura en vivo desde la interfaz web.
- Servicio de API de reescritura para autores: el backend expone un puerto HTTP que permite a terceros enviar texto y recibir la reescritura, con separacion de analisis y texto final.
- Investigacion sobre deteccion y correccion de estilo AIGC: las trazas CoT del modelo sirven como corpus etiquetado de patrones de "estilo de plantilla" y su gravedad.
- Reproduccion y comparacion con la version estable de rewrite3: al ser un lote experimental congelado, sirve para evaluar mejoras entre generaciones manteniendo el mismo backend.
- Despliegue en GPU de gama media o baja: al ser NVFP4 W4A4 con MTP, es la variante mas ligera en VRAM de la familia de 4B y permite decodificacion especulativa en tarjetas modestas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica reportada es la del cabezal MTP: teacher-forced top-1 del 72,8 % y accept_proxy del 83,7 %.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 4,2 GB en disco con pesos NVFP4 W4A4; la model card lo describe como la variante de 4B con menor consumo de VRAM. No se da una cifra de VRAM en inferencia.
- GPU recomendadas: no especificadas; el comando de ejemplo usa `--gpu-memory-utilization 0.85` con `--max-model-len 32768`.
- GPU de consumo: al ser NVFP4 (formato pensado para GPUs Blackwell), el soporte en tarjetas consumer depende del backend; no se documenta compatibilidad con RTX 4090 ni con otras consumer.
- Despliegue: vLLM >= 0.28 con configuracion de decodificacion especulativa MTP (`{"method":"mtp","num_speculative_tokens":2}`). La model card menciona tambien llama.cpp server para la salida (campos `reasoning_content` y `content`), pero el formato NVFP4 se documenta para vLLM.
- Latencia y throughput: no disponibles; la model card solo indica que activar speculative decoding acelera la inferencia en tarjetas de gama baja.
- Parametros de muestreo recomendados: `temperature=0.9, top_p=0.95, repetition_penalty=1.05, max_tokens=6144` (el CoT suele consumir 3.000-4.000 tokens, por lo que un limite bajo deja la salida sin texto final).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| rewrite3-exp-4B (NVFP4) | 4B | 32.768 (recomendado) | Reescritura narrativa con CoT entrenado y compresion | Sujeta a la licencia de Qwen3.5 | Hugging Face, repo de 4,2 GB |
| rewrite2-4b | 4B | no disponible | Reescritura sin CoT, requiere trocear la entrada | no disponible | Hugging Face (beileng/rewrite2-4b-gguf) |
| rewrite3 (version estable) | no disponible | no disponible | Reescritura con CoT y mejoras sobre la exp | no disponible | Anunciada como proxima, sin publicar |
| jevnovel3 27B | 27B | no disponible | Puntuacion de frases "arruinadas" (profesor) | no disponible | Uso interno en el entrenamiento |

La model card indica que la version estable de rewrite3 ofrece mejoras claras sobre esta exp y que la exp no recibira actualizaciones.

## Limitaciones y advertencias

- Version experimental congelada: no se actualiza y la propia model card recomienda usar la version estable cuando este disponible.
- Modo compresion obligatorio: la salida es siempre mas corta que la entrada (ratio 0,4-1,0, mediana ~0,7); no puede conservar la longitud original.
- Dependencia de las puntuaciones jevnovel: sin puntuaciones por frase (todo 【NA】) el modelo juzga con menos precision y reescribe con menor agresividad.
- Requiere el system prompt especifico de esta version, distinto al de otras generaciones; reutilizar el de otra version degrada el resultado.
- El CoT consume 3.000-4.000 tokens: con `max_tokens` bajo la respuesta puede quedarse solo en el analisis.
- El modelo esta orientado a narrativa en chino; no se declara soporte multilingue ni se han publicado evaluaciones en otros idiomas.
- Riesgo de alucinacion y de cambios de significado no cuantificado: no hay benchmarks publicados.
- Licencia no declarada de forma explicita; los pesos siguen la licencia del base Qwen3.5, por lo que las condiciones de uso comercial dependen de esa licencia.
- Soporte NVFP4 limitado a backends y hardware compatibles; no se documenta su uso en GPUs consumer.
- Riesgo de sesgo derivado del dataset (20.000 obras de narrativa web china) y de los modelos sinteticos usados para generar las degradaciones y las trazas CoT.

## Enlaces

- Repositorio del modelo: https://huggingface.co/aikexue170/rewrite3-4b-exp-nvfp4
- Backend de reescritura asociado: https://github.com/bei-leng/rewrite
- Modelo de puntuacion jevnovel 0.8B: https://huggingface.co/beileng/jev-novel-3-0.8b-fp8
- Generacion anterior: https://huggingface.co/beileng/rewrite2-4b-gguf
