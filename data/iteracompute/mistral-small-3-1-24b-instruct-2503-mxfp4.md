# IteraCompute/Mistral-Small-3.1-24B-Instruct-2503-MXFP4

## Resumen

IteraCompute/Mistral-Small-3.1-24B-Instruct-2503-MXFP4 es una cuantizacion en formato OCP MXFP4 del modelo multimodal Mistral-Small-3.1-24B-Instruct-2503 de Mistral AI, publicada por IteraCompute. El modelo base combina un decodificador de texto de 24 mil millones de parametros con el codificador de vision Pixtral, y esta disenado para tareas de imagen-a-texto, razonamiento, generacion de codigo y function calling con una ventana de contexto de 128K tokens.

La aportacion principal de esta variante es la compresion del checkpoint: pasa de 44,73 GiB en BF16 a 14,32 GiB (una reduccion del 68,0%), lo que permite desplegar un modelo de 24B multimodal en una unica GPU de 16 a 24 GB. La cuantizacion se aplica a 280 proyecciones lineales con bloques de 32 pesos y escalas E8M0 seleccionadas por busqueda MSE entre tres candidatas, mientras que los modulos sensibles (los 218 tensores del codificador de vision Pixtral, el proyector multimodal, los embeddings, el lm_head y todas las RMSNorm) se mantienen en BF16 nativo.

Su relevancia actual radica en que habilita inferencia multimodal de contexto largo en hardware de consumo o de gama profesional media, con una licencia Apache-2.0 y compatibilidad declarada con vLLM, Marlin W4A16 y AMD ROCm.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal Mistral3 (decodificador de texto de 40 capas + codificador de vision Pixtral + proyector multimodal) |
| Parametros totales | 24B (modelo base); no disponible el desglose exacto de parametros activos |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 128K tokens |
| Tipos de cuantizacion | OCP MXFP4 (W4A16, bloques de 32 pesos, escalas E8M0) en 280 proyecciones lineales; BF16 nativo en modulos sensibles; compatible con Marlin W4A16 y ROCm |
| Idiomas soportados | Ingles, chino y multilingue |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (4 shards, 865 tensores), libreria vLLM, compressed-tensors |

## Arquitectura y entrenamiento

El modelo base es Mistral-Small-3.1-24B-Instruct-2503, una arquitectura Mistral3ForConditionalGeneration que integra un decodificador de texto de 40 capas con un codificador de vision Pixtral (218 tensores bajo `vision_tower.*`) y un proyector multimodal (`multi_modal_projector.*`, con `patch_merger`, `linear_1` y `linear_2`). El vocabulario del modelo base es de 131K tokens. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo original.

La innovacion tecnica de esta variante es el esquema de cuantizacion: cada microbloque de 32 pesos en las 280 proyecciones lineales 2D busca la escala E8M0 optima entre tres candidatas (`E_base - 1`, `E_base`, `E_base + 1`) minimizando el error cuadratico medio. El resultado es un SQNR medio de 18,963 dB (minimo 18,02 dB, RMSE aproximado del 11,27%). Los modulos criticos para la calidad visual y la estabilidad numerica se preservan en BF16 nativo: los 218 tensores del codificador de vision, el proyector multimodal, los embeddings de 131K de vocabulario, el lm_head y todas las RMSNorm. El checkpoint se construyo desde el commit fijado `6422280d08bb8453a133c022ef110d6fdef41559` mediante cuantizacion en streaming, con validacion estructural (`scripts/validate_artifact.py`), sumas SHA256 y un fichero `quantization-run.json`.

## Capacidades

