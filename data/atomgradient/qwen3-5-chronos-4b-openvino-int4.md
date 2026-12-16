# AtomGradient/Qwen3.5-Chronos-4B-OpenVINO-INT4

## Resumen

Qwen3.5-Chronos-4B-OpenVINO-INT4 es un paquete de pesos derivado de Qwen/Qwen3.5-4B, adaptado por AtomGradient para su uso con el SDK Chronos (version 0.6.16) sobre el backend de inferencia Intel OpenVINO en arquitectura x86_64. El modelo se distribuye en formato OpenVINO IR con cuantizacion INT4, lo que reduce el peso del repositorio a 3,6 GB y lo orienta a ejecucion en dispositivos locales con CPU Intel.

El modelo base, Qwen3.5-4B, es un transformer denso de aproximadamente 4.000 millones de parametros, orientado a generacion de texto y tareas de razonamiento. Esta adaptacion no introduce cambios en los pesos mas alla de la conversion a OpenVINO IR y la cuantizacion INT4; su relevancia radica en habilitar la inferencia local en hardware Intel sin GPU dedicada, con un consumo de memoria reducido.

La ficha se elabora a partir de la informacion publicada en Hugging Face y la model card del autor. Los datos no presentes en esa fuente se marcan explicitamente como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (heredada de Qwen/Qwen3.5-4B); formato de despliegue OpenVINO IR |
| Parametros totales | Aproximadamente 4B (segun el nombre del modelo; no se detalla en la model card) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | INT4 (OpenVINO IR) |
| Idiomas soportados | No disponible |
| Licencia | No disponible en la model card; se remite a NOTICE.md para atribucion de los pesos originales |
| Formato de pesos | OpenVINO IR (INT4), con manifiesto de ficheros y checksums SHA-256; incluye ficheros puente .v9rk para funciones opcionales de memoria de Chronos |
| Tamano del repositorio | 3,6 GB |
| Backend de inferencia | Intel OpenVINO (x86_64) |
| SDK requerido | chronos-infer==0.6.16 con soporte OpenVINO |

## Arquitectura y entrenamiento

La arquitectura corresponde al modelo base Qwen/Qwen3.5-4B, un transformer denso de unos 4.000 millones de parametros. AtomGradient no ha reentrenado ni ajustado los pesos: el paquete consiste en una adaptacion de los pesos originales al formato OpenVINO IR con cuantizacion INT4, junto con los ficheros de manifiesto y las comprobaciones de integridad (SHA-256) que consume el SDK Chronos.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni sobre si el modelo base empleo RLHF, DPO u otras tecnicas de alineacion. Tampoco se documentan innovaciones tecnicas especificas de esta adaptacion mas alla de la propia cuantizacion INT4 para OpenVINO y la integracion con las funciones de memoria de Chronos (ficheros .v9rk). La model card menciona un parametro `disable_thinking` en la API del SDK, lo que sugiere que el modelo base soporta etiquetas think, aunque no se detalla su comportamiento.

## Capacidades

- Generacion de texto autoregresiva mediante la API `LLMSession` del SDK Chronos (`answer_with_capsule`).
- Razonamiento y respuesta a preguntas generales, segun el ejemplo de la model card (pregunta sobre la capital de Japon).
- Control opcional del modo de razonamiento mediante el parametro `disable_thinking`.
- Integracion con funciones opcionales de memoria de Chronos a traves de los ficheros puente .v9rk.
- Inferencia en dispositivo (on-device) sobre CPU Intel x86_64 con OpenVINO.
- No se documentan capacidades de tool calling, agentes, vision, audio ni multilingues especificas en la informacion disponible.

## Casos de uso

