# ggml-org/NemoChonk-Nano-95B-A7B-Preview-GGUF

## Resumen

NemoChonk-Nano-95B-A7B-Preview-GGUF es la conversion a formato GGUF del modelo multimodal mistralai/NemoChonk-Nano-95B-A7B-Preview, publicada por el equipo de ggml-org (responsables de llama.cpp). Se trata de un modelo de arquitectura Mixture-of-Experts (MoE) con 98.492.739.727 parametros totales y aproximadamente 7B parametros activos por token (segun el sufijo A7B del nombre), disenado para tareas image-text-to-text, es decir, entrada combinada de imagen y texto con salida de texto.

La relevancia de esta publicacion radica en que facilita la ejecucion local del modelo mediante llama.cpp y llama-server, incluyendo soporte para decodificacion especulativa nativa a traves de una cabeza MTP (multi-token prediction) integrada en los pesos. El repositorio ocupa 63,3 GB e incluye dos variantes de cuantizacion: MXFP4 (que conserva los pesos expertos originales en MXFP4) e IQ2_M (que recuantiza los expertos enrutados con una matriz de importancia).

El modelo se distribuye bajo la licencia mistral-5-ecosystem-open-weight-license, por lo que su uso comercial esta sujeto a los terminos de dicha licencia. No se dispone de informacion publicada sobre idiomas soportados ni resultados de benchmarks en la documentacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) con cabeza MTP para decodificacion especulativa |
| Parametros totales | 98.492.739.727 (~98,5B) |
| Parametros activos | ~7B (segun sufijo A7B; valor exacto no disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MXFP4 (expertos originales) e IQ2_M (expertos recuantizados con imatrix); pesos restantes en Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (license: other) |
| Formato de pesos | GGUF (con fichero mmproj en BF16 para entrada de imagen) |

## Arquitectura y entrenamiento

El modelo base es un Mixture-of-Experts multimodal de Mistral AI con ~98,5B parametros totales y ~7B activos por token. La conversion GGUF mantiene la cabeza MTP (multi-token prediction) en ambos variantes, lo que permite activar decodificacion especulativa en llama-server mediante el flag `--spec-type draft-mtp`. La variante MXFP4 preserva los pesos expertos en el formato original MXFP4; la variante IQ2_M recuantiza los expertos enrutados usando una matriz de importancia (imatrix) calculada a partir del dataset groups_merged.txt, manteniendo los expertos MTP en MXFP4 y el resto de pesos cuantizables en Q8_0.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La conversion se realiza de forma automatica mediante la herramienta ggml-org/convert.

## Capacidades

- Generacion de texto conversacional (tag conversational).
- Comprension de imagenes combinada con texto (pipeline image-text-to-text), usando el fichero mmproj en BF16 para la entrada visual.
- Decodificacion especulativa nativa mediante cabeza MTP integrada, activable o desactivable en llama-server.
- Razonamiento multi-paso y uso en agentes: no confirmado en la documentacion disponible.
- Tool calling / function calling: no confirmado en la documentacion disponible.
- Capacidades multilingues: no disponible.
- Modo thinking u otras capacidades especiales: no disponible.

## Casos de uso

- Asistente multimodal local: el modelo acepta imagenes y texto, por lo que puede usarse en un escritorio o servidor propio para responder preguntas sobre capturas, documentos escaneados o fotografias, sin enviar datos a la nube.
- Analisis de documentos con imagenes: extraccion de informacion de facturas, formularios o graficos combinando el fichero mmproj con el modelo GGUF en llama.cpp.
- Despliegue en entornos con recursos limitados: la variante IQ2_M reduce el espacio en disco y la VRAM necesaria respecto a MXFP4, permitiendo ejecutar un MoE de ~98B en hardware mas modesto a costa de cierta perdida de calidad.
- Inferencia acelerada con decodificacion especulativa: al incluir la cabeza MTP, llama-server puede generar varios tokens por paso de verificacion, reduciendo la latencia en tareas de generacion larga.
- Integracion en pipelines de desarrollo: el formato GGUF es compatible con llama.cpp, Ollama y otros runners, lo que facilita su inclusion en herramientas de linea de comandos y scripts.
- Prototipado de aplicaciones conversacionales con vision: el tag conversational y el pipeline image-text-to-text permiten construir chatbots que reciben imagenes como entrada en entornos de investigacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial. Como referencia, el repositorio completo ocupa 63,3 GB, por lo que la variante MXFP4 requiere del orden de decenas de GB de VRAM o RAM; la variante IQ2_M es sustancialmente menor.
- GPU recomendadas: no especificadas en la documentacion. Por el tamano del modelo, se orienta a GPUs de datacenter (A100, H100) o configuraciones multi-GPU; en consumer GPU solo cabria con cuantizaciones muy agresivas y offloading parcial.
- Cabe en consumer GPU: no confirmado; con IQ2_M y offloading a RAM podria ejecutarse en equipos con 24-48 GB de VRAM, pero no hay datos oficiales.
- Opciones de despliegue: llama.cpp y llama-server (comando de ejemplo: `llama-server -hf ggml-org/NemoChonk-Nano-95B-A7B-Preview-GGUF:MXFP4 --spec-type draft-mtp`). Requiere llama.cpp PR #35052 para la MTP integrada. Compatible con endpoints (tag endpoints_compatible).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Preview-GGUF | ~98,5B totales / ~7B activos | no disponible | mistral-5-ecosystem-open-weight-license | GGUF | Conversion de ggml-org con MTP y vision |
| mistralai/NemoChonk-Nano-95B-A7B-Preview | ~98,5B totales / ~7B activos | no disponible | mistral-5-ecosystem-open-weight-license | safetensors (presumible) | Modelo base original de Mistral AI |
| Otros MoE de ~100B con ~7B activos | no disponible | no disponible | no disponible | no disponible | No se dispone de datos verificados en la informacion proporcionada |

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la documentacion.
- Riesgo de alucinacion: inherente a los modelos de lenguaje; no se han publicado evaluaciones especificas.
- Limitaciones de contexto o idioma: la longitud de contexto y los idiomas soportados no estan documentados.
- Restricciones de licencia: la licencia mistral-5-ecosystem-open-weight-license impone condiciones especificas para uso comercial; es necesario revisar el fichero LICENSE.md antes de desplegar en produccion.
- Requisito tecnico: la decodificacion especulativa con MTP integrada requiere llama.cpp PR #35052, por lo que versiones antiguas no la soportaran.
- La variante IQ2_M pierde calidad respecto a MXFP4 por la recuantizacion agresiva de los expertos; para produccion conviene evaluar ambas variantes.
- Es una conversion automatica (ggml-org/convert); pueden existir diferencias menores de comportamiento respecto al modelo original.
- El modelo es una preview, por lo que su comportamiento y soporte pueden cambiar.

## Enlaces

- Hugging Face: https://huggingface.co/ggml-org/NemoChonk-Nano-95B-A7B-Preview-GGUF
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Herramienta de conversion: https://github.com/ggml-org/convert
- PR de llama.cpp para MTP: https://github.com/ggml-org/llama.cpp/pull/35052
- Dataset imatrix: https://huggingface.co/datasets/froggeric/imatrix/blob/4cb52cf0af4ba963fca22a083efac534d13b873d/groups_merged.txt
