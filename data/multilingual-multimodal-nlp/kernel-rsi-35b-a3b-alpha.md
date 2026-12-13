# Multilingual-Multimodal-NLP/Kernel-RSI-35B-A3B-Alpha

## Resumen

Kernel-RSI-35B-A3B-Alpha es un checkpoint alfa de ajuste fino (SFT) desarrollado por el grupo Multilingual-Multimodal-NLP a partir del modelo base Qwen3.6-35B-A3B. Su proposito concreto es la generacion y optimizacion de kernels de GPU mediante el uso de herramientas (tool calling), un dominio donde los modelos generalistas rinden de forma insuficiente sin entrenamiento especifico. La arquitectura declarada es `qwen3_5_moe`, un transformer de mezcla de expertos con 35.107 millones de parametros totales y un pipeline multimodal de imagen-texto a texto.

La relevancia de este checkpoint es doble. Por un lado, demuestra un flujo de entrenamiento con datos generados por un modelo profesor (trazas de sesiones con herramientas) sobre tareas de un benchmark de kernels. Por otro, el autor declara explicitamente una limitacion critica: el modelo fue entrenado con trayectorias del conjunto de test oficial de KernelGenBench, por lo que su puntuacion en ese test no constituye una medida de generalizacion independiente. Esta transparencia en la procedencia es el aspecto mas destacable de la publicacion.

El checkpoint corresponde al paso 500 de entrenamiento, se distribuye en BF16 (16 shards safetensors, 1.026 tensores, 70,2 GB de repositorio) y se publica bajo licencia Apache 2.0, heredada del modelo base. No se proporcionan datos sobre composicion del dataset de preentrenamiento del modelo base, idiomas soportados ni resultados de benchmarks estandar como MMLU o HumanEval.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `qwen3_5_moe` (transformer de mezcla de expertos, derivado de Qwen3.6-35B-A3B) |
| Parametros totales | 35.107.181.936 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (publicado en BF16; no se documentan variantes GGUF, AWQ ni GPTQ) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16, 16 shards, 1.026 tensores) |

## Arquitectura y entrenamiento

El modelo parte del checkpoint base Qwen3.6-35B-A3B, cuya arquitectura se registra como `qwen3_5_moe`, es decir, un transformer con capas de mezcla de expertos. El ajuste fino se realizo por supervisión (SFT) sobre 8.120 filas construidas a partir de 6.548 sesiones de un modelo profesor resueltas sobre tareas del conjunto de test oficial de KernelGenBench. El entrenamiento se ejecuto con un tamano de batch global de 16 sobre 128 GPU H20, y el checkpoint publicado corresponde al paso 500. La configuracion exportada registra compatibilidad con Transformers 5.16.0.

La innovacion metodologica del trabajo es el uso de trayectorias de profesor con herramientas para tareas de optimizacion de kernels, un enfoque de destilacion de comportamiento agentico en un dominio tecnico estrecho. El autor advierte que este checkpoint no es el modelo entrenado con trayectorias semilla: el corpus publico Kernel-RSI es un conjunto de datos separado. No se documentan tecnicas adicionales como RLHF, DPO, decodificacion especulativa ni atencion lineal.

## Capacidades

- Generacion y optimizacion de kernels de GPU, con enfasis en tareas de KernelGenBench.
- Uso de herramientas (tool calling) integrado en el flujo de trabajo de desarrollo de kernels.
- Razonamiento agentico multi-paso orientado a la resolucion de tareas de codigo.
- Procesamiento multimodal de imagen-texto a texto, heredado del pipeline del modelo base.
- Generacion de codigo en general, como capacidad derivada del modelo base Qwen3.6.
- Modo conversacional con plantilla de chat incluida en el checkpoint.
- Capacidades multilingues: no documentadas en la informacion disponible.

## Casos de uso

- Optimizacion de kernels CUDA en investigacion: el modelo puede proponer variantes de kernels y evaluarlas mediante el entorno de herramientas, adecuado por su entrenamiento especifico en tareas de KernelGenBench.
- Reproduccion de experimentos de destilacion agentica: sirve como referencia para estudiar como se comporta un SFT sobre trazas de profesor en dominios tecnicos estrechos.
- Generacion de codigo asistida en pipelines de desarrollo: puede integrarse en flujos con tool calling para proponer y validar parches de codigo de bajo nivel.
- Estudio de contaminacion de benchmarks: su procedencia documentada lo convierte en un caso util para analizar el impacto de entrenar sobre el conjunto de test en las metricas reportadas.
- Prototipado de agentes de codigo: la plantilla de chat y el soporte de herramientas permiten construir agentes de un solo dominio con validacion externa.
- Analisis multimodal de documentacion tecnica: al heredar el pipeline image-text-to-text, puede procesar capturas de perfiles de rendimiento o diagramas junto con texto.
- Evaluacion comparativa de estrategias de SFT: util para investigadores que comparan ajuste fino con trayectorias de profesor frente a otros regimenes de entrenamiento.

