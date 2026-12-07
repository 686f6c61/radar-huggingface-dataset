# alpha-coder-great/al-rasheed-ai

## Resumen

Al-Rasheed AI es un modelo de lenguaje en formato GGUF presentado por el autor alpha-coder-great como un ajuste fino orientado a conocimiento islamico, referencias coranicas y asistencia religiosa basica. Segun la model card, esta construido sobre la arquitectura Llama 3 y se distribuye unicamente como archivo cuantizado Q4_K_M, con un contexto configurado de 8192 tokens en el ejemplo de plantilla incluido. El repositorio ocupa aproximadamente 2.0 GB, lo que es coherente con un modelo de pocos miles de millones de parametros cuantizado a 4 bits.

El modelo forma parte de un proyecto mayor, la Al-Rasheed Islamic App, una aplicacion movil de enfoque offline-first que integra chat con IA y un modelo separado de recitacion coranica. La propuesta de valor es ofrecer asistencia islamica sin depender de servicios en la nube, priorizando privacidad y funcionamiento local en dispositivos del usuario. La model card insiste en que la herramienta es experimental y no sustituye a muftis ni ulemas.

La relevancia actual es limitada pero concreta: los modelos pequenos cuantizados para dominios religiosos y despliegue en dispositivo son un nicho creciente, aunque este caso concreto carece de documentacion tecnica verificable (licencia, idiomas, datos de entrenamiento y benchmarks no declarados). La informacion disponible procede casi integramente de la model card del autor y no ha sido validada de forma independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer, basada en Llama 3 (segun la model card) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no se declara MoE) |
| Longitud de contexto | 8192 tokens (valor de `num_ctx` en la plantilla de ejemplo) |
| Tipos de cuantizacion | Q4_K_M (unico archivo publicado) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

La model card indica que el modelo se basa en la arquitectura Llama 3 y que es un ajuste fino de un modelo existente, sin especificar cual. No se documentan el numero de parametros, el volumen de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de alineacion como RLHF o DPO. Tampoco se detalla la estrategia de ajuste (LoRA, QLoRA, full fine-tuning) ni el proceso de cuantizacion mas alla de la etiqueta Q4_K_M.

El unico artefacto publicado es un archivo GGUF cuantizado a 4 bits, pensado para inferencia local con software compatible (llama.cpp, Ollama u otros). No se aportan detalles sobre innovaciones tecnicas, decodificacion especulativa, atencion lineal ni optimizaciones de inferencia. La plantilla de sistema incluida define identidad ("Al-Rasheed-AI"), temperatura 0.7 y contexto de 8192 tokens.

## Capacidades

- Generacion de texto y conversacion multi-turno en el dominio islamico declarado.
- Asistencia sobre conceptos islamicos, terminologia y practicas religiosas basicas.
- Exploracion de significados y ensenanzas de pasajes coranicos, con advertencia explicita de verificacion.
- Informacion introductoria sobre dictamenes islamicos (fiqh basico), segun el autor.
- Identificacion de temas que requieren consulta con eruditos cualificados.
- Integracion en una aplicacion movil con inferencia local offline.
- No se declara soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito.
- Capacidades multilingues: no disponibles (la model card esta en ingles y no especifica idiomas).

## Casos de uso

- Consulta religiosa offline en movil: el modelo, al ser un GGUF Q4_K_M de unos 2 GB, puede ejecutarse en el propio dispositivo dentro de la Al-Rasheed Islamic App, ofreciendo respuestas sin conexion y sin enviar datos a la nube.
- Educacion islamica basica: sirve como apoyo para explicar terminos, conceptos y practicas a usuarios principiantes, siempre con la advertencia de verificar fuentes.
- Punto de partida para investigacion: ayuda a formular preguntas y localizar temas que luego el usuario contrasta con fuentes autenticas o consulta con un erudito.
- Asistencia en la comprension de pasajes coranicos: el contexto de 8192 tokens permite incluir un pasaje y formular preguntas de interpretacion, aunque las citas deben verificarse manualmente.
- Despliegue en entornos con restricciones de privacidad: comunidades o mezquitas que quieran un asistente local sin dependencia de APIs externas pueden ejecutarlo con llama.cpp u Ollama.
- Prototipado de asistentes de nicho: desarrolladores que quieran evaluar el ajuste fino de dominio religioso como base para sus propias aplicaciones pueden usar el GGUF como referencia.
- Integracion en pipelines educativos: combinado con el modelo de recitacion que menciona el proyecto, puede formar parte de una experiencia de aprendizaje coranico mas amplia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: un archivo Q4_K_M de aproximadamente 2 GB requiere del orden de 2,5 a 3,5 GB de memoria al cargar, incluyendo overhead de contexto; con 8192 tokens de contexto la huella puede crecer de forma apreciable.
- GPU recomendadas: no documentadas por el autor; por tamano, cabria en GPUs consumer con 6-8 GB de VRAM (RTX 3060, RTX 4060, RTX 2070) y en GPUs de mayor capacidad (RTX 4090, A100, H100) sin problema.
- Cabe en GPU consumer: si, previsiblemente en cualquier GPU con 6 GB o mas; tambien puede ejecutarse en CPU.
- Opciones de despliegue: llama.cpp, Ollama y cualquier runtime compatible con GGUF; vLLM y TGI no se mencionan y su soporte para este archivo concreto no esta confirmado.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Al-Rasheed AI | no disponible | 8192 | GGUF Q4_K_M | no disponible | Ajuste fino islamico, offline, sin benchmarks |
| Modelos Llama 3 de 8B (Meta) | 8B | 8192 | safetensors, GGUF | Llama 3 Community License | Base generica, ampliamente documentada |
| Modelos Qwen2.5 de 7B | 7B | 32768 | safetensors, GGUF | Apache 2.0 (segun variante) | Multilingue, buen rendimiento en codigo y matematicas |

La comparacion es orientativa: no se dispone de datos verificables sobre el tamano real ni el rendimiento de Al-Rasheed AI, por lo que la equiparacion con modelos de 7-8B se basa solo en el tamano del archivo cuantizado.

## Limitaciones y advertencias

- Ausencia total de benchmarks: no hay evidencia publicada de calidad, exactitud ni robustez.
- Riesgo elevado de alucinacion en citas coranicas, hadices y dictamenes; la propia model card exige verificacion independiente.
- No sustituye a muftis ni ulemas; el autor lo declara explicitamente como herramienta experimental.
- Licencia no declarada: no se puede confirmar el uso comercial ni la redistribucion.
- Idiomas soportados no especificados; el rendimiento en castellano o en arabe es desconocido.
- Solo se publica una cuantizacion Q4_K_M, sin pesos completos ni versiones de mayor precision.
- Documentacion tecnica minima: se desconoce el modelo base exacto, el dataset y el proceso de ajuste.
- Sesgos potenciales derivados del corpus de ajuste no documentado, con posible sesgo doctrinal.
- Contexto limitado a 8192 tokens, inferior al de alternativas contemporaneas con ventanas de 32K o mas.
- El proyecto depende de un unico autor y de una aplicacion movil; la sostenibilidad y el mantenimiento a largo plazo no estan garantizados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alpha-coder-great/al-rasheed-ai
- Sitio web oficial del proyecto: https://mkaramrashid2012-code.github.io/Al-Rasheed-AI/
- Contacto del autor: mkaramrashid2012@gmail.com
