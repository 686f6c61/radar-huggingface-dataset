# alpha-coder-great/al-rasheed-ai

## Resumen

Al-Rasheed AI es un modelo de lenguaje en formato GGUF publicado por el usuario alpha-coder-great, presentado como un ajuste fino (fine-tuning) orientado a conocimiento islamico, referencias coranicas y asistencia religiosa basica. Segun la model card, el modelo se construye sobre la arquitectura Llama 3 y se distribuye principalmente como un archivo cuantizado Q4_K_M (al-rasheed-ai-Q4_K_M.gguf) de aproximadamente 2,0 GB en el repositorio de Hugging Face.

El proyecto forma parte de una aplicacion movil llamada Al-Rasheed Islamic App, disenada con un enfoque offline-first: el modelo se ejecuta localmente en el dispositivo del usuario sin depender de servicios en la nube. El autor lo presenta como una herramienta de referencia educativa para la comunidad musulmana, con la advertencia explicita de que no sustituye a eruditos, muftis ni autoridades religiosas cualificadas.

Su relevancia actual radica en el nicho de modelos pequenos y desplegables localmente para dominios especializados, con cuantizacion agresiva que permite inferencia en hardware modesto. No obstante, la informacion tecnica publicada es muy escasa: no se detallan el modelo base exacto, el numero de parametros, la longitud de contexto de entrenamiento ni los datos de ajuste.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Llama 3 (segun la model card) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 8192 tokens (configurado en el ejemplo de la model card con num_ctx) |
| Tipos de cuantizacion | Q4_K_M |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

La model card indica que el modelo esta construido sobre la arquitectura Llama 3, aunque no especifica el modelo base concreto (familia 3, 3.1, 3.2 o variante de parametros). El unico artefacto distribuido en el repositorio es un archivo GGUF cuantizado en Q4_K_M, lo que sugiere que el modelo original se convirtio a formato GGUF para inferencia local mediante herramientas compatibles como llama.cpp.

No se publican datos sobre el proceso de entrenamiento: no se indica el numero de tokens utilizados en el ajuste fino, la composicion del dataset, si se emplearon tecnicas de RLHF, DPO o SFT supervisado, ni si hubo un proceso de alineacion adicional. Tampoco se documentan innovaciones tecnicas como decodificacion especulativa, atencion lineal o arquitecturas hibridas. La model card menciona que el modelo deriva de una version anterior llamada QuranGuide, pero no aporta detalles sobre esa genealogia ni sobre el modelo que la origino.

## Capacidades

- Generacion de texto en el dominio islamico: conceptos basicos, terminologia religiosa, practicas islamicas y preguntas cotidianas de indole religiosa.
- Asistencia con referencias coranicas y explicacion de pasajes del Coran, segun la model card, con la advertencia de que las citas deben verificarse.
- Orientacion sobre rulings islamicos basicos y algunos temas mas avanzados como punto de partida para investigacion posterior.
- Identificacion de temas que requieren consulta con eruditos cualificados.
- Funcionamiento offline mediante inferencia local con software compatible con GGUF.
- Integracion en la Al-Rasheed Islamic App, que incluye un modelo de recitacion offline para evaluar pronunciacion.
- Identidad de asistente configurable mediante prompt de sistema (nombre oficial Al-Rasheed-AI).
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo de pensamiento.

## Casos de uso

