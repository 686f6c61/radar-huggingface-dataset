# jackhan-amd/Nemotron-3-Nano-Omni-30B-A3B-Quark-MXFP4

## Resumen

Nemotron-3-Nano-Omni-30B-A3B-Quark-MXFP4 es una version cuantizada del modelo multimodal any-to-any Nemotron-3-Nano-Omni-30B-A3B-Reasoning, desarrollado por NVIDIA y distribuido en este repositorio por el usuario jackhan-amd. El modelo original es un transformer hibrido de tipo NemotronH con arquitectura Mixture-of-Experts (MoE) de 30B parametros totales y aproximadamente 3B parametros activos por token (de ahi la nomenclatura A3B), capaz de procesar y generar texto, imagen y otras modalidades dentro de un mismo pipeline.

Esta variante concreta aplica cuantizacion OCP MXFP4 (W4A4, round-to-nearest) mediante la herramienta Quark 0.13 sobre las 5.888 matrices de expertos enrutados, mientras que el resto de tensores conserva la precision del modelo base en BF16. El resultado es un checkpoint de aproximadamente 18.300 millones de parametros en pesos (22,9 GB en el repositorio) pensado para despliegue en GPUs AMD Instinct MI355X con ROCm, validado con vLLM y SGLang en configuracion TP1.

