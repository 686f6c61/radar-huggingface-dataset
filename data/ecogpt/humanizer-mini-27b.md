# ecogpt/humanizer-mini-27b

## Resumen

EcoHuman Mini 27B (BF16) es un modelo de generacion de texto especializado en reescritura de estilo (humanizer) desarrollado por EcoGPT a partir de Qwen/Qwen3.5-27B y destilado del modelo profesor EcoHuman-1 (122.6B). Su proposito es transformar borradores de texto con marcas estilisticas de IA en prosa que suene humana, preservando hechos, cifras, nombres propios, citas y estructura de parrafos. La destilacion se atribuye a Karsten Palmer (@karsten-ml).

El modelo emplea una arquitectura densa de 27B parametros (familia Qwen3.5) con pesos en BF16 y una plantilla ChatML directa sin modo de razonamiento (sin etiquetas think), de modo que produce la reescritura de forma inmediata. El repositorio ocupa 54.7 GB y se distribuye con licencia "mrl" (licencia "other" en Hugging Face), solo para ingles.

Su relevancia actual radica en que ofrece una alternativa de 27B a un profesor de 122.6B con mejor tasa de aprobacion en el conjunto de evaluacion propio del autor (79.7% frente a 48.4% en Joint Pass), lo que reduce drasticamente los requisitos de hardware para tareas de reescritura estilistica en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Qwen3.5) |
| Parametros totales | 27B |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible (el ejemplo de despliegue usa `--max-model-len 4096`) |
| Tipos de cuantizacion | BF16 (pesos publicados); variantes MLX 4-bit y 8-bit en repos separados |
| Idiomas soportados | ingles (en) |
| Licencia | mrl (license: other en Hugging Face) |
| Formato de pesos | safetensors (BF16); GGUF y MLX en repos derivados de la familia |

## Arquitectura y entrenamiento

El modelo es un transformer denso de 27B parametros basado en Qwen/Qwen3.5-27B, ajustado mediante destilacion one-shot desde el profesor EcoHuman-1 (122.6B, tambien identificado como ecogpt/humanizer-v195b). No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO; la model card no los detalla.

La innovacion tecnica principal es el proceso de destilacion: un modelo denso de 27B supera al profesor de 122.6B en las metricas de evaluacion del autor (79.7% frente a 48.4% en Joint Pass sobre 64 documentos). La plantilla ChatML integrada aplica automaticamente la instruccion de reescritura certificada, por lo que el usuario solo necesita pasar el borrador. El modelo no usa modo de razonamiento (sin etiquetas think), lo que elimina latencia adicional y simplifica el despliegue en vLLM, llama.cpp, Ollama, LM Studio y MLX.

## Capacidades

- Reescritura de estilo (humanizacion) de textos generados por IA, manteniendo voz, registro y punto de vista.
- Preservacion de hechos, nombres propios, numeros, fechas, citas directas, URL, marcadores de posicion y encabezados.
- Mantenimiento de estructura de parrafos y de elementos numerados o con vinetas.
- Generacion de texto conversacional en ingles.
- Soporte de plantilla ChatML directa sin bloques de razonamiento.
- No se documentan capacidades de tool calling, agentes, vision, audio ni razonamiento multi-paso.

## Casos de uso

- Reescritura de memorandos y correos internos: el modelo transforma borradores generados por IA en prosa humana manteniendo cifras y nombres propios, gracias a su tasa de retencion de numeros del 91.1%.
- Edicion de ensayos academicos: util para pasar borradores de estudiantes por un filtro estilistico que conserve citas y estructura, con una longitud mediana de salida de 0.823x respecto al original.
- Explicaciones tecnicas para documentacion: reescribe textos tecnicos generados por IA para que suenen naturales sin perder terminos tecnicos ni URL.
- Pipeline de publicacion de contenido: integrable en vLLM con `--enable-prefix-caching` para procesar lotes de borradores con baja latencia.
- Procesamiento local en portatiles Apple Silicon: las variantes MLX 4-bit (15.15 GB) y 8-bit (28.60 GB) permiten ejecutar la reescritura en Mac de 24-64 GB de memoria unificada.
- Evaluacion de detectores de IA: el modelo sirve como generador de texto humano para calibrar o probar detectores como ecogpt/dualdet-v3-9b.
- Reescritura de articulos de blog y newsletters: mantiene encabezados de seccion y elementos con vinetas, adecuado para contenido editorial en ingles.

## Benchmarks y rendimiento

