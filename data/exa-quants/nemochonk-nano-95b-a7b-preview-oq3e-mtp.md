# exa-quants/NemoChonk-Nano-95B-A7B-Preview-oQ3e-mtp

## Resumen

NemoChonk-Nano-95B-A7B-Preview-oQ3e-mtp es una cuantizacion de 3 bits del modelo Mistral 5 Nano Preview (NemoChonk 95B-A7B), un modelo de razonamiento vision-lenguaje de Mistral AI orientado a chat, programacion y tareas de agente. El modelo original es un MoE hibrido de 95,2B parametros con 6,7B activos por token y una ventana de contexto de 1M tokens, con entrada de texto e imagen. Esta version la publica exa-quants, un tercero que aplica la herramienta oMLX v0.8.6 para reducir el peso en disco a 50,0 GB (46,55 GiB).

La cuantizacion mantiene en BF16 la torre de vision y su proyector, y conserva la cabeza MTP (multi-token prediction) para decodificacion especulativa. Los expertos enrutados (90,19B parametros) pasan a 3 bits afines con grupo 64 y codigos refinados mediante oQe sobre un conjunto de calibracion multilingue; el resto de componentes (atencion, embeddings, cabeza de salida, expertos compartidos, FFN denso) permanece a 8 bits, y las normas y routers en BF16. El resultado es un modelo de 3,99 bits por peso que ocupa aproximadamente 46,55 GiB, pensado para ejecutarse en Apple Silicon a traves de la libreria mlx y la aplicacion oMLX.

Su relevancia radica en que permite desplegar localmente un modelo MoE de casi 100B con capacidad multimodal y de razonamiento en hardware de consumo, a cambio de una perdida de fidelidad frente a las versiones de 4 bits (oQ4e, 58,4 GB) o al modelo original en MXFP4.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE hibrido (atencion lineal y dispersa, 4 capas FFN densas, expertos compartidos y expertos enrutados) |
| Parametros totales | 100,16B (modelo base: 95,2B; el recuento del repo incluye cabeza MTP y torre de vision) |
| Parametros activos | 6,7B (10 expertos activos de 512 por capa MoE) |
| Longitud de contexto | 1.000.000 tokens |
| Tipos de cuantizacion | oQ3e: 3 bits afines grupo 64 en expertos enrutados; 8 bits afines grupo 64 en atencion, embeddings, cabeza de salida, expertos compartidos y FFN denso; BF16 en routers, normas, torre de vision y proyector; MXFP4 en expertos de la cabeza MTP |
| Idiomas soportados | no disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (MIT modificada) |
| Formato de pesos | safetensors (libreria mlx) |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE hibrido de Mistral AI con atencion lineal y dispersa (incluye un indexador de atencion), 512 expertos enrutados por capa de las cuales se activan 10 por token, expertos compartidos, proyecciones latentes MoE y 4 capas con FFN denso convencional. Ademas incorpora una cabeza MTP (multi-token prediction) de 3,30B parametros que habilita decodificacion especulativa, y una torre de vision con proyector de 1,67B parametros para entrada de imagen.

Sobre el entrenamiento del modelo original no se proporciona informacion en la model card de esta cuantizacion: no se detallan el numero de tokens, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. La unica referencia es que Mistral publica los expertos enrutados en MXFP4 y que esta version los recuantiza a 3 bits afines con codigos refinados (oQe) sobre el conjunto de calibracion `oqe_code_multilingual` (128 muestras x 512 tokens). Se conserva la cabeza MTP con sus expertos MXFP4 originales para no degradar la decodificacion especulativa.

## Capacidades

- Generacion de texto y razonamiento con niveles de esfuerzo configurables: `low`, `high` (por defecto) y `max` mediante `chat_template_kwargs`; no existe modo desactivado (`none` y `minimal` se mapean a `low`).
- Entrada multimodal de texto e imagen (pipeline image-text-to-text), con torre de vision y proyector preservados en BF16.
- Programacion y generacion de codigo, segun la descripcion del modelo base ("chat, coding and agent work").
- Soporte para tareas de agente y razonamiento multi-paso (el modelo base esta orientado a "agent work").
- Decodificacion especulativa mediante la cabeza MTP incluida en el repo.
- Capacidades multilingues: no disponibles de forma explicita; el conjunto de calibracion se denomina `oqe_code_multilingual`, pero no se detallan los idiomas soportados.
- Tool calling / function calling: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente de programacion local en Apple Silicon: el modelo puede generar y revisar codigo con 1M tokens de contexto, lo que permite cargar repositorios completos o ficheros extensos en una sola peticion, ejecutandose integramente en el equipo mediante oMLX.
- Analisis de documentos con imagenes: al aceptar texto e imagen, sirve para extraer informacion de capturas, diagramas o paginas escaneadas combinadas con texto largo, manteniendo la torre de vision en BF16 para preservar calidad.
- Agentes autonomos de varios pasos: el modo de razonamiento configurable (`low`, `high`, `max`) permite ajustar el coste computacional segun la complejidad de la tarea, y la cabeza MTP acelera la generacion en bucles de agente.
- Chat de contexto largo: con 1M tokens de ventana se pueden mantener conversaciones multi-turno sobre historiales extensos o bases de conocimiento cargadas en contexto, sin recuperacion externa.
- Procesamiento por lotes en estaciones de trabajo: la cuantizacion de 3 bits reduce el peso a 46,55 GiB, lo que permite ejecutar el modelo en equipos con memoria unificada de 64 GB o superior, sin GPU dedicada.
- Evaluacion e investigacion de cuantizaciones: este repo sirve para comparar la fidelidad de oQ3e frente a oQ4e (58,4 GB) y oQ2e (38,7 GB) en tareas de codigo y razonamiento, con la misma arquitectura y calibracion.
- Prototipado de aplicaciones multimodales sin conexion: al no requerir servicios en la nube, es adecuado para entornos con requisitos de privacidad donde los datos no pueden salir del dispositivo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a la ficha del modelo base (mistralai/NemoChonk-Nano-95B-A7B-Preview) para benchmarks y uso previsto, pero no incluye cifras en este repositorio.