- Generacion de texto y razonamiento en modo instruct.
- Comprension de imagenes: OCR, analisis de graficos y tablas, grounding visual, gracias al codificador Pixtral preservado en BF16.
- Generacion de codigo y matematicas (capacidades heredadas del modelo base).
- Function calling y tool calling, segun las etiquetas del modelo.
- Soporte de agentes y razonamiento multi-paso.
- Contexto largo de 128K tokens para conversaciones y documentos extensos.
- Capacidades multilingues con soporte declarado de ingles, chino y otros idiomas.
- Entrada multimodal imagen-texto (pipeline image-text-to-text).

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto de hasta 128K tokens, lo que permite mantener el historial completo de un cliente e incorporar capturas o documentos adjuntos en la misma sesion.
- Extraccion de datos de documentos escaneados: con el codificador de vision en BF16, es adecuado para OCR y parsing de facturas, formularios y tablas, integrandose en pipelines de digitalizacion documental.
- Generacion de codigo en produccion: soporta function calling y puede integrarse en pipelines de CI/CD o asistentes de IDE que necesiten llamar a herramientas externas.
- Analisis de graficos e informes visuales: la preservacion del proyector multimodal permite interpretar graficas y figuras de articulos o dashboards y devolver resumenes estructurados.
- Agentes autonomos de varios pasos: el contexto de 128K y el soporte de tool calling lo hacen apto para agentes que encadenan busquedas, llamadas a API y razonamiento intermedio.
- Despliegue en hardware limitado: al ocupar 14,32 GiB, puede servir en una unica GPU de 16 a 24 GB (Blackwell, Marlin, ROCm), habilitando asistencia multimodal en entornos de borde o estaciones de trabajo con una sola tarjeta.
- Procesamiento de imagenes medicas o tecnicas con requisitos de privacidad: al poder ejecutarse en una GPU local, evita enviar datos sensibles a APIs externas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica de calidad reportada es el SQNR de cuantizacion:

| Metrica | Valor |
|---|---|
| SQNR medio de proyecciones lineales | 18,963 dB |
| SQNR minimo | 18,02 dB |
| RMSE aproximado | 11,27% |
| Tamano del checkpoint | 14,32 GiB (frente a 44,73 GiB en BF16, -68,0%) |

## Requisitos de hardware

- VRAM estimada para inferencia: 14,32 GiB de pesos; con overhead de KV cache y activaciones, el despliegue practico se orienta a GPUs de 16 a 24 GB.
- GPU recomendadas: una unica GPU de 16 a 24 GB con soporte Blackwell, Marlin W4A16 o AMD ROCm; el modelo base en BF16 requeria 1x 80 GB A100/H100 o 2x 24-48 GB.
- Cabe en GPU de consumo: si, en tarjetas de 16-24 GB compatibles con los kernels indicados (la model card menciona RTX 5090/4090/L4 para la variante NVFP4 hermana; para MXFP4 cita Blackwell, Marlin y ROCm).
- Opciones de despliegue: vLLM (libreria declarada), kernels Marlin W4A16 y ROCm; no se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tamano de pesos | Licencia | Notas |
|---|---|---|---|---|---|
| Mistral-Small-3.1-24B-Instruct-2503 (BF16) | 24B | 128K | 44,73 GiB | Apache-2.0 | Referencia sin cuantizar; requiere 1x 80 GB o 2x 24-48 GB |
| IteraCompute/...-MXFP4 (este) | 24B | 128K | 14,32 GiB | Apache-2.0 | SQNR 18,963 dB; compatible Blackwell, Marlin, ROCm |
| IteraCompute/...-NVFP4 | 24B | 128K | 14,96 GiB | Apache-2.0 | SQNR 20,453 dB; orientado a RTX 5090/4090/L4 |

## Limitaciones y advertencias

- La cuantizacion MXFP4 introduce perdida de precision (SQNR medio de 18,963 dB, RMSE aproximado del 11,27%); no se han publicado evaluaciones de calidad downstream que cuantifiquen el impacto en tareas concretas.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se dispone de datos especificos para esta variante.
- Sesgos conocidos del modelo base no documentados en la informacion disponible.
- El soporte de idiomas declarado se limita a ingles, chino y multilingue generico; el rendimiento en castellano no esta verificado.
- Aunque la licencia es Apache-2.0, conviene revisar las condiciones del modelo base de Mistral AI antes de uso comercial en produccion.
- La compatibilidad de kernels esta restringida a Blackwell, Marlin W4A16 y AMD ROCm; en GPUs sin estos kernels el despliegue puede fallar o degradarse.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validacion comunitaria del artefacto.
- El recuento de parametros de la ficha de Hugging Face no esta verificado; el tamano de pesos y la VRAM se basan en los datos de la model card.

## Enlaces

- Hugging Face: https://huggingface.co/IteraCompute/Mistral-Small-3.1-24B-Instruct-2503-MXFP4
- Modelo base: https://huggingface.co/mistralai/Mistral-Small-3.1-24B-Instruct-2503
- Variante NVFP4 hermana: https://huggingface.co/IteraCompute/Mistral-Small-3.1-24B-Instruct-2503-NVFP4
- Coleccion de cuantizaciones FP4 de IteraCompute: https://huggingface.co/collections/IteraCompute/nvfp4-and-mxfp4-open-weight-quantizations-6b17b7402d966c3919ccd775
- Web de IteraCompute: https://iteracompute.com/models/
- IteraBot Desktop: https://iteracompute.com/harness/
