# IteraCompute/sabi-noema-1.5-NVFP4

## Resumen

sabi-noema-1.5-NVFP4 es la cuantizacion en precision mixta NVFP4 (W4A16) del modelo multimodal sabicap/sabi-noema-1.5, un VLM de 27.000 millones de parametros orientado a programacion agentica y uso de herramientas, desarrollado por IteraCompute sobre la base de Qwen3.8-27B. El modelo original emplea la arquitectura Qwen3_5ForConditionalGeneration, con 64 capas hibridas (48 Gated DeltaNet y 16 Full-Attention) y un codificador de vision de 333 tensores, y esta afinado para tareas de codigo, razonamiento multi-paso y tool calling.

La relevancia de esta version cuantizada reside en la reduccion de huella de memoria: pasa de 50,96 GiB en BF16 a 18,39 GiB (-63,9%), lo que permite desplegar un modelo de 27B en una unica GPU consumer de 24-32 GB como la RTX 5090, la RTX 4090 o una L4. IteraCompute cuantiza las 400 proyecciones lineales 2D con NVFP4 E2M1 (group_size=16) y escalas FP8-E4M3, manteniendo en BF16 nativo los modulos sensibles (compuertas de estado Gated DeltaNet, codificador de vision, embeddings, lm_head y normalizaciones) para preservar la fidelidad. Se distribuye bajo licencia Apache-2.0 con pesos en safetensors y soporte para vLLM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido Qwen3_5ForConditionalGeneration (48 capas Gated DeltaNet + 16 capas Full-Attention, 64 capas en total) con codificador de vision |
| Parametros totales | 27B (modelo base Qwen3.8-27B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | NVFP4 E2M1 (W4A16, group_size=16, escalas FP8-E4M3, weight_global_scale en FP32); modulos sensibles en BF16/FP32 nativo |
| Idiomas soportados | Ingles, chino, multilingue |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (compressed-tensors), 5 shards, 1.984 tensores, 18,39 GiB |

## Arquitectura y entrenamiento

El modelo base sabi-noema-1.5 es un fine-tune agentico de Qwen3.8-27B con arquitectura hibrida de atencion: 48 capas Gated DeltaNet (atencion lineal recurrente con compuertas de estado) combinadas con 16 capas de atencion completa, mas un codificador de vision de 333 tensores (model.visual.*). Esta combinacion busca reducir el coste computacional en contextos largos manteniendo capacidad de recuperacion de informacion. El modelo esta especializado en programacion agentica, uso de herramientas y razonamiento multi-paso, y soporta entrada image-text-to-text.

La cuantizacion NVFP4 de IteraCompute se aplica sobre las 400 proyecciones lineales 2D mediante cuantizacion en streaming desde el commit fijado 5124b31c9d04218c82623a0bd963a4db5e16ef99, con validacion estructural previa (scripts/validate_artifact.py), SHA256SUMS y registro quantization-run.json. Se preservan en BF16/FP32 nativo las 48 compuertas de estado Gated DeltaNet (in_proj_a, in_proj_b, conv1d, A_log, dt_bias), los 333 tensores del codificador de vision, los 248K embed_tokens, lm_head, QK-Norms y todas las RMSNorms. El resultado es una fidelidad media de peso de 20,461 dB SQNR (minimo 20,43 dB, RMSE aproximado de 9,48%). No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se empleo RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento multi-paso orientado a tareas agenticas.
- Generacion de codigo y asistencia de programacion en entornos de desarrollo.
- Tool calling y function calling para integracion en pipelines de agentes.
- Razonamiento agentico con planificacion y ejecucion de pasos encadenados.
- Capacidades multimodales de entrada image-text-to-text: interpretacion de imagenes, capturas de interfaz y diagramas.
- Soporte multilingue con enfasis en ingles y chino.
- Modo de atencion hibrida que combina atencion lineal recurrente (Gated DeltaNet) con atencion completa.
- Capacidad de inspeccion de UI y contexto visual para tareas de programacion asistida.

## Casos de uso

- Asistente de programacion en produccion: el modelo puede generar y revisar codigo, invocar herramientas y encadenar pasos de razonamiento, integrándose en pipelines de CI/CD o en IDE mediante vLLM con tool calling, gracias a su fine-tune agentico y su soporte de function calling.
- Agente autonomo de resolucion de tareas: con 64 capas hibridas y atencion lineal en 48 de ellas, es adecuado para bucles multi-paso con historial largo donde el coste de atencion cuadratica seria prohibitivo.
- Inspeccion visual de interfaces y capturas: al conservar el codificador de vision en BF16 nativo, puede analizar screenshots de UI, diagramas o imagenes de errores para asistir en depuracion y desarrollo frontend.
- Atencion al cliente tecnica multilingue: soporta conversaciones multi-turno en ingles, chino y otros idiomas, con capacidad de invocar APIs de backend mediante tool calling para consultar estado de pedidos o tickets.
- Automatizacion de tareas de oficina con vision: extraccion de informacion de documentos escaneados o capturas y generacion de respuestas estructuradas, aprovechando la entrada image-text-to-text.
- Despliegue en infraestructura limitada: al ocupar 18,39 GiB, puede servirse en una unica RTX 4090 o L4 para prototipado, demos internas o entornos de desarrollo sin acceso a GPUs de 80 GB.
- Evaluacion de agentes y benchmarking interno: util como modelo de referencia cuantizado para comparar fidelidad NVFP4 frente a BF16 en tareas de codigo y tool use.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente reporta metricas de fidelidad de cuantizacion:

| Metrica | Valor |
|---|---|
| Mean Linear SQNR | 20,461 dB |
| Min SQNR | 20,43 dB |
| RMSE aproximado | 9,48% |
| Tamano del checkpoint | 18,39 GiB (vs 50,96 GiB BF16, -63,9%) |

## Requisitos de hardware

- VRAM estimada para inferencia: 18,39 GiB de pesos; con overhead de KV cache y activaciones se recomienda una GPU de 24-32 GB.
- GPU recomendadas: 1x RTX 5090 (32 GB), 1x RTX 4090 (24 GB), 1x L4 (24 GB). El modelo base BF16 requiere 1x A100/H100 de 80 GB o 2x GPU de 32-48 GB.
- Cabe en GPU consumer: si, en RTX 5090 y RTX 4090. La variante NVFP4 esta optimizada para NVIDIA Blackwell (RTX 5090, PRO 6000, B200); para Hopper/Ampere con Marlin o AMD ROCm se recomienda la hermana MXFP4.
- Opciones de despliegue: vLLM (libreria declarada, con soporte compressed-tensors y NVFP4), ecosistema compatible con compressed-tensors. No se mencionan llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tamano en disco | Licencia | Notas |
|---|---|---|---|---|---|
| IteraCompute/sabi-noema-1.5-NVFP4 | 27B | No disponible | 18,39 GiB | Apache-2.0 | NVFP4 W4A16, SQNR 20,461 dB, orientado a Blackwell |
| IteraCompute/sabi-noema-1.5-MXFP4 | 27B | No disponible | 17,68 GiB | Apache-2.0 | MXFP4 group_size=32, SQNR 18,956 dB, compatible con Blackwell, Marlin y ROCm |
| sabicap/sabi-noema-1.5 (BF16) | 27B | No disponible | 50,96 GiB | Apache-2.0 | Modelo base sin cuantizar, requiere 80 GB o multi-GPU |

## Limitaciones y advertencias

- La cuantizacion a 4 bits introduce perdida de fidelidad (RMSE aproximado de 9,48% en pesos); aunque los modulos sensibles se preservan en BF16, el rendimiento en tareas de codigo y razonamiento puede degradarse frente al modelo BF16.
- La variante NVFP4 esta optimizada para NVIDIA Blackwell; en arquitecturas Hopper, Ampere o AMD el soporte puede ser limitado o inexistente, en cuyo caso debe usarse la variante MXFP4.
- El modelo base es un fine-tune agentico de Qwen3.8-27B; hereda los sesgos y riesgos de alucinacion del modelo original, no documentados en la informacion disponible.
- La longitud de contexto no esta especificada en la model card; debe verificarse antes de planificar cargas con historiales largos.
- El soporte multilingue se declara con enfasis en ingles y chino; el rendimiento en castellano no esta documentado.
- Licencia Apache-2.0: permite uso comercial con atribucion y sin restricciones copyleft, pero debe revisarse el cumplimiento de las condiciones de la licencia del modelo base.
- El recuento de descargas y likes es cero en el momento de la consulta, lo que indica un artefacto reciente y sin validacion comunitaria extensa.
- No hay benchmarks publicados que permitan verificar el impacto real de la cuantizacion en tareas de codigo, tool calling o vision.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/IteraCompute/sabi-noema-1.5-NVFP4
- Modelo base: https://huggingface.co/sabicap/sabi-noema-1.5
- Variante MXFP4: https://huggingface.co/IteraCompute/sabi-noema-1.5-MXFP4
- Coleccion de cuantizaciones FP4 de IteraCompute: https://huggingface.co/collections/IteraCompute/nvfp4-and-mxfp4-open-weight-quantizations-6b17b7402d966c3919ccd775
- Sitio de IteraCompute: https://iteracompute.com/models/
- IteraBot Desktop: https://iteracompute.com/harness/
