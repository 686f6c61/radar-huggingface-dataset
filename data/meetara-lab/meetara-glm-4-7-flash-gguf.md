# meetara-lab/meetara-glm-4.7-flash-gguf

## Resumen

meetara-glm-4.7-flash-gguf es una cuantización en formato GGUF del modelo zai-org/GLM-4.7-Flash, publicada por meetara-lab y preparada para su uso con llama.cpp y runtimes compatibles como Ollama o llama-cpp-python. El repositorio no aporta un modelo nuevo: empaqueta el checkpoint original de Z.ai en una cuantización Q4_K_M (16,89 GiB) para ejecución local y offline, con la plantilla de chat y el tokenizador del modelo base preservados.

El objetivo declarado es servir como núcleo instructivo del asistente empático meeTARA, donde la detección de intención, el análisis emocional, el enrutado de dominio y las capas de seguridad se aplican desde el prompt de sistema y el runtime de la aplicación, no desde los pesos cuantizados. Es relevante ahora porque permite desplegar un modelo de cerca de 30.000 millones de parámetros en hardware de consumo con memoria moderada, sin depender de API externas.

Los metadatos del Hub registran 29.943.393.920 parámetros en los pesos completos, 36,3 GB de tamaño de repositorio y licencia Apache 2.0. No se documentan la arquitectura interna, la longitud de contexto nativa ni los datos de entrenamiento; el autor remite a la model card del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (se remite a la model card de zai-org/GLM-4.7-Flash) |
| Parametros totales | 29.943.393.920 (metadatos del Hub para los pesos completos) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (el ejemplo de llama-cpp-python usa n_ctx=4096) |
| Tipos de cuantizacion | Q4_K_M (única publicada en este repositorio) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

No hay información sobre la arquitectura del modelo subyacente en la documentación proporcionada: la model card de este repositorio indica explícitamente "Architecture: see the upstream model card" y no detalla si se trata de un transformer denso, un MoE o una arquitectura híbrida, ni el número de parámetros activos. Tampoco se documentan el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO en el modelo base.

En cuanto al proceso de este repositorio, se trata de una conversión a GGUF con cuantización Q4_K_M, descrita por el autor como un equilibrio entre calidad, memoria RAM y velocidad. Se preservan el tokenizador y la plantilla de chat del modelo original, y el archivo incluye la plantilla Jinja embebida, lo que permite usarla con `llama-server --jinja`. El autor no documenta la revisión exacta del modelo fuente, los comandos de conversión ni los checksums, y recomienda verificarlos antes de reproducir el build.

## Capacidades

- Generación de texto conversacional en formato instruct, con plantilla de chat embebida compatible con el formato de mensajes de llama.cpp.
- Respuestas estructuradas y guiado hacia pasos de acción concretos, según el uso previsto declarado por el autor.
- Adaptación de tono y profundidad al contexto de la conversación y a la urgencia percibida en el prompt (comportamiento que depende del prompt de sistema y del runtime de meeTARA).
- Enrutado de dominio, análisis emocional y capas de seguridad cuando se opera con el stack meeTARA y sus prompts; el GGUF por sí solo no incorpora esas capas.
- Ejecución completamente local y offline en llama.cpp, Ollama y llama-cpp-python, con API compatible con endpoints de chat.
- No se documentan capacidades de visión, audio, tool calling, razonamiento multi-paso ni modo de pensamiento explícito.

## Casos de uso

