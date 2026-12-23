# ecogpt/humanizer-mini-9b

## Resumen

EcoHuman Mini 9B (BF16) es un modelo de lenguaje denso de 9B parámetros derivado de Qwen/Qwen3.5-9B y destilado a partir de EcoHuman-1 (122.6B), el modelo insignia de EcoGPT. Lo desarrollan Karsten Palmer (@karsten-ml) y EcoGPT (ecogpt.com) con el propósito específico de reescribir borradores de texto generados por IA para que suenen a escritura humana natural ("humanizer" de un solo paso), preservando hechos, cifras, estructura y voz del original.

Es relevante porque condensa en 9B parámetros el comportamiento de un profesor de 122.6B, lo que permite ejecutarlo en GPU de consumo (8 GB de VRAM o 16 GB de Mac según el autor) con plantilla ChatML directa sin bloques de razonamiento, y con soporte para vLLM, llama.cpp, Ollama, LM Studio y MLX. Según la evaluación publicada por el autor sobre 64 borradores retenidos, el modelo mini supera al profesor en métricas de detección de texto IA (53.1% de aprobación conjunta frente a 48.4%) y mejora la fidelidad mecánica (67.2% frente a 53.1%).

La licencia es un punto crítico: al estar destilado de un modelo derivado de Mistral-Large-Instruct-2411, los pesos quedan bajo Mistral AI Research License (MRL-0.1), solo para uso no comercial e investigación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3.5), plantilla ChatML sin bloques de razonamiento |
| Parametros totales | 9B (según nombre y model card; recuento sin verificar) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 4096 tokens recomendados (`--max-model-len 4096` en el ejemplo de vLLM) |
| Tipos de cuantizacion | BF16 (este repo); el autor publica variantes FP8, GGUF, MLX-8bit y MLX-4bit en repos hermanos |
| Idiomas soportados | Inglés (tag `en`; el prompt pide mantener el idioma original) |
| Licencia | Mistral AI Research License (MRL-0.1), uso no comercial / investigación |
| Formato de pesos | safetensors (BF16) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino (destilación) de Qwen/Qwen3.5-9B, un transformer denso de 9B parámetros. El autor indica que se destila a partir de EcoHuman-1 (122.6B, a su vez derivado de Mistral-Large-Instruct-2411) en un esquema de "one-shot writing humanizer": dado un borrador, el modelo produce directamente la reescritura humanizada en una sola pasada, sin modo de razonamiento extendido. La plantilla es ChatML limpia y directa, sin etiquetas think, lo que reduce la latencia y simplifica el despliegue en motores de inferencia estándar.

No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset de destilación ni si se emplearon técnicas de RLHF o DPO. La model card sí especifica parámetros de muestreo recomendados (temperature 0.95, top_p 0.96, min_p 0.020, presence_penalty 0.08) y tokens de parada `<|im_end|>` y `<|endoftext|>`, lo que sugiere un ajuste orientado a la estabilidad de la reescritura y a la preservación de longitud y contenido.

## Capacidades

- Reescritura de texto ("humanización") en un solo paso: transforma borradores con estilo de IA en prosa de aspecto humano manteniendo idioma, voz, registro y punto de vista.
- Preservación de estructura: mantiene párrafos, listas numeradas o con viñetas, encabezados de sección, citas directas, URL y marcadores de posición.
- Fidelidad factual: instruido para conservar nombres propios, números, fechas y matices sin añadir información nueva.
- Control de longitud: la evaluación reporta una ratio de longitud mediana de 0.998x respecto al original.
- Generación de texto conversacional en inglés (pipeline `text-generation`).
- Compatibilidad con motores de inferencia estándar (vLLM, llama.cpp, Ollama, LM Studio, MLX) gracias a la plantilla ChatML directa.
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Reescritura de memorandos y correos internos: el modelo recibe el borrador generado por IA y devuelve una versión con voz humana manteniendo cifras, fechas y nombres; adecuado porque la evaluación reporta 98.6% de retención de números.
- Edición de ensayos y prosa académica de estudiantes: permite reducir marcas estilísticas de IA en textos largos respetando la estructura de párrafos y las citas directas, gracias a la instrucción explícita de preservar citas y encabezados.
- Explicaciones técnicas y documentación: reescribe textos técnicos con registro natural sin alterar hechos ni URL, útil en pipelines editoriales donde la fidelidad factual es requisito.
- Herramientas de escritura integradas en editores: al ejecutarse en 8 GB de VRAM o 16 GB de Mac según el autor, puede desplegarse localmente en un portátil o estación de trabajo para asistencia de reescritura en tiempo real.
- Servicio de reescritura por lotes en vLLM: con `--max-model-len 4096` y prefix caching, se puede procesar colas de borradores de forma asíncrona en una sola GPU de consumo.
- Filtrado editorial previo a publicación: uso como etapa de humanización en flujos donde se requiere que el texto final no presente patrones estilísticos típicos de IA, manteniendo registro y punto de vista original.
- Evaluación comparativa de modelos "humanizer": el modelo y sus métricas publicadas (EcoSlop GZ5/PG41, fidelidad mecánica) sirven como referencia para investigar detección y evasión de detectores de texto IA en entornos de investigación no comercial.

## Benchmarks y rendimiento

