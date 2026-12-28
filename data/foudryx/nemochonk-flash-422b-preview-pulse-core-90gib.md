# foudryx/NemoChonk-Flash-422B-Preview-Pulse-Core-90GiB

## Resumen

NemoChonk-Flash-422B-Preview-Pulse-Core-90GiB es una cuantización de alta compresión creada por el usuario foudryx sobre el checkpoint en vista previa mistralai/NemoChonk-Flash-422B-A24B-Preview de Mistral. Se distribuye como un paquete autocontenido de 89,82 GiB (96,44 GB) con la torre de visión incluida, que empaqueta un modelo de mezcla de expertos de 422 000 millones de parámetros totales y 24 000 millones activos en 88,24 GiB solo de texto.

Su relevancia radica en que el modelo se sirve con el runtime propietario pulse-runtime (versión 2.44.0) sobre una única GPU NVIDIA de 16 GB, con un consumo medido de 13,83 GiB en reposo y 14,32 GiB en pico, mediante gestión de expertos en caliente (k-hot) y desalojo a RAM o SSD. Además, cubre un contexto de 64K con 16 GB de KV en INT8 y hasta 128K con 24–96 GB.

El autor advierte que la ejecución extremo a extremo en GPU física de las funciones de visión, HMLM y 128K disperso de la versión 2.44.0 no se ha verificado todavía; las cifras de perplejidad y VRAM proceden de una línea base de texto a 4K en una RTX 4060 Ti de 16 GB. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (texto y visión), 92 capas, 512 expertos por capa |
| Parametros totales | 422B |
| Parametros activos | 24B |
| Longitud de contexto | 64K (16 GB KV INT8) / 128K (24–96 GB KV INT8) según configuración de servicio |
| Tipos de cuantizacion | Paquete cuantizado propietario (slabs sin pérdida; evaluación BF16 frente a slabs sin comprimir con delta de 4,2e-5 a 23 tokens y 3,8e-5 a 128 tokens); baseline MXFP4 citado como referencia |
| Idiomas soportados | no disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (licencia "other") |
| Formato de pesos | Paquete propietario de pulse-runtime (slabs cuantizados), no safetensors ni GGUF estándar |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con 92 capas y 512 expertos por capa, de 422B parámetros totales y 24B activos, con capacidades multimodales mediante una torre de visión de 30 capas de tipo Pixtral (1,58 GiB empaquetada). Incluye un índice disperso nativo de Mistral 5 denominado Lightning Indexer, con dsa.topk = 2048, que el runtime explota en modo sparse_topk para el contexto largo.

El proceso de entrenamiento no está documentado en la información disponible. La model card sí detalla el trabajo de cuantización: el paquete lossless slab reduce los expertos de 91,21 GB a 84,51 GB (un 7,35 % menos) y conserva una perplejidad de 5,1773 a 23 tokens y 3,1271 a 128 tokens en la evaluación WT2. Una prueba de control negativo con una slab corrupta elevó la perplejidad a 34 716,1, lo que respalda la integridad de la decodificación. La versión 2.44.0 añade kernels Triton sparse con H_Q=32 y H_IDX=8, verificados con coseno de 0,999997.

## Capacidades

