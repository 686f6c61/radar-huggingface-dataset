# nativ-community/NemoChonk-Nano-95B-A7B-Preview-8bit

## Resumen

NemoChonk-Nano-95B-A7B-Preview-8bit es una conversion cuantizada de Mistral NemoChonk Nano 95B A7B Preview, un modelo multimodal de tipo image-text-to-text desarrollado originalmente por Mistral AI y redistribuido por nativ-community en formato MLX para Apple silicon. El modelo base sigue la arquitectura Mistral 5 con un diseno MoE (Mixture of Experts) de 95B parametros totales y 7B activos, e incorpora un encoder de vision para entrada de imagen y texto.

Esta version concreta aplica una cuantizacion mixta: 248 proyecciones del lenguaje (atencion y feed-forward) en 8-bit affine con grupos de 64, mientras que los expertos enrutados se mantienen en su formato original MXFP4 con grupos de 32. El encoder de vision, embeddings, output head, routers y normalizacion se preservan en precision nativa. Los tensores objetivo ocupan 58,14 GB y el archivo MTP (multi-token prediction) anadido suma 1,88 GB, con un tamano total de repositorio de 60,1 GB.

Su relevancia radica en hacer viable la ejecucion local de un modelo multimodal de 95B parametros en Macs con Apple silicon mediante MLX-VLM, incluyendo decodificacion especulativa nativa con el drafter MTP incluido, y bajo la licencia Mistral 5 Ecosystem Open-Weight License.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mistral 5 con MoE y encoder de vision (multimodal image-text-to-text) |
| Parametros totales | 95B (segun el identificador del modelo) |
| Parametros activos | 7B (segun el identificador "A7B") |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8-bit affine (grupos de 64) en proyecciones de lenguaje; MXFP4 (grupos de 32) en expertos enrutados; precision nativa en vision, embeddings, head, routers y normalizacion |
| Idiomas soportados | no disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (other) |
| Formato de pesos | safetensors (MLX), incluye archivo mtp-native.safetensors |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Mistral 5 con un diseno de mezcla de expertos (MoE): 95B parametros totales con 7B activos por token, lo que reduce el coste computacional de inferencia frente a un modelo denso equivalente. Al ser un modelo image-text-to-text, incorpora un encoder de vision que procesa imagenes junto con el texto de entrada. El checkpoint incluye un drafter MTP (multi-token prediction) original de Mistral que permite decodificacion especulativa para acelerar la generacion.

En esta conversion de nativ-community, las 248 proyecciones del lenguaje (atencion y feed-forward) se cuantizan a 8-bit affine con grupos de 64, mientras que los expertos enrutados, que concentran la mayor parte de los pesos, conservan el formato MXFP4 original con grupos de 32. El encoder de vision, los embeddings, el output head, los routers y las capas de normalizacion se mantienen en precision nativa del modelo. No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens, ni si hubo etapas de RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento, con soporte de un parametro `--reasoning-effort` que sugiere modos de esfuerzo de razonamiento configurables.
- Procesamiento de imagenes (image-text-to-text): respuesta a preguntas visuales mediante entrada de imagen y prompt de texto.
- Decodificacion especulativa nativa mediante el drafter MTP incluido en el checkpoint (`mtp-native.safetensors`), activable o desactivable con `--no-mtp`.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.

## Casos de uso

