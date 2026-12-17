# Amazon-FAR/stopwatch-perception-4b

## Resumen

StopWatch perception 4B es un modelo de percepción visual especializado en navegación guiada por objetivos (object-goal navigation), desarrollado por Amazon-FAR. Se inicializa a partir de Qwen/Qwen3-VL-4B-Instruct y se ajusta para predecir un "goal grounding" explícito a partir de observaciones RGB: un inventario semántico de la escena, la visibilidad del objeto objetivo y la distancia estimada hasta él. Forma parte de un pipeline junto con el modelo de política stopwatch-policy-2b, que consume ese grounding para seleccionar acciones discretas de navegación.

El modelo tiene 4.437.815.808 parámetros en pesos bf16 safetensors, mantiene el layout estándar `Qwen3VLForConditionalGeneration` y una licencia Apache 2.0. Su relevancia radica en que separa explícitamente la percepción (grounding del objetivo) de la política de acción, lo que facilita la interpretabilidad y la evaluación en entornos simulados como Habitat-Lab. El pipeline asociado reporta tasas de éxito del 69,6% en OVON val_unseen clean, 49,9% en MP3D-OV y 56,4% en HSSD-OV.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Qwen3-VL (vision-language transformer, layout `Qwen3VLForConditionalGeneration`) |
| Parámetros totales | 4.437.815.808 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el pipeline hace prefill completo de los últimos 128 fotogramas en cada paso) |
| Tipos de cuantización | no disponible (pesos publicados en bf16 safetensors) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bf16) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Qwen3-VL del checkpoint base `Qwen/Qwen3-VL-4B-Instruct` (revisión `ebb281ec70b05090aa6165b016eac8ec08e71b17`) y se ajusta sobre trayectorias de exploración de frontera de OVON, MP3D y HSSD. La tarea de percepción consiste en producir un grounding explícito del objetivo: inventario semántico de la escena, visibilidad del goal y distancia al goal. En cada paso de navegación, el modelo realiza prefill completo de los últimos 128 fotogramas RGB.

No se detalla en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se emplearon técnicas de RLHF o DPO. La integración con el pipeline StopWatch (código en amazon-far/stopwatch) y el modelo de política stopwatch-policy-2b indica un diseño desacoplado percepción-política.

## Capacidades

- Percepción visual de escenas RGB con grounding explícito del objetivo.
- Predicción de inventario semántico de objetos presentes en la observación.
- Estimación de visibilidad del objeto objetivo.
- Estimación de distancia al objeto objetivo.
- Procesamiento de secuencias de hasta 128 fotogramas RGB mediante prefill completo por paso.
- Integración con un modelo de política (stopwatch-policy-2b) para seleccionar acciones discretas de navegación.
- Soporte de entrada image-text-to-text mediante `AutoModelForImageTextToText` y `AutoProcessor`.
- No se documentan capacidades de tool calling, agentes multi-paso, audio ni modo de razonamiento explícito.

## Casos de uso

- Navegación robótica en interiores simulados: el modelo produce el grounding del objetivo (visibilidad y distancia) que el modelo de política consume para elegir acciones discretas en Habitat-Lab, con evaluación sobre el protocolo Stretch.
- Búsqueda de objetos open-vocabulary: al predecir un inventario semántico y la visibilidad del goal, permite localizar objetos no vistos durante el entrenamiento en escenas de OVON, MP3D y HSSD.
- Evaluación de pipelines de navegación: sirve como módulo de percepción reproducible para comparar políticas de navegación bajo el criterio de éxito STOP con distancia geodésica inferior a 0,25 m.
- Investigación en grounding visual: el grounding explícito (inventario, visibilidad, distancia) facilita analizar errores de percepción separados de errores de política.
- Integración en agentes de exploración de frontera: el modelo procesa los últimos 128 fotogramas para mantener contexto visual reciente durante la exploración.
- Prototipado de sistemas de navegación asistida: al estar bajo Apache 2.0 y en layout estándar de transformers, se puede cargar con `AutoModelForImageTextToText` para experimentos de percepción visual en entornos 3D.

## Benchmarks y rendimiento

Resultados del pipeline emparejado percepción-política publicados en la model card (criterio: STOP con distancia geodésica inferior a 0,25 m a cualquier punto de vista de instancia de una clase objetivo aceptada, medido sobre la navmesh del protocolo Stretch; subconjuntos clean):

| Benchmark | Éxitos / episodios | Tasa de éxito |
|---|---|---|
| OVON val_unseen clean | 1606 / 2309 | 69,6% |
| MP3D-OV | 595 / 1193 | 49,9% |
| HSSD-OV | 988 / 1751 | 56,4% |

No se han publicado resultados de benchmarks individuales del modelo de percepción (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 8,9 GB para pesos (tamaño del repo) más overhead de activaciones y procesador visual; no disponible una cifra oficial.
- GPU recomendadas: no disponible de forma explícita; por tamaño, cabe en GPU con 16 GB o más en bf16 y en GPU consumer de 24 GB (RTX 4090) con margen.
- Cabe en GPU consumer: sí, previsiblemente en RTX 4090 (24 GB) en bf16; en GPU de 12-16 GB requeriría cuantización, no documentada.
- Opciones de despliegue: transformers (`AutoModelForImageTextToText`, `AutoProcessor`) y el código del pipeline en amazon-far/stopwatch; no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; el pipeline realiza prefill completo de 128 fotogramas en cada paso, lo que implica un coste computacional elevado por paso.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| StopWatch perception 4B | 4.437.815.808 | no disponible | Pipeline: 69,6% OVON, 49,9% MP3D-OV, 56,4% HSSD-OV | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-VL-4B-Instruct (base) | ~4B | no disponible | no disponible | no disponible | Hugging Face |
| StopWatch policy 2B | no disponible | no disponible | forma pipeline con perception 4B | no disponible | Hugging Face |

No se dispone de datos de benchmarks de modelos comparables de navegación object-goal en la información proporcionada.

## Limitaciones y advertencias

- La model card está marcada como "Draft model card", por lo que la documentación puede estar incompleta.
- No se documentan sesgos conocidos ni evaluación de sesgos.
- Riesgo de alucinación en el inventario semántico y en la estimación de distancia no cuantificado.
- Idiomas soportados no disponibles; el modelo está orientado a percepción visual y grounding, no a generación de texto multilingüe.
- El criterio de éxito depende del vocabulario de clases objetivo aceptadas y de la navmesh del protocolo Stretch; los resultados no son directamente comparables con otros protocolos.
- Los subconjuntos "clean" excluyen fallos de anotación y conjuntos de destino vacíos o inalcanzables, lo que debe tenerse en cuenta al interpretar las tasas de éxito.
- El prefill completo de 128 fotogramas por paso implica latencia y coste computacional significativos en producción.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3-VL-4B-Instruct tiene su propia licencia que debe verificarse.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Amazon-FAR/stopwatch-perception-4b
- Modelo de política: https://huggingface.co/Amazon-FAR/stopwatch-policy-2b
- Dataset: https://huggingface.co/datasets/Amazon-FAR/stopwatch-data
- Código del pipeline: https://github.com/amazon-far/stopwatch
- Paper: https://arxiv.org/abs/2610.23841
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-4B-Instruct
