# jackhan-amd/Nemotron-3-Super-120B-A12B-Quark-MXFP4

## Resumen

Nemotron-3-Super-120B-A12B-Quark-MXFP4 es una version cuantizada del modelo NVIDIA-Nemotron-3-Super-120B-A12B-BF16, publicada por el usuario jackhan-amd. Se trata de un checkpoint derivado en el que las 40.960 matrices de expertos enrutados del modelo MoE original se han cuantizado a OCP MXFP4 (W4A4) con redondeo al mas cercano mediante Quark 0.13, mientras que el resto de tensores conserva la precision del modelo fuente en BF16. El resultado es un repositorio de 81,7 GB con pesos en safetensors y metadatos de cuantizacion anadidos a la configuracion del modelo.

El modelo base es un MoE de NVIDIA con 120B parametros totales y 12B activos, disenado para generacion de texto y conversacion. La relevancia de esta publicacion radica en que permite evaluar el modelo original en hardware AMD ROCm con un formato de baja precision (MXFP4) que reduce el peso en memoria respecto al BF16 de origen. El autor indica explicitamente que el checkpoint se publica para evaluacion y que el soporte de despliegue, el rendimiento y la precision dependen del runtime y del hardware empleados.

Al tratarse de una cuantizacion derivada y no de un modelo entrenado desde cero, no hay informacion publicada sobre datos de entrenamiento, benchmarks ni evaluaciones de calidad de esta variante concreta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Nemotron H (MoE, tag `nemotron_h`), transformer con expertos enrutados |
| Parametros totales | 120B (segun el nombre del modelo base; el metadato del Hub indica 67.239.587.328 parametros de pesos completos) |
| Parametros activos | 12B (segun el nombre del modelo) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MXFP4 W4A4 (OCP Microscaling FP4) en las 40.960 matrices de expertos enrutados; resto de tensores en BF16 |
| Idiomas soportados | no disponible |
| Licencia | NVIDIA Nemotron Open Model License (nvidia-nemotron-open-model-license) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo base es un Mixture of Experts (MoE) de la familia Nemotron H de NVIDIA, con 120B parametros totales y 12B activos por token, lo que permite un coste de inferencia por token equivalente al de un modelo denso de ~12B. Esta variante no modifica la arquitectura: aplica cuantizacion MXFP4 (formato de 4 bits con escalas compartidas por bloque, definido en el estandar OCP Microscaling) a las 40.960 matrices de expertos enrutados, usando Quark 0.13 con redondeo al mas cercano (round-to-nearest). Los tensores restantes, incluidas las capas de atencion, embeddings y normalizaciones, mantienen la precision BF16 del checkpoint original.

La exportacion reemplaza los shards de pesos y su indice, y anade metadatos de cuantizacion de Quark a la configuracion del modelo. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo base empleo RLHF, DPO u otras tecnicas de alineamiento, ya que la model card de esta variante no los detalla.

## Capacidades

- Generacion de texto y conversacion multi-turno (pipeline `text-generation`, tag `conversational`).
- Razonamiento y resolucion de tareas complejas mediante el patron MoE con 12B parametros activos.
- Capacidad de ejecucion en hardware AMD ROCm gracias al formato MXFP4 y a las etiquetas `rocm` y `quark`.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Capacidades especiales (vision, audio, modo thinking): no disponible en la informacion proporcionada.

## Casos de uso

