# LiamCarter/Qwen2.5-7B-LLM-Pruner-20pct-20261215

## Resumen

Qwen2.5-7B-LLM-Pruner-20pct-20261215 es un derivado podado estructuralmente de Qwen/Qwen2.5-7B, publicado por el usuario LiamCarter en Hugging Face. La poda se ha realizado con la herramienta LLM-Pruner aplicando una tasa nominal del 20 %, lo que elimina aproximadamente una quinta parte de los canales o dimensiones de las proyecciones de atencion y MLP de cada capa. El resultado es un checkpoint con arquitectura modificada respecto al modelo original, almacenado en un unico fichero safetensors dentro del directorio `checkpoint/`, con un tamano de repositorio de 13,5 GB.

El modelo conserva la licencia Apache 2.0 del Qwen2.5-7B original y hereda su arquitectura transformer decoder-only con atencion completa y contexto largo. El checkpoint no incluye un tokenizador propio ni una configuracion de Transformers estandar: requiere un adaptador externo (`llm_pruner_qwen`) que reconstruye las dimensiones por capa a partir de los tensores de proyeccion antes de cargar el state dict en modo estricto. Sin ese adaptador, un loader estandar de Transformers no puede inferir las dimensiones.

La relevancia de esta ficha es acotada: se trata de un artefacto experimental de poda con cero descargas y cero likes en el momento de la consulta, sin evaluacion publicada. Su interes es metodologico (reproducibilidad de un pipeline de poda estructurada sobre Qwen2.5-7B) mas que de produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only derivado de Qwen2.5-7B, con poda estructural del 20 % en proyecciones de atencion y MLP |
| Parametros totales | No disponible (el modelo base Qwen2.5-7B tiene 7,61 B; tras poda nominal del 20 % se estima ~6,1 B, dato no confirmado en la model card) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la model card (el modelo base Qwen2.5-7B soporta hasta 131 072 tokens) |
| Tipos de cuantizacion | No disponible (solo se distribuye en safetensors; no hay GGUF ni cuantizaciones publicadas) |
| Idiomas soportados | No disponible en la model card (el modelo base Qwen2.5-7B soporta 29 idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (un unico fichero en `checkpoint/`) |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-7B, un transformer decoder-only con atencion causal completa, normalizacion RMSNorm, activacion SwiGLU y embeddings con ataduras (tied embeddings) entre entrada y salida. Sobre esa arquitectura se ha aplicado LLM-Pruner, un metodo de poda estructural que identifica grupos de canales o neuronas redundantes mediante analisis de dependencias entre tensores y los elimina fisicamente, reduciendo las dimensiones de las proyecciones Q, K, V, O y de las capas MLP (gate, up, down) de forma consistente en cada capa.

La poda se ejecuto el 15 de diciembre de 2026 entre las 07:04:33 y las 07:05:21 (hora de Pekin, UTC+08:00), con una duracion registrada de 48 segundos. No se indica en la model card si hubo entrenamiento de recuperacion (fine-tuning) posterior a la poda; el tag `base_model:finetune:Qwen/Qwen2.5-7B` sugiere que el artefacto se registra como derivado del base, pero no se documenta ningun proceso de destilacion ni recuperacion de precision. Tampoco se aportan datos sobre el dataset utilizado para calibrar la importancia de canales, ni sobre el numero de tokens de entrenamiento (el modelo base Qwen2.5-7B se entreno con 18 billones de tokens, dato que no se traslada a este derivado).

La innovacion tecnica destacable es la propia metodologia de poda estructurada con adaptador de carga: el repositorio incluye `provenance.json`, `SHA256SUMS` y `pruning_metrics.json` para trazabilidad, y exige un adaptador externo (`from llm_pruner_qwen import load_llm_pruner`) que reconstruye las dimensiones por capa antes de la carga estricta. El entorno de evaluacion declarado es Transformers 4.51.0.

## Capacidades

- Generacion de texto autoregresiva en el mismo dominio que el modelo base, con capacidad reducida por la poda del 20 %.
- Razonamiento y matematicas: hereda las capacidades del Qwen2.5-7B original, aunque sin evaluacion publicada que cuantifique la degradacion.
- Generacion de codigo: el modelo base Qwen2.5-7B destaca en tareas de codigo; este derivado no documenta resultados propios.
- Soporte de tool calling y function calling: el modelo base Qwen2.5-7B lo soporta; no se confirma que la poda preserve el formato de llamadas a herramientas.
- Capacidades de agente y razonamiento multi-paso: heredadas del base, sin verificacion en este checkpoint.
- Capacidades multilingues: el base soporta 29 idiomas; la model card de este derivado no declara idiomas.
- Modo thinking: no disponible en la model card.
- Vision y audio: no disponibles (el modelo base es solo texto).
- Carga mediante adaptador externo: no es un modelo directamente cargable con `AutoModelForCausalLM.from_pretrained` sin el adaptador `llm_pruner_qwen`.

## Casos de uso

- Investigacion en compresion de modelos: este checkpoint sirve como linea base reproducible para comparar tecnicas de poda estructurada (LLM-Pruner frente a Wanda, SparseGPT o SliceGPT) sobre Qwen2.5-7B, gracias a los ficheros de procedencia y checksums incluidos.
- Estudio de degradacion por poda: permite medir la caida de perplejidad, MMLU o HumanEval al eliminar el 20 % de canales, y calibrar si merece la pena un fine-tuning de recuperacion posterior.
- Prototipado de pipelines de poda: el adaptador `llm_pruner_qwen` y el formato de checkpoint (un safetensors con dimensiones reconstruidas desde `pruning_metrics.json`) sirven de plantilla para integrar poda estructurada en flujos de despliegue propios.
- Despliegue en entornos con restricciones de memoria: al reducir aproximadamente un 20 % de parametros, el modelo puede caber en GPUs consumer de 16 GB en cuantizacion de 8 bits, aunque no se publican cuantizaciones GGUF oficiales.
- Experimentos de destilacion: como alumno inicial en pipelines de destilacion desde Qwen2.5-7B o modelos mayores, aprovechando la licencia Apache 2.0 para uso comercial.
- Evaluacion comparativa de robustez: analizar como afecta la poda a tareas de codigo, matematicas y multilingue, usando el modelo base como referencia superior.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye MMLU, HumanEval, GSM8K, perplejidad ni ninguna otra metrica de evaluacion del checkpoint podado.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia, el modelo base Qwen2.5-7B en fp16 requiere ~15 GB de VRAM; con una poda nominal del 20 % se estima ~12 GB en fp16, ~6-7 GB en 8 bits y ~4 GB en 4 bits, pero estos valores no estan confirmados en la model card.
- GPU recomendadas: no disponibles en la documentacion. Por tamano estimado, cabria en A100 40 GB, H100, L40S y RTX 4090 (24 GB) en fp16; en RTX 4080/4070 Ti (16 GB) solo con cuantizacion.
- GPU consumer: si cabe en RTX 4090 y, con cuantizacion, en GPUs de 16 GB o 12 GB.
- Opciones de despliegue: no hay integracion documentada con vLLM, llama.cpp, Ollama o TGI. La carga requiere el adaptador externo `llm_pruner_qwen` sobre Transformers 4.51.0, lo que limita el despliegue a entornos Python personalizados.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen2.5-7B-LLM-Pruner-20pct-20261215 | No disponible (~6,1 B estimados) | No disponible | Sin benchmarks publicados | Apache 2.0 | Hugging Face, 0 descargas |
| Qwen/Qwen2.5-7B (base) | 7,61 B | 131 072 tokens | Publicado por Qwen (MMLU, HumanEval, GSM8K) | Apache 2.0 | Hugging Face, ampliamente usado |
| Qwen2.5-7B-Instruct | 7,61 B | 131 072 tokens | Publicado por Qwen | Apache 2.0 | Hugging Face |
| LLM-Pruner sobre LLaMA-7B (referencia metodologica) | ~5,4 B tras poda 20 % | 2048 tokens | Publicado en el paper de LLM-Pruner | Licencia LLaMA | Repositorio del paper |

La comparativa directa con el base Qwen2.5-7B es la mas relevante: mismo linaje y licencia, pero sin evaluacion que cuantifique la perdida de calidad tras la poda. Frente a alternativas de poda publicadas (LLM-Pruner sobre LLaMA), este checkpoint aporta trazabilidad (checksums, provenance) pero carece de resultados.

## Limitaciones y advertencias

- Sin evaluacion publicada: no hay datos de perplejidad, MMLU ni HumanEval, por lo que se desconoce la magnitud real de la degradacion tras la poda del 20 %.
- Carga no estandar: requiere el adaptador externo `llm_pruner_qwen` y mantener `pruning_metrics.json` junto al directorio `checkpoint/`; un `from_pretrained` estandar de Transformers falla.
- Sin cuantizaciones publicadas: no hay GGUF, GPTQ ni AWQ, lo que dificulta el despliegue en llama.cpp, Ollama o vLLM.
- Riesgo de alucinacion: heredado del modelo base y potencialmente incrementado por la poda, sin medicion.
- Sesgos conocidos: no documentados en la model card; se asumen los del Qwen2.5-7B original.
- Idiomas soportados: no declarados en la model card; la poda puede afectar de forma desigual a idiomas con menor representacion en el entrenamiento del base.
- Contexto: no se confirma que la ventana de 131 072 tokens del base se preserve tras la poda.
- Repositorio sin traccion: 0 descargas y 0 likes en el momento de la consulta, sin mantenimiento ni soporte documentado.
- Licencia Apache 2.0: permite uso comercial, pero al ser un derivado podado conviene verificar la trazabilidad de los pesos originales de Qwen2.5-7B.
- Fecha de creacion en 2026: el checkpoint es reciente y no ha pasado por validacion de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/LiamCarter/Qwen2.5-7B-LLM-Pruner-20pct-20261215
- Modelo base Qwen2.5-7B: https://huggingface.co/Qwen/Qwen2.5-7B
- Repositorio de LLM-Pruner (metodologia de poda): https://github.com/horseee/LLM-Pruner
- Paper de LLM-Pruner: https://arxiv.org/abs/2305.11627
- Ficheros de procedencia del checkpoint: `./provenance.json`, `./SHA256SUMS`, `./pruning_metrics.json` (referenciados en la model card)