- Asistente conversacional local: desplegado con `llama-server --jinja` o Ollama, el modelo atiende conversaciones multi-turno mediante la plantilla de chat embebida, sin envío de datos a terceros.
- Aplicaciones offline con requisitos de privacidad: al ejecutarse íntegramente en local con un archivo Q4_K_M de 16,89 GiB, es adecuado para entornos sin conectividad o con datos que no pueden salir de la infraestructura.
- Integración en el stack meeTARA: como núcleo instructivo del asistente empático, combinado con los prompts de enrutado de dominio y las capas de seguridad del runtime.
- Asistencia en la planificación diaria: el ejemplo oficial de la model card pide tres formas prácticas de organizar el día, un uso típico de asistencia personal con respuestas estructuradas.
- Prototipado de productos conversacionales: llama-cpp-python expone `create_chat_completion` con la misma interfaz de mensajes, lo que facilita integrarlo en prototipos en Python antes de decidir el backend de producción.
- Evaluación comparativa de cuantizaciones: el archivo Q4_K_M permite medir en hardware propio la pérdida de calidad frente al checkpoint original y validar compatibilidad con versiones de llama.cpp y Ollama.
- Base para ajuste de prompts de dominio: al conservar el tokenizador y la plantilla originales, sirve como punto de partida para desarrollar y probar prompts de sistema especializados antes de invertir en infraestructura.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Tamaño del archivo publicado: `meetara-glm-4.7-flash-Q4_K_M.gguf` ocupa 16,89 GiB.
- El tamaño de archivo no equivale a la memoria necesaria: el runtime, la longitud de contexto, el offload a GPU y cualquier proyector afectan al consumo. El autor recomienda medir en el hardware propio.
- VRAM/RAM estimada: no medida por el autor. Como referencia, la cuantización Q4_K_M de un modelo de cerca de 30.000 millones de parámetros ocupa los pesos en torno a 17 GiB, a lo que hay que sumar la caché KV del contexto elegido.
- No cabe íntegramente en GPU de consumo con 24 GiB si se usa un contexto corto y todos los parámetros en memoria; el offload parcial a CPU es una alternativa documentada del ecosistema llama.cpp.
- GPU recomendadas: no disponibles en la documentación proporcionada; el ejemplo de la model card usa `n_ctx=4096` en CPU con llama-cpp-python.
- Opciones de despliegue documentadas en la model card: Ollama (`ollama run hf.co/meetara-lab/meetara-glm-4.7-flash-gguf:Q4_K_M`), llama.cpp server (`llama-server -hf ... --jinja --port 8080`), llama-cpp-python y descarga directa con `hf download`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Formato / cuantizacion | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| meetara-glm-4.7-flash-gguf | 29.943.393.920 (pesos completos) | GGUF, Q4_K_M (16,89 GiB) | No disponible | Apache 2.0 | Hub de Hugging Face (1.299 descargas) |
| zai-org/GLM-4.7-Flash | No disponible | Checkpoint original del modelo base | No disponible | No disponible (consultar su model card) | Hub de Hugging Face |
| Otras cuantizaciones GGUF de GLM-4.7-Flash | Depende de la cuantizacion | GGUF | No disponible | Depende del autor | No disponible |

No se han encontrado datos de rendimiento del modelo ni de alternativas de la misma categoría en la información proporcionada, por lo que la comparación se limita a parámetros, formato, licencia y disponibilidad.

## Limitaciones y advertencias

- La cuantización Q4_K_M puede alterar la calidad de las salidas respecto al modelo original; el autor lo advierte y recomienda validar calidad, seguridad y compatibilidad del runtime antes de desplegar.
- Las respuestas pueden ser inexactas y no deben sustituir consejo profesional cualificado.
- El GGUF no contiene por sí solo el enrutado de dominio, el análisis emocional, las capas de seguridad ni la estructuración de respuestas de meeTARA: esos comportamientos dependen del prompt de sistema y del runtime de la aplicación.
- No se documentan idiomas soportados, dominio de contexto nativo ni sesgos conocidos; la model card remite al modelo base zai-org/GLM-4.7-Flash para términos y limitaciones.
- La revisión exacta del modelo fuente, los comandos de conversión y los checksums no están documentados; conviene verificarlos antes de reproducir el build.
- La plantilla de chat Jinja embebida requiere versiones recientes de los runtimes; no todas las versiones de llama.cpp u Ollama pueden procesarla.
- Licencia Apache 2.0 en este repositorio; deben revisarse además los términos del modelo base antes de un uso comercial.
- El repositorio registra 0 likes y 1.299 descargas, con lo que hay poca evidencia comunitaria de validación.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/meetara-lab/meetara-glm-4.7-flash-gguf
- Modelo base: https://huggingface.co/zai-org/GLM-4.7-Flash
