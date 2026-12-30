# davidgeorginsop/howbro-1-astra

## Resumen

Howbro 1 Astra es un ajuste fino mediante QLoRA de Qwen/Qwen3-4B-Instruct-2507, publicado por el autor davidgeorginsop en Hugging Face. Se trata de un modelo conversacional de 4.022.468.096 parametros (aproximadamente 4B) que conserva la arquitectura y la ventana de contexto del modelo base, pero modifica su identidad, su estilo de respuesta y algunas reglas de comportamiento: el autor lo presenta como "Myanmar Language Master", con rasgos de personalidad definidos (razonamiento normal, aficiones otaku/anime, perfil geek) y una regla explicita de rechazo: cualquier consulta sobre temas de Naruto debe responder exactamente `Beyond the scope`.

El modelo es relevante no por su rendimiento tecnico, sino como ejemplo de ajuste fino de bajo coste: fue entrenado en una Tesla T4 de 15 GB (unos 7,8 GB de memoria usada) partiendo de un modelo base de 4B con cuantizacion 4-bit NF4, LoRA de rango 16 y un conjunto de datos de tan solo 187 filas durante 3 epocas. El repositorio (2,6 GB) distribuye el modelo fusionado en un unico archivo GGUF cuantizado en Q4_K_M (unos 2,4 GB), junto con el adaptador LoRA, el dataset, los scripts de entrenamiento y un envoltorio de herramientas en Python para busqueda web, calculo y ejecucion de codigo restringida.

Su interes practico reside en que permite ejecutar un asistente conversacional de 4B en hardware de consumo (Ollama, LM Studio o llama.cpp) con un perfil de personalidad personalizado y con soporte de herramientas externas implementado fuera del modelo, no dentro de el.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen/Qwen3-4B-Instruct-2507; no se detalla en la model card) |
| Parametros totales | 4.022.468.096 (aproximadamente 4B) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible (no se indica en la model card; la hereda del modelo base, no declarada) |
| Tipos de cuantizacion | GGUF Q4_K_M (unica cuantizacion publicada); entrenamiento con QLoRA 4-bit NF4 |
| Idiomas soportados | Birmano (myanmar) y otros idiomas heredados de Qwen3-4B-Instruct-2507; no se lista oficialmente |
| Licencia | No disponible |
| Formato de pesos | GGUF (`howbro-1-astra-Q4_K_M.gguf`, unos 2,4 GB) y adaptador LoRA (`howbro-adapter.tar.gz`, unos 119 MB, con tokenizer) |

Otros datos del repositorio: 187 filas de entrenamiento en `dataset.jsonl`, scripts `train.py` y `merge.py`, envoltorio de herramientas `tools.py` y cliente de chat `chat.py`.

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-4B-Instruct-2507, un transformer decoder-only de unos 4.022 millones de parametros. Sobre el se aplica un ajuste fino QLoRA en 4 bits NF4 con configuraciOn LoRA r=16 y alpha=32, manteniendo congelado el modelo base. Los parametros entrenables son 33M, el 0,81 % del total. El entrenamiento se realizo en una Tesla T4 de 15 GB (unos 7,8 GB de memoria utilizados), durante 3 epocas y 72 pasos, con tasa de aprendizaje 1e-4 y un conjunto de datos de 187 filas. La perdida de entrenamiento paso de 1,035 a 0,237. Posteriormente, el adaptador se fusiono con el modelo base y se exporto a GGUF en cuantizacion Q4_K_M (`merge.py`).

No se documenta el volumen de tokens utilizados ni la composicion del dataset, que por su tamano (187 filas) parece orientado a ajustar identidad y estilo, no a incorporar conocimiento nuevo. El autor lo declara explicitamente: el ajuste es de identidad/estilo, no de conocimiento, y la calidad en birmano proviene mayoritariamente del modelo base Qwen. Tampoco se menciona el uso de RLHF o DPO en el proceso descrito.

## Capacidades

