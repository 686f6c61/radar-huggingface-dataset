# eduardolopezamaya/duo-mac-tools-gemma-4-e4b-lora

## Resumen

Duo Mac Tools es un adaptador LoRA de tipo SFT sobre el modelo base google/gemma-4-E4B-it, desarrollado por el usuario eduardolopezamaya para la competición WhiteCircle Halo (track ft-gemma). Su función concreta es decidir, a partir del contexto de lo que el usuario está haciendo en su Mac, si alguna de las herramientas integradas de la aplicación Duo resultaría útil en ese momento, cuál sería y con qué argumentos. El adaptador devuelve un único objeto JSON con los campos `tool`, `args`, `confirm` y `confidence`, o bien `{"tool": null}` cuando no procede sugerir ninguna herramienta.

El modelo resuelve un problema de enrutamiento de herramientas (tool routing) muy acotado: seleccionar entre 8 candidatos extraídos de un catálogo de 333 herramientas, rellenar los argumentos a partir de la pantalla, los archivos y las palabras del usuario, marcar `confirm` en herramientas de riesgo y permanecer en silencio cuando no se requiere ninguna acción. Está entrenado y evaluado en inglés y castellano.

La relevancia del adaptador es doble: por un lado, demuestra que un modelo pequeño (la variante E4B de Gemma 4) puede especializarse con LoRA de forma eficaz en una tarea de decisión estructurada, mejorando la precisión base del 72,9 % al 88,2 % en el conjunto de evaluación retenido; por otro, publica datos de entrenamiento, casos de evaluación y configuraciones reproducibles, lo que facilita su auditoría y replicación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only google/gemma-4-E4B-it |
| Parametros totales | no disponible (adaptador LoRA; el modelo base E4B no publica el recuento en la informacion disponible) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (entrenado con max length 4096) |
| Tipos de cuantizacion | no disponible (entrenamiento y evaluacion en bf16; se menciona un build de 4 bits para Mac no medido) |
| Idiomas soportados | ingles, castellano |
| Licencia | CC BY 4.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre google/gemma-4-E4B-it, un transformer decoder-only multimodal de la familia Gemma 4 (con torres de visión y audio, según se deduce de la mención a la torre de audio en la configuración de entrenamiento). El LoRA tiene rango 32 y alpha 32, aplicado a las proyecciones q, k, v, o, gate, up y down del modelo de lenguaje, excluyendo explícitamente las torres de visión y audio. El entrenamiento se realizó con Halo 1.3.0 (`halo launch sft`) sobre una única GPU RTX PRO 6000 en Hugging Face Jobs, con learning rate 5e-5 coseno, 2 épocas, batch 8, longitud máxima 4096, semilla 3407 y `attn_implementation: eager` (la torre de audio de E4B rechaza sdpa, que es lo que Halo selecciona por defecto para Gemma 4). La pérdida se calcula solo sobre el último turno del asistente (completion-only loss). El checkpoint publicado corresponde al paso 1076 de la ejecución 2b.

Los datos de entrenamiento provienen del dataset eduardolopezamaya/duo-mac-tools-sft, generado exclusivamente con profesores de pesos abiertos (sin salidas de Claude). La tarea es de decisión estructurada: dado un caso con candidatos de herramientas, el modelo debe emitir un JSON con la herramienta elegida, sus argumentos, la marca de confirmación y la confianza. No se menciona RLHF ni DPO; es SFT supervisado puro.

## Capacidades

- Decisión de enrutamiento de herramientas: elige una entre 8 candidatos de un catálogo de 333 herramientas.
- Relleno de argumentos a partir del contexto de pantalla, archivos y texto del usuario.
- Marcado de confirmación (`confirm`) para herramientas consideradas de riesgo.
- Abstención: devuelve `{"tool": null}` cuando ninguna herramienta es adecuada.
- Salida estructurada en JSON con campos `tool`, `args`, `confirm` y `confidence`.
- Soporte bilingüe inglés y castellano.
- No se documentan capacidades de visión, audio, tool calling genérico ni razonamiento multi-paso más allá de la decisión única por momento.

## Casos de uso