- Generación de texto y conversación multirrondo mediante servidor HTTP compatible con /v1/chat/completions.
- Visión y texto-a-imagen: torre Pixtral de 30 capas expuesta en /v1/vision, con prueba de humo a 336×336 que produce salidas finitas de 144×5632 sin VRAM residual en GPU.
- Razonamiento de contexto largo (64K con 16 GB; 128K con 24–96 GB) mediante el índice disperso top-k = 2048 y caché KV INT8.
- Memoria persistente de sesiones HMLM de hasta 1M mediante rutas /v1/memory/* con archivos .l24kv y PQC.
- Servicio en un solo endpoint unificado de visión y chat multimodal.
- Conversación interactiva en terminal con la opción --cli.
- Capacidad de tool calling y de agentes: no disponible en la información proporcionada.
- Idiomas soportados: no disponible.

## Casos de uso

- Asistente conversacional con visión en GPU de gama consumidora: la combinación de torre Pixtral y 16 GB de VRAM permite desplegar un modelo de 422B con entrada de imagen en una RTX 4060 Ti, adecuado para prototipos y demos locales mediante Open WebUI o LM Studio.
- Procesamiento de documentos largos: la ventana de 64K–128K y la memoria de sesiones HMLM de 1M permiten analizar informes, expedientes y contratos extensos manteniendo el estado entre consultas.
- Servicio de inferencia en estación de trabajo con GPU de 96 GB: en una RTX PRO 6000 de 96 GB el runtime encaja unos 400 de los 512 expertos en VRAM y transmite los fallos de caché, lo que la hace útil para cargas de mayor concurrencia.
- Pruebas de cuantización e investigación sobre MoE: el paquete expone mecanismos medibles (perplejidad WT2, delta BF16, control negativo) que sirven para auditar métodos de compresión de expertos.
- Implantación en entornos con RAM abundante: con 128 GB de host y el modo --expert-io ram, el modelo se precarga en RAM al arranque y reduce el tráfico a SSD, útil para laboratorios con almacenamiento lento.
- Integración en servidores HTTP propios: las rutas compatibles con OpenAI permiten conectar clientes existentes (curl, LM Studio, Open WebUI) sin reescribir el cliente.

## Benchmarks y rendimiento

Las métricas publicadas son de perplejidad y consumo de memoria, no de benchmarks académicos estándar.

| Métrica | Valor |
|---|---|
| Tamaño en disco (texto / con visión) | 88,24 / 89,82 GiB (94,74 / 96,44 GB) |
| VRAM lista / pico en GPU de 16 GB | 13,83 / 14,32 GiB (k_hot=28) |
| Perplejidad WT2-23 (N=23 tokens) | 5,1773 (0 NaN); baseline MXFP4 sin cuantizar: 3,6000 |
| Perplejidad WT2-128 (N=128 tokens) | 3,1271 (0 NaN) |
| Control negativo (slab corrupta) | 34 716,1 |
| Delta BF16 frente a slabs sin comprimir | 4,2e-5 (23 tokens) y 3,8e-5 (128 tokens) |
| Prueba de humo de visión (336×336) | salida finita 144×5632, 0,00 MiB de VRAM residual |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM mínima medida: 13,83 GiB en reposo y 14,32 GiB de pico en una RTX 4060 Ti de 16 GB con k_hot=28 y --expert-io auto.
- GPU recomendadas: RTX 4060 Ti 16 GB (medida); RTX PRO 6000 de 96 GB (calculada, no verificada en hardware); cualquier GPU NVIDIA CUDA sm_75–sm_120 con 16 GB o más.
- RAM de sistema: modo direct en menos de 48 GB, modo mmap entre 48 y 96 GB; con 128 GB o más, modo --expert-io ram con precarga de unos 98 GiB en host.
- El modelo no cabe residente al 100 % en una GPU de 96 GB: los pesos densos (8,13 GiB) más los bancos de expertos completos (97,77 GiB) suman 105,90 GiB antes de caché KV y espacios de trabajo.
- Despliegue: exclusivamente mediante pulse-runtime 2.44.0 (rueda para Windows x86_64 y Linux manylinux x86_64); no hay soporte de vLLM, llama.cpp, Ollama ni TGI en la documentación.
- Dependencias: PyTorch con índice cu130 (verificado en Windows con Python 3.11.9 y 3.14.7), triton-windows solo en Windows; en Linux, Triton viene incluido en PyTorch CUDA.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NemoChonk-Flash-422B-Preview-Pulse-Core-90GiB | 422B totales / 24B activos | 64K–128K | mistral-5-ecosystem-open-weight-license | Paquete de 96,44 GB, pulse-runtime |
| mistralai/NemoChonk-Flash-422B-A24B-Preview | 422B totales / 24B activos | no disponible | no disponible | Checkpoint base en Hugging Face |
| Otras construcciones ternarias de texto solo de 105,17 GB | no disponible | no disponible | no disponible | Citadas en la model card como referencia de tamaño |

No se dispone de datos de rendimiento de los modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Es un checkpoint Preview de Mistral: el autor advierte de que pueden aparecer pesos finales actualizados y que esta versión refleja estrictamente los pesos preliminares.
- La ejecución extremo a extremo en GPU física de la visión, el HMLM y el contexto 128K disperso de la versión 2.44.0 no está verificada, aunque las rutas HTTP pasan pruebas de contrato en CPU.
- El runtime es propietario y no habitual: no hay soporte documentado en vLLM, llama.cpp, Ollama ni TGI, lo que limita la portabilidad.
- El despliegue requiere entrada y salida de expertos desde RAM o SSD cuando el modelo no cabe en VRAM, con el impacto en latencia que ello implica y con requisitos de almacenamiento NVMe.
- Riesgo de alucinación: no disponible en la información proporcionada.
- Sesgos e idiomas soportados: no disponible.
- La licencia mistral-5-ecosystem-open-weight-license impone condiciones de uso comercial que deben consultarse en el archivo LICENSE.md antes de producción; no se detallan en la información disponible.
- El repositorio tiene 0 descargas y 0 likes, sin evidencia de comunidad ni validación externa.
- Los resultados publicados se limitan a perplejidad y consumo de memoria; no hay evidencias de calidad en tareas de razonamiento, código o matemáticas.

## Enlaces

- Hugging Face: https://huggingface.co/foudryx/NemoChonk-Flash-422B-Preview-Pulse-Core-90GiB
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Flash-422B-A24B-Preview
- Licencia: LICENSE.md en el repositorio del modelo