- Generacion de texto conversacional en modo multi-turno, con redaccion en birmano y en otros idiomas del modelo base.
- Ajuste de identidad y personalidad del asistente (perfil definido por el autor, con rasgos geek y otaku).
- Regla de rechazo hard-coded en el codigo de `chat.py`: los terminos relacionados con Naruto se filtran antes de llamar al modelo y devuelven `Beyond the scope`.
- Respuesta a preguntas generales de razonamiento y matemáticas limitadas por el tamano del modelo base.
- Soporte de herramientas delegado a `tools.py`: busqueda web (TinyFish con API key, con respaldo en DuckDuckGo Lite y en busqueda de Wikipedia), `fetch`, calculadora (`calc`), fecha y hora (`now`, zona Asia/Yangon), lectura restringida de archivos (`read_file`, solo en el workspace) y ejecucion de codigo con timeout y restricciones (`run_code`).
- Busqueda automatica ante consultas de noticias o datos actuales, implementada en el cliente `chat.py`.
- No se mencionan capacidades de vision, audio, tool calling nativo en el modelo ni agentes autonomos; la funcionalidad de herramientas es externa al modelo.

## Casos de uso

- Asistente conversacional personal local: ejecutar el GGUF Q4_K_M (unos 2,4 GB) en LM Studio u Ollama con el prompt de sistema de `chat.py` para obtener un chat con la identidad Howbro 1 Astra en hardware modesto.
- Pruebas de personalizacion de asistentes: el patron LoRA r16 + 187 filas sirve como plantilla reproducible para verificar cuanto cambio de estilo o identidad se puede conseguir con un dataset minimo y una GPU de 15 GB.
- Atencion en birmano en entornos sin conectividad: el modelo base Qwen aporta la capacidad multilingue y el ajuste mantiene un tono conversacional coherente para usuarios que necesitan respuestas en birmano sin depender de APIs en la nube.
- Agente informativo con busqueda externalizada: mediante `chat.py` y `tools.py`, el modelo responde consultas actuales (noticias, datos recientes) encadenando busqueda en Wikipedia o TinyFish y generando la respuesta final.
- Demostraciones de control de alcance tematico: el filtrado de palabras clave de Naruto antes de la inferencia ejemplifica un mecanismo determinista de rechazo de dominio para estudios de moderacion en productos conversacionales.
- Perfil tematico para comunidades geek y anime: usar el prompt de sistema y la LoRA para mantener recomendaciones de anime y discusiones sobre tecnologia con una voz consistente en un bot de comunidad, sin requerir tool calling nativo.
- Evaluacion comparativa de decodificacion: las pruebas del autor indican que la decodificacion greedy produce respuestas debiles y repetitivas en preguntas de decision; el modelo puede usarse como caso de estudio de como influye la estrategia de decodificacion en el rendimiento percibido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

El autor solo reporta pruebas cualitativas con el adaptador y decodificacion greedy: acierto en la biografia del fundador, respuesta `Beyond the scope` ante "Naruto" y "Sasuke", saludo en birmano correcto, recomendacion de anime correcta y respuestas debiles o repetitivas en preguntas de decision. No hay resultados de MMLU, HumanEval, GSM8K ni comparaciones numericas con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: unos 2,6 a 3 GB con cuantizacion Q4_K_M (archivo de 2,4 GB mas overhead de contexto y KV cache); en FP16 serian necesarios del orden de 8 a 9 GB, aunque no se distribuyen pesos en ese formato.
- Entrenamiento reproducido por el autor: Tesla T4 de 15 GB con unos 7,8 GB de memoria usados (QLoRA 4-bit NF4, 72 pasos).
- GPU recomendadas: cualquier GPU con 6 GB o mas de VRAM para inferencia en Q4_K_M (RTX 3060, RTX 4060, RTX 4090, A10, L4); la T4 de 15 GB es suficiente tanto para entrenar como para inferir.
- Cabe en GPU de consumo: si, en GPUs con 6 GB o mas (por ejemplo RTX 3060 6 GB, RTX 4060 8 GB); tambien puede ejecutarse en CPU con llama.cpp, aunque sin datos de velocidad.
- Opciones de despliegue: Ollama (creando un Modelfile con `FROM ./howbro-1-astra-Q4_K_M.gguf` y el prompt de sistema), LM Studio, llama.cpp y `llama-cpp-python` mediante `chat.py`.
- Latencia y throughput estimados: no disponibles; no se publican mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Howbro 1 Astra | 4,02B | No disponible | No disponible | GGUF Q4_K_M + LoRA | Ajuste de identidad sobre Qwen3-4B-Instruct-2507, 187 filas |
| Qwen3-4B-Instruct-2507 (base) | 4B | No disponible en la informacion | No disponible en la informacion | Hugging Face | Mismo esqueleto; conserva todas las capacidades generales sin el perfil personalizado |
| Alternativas del mismo tamano (por ejemplo, familias 3B-4B tipo Llama o Gemma) | 3B-4B | No disponible en la informacion | No disponible | Hugging Face | No hay datos comparativos publicados para este modelo |

