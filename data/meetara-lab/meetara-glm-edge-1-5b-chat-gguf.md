# meetara-lab/meetara-glm-edge-1.5b-chat-gguf

## Resumen

meetara-glm-edge-1.5b-chat-gguf es una cuantizacion en formato GGUF del modelo THUDM/glm-edge-1.5b-chat, publicada por meetara-lab como artefacto de inferencia local para el asistente meeTARA. El checkpoint conserva la arquitectura GLM original del modelo base de 1,5B de parametros y se distribuye en una unica cuantizacion Q4_K_M, pensada para ejecutarse en llama.cpp, Ollama y llama-cpp-python. El repositorio ocupa 1,0 GB y el archivo GGUF publicado pesa 0,91 GiB.

El modelo resuelve el despliegue offline-first de un LLM conversacional pequeno en entornos donde no hay acceso a la nube o donde la latencia y el coste por token importan. Al tratarse de una cuantizacion de un checkpoint ya existente, no incorpora entrenamiento nuevo: las capas de enrutamiento de dominio, analisis emocional y estructura de respuesta que menciona la model card residen en el runtime y en los prompts de la aplicacion meeTARA, no en los pesos del GGUF.

Su relevancia actual es practica: permite levantar un asistente conversacional de 1,5B parametros en hardware de consumo con una huella de disco inferior a 1 GiB, usando el tokenizador y la plantilla de chat del modelo original. Los metadatos del Hub registran 525 descargas y 0 likes, con ultima actualizacion el 29 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GLM (familia del modelo base THUDM/glm-edge-1.5b-chat) |
| Parametros totales | 1.593.427.968 |
| Parametros activos | no disponible (no es un modelo MoE segun los metadatos) |
| Longitud de contexto | no disponible en la model card; el ejemplo de uso emplea n_ctx=4096 |
| Tipos de cuantizacion | Q4_K_M (unico archivo publicado) |
| Idiomas soportados | no disponible |
| Licencia | other |
| Formato de pesos | GGUF |
| Tamano del archivo GGUF | 0,91 GiB |
| Tamano del repositorio | 1,0 GB |
| Biblioteca de inferencia | llama.cpp |
| Modelo base | THUDM/glm-edge-1.5b-chat |

## Arquitectura y entrenamiento

El repositorio no documenta entrenamiento propio. Es una conversion de pesos del checkpoint THUDM/glm-edge-1.5b-chat a formato GGUF con cuantizacion Q4_K_M, realizada por meetara-lab. La arquitectura corresponde a la familia GLM del modelo base, con 1.593.427.968 parametros totales segun los metadatos del Hub. La model card no detalla el numero de capas, dimensiones de atencion ni el esquema de atencion del transformer subyacente; esos datos deben consultarse en la ficha del modelo original.

Tampoco se documentan el volumen de tokens de entrenamiento, la composicion del dataset, ni si el checkpoint original paso por RLHF o DPO. La model card indica que se preservan el tokenizador y la plantilla de chat del upstream y que el runtime debe soportar plantillas Jinja incrustadas (por ejemplo, con la opcion `--jinja` de llama-server). Las funciones de enrutamiento de dominio, analisis emocional, capas de seguridad y estructuracion de respuestas se aplican en la aplicacion meeTARA, no en los pesos.

## Capacidades

- Generacion de texto conversacional en formato chat, mediante la plantilla incrustada en el GGUF.
- Soporte de conversaciones multi-turno a traves de la API de chat de llama.cpp (`create_chat_completion`).
- Inferencia completamente local y offline, sin dependencia de servicios externos.
- Compatibilidad con Ollama y llama.cpp server, incluida la exposicion de plantillas Jinja.
- Respuestas estructuradas y adaptacion emocional solo cuando se combina con el runtime y los prompts de meeTARA; el GGUF por si solo no las garantiza.
- Tool calling, function calling y razonamiento multi-paso: no documentados en la model card.
- Capacidades multimodales (vision, audio): no disponibles.
- Modo de razonamiento explicito: no se menciona en la documentacion disponible.

## Casos de uso

