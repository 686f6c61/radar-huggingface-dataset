# ecogpt/humanizer-mini-14b-MLX-4bit

## Resumen

EcoHuman Mini 14B (MLX 4-bit) es un modelo de generacion de texto especializado en "humanizar" borradores escritos por IA, es decir, reescribir un texto para que suene a escritura humana natural conservando hechos, estructura y voz. Lo desarrolla EcoGPT (Karsten Palmer, @karsten-ml) y se obtiene por destilacion one-shot del modelo docente EcoHuman-1 (122.6B, derivado de Mistral-Large-Instruct-2411) sobre la arquitectura base Qwen3-14B de Qwen (14.8B parametros densos, licencia Apache 2.0).

El modelo se distribuye en formato MLX cuantizado a 4 bits, pensado para ejecutarse en Apple Silicon (16-24 GB de memoria unificada), y usa una plantilla ChatML directa sin etiquetas think, de modo que produce la reescritura de forma inmediata en una sola pasada. Su relevancia actual radica en que ofrece una alternativa local y ligera a los servicios comerciales de "humanizacion" de texto, con evaluacion publicada sobre un conjunto retenido de 64 documentos y una licencia de investigacion no comercial (MRL-0.1) heredada del modelo docente.

El repo ocupa 8.3 GB y tiene 85 descargas y 1 like en el momento de la consulta; el alcance del recuento de parametros no esta verificado por Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso basado en Qwen3 (Qwen3-14B) |
| Parametros totales | 14.8B (segun model card; recuento no verificado por HF) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit (MLX); la familia incluye FP8, GGUF, MLX 8-bit y MLX 4-bit |
| Idiomas soportados | en (ingles) |
| Licencia | other / MRL-0.1 (Mistral AI Research License, solo investigacion y no comercial); arquitectura base Qwen3-14B bajo Apache 2.0 |
| Formato de pesos | safetensors (formato MLX) |
| Libreria | mlx (mlx-lm) |
| Pipeline | text-generation |
| Modelo base | Qwen/Qwen3-14B; destilado de ecogpt/humanizer-v195b |
| Tamano del repo | 8.3 GB |
| Plantilla | ChatML directa, sin etiquetas think |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-14B, un transformer denso de 14.8B parametros, y se obtiene mediante destilacion one-shot desde EcoHuman-1 (122.6B, FP8), el modelo docente de EcoGPT derivado a su vez de Mistral-Large-Instruct-2411. No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

La innovacion tecnica destacable es doble: por un lado, la destilacion permite trasladar el comportamiento de un docente de 122.6B a un estudiante de 14.8B ejecutable en hardware de consumo; por otro, el modelo usa una plantilla ChatML sin etiquetas think, de modo que no genera bloques de razonamiento intermedios y devuelve la reescritura directamente. La evaluacion publicada se realiza en una sola pasada (K=1) sobre 64 borradores retenidos, con comprobaciones automaticas de fidelidad mecanica (preservacion de longitud, retencion de numeros y fechas, deteccion de bucles y texto basura).

## Capacidades

- Generacion de texto y reescritura ("humanizacion") de borradores escritos por IA en una sola pasada.
- Preservacion de estructura de parrafos, listas numeradas y con vinetas, encabezados de memo o seccion.
- Retencion de hechos, nombres propios, numeros, fechas, citas literales, URL y placeholders.
- Mantenimiento de voz, registro y punto de vista del texto original.
- Control de longitud: ratio de longitud mediana de 0.95x respecto al original.
- Plantilla ChatML directa sin etiquetas think, compatible con vLLM, llama.cpp, Ollama, LM Studio y MLX.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible (el modelo esta orientado a una tarea de reescritura unica).
- Capacidades multilingues: limitadas al ingles segun los metadatos; la instruccion pide mantener el idioma del original.
- Capacidades de vision o audio: no disponibles.

## Casos de uso

- Humanizacion de correos y memos internos: el modelo reescribe borradores generados por IA manteniendo la estructura de secciones y todos los hechos, numeros y fechas, con una retencion de numeros del 93.6% en la evaluacion publicada.
- Reescritura de ensayos y prosa academica de estudiantes: con un ratio de longitud de 0.95x, conserva el numero de parrafos y las citas literales, lo que permite ajustar el registro sin alterar el contenido.
- Explicaciones tecnicas y documentacion: la instruccion recomendada obliga a preservar encabezados, URL y placeholders, adecuado para reescribir guias o notas tecnicas sin romper referencias.
- Pipeline de edicion editorial: integrable en un flujo de prepublicacion que pasa cada borrador por el modelo y aplica comprobaciones automaticas de fidelidad mecanica antes de revision humana.
- Procesamiento local en Apple Silicon: al estar en MLX 4-bit y ocupar 8.3 GB de repo, puede ejecutarse en un Mac de 16-24 GB de memoria unificada sin enviar borradores a servicios externos.
- Evaluacion de detectores de IA: el modelo sirve como generador de texto "humanizado" para probar la robustez de detectores como GPTZero o Pangram en entornos de investigacion.
- Prototipado de asistentes de escritura: la plantilla ChatML sin etiquetas think permite respuestas inmediatas en vLLM o llama.cpp para demos de reescritura en tiempo real.

## Benchmarks y rendimiento

