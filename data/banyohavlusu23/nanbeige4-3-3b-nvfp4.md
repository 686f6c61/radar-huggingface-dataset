# banyohavlusu23/Nanbeige4.3-3B-NVFP4

## Resumen
Nanbeige4.3-3B-NVFP4 es una cuantizacion de 4 bits en formato NVFP4 del modelo Nanbeige4.3-3B, desarrollado originalmente por Nanbeige y cuantizado por el usuario banyohavlusu23 mediante llm-compressor con el formato compressed-tensors. El objetivo es reducir el peso del modelo (3,8 GB de repositorio frente a los aproximadamente 8 GB en bf16) para permitir su despliegue eficiente en GPUs NVIDIA Blackwell, como las RTX de la serie 50 y la B200, manteniendo pesos y activaciones en 4 bits.

El modelo base es un transformer decoder-only de aproximadamente 4.170 millones de parametros segun los pesos safetensors, orientado a generacion de texto conversacional en ingles y chino. Esta version cuantizada esta pensada para servirse con vLLM o SGLang usando el flag trust-remote-code, y esta publicada bajo licencia Apache 2.0.

La relevancia de esta ficha radica en que se trata de una cuantizacion muy reciente (diciembre de 2026) sin descargas ni validacion comunitaria, por lo que conviene tratarla como experimental. La informacion publicada por el autor es minima: no detalla el proceso de calibracion, el numero de tokens de contexto soportado tras la cuantizacion ni resultados de evaluacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base Nanbeige4.3-3B); cuantizacion NVFP4 con compressed-tensors |
| Parametros totales | 4.169.800.704 (segun safetensors) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | NVFP4 (4 bits en pesos y activaciones), formato de 8 bits declarado en los tags del repositorio |
| Idiomas soportados | Ingles y chino |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (compressed-tensors), compatible con transformers; requiere trust-remote-code |

## Arquitectura y entrenamiento
El modelo base Nanbeige4.3-3B es un transformer decoder-only de la familia Nanbeige, con unos 4.170 millones de parametros almacenados. Esta version concreta no reentrena el modelo: aplica cuantizacion post-entrenamiento en formato NVFP4 (4 bits para pesos y activaciones) usando llm-compressor y el formato compressed-tensors, disenado para kernels de vLLM y SGLang en hardware Blackwell.

No se dispone de informacion sobre el dataset de calibracion empleado en la cuantizacion, el numero de muestras, ni sobre el proceso de entrenamiento original del modelo base (tokens, composicion del corpus, RLHF o DPO). Tampoco se documentan innovaciones tecnicas adicionales mas alla del propio esquema de cuantizacion FP4.

## Capacidades
- Generacion de texto conversacional en ingles y chino.
- Razonamiento y respuesta a instrucciones heredadas del modelo base Nanbeige4.3-3B.
- Integracion con transformers mediante carga con trust-remote-code.
- Servicio de inferencia con vLLM y SGLang a traves de kernels NVFP4.
- Ejecucion en GPUs NVIDIA Blackwell (RTX serie 50, B200) aprovechando la aceleracion FP4.
- Soporte de tool calling, agentes, vision o audio: no disponible en la informacion publicada.

## Casos de uso
- Servicio de chat en produccion sobre GPU Blackwell: desplegar con `vllm serve` para atender conversaciones multi-turno en ingles y chino con un consumo de memoria reducido gracias a los pesos de 4 bits.
- Prototipado en estaciones de trabajo con RTX serie 50: ejecutar el modelo localmente para pruebas de generacion de texto sin necesidad de GPUs de centro de datos.
- Evaluacion de pipelines de cuantizacion FP4: usar este repositorio como referencia para comparar calidad y latencia frente al modelo base en bf16.
- Backend de asistentes bilingues: atender consultas en ingles y chino en aplicaciones de soporte o documentacion tecnica.
- Experimentacion academica con compressed-tensors: validar la integracion de checkpoints NVFP4 en vLLM y SGLang dentro de flujos de investigacion.
- Despliegue en entornos con memoria limitada: el tamano de repositorio de 3,8 GB facilita alojar el modelo junto con otros servicios en la misma GPU.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada: el repositorio ocupa 3,8 GB en disco; en inferencia hay que sumar el cache KV y overhead del runtime, por lo que se estima un consumo en torno a 5-7 GB, aunque no hay cifras oficiales publicadas.
- GPU recomendadas: NVIDIA Blackwell, es decir, RTX serie 50 (por ejemplo RTX 5090) y B200, que son las que soportan kernels NVFP4 en vLLM y SGLang.
- Compatibilidad con GPUs consumer: si, en principio en las RTX de la serie 50; no se garantiza en generaciones anteriores (Ada, Ampere) al no disponer de soporte nativo FP4.
- Opciones de despliegue: vLLM (`vllm serve ... --trust-remote-code`) y SGLang segun la model card; llama.cpp u Ollama no estan indicados para este formato.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nanbeige4.3-3B-NVFP4 | 4.170 M | No disponible | NVFP4 (4 bits) | Apache 2.0 | Hugging Face, vLLM/SGLang |
| Nanbeige4.3-3B (base) | 4.170 M | No disponible | bf16 | Apache 2.0 | Hugging Face, transformers |
| Otras cuantizaciones del mismo base (GGUF/AWQ) | 4.170 M | No disponible | Variable | Apache 2.0 | No disponible en la informacion consultada |

## Limitaciones y advertencias
- Cuantizacion muy reciente y sin descargas ni likes: no hay evidencia comunitaria de calidad ni de estabilidad en produccion.
- La cuantizacion FP4 puede degradar la precision respecto al modelo base en tareas de razonamiento o generacion larga; no se han publicado evaluaciones que lo cuantifiquen.
- Requiere hardware Blackwell para aprovechar los kernels NVFP4; en GPUs anteriores el rendimiento o la compatibilidad no estan garantizados.
- Necesita trust-remote-code, lo que implica ejecutar codigo personalizado del repositorio; conviene auditar el codigo antes de desplegarlo.
- Idiomas limitados a ingles y chino; el rendimiento en castellano no esta documentado.
- Riesgo de alucinacion inherente a los modelos generativos de este tamano; no hay datos especificos publicados.
- Sesgos: no disponible en la informacion proporcionada.
- La licencia Apache 2.0 permite uso comercial, pero el autor de la cuantizacion no ofrece garantias ni soporte.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/banyohavlusu23/Nanbeige4.3-3B-NVFP4
- Modelo base: https://huggingface.co/Nanbeige/Nanbeige4.3-3B