Evaluacion del autor sobre 64 borradores de IA estrictamente disjuntos (memorandos, correos, ensayos, prosa academica, explicaciones tecnicas), pasada unica (K=1), puntuados con ecogpt/dualdet-v3-9b (sustituto calibrado de GPTZero 5.0b y Pangram 4.1, no puntuaciones de API en vivo):

| Modelo | EcoSlop GZ5 Pass | EcoSlop PG41 Pass | EcoSlop Joint Pass | Mech Fidelity | Strict (Joint + Mech) | Median Len Ratio | Number Retention |
|---|---:|---:|---:|---:|---:|---:|---:|
| Teacher EcoHuman-1-FP8 (122.6B) | 31/64 (48.4%) | 52/64 (81.2%) | 31/64 (48.4%) | 53.1% | 20.3% | 0.956x | 0.889 |
| Mini 27B (BF16) | 51/64 (79.7%) | 57/64 (89.1%) | 51/64 (79.7%) | 60.9% | 42.2% | 0.823x | 0.911 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 54 GB de pesos, por lo que requiere GPU de 80 GB (A100 80GB, H100) o varias GPU.
- GPU recomendadas: A100 80GB, H100, o configuraciones multi-GPU para BF16.
- Consumer GPU: no cabe en RTX 4090 (24 GB) en BF16; las variantes MLX 4-bit (15.15 GB) y 8-bit (28.60 GB) estan pensadas para Mac con memoria unificada de 24-32 GB y 48-64 GB respectivamente.
- Opciones de despliegue: vLLM (`vllm serve ecogpt/humanizer-mini-27b --max-model-len 4096 --enable-prefix-caching`), llama.cpp, Ollama, LM Studio y MLX (con `mlx >= 0.33.0` y `mlx-lm >= 0.32.2`).
- Latencia y throughput: no disponibles para la version BF16; la model card cita 48.8 tok/s en M5 Pro para el modelo 9B MLX 4-bit, no para el 27B.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Joint Pass (evaluacion del autor) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| EcoHuman Mini 27B (BF16) | 27B denso | no disponible | 79.7% | mrl (other) | Hugging Face, safetensors, MLX |
| EcoHuman-1 (profesor) | 122.6B | no disponible | 48.4% | no disponible | Hugging Face (ecogpt/humanizer-v195b) |
| Qwen/Qwen3.5-27B (base) | 27B denso | no disponible | no evaluado en la suite | no disponible | Hugging Face |
| EcoHuman Mini 9B / 14B | 9B / 14B | no disponible | no disponible | mrl (other) | Hugging Face, FP8, GGUF, MLX |

## Limitaciones y advertencias

- Solo soporta ingles; no hay soporte multilingue documentado.
- La evaluacion se realizo con un detector sustituto propio (ecogpt/dualdet-v3-9b), no con GPTZero o Pangram en vivo; los resultados pueden no trasladarse a detectores comerciales.
- La retencion de numeros es del 91.1%, lo que implica que aproximadamente un 9% de cifras podrian alterarse o perderse.
- La longitud mediana de salida es 0.823x respecto al original, por lo que el texto reescrito tiende a acortarse.
- La licencia "mrl" (license: other) no esta detallada en la informacion disponible; debe revisarse el archivo LICENSE antes de uso comercial.
- Riesgo de alucinacion: la instruccion pide no inventar detalles, pero no hay datos sobre tasas de alucinacion medidas.
- El alcance del recuento de parametros no esta verificado segun Hugging Face; el tamano de 27B proviene de la model card y del modelo base.
- El modelo esta disenado especificamente para reescritura estilistica; no se documentan capacidades generales de razonamiento, codigo o matematicas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ecogpt/humanizer-mini-27b
- Modelo profesor: https://huggingface.co/ecogpt/humanizer-v195b
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-27B
- Detector: https://huggingface.co/ecogpt/dualdet-v3-9b
- Variante MLX 4-bit: https://huggingface.co/ecogpt/humanizer-mini-27b-MLX-4bit
- Variante MLX 8-bit: https://huggingface.co/ecogpt/humanizer-mini-27b-MLX-8bit
- Familia Mini 9B: https://huggingface.co/ecogpt/humanizer-mini-9b
- Familia Mini 14B: https://huggingface.co/ecogpt/humanizer-mini-14b
- Perfil del autor: https://huggingface.co/karsten-ml
- Web de EcoGPT: https://ecogpt.com/
- PR de MLX: https://github.com/ml-explore/mlx/pull/5214