- **Aplicacion movil de consulta islamica offline**: el modelo se ejecuta localmente en el dispositivo mediante un runtime GGUF, permitiendo responder preguntas sobre conceptos islamicos sin conexion a internet ni envio de datos a la nube. Su tamano de 2,0 GB en Q4_K_M lo hace viable en telefonos de gama media-alta.
- **Asistente educativo para principiantes**: usuarios que se inician en el conocimiento islamico pueden preguntar por terminologia, practicas basicas y significados de pasajes coranicos, usando el modelo como primer punto de contacto antes de acudir a fuentes autorizadas.
- **Punto de partida para investigacion religiosa**: el modelo puede generar resumenes introductorios sobre rulings o temas avanzados, que el usuario contrasta despues con textos academicos o consultas a scholars.
- **Integracion en la Al-Rasheed Islamic App**: el modelo actua como motor de chat dentro de la aplicacion, junto a funciones de recitacion offline y otros recursos islamicos, ofreciendo una experiencia completa sin dependencia de servicios cloud.
- **Despliegue en entornos con restricciones de privacidad**: comunidades o instituciones que prefieren no enviar consultas religiosas a APIs externas pueden ejecutar el modelo en local con llama.cpp u Ollama, manteniendo la confidencialidad de las conversaciones.
- **Prototipado de asistentes de nicho**: desarrolladores interesados en crear asistentes especializados pueden usar este modelo como referencia de como ajustar y cuantizar un modelo Llama 3 para un dominio concreto y desplegarlo en formato GGUF.
- **Evaluacion de pronunciacion en recitacion**: aunque la model card menciona un modelo de recitacion separado dentro de la app, el ecosistema Al-Rasheed integra ambas capacidades para ofrecer feedback sobre la recitacion del usuario.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- **VRAM estimada para inferencia**: el archivo Q4_K_M ocupa aproximadamente 2,0 GB, por lo que la VRAM necesaria ronda los 2,5-3,5 GB incluyendo overhead de contexto (num_ctx 8192). El tamano del modelo base no esta confirmado, pero un GGUF Q4_K_M de 2,0 GB corresponde tipicamente a un modelo de 3-4 mil millones de parametros.
- **GPU recomendadas**: cualquier GPU con al menos 4 GB de VRAM puede ejecutarlo; GPUs como RTX 3050, RTX 4060, RTX 4090, A100 o H100 son mas que suficientes. En GPUs de gama alta el modelo quedara limitado por latencia de kernel mas que por memoria.
- **Compatibilidad con consumer GPU**: si, cabe en GPUs de gama de entrada y media con 4 GB o mas de VRAM, y tambien en CPU mediante llama.cpp.
- **Opciones de despliegue**: llama.cpp, Ollama, LM Studio, koboldcpp y cualquier runtime compatible con GGUF. No se documenta soporte para vLLM o TGI, que normalmente requieren pesos en safetensors.
- **Latencia y throughput estimados**: no disponibles. Dependeran del hardware, del backend (CPU vs GPU) y de la longitud de contexto utilizada.

## Comparativa con modelos similares

No se dispone de datos suficientes para establecer una comparativa rigurosa: se desconocen el modelo base exacto, el numero de parametros, la licencia y los resultados de evaluacion. Como referencia cualitativa, modelos pequenos en GGUF de proposito general como Llama 3.2 3B Instruct, Qwen2.5 3B Instruct o Gemma 2 2B comparten formato y rango de tamano, pero no se han publicado comparaciones con Al-Rasheed AI.

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Al-Rasheed AI | no disponible | 8192 (configurado) | no disponible | GGUF | Ajuste fino islamico, sin benchmarks |
| Llama 3.2 3B Instruct | 3B | 128K | Llama 3.2 Community | safetensors, GGUF | Referencia de proposito general |
| Qwen2.5 3B Instruct | 3B | 32K | Apache 2.0 | safetensors, GGUF | Referencia multilingue |
| Gemma 2 2B | 2B | 8K | Gemma Terms | safetensors, GGUF | Referencia compacta |

## Limitaciones y advertencias

- **Riesgo de alucinacion en contenido religioso**: el modelo puede generar citas coranicas, hadices o rulings inexactos. La propia model card advierte de que las referencias deben verificarse de forma independiente.
- **No es autoridad religiosa**: el autor indica explicitamente que el modelo no sustituye a muftis, ulama ni eruditos cualificados.
- **Licencia no especificada**: al no publicarse la licencia, no se puede confirmar si el uso comercial esta permitido ni bajo que condiciones. Esto es un riesgo importante para produccion.
- **Idiomas no documentados**: no se indica que idiomas soporta; probablemente arabe e ingles, pero no hay confirmacion.
- **Modelo base desconocido**: no se especifica la version exacta de Llama 3 ni el numero de parametros, lo que dificulta evaluar su rendimiento y requisitos reales.
- **Calidad variable**: la model card reconoce que la calidad y exactitud de las respuestas puede variar.
- **Proyecto en desarrollo**: el autor indica que el modelo actual es parte de un proyecto mas amplio con mejoras y un modelo futuro separado, por lo que puede quedar obsoleto.
- **Documentacion tecnica minima**: no hay informacion sobre datos de entrenamiento, proceso de ajuste ni evaluaciones, lo que limita la reproducibilidad.
- **Uso en produccion**: dado el nicho, la falta de licencia y la ausencia de benchmarks, no se recomienda su uso en produccion sin una evaluacion exhaustiva previa.

## Enlaces

- Hugging Face: https://huggingface.co/alpha-coder-great/al-rasheed-ai
- Sitio web oficial del proyecto: https://mkaramrashid2012-code.github.io/Al-Rasheed-AI/
- Contacto indicado en la model card: mkaramrashid2012@gmail.com
