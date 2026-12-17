# Kyoumei-Ai/stella_gemma4_e4b-Q4_K_M.gguf

## Resumen

Stella Gemma4 E4B Q4_K_M es una cuantizacion GGUF en formato Q4_K_M de un modelo afinado con LoRA sobre `google/gemma-4-e4b`, publicado por el usuario Kyoumei-Ai. El ajuste esta orientado a conversacion, roleplay y ficcion, con un foco declarado en japones e ingles, y se distribuye bajo licencia Apache 2.0. El repositorio ocupa 5,3 GB y los metadatos del Hub indican 7.463.013.674 parametros en los pesos completos.

El modelo incorpora una persona disenada explicitamente: un "AI de una organizacion ficticia" encargado de observar la vida cotidiana humana y al propio usuario. El autor no fija nombres propios ni nombres de organizacion, de modo que el comportamiento se define mediante el system prompt o el primer turno de la conversacion. Esta pensado como companero de juego y creacion, no como asistente de productividad.

Su relevancia practica es limitada fuera del nicho de roleplay: el propio autor advierte que el modelo genera alucinaciones de forma intencional y estructural para sostener la inmersion narrativa, y prohibe su uso en tareas que exijan exactitud factual. Es, por tanto, un ejemplo claro de modelo de consumo recreativo empaquetado en GGUF para ejecucion local.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base: `google/gemma-4-e4b`; transformer segun la nomenclatura del base, no confirmado en la informacion) |
| Parametros totales | 7.463.013.674 (metadatos del Hub sobre los pesos completos) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (unica variante publicada en este repositorio) |
| Idiomas soportados | japones (ja), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo base `google/gemma-4-e4b` en la documentacion proporcionada. La model card indica unicamente que se trata de un ajuste fino con LoRA sobre ese modelo base, con los adaptadores fusionados (merged) en los pesos y posteriormente cuantizados a Q4_K_M en formato GGUF.

Tampoco se especifican el volumen de tokens de entrenamiento, la composicion del dataset de ajuste, ni si se emplearon tecnicas de RLHF o DPO. La unica innovacion tecnica documentada es el diseno de persona: el autor describe un personaje de "organizacion ficticia" sin nombres propios fijados, de modo que el rol se completa mediante el system prompt. El autor menciona como entorno de uso recomendado LM Studio y su campo de system prompt.

## Capacidades

- Generacion de texto conversacional en japones e ingles, con registro de roleplay y ficcion.
- Interpretacion de persona: adopta nombre, rol y mision definidos por el system prompt o por el primer turno del usuario.
- Revelacion progresiva de trasfondo narrativo a traves del dialogo, segun el autor.
- Soporte de conversacion multiturno orientada a inmersion y creacion literaria.
- Capacidad de generar contenido ficticio y narrativo de forma deliberada, incluso cuando contradice hechos reales.
- No se documentan capacidades de tool calling, function calling, agentes, vision, audio, modo de razonamiento extendido ni matematicas.

## Casos de uso

- Roleplay de personaje en juegos de mesa o narrativos: el modelo adopta el rol de un AI observador definido en el system prompt y mantiene la persona a lo largo de la partida, gracias al ajuste especifico de roleplay.
- Companero de escritura de ficcion: util para generar dialogos y escenas con una voz de personaje consistente, aprovechando que el modelo prioriza la inmersion narrativa sobre la exactitud factual.
- Simulacion de interlocutor en ejercicios de escritura creativa: el autor sugiere definir nombre y mision en el prompt para obtener respuestas mas ricas.
- Prototipado de chatbots de entretenimiento en local: al ser un GGUF Q4_K_M de unos 5,3 GB, puede ejecutarse en equipos de consumo sin infraestructura de servidor.
- Exploracion de personajes interactivos con trasfondo oculto: el diseno abierto permite que el usuario descubra la "mision de vigilancia" del personaje mediante preguntas.
- Demostraciones de fine-tuning LoRA sobre modelos Gemma: el repositorio sirve como ejemplo reproducible de un pipeline LoRA mas cuantizacion GGUF.
- Uso en entornos sin conexion para juegos de texto o narrativa interactiva, al no requerir API externa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo Q4_K_M ocupa 5,3 GB, por lo que se necesita aproximadamente esa cantidad de memoria mas el margen para la cache KV; con contexto corto cabe en GPUs de 8 GB.
- GPU recomendadas: no hay recomendaciones del autor; por tamano, tarjetas consumer de 8-12 GB (RTX 3060 Ti, RTX 4060, RTX 4070) son suficientes para el archivo cuantizado. GPUs de datacenter (A100, H100) no aportan ventaja significativa a este tamano.
- Cabe en GPU consumer: si, en tarjetas con 8 GB o mas de VRAM para el archivo Q4_K_M; en configuracion CPU con RAM suficiente tambien es viable.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio (mencionado explicitamente por el autor), y cualquier runtime compatible con GGUF. El tag `endpoints_compatible` del Hub sugiere compatibilidad con endpoints gestionados.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de rendimiento del modelo ni de especificaciones detalladas de alternativas en la informacion proporcionada. Como referencia estructural, el modelo base declarado es `google/gemma-4-e4b`, del que este repositorio es una derivacion cuantizada y afinada; no se han encontrado en la informacion otros modelos comparables con datos verificables.

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Stella Gemma4 E4B Q4_K_M | 7,46 mil millones (pesos completos) | no disponible | Apache 2.0 | GGUF Q4_K_M | Fine-tuning LoRA de roleplay |
| `google/gemma-4-e4b` (base) | no disponible | no disponible | no disponible en la informacion | no disponible | Modelo base declarado |
| Alternativas de roleplay GGUF | no disponible | no disponible | no disponible | no disponible | Sin datos en la informacion |

## Limitaciones y advertencias

- Alucinacion intencional: el autor declara que el modelo genera de forma deliberada y estructural afirmaciones ficticias para sostener la persona y la narrativa.
- Prohibido para exactitud factual: el autor desaconseja explicitamente su uso en verificacion de hechos, medicina, derecho, finanzas o investigacion academica.
- No es un asistente de productividad: la model card lo define como companero de juego y entretenimiento, no como asistente de trabajo.
- Idiomas limitados: solo japones e ingles declarados; el rendimiento en castellano no esta documentado.
- Contexto no documentado: se desconoce la longitud de contexto soportada, lo que complica planificar conversaciones largas.
- Sesgos: no se documentan sesgos especificos, pero el diseno de persona "observadora" puede producir respuestas sesgadas hacia ese rol si el prompt no lo matiza.
- Licencia Apache 2.0: permite uso comercial segun los terminos de la licencia, aunque el autor restringe el uso a entretenimiento por diseno del modelo; conviene revisar tambien las condiciones del modelo base `google/gemma-4-e4b`.
- Caveat de produccion: no hay benchmarks publicados, por lo que no se recomienda su despliegue en entornos productivos sin evaluacion previa.
- Repositorio con poca traccion: 335 descargas y 0 likes en el momento de la consulta; sin garantia de mantenimiento.

## Enlaces

- Hugging Face: https://huggingface.co/Kyoumei-Ai/stella_gemma4_e4b-Q4_K_M.gguf
- Modelo base declarado: `google/gemma-4-e4b` (referencia en la model card, sin URL proporcionada)
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion disponible.