Evaluación publicada por el autor sobre 64 borradores retenidos escritos por IA (memorandos, correos, ensayos, prosa académica, explicaciones técnicas), puntuados con `ecogpt/dualdet-v3-9b` (sustituto calibrado de GPTZero 5.0b y Pangram 4.1, no puntuaciones de API en vivo) más comprobaciones mecánicas automáticas:

| Modelo | EcoSlop GZ5 Pass | EcoSlop PG41 Pass | EcoSlop Joint Pass | Mech Fidelity | Strict (Joint + Mech) | Median Len Ratio | Number Retention |
|---|---:|---:|---:|---:|---:|---:|---:|
| Teacher EcoHuman-1-FP8 (122.6B) | 31/64 (48.4%) | 52/64 (81.2%) | 31/64 (48.4%) | 53.1% | 20.3% | 0.956x | 0.889 |
| Mini 9B (BF16) | 34/64 (53.1%) | 52/64 (81.2%) | 34/64 (53.1%) | 67.2% | 32.8% | 0.998x | 0.986 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el autor indica que la familia Mini 9B corre en 8 GB de VRAM o en un Mac de 16 GB (variantes cuantizadas FP8, GGUF, MLX-8bit y MLX-4bit disponibles en repos hermanos).
- GPU recomendadas: no se especifican modelos concretos; por tamaño, una GPU de consumo con 8 GB o más (por ejemplo, RTX 3060/4060/4070) debería ser suficiente en cuantización; el formato BF16 completo del repo (18.8 GB) requiere más memoria que las variantes cuantizadas.
- Cabe en GPU de consumo: sí, según el autor, en 8 GB de VRAM con las variantes adecuadas.
- Opciones de despliegue: vLLM (`vllm serve ecogpt/humanizer-mini-9b --max-model-len 4096 --enable-prefix-caching`), llama.cpp, Ollama, LM Studio y MLX.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento (evaluación del autor) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| EcoHuman Mini 9B (BF16) | 9B denso | 4096 recomendados | Joint Pass 53.1%; Strict 32.8% | MRL-0.1 (no comercial) | Hugging Face (ecogpt) |
| EcoHuman-1 (profesor) | 122.6B | no disponible | Joint Pass 48.4%; Strict 20.3% | MRL-0.1 (no comercial) | Hugging Face (ecogpt/humanizer-v195b, variante NVFP4) |
| EcoHuman Mini 14B | 14B denso | no disponible | no disponible | MRL-0.1 (no comercial) | Hugging Face (ecogpt) |
| EcoHuman Mini 27B | 27B denso | no disponible | no disponible | MRL-0.1 (no comercial) | Hugging Face (ecogpt) |

No se dispone de comparativas con humanizadores de terceros en la información proporcionada.

## Limitaciones y advertencias

- Licencia restrictiva: MRL-0.1 implica uso exclusivamente no comercial e investigación; cualquier uso comercial requiere licencia separada de Mistral AI.
- Obligación de atribución (MRL §2.3): todo uso permitido, derivado, benchmark o publicación debe acreditar a EcoGPT con enlaces a ecogpt.com y al modelo.
- Idioma: solo inglés declarado; el prompt pide mantener el idioma original, pero no hay garantía documentada para otros idiomas.
- Contexto limitado: 4096 tokens recomendados, insuficiente para documentos largos sin troceado.
- Riesgo de alucinación: aunque el modelo está instruido para no inventar detalles, es un modelo generativo y puede introducir cambios sutiles; la evaluación reporta 67.2% de fidelidad mecánica, lo que implica que en aproximadamente un tercio de los casos falla alguna comprobación automática.
- Evaluación no independiente: las métricas provienen de un detector sustituto calibrado (dualdet-v3-9b) y no de APIs de terceros en vivo, por lo que no deben interpretarse como puntuaciones oficiales de GPTZero o Pangram.
- Recuento de parámetros sin verificar según la propia ficha de Hugging Face; el tamaño del repo (18.8 GB) corresponde al formato BF16.
- Sin datos publicados sobre sesgos, datos de entrenamiento ni comportamiento en dominios sensibles.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ecogpt/humanizer-mini-9b
- Modelo profesor (EcoHuman-1): https://huggingface.co/ecogpt/humanizer-v195b
- Variante NVFP4 del profesor: https://huggingface.co/ecogpt/humanizer-v195b-nvfp4
- Variantes Mini 9B: https://huggingface.co/ecogpt/humanizer-mini-9b-FP8 · https://huggingface.co/ecogpt/humanizer-mini-9b-GGUF · https://huggingface.co/ecogpt/humanizer-mini-9b-MLX-8bit · https://huggingface.co/ecogpt/humanizer-mini-9b-MLX-4bit
- Familia Mini 14B: https://huggingface.co/ecogpt/humanizer-mini-14b
- Familia Mini 27B: https://huggingface.co/ecogpt/humanizer-mini-27b
- Detector usado en la evaluación: https://huggingface.co/ecogpt/dualdet-v3-9b
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Autor: https://huggingface.co/karsten-ml
- EcoGPT: https://ecogpt.com/ · https://ecogpt.com/about
- Proyecto ecogpt.co: https://www.ecogpt.co/ · https://www.ecogpt.co/about
- Licencia MRL: https://mistral.ai/contact/ (contacto para licencia comercial)
