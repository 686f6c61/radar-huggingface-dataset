# itlabsofficial/gazi-core-qwen4-35b

## Resumen

Gazi Core Qwen 4 35B es un modelo de lenguaje multimodal distribuido por el usuario de Hugging Face itlabsofficial bajo el paraguas de IT Labs AI. Se presenta como una variante de tipo Mixture of Experts (MoE) con 35.000 millones de parametros totales y 3.000 millones activos, construida sobre una base denominada Qwen 4 y empaquetada en un contenedor propietario con extension `.gazi`, firmado criptograficamente con Ed25519. El modelo se distribuye bajo licencia Apache 2.0 y el repositorio ocupa 19,6 GB.

La propuesta del autor se centra en la inferencia local eficiente: el paquete incluye kernels CUDA fusionados (`q4_cuda`), Dynamic RoPE, cache KV INT8 dispersa, un codificador de vision ViT que se ejecuta en CPU sin consumo de VRAM, decodificacion especulativa MTP y offloading de embeddings posicionales (PLE) a NVMe. Segun la model card, el modelo alcanza entre 44,4 y 53,6 tokens por segundo en una RTX 3050 de portatil con 6 GB de VRAM y 16 GB de RAM, con una ventana de contexto configurable entre 64K y 1,5M de tokens.

Es relevante por su enfoque en hardware de consumo: propone ejecutar un MoE de 35B con vision y contexto muy largo en GPUs de gama baja mediante tecnicas de compresion y offloading. No obstante, la informacion publicada es escasa y poco convencional: no hay pipeline declarado, no se listan idiomas y los detalles tecnicos provienen unicamente de la model card del autor, sin verificacion independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts), transformer con atencion GQA y codificador de vision ViT |
| Parametros totales | 35B |
| Parametros activos | 3B |
| Longitud de contexto | 64K – 1.5M (preset configurable por el usuario) |
| Tipos de cuantizacion | INT8 para cache KV; kernels `q4_cuda` (cuantizacion de 4 bits en CUDA); no se detallan otros formatos |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Contenedor propietario `.gazi` (firmado con Ed25519); no se indica safetensors ni GGUF |

## Arquitectura y entrenamiento

La model card describe una arquitectura MoE con 35B de parametros totales y 3B activos, atencion GQA (grouped-query attention) y un codificador de vision ViT nativo que se ejecuta en CPU sin consumo de VRAM. Incorpora Dynamic RoPE, una cache KV INT8 dispersa y decodificacion especulativa MTP (multi-token prediction). El paquete incluye kernels CUDA fusionados propios (`q4_cuda`) y offloading de PLE a NVMe de 18,26 GiB, tecnicas orientadas a reducir el uso de memoria en GPUs de consumo.

No se proporcionan datos sobre el volumen de tokens de entrenamiento, la composicion del dataset, ni si hubo fases de RLHF, DPO o ajuste por instrucciones. Tampoco se detalla el proceso de destilacion o entrenamiento del codificador de vision. La informacion disponible se limita a la descripcion de las tecnicas de inferencia y al empaquetado del modelo.

## Capacidades

- Generacion de texto y razonamiento general sobre una base Qwen 4.
- Procesamiento multimodal de vision mediante un codificador ViT nativo que, segun el autor, no consume VRAM.
- Contexto largo configurable entre 64K y 1,5M de tokens, adecuado para documentos extensos.
- Decodificacion especulativa MTP para acelerar la generacion.
- Inferencia local en GPUs de consumo gracias a cuantizacion INT8/4 bits y offloading a NVMe.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Modo thinking explicito: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente local en portatil con GPU de 6 GB: el modelo esta disenado para ejecutarse en una RTX 3050 con 6 GB de VRAM a 44-53 tok/s, lo que permite desplegar un asistente conversacional completamente local sin depender de la nube.
- Analisis de documentos largos: con una ventana configurable de hasta 1,5M de tokens, puede procesar libros, expedientes o bases de codigo extensas en una sola pasada, aunque el rendimiento real en contextos maximos no esta documentado.
- Procesamiento de imagenes y texto combinados: el codificador ViT nativo permite tareas de descripcion de imagenes, extraccion de informacion de capturas o documentos escaneados sin coste adicional de VRAM.
- Prototipado de agentes con herramientas: si se confirma el soporte de tool calling, podria integrarse en flujos de automatizacion; no obstante, esta capacidad no esta documentada y requeriria validacion previa.
- Desarrollo en entornos con hardware limitado: equipos de investigacion sin acceso a A100/H100 pueden experimentar con un MoE de 35B gracias al modo de 4 GB de VRAM y al offloading a NVMe.
- Generacion de codigo asistida en IDE de escritorio: el autor distribuye un IDE de escritorio (Gazi AI Desktop) para Windows y Linux que integra el modelo, orientado a autocompletado y asistencia en programacion local.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente incluye metricas de rendimiento de inferencia medidas por el autor en una RTX 3050 de portatil con 6 GB de VRAM y 16 GB de RAM:

