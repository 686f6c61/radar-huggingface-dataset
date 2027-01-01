# IteraCompute/MiniCPM-OCR-1.0-MXFP4

## Resumen

MiniCPM-OCR-1.0-MXFP4 es una cuantizacion en formato MXFP4 (mediante `compressed-tensors`) del modelo multimodal `openbmb/MiniCPM-OCR-1.0`, publicada por IteraCompute. El modelo original es un VLM especializado en OCR y compresion de documentos, pensado para ejecutarse en hardware de borde. IteraCompute aplica una cuantizacion selectiva que reduce el peso de los pesos de 2,42 GiB (BF16) a 1,74 GiB, un 28,1% menos, mientras mantiene en BF16/FP32 los modulos sensibles: vision tower, vision merger, embeddings, normas y las compuertas DeltaNet.

La relevancia de esta variante radica en que permite desplegar un modelo OCR multimodal en GPU de 2-4 GB (tarjetas de borde o portatiles), compatibile con vLLM y con el formato estandar OCP MXFP4. Solo se cuantizan 150 matrices lineales, lo que se traduce en un SQNR medio de reconstruccion de pesos de 18,952 dB. La licencia Apache-2.0 se hereda del modelo base.

Se trata de una version cuantizada de un modelo de terceros, no de un modelo entrenado desde cero: no se proporcionan metricas de exactitud de tareas ni resultados de benchmarks en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLM multimodal (`MiniCPMOcrForConditionalGeneration`): vision tower + merger + LLM hibrido DeltaNet/Attention |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | 16384 tokens (configuracion recomendada en vLLM) |
| Tipos de cuantizacion | MXFP4 `compressed-tensors` (E2M1, grupo 32, escala E8M0, W4A4/W4A16); modulos sensibles en BF16/FP32 |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors con `compressed-tensors` (1 shard, 1,74 GiB efectivos / 1,87 GB, repositorio 1,9 GB) |

## Arquitectura y entrenamiento

El modelo base `MiniCPM-OCR-1.0` combina una torre de vision con un modulo merger que proyecta las caracteristicas visuales al espacio del LLM, y un LLM hibrido que alterna capas DeltaNet (atencion lineal con compuertas) y atencion clasica. La variante MXFP4 de IteraCompute mantiene intactas las partes mas sensibles del modelo: vision tower, merger, embeddings, normas y las compuertas DeltaNet (`in_proj_a/b`, `conv1d`, `A_log`). Solo se cuantizan 150 matrices lineales, que en conjunto ocupan 0,25 GiB empaquetados, mientras que 1,50 GiB permanecen en precision nativa.

No se dispone de informacion sobre el volumen de datos de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La cuantizacion fue verificada mediante un audit offline de integridad estructural, comprobacion de divisibilidad de grupos, formas de tensores de escala y verificacion de ausencia de NaN/Inf, con SHA256SUMS. El SQNR medio de reconstruccion de pesos es de 18,952 dB (minimo 18,27 dB, RMSE equivalente 11,28%) medido sobre 929 tensores de salida frente a la revision `883ca368` del modelo upstream.

## Capacidades

- Reconocimiento optico de caracteres (OCR) y comprension de documentos a partir de imagenes.
- Generacion de texto a partir de imagen y texto (pipeline `image-text-to-text`).
- Analisis de diseno de pagina (layout) y parseo de documentos.
- Conversacion multimodal de un solo turno y multi-turno (tag `conversational`).
- Soporte bilingue ingles y chino.
- Inferencia compatible con vLLM y con el formato OCP MXFP4 en Blackwell (W4A4), Ampere/Hopper (W4A16 Marlin) y ROCm.
- No se mencionan capacidades de tool calling, function calling ni agentes en la informacion disponible.

## Casos de uso

