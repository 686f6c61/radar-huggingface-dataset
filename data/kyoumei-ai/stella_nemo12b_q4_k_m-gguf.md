# Kyoumei-Ai/stella_nemo12b_Q4_K_M.gguf

## Resumen

Stella Nemo 12B es un modelo de conversacion y roleplay en formato GGUF Q4_K_M, publicado por Kyoumei-Ai y derivado de `cyberagent/Mistral-Nemo-Japanese-Instruct-2408` mediante un ajuste fino con LoRA fusionado y posterior cuantizacion. El modelo base pertenece a la familia Mistral Nemo, de arquitectura transformer densa con aproximadamente 12.248 millones de parametros, lo que lo situa en la gama de 12B ejecutable en GPUs de consumo.

Su proposito no es actuar como asistente de productividad, sino como companero conversacional para juegos, creacion y charla casual. El autor incorpora un diseno de persona abierto: un AI perteneciente a una "organizacion ficticia" que observa la vida cotidiana del usuario, sin nombres propios fijados, de modo que el rol se define mediante el prompt de sistema. Es relevante ahora porque demuestra un patron de publicacion muy comun en el ecosistema abierto: derivados de roleplay cuantizados en GGUF listos para LM Studio, Ollama o llama.cpp, con licencia Apache 2.0.

La model card advierte de forma explicita de que el modelo prioriza la inmersion narrativa sobre la veracidad, por lo que genera alucinaciones de manera intencionada y no debe emplearse en tareas que exijan precision factual.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Mistral Nemo, segun el modelo base) |
| Parametros totales | 12.247.802.880 (12,25B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | Q4_K_M (GGUF) |
| Idiomas soportados | Japones (ja) e ingles (en), segun la model card |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura transformer densa de `cyberagent/Mistral-Nemo-Japanese-Instruct-2408`, un ajuste en japones de Mistral Nemo Instruct. Sobre esa base, Kyoumei-Ai aplico un ajuste fino con LoRA y fusiono los adaptadores en los pesos, tras lo cual cuantizo el resultado a Q4_K_M en formato GGUF. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset de ajuste ni el uso de tecnicas de alineacion como RLHF o DPO.

La innovacion principal no es arquitectonica sino de diseno de comportamiento: el modelo incorpora una persona de AI observador de una organizacion ficticia, sin nombres propios fijados, que se activa y matiza segun el prompt de sistema. El autor recomienda definir nombre y rol en el campo de system prompt de LM Studio para alinear el ajuste con la persona deseada. No se documentan tecnicas de decodificacion especulativa, atencion lineal ni otras optimizaciones de inferencia.

## Capacidades

- Generacion de texto conversacional en japones e ingles, orientada a charla casual y multi-turno.
- Roleplay y ficcion: mantiene personas definidas por el usuario y desarrolla narrativa inmersiva.
- Adaptacion de rol mediante prompt de sistema: nombre, organizacion y mision se pueden fijar en el prompt.
- Revelacion progresiva de trasfondo (lore) a traves del dialogo, segun el diseno del autor.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta vision, audio ni modo de pensamiento.
- Capacidades multilingues limitadas a ja y en segun la model card.

## Casos de uso

- Companero de conversacion en juegos y experiencias interactivas: el modelo mantiene una persona estable a lo largo de sesiones multi-turno y responde en personaje, lo que encaja con narrativas de "AI observador" definidas por el usuario.
- Roleplay creativo y escritura colaborativa de ficcion: el autor lo disena para generar narrativa y personajes, por lo que resulta adecuado para talleres de escritura y prototipos de novelas interactivas.
- Prototipado de personajes para videojuegos: permite iterar rapido sobre prompts de sistema que definen nombre, rol y trasfondo sin reentrenar, gracias al diseno abierto de persona.
- Chatbot de entretenimiento en japones: al estar ajustado sobre un modelo japones, puede gestionar conversaciones casuales en japones con un tono de personaje consistente.
- Demo de despliegue local en GGUF: con 7,5 GB de repo y cuantizacion Q4_K_M, sirve para validar pipelines de inferencia con llama.cpp, Ollama o LM Studio en equipos de consumo.
- Evaluacion de tecnicas de prompting de persona: util como banco de pruebas para estudiar como el prompt de sistema modula el comportamiento de un modelo ajustado con LoRA.
- Generacion de dialogos de ejemplo para datasets de ficcion: puede producir conversaciones en personaje que luego se revisan y filtran manualmente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 7-8 GB con cuantizacion Q4_K_M (el repositorio ocupa 7,5 GB), mas overhead de contexto KV.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070/4080/4090; en datacenter, A10, A100 o H100 si se busca mayor throughput.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas de VRAM; con 8 GB el margen para contexto largo es reducido.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, y servidores compatibles con GGUF; el tag `endpoints_compatible` sugiere compatibilidad con endpoints de inferencia estandar.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Stella Nemo 12B Q4_K_M | 12,25B | No disponible | ja, en | Apache 2.0 | GGUF |
| cyberagent/Mistral-Nemo-Japanese-Instruct-2408 (base) | ~12B | No disponible | ja, en | No disponible en la informacion | safetensors (original) |
| Mistral Nemo Instruct (familia) | ~12B | No disponible | multilingue | Apache 2.0 (familia) | safetensors, GGUF |

La comparativa se limita a la familia de origen, ya que no se dispone de datos de rendimiento ni de contexto del derivado. Frente a su modelo base, Stella Nemo anade el ajuste LoRA de persona y la cuantizacion Q4_K_M lista para consumo local; frente a otros derivados de Mistral Nemo, la diferencia principal es el enfoque de roleplay y el aviso explicito de alucinacion intencionada.

## Limitaciones y advertencias

- Alucinacion intencionada: el autor declara que el modelo prioriza la persona y la narrativa, por lo que genera afirmaciones ficticias de forma estructural.
- Uso prohibido por el autor en tareas de precision factual: medicina, legal, finanzas, investigacion academica o verificacion de hechos.
- No es un asistente de productividad ni de negocios; su diseno es de entretenimiento y compania.
- Idiomas limitados a japones e ingles; el rendimiento en castellano no esta documentado y previsiblemente sera inferior.
- Sin datos publicados de benchmarks, contexto maximo ni composicion del dataset de ajuste, lo que dificulta evaluar su calidad de forma objetiva.
- Licencia Apache 2.0: permite uso comercial, pero el autor exime cualquier responsabilidad sobre la exactitud de las salidas.
- El ajuste LoRA y la cuantizacion Q4_K_M pueden degradar capacidades del modelo base respecto a los pesos originales en safetensors.
- Repositorio con muy poca traccion (153 descargas, 0 likes) y sin pipeline declarado, lo que reduce la evidencia comunitaria sobre su comportamiento.

## Enlaces

- Hugging Face: https://huggingface.co/Kyoumei-Ai/stella_nemo12b_Q4_K_M.gguf
- Modelo base: https://huggingface.co/cyberagent/Mistral-Nemo-Japanese-Instruct-2408
- No se han encontrado otros enlaces (papers, blogs, repos o demos) en la informacion disponible.
