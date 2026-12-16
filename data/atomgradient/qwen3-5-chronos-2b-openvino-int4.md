# AtomGradient/Qwen3.5-Chronos-2B-OpenVINO-INT4

## Resumen

Qwen3.5-Chronos-2B-OpenVINO-INT4 es un paquete de pesos cuantizados en INT4 y convertidos a formato OpenVINO IR para ejecucion en CPU x86_64, derivado de los pesos de Qwen/Qwen3.5-2B. Lo publica el usuario AtomGradient como adaptacion para el runtime Chronos 0.6.16, una libreria de inferencia de terceros con backend OpenVINO. El objetivo es permitir la generacion de texto en local sobre hardware Intel sin GPU dedicada, aprovechando las optimizaciones de OpenVINO y la cuantizacion INT4 para reducir el peso del repositorio a 1,8 GB.

El modelo base, Qwen3.5-2B, pertenece a la familia Qwen3.5 de Alibaba, con aproximadamente 2.000 millones de parametros y capacidades de generacion de texto, razonamiento y codigo. Esta ficha describe el paquete cuantizado, no el modelo original: el autor no publica ficha tecnica detallada, licencia explicita ni resultados de benchmarks en la informacion disponible.

La relevancia de este paquete radica en su enfoque on-device: ofrece una via de despliegue en CPU Intel mediante OpenVINO IR con pesos INT4, orientada a entornos sin GPU y a integraciones con el SDK Chronos, que expone una API de sesion (`LLMSession.open_openvino`) con control de modo pensamiento y funciones de memoria opcionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen3.5-2B; no detallada en la model card) |
| Parametros totales | Aproximadamente 2.000 millones (segun el nombre del modelo base Qwen3.5-2B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | INT4 (OpenVINO IR) |
| Idiomas soportados | No disponibles |
| Licencia | No disponible en la model card; se remite a NOTICE.md para atribucion |
| Formato de pesos | OpenVINO IR (con ficheros puente .v9rk para funciones de memoria de Chronos) |

## Arquitectura y entrenamiento

El paquete no documenta arquitectura ni proceso de entrenamiento propios: es una adaptacion de los pesos de Qwen/Qwen3.5-2B a formato OpenVINO IR con cuantizacion INT4, destinada al runtime Chronos 0.6.16. La arquitectura subyacente corresponde a la del modelo base Qwen3.5-2B, un transformer decoder-only de unos 2.000 millones de parametros, pero la model card no aporta detalles sobre numero de capas, dimensiones, atencion, datos de entrenamiento, tokens vistos ni tecnicas de alineacion como RLHF o DPO.

La innovacion tecnica del paquete es la conversion a OpenVINO IR en INT4 para ejecucion en CPU x86_64, junto con la integracion en el SDK Chronos. La model card menciona un manifiesto con tamanos y checksums SHA-256 de los ficheros requeridos, ficheros puente .v9rk para funciones opcionales de memoria, y una API que permite desactivar el modo pensamiento (`disable_thinking=True`) y usar `answer_with_capsule` para generar respuestas con un limite de tokens nuevos.

## Capacidades

- Generacion de texto en local sobre CPU Intel x86_64 mediante OpenVINO.
- Modo pensamiento configurable: la API de Chronos permite activarlo o desactivarlo (`disable_thinking`).
- Generacion con limite de tokens nuevos (`max_new_tokens`) y respuesta encapsulada (`answer_with_capsule`).
- Funciones opcionales de memoria de Chronos mediante ficheros .v9rk.
- Capacidades heredadas del modelo base Qwen3.5-2B (razonamiento, codigo, matematicas, multilingue): no detalladas en la model card de este paquete.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades de vision o audio: no disponibles en la informacion proporcionada.

## Casos de uso

- Asistentes locales en equipos de escritorio y portatiles Intel sin GPU: el paquete se ejecuta con OpenVINO en CPU x86_64 y pesa 1,8 GB, por lo que cabe en portatiles convencionales y permite respuestas de texto sin conexion a servicios en la nube.
- Integracion en aplicaciones con el SDK Chronos: la API `LLMSession.open_openvino` y `answer_with_capsule` facilitan incorporar generacion de texto en aplicaciones Python con control de tokens y modo pensamiento.
- Prototipado de pipelines de IA en entornos con CPU Intel: util para validar flujos de generacion de texto antes de migrar a GPU o a modelos mayores, aprovechando la cuantizacion INT4 para reducir requisitos de memoria.
- Despliegue en entornos con restricciones de red o privacidad: al descargar el repositorio completo y ejecutarlo localmente, las consultas no salen del equipo, adecuado para procesar texto sensible en estaciones de trabajo internas.
- Generacion de respuestas cortas y tareas de preguntas y respuestas: la API permite fijar `max_new_tokens` bajo (por ejemplo 128) para respuestas concisas, como se muestra en el ejemplo de la model card con la capital de Japon.
- Uso con memoria opcional de Chronos: los ficheros .v9rk habilitan funciones de memoria del SDK, utiles en conversaciones o tareas que requieren recuperar contexto previo.
- Evaluacion comparativa de backends: sirve para medir el rendimiento de OpenVINO INT4 frente a otros backends (GGUF, safetensors) sobre el mismo modelo base en CPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no aplica para ejecucion en CPU; el repositorio pesa 1,8 GB en INT4, por lo que se requiere al menos ese espacio en disco y memoria RAM suficiente para cargar los pesos y el runtime de OpenVINO (estimacion no disponible en la model card).
- GPU recomendadas: no se requiere GPU; el backend es OpenVINO sobre CPU Intel x86_64.
- Compatibilidad con GPU consumer: no disponible; el paquete esta orientado a CPU.
- Opciones de despliegue: runtime Chronos 0.6.16 con soporte OpenVINO (`chronos-infer==0.6.16`), descarga con `hf download` y carga mediante `LLMSession.open_openvino`. No se mencionan vLLM, llama.cpp, Ollama ni TGI para este paquete.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-Chronos-2B-OpenVINO-INT4 | Aproximadamente 2.000 millones | No disponible | OpenVINO IR INT4 | No disponible | Hugging Face (6 descargas) |
| Qwen/Qwen3.5-2B | Aproximadamente 2.000 millones | No disponible | Pesos originales (no detallado) | No disponible | Hugging Face |
| Otros paquetes OpenVINO INT4 de modelos de 2B | No disponible | No disponible | OpenVINO IR INT4 | No disponible | No disponible |

La comparativa se limita al modelo base del que deriva el paquete; no se dispone de datos de benchmarks ni de especificaciones detalladas de alternativas comparables en la informacion proporcionada.

## Limitaciones y advertencias

- La model card no declara licencia explicita; el uso comercial depende de la licencia del modelo base Qwen3.5-2B y de las condiciones de NOTICE.md, que no se detallan en la informacion disponible.
- El paquete depende de un runtime de terceros (Chronos 0.6.16) y de OpenVINO; la compatibilidad con otras herramientas de inferencia no esta documentada.
- La cuantizacion INT4 puede degradar la calidad de las respuestas frente a los pesos originales en precision completa; no se publican evaluaciones que cuantifiquen esa perdida.
- No se documentan idiomas soportados, longitud de contexto ni sesgos conocidos.
- El repositorio tiene solo 6 descargas y 0 likes, por lo que no hay evidencia publica de uso en produccion ni de mantenimiento continuado.
- La fecha de creacion indicada (2026-12-15) es posterior a la fecha actual; conviene verificar la procedencia y autenticidad del repositorio antes de usarlo.
- Riesgo de alucinacion: inherente a los modelos de generacion de texto de 2B parametros; no se han publicado tasas de error.
- El ejemplo de la model card usa `answer_with_capsule(None, ...)` con un contexto nulo; el comportamiento con contextos largos o conversaciones multi-turno no esta documentado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/AtomGradient/Qwen3.5-Chronos-2B-OpenVINO-INT4
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Aviso de atribucion de pesos: NOTICE.md (referenciado en la model card, sin URL directa en la informacion proporcionada)