## Requisitos de hardware

- VRAM/memoria estimada para inferencia: el repo ocupa 46,55 GiB en disco; se necesita al menos esa cantidad de memoria unificada o VRAM, mas margen para la cache KV (que crece con los 1M tokens de contexto) y para las activaciones. Con contexto largo, el requisito real supera ampliamente los 48 GB.
- GPU recomendadas: no disponible en la informacion proporcionada; el repo esta etiquetado como `mlx`, por lo que el entorno previsto es Apple Silicon (memoria unificada), no GPUs NVIDIA.
- Cabe en GPU de consumo: en Apple Silicon, previsiblemente en equipos con 64 GB o mas de memoria unificada; no se confirma compatibilidad con GPUs de consumo NVIDIA porque el formato es mlx.
- Opciones de despliegue: oMLX 0.8.6 o posterior (requisito explicito de la model card); no se mencionan vLLM, llama.cpp, Ollama ni TGI para este repo.
- Latencia y throughput estimados: no disponibles. La model card indica que la cabeza MTP permite decodificacion especulativa en oMLX, pero no aporta cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Bits/peso | Tamano | Licencia | Formato |
|---|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Preview-oQ3e-mtp (este repo) | 100,16B (6,7B activos) | 1M | 3,99 | 50,0 GB | mistral-5-ecosystem-open-weight-license | mlx / safetensors |
| NemoChonk-Nano-95B-A7B-Preview-oQ4e-mtp | 100,16B (6,7B activos) | 1M | 4,67 | 58,4 GB | mistral-5-ecosystem-open-weight-license | mlx / safetensors |
| NemoChonk-Nano-95B-A7B-Preview-oQ2e-mtp | 100,16B (6,7B activos) | 1M | 3,09 | 38,7 GB | mistral-5-ecosystem-open-weight-license | mlx / safetensors |
| mistralai/NemoChonk-Nano-95B-A7B-Preview (original) | 95,2B (6,7B activos) | 1M | no disponible (expertos en MXFP4) | no disponible | mistral-5-ecosystem-open-weight-license | no disponible |

La comparativa se limita a las variantes del mismo modelo base publicadas por el mismo autor; no se dispone de datos de benchmarks ni de modelos comparables de otros fabricantes en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion a 3 bits de los expertos enrutados introduce perdida de fidelidad frente a oQ4e y al modelo original; la propia model card recomienda oQ4e para la maxima fidelidad.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; al ser un modelo de razonamiento, conviene validar salidas en tareas criticas.
- Idiomas soportados no disponibles: no se puede garantizar el rendimiento fuera del ingles o del castellano sin evaluacion previa.
- Restricciones de licencia: la licencia Mistral 5 Ecosystem Open-Weight es una MIT modificada que exige licencia comercial separada de Mistral para negocios de Model-as-a-Service y para empresas con mas de 1.000 millones de dolares de ingresos anuales.
- Dependencia de oMLX 0.8.6 o posterior: el repo no es directamente utilizable en otros runners sin conversion.
- El contexto de 1M tokens es nominal; el consumo de memoria de la cache KV con contextos muy largos puede exceder la memoria disponible en equipos de 64 GB.
- No hay informacion sobre tool calling ni sobre el conjunto de datos de entrenamiento del modelo base, lo que dificulta evaluar sesgos.
- El recuento de parametros del repo no esta verificado y no debe usarse para inferir el tamano de pesos o la VRAM; los datos de tamano provienen de la model card.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/exa-quants/NemoChonk-Nano-95B-A7B-Preview-oQ3e-mtp
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Variante oQ4e: https://huggingface.co/exa-quants/NemoChonk-Nano-95B-A7B-Preview-oQ4e-mtp
- Variante oQ2e: https://huggingface.co/exa-quants/NemoChonk-Nano-95B-A7B-Preview-oQ2e-mtp
- Herramienta oMLX: https://github.com/jundot/omlx
- Licencia (incluida en el repo): LICENSE.md