- Digitalizacion de documentos en dispositivos de borde: el modelo puede ejecutarse en una GPU de 2-4 GB para extraer texto de facturas, tickets o formularios sin depender de la nube.
- Procesamiento de documentos en portatiles: la reduccion de 2,42 GiB a 1,74 GiB permite OCR local en equipos con GPU integrada o discreta de gama baja.
- Pipelines de extraccion de texto en servidores con vLLM: el soporte de `--max-model-len 16384` permite procesar documentos de varias paginas o imagenes de alta resolucion con contexto amplio.
- Digitalizacion de documentos en chino e ingles: el soporte bilingue lo hace adecuado para entornos con mezcla de ambos idiomas.
- Analisis de layout en flujos de ingestion de datos: el modelo puede segmentar y transcribir documentos para pipelines de RAG o extraccion estructurada.
- Inferencia en entornos ROCm/AMD: la cuantizacion MXFP4 es compatible con ROCm, lo que abre opciones de despliegue en hardware AMD.
- Evaluacion de coste energetico en edge: al reducir el peso en un 28,1% y ejecutarse en GPU pequenas, es util para escenarios con restricciones de memoria y consumo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El `model-index` del autor contiene una entrada sin resultados (`results: []`). El SQNR de reconstruccion de pesos (18,952 dB de media) es una metrica de fidelidad de cuantizacion, no de exactitud de tareas. La model card indica explicitamente que no se afirma ningun resultado de leaderboard mas alla del modelo upstream `openbmb/MiniCPM-OCR-1.0`.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 1,9 GB; los pesos cuantizados efectivos son 1,74 GiB, pero hay 1,50 GiB en BF16/FP32 que se cargan en precision nativa. Con contexto de 16384 tokens y overhead de KV cache, se recomienda al menos 2-4 GB de VRAM.
- GPU objetivo segun la model card: 1x GPU de borde de 2-4 GB o portatil.
- Compatibilidad de ejecucion: Blackwell (W4A4), Ampere/Hopper con Marlin (W4A16) y AMD ROCm.
- Opciones de despliegue: vLLM (>=0.8.5), transformers (>=4.53.0) y `compressed-tensors`. No se mencionan llama.cpp ni Ollama.
- Latencia y throughput: no disponibles.
- Cabida en GPU de consumo: la model card apunta a GPU de borde de 2-4 GB; no se especifican modelos concretos de GPU de consumo.

## Comparativa con modelos similares

| Modelo | Formato | Tamano de pesos | Contexto | Licencia | Comentario |
|---|---|---|---|---|---|
| `openbmb/MiniCPM-OCR-1.0` (BF16) | safetensors BF16 | 2,42 GiB | no disponible | Apache-2.0 | Modelo base; requiere mas VRAM |
| `IteraCompute/MiniCPM-OCR-1.0-MXFP4` | safetensors `compressed-tensors` MXFP4 | 1,74 GiB | 16384 tokens (recomendado) | Apache-2.0 | -28,1% de peso; modulos sensibles en BF16/FP32 |
| `IteraCompute/MiniCPM-OCR-1.0-NVFP4` | safetensors NVFP4 | no disponible | no disponible | Apache-2.0 (heredada) | Variante NVFP4 del mismo autor citada en la model card |
| Otras cuantizaciones FP8/MXFP4 del modelo base | - | - | - | - | La model card afirma que no existian antes de esta publicacion |

No se dispone de datos de rendimiento comparativo entre variantes en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion es weight-only; no se afirma exactitud de tareas mas alla del modelo upstream. Hay que evaluar en el hardware y carga de trabajo objetivo antes de produccion.
- El SQNR de reconstruccion (18,27 dB minimo) implica una perdida de fidelidad en los pesos cuantizados que puede afectar a tareas de OCR sensible.
- Soporte de idiomas limitado a ingles y chino; no se menciona castellano.
- Riesgo de alucinacion en OCR: no se proporcionan tasas de error ni evaluaciones de robustez en la informacion disponible.
- Sesgos conocidos: no disponibles.
- La licencia Apache-2.0 permite uso comercial, pero debe verificarse el cumplimiento de las condiciones de atribucion del modelo base.
- La model card menciona que el acceso via API de IteraCompute conlleva una comision de pago del 8% no reembolsable por servicios de pago externos; es una condicion comercial del proveedor, no del modelo.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; es una publicacion reciente sin validacion de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/IteraCompute/MiniCPM-OCR-1.0-MXFP4
- Modelo base: https://huggingface.co/openbmb/MiniCPM-OCR-1.0
- Variante NVFP4: https://huggingface.co/IteraCompute/MiniCPM-OCR-1.0-NVFP4
- Coleccion de IteraCompute: https://huggingface.co/IteraCompute/collections
- Hub de IteraCompute: https://huggingface.co/IteraCompute
- Pagina de modelos: https://iteracompute.com/models/
- Repositorio `compressed-tensors`: https://github.com/vllm-project/compressed-tensors
- IteraBot Desktop: https://iteracompute.com/harness/
- IteraBot en Microsoft Store: https://apps.microsoft.com/detail/9MT45W3LQC6N
- Revision pinned del modelo base: `883ca368d17335b9ce5aa6fef4d000ef0684fcaa`
