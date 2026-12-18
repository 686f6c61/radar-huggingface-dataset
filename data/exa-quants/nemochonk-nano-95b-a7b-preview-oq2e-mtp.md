# exa-quants/NemoChonk-Nano-95B-A7B-Preview-oQ2e-mtp

## Resumen

NemoChonk-Nano-95B-A7B-Preview-oQ2e-mtp es una cuantizacion de 2 bits del modelo Mistral 5 Nano Preview (NemoChonk 95B-A7B), publicado por el usuario exa-quants. Se trata de un modelo de lenguaje y vision de tipo mixto (MoE hibrido) orientado a razonamiento, generacion de codigo y tareas de agente, con 95.2B de parametros totales, 6.7B activos por token y una ventana de contexto de 1M de tokens. Acepta texto e imagen como entrada.

La relevancia de esta ficha radica en que reduce el peso en disco del modelo original a 36.05 GiB (38.7 GB) mediante cuantizacion mixta: los expertos enrutados se comprimen a 2 bits afines con codigos refinados (oQe) y el resto de componentes se mantiene en 8 bits o BF16, incluyendo la torre de vision y la cabeza MTP para decodificacion especulativa. Esto permite ejecutar un modelo de 100B parametros en hardware con menos memoria, a costa de una fidelidad inferior a las variantes oQ3e y oQ4e del mismo autor.

El modelo esta pensado para su uso con oMLX 0.8.6 o superior, la libreria de cuantizacion y ejecucion en Apple Silicon. La licencia heredada es la Mistral 5 Ecosystem Open-Weight License, una licencia tipo MIT modificada con restricciones para empresas de mas de 1.000 millones de dolares de ingresos anuales y para negocios de Model-as-a-Service.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE hibrido con atencion lineal y dispersa, torre de vision y cabeza MTP |
| Parametros totales | 100.16B (segun desglose de la model card; el nombre del repo indica 95B) |
| Parametros activos | 6.7B (10 expertos activos de 512 por capa MoE) |
| Longitud de contexto | 1.000.000 tokens |
| Tipos de cuantizacion | oQ2e: expertos enrutados a 2 bits afines (grupo 64), resto a 8 bits afines, routers/norms y torre de vision en BF16, cabeza MTP con expertos MXFP4 |
| Idiomas soportados | no disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (MIT modificada con restricciones) |
| Formato de pesos | safetensors (libreria mlx) |
| Tamano en disco | 38.7 GB (36.05 GiB) |
| Bits por peso (media) | 3.09 |
| Cuantizador | oMLX v0.8.6, oQ2e, calibrado con imatrix sobre `oqe_code_multilingual` (128 muestras x 512 tokens) |
| Modelo base | mistralai/NemoChonk-Nano-95B-A7B-Preview (revision 9cd610c3) |

## Arquitectura y entrenamiento

El modelo base es un MoE hibrido de 95.2B parametros con 6.7B activos, que combina atencion lineal y atencion dispersa con un indexador, 512 expertos enrutados por capa (10 activos por token), un experto compartido, proyecciones latentes MoE y 4 capas de FFN denso. Incluye una torre de vision con proyector (1.67B parametros en BF16) y una cabeza MTP (3.30B parametros) para decodificacion especulativa. La ventana de contexto es de 1M de tokens.

Los datos de entrenamiento del modelo base (numero de tokens, composicion del dataset, uso de RLHF o DPO) no estan disponibles en la informacion proporcionada. La cuantizacion oQ2e se realizo con oMLX v0.8.6: los expertos enrutados, que Mistral publica en MXFP4, se recuantizaron a 2 bits afines con refinamiento de codigos (oQe) contra un conjunto de calibracion multilingue de codigo (`oqe_code_multilingual`, 128 muestras x 512 tokens). El resto de componentes se mantiene en 8 bits, y la cabeza MTP conserva los expertos MXFP4 originales de Mistral. La innovacion principal de esta variante es la reduccion de tamano manteniendo la torre de vision y la cabeza MTP, lo que habilita decodificacion especulativa incluso en la version de 2 bits.

## Capacidades

