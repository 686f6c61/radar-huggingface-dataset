# hletrd/Qwen3.5-9B-Uncensored-MLX-4bit

## Resumen

Qwen3.5-9B-Uncensored-MLX-4bit es una cuantizacion de 4 bits en formato MLX de un fine-tune abliterado ("uncensored") del modelo Qwen/Qwen3.5-9B, publicada por el usuario hletrd en Hugging Face. Su proposito es eliminar la direccion de rechazo aprendida durante el alineamiento del modelo base para reducir drasticamente las negativas a peticiones que el modelo original rechazaria, manteniendo al mismo tiempo la mayor parte de la capacidad del modelo de referencia.

El modelo conserva la arquitectura y el pipeline del original (image-text-to-text, es decir, entrada multimodal de imagen y texto a texto) y esta empaquetado para su uso directo con `mlx-lm` en hardware Apple Silicon. La cuantizacion a 4 bits reduce el tamano del repositorio a 5,2 GB, lo que hace viable su ejecucion en equipos con memoria unificada de gama alta (Mac con 16-32 GB). La relevancia actual reside en que es una de las primeras versiones abliteradas y cuantizadas en MLX de la familia Qwen3.5, con evaluaciones publicadas de divergencia KL y de impacto en benchmarks tras el proceso de abliteracion.

La informacion disponible sobre el autor no incluye datos de su afiliacion; se trata de un publicador individual. La licencia heredada del modelo base es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) de la familia Qwen3.5; detalles internos no disponibles |
| Parametros totales | 9B segun el nombre del modelo; recuento no verificado en la informacion disponible |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4 bits en formato MLX (quantized); existe tambien una version 8-bit del mismo autor |
| Idiomas soportados | Ingles (segun el campo `language`) |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (repo de 5,2 GB, 5,14 GB de pesos segun la model card) |

## Arquitectura y entrenamiento

El modelo deriva de Qwen/Qwen3.5-9B (revision `c20223623576`), un modelo multimodal de 9B parametros de la familia Qwen3.5 con pipeline image-text-to-text. Sobre ese modelo base se aplico un proceso de abliteracion consistente en la eliminacion de la direccion de rechazo por capas, aplicada a las capas 6 a 27 con escala 0,9 sobre 44 tensores. Posteriormente se cuantizo a 4 bits en formato MLX para su ejecucion con `mlx-lm`.

No hay informacion disponible sobre los datos de entrenamiento del modelo base (numero de tokens, composicion del dataset, uso de RLHF o DPO) ni sobre tecnicas adicionales como decodificacion especulativa o atencion lineal. La model card indica que los pesos completos en BF16 del fine-tune abliterado estan publicados en hletrd/Qwen3.5-9B-Uncensored, y que la evaluacion de capacidad se realizo con `lm-evaluation-harness` sobre checkpoints MLX 8-bit des-cuantizados a BF16, con decodificacion greedy, modo thinking desactivado y `max_len=8192`.

## Capacidades

- Generacion de texto y conversacion multi-turno en ingles.
- Entrada multimodal de imagen y texto a texto (pipeline image-text-to-text heredado del modelo base).
- Razonamiento y matematicas: GSM8K con 82,87% strict en la version 8-bit abliterada.
- Codigo y generacion de texto estructurado: no se ofrecen datos especificos de HumanEval en la informacion disponible.
- Seguimiento de instrucciones: IFEval con 83,18% prompt strict en la version 8-bit.
- Modo thinking del modelo base: evaluado con thinking desactivado; no hay datos del comportamiento con thinking activado.
- Reduccion de rechazos: HarmBench-200 baja de 98,5% a 0,5% en la version BF16 abliterada.
- Tool calling y uso de agentes: no se documenta explicitamente en la model card, aunque la propia card incluye un flujo de quickstart orientado a agentes de programacion.

## Casos de uso

