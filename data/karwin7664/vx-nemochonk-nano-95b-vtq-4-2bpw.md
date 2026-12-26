# karwin7664/VX-NemoChonk-Nano-95B-VTQ-4.2bpw

## Resumen

VX-NemoChonk-Nano-95B-VTQ-4.2bpw es una cuantizacion GGUF v3 de tipo VTQ 1.0 (Volta Tensor-Core Lattice Quantization), sin calibracion, del modelo base mistralai/NemoChonk-Nano-95B-A7B-Preview (Mistral 5 Nano Preview). Desarrollada por el usuario karwin7664 dentro del ecosistema Xceed (CUDAXceed, VoltaXceed, VTQ), esta pensada especificamente para GPUs NVIDIA Volta (sm_70: Tesla V100 y Titan V), una arquitectura que las herramientas de cuantizacion convencionales suelen dejar de lado.

El modelo base es un transformer MoE de 95.2B parametros totales y 6.7B activos, con 1M de tokens de contexto, multimodal (imagen-texto) y con soporte de decodificacion especulativa mediante una cabeza MTP de 3 tokens. La cuantizacion reduce el peso a 4.37 bits por peso (52.00 GB / 48.43 GiB en 3 shards) e incluye dos sidecars: la cabeza MTP (1.75 GB) y el codificador de vision Pixtral en BF16 sin perdida (3.34 GB).

Su relevancia actual radica en que permite ejecutar un MoE multimodal de ~95B en hardware Volta (por ejemplo, 4x V100-16GB o 2x V100-32GB) con una perdida de calidad cercana a la cuantizacion MXFP4 nativa del modelo original, algo que las cuantizaciones estandar (Q4_K_M, IQ4_XS) no ofrecen tan directamente para sm_70.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (mistral5): 40 bloques decodificadores, 28 capas MoE con 512 expertos enrutados por capa, capas de atencion GDP (32L) y DSA (8L), componentes SSM, 3-stream Wide Residual |
| Parametros totales | 95.2B (modelo base); el repo GGUF reporta 1.669.615.616 parametros en metadatos del Hub |
| Parametros activos | 6.7B (A7B) |
| Longitud de contexto | 1M tokens |
| Tipos de cuantizacion | VTQ 1.0 (VTQ_T4 up / VTQ_T4 down, bloques de 128 elementos, 4.37 bpw); Q8_0 para proyecciones densas BF16; F32/BF16 sin cuantizar para tensores sensibles (routing, control, SSM, norms) |
| Idiomas soportados | en, ko, fr, de, es, ja, zh |
| Licencia | mistral-5-ecosystem-open-weight-license (other) |
| Formato de pesos | GGUF v3 (3 shards principales) + sidecar MTP GGUF + sidecar Vision BF16 GGUF |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE con 95.2B parametros totales y 6.7B activos, disenado para 1M tokens de contexto. La arquitectura `mistral5` combina atencion GDP (32 capas) y DSA (8 capas), componentes SSM (ssm_conv1d, ssm_a, ssm_dt, ssm_alpha, ssm_beta), indexers y tensores de 3-stream Wide Residual, lo que lo aleja de un transformer denso clasico. El tokenizer es Tekken v15 con 262.144 tokens y 532.391 merges BPE, e incluye la plantilla de chat Mistral-v15-Reasoning.jinja.

La cuantizacion se realiza de forma directa desde los bloques OCP MXFP4 nativos del modelo base en GPUs Volta hacia bloques canonicos VTQ 1.0 de 128 elementos (VTQ_T4 up/down), con un SQNR medido de 22.31/22.31 dB respecto a la fuente MXFP4. Las proyecciones lineales densas en BF16 se mantienen en Q8_0 (media 45.28 dB), y los tensores de control, routing, indexacion, estado SSM y Wide Residual quedan sin cuantizar (F32 o BF16 segun el tensor). La conversion no requiere calibracion. No se dispone de informacion detallada sobre el dataset de entrenamiento ni sobre etapas de RLHF/DPO en la informacion proporcionada.

## Capacidades

- Generacion de texto conversacional en 7 idiomas (en, ko, fr, de, es, ja, zh).
- Razonamiento y modo pensamiento mediante la plantilla de chat Mistral-v15-Reasoning.jinja.
- Comprension de imagenes y texto (pipeline image-text-to-text) gracias al codificador de vision Pixtral en BF16.
- Decodificacion especulativa nativa con cabeza MTP (multi-token prediction) de 3 tokens, empaquetada como sidecar.
- Enrutamiento MoE con 512 expertos por capa y 6.7B parametros activos por token.
- Contexto de hasta 1M tokens para documentos largos y conversaciones extensas.
- Capacidades de codigo y matematicas inherentes al modelo base (no se detallan resultados especificos en la informacion disponible).

## Casos de uso