- Asistentes locales en portatiles o equipos de sobremesa con CPU Intel: el modelo se ejecuta via OpenVINO sin GPU dedicada, con un peso en disco de 3,6 GB, adecuado para aplicaciones de escritorio que requieren privacidad y funcionamiento sin conexion.
- Generacion de texto en entornos de borde (edge) con hardware x86_64: la cuantizacion INT4 reduce los requisitos de memoria y permite desplegar el modelo en equipos industriales o kioscos con CPU Intel.
- Respuesta a preguntas y resumenes en aplicaciones internas: la API `answer_with_capsule` del SDK Chronos facilita integrar el modelo en flujos de consulta con un numero maximo de tokens configurable (por ejemplo, 128 tokens en el ejemplo de la model card).
- Prototipado con el SDK Chronos: los ficheros .v9rk habilitan funciones de memoria conversacional, utiles para asistentes con contexto persistente entre turnos.
- Evaluacion de modelos Qwen3.5-4B en formato OpenVINO: util para equipos que comparan el rendimiento de la cuantizacion INT4 frente a otros formatos (GGUF, safetensors) en el mismo hardware.
- Integracion en pipelines de generacion de texto con requisitos de verificacion de integridad: el manifiesto con checksums SHA-256 permite validar los ficheros antes del despliegue en produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el repositorio ocupa 3,6 GB en disco en formato OpenVINO IR INT4, por lo que el consumo de memoria en inferencia sera del orden de esa cifra mas las estructuras de runtime de OpenVINO.
- GPU recomendadas: no se especifican; el backend declarado es Intel OpenVINO sobre x86_64, orientado a CPU. No se documenta soporte para GPU NVIDIA (CUDA) ni AMD (ROCm).
- GPU de consumo: no disponible; el modelo esta pensado para ejecucion en CPU Intel, no requiere GPU dedicada.
- Opciones de despliegue: SDK Chronos (`chronos-infer==0.6.16`) con backend OpenVINO. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Backend |
|---|---|---|---|---|---|
| Qwen3.5-Chronos-4B-OpenVINO-INT4 | ~4B | No disponible | OpenVINO IR INT4 | No disponible | OpenVINO (CPU Intel) |
| Qwen/Qwen3.5-4B | ~4B | No disponible | Safetensors (pesos originales) | No disponible | Multiples (segun ecosistema Qwen) |
| Otras cuantizaciones de Qwen3.5-4B (GGUF, AWQ, GPTQ) | ~4B | No disponible | GGUF / AWQ / GPTQ | No disponible | llama.cpp, vLLM, etc. |

La comparativa se limita a variantes del mismo modelo base, ya que no se dispone de datos de rendimiento ni de especificaciones detalladas de alternativas en la informacion proporcionada. La diferencia principal de esta ficha frente a los pesos originales es el formato OpenVINO IR INT4 y el SDK Chronos como unica via de despliegue documentada.

## Limitaciones y advertencias

- La licencia no esta declarada en la model card; el autor remite a NOTICE.md para la atribucion de los pesos originales. Antes de un uso comercial es imprescindible verificar la licencia de Qwen/Qwen3.5-4B y las condiciones del SDK Chronos.
- El modelo solo se ha validado con el SDK `chronos-infer==0.6.16` y el backend OpenVINO sobre x86_64; no se documenta compatibilidad con otros runtimes.
- La cuantizacion INT4 puede degradar la calidad de las respuestas frente a los pesos en precision completa; no se publican evaluaciones comparativas.
- No se dispone de informacion sobre sesgos, riesgo de alucinacion, idiomas soportados ni longitud de contexto efectiva.
- El repositorio tiene un numero muy bajo de descargas (6) y ninguna valoracion (0 likes), lo que indica una adopcion minima y ausencia de validacion comunitaria.
- La fecha de creacion y actualizacion del repositorio (diciembre de 2026) y la referencia a Qwen3.5-4B deben verificarse en la fuente original antes de citar el modelo en produccion.
- Es necesario descargar la carpeta completa y preservar su estructura, incluidos los ficheros .v9rk y el manifiesto con checksums, para que el SDK funcione correctamente.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/AtomGradient/Qwen3.5-Chronos-4B-OpenVINO-INT4
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Aviso de atribucion de pesos: NOTICE.md dentro del repositorio
- SDK Chronos: `chronos-infer==0.6.16` (instalable via pip; no se proporciona URL en la informacion disponible)
