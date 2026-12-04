# alpha-coder-great/al-rasheed-ai

## Resumen

Al-Rasheed AI es un modelo de lenguaje afinado y distribuido en formato GGUF por el desarrollador independiente alpha-coder-great, orientado especificamente a la consulta de conocimiento islamico, referencias coranicas y orientacion religiosa basica. Segun la model card, el modelo se construye sobre la arquitectura Llama 3 y se publica como un unico archivo cuantizado Q4_K_M, pensado para inferencia local y sin conexion dentro de la aplicacion movil Al-Rasheed Islamic App.

El proyecto se posiciona como una herramienta de referencia y acompanamiento para la comunidad musulmana, con enfasis en la privacidad: la inferencia se ejecuta en el dispositivo del usuario en lugar de depender de servicios en la nube. La model card declara un contexto de 8192 tokens y una temperatura recomendada de 0,7, y presenta el modelo como parte de un proyecto mayor que incluye un modelo separado de recitacion coranica para evaluar la pronunciacion.

La relevancia del modelo es limitada pero concreta: cubre un nicho de asistencia religiosa offline en un formato ligero y desplegable en hardware de consumo. No obstante, la informacion publica es escasa (sin licencia declarada, sin idiomas especificados, sin benchmarks ni detalles de entrenamiento), lo que restringe seriamente su evaluacion rigurosa para uso en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer basada en Llama 3 (segun la model card) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no se declara arquitectura MoE) |
| Longitud de contexto | 8192 tokens (parametro num_ctx recomendado) |
| Tipos de cuantizacion | Q4_K_M (unico archivo publicado) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (al-rasheed-ai-Q4_K_M.gguf) |

## Arquitectura y entrenamiento

La model card indica que el modelo se basa en la arquitectura Llama 3 y que se trata de una version afinada de un modelo existente, pero no especifica el modelo base exacto, su tamano ni el numero de parametros. Tampoco se documentan el volumen de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de alineacion como RLHF o DPO.

El unico artefacto publicado es un archivo GGUF cuantizado en Q4_K_M, derivado de un modelo previo denominado internamente quran-guide. La model card incluye un system prompt de ejemplo que fija la identidad del asistente y una configuracion recomendada de generacion (temperatura 0,7 y ventana de contexto de 8192 tokens). No se describe ninguna innovacion tecnica adicional, como decodificacion especulativa o mecanismos de atencion alternativa.

## Capacidades

- Generacion de texto conversacional en el dominio de conocimiento islamico: conceptos basicos, terminologia y practicas religiosas cotidianas.
- Asistencia sobre referencias coranicas y exploracion de significados de pasajes, con advertencia explicita de verificacion por parte del usuario.
- Orientacion introductoria sobre dictamenes islamicos (fiqh basico), presentada como punto de partida y no como autoridad religiosa.
- Identificacion de temas que requieren consulta con eruditos o muftis cualificados.
- Inferencia local y offline mediante software compatible con GGUF.
- Integracion dentro de la aplicacion Al-Rasheed Islamic App, junto a un modelo separado de recitacion que evalua la pronunciacion del usuario.
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multimodales (vision, audio): no disponible en el modelo de lenguaje; la funcion de audio corresponde a un modelo de recitacion distinto segun la model card.

## Casos de uso

