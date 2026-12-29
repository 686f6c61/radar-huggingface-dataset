# meetara-lab/meetara-qwen3-4b-thinking-gguf

## Resumen

meeTARA Qwen3-4B-Thinking (GGUF, Q4_K_M) es una version cuantizada en formato GGUF de Qwen/Qwen3-4B-Thinking-2507, publicada por meetara-lab para su uso con llama.cpp, Ollama y runtimes compatibles. El modelo actua como nucleo de razonamiento del asistente empatico meeTARA, y el autor le anade una plantilla de chat con logica de deteccion en 20 capas orientada a IA conversacional con inteligencia emocional y respuestas estructuradas. Tiene 4.022.468.096 parametros y se distribuye bajo licencia Apache 2.0.

Su relevancia radica en que empaqueta en un unico archivo GGUF de 2,33 GiB una funcionalidad de asistente (deteccion de dominio, intencion, emocion, tono y nivel de expertise del usuario) que habitualmente requiere codigo backend adicional. Esto lo hace util para despliegue local y offline-first en entornos con recursos limitados, donde otros modelos de 4B no incorporan este tipo de post-procesado.

El modelo es una cuantizacion, no un reentrenamiento: la inteligencia conversacional descrita proviene de la plantilla de chat incrustada en el GGUF, no de pesos nuevos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3 (transformer, thinking-tuned) |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion del repo; el ejemplo de codigo usa n_ctx=4096 |
| Tipos de cuantizacion | Q4_K_M (publicada) |
| Idiomas soportados | no disponible (la model card menciona deteccion de idioma no ingles en la plantilla de chat) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base es Qwen3-4B-Thinking-2507 de 4.022 millones de parametros, un transformer de la familia Qwen3 ajustado para razonamiento con modo thinking. meetara-lab publica una conversion a GGUF con cuantizacion Q4_K_M, orientada a equilibrar calidad, uso de RAM y velocidad. No se documentan en la informacion disponible comandos de conversion, revision exacta del modelo fuente ni checksums.

La innovacion declarada no esta en los pesos sino en la plantilla de chat incrustada en el archivo GGUF, que implementa un sistema de deteccion en 20 capas ejecutado por el propio runtime: deteccion de patrones de rechazo, desambiguacion contextual de frases, n-gramas, clusters semanticos, patrones de entidades, senales de intencion, mezcla de emociones, tono, tipo de pregunta, longitud de respuesta, puntuacion ponderada de dominio, memoria conversacional multiturno, avisos de seguridad, saludos y despedidas, estructura de respuesta, calibracion de persona, deteccion de idioma, puntuacion de confianza y penalizacion por palabras clave negativas. No se dispone de informacion sobre datos de entrenamiento, numero de tokens, composicion del dataset ni uso de RLHF o DPO.

## Capacidades

- Generacion de texto con modo de razonamiento (thinking) heredado de Qwen3-4B-Thinking-2507.
- Conversacion multiturno con seguimiento de profundidad y cambios de dominio (capa de memoria conversacional de la plantilla).
- Deteccion de dominio mediante puntuacion ponderada con penalizacion de falsos positivos.
- Deteccion de intencion (aprender, arreglar, decidir, crear, validar) y adaptacion del formato de respuesta.
- Deteccion de emociones coexistentes y mezcla de indicaciones compuestas.
- Adaptacion de tono (casual, formal, tecnico) y de nivel de expertise (principiante, intermedio, experto).
- Ajuste de longitud de respuesta segun senales de la consulta.
- Incorporacion automatica de avisos de seguridad en contextos de salud, legal y crisis.
- Deteccion de indicios de idiomas distintos del ingles y respuesta en el idioma del usuario.
- Compatibilidad con plantillas Jinja incrustadas mediante llama-server con la opcion --jinja.
- Tool calling y function calling: no documentado en la informacion disponible.
- Capacidades de vision o audio: no documentado en la informacion disponible.

## Casos de uso

