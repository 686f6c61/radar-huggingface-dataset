# exa-quants/NVIDIA-Nemotron-3.5-Bolt-74B-A9B-oQ6e

## Resumen

NVIDIA-Nemotron-3.5-Bolt-74B-A9B-oQ6e es una cuantizacion de 6 bits del modelo NVIDIA Nemotron 3.5 Bolt 74B-A9B en su version BF16, publicada por el usuario exa-quants bajo el ecosistema oMLX. El modelo original es un vision-language model de NVIDIA orientado a razonamiento, chat, codigo y tareas de agente, con una arquitectura hibrida Mamba-2/Transformer en configuracion MoE de 74B parametros totales y 9B activos, y una ventana de contexto de 256K tokens que acepta texto, imagen y video como entrada.

La relevancia de esta version radica en que reduce el peso en disco de los 74.89B parametros a 59.38 GiB (63.8 GB) manteniendo el vision tower (C-RADIO v4-H) y su proyector en BF16, de modo que las capacidades multimodales no se degradan por la cuantizacion. Solo los expertos enrutados bajan a 6 bits; el resto de proyecciones se mantienen mayoritariamente en 8 bits, con los routers, normas y el tower de vision en BF16.

El modelo esta pensado para ejecutarse en Apple Silicon mediante MLX y la aplicacion oMLX, y hereda la licencia OpenMDW-1.1 del modelo base de NVIDIA. No se dispone de datos de descargas ni de likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida Mamba-2 / Transformer con MoE (40 capas Mamba-2, 8 capas de atencion, 40 capas MoE con 512 expertos enrutados cada una) |
| Parametros totales | 74.89B |
| Parametros activos | 9B |
| Longitud de contexto | 256K tokens |
| Tipos de cuantizacion | oQ6e (mixed precision: 6-bit affine group 64 en expertos enrutados; 8-bit affine group 64 en mezcladores Mamba-2, atencion, embeddings y cabeza de salida; BF16 en routers, normas, conv, A, D y vision tower) |
| Idiomas soportados | no disponible |
| Licencia | OpenMDW-1.1 (heredada del modelo base) |
| Formato de pesos | safetensors (MLX), tamano de repo 63.8 GB / 59.38 GiB |
| Vision tower | C-RADIO v4-H en BF16 (0.84B parametros) |
| Cuantizador | oMLX v0.8.6rc2, calibracion imatrix sobre `oqe_code_multilingual` (128 muestras x 512 tokens) |
| Bits por peso efectivos | 6.81 |

## Arquitectura y entrenamiento

El modelo base es un hibrido Mamba-2/Transformer con capas MoE. Concretamente, segun la tabla de cuantizacion de la model card, contiene 40 capas Mamba-2 (4.39B parametros en mezcladores), 8 capas de atencion (incluidas en el bloque de 2.38B junto con el experto compartido y las proyecciones latentes del MoE) y 40 capas MoE con 512 expertos enrutados cada una (66.14B parametros). Los embeddings y la cabeza de salida suman 1.07B, los routers y normas 0.06B, y el vision tower con su proyector 0.84B. El total es de 74.89B parametros con 9B activos por token.

La cuantizacion oQ6e aplica 6 bits solo a los expertos enrutados y mantiene en 8 bits el resto de proyecciones (con algunas excepciones puntuales a 6 bits en 7 de 80 proyecciones Mamba-2 y 3 de 32 proyecciones de atencion). Los routers, normas, parametros conv, A, D y el vision tower permanecen en BF16. La calibracion imatrix se realizo sobre el dataset `oqe_code_multilingual` con 128 muestras de 512 tokens. El modelo fue cuantizado desde la revision `e09a4ced` del BF16 de NVIDIA, no desde la build de 2 bits de 24 GB.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO en el modelo base, ya que la model card remite a la de NVIDIA para esos detalles. Tampoco se menciona decodificacion especulativa nativa: la model card indica que Bolt no tiene cabeza MTP, pero NVIDIA ofrece un drafter LiLiCorr en formato MLX como modelo separado.

## Capacidades

- Generacion de texto y razonamiento con modo de pensamiento activado por defecto (se puede desactivar mediante `chat_template_kwargs` con `enable_thinking: false`).
- Entrada multimodal: texto, imagen y video (pipeline `image-text-to-text`).
- Generacion de codigo y tareas de programacion, segun la descripcion del modelo base ("chat, coding and agent work").
- Soporte de agentes y razonamiento multi-paso, orientado explicitamente a "agent work".
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Tool calling / function calling: no se detalla en la model card, aunque el enfoque a agentes sugiere soporte; no confirmado.
- Modo de pensamiento configurable por peticion.
- Compatibilidad con decodificacion especulativa mediante el drafter LiLiCorr de NVIDIA en formato MLX (requiere un motor con soporte LiLiCorr).

## Casos de uso