- Preguntas visuales locales en Mac: el modelo acepta una imagen via `--image` y un prompt de texto para responder preguntas sobre el contenido visual, ejecutandose integramente en Apple silicon con MLX-VLM sin depender de la nube.
- Asistentes de escritorio privados: al ejecutarse en local con 58,14 GB de tensores, permite mantener conversaciones y analisis de documentos o capturas sin enviar datos a servidores externos.
- Prototipado multimodal en investigacion: util para evaluar modelos MoE de 95B con vision en entornos de desarrollo con Apple silicon, aprovechando el drafter MTP para reducir latencia en generaciones largas.
- Generacion de codigo asistida con contexto visual: combinando entrada de imagen (diagramas, capturas de pantalla) y texto para generar o explicar codigo, siempre que el rendimiento lo permita en el hardware disponible.
- Analisis de imagenes tecnicas: extraccion de informacion de esquemas, graficos o documentacion escaneada mediante el encoder de vision preservado en precision nativa.
- Evaluacion comparativa de cuantizaciones: el repositorio forma parte de una coleccion de formatos de cuantizacion de nativ-community, por lo que sirve para medir el impacto de 8-bit affine frente a otras variantes en calidad y memoria.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: los tensores objetivo ocupan 58,14 GB y el archivo MTP anade 1,88 GB (60,1 GB de repositorio). La memoria en tiempo de ejecucion depende ademas de la longitud de contexto y la configuracion de cache.
- GPU recomendadas: disenado para Apple silicon mediante MLX; no se especifican modelos concretos de GPU NVIDIA en la informacion disponible.
- Cabe en consumer GPU: no disponible; el formato MLX esta orientado a Macs con memoria unificada, no a GPUs consumer convencionales.
- Opciones de despliegue: MLX-VLM (revision ff87dd13 de Neywa-Labs/mlx-vlm para MTP automatico), con comando `python -m mlx_vlm generate`. Otras opciones como vLLM, llama.cpp, Ollama o TGI no estan documentadas para este checkpoint.
- Latencia y throughput: no disponibles; el drafter MTP permite decodificacion especulativa, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Preview-8bit (este) | 95B totales / 7B activos | no disponible | MLX safetensors, 8-bit + MXFP4 | mistral-5-ecosystem-open-weight-license | Hugging Face, 55 descargas |
| mistralai/NemoChonk-Nano-95B-A7B-Preview (base) | 95B totales / 7B activos | no disponible | safetensors nativo | mistral-5-ecosystem-open-weight-license | Hugging Face (modelo original de Mistral) |
| Otras variantes de cuantizacion de nativ-community | 95B totales / 7B activos | no disponible | distintas cuantizaciones MLX | mistral-5-ecosystem-open-weight-license | Coleccion en Hugging Face |

No se dispone de datos de rendimiento comparativo ni de modelos alternativos de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada; se remite a la model card del modelo base de Mistral.
- Riesgo de alucinacion: inherente a los modelos de lenguaje; no se documentan evaluaciones especificas para esta conversion.
- Limitaciones de contexto o idioma: la longitud de contexto y los idiomas soportados no estan disponibles en la informacion proporcionada.
- Restricciones de licencia: la Mistral 5 Ecosystem Open-Weight License es una licencia "other" con terminos propios; es necesario revisar LICENSE.md antes de cualquier uso comercial.
- La cuantizacion 8-bit affine puede degradar la calidad respecto al checkpoint original; la model card no publica evaluaciones de la perdida de precision.
- El checkpoint esta orientado a MLX y Apple silicon; no es directamente utilizable en ecosistemas CUDA sin conversion adicional.
- El recuento de parametros no esta verificado y no debe inferirse tamano de pesos ni VRAM a partir de el.
- Requiere una revision concreta de MLX-VLM (ff87dd13) para el soporte automatico de MTP; versiones antiguas necesitan `--draft-model`.

## Enlaces

- Hugging Face: https://huggingface.co/nativ-community/NemoChonk-Nano-95B-A7B-Preview-8bit
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Revision del checkpoint base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview/tree/9cd610c3f4de49ebdaed5ca745acee74757713d6
- Coleccion de cuantizaciones: https://huggingface.co/collections/nativ-community/mistral-5-6b299961ca8bd1ae2182cdea
- MLX-VLM (fork con soporte MTP): https://github.com/Neywa-Labs/mlx-vlm/tree/ff87dd133c86ba61475517a3ef0fd2fa4a0efe54
- Sitio de Nativ: https://runnativ.ai/
- Licencia: LICENSE.md en el repositorio de Hugging Face