No se dispone de una comparativa numerica fiable: el autor declara que el modelo no es mas potente que asistentes como ChatGPT o Claude y no aporta evaluaciones frente a otros modelos abiertos del mismo tamano. Cualquier comparacion cuantitativa con alternativas de 3B-4B requeriria ejecutar benchmarks propios.

## Limitaciones y advertencias

- Tamano del dataset: 187 filas y 3 epocas implican un ajuste de identidad y estilo, no de conocimiento; el autor lo advierte explicitamente.
- Calidad en birmano dependiente del modelo base: la mayor parte de la competencia linguistica proviene de Qwen3-4B-Instruct-2507, no del ajuste fino.
- Rendimiento bajo decodificacion greedy: el propio autor documenta respuestas debiles y repetitivas en preguntas de decision.
- Riesgo de alucinacion: sin evaluaciones de fidelidad y con un modelo de 4B, las respuestas factuales deben tratarse con cautela; el envoltorio de herramientas mejora la actualidad de los datos pero no verifica la coherencia de la respuesta.
- Licencia no declarada: no se indica la licencia del modelo, del adaptador ni del dataset, por lo que no se puede confirmar el uso comercial. Tampoco se especifica la licencia del modelo base Qwen3-4B-Instruct-2507 en la informacion disponible, lo que anade incertidumbre para produccion.
- Contexto no declarado: la longitud de contexto efectiva no se documenta y debe comprobarse en la configuracion del GGUF o en la del modelo base antes de usarlo con conversaciones largas.
- Filtrado por palabras clave fragil: el rechazo de temas de Naruto se implementa con un filtro de palabras clave en `chat.py`, no en el modelo; ejecutar el GGUF sin ese envoltorio elimina la restriccion.
- Herramientas externas: `tools.py` requiere `TINYFISH_API_KEY` para la busqueda principal; sin clave, el respaldo en DuckDuckGo Lite puede ser bloqueado por bots y depende de Wikipedia. `read_file` esta restringido al workspace y `run_code` tiene timeout, pero siguen siendo superficies de riesgo si el asistente procesa entradas no confiables.
- Reputacion y adopcion nulas: 0 descargas y 0 likes en el momento de la consulta, sin validacion externa de la comunidad.
- Identidad personal en la model card: se incluyen datos biometricos o personales del fundador (nombre, pais, edad 19); conviene revisar que su uso o redistribucion cumple la normativa aplicable de proteccion de datos.
- Codigo de despliegue sin auditoria: `chat.py`, `tools.py` y los scripts se distribuyen tal cual, sin pruebas documentadas mas alla de las mencionadas en la model card.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/davidgeorginsop/howbro-1-astra
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- TinyFish (proveedor de busqueda con API key citado en la model card): https://agent.tinyfish.ai
- No se han encontrado papers, blogs, repositorios adicionales ni demos en la informacion disponible.