- Asistente de codigo en local sobre Apple Silicon: el modelo puede generar y revisar codigo con 256K tokens de contexto, lo que permite cargar repositorios completos o ficheros extensos en una sola ventana; la cuantizacion oQ6e reduce el peso a 59.38 GiB para que quepa en equipos con memoria unificada alta.
- Agentes autonomos multi-paso: su orientacion a "agent work" y el modo de pensamiento activado por defecto lo hacen adecuado para tareas que requieren planificacion y ejecucion iterativa, con la posibilidad de desactivar el razonamiento para reducir latencia en pasos simples.
- Analisis de documentos con imagenes y video: el vision tower C-RADIO v4-H en BF16 permite procesar capturas, diagramas o fotogramas de video junto con texto, util en revision de documentacion tecnica o extraccion de informacion de imagenes.
- Chat conversacional de contexto largo: los 256K tokens permiten mantener conversaciones multi-turno con historial extenso o documentos de referencia largos sin truncar.
- Generacion asistida en pipelines de desarrollo: integrable en flujos de revision de codigo o generacion de tests mediante la API de MLX/oMLX, aprovechando el soporte de modo thinking para tareas que requieren razonamiento previo.
- Aceleracion con decodificacion especulativa: combinado con el drafter LiLiCorr en MLX, puede reducir la latencia en generacion autoregresiva en escenarios de produccion local donde el throughput importa.
- Procesamiento de video para resumenes o descripcion: la entrada de video junto con texto permite generar descripciones o resumenes de clips, aunque no se detallan limites de duracion o resolucion en la informacion disponible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card de esta cuantizacion remite a la de NVIDIA (`nvidia/NVIDIA-Nemotron-3.5-Bolt-74B-A9B-BF16`) para benchmarks, datos de entrenamiento y uso previsto, pero no se incluyen cifras en la informacion proporcionada.

## Requisitos de hardware

- VRAM/memoria estimada para inferencia: el repo ocupa 59.38 GiB (63.8 GB) en disco; en Apple Silicon con memoria unificada se necesita al menos esa cantidad mas overhead del runtime MLX, por lo que se recomienda un equipo con 64 GB o mas de memoria unificada (idealmente 96 GB o 128 GB para margen de contexto y KV cache).
- GPU recomendadas: el modelo esta en formato MLX, por lo que el destino principal son chips Apple Silicon (series M con memoria unificada alta). No se proporcionan requisitos para GPU NVIDIA en esta ficha.
- Cabe en consumer GPU: no en GPUs consumer convencionales de 24 GB; requiere memoria unificada de gama alta en Apple Silicon.
- Opciones de despliegue: aplicacion oMLX (descargando el repo en la carpeta de modelos de oMLX) y motores MLX con soporte LiLiCorr para decodificacion especulativa. No se mencionan vLLM, llama.cpp, Ollama ni TGI para esta cuantizacion concreta.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.
- Existe una version de mayor precision (oQ8e) y un drafter LiLiCorr en MLX como repos separados del mismo autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Formato |
|---|---|---|---|---|---|
| NVIDIA-Nemotron-3.5-Bolt-74B-A9B-oQ6e (este) | 74.89B totales / 9B activos | 256K | Texto, imagen, video | OpenMDW-1.1 | MLX safetensors, 59.38 GiB |
| NVIDIA-Nemotron-3.5-Bolt-74B-A9B-oQ8e | 74.89B totales / 9B activos | 256K | Texto, imagen, video | OpenMDW-1.1 | MLX safetensors (mayor precision) |
| NVIDIA-Nemotron-3.5-Bolt-74B-A9B-BF16 | 74.89B totales / 9B activos | 256K | Texto, imagen, video | OpenMDW-1.1 | BF16 safetensors |
| NVIDIA-Nemotron-3.5-Bolt-74B-A9B-24GB-LiLiCorr-MLX | drafter (no disponible) | no disponible | no disponible | no disponible | MLX (drafter para decodificacion especulativa) |

La comparativa se limita a variantes del mismo modelo base y al drafter asociado, ya que no se dispone de informacion sobre modelos alternativos de la misma categoria en los datos proporcionados.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada; se remite a la model card de NVIDIA para detalles sobre sesgos y uso previsto.
- Riesgo de alucinacion: no se documenta en la model card; como modelo de razonamiento con modo thinking activado por defecto, conviene validar salidas en tareas criticas.
- Limitaciones de contexto o idioma: el contexto es de 256K tokens; los idiomas soportados no estan disponibles en la informacion proporcionada.
- Restricciones de licencia: la licencia OpenMDW-1.1 se hereda del modelo base; es necesario revisar sus terminos para uso comercial, ya que la model card indica "license: other" con `license_name: openmdw-1.1` y enlaza al texto completo. El texto de la licencia esta incluido en el repo.
- La cuantizacion oQ6e reduce precision en los expertos enrutados a 6 bits, lo que puede introducir degradacion frente al BF16 en tareas sensibles; la model card no cuantifica esa perdida.
- El modelo esta en formato MLX, por lo que no es directamente ejecutable en GPUs NVIDIA con los motores habituales (vLLM, TGI, llama.cpp) sin conversion.
- Requiere un motor con soporte LiLiCorr para aprovechar la decodificacion especulativa; sin el, la latencia sera la de generacion autoregresiva estandar.
- El modelo base no tiene cabeza MTP, por lo que la decodificacion especulativa depende del drafter externo.
- No se dispone de datos de descargas ni likes (0 en ambos), lo que impide valorar su adopcion en la comunidad.
- El recuento de parametros se indica como no verificado en la informacion de Hugging Face; no se deben inferir tamanos de pesos ni VRAM a partir de el.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/exa-quants/NVIDIA-Nemotron-3.5-Bolt-74B-A9B-oQ6e
- Modelo base BF16: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Bolt-74B-A9B-BF16
- Version oQ8e: https://huggingface.co/exa-quants/NVIDIA-Nemotron-3.5-Bolt-74B-A9B-oQ8e
- Drafter LiLiCorr en MLX: https://huggingface.co/exa-quants/NVIDIA-Nemotron-3.5-Bolt-74B-A9B-24GB-LiLiCorr-MLX
- Herramienta oQ / oMLX: https://github.com/jundot/omlx
- Licencia OpenMDW-1.1: https://openmdw.ai/license/1-1/
