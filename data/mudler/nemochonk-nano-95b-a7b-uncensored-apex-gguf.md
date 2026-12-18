# mudler/NemoChonk-Nano-95B-A7B-Uncensored-APEX-GGUF

## Resumen

NemoChonk-Nano-95B-A7B-Uncensored-APEX-GGUF es una cuantizacion GGUF del modelo OpenUncensored/NemoChonk-Nano-95B-A7B-Uncensored, a su vez una version con los rechazos eliminados (abliteration por ablacion direccional) de mistralai/NemoChonk-Nano-95B-A7B-Preview. El modelo base es un Mixture-of-Experts (MoE) de 95.192.439.439 parametros totales con aproximadamente 7.000 millones de parametros activos por token (segun la nomenclatura A7B), lo que permite inferencia con un coste computacional cercano al de un modelo denso de 7B pese a almacenar 95B de pesos.

La cuantizacion la publica mudler, del equipo de LocalAI, dentro del proyecto APEX (Adaptive Precision for EXpert Models), que asigna precision por rol de tensor y posicion de capa. Se ofrecen siete variantes con tamanos de 39,51 GB a 52,88 GB, todas con matriz de importancia (salvo las cuatro variantes sin prefijo I-) y con los expertos ruteados copiados bit a bit en MXFP4 en los niveles Quality y Balanced. El modelo incluye proyector de vision (mmproj, 3,38 GB) y un modelo borrador de prediccion multi-token (mtp, 5,11 GB), ambos heredados de la conversion base.

Es relevante porque demuestra la viabilidad de servir un MoE de 95B en hardware de consumo o semiconsumo mediante cuantizacion agresiva de pesos densos y expertos, y porque el autor advierte explicitamente de que la eliminacion de rechazos no ha sido evaluada en estos ficheros. No se ha ejecutado ningun benchmark sobre las cuantizaciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE), transformer con proyector de vision y modelo borrador MTP |
| Parametros totales | 95.192.439.439 |
| Parametros activos | Aproximadamente 7B (segun nomenclatura A7B; valor exacto no disponible) |
| Longitud de contexto | No disponible en la model card; la prueba rapida se hizo a 28.000 tokens y el ejemplo de uso fija -c 32768 |
| Tipos de cuantizacion | GGUF: MXFP4 (expertos), Q3_K, IQ3_XXS; pesos densos cuantizados en todas las variantes |
| Idiomas soportados | No disponibles |
| Licencia | mistral-5-ecosystem-open-weight-license (etiquetada como "other" en el Hub) |
| Formato de pesos | GGUF (llama.cpp, commit 80ca635e1 o posterior) |

Variantes publicadas:

| Fichero | Tamano | Expertos | Matriz de importancia |
|---|---|---|---|
| APEX-I-Quality | 52,88 GB | MXFP4, copiados | si |
| APEX-I-Balanced | 51,92 GB | MXFP4, copiados | si |
| APEX-I-Compact | 46,21 GB | MXFP4 capas externas, Q3_K intermedias | si |
| APEX-I-Mini | 39,51 GB | Q3_K externas, IQ3_XXS intermedias | si |
| APEX-Quality | 52,88 GB | MXFP4, copiados | no |
| APEX-Balanced | 51,92 GB | MXFP4, copiados | no |
| APEX-Compact | 46,21 GB | MXFP4 externas, Q3_K intermedias | no |
| mmproj (BF16) | 3,38 GB | proyector de vision, identico al base | - |
| mtp | 5,11 GB | borrador de prediccion multi-token, identico al base | - |

## Arquitectura y entrenamiento

El modelo base es un transformer Mixture-of-Experts de 95B parametros totales con unos 7B activos por token. El checkpoint de origen almacena los expertos ruteados en 4 bits MXFP4, que constituyen la mayor parte del modelo. La cuantizacion APEX asigna precision segun el rol del tensor y la posicion de la capa: los niveles Quality y Balanced copian los expertos MXFP4 bit a bit y solo cuantizan los pesos densos; Compact y Mini cuantizan ademas algunos o todos los expertos, anadiendo error sobre la fuente de 4 bits. No existe una variante Mini sin matriz de importancia porque llama.cpp no cuantiza a IQ3_XXS sin ella.