## Benchmarks y rendimiento

| Benchmark | Resultado | Notas |
|---|---|---|
| KernelGenBench (test oficial, 207 tareas) | 147/207 (71,01 %) | Combina la ejecucion original (111 correctas) y un re-test dirigido de reparacion (36 correctas adicionales); 59 incorrectas y 1 sin puntuar. No es una evaluacion completa y fresca de las 207 tareas. |
| Generalizacion independiente | no disponible | El modelo fue entrenado con trayectorias del test oficial, por lo que la cifra anterior no mide generalizacion. |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El suplemento publico de evaluacion del corpus semilla no reproduce el resultado de 147/207.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 70,2 GB de pesos mas asignaciones de runtime; se recomienda un minimo de 80 GB por GPU o reparto multi-GPU con `device_map="auto"`.
- GPU recomendadas: H100 de 80 GB, A100 de 80 GB; el entrenamiento se realizo con 128 GPU H20.
- GPU de consumo: no cabe en tarjetas consumer de 24 GB en BF16; no se documentan cuantizaciones que lo permitan.
- Opciones de despliegue: `transformers` (version que soporte `qwen3_5_moe`, la configuracion exportada registra 5.16.0) con PyTorch y Accelerate. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. La inferencia en GPU no se volvio a ejecutar como parte de esta publicacion.
- Requisito adicional: la recoleccion de tareas de kernels exige el entorno de herramientas y un evaluador de GPU compatible; los pesos por si solos no proporcionan estos servicios.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kernel-RSI-35B-A3B-Alpha | 35,1 B (MoE) | no disponible | SFT para kernels de GPU con herramientas | Apache 2.0 | Hugging Face, 34 descargas |
| Qwen3.6-35B-A3B (base) | 35,1 B (MoE) | no disponible | Modelo generalista multimodal | Apache 2.0 (segun modelo base) | Hugging Face |
| Alternativas especializadas en kernels | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparables entre estos modelos en la informacion proporcionada; la comparativa se limita a parametros, licencia y disponibilidad.

## Limitaciones y advertencias

- Contaminacion del benchmark: el modelo se entreno con trayectorias del conjunto de test oficial de KernelGenBench; la puntuacion de 147/207 no debe presentarse como rendimiento en datos no vistos.
- Resultado no reproducido de forma integral: la cifra combina una ejecucion original con fallos de API y un re-test dirigido; no existe una evaluacion completa y fresca de las 207 tareas.
- El suplemento de evaluacion publico corresponde a otro corpus y no reproduce el resultado reportado.
- Estado alfa: es un checkpoint intermedio (paso 500), no una version final ni el modelo entrenado con trayectorias semilla.
- Dependencia del entorno: las tareas de kernels requieren herramientas externas y un evaluador de GPU compatible que no se distribuyen con los pesos.
- Riesgo de alucinacion en codigo de bajo nivel: no se documentan tasas de error fuera del benchmark citado.
- Idiomas y sesgos: no se documentan idiomas soportados ni evaluaciones de sesgo.
- Licencia: Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre el rendimiento en produccion ni sobre la independencia de los resultados reportados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Multilingual-Multimodal-NLP/Kernel-RSI-35B-A3B-Alpha
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Codigo: https://github.com/CSJianYang/Industrial-Coder/tree/main/Kernel/Kernel-RSI
- Coleccion: https://huggingface.co/collections/Multilingual-Multimodal-NLP/kernel-rsi-6b18ed1b329e0d1964614547
- Dataset Kernel-RSI: https://huggingface.co/datasets/Multilingual-Multimodal-NLP/Kernel-RSI
- Suplemento de evaluacion: https://huggingface.co/datasets/Multilingual-Multimodal-NLP/Kernel-RSI/tree/main/evaluation
- Procedencia del entrenamiento: TRAINING_PROVENANCE.json (en el repositorio del modelo)