- Asistente de escritorio contextual: integrar el adaptador en la app Duo para que, mientras el usuario trabaja en su Mac, decida si ofrecer una herramienta concreta (por ejemplo, renombrar archivos por lotes) y con qué argumentos, sin interrumpir cuando no procede.
- Automatización de acciones de riesgo controlado: usar el campo `confirm` para que las herramientas peligrosas (borrado, sobrescritura) requieran confirmación explícita del usuario antes de ejecutarse.
- Enrutamiento en pipelines de agentes locales: servir el adaptador con vLLM (`--enable-lora`) y usarlo como primer paso de decisión en un agente de escritorio que después invoca la herramienta seleccionada.
- Filtrado de sugerencias intrusivas: aprovechar la tasa de ofertas no deseadas (10 sobre 111 casos sin herramienta, frente a 36 del base) para reducir notificaciones irrelevantes en productos de asistencia proactiva.
- Soporte bilingüe en entornos hispanohablantes: el adaptador mantiene la decisión y los argumentos en castellano, lo que permite desplegarlo en mercados en español sin un modelo separado.
- Base para especialización adicional: al ser un LoRA pequeño (repo de 0,2 GB), sirve como punto de partida para afinar en catálogos de herramientas propios o dominios verticales.
- Evaluación reproducible de tool routing: los datasets de entrenamiento y evaluación publicados permiten medir y comparar variantes de adaptadores sobre la misma tarea.

## Benchmarks y rendimiento

Resultados publicados por el autor (precisión de decisión, media de 3 semillas, vLLM 0.32.0, greedy, thinking off):

| Conjunto | Base | Adaptador |
|---|---|---|
| 240 casos retenidos (escritos por Claude, solo eval) | 72,9 | 88,2 |
| Rebanada de comprobación de 76 casos (plantillas y GLM-5) | 75,0 | 89,5 |
| Casos frescos de plantilla, semilla 101 | 76,0 | 95,0 |
| Ofertas no deseadas en 111 casos sin herramienta (de 240) | 36 | 10 |
| Argumentos válidos (240) | 0,82 | 1,00 |

Comprobación general frente al base: IFEval −4,0 a −7,0 (dos tareas), MMLU-Pro 0,0, GSM8K −0,3, BFCL v3 simple y multiple +0,5.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el adaptador en sí ocupa unos 0,2 GB, pero requiere cargar el modelo base E4B completo. En bf16, un modelo de ~4 000 millones de parámetros necesita del orden de 8-10 GB de VRAM solo para pesos, más overhead de contexto.
- GPU recomendadas: RTX PRO 6000 (usada en entrenamiento), A100, H100 para servicio con vLLM; RTX 4090 viable para inferencia en bf16 o cuantizada.
- Cabe en GPU de consumo: probablemente en RTX 4090 y superiores; en GPUs de 8 GB requeriría cuantización de 4 bits, que el autor indica no haber medido.
- Despliegue: vLLM 0.32.0 con `--enable-lora --lora-modules duo=<repo>`; también PEFT estándar con transformers. No se documenta soporte en llama.cpp u Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| duo-mac-tools-gemma-4-e4b-lora | LoRA sobre E4B | no disponible (entrenado a 4096) | Tool routing especializado | CC BY 4.0 | Hugging Face |
| google/gemma-4-E4B-it (base) | E4B | no disponible | Modelo general multimodal | no disponible en la informacion | Hugging Face |
| Alternativas de tool routing de propósito general | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre otros adaptadores comparables en la misma categoría en la documentación proporcionada.

## Limitaciones y advertencias

- Habilidad muy estrecha: una decisión por momento entre 8 candidatos; no es un modelo de propósito general.
- Los 240 casos retenidos fueron escritos por Claude (solo para evaluación), lo que puede introducir sesgo de estilo en la medición.
- Las puntuaciones se obtuvieron en vLLM en bf16; el build de 4 bits para Mac no se ha medido.
- No probado para seguridad ni para contexto largo.
- Degradación en IFEval de −4,0 a −7,0 respecto al base, lo que sugiere cierta pérdida de instrucciones generales tras el ajuste.
- Riesgo de alucinación de argumentos o de herramientas fuera del catálogo si el contexto es ambiguo; el parseo del primer objeto JSON de la respuesta debe validarse en producción.
- Licencia CC BY 4.0: permite uso comercial con atribución; conviene revisar también los términos del modelo base Gemma 4.
- Solo inglés y castellano; no se documenta soporte de otros idiomas.
- El repositorio tiene 4 descargas y 0 likes en el momento de la consulta; es un artefacto de competición, no un modelo con validación comunitaria amplia.

## Enlaces

- Hugging Face: https://huggingface.co/eduardolopezamaya/duo-mac-tools-gemma-4-e4b-lora
- Writeup: https://huggingface.co/spaces/eduardolopezamaya/duo-mac-tools-halo
- Código y configuraciones: https://github.com/loama/halo/tree/ft-gemma-duo-mac-tools/competition/duo-mac-tools
- Dataset de entrenamiento: https://huggingface.co/datasets/eduardolopezamaya/duo-mac-tools-sft
- Casos de evaluación: https://huggingface.co/datasets/eduardolopezamaya/duo-mac-tools-eval
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
