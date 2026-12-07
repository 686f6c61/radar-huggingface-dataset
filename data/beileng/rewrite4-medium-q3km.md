# beileng/rewrite4-medium-q3km

## Resumen

`rewrite4-medium` es un modelo de lenguaje especializado en la reescritura de texto, concretamente en la tarea de "eliminar el tono de IA" (去 AI 味) de novelas y ficción web en chino. Lo desarrolla el usuario independiente `beileng` y se construye como un ajuste fino (fine-tuning) del modelo denso `Qwen/Qwen3.8-27B`, con 27.320.697.856 parámetros totales. Su función no es la creación desde cero, sino recibir un texto generado por otro modelo de lenguaje, diagnosticarlo y reescribirlo manteniendo la trama y la personalidad de los personajes.

El modelo recibe como entrada el texto original anotado oración a oración con la probabilidad de "estilo de IA" que asigna un clasificador externo (`jevnovel3 0.8B`), emite una cadena de pensamiento de reescritura (etiquetas think) y, a continuación, el texto reescrito. La versión publicada en este repositorio es una cuantización GGUF Q3_K_M de 13,7 GB, pensada para ejecutarse en GPUs de consumo con 16 GB de VRAM y margen para contextos largos.

Es relevante por su enfoque vertical (edición literaria en chino con preservación de formato frontend, etiquetas HTML y dialectos) y por incorporar un cabezal de decodificación especulativa MTP reentrenado. No obstante, el propio autor advierte en la model card de que esta versión muestra signos de sobreajuste y produce abundantes errores gramaticales en algunos escenarios, por lo que recomienda no usarla todavía en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen3.8-27B) con cabezal MTP de decodificación especulativa |
| Parametros totales | 27.320.697.856 (27,3 B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 16384 tokens en la invocación de ejemplo; entrenamiento con `max_tokens` de 10240 |
| Tipos de cuantizacion | GGUF Q3_K_M (este repo); familia: BF16, FP8 (W8A8), NVFP4, Q8_0, IQ4_XS, Q4_K_M, Q3_K_M |
| Idiomas soportados | Chino (zh); preservación de otros idiomas y dialectos presentes en el texto de entrada |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); otras variantes en safetensors (BF16, FP8, NVFP4) |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen3.8-27B`, un transformer denso de 27,3 mil millones de parámetros, y se especializa mediante ajuste fino supervisado sobre el dataset `v15` (publicado como `beileng/rewrite-v15`). Según la model card, el entrenamiento emplea LoRA estratificado con rangos efectivos ajustados por módulo y un cabezal MTP (multi-token prediction) de decodificación especulativa destilado con KL on-policy. El objetivo es que el modelo genere una cadena de pensamiento de edición (diagnóstico de clichés, calcos de traducción, ritmo y descomposición de acciones) antes de producir el texto reescrito.

La familia `rewrite4` planifica además una variante `large` sobre un futuro Qwen4 (con tablas de búsqueda Engram), una `small` sobre un Loop Transformer denso de 9B de SenseTime y una `fast` sobre un MoE `Qwen4 35B-A3B`. No se especifican en la información disponible el número exacto de tokens de entrenamiento ni la composición detallada del dataset.

## Capacidades

- Reescritura de ficción en chino con eliminación de "tono de IA": reformula clichés, calcos y estructuras repetitivas manteniendo trama y personajes.
- Cadena de pensamiento de edición explícita (etiquetas think) con diagnóstico por párrafos antes del texto final.
- Preservación de formato frontend: mantiene barras de estado, etiquetas HTML y estructuras de marcado sin alterarlas.
- Preservación multilingüe y de dialectos presentes en el texto original.
- Especialización en contenido NSFW, según declara el autor.
- Acepta marcadores de puntuación de IA por oración (`【0.xxx】` o `【NA】` cuando no hay clasificador).
- Decodificación especulativa MTP integrada (k=2) para acelerar la generación.
- No se documentan capacidades de tool calling, function calling ni razonamiento agéntico multi-paso.

## Casos de uso

- Edición de novelas web generadas por IA: el modelo recibe el capítulo con las puntuaciones de "estilo de IA" por oración y devuelve una versión reescrita con lenguaje más natural, útil en flujos de publicación de ficción seriada.
- Limpieza de manuscritos en pipelines editoriales: integrado tras un generador de texto, actúa como etapa de post-proceso para reducir calcos y estructuras repetitivas antes de la revisión humana.
- Preservación de formato en ficción interactiva: al mantener barras de estado y etiquetas HTML, encaja en novelas visuales o juegos de texto donde el marcado no puede romperse.
- Localización de diálogos con dialectos: su capacidad de preservar idioma y variantes permite reescribir textos multilingües sin perder el registro original.
- Investigación sobre detección y mitigación de "tono de IA": sirve como banco de pruebas para estudiar cómo se percibe el estilo generado y cómo corregirlo.
- Despliegue local en estaciones de trabajo con 16 GB de VRAM: la cuantización Q3_K_M permite ejecutar el flujo completo con llama.cpp sin infraestructura en la nube.

## Benchmarks y rendimiento

La model card no incluye benchmarks estándar (MMLU, HumanEval, GSM8K). Sí presenta una ablación de parámetros de muestreo sobre 72 generaciones controladas, medida con la métrica JEV (puntuación de "tono de IA", menor es mejor) sobre un texto original con JEV 0,1662:

| Grupo de muestreo | Configuración | Tasa de truncado | JEV medio ↓ | Proporción ≥0,3 ↓ |
|---|---|---|---|---|
| Línea base antigua | t=0,90, p=0,95, rp=1,05 | 0/12 | 0,0659 | 3,3 % |
| Solo sin penalización | t=0,90, p=0,95, rp=1,00 | 3/12 | 0,0860 | 6,1 % |
| Penalización ligera | t=0,85, p=0,90, k=20, rp=1,02 | 1/12 | 0,1033 | 9,2 % |
| Baja temperatura | t=0,80, p=0,85, k=20, rp=1,00 | 3/12 | 0,1304 | 15,0 % |
| **Recomendado** | **t=0,85, p=0,90, k=20, rp=1,00** | **0/12** | **0,1010** | **8,7 %** |

No se han publicado resultados de benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM estimada: 13,7 GB de pesos en Q3_K_M; con contexto de 16k se recomienda al menos 16 GB de VRAM.
- GPUs recomendadas: RTX 4090 (24 GB) o RTX 4080 (16 GB) para Q3_K_M; para FP8 (30,4 GB) se necesitan 48 GB o 72 GB; para BF16 (54,7 GB) se requiere hardware de gama alta o carga por capas en RAM.
- Cabe en GPU de consumo: sí, en 16 GB con Q3_K_M e IQ4_XS; Q4_K_M (17 GB) requiere 24 GB.
- Opciones de despliegue: llama.cpp / llama-server (con `--spec-type draft-mtp --draft-max 2`), vLLM (FP8 y NVFP4, con MTP k=2), y backends compatibles con GGUF.
- Latencia y throughput: no disponibles; la decodificación especulativa MTP k=2 está pensada para acelerar la generación.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Especialización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| rewrite4-medium (Q3_K_M) | 27,3 B denso | 16k (ejemplo) | Reescritura de ficción en chino, NSFW | Apache 2.0 | GGUF, FP8, BF16, NVFP4 |
| Qwen3.8-27B (base) | 27,3 B denso | No disponible | Propósito general | No disponible | Pesos originales |
| rewrite3 (generación anterior) | No disponible | No disponible | Reescritura de ficción en chino | No disponible | No disponible |

No se dispone de datos de benchmarks comparativos con otras alternativas en la información proporcionada.

## Limitaciones y advertencias

- El autor advierte de signos de sobreajuste en esta versión: aparecen abundantes errores gramaticales en algunos escenarios y recomienda no usarla todavía.
- Riesgo de alucinación y de alteración de hechos o de la personalidad de los personajes, especialmente con penalización por repetición activada.
- Obligatorio usar el `INSTRUCTION.txt` de esta versión; mezclar el prompt de rewrite3 o prescindir de él degrada gravemente el resultado.
- Debe mantenerse `repetition_penalty` en 1,0; valores como 1,02 provocan pérdida de palabras, sustituciones extrañas y confusión de pronombres.
- Con decodificación especulativa en vLLM no se admite `min_p`; hay que usar `top_k=20` y `top_p=0,90`.
- El modelo está orientado a investigación y el autor prohíbe explícitamente usos ilegales o contrarios a la normativa.
- La licencia Apache 2.0 permite uso comercial, pero la especialización NSFW y la calidad inestable desaconsejan su uso en producción sin validación.
- Idioma principal chino; el rendimiento en otros idiomas no está documentado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/beileng/rewrite4-medium-q3km
- Dataset de entrenamiento: https://huggingface.co/datasets/beileng/rewrite-v15
- Versión BF16: https://huggingface.co/beileng/rewrite4-medium-bf16
- Versión FP8: https://huggingface.co/beileng/rewrite4-medium-fp8
- Versión NVFP4: https://huggingface.co/beileng/rewrite4-medium-nvfp4
- Versión GGUF Q8_0: https://huggingface.co/beileng/rewrite4-medium-q8_0
- Versión GGUF IQ4_XS: https://huggingface.co/beileng/rewrite4-medium-iq4xs
- Versión GGUF Q4_K_M: https://huggingface.co/beileng/rewrite4-medium-q4km
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
