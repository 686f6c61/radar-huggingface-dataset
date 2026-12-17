# IteraCompute/Mistral-Small-3.1-24B-Instruct-2503-NVFP4

## Resumen

IteraCompute/Mistral-Small-3.1-24B-Instruct-2503-NVFP4 es una cuantizacion de 4 bits en formato NVFP4 (W4A16) del modelo multimodal Mistral-Small-3.1-24B-Instruct-2503 de Mistral AI, publicada por IteraCompute. El modelo base combina un decodificador de texto de 24B parametros con 40 capas transformer y un codificador de vision Pixtral, con una ventana de contexto de 128K tokens y soporte de function calling. La cuantizacion reduce el checkpoint BF16 de 44,73 GiB a 14,96 GiB (un 66,5% menos), lo que permite desplegarlo en una unica GPU de consumo como RTX 4090, RTX 5090 o L4.

La propuesta de IteraCompute es preservar en BF16 nativo todos los subsistemas sensibles (los 218 tensores del codificador de vision, el proyector multimodal, los embeddings de 131K de vocabulario, la lm_head y todas las RMSNorm) y cuantizar solo las 280 proyecciones lineales 2D con NVFP4 E2M1, group_size=16, escalas FP8-E4M3 y weight_global_scale en FP32. El resultado declarado es un SQNR medio de 20,453 dB y un RMSE aproximado del 9,49%. Es relevante ahora porque demuestra que un modelo multimodal de 24B con contexto largo puede ejecutarse en una sola GPU de 16-24 GB sin sacrificar el codificador de vision, algo critico para tareas de OCR y grounding visual.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mistral3ForConditionalGeneration: transformer de texto (40 capas) + codificador de vision Pixtral + proyector multimodal |
| Parametros totales | 24B (modelo base Mistral-Small-3.1-24B-Instruct-2503) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 128K tokens |
| Tipos de cuantizacion | NVFP4 W4A16 (E2M1, group_size=16, escalas FP8-E4M3, weight_global_scale FP32); modulos sensibles en BF16 nativo |
| Idiomas soportados | ingles, chino, multilingue |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (4 shards, 1.145 tensores, 14,96 GiB) |

## Arquitectura y entrenamiento

El modelo base es Mistral-Small-3.1-24B-Instruct-2503, un modelo multimodal de Mistral AI con arquitectura Mistral3ForConditionalGeneration. Consta de un decodificador de texto de 40 capas y un codificador de vision Pixtral (218 tensores bajo `vision_tower.*`) conectado mediante un proyector multimodal (`multi_modal_projector.*`, con `patch_merger`, `linear_1` y `linear_2`). El vocabulario es de 131K tokens.

Esta version concreta no reentrena el modelo: es una cuantizacion post-entrenamiento construida desde el commit fijado `6422280d08bb8453a133c022ef110d6fdef41559` mediante cuantizacion en streaming. Se cuantizan 280 proyecciones lineales 2D (11,65 GiB) y se conservan 3,32 GiB en BF16 nativo. El proceso incluye validacion estructural con `scripts/validate_artifact.py`, sumas SHA256 y un fichero `quantization-run.json`. No se dispone de datos sobre el entrenamiento original del modelo base (tokens, composicion del dataset, RLHF o DPO) en la informacion proporcionada.

## Capacidades

- Generacion de texto y razonamiento en ingles, chino y otros idiomas (etiqueta multilingue).
- Comprension de imagenes: pipeline image-text-to-text con codificador Pixtral en BF16 nativo, orientado a OCR, lectura de graficos y grounding visual.
- Function calling / tool calling, segun las etiquetas del modelo base.
- Contexto largo de 128K tokens para conversaciones multi-turno y documentos extensos.
- Modo instructivo conversacional.
- Despliegue nativo en vLLM mediante `compressed-tensors`.
- No se documentan en la informacion disponible capacidades de audio, modo thinking ni agentes multi-paso especificas.

## Casos de uso