- Atencion al cliente multilingue: con 1M de contexto y soporte para 7 idiomas, el modelo puede gestionar conversaciones multi-turno extensas y documentacion de producto sin truncar el historial.
- Analisis de imagenes en documentos tecnicos: el sidecar de vision Pixtral permite extraer informacion de capturas, diagramas o paginas escaneadas junto con texto, en una unica llamada.
- Razonamiento sobre repositorios y documentos largos: el contexto de 1M tokens permite cargar codigo o especificaciones completas y hacer preguntas sobre ellas, con el modo pensamiento activado.
- Despliegue en infraestructuras Volta heredadas: para organizaciones con V100 o Titan V que quieran ejecutar un MoE de ~95B sin migrar a Ampere o Ada, la cuantizacion VTQ reduce el requisito a 2x V100-32GB o 4x V100-16GB.
- Generacion asistida con baja latencia: aunque los parametros activos son 6.7B, la cabeza MTP acelera la decodificacion especulativa, util para chat interactivo y completado de codigo.
- Procesamiento por lotes de documentos multilingues: con 7 idiomas y 1M de contexto, resulta adecuado para clasificacion, extraccion y resumen de corpus largos.
- Prototipado de agentes multimodales: el modelo combina vision, razonamiento y contexto largo en un solo checkpoint, util para pipelines que requieren leer capturas y ejecutar acciones multi-paso.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica reportada es el SQNR de cuantizacion: 22.31/22.31 dB (VTQ_T4 up/down) frente a la fuente MXFP4, y 45.28 dB de media para las capas densas en Q8_0.

## Requisitos de hardware

- VRAM estimada para inferencia: 52.00 GB (48.43 GiB) en 3 shards para el modelo principal, mas 1.75 GB del sidecar MTP y 3.34 GB del codificador de vision BF16 si se usan capacidades multimodales o especulativas.
- GPU recomendadas: Tesla V100 (16GB o 32GB) y Titan V, que son el objetivo nativo (sm_70). Forks compatibles permiten ejecucion en Turing (T4, 2080 Ti, Quadro RTX 6000/8000), Ampere (A100, RTX 30), Ada (L40S, RTX 4090, RTX 6000 Ada) y Blackwell (B200, RTX 50, RTX PRO 6000) a traves de CUDAXceed o los forks correspondientes.
- Cabe en consumer GPU: no en una sola RTX 4090 (24GB). Requiere al menos 64 GB agregados; la configuracion recomendada por el autor es 4x V100-16GB o 2x V100-32GB, aproximadamente 11 GB menos que la variante MXFP4.
- Opciones de despliegue: motores Xceed (CUDAXceed como hub unificado, VoltaXceed para sm_70, y los forks TuringXceed, AmpereXceed, AdaXceed, BlackwellXceed). La compatibilidad con vLLM, llama.cpp, Ollama o TGI no se detalla en la informacion proporcionada, y la naturaleza propietaria del formato VTQ hace dudosa la interoperabilidad con ellos.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vision | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| VX-NemoChonk-Nano-95B-VTQ-4.2bpw | 95.2B total / 6.7B activos | 1M | Si (Pixtral BF16) | mistral-5-ecosystem-open-weight-license | GGUF VTQ 1.0 en Hugging Face |
| mistralai/NemoChonk-Nano-95B-A7B-Preview | 95.2B total / 6.7B activos | 1M | Si | Mistral 5 (modelo base) | Original en MXFP4/BF16 |
| Modelos Volta-compatibles cuantizados en 4 bits (p. ej. Q4_K_M) | Depende del modelo base | Depende | No en modelos de texto | Segun modelo base | Formato GGUF estandar |

El principal diferenciador frente al modelo base es el formato VTQ 1.0 con bloques de 128 elementos optimizado para Tensor Cores Volta, que el autor situa como 11 GB mas ligero que la version MXFP4 con calidad cercana a la original. No se dispone de datos de modelos comparables adicionales en la informacion disponible.

## Limitaciones y advertencias

- Licencia "other" bajo mistral-5-ecosystem-open-weight-license: es necesario revisar LICENSE.md antes de cualquier uso comercial, ya que puede incluir restricciones especificas.
- Formato propietario VTQ 1.0: solo ejecutable con los motores Xceed (CUDAXceed, VoltaXceed y forks); no es directamente compatible con llama.cpp, vLLM u Ollama sin conversiones adicionales.
- La cuantizacion a 4.37 bpw introduce perdida respecto al BF16 original; el SQNR de 22.31 dB es el indicador publicado pero no hay evaluaciones de tareas que confirmen el impacto en calidad.
- Modelo en estado "Preview": el modelo base se etiqueta como preview y puede cambiar; las capacidades no estan completamente validadas.
- Riesgo de alucinacion y sesgos: no hay informacion sobre evaluaciones de seguridad, sesgo o tasas de alucinacion.
- Idiomas: solo se declaran 7 idiomas; el rendimiento en otros puede degradarse.
- El codificador de vision es un sidecar separado (3.34 GB adicionales); sin el, las capacidades multimodal quedan desactivadas.
- El modelo tiene muy pocos likes (1) y un autor individual; conviene validar el comportamiento en produccion antes de adoptarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/karwin7664/VX-NemoChonk-Nano-95B-VTQ-4.2bpw
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Hub unificado CUDAXceed: https://github.com/wjsghk7664/CUDAXceed
- Fork VoltaXceed (Volta, sm_70): https://github.com/wjsghk7664/VoltaXceed
- Fork TuringXceed: https://github.com/wjsghk7664/TuringXceed
- Fork AmpereXceed: https://github.com/wjsghk7664/AmpereXceed
- Fork AdaXceed: https://github.com/wjsghk7664/AdaXceed
- Fork BlackwellXceed: https://github.com/wjsghk7664/BlackwellXceed
- Herramienta de cuantizacion VTQ: https://github.com/wjsghk7664/VTQ
- Simulador y guia de configuracion de GPU: https://wjsghk7664.github.io/CUDAXceed/
- Discusiones y benchmarks: https://github.com/wjsghk7664/CUDAXceed/discussions
- Perfil en X: https://x.com/CudaXceed
- Patrocinio: https://github.com/sponsors/wjsghk7664
