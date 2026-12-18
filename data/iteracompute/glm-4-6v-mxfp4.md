# IteraCompute/GLM-4.6V-MXFP4

## Resumen

GLM-4.6V-MXFP4 es una version cuantizada en OCP MXFP4 del modelo multimodal zai-org/GLM-4.6V, publicada por IteraCompute. Se trata de un modelo de mezcla de expertos (MoE) de tipo vision-lenguaje con arquitectura Glm4vMoeForConditionalGeneration, que combina un codificador de vision con un backbone MoE de 46 capas (1 capa densa inicial y 45 capas MoE con 128 expertos enrutados cada una). El modelo base es de la familia GLM-4.6V, orientada a tareas de vision, documentos y agentes de interfaz grafica (GUI-agent).

La relevancia de esta build radica en la compresion: reduce el checkpoint BF16 de 200,63 GiB a 64,13 GiB (-68,0%), lo que permite desplegar el modelo en una unica GPU de 80-96 GB. La cuantizacion se aplica a 17.283 proyecciones lineales con bloques de 32 pesos y escalas E8M0, manteniendo en BF16 nativo los modulos sensibles (codificador de vision, atencion, expertos compartidos, routers, embeddings y layer norms).

El modelo esta publicado bajo licencia MIT, soporta ingles, chino y otros idiomas, y esta pensado para despliegue con vLLM sobre GPU NVIDIA Blackwell, Ampere/Hopper con Marlin y AMD ROCm.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Glm4vMoeForConditionalGeneration (MoE multimodal vision-lenguaje) |
| Parametros totales | 106B (segun la model card: "106B-A12B") |
| Parametros activos | 12B (A12B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | OCP MXFP4 (W4A16, group_size=32, escalas E8M0 con busqueda MSE de 3 candidatos); modulos sensibles en BF16 nativo |
| Idiomas soportados | Ingles, chino, multilingue |
| Licencia | MIT |
| Formato de pesos | safetensors (formato compressed-tensors, 15 shards, 35.389 tensores) |

## Arquitectura y entrenamiento

El modelo base GLM-4.6V emplea una arquitectura MoE multimodal con 46 capas: una capa densa inicial seguida de 45 capas MoE, cada una con 128 expertos enrutados y expertos compartidos (135 tensores de expertos compartidos en total). Incluye un codificador de vision con 181 tensores (`model.visual.*`). El checkpoint cuantizado tiene 17.283 proyecciones lineales 2D cuantizadas (49,37 GiB) y 14,75 GiB de modulos preservados en BF16 nativo.

La cuantizacion se realizo mediante quantizacion en streaming desde el commit fijado `4e2d47eb0b41c5280d8294b17cef9e94fdcfff46`, con preflight estructural (`scripts/validate_artifact.py`), sumas SHA256 y un fichero `quantization-run.json`. Cada microbloque de 32 pesos busca entre tres candidatos de escala E8M0 (`E_base - 1`, `E_base`, `E_base + 1`) minimizando el error cuadratico medio, lo que produce un SQNR medio de 18,986 dB (minimo 18,15 dB, RMSE aproximado del 11,24%). Se preservan en BF16 nativo todas las capas de atencion (46), los 135 expertos compartidos, los 45 routers MoE, los 181 tensores del codificador de vision, los embeddings de 151K, el `lm_head`, los sesgos QKV y todas las layer norms.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto y razonamiento multimodal (imagen-texto a texto).
- Comprension de vision: OCR, analisis de documentos, layout de documentos y video.
- Agente de interfaz grafica (GUI-agent) con grounding visual.
- Soporte multilingue (ingles, chino y otros idiomas).
- Conversacion multi-turno.
- No se ha confirmado en la informacion disponible si soporta tool calling, function calling o modos de razonamiento extendido.

## Casos de uso

- Automatizacion de agentes GUI: el modelo puede interpretar capturas de pantalla y localizar elementos de interfaz para ejecutar acciones, gracias a su naturaleza GUI-agent y su codificador de vision preservado en BF16 para mantener la precision de grounding.
- Procesamiento de documentos y OCR: extraccion de texto y estructura de documentos escaneados o PDF, aprovechando la fidelidad del codificador de vision en BF16 nativo.
- Atencion al cliente multimodal: gestion de conversaciones multi-turno con imagenes adjuntas (capturas, fotos de productos) en un unico despliegue de 80-96 GB.
- Analisis de video: comprension de contenido audiovisual y generacion de descripciones o respuestas sobre el mismo.
- Despliegue en una sola GPU: inferencia de un modelo de 106B parametros totales en un unico acelerador de 80-96 GB gracias a la compresion MXFP4, reduciendo costes de infraestructura frente al BF16 (que requiere 4x80 GB o 2x141 GB).
- Entornos con GPU AMD: la compatibilidad con ROCm permite desplegar el modelo en hardware AMD, algo no posible con formatos propietarios como NVFP4.
- Investigacion y evaluacion de cuantizacion: el checkpoint incluye telemetria de SQNR y scripts de verificacion, util para estudiar el impacto de MXFP4 en modelos MoE multimodales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta metricas de fidelidad de cuantizacion:

| Metrica | Valor |
|---|---|
| Tamano del checkpoint | 64,13 GiB (68,86 GB) |
| Reduccion vs BF16 | -68,0% (desde 200,63 GiB) |
| SQNR medio (lineal) | 18,986 dB |
| SQNR minimo | 18,15 dB |
| RMSE aproximado | 11,24% |
| Proyecciones cuantizadas | 17.283 |

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint pesa 64,13 GiB; se recomienda una GPU de 80-96 GB para incluir cache KV y overhead.
- GPU recomendadas: 1x 80-96 GB (NVIDIA Blackwell, Ampere/Hopper con Marlin, AMD ROCm). El modelo base BF16 requiere 4x 80 GB H100/A100 o 2x 141 GB H200.
- Cabe en GPU consumer: no en GPUs consumer de 24-48 GB; si en RTX PRO 6000 (96 GB).
- Opciones de despliegue: vLLM (libreria declarada), con soporte Marlin W4A16 en Ampere/Hopper y ROCm en AMD.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Tamano checkpoint | SQNR medio | Licencia | GPU objetivo |
|---|---|---|---|---|---|
| zai-org/GLM-4.6V (BF16) | 106B-A12B | 200,63 GiB | Referencia | MIT | 4x 80 GB o 2x 141 GB |
| IteraCompute/GLM-4.6V-MXFP4 | 106B-A12B | 64,13 GiB | 18,986 dB | MIT | 1x 80-96 GB (Blackwell, Marlin, ROCm) |
| IteraCompute/GLM-4.6V-NVFP4 | 106B-A12B | 67,04 GiB | 20,437 dB | MIT | 1x 96 GB RTX PRO 6000 / 80 GB H100 |

La build NVFP4 ofrece mayor fidelidad (group_size=16 con escalas FP8-E4M3, ~+1,5 dB de SQNR) pero esta restringida a NVIDIA Blackwell. La build MXFP4 prioriza versatilidad entre fabricantes (NVIDIA y AMD ROCm) con un checkpoint ligeramente menor.

## Limitaciones y advertencias

- La cuantizacion MXFP4 introduce un error de cuantizacion con SQNR medio de 18,986 dB (RMSE ~11,24%); puede degradar tareas sensibles a precision numerica frente al BF16.
- No se han publicado benchmarks de capacidad (MMLU, OCR, GUI grounding) para esta build cuantizada; el impacto real en tareas downstream no esta verificado.
- La longitud de contexto no esta documentada en la informacion disponible.
- El modelo base esta orientado principalmente a ingles y chino; el rendimiento en otros idiomas puede ser inferior.
- Riesgo de alucinacion inherente a modelos generativos multimodales; no se documentan mitigaciones especificas.
- Aunque la licencia es MIT, conviene revisar las condiciones del modelo base zai-org/GLM-4.6V antes de uso comercial en produccion.
- El despliegue requiere vLLM con soporte de compressed-tensors y kernels Marlin/ROCm; no es compatible con llama.cpp ni Ollama segun la informacion disponible.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; es una build reciente sin validacion comunitaria extensa.

## Enlaces

- Hugging Face: https://huggingface.co/IteraCompute/GLM-4.6V-MXFP4
- Modelo base: https://huggingface.co/zai-org/GLM-4.6V
- Build hermana NVFP4: https://huggingface.co/IteraCompute/GLM-4.6V-NVFP4
- Coleccion FP4 de IteraCompute: https://huggingface.co/collections/IteraCompute/nvfp4-and-mxfp4-open-weight-quantizations-6b17b7402d966c3919ccd775
- Web de IteraCompute: https://iteracompute.com/models/
- IteraBot Desktop: https://iteracompute.com/harness/
