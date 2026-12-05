# amd/gemma-4-e2b-it-mobius-int4_rai_1.9.0_npu

## Resumen

gemma-4-e2b-it-mobius-int4_rai_1.9.0_npu es una distribucion optimizada del modelo Gemma 4 E2B IT (variante instruida, familia "mobius") preparada por AMD para su despliegue en las unidades de procesamiento neuronal (NPU) integradas en los procesadores AMD Ryzen AI. El modelo original procede de Google; AMD aplica sobre el una cadena de cuantizacion y empaquetado orientada a inferencia eficiente en hardware de PC con acelerador NPU.

La pieza tecnica central es la cuantizacion AWQ con pesos UINT4, activaciones en BFP16 y agrupacion de 128 elementos con esquema asimetrico, seguida de la conversion a formato ONNX mediante OGA Model Builder y un postprocesado especifico para el runtime de Ryzen AI. El resultado es un artefacto listo para ejecutarse en la NPU, no un checkpoint entrenable de proposito general.

Su relevancia es practica: permite ejecutar un modelo conversacional en ingles sobre un portatil o mini-PC con Ryzen AI sin depender de una GPU dedicada, con un consumo energetico bajo. La informacion publicada es escasa en cuanto a arquitectura interna, numero de parametros y contexto, por lo que muchos campos de esta ficha quedan marcados como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base de la familia Gemma 4; pesos exportados a ONNX) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | AWQ, grupo 128, asimetrica, activaciones BFP16, pesos UINT4 (INT4) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 (modificaciones AMD bajo licencia MIT; EULA y avisos de terceros de Ryzen AI aplicables) |
| Formato de pesos | ONNX (optimizado para NPU Ryzen AI) |

## Arquitectura y entrenamiento

El modelo base es Gemma 4 E2B IT, un modelo de lenguaje de proposito general de Google ajustado por instrucciones. La model card no detalla la arquitectura interna del original (tipo de transformer, atencion, numero de capas o dimensiones ocultas), por lo que esos datos no estan disponibles en la informacion proporcionada.

El trabajo de AMD no consiste en entrenamiento sino en compresion y adaptacion al hardware. La cadena es: cuantizacion con Quark (AWQ, pesos UINT4, activaciones BFP16, grupo 128 asimetrico), construccion del grafo con OGA Model Builder y postprocesado final para el runtime de Ryzen AI. Esta combinacion busca preservar calidad de salida reduciendo el peso de los pesos a 4 bits, lo que es determinante para encajar el modelo en la memoria y el ancho de banda de una NPU integrada. No se documentan datos de entrenamiento, numero de tokens, composicion del dataset ni etapas de RLHF o DPO.

## Capacidades

- Generacion de texto y conversacion multi-turno en ingles (pipeline text-generation, variante instruida).
- Respuesta a instrucciones (sufijo IT del modelo base).
- Inferencia acelerada en NPU Ryzen AI mediante el runtime de Ryzen AI y el flujo hibrido OGA.
- No se documentan capacidades de vision, audio, tool calling, function calling ni modos de razonamiento extendido en la informacion disponible.
- Capacidad multilingue limitada al ingles segun la metadata del repositorio.

## Casos de uso

- Asistentes conversacionales locales en portatiles y mini-PC con Ryzen AI: el modelo se ejecuta en la NPU, liberando CPU y GPU para otras tareas y reduciendo el consumo energetico en comparacion con inferencia en GPU.
- Procesamiento de texto offline con requisitos de privacidad: al correr en hardware local, los datos no salen del dispositivo, lo que encaja en entornos con datos sensibles.
- Generacion de borradores y resumenes en herramientas de escritorio: integrable en aplicaciones nativas que consuman el runtime ONNX de Ryzen AI para funciones de redaccion asistida.
- Prototipado de aplicaciones de IA en el borde (edge): util para desarrolladores que quieran validar flujos de inferencia en NPU antes de escalar a otro hardware.
- Chatbots embebidos en dispositivos sin GPU dedicada: el formato INT4 y el soporte NPU permiten desplegar un modelo conversacional en equipos de consumo.
- Evaluacion comparativa de cuantizacion AWQ/INT4 en hardware AMD: sirve como referencia para medir el impacto de la cuantizacion en calidad y latencia dentro del ecosistema Ryzen AI.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La propia model card indica que las puntuaciones de evaluacion aun no estan disponibles para este modelo.

## Requisitos de hardware

- Hardware objetivo: NPU integrada en procesadores AMD Ryzen AI; el modelo esta empaquetado especificamente para este acelerador.
- VRAM: no aplica como requisito principal al ejecutarse en NPU; el tamano del repositorio es de 15,1 GB, lo que da una idea del espacio en disco necesario para los pesos y artefactos.
- GPU recomendadas: no disponibles; el modelo no esta pensado para GPU convencional sino para NPU Ryzen AI.
- Compatibilidad con GPU de consumo: no documentada.
- Opciones de despliegue: runtime de Ryzen AI con el flujo hibrido OGA (segun la documentacion de AMD); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Enfoque |
|---|---|---|---|---|---|
| gemma-4-e2b-it-mobius-int4_rai_1.9.0_npu (este) | no disponible | no disponible | ONNX INT4 (NPU) | Apache 2.0 / MIT (modificaciones) | Inferencia en NPU Ryzen AI |
| gemma-4-e2b-it-mobius-int4 (modelo fuente) | no disponible | no disponible | pesos originales | segun modelo base | Checkpoint cuantizado de referencia |
| Alternativas genericas de modelos conversacionales pequenos | no disponible | no disponible | safetensors / GGUF | variable | Inferencia en GPU/CPU |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas concretas; la informacion proporcionada no incluye parametros, contexto ni benchmarks del modelo base ni de competidores.

## Limitaciones y advertencias

- Idiomas: solo ingles; no apto para produccion en castellano u otros idiomas sin evaluacion adicional.
- Ausencia de benchmarks: no hay evidencia publicada de calidad, por lo que no debe asumirse un rendimiento equivalente al modelo original sin validacion propia.
- Riesgo de alucinacion: inherente a los modelos de lenguaje; la cuantizacion INT4 puede agravar degradaciones en tareas de razonamiento fino.
- Dependencia de hardware: el artefacto esta atado a la NPU Ryzen AI y al runtime de Ryzen AI; no es portable a GPU o CPU genericas sin reconversion.
- Licencia: aunque el repositorio declara Apache 2.0 y las modificaciones AMD se publican bajo MIT, el uso comercial puede quedar sujeto al EULA de Ryzen AI y a los avisos de terceros enlazados por AMD; conviene revisarlos antes de desplegar.
- Capacidades no documentadas: no se confirman tool calling, agentes ni vision; no asumir su disponibilidad.
- Fecha de publicacion futura en la metadata (noviembre de 2026): verificar la vigencia y el estado del artefacto antes de integrarlo en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/amd/gemma-4-e2b-it-mobius-int4_rai_1.9.0_npu
- Modelo fuente: https://huggingface.co/google/gemma-4-e2b-it-mobius-int4
- Documentacion Ryzen AI (quickstart hibrido OGA): https://ryzenai.docs.amd.com/en/latest/hybrid_oga.html
- Licencias Ryzen AI (EULA y terceros): https://ryzenai.docs.amd.com/en/latest/licenses.html
