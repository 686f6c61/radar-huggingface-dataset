# amd/gemma-4-12B-it_rai_1.9.0_npu

## Resumen

gemma-4-12B-it_rai_1.9.0_npu es una distribucion optimizada del modelo Gemma 4 12B instruct de Google, publicada por AMD para su despliegue sobre las unidades de procesamiento neuronal (NPU) integradas en los procesadores AMD Ryzen AI. No se trata de un modelo entrenado desde cero, sino de una conversion del modelo original de Google a formato ONNX, cuantizada mediante la herramienta Quark de AMD y empaquetada con OGA Model Builder, con un postprocesado especifico para la ejecucion hibrida en NPU.

El objetivo de esta version es permitir la inferencia local de un modelo de 12.000 millones de parametros en equipos con hardware Ryzen AI, reduciendo el peso de los pesos a UINT4 con activaciones BFP16 y cuantizacion AWQ por grupos de 128 con esquema asimetrico. El repositorio ocupa 16,9 GB, lo que refleja el empaquetado de pesos cuantizados junto con los artefactos necesarios para el runtime.

Es relevante para desarrolladores que quieran ejecutar un modelo de conversacion de gama media-alta en portatiles y mini-PC con NPU Ryzen AI sin depender de GPU dedicada. La model card no aporta informacion sobre arquitectura interna, numero de tokens de entrenamiento ni resultados de evaluacion; esos datos deben consultarse en la ficha del modelo original de Google.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base: gemma-4-12B-it de Google; distribucion ONNX para NPU) |
| Parametros totales | 12B (segun el nombre del modelo) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | AWQ, grupo 128, asimetrica, pesos UINT4, activaciones BFP16 |
| Idiomas soportados | en |
| Licencia | apache-2.0 (con aviso adicional: el texto de la model card incluye tambien una licencia MIT de AMD para las modificaciones) |
| Formato de pesos | ONNX (empaquetado OGA para Ryzen AI) |

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura interna del modelo base. Se sabe que el modelo original es gemma-4-12B-it de Google y que esta distribucion es una conversion realizada por AMD mediante Quark Quantization, seguida de OGA Model Builder y un postprocesado final para despliegue en NPU. El esquema de cuantizacion es AWQ con grupos de 128, asimetrico, con pesos en UINT4 y activaciones en BFP16.

No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO. Tampoco se documentan innovaciones tecnicas adicionales mas alla del propio pipeline de cuantizacion y empaquetado para Ryzen AI. Para cualquier detalle de entrenamiento del modelo original, debe consultarse la model card de google/gemma-4-12B-it.

## Capacidades

- Generacion de texto y conversacion multi-turno, segun la etiqueta de pipeline text-generation y conversational.
- Instrucciones: el sufijo "it" indica una variante ajustada para seguir instrucciones.
- Capacidades especificas de razonamiento, codigo, matematicas o vision: no disponibles en la informacion proporcionada.
- Soporte de tool calling o function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: limitadas al ingles segun la etiqueta de idioma (en).
- Modo thinking u otras capacidades especiales: no disponible.

## Casos de uso

- Asistente conversacional local en portatiles Ryzen AI: el modelo puede ejecutarse sobre la NPU integrada mediante el runtime Ryzen AI, lo que permite un asistente de texto sin GPU dedicada y con consumo energetico contenido.
- Procesamiento de texto en el dispositivo (on-device): util para aplicaciones que deben mantener los datos en local por privacidad, como resumen de documentos o redaccion asistida en entornos corporativos.
- Prototipado de aplicaciones de IA generativa en hardware AMD: sirve como banco de pruebas para validar pipelines ONNX y el stack Ryzen AI antes de pasar a produccion.
- Generacion de texto en estaciones de trabajo sin GPU: al estar empaquetado para NPU, permite incorporar un modelo de 12B en equipos donde no hay tarjeta grafica dedicada.
- Integracion en aplicaciones de escritorio: el formato ONNX y el empaquetado OGA facilitan su inclusion en aplicaciones nativas que usan el runtime de AMD.
- Evaluacion comparativa de cuantizacion AWQ UINT4: util para medir la perdida de calidad frente al modelo original en tareas de conversacion en ingles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La propia model card indica que las puntuaciones de evaluacion aun no estan disponibles para este modelo.

## Requisitos de hardware

- Hardware objetivo: NPU integrada en procesadores AMD Ryzen AI (la model card remite a la documentacion de Ryzen AI para el arranque).
- VRAM estimada: no disponible; el modelo esta pensado para ejecucion en NPU, no en GPU.
- GPU recomendadas: no aplica para esta distribucion; el empaquetado es especifico para NPU Ryzen AI.
- Compatibilidad con GPU de consumo: no disponible; no se documenta soporte para CUDA ni ROCm en esta version.
- Opciones de despliegue: runtime Ryzen AI con OGA (segun la documentacion enlazada); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| amd/gemma-4-12B-it_rai_1.9.0_npu | 12B | no disponible | ONNX (OGA) | apache-2.0 / MIT (modificaciones) | NPU Ryzen AI |
| google/gemma-4-12B-it | 12B | no disponible | no disponible | no disponible | GPU/CPU generico |
| Otras distribuciones cuantizadas de Gemma 4 12B | 12B | no disponible | GGUF u otros | segun autor | CPU/GPU |

La comparativa se limita a la informacion disponible. No se conocen datos de rendimiento ni de contexto del modelo base en la informacion proporcionada, por lo que no es posible establecer comparaciones cuantitativas.

## Limitaciones y advertencias

- Solo soporta ingles segun la etiqueta de idioma; no se garantiza un comportamiento correcto en castellano.
- La cuantizacion a UINT4 con AWQ puede introducir perdida de calidad frente al modelo original en FP16/BF16; no hay evaluaciones publicadas que lo cuantifiquen.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se documentan mitigaciones especificas.
- La model card no detalla sesgos conocidos; deben asumirse los del modelo base de Google.
- Licencia: la model card declara apache-2.0 en los metadatos, pero el texto incluye una licencia MIT de AMD para las modificaciones y remite a la EULA y avisos de terceros de Ryzen AI. Conviene revisar esos terminos antes de un uso comercial.
- Dependencia del runtime Ryzen AI: el modelo no es portable a otros stacks sin reconversion.
- No hay benchmarks publicados, por lo que la idoneidad para produccion no puede validarse con datos objetivos.
- El repositorio tiene 93 descargas y 0 likes, lo que indica una adopcion muy limitada y poca validacion por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/amd/gemma-4-12B-it_rai_1.9.0_npu
- Modelo base: https://huggingface.co/google/gemma-4-12B-it
- Documentacion de Ryzen AI (quickstart): https://ryzenai.docs.amd.com/en/latest/hybrid_oga.html
- Licencias de Ryzen AI (EULA y TPN): https://ryzenai.docs.amd.com/en/latest/licenses.html