- Evaluacion de cuantizacion en ROCm: este checkpoint esta pensado para medir el impacto de MXFP4 W4A4 en la precision y el rendimiento del modelo base sobre GPUs AMD, comparando contra el BF16 de referencia.
- Investigacion de formatos de baja precision: permite estudiar el comportamiento de OCP MXFP4 en matrices de expertos MoE, un caso de uso poco cubierto en la literatura publica.
- Despliegue experimental en servidores AMD MI300X/MI325X: el formato MXFP4 reduce el peso en memoria frente a BF16 y encaja con las unidades de computo de baja precision de las GPUs AMD Instinct.
- Prototipado de asistentes conversacionales: el modelo puede usarse en entornos de desarrollo para generar respuestas en tareas de chat, siempre que se valide la calidad tras la cuantizacion.
- Generacion de codigo y texto tecnico en pipelines internos: el modelo base esta orientado a generacion de texto; en esta variante se usaria como banco de pruebas antes de adoptar una version cuantizada en produccion.
- Benchmarking de runtimes de inferencia: sirve para comparar vLLM, llama.cpp u otros motores con soporte MXFP4 sobre ROCm y medir throughput y latencia reales.
- Fine-tuning o destilacion sobre hardware AMD: al reducir el peso en memoria, facilita experimentos de adaptacion en GPUs con menos VRAM que las necesarias para el BF16 completo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que el rendimiento y la precision dependen del runtime y del hardware, sin aportar cifras.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 81,7 GB en disco, por lo que la inferencia requiere al menos ~82 GB de VRAM para cargar los pesos completos en MXFP4/BF16 mixto; con overhead de activaciones y KV cache, se recomienda contar con 96 GB o mas.
- GPUs recomendadas: AMD Instinct MI300X (192 GB HBM3) o MI325X, al ser el objetivo declarado del formato ROCm/MXFP4; en NVIDIA, H100 (80 GB) resulta justa y H200 (141 GB) o B200 son mas adecuadas.
- GPU de consumo: no cabe en GPUs consumer (RTX 4090 con 24 GB, RTX 5090 con 32 GB) sin tecnicas adicionales de offloading o cuantizacion mas agresiva, que no estan documentadas para este checkpoint.
- Opciones de despliegue: el autor no especifica runtimes compatibles; por el formato MXFP4 y las etiquetas `quark` y `rocm`, se espera soporte en motores con backend ROCm y cuantizacion MXFP4 (por ejemplo, vLLM con Quark). No hay confirmacion de soporte en llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nemotron-3-Super-120B-A12B-Quark-MXFP4 (este) | 120B totales / 12B activos | no disponible | MXFP4 W4A4 en expertos, BF16 en resto | NVIDIA Nemotron Open Model License | Hugging Face, 11 descargas |
| nvidia/NVIDIA-Nemotron-3-Super-120B-A12B-BF16 | 120B totales / 12B activos | no disponible | BF16 | NVIDIA Nemotron Open Model License | Hugging Face (modelo base oficial) |
| Alternativas MoE de ~120B (p. ej. Mixtral 8x22B) | 141B totales / 39B activos | 64K | BF16, GPTQ, AWQ, GGUF | Apache 2.0 | Hugging Face y multiples runtimes |

La comparativa con modelos de terceros es orientativa: no se han publicado datos de benchmarks de esta variante que permitan comparar calidad frente al modelo base ni frente a alternativas.

## Limitaciones y advertencias

- Checkpoint publicado solo para evaluacion: el autor advierte de que el soporte de despliegue, el rendimiento y la precision dependen del runtime y del hardware, y no garantiza resultados en produccion.
- Riesgo de degradacion por cuantizacion: la cuantizacion MXFP4 W4A4 de las matrices de expertos puede introducir perdida de precision frente al BF16 original; no hay evaluaciones publicadas que la cuantifiquen.
- Sin datos de benchmarks: no existen cifras de MMLU, HumanEval, GSM8K ni similares para esta variante, por lo que no se puede verificar su calidad.
- Idiomas no especificados: la model card no declara los idiomas soportados.
- Licencia restrictiva: la NVIDIA Nemotron Open Model License no es una licencia open source permisiva; es necesario revisar sus terminos antes de cualquier uso comercial.
- Sesgos y alucinacion: no hay informacion especifica sobre sesgos del modelo base ni sobre tasas de alucinacion en esta variante.
- Comunidad limitada: el repositorio tiene 11 descargas y 0 likes, sin issues ni discusion documentada, lo que reduce la probabilidad de encontrar soporte o correcciones.
- Contexto desconocido: no se ha publicado la longitud de contexto soportada, dato critico para planificar despliegues.

## Enlaces

- Hugging Face: https://huggingface.co/jackhan-amd/Nemotron-3-Super-120B-A12B-Quark-MXFP4
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3-Super-120B-A12B-BF16
- Licencia: https://www.nvidia.com/content/dam/en-zz/Solutions/license-agreements/enterprise-software/NVIDIA-Nemotron-Open-Model-License-12-12-25.pdf
