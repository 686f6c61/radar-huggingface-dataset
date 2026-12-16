# AtomGradient/Qwen3.5-Chronos-0.8B-OpenVINO-INT4

## Resumen

Qwen3.5-Chronos-0.8B-OpenVINO-INT4 es un paquete de inferencia redistribuido por el usuario AtomGradient que adapta los pesos del modelo Qwen/Qwen3.5-0.8B al runtime Chronos (version 0.6.16) en su backend OpenVINO, en formato IR con cuantizacion INT4 y orientado a ejecucion on-device sobre procesadores Intel x86_64. No se trata de un modelo entrenado desde cero, sino de una conversion del checkpoint original de Qwen a un formato optimizado para CPU Intel.

El paquete resuelve un problema de despliegue: permite ejecutar un modelo de lenguaje de 0,8 mil millones de parametros en equipos sin GPU dedicada mediante el runtime de Intel, con un peso de repositorio de aproximadamente 1,0 GB. La model card documenta el flujo de instalacion (SDK `chronos-infer==0.6.16`) y un ejemplo minimo de generacion de texto con `LLMSession` y `disable_thinking=True`.

La relevancia actual es acotada: el repositorio tiene 6 descargas y 0 likes en el momento de la consulta, y la informacion publicada se limita al procedimiento de ejecucion y a la atribucion de los pesos originales, sin datos de entrenamiento, benchmarks ni licencia explicitados en la ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen3.5-0.8B); detalles internos no disponibles |
| Parametros totales | 0,8B (segun el nombre del modelo) |
| Parametros activos | No aplica (no es MoE, segun la informacion disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | INT4 (formato OpenVINO IR) |
| Idiomas soportados | No disponibles |
| Licencia | No disponible en la ficha de Hugging Face; se remite a NOTICE.md para atribucion de pesos |
| Formato de pesos | OpenVINO IR (INT4), con ficheros puente `.v9rk` y manifiesto con SHA-256 |

## Arquitectura y entrenamiento

La arquitectura subyacente corresponde a Qwen3.5-0.8B, un transformer decoder-only de 0,8 mil millones de parametros. El paquete de AtomGradient no modifica el entrenamiento: adapta los pesos originales al backend OpenVINO de Chronos, generando un artefacto IR cuantizado a INT4 para inferencia en CPU x86_64. El repositorio incluye un manifiesto con tamanos y sumas SHA-256 de los ficheros requeridos por el SDK, y ficheros `.v9rk` que habilitan funciones opcionales de memoria de Chronos.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si el modelo original empleo RLHF, DPO u otras tecnicas de alineacion. Tampoco se documentan innovaciones tecnicas especificas del paquete mas alla de la propia cuantizacion INT4 y la integracion con el runtime Chronos. El ejemplo de la model card invoca `LLMSession.open_openvino` con `disable_thinking=True`, lo que sugiere que el modelo base soporta un modo de razonamiento con etiquetas think, desactivable en inferencia.

## Capacidades

- Generacion de texto autoregresiva mediante el SDK `chronos-infer` (version 0.6.16).
- Modo de razonamiento con etiquetas think, desactivable mediante el parametro `disable_thinking`.
- Ejecucion on-device en CPU Intel x86_64 a traves del backend OpenVINO.
- Funciones opcionales de memoria de Chronos mediante los ficheros `.v9rk`.
- Soporte de tool calling, agentes, vision, audio o capacidades multilingues: no disponible en la informacion proporcionada.
- Capacidades de codigo y matematicas: no disponibles de forma especifica; dependen del modelo base Qwen3.5-0.8B, cuyas evaluaciones no se incluyen en esta ficha.

## Casos de uso

- Asistentes locales sin GPU: el paquete permite ejecutar un LLM de 0,8B en portatiles o equipos de escritorio con CPU Intel x86_64 mediante OpenVINO, sin necesidad de tarjeta grafica dedicada, gracias a la cuantizacion INT4 y al peso de repositorio de aproximadamente 1,0 GB.
- Generacion de respuestas cortas en aplicaciones de escritorio: el ejemplo de la model card (`answer_with_capsule` con `max_new_tokens=128`) ilustra un uso tipico de preguntas y respuestas breves integradas en utilidades locales.
- Prototipado de pipelines con el SDK Chronos: desarrolladores que ya utilizan `chronos-infer` pueden incorporar este modelo como backend OpenVINO y reutilizar la misma API `LLMSession` para pruebas de integracion.
- Escenarios con requisitos de memoria: la cuantizacion INT4 reduce el espacio en disco y en RAM frente a pesos en precision completa, lo que facilita el despliegue en entornos con memoria limitada.
- Evaluacion de memoria conversacional opcional: los ficheros `.v9rk` permiten activar las funciones de memoria de Chronos para experimentar con recuperacion de contexto entre sesiones.
- Inferencia en entornos aislados o sin conectividad: al descargar la carpeta completa con `hf download` y conservar su estructura, el modelo puede ejecutarse localmente sin acceso a red durante la inferencia.
- Comparacion de backends: util para medir el rendimiento de Qwen3.5-0.8B en CPU Intel frente a otras rutas de despliegue, siempre que se disponga de una linea base con la que contrastar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no aplica para el backend OpenVINO, que ejecuta en CPU x86_64; el consumo de RAM no se detalla en la model card.
- Tamano en disco: aproximadamente 1,0 GB para el repositorio completo, segun el metadato de Hugging Face.
- GPU recomendadas: no disponibles; el backend documentado es OpenVINO sobre CPU Intel x86_64.
- Compatibilidad con GPU de consumo: no documentada para este paquete.
- Opciones de despliegue: SDK `chronos-infer==0.6.16` con soporte OpenVINO (`LLMSession.open_openvino`); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-Chronos-0.8B-OpenVINO-INT4 | 0,8B | No disponible | OpenVINO IR INT4 | No disponible | Hugging Face (6 descargas) |
| Qwen/Qwen3.5-0.8B | 0,8B | No disponible | Pesos originales de Qwen | No disponible en esta ficha | Hugging Face (modelo base citado) |
| Alternativas de 0,8B en formato GGUF/ONNX | No disponible | No disponible | GGUF, ONNX | No disponible | No disponible |

La comparativa se limita al modelo base citado en la model card, ya que no se proporcionan datos de rendimiento ni de licencia de terceros que permitan una comparacion cuantitativa rigurosa.

## Limitaciones y advertencias

- La licencia no aparece en la ficha de Hugging Face; antes de un uso comercial es imprescindible revisar NOTICE.md y la licencia del modelo base Qwen/Qwen3.5-0.8B.
- El paquete esta restringido al backend OpenVINO sobre x86_64; no se documenta soporte para ARM, GPU NVIDIA ni otros runtimes.
- La cuantizacion INT4 puede degradar la calidad de generacion respecto a los pesos originales; no se publican evaluaciones que cuantifiquen esa perdida.
- El modelo base de 0,8B tiene una capacidad limitada para tareas de razonamiento complejo, codigo extenso o contextos largos; no se dispone de la longitud de contexto soportada.
- No hay informacion sobre sesgos, idiomas soportados ni tasas de alucinacion.
- El repositorio tiene un historial minimo (6 descargas, 0 likes) y una unica version publicada en diciembre de 2026; no hay evidencia de mantenimiento continuado.
- El ejemplo de la model card desactiva el modo de razonamiento (`disable_thinking=True`); el comportamiento con el modo activo no esta documentado.
- La integracion depende de una version concreta del SDK (`chronos-infer==0.6.16`); cambios de version podrian romper la compatibilidad del manifiesto o de los ficheros `.v9rk`.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/AtomGradient/Qwen3.5-Chronos-0.8B-OpenVINO-INT4
- Modelo base citado: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Aviso de atribucion de pesos: NOTICE.md dentro del repositorio (ruta relativa no enlazada en la informacion proporcionada)
- SDK Chronos: `chronos-infer==0.6.16` (instalable via pip; no se proporciona URL de repositorio)