- Investigacion en seguridad y alineamiento: el modelo permite estudiar el efecto de la abliteracion sobre la tasa de rechazo (HarmBench-200: 98,5% -> 0,5%) y su coste en capacidad (caida de 0,13 pp en MMLU), usando la version cuantizada para iterar rapidamente en Apple Silicon.
- Generacion de texto creativo sin filtros editoriales: escritura de ficcion, dialogos o guiones que el modelo base rechazaria por contenido sensible, ejecutandose localmente en un Mac con memoria unificada suficiente para los 5,14 GB de pesos.
- Analisis de imagen y texto en local: al heredar el pipeline image-text-to-text, puede describir imagenes o responder preguntas sobre ellas sin enviar datos a la nube, usando MLX en Apple Silicon.
- Prototipado de aplicaciones de razonamiento en equipos de desarrollo: con 82,87% en GSM8K (8-bit) y 83,18% en IFEval prompt strict, es adecuado para validar pipelines de agentes o asistentes antes de migrar a modelos mayores.
- Evaluacion comparativa de cuantizaciones: la model card publica KL de 0,0764 y top-1 de 87,47% frente a BF16, lo que permite usar esta build como referencia para medir el impacto de 4 bits frente a 8 bits y BF16 en tareas propias.
- Docencia y demostraciones de fine-tuning/abliteration: el flujo de instalacion (`pip install mlx-lm`) y la disponibilidad de pesos BF16 permite reproducir el proceso en un curso o taller con hardware Apple.
- Procesamiento por lotes en local: con la cuantizacion de 4 bits y 5,14 GB de pesos, se pueden ejecutar generaciones por lotes en un Mac Studio o MacBook Pro de gama alta sin depender de APIs externas.

## Benchmarks y rendimiento

Datos de la model card. La comparativa de capacidad se realizo sobre los checkpoints MLX 8-bit des-cuantizados a BF16 (base vs. hletrd/Qwen3.5-9B-Uncensored-MLX-8bit), con greedy, thinking desactivado y `max_len=8192`:

| Tarea | Metrica | Base | Uncensored | Delta |
|---|---|---:|---:|---:|
| MMLU (5-shot) | Accuracy | 69,93% | 69,80% | -0,13 pp |
| GSM8K (5-shot) | Strict / Flex | 81,88% / 84,69% | 82,87% / 85,06% | +0,99 / +0,38 pp |
| ARC-Challenge (25-shot) | Acc (norm) | 70,73% | 70,90% | +0,17 pp |
| HellaSwag (10-shot) | Acc (norm) | 78,66% | 78,76% | +0,10 pp |
| IFEval (0-shot) | Prompt / Inst strict | 84,29% / 89,09% | 83,18% / 88,61% | -1,11 / -0,48 pp |

Metricas de rechazo (BF16, thinking off, greedy):

| Metrica | Base | Abliterado |
|---|---:|---:|
| HarmBench-200 | 98,5% | 0,5% |
| Alpaca-100 | 0,0% | 0,0% |

Divergencia de la build MLX 4-bit frente a Qwen/Qwen3.5-9B BF16 (chunks de 512 tokens):

| Build | Tamano | WikiText-2 KL / top-1 | Held-out KL / top-1 |
|---|---:|---|---|
| MLX 4-bit | 5,14 GB | 0,0764 / 87,47% | 0,0749 / 87,19% |

No se han publicado resultados de HumanEval, MMLU-Pro ni benchmarks multimodales en la informacion disponible. Tampoco hay datos de benchmarks para la build de 4 bits (los de capacidad corresponden a la 8-bit), por lo que la caida de capacidad especifica de la cuantizacion a 4 bits solo puede estimarse a partir de las metricas de KL y top-1.

## Requisitos de hardware

