# fbaldassarri/mistralai_Mistral-Small-24B-Instruct-2501-auto_gptq-int8-gs64-sym

## Resumen

Esta ficha describe una version cuantizada a INT8 del modelo Mistral Small 24B Instruct 2501, publicado originalmente por Mistral AI. La cuantizacion la ha realizado el usuario fbaldassarri mediante Intel AutoRound v0.17.0, aplicando el algoritmo GPTQ (AutoGPTQ) en modo weights-only quantization (WoQ) con 8 bits, tamano de grupo 64 y cuantizacion simetrica. El objetivo es reducir el espacio en disco y la memoria necesaria para inferencia manteniendo la calidad del modelo original.

El modelo base es un transformer causal de aproximadamente 24.000 millones de parametros, orientado a generacion de texto y conversacion (instruct/chat). La version cuantizada ocupa 28,7 GB en el repositorio de Hugging Face, lo que supone una reduccion significativa frente a los pesos en bfloat16 del modelo original. La cuantizacion se ha optimizado explicitamente para inferencia en CPU Intel, iGPU Intel Arc mediante intel-extension-for-pytorch y NPU Intel (AI Boost en la serie Core Ultra) mediante OpenVINO.

La relevancia de esta ficha radica en que permite desplegar un modelo de 24B en hardware Intel sin GPU dedicada, algo poco habitual. No obstante, se trata de un artefacto de cuantizacion de terceros, sin evaluaciones de benchmarks publicadas en la informacion disponible, por lo que debe tratarse con cautela en entornos de produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (model_type: mistral) |
| Parametros totales | No disponible (el recuento del repositorio no esta verificado; el modelo base se denomina Mistral-Small-24B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | INT8, group size 64, simetrica, GPTQ (AutoGPTQ), WoQ |
| Idiomas soportados | Ingles (segun metadatos del repositorio) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, configuracion GPTQ para transformers |

## Arquitectura y entrenamiento

El modelo base es un transformer causal de la familia Mistral, disenado para generacion de texto y conversacion con plantilla de chat propia. La version cuantizada conserva la arquitectura original y solo modifica los pesos mediante cuantizacion post-entrenamiento (PTQ) de solo pesos (weights-only quantization). No se proporciona informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo base empleo RLHF o DPO; esos datos corresponden a Mistral AI y no aparecen en la informacion disponible.

El proceso de cuantizacion se realizo con Intel AutoRound v0.17.0 usando el algoritmo GPTQ, con calibracion en CPU, 64 muestras, 200 iteraciones de ajuste SignSGD, longitud de secuencia 256 y batch size 2. La duracion del proceso fue de 59.472,8 segundos (aproximadamente 991 minutos). Las metricas de reconstruccion por bloque indican una perdida media final de 0,00001 y maxima de 0,00007 en el bloque 39, con un factor de mejora medio de 1,74x respecto a la cuantizacion round-to-nearest. El bloque 39 presenta una degradacion notablemente mayor que la mediana (unas 36 veces), lo que el autor senala como aceptable para la mayoria de usos pero digno de seguimiento.

## Capacidades

- Generacion de texto y conversacion multi-turno mediante plantilla de chat integrada.
- Razonamiento y respuesta a instrucciones en ingles (idioma declarado en los metadatos).
- Cuantizacion WoQ optimizada para CPU Intel, iGPU Intel Arc (via intel-extension-for-pytorch) y NPU Intel AI Boost (via OpenVINO).
- Compatible con la libreria transformers y con text-generation-inference segun las etiquetas del repositorio.
- No se documentan en la informacion disponible capacidades de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Inferencia en CPU Intel sin GPU dedicada: el modelo puede ejecutarse en servidores con CPU Intel gracias a la cuantizacion INT8 y a intel-extension-for-pytorch, lo que reduce el coste de infraestructura frente a un despliegue en GPU.
- Despliegue en portatiles con NPU Intel Core Ultra: mediante OpenVINO, el modelo puede aprovechar la NPU AI Boost para generacion de texto local en equipos de consumo, util en escenarios de privacidad donde los datos no deben salir del dispositivo.
- Prototipado de asistentes conversacionales en ingles: la plantilla de chat permite construir rapidamente un chatbot de proposito general para pruebas internas.
- Generacion de texto por lotes en entornos de investigacion: el formato safetensors y la integracion con transformers facilitan la carga y el procesamiento por lotes en pipelines de evaluacion.
- Evaluacion comparativa de tecnicas de cuantizacion: el repositorio incluye receta de replicacion y telemetria de calidad por bloque, lo que lo hace util como referencia para estudiar el impacto de GPTQ INT8 en modelos de 24B.
- Demostraciones locales en iGPU Intel Arc: la compatibilidad con intel-extension-for-pytorch permite ejecutar el modelo en equipos con grafica integrada Intel Arc, por ejemplo en estaciones de trabajo sin GPU discreta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo proporciona metricas internas de reconstruccion de AutoRound (perdida por bloque), que no son comparables con benchmarks estandar como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: no disponible de forma explicita; el repositorio ocupa 28,7 GB en disco, lo que da una referencia del espacio de pesos en INT8. La memoria adicional para activaciones y cache KV no se documenta.
- GPU recomendadas: no se especifican GPU dedicadas; el autor indica que la cuantizacion esta pensada para CPU Intel, iGPU Intel Arc y NPU Intel Core Ultra.
- Compatibilidad con GPU de consumo: no disponible; no se confirma soporte en RTX 4090 ni en otras GPU consumer.
- Opciones de despliegue: transformers (con device_map="auto"), text-generation-inference segun etiquetas, intel-extension-for-pytorch (CPU/iGPU Intel) y OpenVINO (NPU Intel). No se menciona soporte de vLLM, llama.cpp ni Ollama.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| fbaldassarri/mistralai_Mistral-Small-24B-Instruct-2501-auto_gptq-int8-gs64-sym | No disponible (base 24B) | No disponible | INT8 GPTQ gs64 simetrica | Apache 2.0 | Hugging Face (0 descargas, 0 likes) |
| mistralai/Mistral-Small-24B-Instruct-2501 | 24B (segun nombre) | No disponible en la informacion | Pesos originales (bfloat16) | Apache 2.0 | Hugging Face (modelo oficial) |
| Otras cuantizaciones INT8 de Mistral Small 24B | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparativa se limita al modelo base oficial y a esta version cuantizada, ya que no se dispone de datos de alternativas equivalentes en la informacion proporcionada.

## Limitaciones y advertencias

- Artefacto de terceros: la cuantizacion no la ha realizado Mistral AI, sino el usuario fbaldassarri; no hay validacion oficial de calidad.
- Sin benchmarks publicados: no existen evaluaciones estandar que confirmen la degradacion real frente al modelo original.
- Degradacion desigual por bloque: el bloque 39 presenta una perdida de reconstruccion unas 36 veces superior a la mediana, lo que podria afectar a ciertas capas.
- Idioma: los metadatos declaran solo ingles; el rendimiento en castellano no esta garantizado ni documentado.
- Longitud de contexto no documentada: no se confirma la ventana de contexto maxima del modelo base en esta version cuantizada.
- Restricciones de hardware: la cuantizacion esta optimizada para CPU, iGPU y NPU Intel; el soporte en GPU NVIDIA o AMD no se documenta y podria requerir configuracion adicional.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar el cumplimiento de las condiciones del modelo base original.
- Riesgo de alucinacion: no se han publicado evaluaciones de fiabilidad; como modelo generativo de 24B, es esperable cierto nivel de alucinacion no cuantificado.
- Repositorio sin traccion: 0 descargas y 0 likes en el momento de la consulta, lo que reduce la confianza en su mantenimiento y soporte.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/fbaldassarri/mistralai_Mistral-Small-24B-Instruct-2501-auto_gptq-int8-gs64-sym
- Modelo base: https://huggingface.co/mistralai/Mistral-Small-24B-Instruct-2501
- Intel AutoRound (repositorio): https://github.com/intel/auto-round
- Pipeline de cuantizacion: https://git.epicdynamic.com/auto-round-pipeline
- Licencia Apache 2.0: https://choosealicense.com/licenses/apache-2.0/