- Asistente local offline-first: desplegar el GGUF en Ollama o llama.cpp como asistente personal sin conexion, beneficiandose de la deteccion integrada de intencion y tono sin escribir backend adicional.
- Atencion al cliente en entornos con recursos limitados: el modelo gestiona conversaciones multiturno y adapta el nivel de detalle segun la consulta, con deteccion de dominios para enrutar respuestas.
- Soporte emocional conversacional: la deteccion de emociones coexistentes y la calibracion de persona permiten respuestas empaticas adaptadas al estado del usuario, adecuado para prototipos de bienestar conversacional.
- Onboarding tecnico de usuarios: la calibracion de expertise (principiante, intermedio, experto) permite explicar el mismo concepto con distinto nivel de profundidad en un chat de soporte.
- Clasificacion previa a un LLM mayor: usar las senales de dominio, intencion y confianza de la plantilla para preprocesar y enrutar consultas hacia modelos especializados en un pipeline.
- Prototipado rapido en local: con 2,33 GiB de archivo Q4_K_M se puede validar un producto conversacional en portatiles o equipos consumer antes de invertir en infraestructura mayor.
- Cumplimiento de privacidad: al ejecutarse integramente en local con llama-cpp-python, permite procesar consultas sensibles sin enviar datos a APIs externas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Tamano del archivo publicado: 2,33 GiB para Q4_K_M. El autor indica que el tamano del fichero no equivale al requisito de memoria.
- RAM/VRAM: no medida por el autor ("Not measured"); como referencia practica, el contexto, el offload a GPU y la plantilla adicional incrementan el consumo, por lo que conviene medir en el hardware objetivo.
- GPU recomendadas: no documentadas; por tamano de cuantizacion cabe en GPUs consumer con 4-6 GB de VRAM o mas, y en CPU mediante llama.cpp.
- Despliegue: Ollama (`ollama run hf.co/meetara-lab/meetara-qwen3-4b-thinking-gguf:Q4_K_M`), llama.cpp (`llama-server --jinja`) y llama-cpp-python.
- Latencia y throughput: no disponibles.
- Tamanometro del repositorio: 10,0 GB (incluye artefactos adicionales).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| meetara-qwen3-4b-thinking-gguf (este) | 4.022 M | no disponible en la informacion | GGUF Q4_K_M | Apache 2.0 | Plantilla de chat con deteccion en 20 capas |
| Qwen/Qwen3-4B-Thinking-2507 (base) | 4.022 M | no disponible en la informacion | safetensors | Apache 2.0 | Modelo original; el GGUF anade la plantilla del asistente |
| Otros GGUF Qwen3-4B Q4_K_M | 4.022 M | no disponible en la informacion | GGUF | Apache 2.0 | Conversion estandar sin el sistema de deteccion incrustado |

No hay modelos comparables documentados en la informacion disponible con la misma combinacion de cuantizacion y logica conversacional incrustada.

## Limitaciones y advertencias

- La cuantizacion Q4_K_M puede alterar la calidad de salida respecto al modelo base.
- Las respuestas pueden ser inexactas y no sustituyen asesoramiento profesional cualificado; el autor lo advierte explicitamente.
- La plantilla de chat incrustada puede no ser procesada por versiones antiguas o incompatibles de los runtimes (Ollama, llama.cpp, llama-cpp-python).
- No se documentan comandos de conversion, revision exacta del modelo fuente ni checksums, lo que limita la reproducibilidad de la build.
- Sesgos conocidos: no disponible.
- Idioma: no se han declarado los idiomas oficialmente soportados; la deteccion de idioma depende de la plantilla.
- Longitud de contexto efectiva: no documentada; el ejemplo usa 4096.
- Restricciones de licencia: Apache 2.0 permite uso comercial y modificacion, pero deben consultarse tambien los terminos del modelo base Qwen3-4B-Thinking-2507.
- Es necesario validar calidad, seguridad y compatibilidad con el runtime antes de usarlo en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/meetara-lab/meetara-qwen3-4b-thinking-gguf
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Thinking-2507
- Repositorio y demos adicionales: no disponible