Evaluacion sobre 64 documentos retenidos escritos por IA, pasada unica (K=1), con el detector ecogpt/dualdet-v3-9b como sustituto calibrado de GPTZero 5.0b y Pangram 4.1 (no son puntuaciones de API en vivo):

| Modelo | EcoSlop GZ5 Pass | EcoSlop PG41 Pass | EcoSlop Joint Pass | Mech Fidelity | Strict (Joint + Mech) | Median Len Ratio | Number Retention |
|---|---:|---:|---:|---:|---:|---:|---:|
| Teacher EcoHuman-1-FP8 (122.6B) | 31/64 (48.4%) | 52/64 (81.2%) | 31/64 (48.4%) | 53.1% | 20.3% | 0.956x | 0.889 |
| Mini 14B (MLX 4-bit) | 24/64 (37.5%) | 44/64 (68.8%) | 24/64 (37.5%) | 75.0% | 28.1% | 0.95x | 0.936 |

El estudiante de 14B obtiene un 37.5% de aprobacion conjunta frente al 48.4% del docente, pero mejora la fidelidad mecanica (75.0% frente a 53.1%), la retencion de numeros (0.936 frente a 0.889) y la tasa estricta combinada (28.1% frente a 20.3%). No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el repo MLX 4-bit ocupa 8.3 GB; la model card indica 12-16 GB de VRAM o 16-24 GB de memoria unificada en Mac para la variante de 14B.
- GPU recomendadas: no se especifican modelos concretos; para MLX se requiere Apple Silicon (Mac con 16-24 GB de memoria unificada). Para GPU NVIDIA, la familia ofrece variantes FP8 y GGUF.
- Cabe en GPU de consumo: si, en GPUs con 12-16 GB de VRAM (variantes cuantizadas) y en Mac de 16-24 GB.
- Opciones de despliegue: MLX (mlx-lm), vLLM, llama.cpp, Ollama y LM Studio, segun la model card.
- Parametros de decodificacion recomendados: temperature=0.95, top_p=0.96, min_p=0.020, presence_penalty=0.08, stop tokens `["<|im_end|>", "<|endoftext|>"]`.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (Joint Pass / Strict) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| EcoHuman Mini 14B (MLX 4-bit) | 14.8B denso | no disponible | 37.5% / 28.1% | MRL-0.1 (no comercial) | HF, MLX 4-bit |
| EcoHuman-1-FP8 (docente) | 122.6B | no disponible | 48.4% / 20.3% | MRL-0.1 (no comercial) | HF, FP8 |
| EcoHuman Mini 9B | 9B (segun nombre) | no disponible | no disponible | MRL-0.1 (no comercial) | HF, FP8/GGUF/MLX |
| EcoHuman Mini 27B | 27B (segun nombre) | no disponible | no disponible | MRL-0.1 (no comercial) | HF, FP8/GGUF/MLX |

La comparativa se limita a la propia familia EcoHuman, ya que no se dispone de datos de modelos de terceros especializados en humanizacion de texto en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia MRL-0.1 (Mistral AI Research License): uso exclusivamente no comercial y de investigacion; el uso comercial requiere licencia separada de Mistral AI.
- Obligacion de atribucion (MRL 2.3): cualquier uso permitido, derivado, benchmark o publicacion debe acreditar a EcoGPT con enlaces a ecogpt.com y al repo del modelo.
- Idioma: los metadatos declaran solo ingles; el rendimiento en otros idiomas no esta verificado.
- Riesgo de alucinacion: la instruccion prohibe inventar detalles, pero no hay datos publicados sobre tasas de alucinacion fuera del conjunto de evaluacion.
- Evaluacion con detector sustituto: las puntuaciones EcoSlop usan ecogpt/dualdet-v3-9b como proxy calibrado, no APIs en vivo de GPTZero o Pangram.
- Aprobacion conjunta del 37.5%: mas de la mitad de los documentos evaluados no superan el criterio conjunto, por lo que se recomienda revision humana.
- Longitud de contexto no disponible: no se puede garantizar el comportamiento con borradores muy largos.
- Destilado de un docente derivado de Mistral-Large-Instruct-2411: las restricciones de la licencia del docente se propagan a estos pesos.
- El recuento de parametros no esta verificado por Hugging Face.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ecogpt/humanizer-mini-14b-MLX-4bit
- Modelo docente EcoHuman-1: https://huggingface.co/ecogpt/humanizer-v195b
- Detector usado en evaluacion: https://huggingface.co/ecogpt/dualdet-v3-9b
- Familia Mini 9B: https://huggingface.co/ecogpt/humanizer-mini-9b
- Familia Mini 14B: https://huggingface.co/ecogpt/humanizer-mini-14b
- Familia Mini 27B: https://huggingface.co/ecogpt/humanizer-mini-27b
- Flagship NVFP4: https://huggingface.co/ecogpt/humanizer-v195b-nvfp4
- Modelo base: https://huggingface.co/Qwen/Qwen3-14B
- Web de EcoGPT: https://ecogpt.com/
- Sobre EcoGPT: https://ecogpt.com/about
- ecogpt.co: https://www.ecogpt.co/
- Sobre ecogpt.co: https://www.ecogpt.co/about
- Contacto de licencias Mistral AI: https://mistral.ai/contact/