Su relevancia radica en que permite ejecutar un modelo MoE multimodal de 30B con requisitos de memoria reducidos en hardware AMD, algo poco habitual en el ecosistema de modelos abiertos, y en que sirve como referencia de cuantizacion MXFP4 para arquitecturas NemotronH con expertos enrutados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | NemotronH (transformer hibrido con Mixture-of-Experts), segun tag NemotronH_Nano_Omni_Reasoning_V3 |
| Parametros totales | 30B (nominal); 18.328.228.182 parametros en los pesos del checkpoint cuantizado |
| Parametros activos | Aproximadamente 3B (nomenclatura A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MXFP4 (OCP MXFP4 W4A4, round-to-nearest) en las 5.888 matrices de expertos enrutados; resto de tensores en BF16; tag 8-bit |
| Idiomas soportados | no disponible |
| Licencia | nvidia-open-model-agreement (other) |
| Formato de pesos | safetensors (con custom_code y metadatos de cuantizacion Quark en la configuracion) |

## Arquitectura y entrenamiento

El modelo base emplea la arquitectura NemotronH en su variante Nano Omni Reasoning V3, un diseno hibrido con capas de mezcla de expertos: de los 30B parametros totales, solo unos 3B se activan por token, lo que reduce el coste computacional de inferencia frente a un transformer denso equivalente. La variante Omni anade capacidades any-to-any, es decir, entrada y salida multimodal (texto e imagen, segun los smoke tests reportados). El entrenamiento del modelo original, incluidos datos, fases de RLHF/DPO y detalles de composicion del dataset, no se documenta en la informacion disponible de este repositorio; se remite a la model card del modelo base de NVIDIA.

La innovacion tecnica de esta release es la cuantizacion: las 5.888 matrices de expertos enrutados se convierten a MXFP4 con escala de bloque OCP, manteniendo el resto de tensores en BF16 para preservar la precision en capas criticas (atencion, embeddings, routers). El export sustituye los shards de pesos y su indice, y anade metadatos de Quark a la configuracion del modelo. La validacion se realizo en GPU AMD Instinct MI355X con vLLM TP1 (pruebas de texto e imagen superadas) y con SGLang TP1, aunque en este ultimo caso fue necesario un checkpoint BF16 de compatibilidad para QKV y un ajuste de runtime de Relu2 que no se incluyen en este repositorio.

## Capacidades

- Generacion de texto y razonamiento en modo thinking (etiquetas think), segun la denominacion Reasoning del modelo base.
- Procesamiento multimodal any-to-any: entrada y salida de texto e imagen, validado con smoke tests de texto e imagen.
- Razonamiento multi-paso orientado a tareas de agente, segun el pipeline any-to-any y la variante Reasoning V3.
- Capacidades de codigo y matematicas: no disponibles de forma explicita en la informacion proporcionada.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte multilingue: no disponible.
- Capacidades de audio: no disponibles.

## Casos de uso

- Inferencia multimodal en GPUs AMD Instinct: el checkpoint esta cuantizado en MXFP4 y validado en MI355X con vLLM TP1, por lo que es adecuado para desplegar un modelo omni de 30B en infraestructura ROCm sin necesidad de GPUs NVIDIA.
- Asistentes de razonamiento con modo thinking: la variante Reasoning V3 permite activar razonamiento extendido en tareas complejas, util en analisis tecnico y generacion de explicaciones paso a paso.
- Procesamiento de documentos con imagenes: al aceptar entrada de imagen y texto, puede emplearse para extraer informacion de capturas, diagramas o documentos escaneados y devolver respuestas en texto.
- Pipelines de agentes multi-paso: la combinacion de MoE con 3B parametros activos reduce la latencia por token, lo que facilita bucles de razonamiento y llamadas a herramientas en entornos de produccion.
- Prototipado de aplicaciones any-to-any: el pipeline_tag any-to-any y el formato safetensors con custom_code permiten integrar el modelo en frameworks que soporten arquitecturas NemotronH.
- Evaluacion de cuantizacion MXFP4: este repositorio sirve como referencia para medir el impacto de W4A4 en matrices de expertos frente al checkpoint BF16 original, util en investigacion sobre compresion de modelos MoE.
- Despliegue con SGLang en entornos ROCm: aunque requiere un checkpoint BF16 de compatibilidad para QKV y un ajuste de Relu2, el modelo puede ejecutarse en SGLang TP1, lo que habilita servir la aplicacion con ese runtime.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta smoke tests de texto e imagen superados en MI355X con vLLM TP1 y SGLang TP1, y senala explicitamente que esta release no incluye resultados de rendimiento de AgentX.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 22,9 GB en safetensors; con overhead de runtime (KV cache, activaciones, buffers) se recomienda al menos 32-48 GB de VRAM para contexto moderado, aunque no hay cifras oficiales publicadas.
- GPU recomendadas: AMD Instinct MI355X, unica plataforma validada explicitamente en la model card (vLLM TP1 y SGLang TP1).
- Cabe en consumer GPU: no disponible; no se ha validado en GPUs de consumo y el soporte de MXFP4 en ROCm esta orientado a Instinct.
- Opciones de despliegue: vLLM (validado), SGLang (validado con caveats de compatibilidad QKV y Relu2). No hay evidencia de soporte en llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nemotron-3-Nano-Omni-30B-A3B-Quark-MXFP4 (este) | 30B totales / ~3B activos | no disponible | MXFP4 W4A4 en expertos, BF16 en resto | NVIDIA Open Model Agreement | Hugging Face, validado en MI355X |
| nvidia/Nemotron-3-Nano-Omni-30B-A3B-Reasoning-BF16 | 30B totales / ~3B activos | no disponible | BF16 | NVIDIA Open Model Agreement | Hugging Face (modelo base) |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica comparativa directa disponible es con el checkpoint BF16 del que deriva: misma arquitectura y licencia, pero este reduce el peso de las matrices de expertos a 4 bits con escalas MXFP4, a cambio de requerir hardware con soporte MXFP4 y de no incluir los ajustes de compatibilidad de SGLang.

## Limitaciones y advertencias

- La cuantizacion MXFP4 W4A4 solo se aplica a las matrices de expertos enrutados; el impacto en calidad frente al BF16 no esta cuantificado en la informacion disponible.
- La validacion se limita a MI355X con vLLM TP1 y SGLang TP1; no hay datos de rendimiento en otras GPUs ni en configuraciones tensor-parallel mayores.
- Para SGLang es necesario un checkpoint BF16 de compatibilidad para QKV y un ajuste de runtime de Relu2 que no se incluyen en este repositorio, lo que anade friccion al despliegue.
- La licencia NVIDIA Open Model Agreement impone condiciones de uso comercial y redistribucion que deben revisarse antes de produccion; no es una licencia permisiva tipo Apache 2.0.
- No se dispone de informacion sobre idiomas soportados, sesgos, tasas de alucinacion ni longitud de contexto, por lo que estos aspectos deben validarse empiricamente antes de usar el modelo en produccion.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado y actualizado el mismo dia (14 de diciembre de 2026), por lo que su madurez y soporte comunitario son limitados.
- No se incluyen resultados de AgentX ni benchmarks publicos en esta release.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/jackhan-amd/Nemotron-3-Nano-Omni-30B-A3B-Quark-MXFP4
- Modelo base: https://huggingface.co/nvidia/Nemotron-3-Nano-Omni-30B-A3B-Reasoning-BF16
- Revision del modelo base referenciada: https://huggingface.co/nvidia/Nemotron-3-Nano-Omni-30B-A3B-Reasoning-BF16/tree/e5e9932441de940c9a62185c870ea5bcd4cd24e2
- Licencia NVIDIA Open Model Agreement: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-open-model-agreement/