- Consulta religiosa offline en dispositivos moviles: el modelo se ejecuta localmente dentro de la aplicacion Al-Rasheed, de modo que un usuario sin conexion puede plantear preguntas basicas sobre practicas islamicas sin enviar datos a la nube, lo que encaja con el enfoque de privacidad del proyecto.
- Asistente de estudio introductorio del Coran: permite explorar significados y ensenanzas de pasajes concretos como material de apoyo, aprovechando la ventana de 8192 tokens para mantener el contexto de una conversacion de estudio multi-turno.
- Acompanamiento en la practica religiosa diaria: responde dudas cotidianas sobre terminos y conceptos islamicos, sirviendo como primera referencia antes de acudir a fuentes autenticas.
- Triaje hacia fuentes autorizadas: el modelo puede identificar cuando una pregunta excede su alcance y orientar al usuario hacia eruditos o referencias fiables, funcionando como capa de clasificacion previa en una aplicacion de orientacion religiosa.
- Despliegue en hardware de consumo: al publicarse en GGUF Q4_K_M y ocupar el repositorio unos 2,0 GB, puede ejecutarse con llama.cpp u Ollama en equipos personales, lo que facilita prototipos y demos sin infraestructura GPU dedicada.
- Integracion en la app Al-Rasheed como componente de chat: el system prompt de identidad incluido en la model card permite fijar la personalidad del asistente y combinarlo con el modelo de recitacion para ofrecer una experiencia educativa completa dentro de la aplicacion.
- Base para experimentacion con fine-tuning de dominio religioso: investigadores interesados en adaptaciones de Llama 3 a dominios especializados pueden usar el modelo como referencia cualitativa, aunque la falta de documentacion limita su valor comparativo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma exacta al desconocerse el numero de parametros; el unico archivo publicado (Q4_K_M) ocupa aproximadamente 2,0 GB, por lo que la huella en memoria sera del orden de esa cifra mas el overhead de contexto (ventana de 8192 tokens).
- GPU recomendadas: no disponibles. Por el tamano del archivo, es plausible su ejecucion en GPU de consumo, pero no hay datos oficiales que lo confirmen.
- Compatibilidad con GPU de consumo: probable segun el tamano del artefacto, sin confirmacion del autor.
- Opciones de despliegue: llama.cpp, Ollama y cualquier runtime compatible con GGUF; la model card menciona inferencia local con software compatible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Enfoque |
|---|---|---|---|---|---|
| Al-Rasheed AI | no disponible (Llama 3 afinado) | 8192 | GGUF Q4_K_M | no disponible | Conocimiento islamico offline |
| Alternativas de dominio religioso | no disponible | no disponible | no disponible | no disponible | no disponible |
| Llama 3 (base generica) | no disponible en esta ficha | no disponible | safetensors, GGUF | licencia Llama | Proposito general |

No se dispone de informacion suficiente para establecer una comparativa cuantitativa con modelos de la misma categoria; los datos de parametros, licencia y rendimiento del modelo evaluado no estan publicados.

## Limitaciones y advertencias

- Ausencia de licencia declarada: no se especifican condiciones de uso comercial, redistribucion ni modificacion, lo que impide evaluar su viabilidad legal en produccion.
- Riesgo de alucinacion elevado en un dominio sensible: la propia model card advierte que el modelo puede generar contenido incorrecto y que las citas coranicas, hadices y dictamenes deben verificarse de forma independiente.
- No es una autoridad religiosa: el autor lo declara explicitamente como herramienta experimental y no como sustituto de muftis o eruditos cualificados.
- Idiomas soportados no documentados: se desconoce el alcance multilingue real, incluido el arabe.
- Entrenamiento no documentado: sin datos de tokens, dataset ni alineacion, no es posible evaluar sesgos de forma sistematica ni reproducir el proceso.
- Unica cuantizacion disponible (Q4_K_M): limita el ajuste fino entre calidad y recursos y no permite desplegar en precision completa.
- Informacion de parametros ausente: dificulta el dimensionamiento de infraestructura y la comparacion con alternativas.
- Model card incompleta: el autor indica que el README esta caido y que la informacion se limita a lo publicado, con contacto por correo para mas detalles.
- Contexto de 8192 tokens: suficiente para conversaciones de estudio, pero limitado para analisis extensos de texto coranico o corpus largos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alpha-coder-great/al-rasheed-ai
- Sitio web oficial del proyecto: https://mkaramrashid2012-code.github.io/Al-Rasheed-AI/
- Contacto del autor: mkaramrashid2012@gmail.com