- Asistente conversacional offline en escritorio: con 0,91 GiB de pesos y cuantizacion Q4_K_M, el modelo puede ejecutarse en un portatil sin GPU dedicada y responder mediante llama-cpp-python con `n_ctx=4096`, adecuado para sesiones de chat de longitud moderada.
- Integracion en el stack meeTARA: el repositorio esta empaquetado para que la aplicacion meeTARA enrute consultas hacia el modelo y aplique sus capas de seguridad y estructura de respuesta, usando el GGUF como motor de generacion.
- Prototipado rapido con Ollama: el comando `ollama run hf.co/meetara-lab/meetara-glm-edge-1.5b-chat-gguf:Q4_K_M` permite tener un endpoint HTTP conversacional en minutos para pruebas de prompt engineering.
- Servicio interno detras de llama-server: con `llama-server --jinja --port 8080` se expone una API compatible con OpenAI para integrar el modelo en aplicaciones internas sin salida a internet.
- Evaluacion comparativa de cuantizaciones: al ser un Q4_K_M de un modelo de 1,5B, sirve como punto de partida para medir la perdida de calidad frente al checkpoint original en tareas de chat corto.
- Educacion e investigacion sobre cuantizacion: el repositorio documenta el flujo de descarga, ejecucion y verificacion, aunque no incluye checksums ni el commit exacto del modelo origen, lo que limita la reproducibilidad completa.
- Generacion de respuestas en entornos con restricciones de conectividad: escenarios de campo, industrial o sanidad aislada donde se requiere un modelo pequeno con plantilla de chat estable y bajo consumo de disco.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tablas de MMLU, HumanEval, GSM8K ni comparaciones con otros modelos, y tampoco se documentan mediciones de latencia o tokens por segundo.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: la model card no mide requisitos de memoria y advierte que el tamano del archivo (0,91 GiB) no equivale a consumo de memoria; el runtime, la longitud de contexto, el proyector y el offload a GPU influyen en el uso real.
- GPU recomendadas: no disponibles en la documentacion; por el tamano del modelo, cualquier GPU consumer reciente con al menos 2 GB de VRAM libre puede alojar los pesos en Q4_K_M, pero no hay cifras oficiales.
- Compatibilidad con GPU consumer: previsiblemente si, dado el tamano, aunque no se proporcionan medidas de throughput ni de latencia.
- Opciones de despliegue: llama.cpp (llama-server con `--jinja`), Ollama (`hf.co/meetara-lab/meetara-glm-edge-1.5b-chat-gguf:Q4_K_M`), llama-cpp-python, y cualquier runtime compatible con GGUF que soporte la arquitectura GLM y la plantilla de chat incrustada.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| meetara-glm-edge-1.5b-chat-gguf | 1,5B | no disponible (ejemplo con 4096) | GGUF Q4_K_M | other | Hugging Face, llama.cpp, Ollama |
| THUDM/glm-edge-1.5b-chat | 1,5B | no disponible en esta ficha | safetensors (upstream) | consultar ficha original | Hugging Face |
| Otras cuantizaciones GGUF del mismo base | 1,5B | no disponible | GGUF | dependera del emisor | no disponible en la informacion |

La comparativa se limita al modelo base del que procede, ya que la informacion proporcionada no incluye datos de rendimiento ni de otros modelos de la misma categoria.

## Limitaciones y advertencias

- La cuantizacion Q4_K_M puede alterar la calidad de salida respecto al modelo original; la propia model card recomienda validar calidad, seguridad y compatibilidad de runtime antes de desplegar.
- Las capacidades de inteligencia emocional, enrutamiento de dominio y estructura de respuesta que sugiere el nombre del repositorio dependen del runtime meeTARA y de sus prompts, no del GGUF aislado.
- La licencia figura como "other" sin texto adicional; es necesario consultar los terminos de THUDM/glm-edge-1.5b-chat antes de cualquier uso comercial.
- No se documentan la revision exacta del modelo origen, los comandos de conversion ni checksums, lo que dificulta reproducir el build.
- El modelo esta orientado a conversacion general y no debe usarse como sustituto de consejo profesional cualificado.
- No hay informacion sobre sesgos, idiomas soportados ni riesgo de alucinacion especifico de este checkpoint; se heredan las limitaciones del modelo base.
- El soporte de la plantilla de chat depende de la version del runtime; versiones antiguas de llama.cpp, Ollama o llama-cpp-python pueden no procesarla correctamente.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/meetara-lab/meetara-glm-edge-1.5b-chat-gguf
- Modelo base: https://huggingface.co/THUDM/glm-edge-1.5b-chat
- Descarga directa con huggingface_hub: `hf download meetara-lab/meetara-glm-edge-1.5b-chat-gguf --include "meetara-glm-edge-1.5b-chat-Q4_K_M.gguf" --local-dir .`
- Ejecucion con Ollama: `ollama run hf.co/meetara-lab/meetara-glm-edge-1.5b-chat-gguf:Q4_K_M`
- Servidor llama.cpp: `llama-server -hf meetara-lab/meetara-glm-edge-1.5b-chat-gguf:Q4_K_M --jinja --port 8080`