- OCR y extraccion de datos de documentos: el codificador de vision se mantiene en BF16 nativo, lo que preserva la calidad de lectura de texto en imagenes y formularios; el contexto de 128K permite procesar documentos de muchas paginas en una sola peticion.
- Analisis de graficos e informes financieros: el modelo recibe imagenes de graficos junto con preguntas en texto y puede razonar sobre los datos extraidos, aprovechando el proyector multimodal sin cuantizar.
- Atencion al cliente multimodal: gestion de conversaciones multi-turno con imagenes adjuntas (capturas, fotos de productos) gracias a la ventana de 128K tokens y al soporte conversacional.
- Asistentes con tool calling: integracion en flujos que requieren invocar funciones externas (busqueda, calculo, APIs), aprovechando el soporte de function calling del modelo base.
- Despliegue en una sola GPU de consumo: al ocupar 14,96 GiB, cabe en RTX 4090 o RTX 5090 de 24 GB y en L4 de 24 GB, lo que facilita prototipos y entornos de desarrollo con presupuesto de hardware reducido.
- Procesamiento de documentos largos en chino e ingles: el soporte multilingue y el contexto de 128K permiten resumir o responder preguntas sobre contratos y manuales tecnicos en ambos idiomas.
- Servicio de inferencia con vLLM: el formato `compressed-tensors` esta pensado para servirse directamente con vLLM en GPUs Blackwell (RTX 5090, PRO 6000, B200), segun la model card.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta metricas de fidelidad de la cuantizacion:

| Metrica | Valor |
|---|---|
| SQNR medio de pesos lineales | 20,453 dB |
| SQNR minimo | 20,43 dB |
| RMSE aproximado | 9,49% |
| Tamano del checkpoint | 14,96 GiB (-66,5% frente a 44,73 GiB en BF16) |

## Requisitos de hardware

- VRAM estimada: 14,96 GiB de pesos; con overhead de KV cache y activaciones, la model card indica una GPU de 16-24 GB.
- GPU recomendadas: RTX 5090, RTX 4090 o L4 (una sola unidad). El formato NVFP4 esta orientado a NVIDIA Blackwell (RTX 5090, PRO 6000, B200).
- Cabe en GPU de consumo: si, en RTX 4090 y RTX 5090 de 24 GB.
- Opciones de despliegue: vLLM con `compressed-tensors` (libreria declarada en el repo). No se mencionan llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tamano en disco | Licencia | Notas |
|---|---|---|---|---|---|
| Mistral-Small-3.1-24B-Instruct-2503 (BF16) | 24B | 128K | 44,73 GiB | Apache-2.0 | Referencia; requiere 1x 80 GB o 2x 24-48 GB |
| IteraCompute/Mistral-Small-3.1-24B-Instruct-2503-NVFP4 | 24B | 128K | 14,96 GiB | Apache-2.0 | SQNR 20,453 dB; orientado a Blackwell |
| IteraCompute/Mistral-Small-3.1-24B-Instruct-2503-MXFP4 | 24B | 128K | 14,32 GiB | Apache-2.0 | SQNR 18,963 dB; compatible con Blackwell, Marlin y AMD ROCm |

## Limitaciones y advertencias

- La cuantizacion a 4 bits introduce perdida de precision (RMSE aproximado del 9,49% en pesos lineales); no hay evaluaciones de benchmarks publicadas que cuantifiquen el impacto en calidad frente al BF16.
- El formato NVFP4 depende de hardware NVIDIA Blackwell para su maximo rendimiento; en GPUs anteriores el soporte puede ser limitado o inexistente.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se documentan evaluaciones de fiabilidad en la informacion disponible.
- Sesgos conocidos del modelo base no documentados en la informacion proporcionada.
- El soporte de idiomas se limita a los etiquetados (ingles, chino, multilingue); no hay lista completa de idiomas.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validacion comunitaria publica del artefacto.
- El recuento de parametros no esta verificado segun la propia ficha de Hugging Face.
- La licencia Apache-2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base de Mistral AI.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/IteraCompute/Mistral-Small-3.1-24B-Instruct-2503-NVFP4
- Modelo base: https://huggingface.co/mistralai/Mistral-Small-3.1-24B-Instruct-2503
- Version MXFP4 hermana: https://huggingface.co/IteraCompute/Mistral-Small-3.1-24B-Instruct-2503-MXFP4
- Coleccion de modelos FP4 de IteraCompute: https://huggingface.co/collections/IteraCompute/nvfp4-and-mxfp4-open-weight-quantizations-6b17b7402d966c3919ccd775
- Web de IteraCompute: https://iteracompute.com/models/
- IteraBot Desktop: https://iteracompute.com/harness/