| Metrica | Valor declarado |
|---|---|
| Decodificacion con 6 GB VRAM | 44,4 – 53,6 tok/s |
| Decodificacion en contexto largo | 42 – 51 tok/s |
| Prefill GQA fusionado | 167,7 tok/s |
| Arranque en frio | 10,6 s |
| Modo de baja VRAM (4 GB) | 27 tok/s |
| Overhead de vision en VRAM | 0 MB |

No hay datos de MMLU, HumanEval, GSM8K ni de ninguna otra evaluacion de calidad.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 6 GB en el modo principal declarado; existe un modo de baja VRAM de 4 GB.
- RAM del sistema: 16 GB en la configuracion de referencia del autor.
- Almacenamiento: el repositorio ocupa 19,6 GB; el offloading de PLE a NVMe requiere 18,26 GiB adicionales de espacio en disco.
- GPU recomendadas: RTX 3050 de 6 GB (medida por el autor). No se documentan resultados en A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: si, segun el autor, en GPUs con 4-6 GB de VRAM.
- Opciones de despliegue: exclusivamente mediante Gazi AI Desktop (Windows y Linux) descargado de itlabsai.com o del repositorio `itlabsofficial/gazi-ai`. No se menciona compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 44,4-53,6 tok/s en decodificacion, 167,7 tok/s en prefill y 10,6 s de arranque en frio, segun mediciones del autor.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye comparaciones con otros modelos, y las caracteristicas del contenedor `.gazi` (formato propietario, kernels propios, firma Ed25519) dificultan una comparacion directa con alternativas estandar del ecosistema. Como referencia de categoria, un MoE de 35B con 3B activos se situaria en la liga de modelos como Qwen3-30B-A3B o Mixtral 8x7B, pero no se dispone de datos verificables para establecer una comparativa rigurosa.

## Limitaciones y advertencias

- Ausencia de benchmarks de calidad: no hay evaluaciones publicadas de MMLU, HumanEval, GSM8K ni de tareas multimodales, por lo que el rendimiento real del modelo es desconocido.
- Formato propietario: los pesos se distribuyen en un contenedor `.gazi` firmado, no en safetensors ni GGUF, lo que impide su uso con herramientas estandar como vLLM, llama.cpp u Ollama y ata el despliegue al software del autor.
- Dependencia de un unico proveedor: el uso requiere descargar Gazi AI Desktop desde itlabsai.com o el repositorio del autor; no hay integracion documentada con frameworks de terceros.
- Falta de transparencia en el entrenamiento: no se detallan datos de entrenamiento, composicion del dataset, ni procesos de alineacion (RLHF/DPO).
- Idiomas no declarados: se desconoce que lenguas soporta y con que calidad, lo que limita su uso en produccion multilingue.
- Metricas no verificadas: las cifras de rendimiento (tok/s, contexto de 1,5M) son declaraciones del autor sin validacion independiente.
- Riesgo de alucinacion y sesgos: no documentados; al no haber evaluaciones publicadas, no es posible estimar su magnitud.
- Contexto maximo de 1,5M: aunque se ofrece como preset, no se documenta la degradacion de calidad ni el coste de memoria en contextos extremos.
- Licencia Apache 2.0: permite uso comercial, pero la dependencia del contenedor propietario y del software de escritorio del autor puede introducir restricciones practicas no cubiertas por la licencia de los pesos.
- Repositorio sin traccion: 0 descargas y 0 likes en el momento de la consulta, lo que reduce la probabilidad de soporte comunitario o auditoria externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/itlabsofficial/gazi-core-qwen4-35b
- Web oficial y IDE de escritorio: https://itlabsai.com
- Paquetes del motor de escritorio: https://huggingface.co/itlabsofficial/gazi-ai
- Pesos hibridos Frankenstein: https://huggingface.co/itlabsofficial/frankenstein-35b-hybrid
- Repositorio GitHub: https://github.com/ITLABSofficial/gazi-ai