- Generacion de texto y razonamiento con niveles de esfuerzo configurables (`low`, `high` por defecto, `max`); no existe modo desactivado (`none` y `minimal` se mapean a `low`).
- Generacion de codigo y matematicas, orientada a tareas de programacion y agentes.
- Vision-lenguaje: entrada de texto e imagen (pipeline image-text-to-text), con torre de vision y proyector en BF16.
- Soporte de tool calling y function calling segun la model card del modelo base (orientado a trabajo de agente).
- Razonamiento multi-paso y uso como agente.
- Decodificacion especulativa mediante la cabeza MTP incluida.
- Capacidades multilingues: el conjunto de calibracion es multilingue, pero los idiomas soportados no estan disponibles.
- Modo de razonamiento con etiquetas think gestionado por `reasoning_effort`.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto muy largo gracias a su ventana de 1M de tokens, manteniendo el historial completo sin truncar.
- Generacion de codigo en produccion: soporta tool calling y razonamiento multi-paso, por lo que puede integrarse en pipelines de CI/CD para revision de codigo, generacion de tests o correccion de errores.
- Agentes autonomos: la combinacion de MoE con 6.7B activos, tool calling y contexto de 1M permite ejecutar bucles de agente con muchas llamadas a herramientas sin agotar el contexto.
- Analisis de documentos con imagenes: al aceptar texto e imagen, puede extraer informacion de capturas, diagramas o documentos escaneados junto con texto largo.
- Asistente de programacion local en Apple Silicon: al estar cuantizado en formato MLX y ocupar 36.05 GiB, puede cargarse en equipos con memoria unificada alta (por ejemplo, Mac Studio de 64 GB o superior) mediante oMLX.
- Razonamiento sobre codebases extensas: el contexto de 1M tokens permite analizar repositorios completos o grandes conjuntos de archivos en una sola pasada.
- Generacion aumentada por recuperacion (RAG) con imagenes: combinando vision y contexto largo para responder preguntas sobre documentacion tecnica que incluya figuras.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a la ficha del modelo base (mistralai/NemoChonk-Nano-95B-A7B-Preview) para benchmarks y uso previsto. No se deben inferir cifras de rendimiento a partir del nombre del repositorio ni del recuento de parametros.

## Requisitos de hardware

- VRAM/memoria estimada para inferencia: el repo ocupa 36.05 GiB en disco; la carga en memoria requiere al menos esa cantidad mas overhead de runtime, por lo que se recomienda un minimo de 48 GB de memoria unificada o VRAM.
- GPU recomendadas: no disponible de forma especifica; el formato es MLX, orientado a Apple Silicon (M-series). No se indica soporte para A100, H100 ni RTX 4090 en la informacion proporcionada.
- Cabe en consumer GPU: no disponible; el formato MLX y el tamano de 36.05 GiB apuntan a equipos Apple Silicon con memoria unificada alta, no a GPUs consumer convencionales.
- Opciones de despliegue: oMLX 0.8.6 o superior (requisito explicito). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible. La decodificacion especulativa con la cabeza MTP puede mejorar el throughput, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Tamano | Licencia |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Preview-oQ2e-mtp (este) | 100.16B totales, 6.7B activos | 1M | 2 bits (expertos), 8 bits (resto) | 38.7 GB | Mistral 5 Ecosystem Open-Weight |
| NemoChonk-Nano-95B-A7B-Preview-oQ3e-mtp | 100.16B totales, 6.7B activos | 1M | 3 bits (expertos), 8 bits (resto) | 50.0 GB | Mistral 5 Ecosystem Open-Weight |
| NemoChonk-Nano-95B-A7B-Preview-oQ4e-mtp | 100.16B totales, 6.7B activos | 1M | MXFP4 (expertos), 8 bits (resto) | 58.4 GB | Mistral 5 Ecosystem Open-Weight |
| mistralai/NemoChonk-Nano-95B-A7B-Preview (base) | 95.2B totales, 6.7B activos | 1M | MXFP4 (expertos) | no disponible | Mistral 5 Ecosystem Open-Weight |

La comparativa se limita a las variantes del mismo modelo base publicadas por el mismo autor, ya que no se dispone de datos de modelos externos comparables en la informacion proporcionada. La diferencia entre variantes es el compromiso entre tamano y fidelidad: oQ2e es la mas pequena (38.7 GB, 3.09 bits/peso) y oQ4e la de mayor fidelidad (58.4 GB, 4.67 bits/peso).

## Limitaciones y advertencias

- La cuantizacion a 2 bits de los expertos enrutados degrada la fidelidad respecto a oQ3e y oQ4e; el propio autor recomienda oQ4e para maxima fidelidad.
- Requiere oMLX 0.8.6 o superior; no es compatible con otros runtimes de inferencia segun la informacion disponible.
- La licencia Mistral 5 Ecosystem Open-Weight es una MIT modificada: los negocios de Model-as-a-Service y las empresas con mas de 1.000 millones de dolares de ingresos anuales necesitan una licencia comercial separada de Mistral.
- Los idiomas soportados no estan disponibles; el conjunto de calibracion es multilingue, pero no se garantiza cobertura de idiomas concretos.
- No hay benchmarks publicados para esta cuantizacion; el rendimiento real debe validarse contra el modelo base.
- El recuento de parametros del nombre del repo (95B) no coincide con el desglose de la model card (100.16B); el propio autor advierte que el recuento no esta verificado.
- Riesgo de alucinacion y sesgos: no se aportan datos especificos, pero son riesgos habituales en modelos de lenguaje de este tipo.
- El modo de razonamiento no se puede desactivar por completo (`none` y `minimal` se mapean a `low`), lo que puede incrementar el coste computacional en tareas simples.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/exa-quants/NemoChonk-Nano-95B-A7B-Preview-oQ2e-mtp
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Variante oQ4e: https://huggingface.co/exa-quants/NemoChonk-Nano-95B-A7B-Preview-oQ4e-mtp
- Variante oQ3e: https://huggingface.co/exa-quants/NemoChonk-Nano-95B-A7B-Preview-oQ3e-mtp
- Repositorio oMLX: https://github.com/jundot/omlx
- Licencia: LICENSE.md incluido en el repositorio