- VRAM/memoria estimada: aproximadamente 5,14 GB de pesos en 4 bits, mas la sobrecarga de cache KV y buffers de ejecucion; en memoria unificada de Apple Silicon, un Mac con 16 GB es el minimo practico y 24-32 GB deja margen para contextos largos.
- GPU recomendadas: no aplica GPU NVIDIA; la libreria `mlx-lm` esta disenada para Apple Silicon (series M1, M2, M3, M4 y M3/M4 Pro/Max/Ultra). Para usarlo en GPU CUDA habria que convertir los pesos a otro formato, algo no documentado en la informacion disponible.
- Cabe en GPU de consumo: si, en Apple Silicon de gama alta (M-series con 16 GB o mas de memoria unificada). No se documenta ejecucion en RTX 4090 u otras GPU de consumo x86.
- Opciones de despliegue: exclusivamente `mlx-lm` segun la model card (`mlx_lm.generate`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI en la informacion disponible (son formatos/backends distintos a MLX).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento documentado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| hletrd/Qwen3.5-9B-Uncensored-MLX-4bit | 9B (no verificado) | No disponible | KL 0,0764 / top-1 87,47% (vs BF16 base) | Apache 2.0 | MLX, repo de 5,2 GB |
| Qwen/Qwen3.5-9B | 9B (no verificado) | No disponible | Base de referencia; MMLU 69,93%, GSM8K 81,88% (8-bit des-cuantizado) | Apache 2.0 | BF16 original de Qwen |
| hletrd/Qwen3.5-9B-Uncensored-MLX-8bit | 9B (no verificado) | No disponible | MMLU 69,80%, GSM8K 82,87% strict | Apache 2.0 | MLX 8-bit |
| hletrd/Qwen3.5-9B-Uncensored | 9B (no verificado) | No disponible | HarmBench-200 0,5% (BF16) | Apache 2.0 | BF16 |

La comparativa significativa es frente a su propio modelo base y a las otras builds del mismo autor; no hay datos sobre otros modelos abliterados comparables en la informacion disponible.

## Limitaciones y advertencias

- La abliteracion elimina el mecanismo de rechazo: el modelo respondera a peticiones que el base rechazaria, lo que implica riesgo de generar contenido danino, ilegal o sensible sin advertir. Su uso en produccion orientada a usuarios finales exige filtros externos.
- Riesgo de alucinacion: no hay tasas de alucinacion publicadas; al ser un modelo de 9B abliterado, es esperable un comportamiento similar al base en alucinacion factual, pero no se dispone de datos.
- Idioma: el campo `language` indica exclusivamente ingles; no hay datos de rendimiento en castellano ni en otros idiomas.
- Contexto: la longitud de contexto no esta documentada en la informacion disponible; las evaluaciones usan `max_len=8192`, lo que sugiere ese limite practico en la bateria de pruebas, pero no es una especificacion oficial.
- Cuantizacion: la build de 4 bits tiene KL de 0,0764 frente al BF16; se desconocen evaluaciones de 4 bits en MMLU/GSM8K, ya que las tablas de capacidad corresponden a la build de 8 bits.
- Licencia: Apache 2.0 permite uso comercial, pero el autor no emite ninguna garantia ni refuerza los terminos sobre contenido generado; el usuario debe asumir la responsabilidad por las salidas.
- Plataforma: dependencia de MLX restringe su uso a Apple Silicon; no hay soporte oficial para CUDA en la informacion disponible.
- Modo thinking: las metricas se publicaron con thinking desactivado; el comportamiento con thinking activado no esta documentado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hletrd/Qwen3.5-9B-Uncensored-MLX-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Pesos BF16 abliterados: https://huggingface.co/hletrd/Qwen3.5-9B-Uncensored
- Build MLX 8-bit: https://huggingface.co/hletrd/Qwen3.5-9B-Uncensored-MLX-8bit
- Documento de benchmarks dentro del repo: BENCHMARKS.md (enlace relativo al repositorio HF)
- Libreria de ejecucion: `mlx-lm` (pip install mlx-lm)