La matriz de importancia se calculo sobre datos de calibracion diversos (chat, codigo, razonamiento, tool-calling, trazas agenticas y Wikipedia). La comparacion tensor a tensor con la conversion del modelo base muestra 72 tensores densos distintos en los bloques 8 a 35; todos los tensores de expertos ruteados, el proyector de vision y el modelo borrador son identicos. La eliminacion de rechazos (abliteration por ablacion direccional) es trabajo de OpenUncensored y se midio sobre el modelo sin cuantizar en vLLM, no sobre estos ficheros.

No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en la informacion proporcionada.

## Capacidades

- Generacion de texto conversacional con plantilla de chat integrada (compatible con `--jinja` en llama-server).
- Razonamiento previo a la respuesta: el modelo genera tokens de razonamiento antes de contestar, por lo que requiere margen de generacion (una pregunta corta de codigo consumio unos 500 tokens con la variante Compact).
- Capacidad multimodal de vision mediante el proyector mmproj (3,38 GB), heredado del modelo base.
- Prediccion multi-token (MTP) mediante el fichero borrador, aunque en las pruebas del modelo base el borrador produjo salida correcta pero ralentizo la generacion.
- Recuperacion de informacion en contexto largo: las siete variantes localizaron tres hechos en un prompt de unos 28.000 tokens.
- Razonamiento multi-paso y trazas agenticas: los datos de calibracion incluyen tool-calling y trazas agenticas, lo que sugiere soporte de function calling, aunque no hay documentacion explicita de la interfaz en la model card.
- Cumplimiento de instrucciones sin rechazos: el modelo tiende a seguir peticiones que el original declina.

## Casos de uso

- Servicio local de chat en hardware de semiconsumo: con 39,51 GB (variante Mini) o 46,21 GB (Compact), el modelo cabe en un equipo con 48-64 GB de memoria unificada o en dos GPU de 24 GB, permitiendo asistencia conversacional privada sin salida a la nube.
- Analisis de documentos extensos: la ventana de al menos 28.000 tokens verificada permite resumir, extraer entidades o responder preguntas sobre informes, contratos o expedientes largos en una sola pasada.
- Procesamiento de imagenes en flujo local: cargando el mmproj junto con el GGUF se puede transcribir texto de capturas, describir diagramas o clasificar imagenes dentro de un pipeline de llama-server con la API compatible con OpenAI.
- Investigacion sobre alineacion y seguridad: al carecer de rechazos y no haber sido evaluado, sirve como caso de estudio para medir el efecto de la ablacion direccional sobre el comportamiento del modelo, siempre en entornos aislados.
- Generacion de codigo asistida en entornos sin conexion: el modelo razona antes de responder y puede integrarse en editores o scripts CLI mediante llama-server con `--jinja`, con la precaucion de reservar suficientes tokens para el razonamiento.
- Agentes locales con tool calling: los datos de calibracion incluyen trazas agenticas y tool-calling, por lo que es adecuado para prototipos de agentes que ejecutan herramientas locales (shell, navegador, bases de datos) en un entorno controlado.
- Despliegue como endpoint compatible con OpenAI: la etiqueta endpoints_compatible indica que puede exponerse a traves de LocalAI o llama-server para su consumo por aplicaciones existentes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que se trata de una vista previa sin evaluar y que las comprobaciones realizadas son pequenas y no constituyen una evaluacion.

Unica medicion publicada: perplejidad y divergencia KL en 40 fragmentos de wikitext-2 con contexto de 512 tokens, frente a una referencia con expertos MXFP4 y pesos densos BF16 (error estandar de cada PPL de aproximadamente 0,15).

| Fichero | PPL | KLD media a la referencia |
|---|---|---|
| referencia (no publicada) | 6,13 | 0 |
| I-Quality | 6,16 | 0,045 |
| I-Balanced | 6,11 | 0,048 |
| I-Compact | 6,27 | 0,071 |
| I-Mini | 6,72 | 0,133 |
| Quality | 6,13 | 0,046 |
| Balanced | 6,16 | 0,050 |
| Compact | 6,34 | 0,079 |

## Requisitos de hardware

