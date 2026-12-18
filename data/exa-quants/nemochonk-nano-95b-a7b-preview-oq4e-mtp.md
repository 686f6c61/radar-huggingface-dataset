# exa-quants/NemoChonk-Nano-95B-A7B-Preview-oQ4e-mtp

## Resumen

NemoChonk-Nano-95B-A7B-Preview-oQ4e-mtp es una cuantizacion de 4 bits del modelo Mistral 5 Nano Preview (NemoChonk 95B-A7B), un modelo de razonamiento y vision-lenguaje de tipo MoE hibrido publicado por Mistral AI. La cuantizacion la produce el usuario exa-quants mediante la herramienta oMLX v0.8.6 con el esquema oQ4e, un formato de precision mixta calibrado con imatrix sobre el conjunto `oqe_code_multilingual` (128 muestras de 512 tokens).

El modelo base combina 95.200 millones de parametros totales con 6.700 millones activos por token, una ventana de contexto de 1 millon de tokens y entrada multimodal (texto e imagen). Esta orientado a chat, generacion de codigo y flujos de trabajo con agentes. La cuantizacion conserva la torre de vision y su proyector en BF16, asi como la cabeza MTP (multi-token prediction) para decodificacion especulativa, y mantiene los expertos enrutados en MXFP4 tal como los publica Mistral.

Su relevancia practica reside en que reduce el peso en disco a 58,4 GB (54,42 GiB), con una media de 4,67 bits por peso, lo que permite ejecutar un modelo MoE de 95B en hardware Apple con oMLX manteniendo capacidades multimodales y decodificacion especulativa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE hibrido con atencion lineal y dispersa, torre de vision y cabeza MTP |
| Parametros totales | 95,2B (modelo base); 100,16B contando todos los componentes del repo cuantizado |
| Parametros activos | 6,7B |
| Longitud de contexto | 1.000.000 de tokens |
| Tipos de cuantizacion | oQ4e (precision mixta: MXFP4 grupo 32 en expertos enrutados, 8-bit affine grupo 64 en atencion, embeddings, expertos compartidos y FFN denso, BF16 en routers, normas, torre de vision y proyector) |
| Idiomas soportados | no disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (MIT modificada) |
| Formato de pesos | safetensors (formato oMLX / MLX), 4 bits, 58,4 GB en disco |

## Arquitectura y entrenamiento

El modelo base es un MoE hibrido de Mistral con 512 expertos enrutados por capa y 10 expertos activos por token, combinados con un experto compartido y proyecciones latentes MoE. La atencion combina mecanismos lineales y dispersos con un indexador propio, y el modelo incorpora una torre de vision con proyector para entrada de imagenes, ademas de una cabeza MTP de 3.300 millones de parametros destinada a decodificacion especulativa.

La cuantizacion de exa-quants aplica el esquema oQ4e de oMLX v0.8.6: los expertos enrutados (90,19B parametros) se mantienen en MXFP4 con grupo 32 (4,25 bits por peso), mientras que la atencion y su indexador (2,19B), los embeddings y la cabeza de salida (1,61B), el experto compartido y las proyecciones latentes (0,84B) y el FFN denso de 4 capas (0,30B) se cuantizan a 8 bits affine con grupo 64. Los routers y las normas permanecen en BF16, y la torre de vision y el proyector (1,67B) se conservan integros en BF16. El calibrado imatrix se realizo sobre `oqe_code_multilingual` con 128 muestras de 512 tokens. No se dispone de detalles sobre el dataset de entrenamiento del modelo base, el numero de tokens vistos ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento con niveles de esfuerzo configurables (`low`, `high` por defecto y `max` mediante `reasoning_effort` en el chat template; no existe modo desactivado).
- Generacion de codigo y tareas de programacion, segun el uso previsto declarado por Mistral.
- Entrada multimodal de texto e imagen (pipeline `image-text-to-text`) gracias a la torre de vision conservada en BF16.
- Flujos de trabajo con agentes y razonamiento multi-paso.
- Decodificacion especulativa mediante la cabeza MTP incluida en el repo.
- Ventana de contexto de hasta 1 millon de tokens para conversaciones y documentos extensos.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con historial muy largo gracias a su ventana de 1 millon de tokens, manteniendo el contexto de interacciones previas sin truncar.
- Generacion de codigo en produccion: puede integrarse en pipelines de revision o generacion asistida de codigo, con la cabeza MTP activando decodificacion especulativa para reducir la latencia en entornos oMLX.
- Analisis de documentos con imagenes: al aceptar texto e imagen, resulta adecuado para extraer informacion de capturas, diagramas o documentos escaneados dentro de un flujo de razonamiento.
- Agentes autonomos de varios pasos: el soporte de razonamiento configurable (`low`/`high`/`max`) permite ajustar el coste computacional segun la complejidad de la tarea del agente.
- Asistente de investigacion sobre corpus extensos: el contexto de 1M tokens permite cargar articulos, informes o repositorios completos y hacer preguntas sobre ellos en una sola sesion.
- Despliegue local en equipos Apple: al estar en formato MLX y ocupar 58,4 GB, permite ejecutar un MoE de 95B en estaciones de trabajo con memoria unificada amplia sin depender de la nube.
- Evaluacion de cuantizaciones: como variante oQ4e de una familia con oQ3e y oQ2e, sirve para comparar el impacto de la precision en tareas de codigo y razonamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a la ficha de Mistral del modelo base para consultar benchmarks y uso previsto.

