# meetara-lab/meetara-phi-3.5-mini-instruct-gguf

## Resumen

meeTARA Phi-3.5-mini-instruct GGUF es una cuantizacion en formato GGUF (Q4_K_M) del modelo microsoft/Phi-3.5-mini-instruct, publicada por el usuario meetara-lab el 7 de enero de 2026. Se trata de un modelo de 3.821.079.552 parametros (~3,8B) orientado a generacion de texto conversacional y disenado para ejecutarse en local con llama.cpp, Ollama y runtimes compatibles, sin dependencia de servicios en la nube.

La aportacion diferencial del repositorio no es el modelo base, sino una plantilla de chat embebida en el propio GGUF que implementa lo que el autor denomina un sistema de deteccion de 20 capas: analisis de patrones de rechazo, n-gramas, clusters semanticos, deteccion de intencion, emociones, tono, idioma y calibracion de persona, entre otros. Todo ello funciona sin codigo backend, ya que la logica reside en la plantilla Jinja del archivo.

Su relevancia actual es acotada pero practica: ofrece una alternativa offline-first de ~2,23 GiB para asistentes conversacionales con requisitos de privacidad, aunque el repositorio no documenta la revision exacta del modelo origen, los comandos de conversion ni los checksums, lo que limita su reproducibilidad y su evaluacion rigurosa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Phi-3.5 (transformer decoder-only, segun modelo base) |
| Parametros totales | 3.821.079.552 (~3,8B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card; el ejemplo de llama-cpp-python usa n_ctx=4096 |
| Tipos de cuantizacion | Q4_K_M (unico archivo publicado) |
| Idiomas soportados | no disponibles (la model card menciona deteccion de idioma no ingles en la plantilla, sin listado formal) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |
| Tamano del archivo publicado | 2,23 GiB (Q4_K_M) |
| Tamano del repositorio | 7,2 GB |
| Libreria | llama.cpp |
| Modelo base | microsoft/Phi-3.5-mini-instruct |
| Descargas / likes | 107 / 0 |
| Fecha de creacion | 2026-01-07 |
| Ultima actualizacion | 2026-12-29 |

## Arquitectura y entrenamiento

El modelo base es Phi-3.5-mini-instruct de Microsoft, un transformer decoder-only de ~3,8B parametros ajustado para instrucciones. La model card del repositorio cuantizado no aporta detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO; esos datos corresponden a la ficha del modelo original y no se reproducen aqui. Tampoco se documenta la revision concreta de microsoft/Phi-3.5-mini-instruct utilizada como origen ni el proceso de conversion a GGUF.

La innovacion declarada por el autor es la plantilla de chat embebida en el GGUF, que implementa 20 capas de deteccion: patrones de rechazo para peticiones daninas, patrones contextuales multipalabra, n-gramas (bigramas y trigramas), clusters semanticos, patrones de entidad, senales de intencion, mezcla de emociones, deteccion de tono, tipo de pregunta, control de longitud de respuesta, puntuacion ponderada por dominio, seleccion por puntuacion, memoria conversacional multiturno, avisos de seguridad automaticos (sanidad, legal, crisis), saludos y cierres naturales, respuestas estructuradas, calibracion de persona (principiante/intermedio/experto), deteccion de idioma, puntuacion de confianza y palabras clave negativas para penalizar falsos positivos entre dominios. Conviene subrayar que estas capas son heuristicas basadas en reglas dentro de la plantilla, no capacidades aprendidas por el modelo, y no se acompanan de evaluacion cuantitativa en el repositorio.

## Capacidades

- Generacion de texto conversacional multiturno con plantilla de chat embebida (soportada por Ollama, llama-server con `--jinja` y llama-cpp-python).
- Deteccion heuristica de dominio, intencion, emocion, tono y tipo de pregunta mediante la plantilla de 20 capas.
- Ajuste de estilo de respuesta: tono casual, formal o tecnico; longitud concisa, estandar o detallada.
- Avisos de seguridad automaticos para dominios de sanidad, legal y crisis, segun la plantilla.
- Deteccion de indicios de idioma distinto del ingles y adaptacion del idioma de respuesta (sin listado oficial de idiomas soportados).
- Calibracion de nivel de expertise (principiante, intermedio, experto) en la respuesta.
- Soporte de tool calling / function calling: no disponible en la documentacion del repositorio.
- Capacidades de agentes y razonamiento multi-paso: no disponibles en la documentacion del repositorio.
- Vision, audio y modo thinking: no disponibles.
- Razonamiento, codigo y matematicas: heredados del modelo base, sin evaluacion publicada en este repositorio.

## Casos de uso

- Asistente personal offline: el GGUF de 2,23 GiB se ejecuta integramente en local con Ollama o llama.cpp, lo que permite un asistente conversacional sin enviar datos a terceros; adecuado para usuarios con requisitos de privacidad.
- Atencion al cliente en entornos sin conectividad: el modelo puede gestionar conversaciones multiturno (la plantilla incluye memoria conversacional y cambio de dominio) en despliegues en tienda, planta o campo donde no hay salida a internet.
- Clasificacion previa de consultas por dominio e intencion: las capas 5 a 12 de la plantilla asignan senales de intencion y puntuacion ponderada por dominio, lo que permite enrutar peticiones hacia flujos especializados sin un clasificador externo.
- Generacion de respuestas con estructura adaptada: la capa 16 ajusta las secciones de la respuesta al tipo de pregunta (como-se, comparativa, si/no), util para generar borradores de documentacion o respuestas de soporte con formato homogeneo.
- Prototipado rapido de asistentes empaticos: las capas de mezcla emocional y deteccion de tono son utiles para experimentar con respuestas adaptadas al estado del usuario en investigacion de interaccion, siempre con validacion humana.
- Despliegue en hardware modesto para educacion: al caber en GPU de consumo y en CPU con suficiente RAM, sirve para demos en aula o talleres de IA local sin infraestructura de servidor.
- Filtrado basico de peticiones daninas: la capa 1 de patrones de rechazo actua como primera barrera en entornos donde no se dispone de un sistema de moderacion externo, aunque requiere validacion adicional.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio no incluye evaluaciones de MMLU, HumanEval, GSM8K ni de las 20 capas de la plantilla, ni mediciones de latencia o throughput.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo Q4_K_M ocupa 2,23 GiB en disco; el propio autor advierte de que el tamano del archivo no equivale al requisito de memoria y que este depende del runtime, la longitud de contexto y el offload a GPU. No se han publicado mediciones.
- GPU recomendadas: no disponibles; el repositorio no especifica GPU concretas (A100, H100, RTX 4090, etc.).
- GPU de consumo: por el tamano de pesos (~2,23 GiB en Q4_K_M) es esperable que quepa en GPU de consumo con 4-8 GB de VRAM, pero no hay medicion publicada que lo confirme.
- Opciones de despliegue documentadas: Ollama (`ollama run hf.co/meetara-lab/meetara-phi-3.5-mini-instruct-gguf:Q4_K_M`), llama.cpp (`llama-server -hf ... --jinja --port 8080`) y llama-cpp-python. TGI y vLLM no se mencionan.
- Compatibilidad de runtime: se requiere una version reciente de Ollama, llama.cpp o llama-cpp-python que soporte la arquitectura y la plantilla de chat embebida; el autor advierte de que el soporte puede variar entre versiones.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Rendimiento publicado |
|---|---|---|---|---|---|
| meetara-lab/meetara-phi-3.5-mini-instruct-gguf | ~3,8B | no disponible (ejemplo con n_ctx=4096) | Q4_K_M (GGUF) | Apache 2.0 | no disponible |
| microsoft/Phi-3.5-mini-instruct | ~3,8B | no disponible en esta ficha | pesos originales (safetensors) | MIT segun el modelo base (no verificado en esta busqueda) | no disponible en esta ficha |
| Otras cuantizaciones GGUF de Phi-3.5-mini-instruct | ~3,8B | no disponible | Q4_K_M y otras | Apache 2.0 (heredada) | no disponible |

La comparativa se limita al modelo base y a otras cuantizaciones del mismo; no se dispone de datos de benchmarks ni de contexto oficial en la informacion proporcionada para contrastar con alternativas de otro linaje.

## Limitaciones y advertencias

- La cuantizacion puede alterar la calidad de las respuestas; el propio autor recomienda validar calidad, seguridad y compatibilidad de runtime antes de desplegar.
- Las 20 capas de "inteligencia" son heuristicas basadas en reglas dentro de la plantilla Jinja: pueden producir falsos positivos y falsos negativos en la deteccion de dominio, emocion o intencion, y no han sido evaluadas publicamente.
- Riesgo de alucinacion: inherente al modelo base; las respuestas pueden ser inexactas y no sustituyen asesoramiento profesional cualificado (sanidad, legal, crisis), segun advierte el autor.
- Idiomas: la model card no publica un listado oficial de idiomas soportados; la deteccion de idioma de la plantilla es heuristica y no garantiza respuestas correctas fuera del ingles.
- Reproducibilidad: no se documentan la revision exacta del modelo origen, los comandos de conversion ni los checksums; el autor pide verificarlos antes de reproducir el build.
- Licencia: Apache 2.0 en este repositorio; deben revisarse tambien los terminos del modelo base microsoft/Phi-3.5-mini-instruct antes de uso comercial.
- Adopcion muy baja (107 descargas, 0 likes) y ausencia de benchmarks: no hay evidencia publica de robustez en produccion.
- El repositorio ocupa 7,2 GB, muy por encima de los 2,23 GiB del unico archivo GGUF documentado en la tabla de la model card; conviene inspeccionar los archivos antes de descargar.

## Enlaces

- Hugging Face: https://huggingface.co/meetara-lab/meetara-phi-3.5-mini-instruct-gguf
- Modelo base: https://huggingface.co/microsoft/Phi-3.5-mini-instruct
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la informacion disponible.