- VRAM estimada para inferencia: al menos el tamano del fichero GGUF mas la cache KV. Mini 39,51 GB, Compact 46,21 GB, Balanced 51,92 GB, Quality 52,88 GB; anadir 3,38 GB si se usa vision.
- GPU recomendadas: el autor dispone de una NVIDIA DGX Spark con 122 GB de memoria unificada, suficiente para MoE de clase 30-50B; para modelos de este tamano en produccion se recomienda H100, H200 o Blackwell con memoria suficiente para el fichero completo.
- GPU de consumo: las variantes Mini y Compact pueden caber en configuraciones de dos RTX 4090 (48 GB) o en una GPU con 48 GB; las variantes Quality y Balanced requieren al menos 64 GB de memoria total.
- Opciones de despliegue: llama.cpp (commit 80ca635e1 o posterior), llama-server con `--jinja`, LocalAI, y cualquier runtime compatible con GGUF y arquitectura MoE. No se mencionan vLLM, TGI ni Ollama en la informacion disponible.
- Latencia y throughput: no disponibles. El autor indica que una pregunta corta de codigo necesito unos 500 tokens con Compact, y que el modelo borrador MTP ralentizo la generacion en las pruebas con el modelo base.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones completas de los modelos comparables en la informacion proporcionada, por lo que la comparativa se limita a parametros estructurales.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| mudler/NemoChonk-Nano-95B-A7B-Uncensored-APEX-GGUF | 95,19B totales, ~7B activos | No disponible (verificado a 28.000 tokens) | mistral-5-ecosystem-open-weight-license | GGUF en Hugging Face |
| OpenUncensored/NemoChonk-Nano-95B-A7B-Uncensored | 95,19B totales, ~7B activos | No disponible | No disponible | Pesos completos en Hugging Face |
| mistralai/NemoChonk-Nano-95B-A7B-Preview | 95,19B totales, ~7B activos | No disponible | mistral-5-ecosystem-open-weight-license | Pesos completos en Hugging Face |

## Limitaciones y advertencias

- Ausencia de evaluacion: no se ha ejecutado ningun benchmark sobre estas cuantizaciones; las comprobaciones publicadas (PPL en wikitext-2 y recuperacion de hechos a 28.000 tokens) son minimas.
- Rechazos y salvaguardas no probados: el modelo tiende a seguir peticiones que el original declina y la model card de OpenUncensored no afirma que se haya conservado ningun comportamiento de seguridad. No debe exponerse a usuarios sin moderacion propia.
- Riesgo de alucinacion: no cuantificado; al tratarse de un modelo con razonamiento previo y sin evaluacion, la tasa de alucinacion es desconocida.
- Contexto largo no verificado: solo se probo hasta unos 28.000 tokens; el comportamiento mas alla de esa longitud no esta documentado.
- Idiomas: no se especifican los idiomas soportados.
- Licencia: mistral-5-ecosystem-open-weight-license, etiquetada como "other"; es necesario revisar las condiciones del enlace de licencia antes de cualquier uso comercial.
- Modelo borrador MTP: en las pruebas con el modelo base ralentizo la generacion; no se ha vuelto a comprobar con estas variantes.
- Proyector de vision: solo se verifico con el modelo base, no con las cuantizaciones APEX.
- Compatibilidad de runtime: requiere llama.cpp en el commit 80ca635e1 o posterior; versiones anteriores pueden no cargar correctamente los ficheros.
- Dependencia de la matriz de importancia: las variantes Compact y Mini cuantizan expertos por segunda vez, anadiendo error sobre la fuente de 4 bits; la variante Mini sin matriz de importancia no existe.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mudler/NemoChonk-Nano-95B-A7B-Uncensored-APEX-GGUF
- Modelo base sin cuantizar: https://huggingface.co/OpenUncensored/NemoChonk-Nano-95B-A7B-Uncensored
- Modelo original de Mistral: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Licencia: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview/blob/main/LICENSE.md
- Proyecto APEX: https://github.com/localai-org/apex-quant
- LocalAI: https://github.com/mudler/LocalAI
- Commit de llama.cpp usado: https://github.com/ggml-org/llama.cpp/commit/80ca635e13fe0baadbb82861e5937b0400ce7ba2
- Pull request de llama.cpp: https://github.com/ggml-org/llama.cpp/pull/35028