## Requisitos de hardware

- VRAM o memoria unificada estimada: el repo ocupa 58,4 GB (54,42 GiB) en disco; la inferencia requiere al menos esa cantidad de memoria mas el espacio para la cache KV, que crece con la longitud de contexto.
- GPU recomendadas: no disponible en la informacion proporcionada; el formato es MLX, orientado a silicio Apple (series M con memoria unificada amplia).
- Cabe en GPU de consumo: no disponible; el tamano de 58,4 GB supera la VRAM de las GPU de consumo habituales, por lo que no se espera que quepa en tarjetas como RTX 4090 sin mecanismos adicionales no documentados.
- Opciones de despliegue: oMLX 0.8.6 o posterior (requisito explicito de la model card); no se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: no disponibles; la model card solo indica que la cabeza MTP permite decodificacion especulativa en oMLX.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Tamano | Licencia |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Preview-oQ4e-mtp (este) | 95,2B totales / 6,7B activos | 1M | oQ4e, 4,67 bits/peso | 58,4 GB | mistral-5-ecosystem-open-weight-license |
| NemoChonk-Nano-95B-A7B-Preview-oQ3e-mtp | 95,2B totales / 6,7B activos | 1M | oQ3e, 3,99 bits/peso | 50,0 GB | mistral-5-ecosystem-open-weight-license |
| NemoChonk-Nano-95B-A7B-Preview-oQ2e-mtp | 95,2B totales / 6,7B activos | 1M | oQ2e, 3,09 bits/peso | 38,7 GB | mistral-5-ecosystem-open-weight-license |
| mistralai/NemoChonk-Nano-95B-A7B-Preview (base) | 95,2B totales / 6,7B activos | 1M | sin cuantizar | no disponible | mistral-5-ecosystem-open-weight-license |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: no se documenta en la model card; como modelo generativo de lenguaje, debe validarse su salida en tareas criticas.
- Limitaciones de idioma: la lista de idiomas soportados no esta disponible, por lo que no puede confirmarse el soporte de castellano.
- Restricciones de licencia: la licencia mistral-5-ecosystem-open-weight-license es una MIT modificada que exige licencia comercial separada de Mistral para negocios de Model-as-a-Service y para empresas con ingresos anuales superiores a 1.000 millones de dolares.
- Requisito de software: necesita oMLX 0.8.6 o posterior; no es compatible con otros runtimes de inferencia segun la informacion disponible.
- Modo de razonamiento: no existe opcion para desactivarlo; `none` y `minimal` se mapean a `low`, lo que implica un coste minimo de razonamiento en cada peticion.
- Muestreo recomendado: temperatura 1.0, top-p 1.0 y min-p 0.005 segun Mistral; desviarse puede degradar la calidad.
- El recuento de parametros del repo (100,16B) incluye la cabeza MTP y la torre de vision, por lo que difiere de los 95,2B del modelo base.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/exa-quants/NemoChonk-Nano-95B-A7B-Preview-oQ4e-mtp
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Variante oQ3e: https://huggingface.co/exa-quants/NemoChonk-Nano-95B-A7B-Preview-oQ3e-mtp
- Variante oQ2e: https://huggingface.co/exa-quants/NemoChonk-Nano-95B-A7B-Preview-oQ2e-mtp
- Herramienta oMLX: https://github.com/jundot/omlx
