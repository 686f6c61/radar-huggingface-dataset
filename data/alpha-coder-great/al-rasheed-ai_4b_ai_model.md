# alpha-coder-great/Al-Rasheed-Ai_4b_ai_model

## Resumen

Al-Rasheed-Ai_4b_ai_model es una ficha alojada en Hugging Face por el usuario alpha-coder-great que, segun los metadatos disponibles, consiste en una distribucion en formato GGUF derivada del modelo base sherif1313/3arabLM-4B-islamic-v2, orientada a generacion de texto en arabe con enfasis en contenido islamico clasico (fiqh, tafsir, hadith, aqeedah y nahw). El repositorio se presenta como proyecto "Al-Rasheed-AI — The Islamic Companion", pensado para uso local y sin conexion en dispositivos moviles Android.

El contenido del repositorio (2,7 GB) corresponde a un proceso de cuantizacion GGUF (se menciona explicitamente Q4_K_M) sobre el modelo base de 4.000 millones de parametros, acompanado de un prompt de sistema extenso que fija la identidad del asistente, sus reglas contra la alucinacion religiosa y parametros de inferencia sugeridos (temperature 0.3, num_ctx 8192). No se documentan datos de entrenamiento propios, brackets de benchmarks ni evaluaciones cuantitativas.

Su relevancia es limitada pero concreta: cubre un nicho (asistentes islamicos en arabe que funcionan completamente offline via llama.cpp/GGUF), con licencia Apache 2.0 y un volumen de 4.720 descargas en el momento de la consulta. La model card mezcla metadatos de dos repositorios distintos (al-rasheed-ai y quran-guide) y contiene instrucciones contradictorias sobre el contexto y la identidad, lo que reduce su fiabilidad como ficha tecnica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (la model card menciona "Llama 3" en un bloque de prompt, sin confirmacion tecnica del modelo base) |
| Parametros totales | no disponible (por el nombre del modelo base se infiere ~4B, sin confirmacion explicita) |
| Parametros activos | no disponible |
| Longitud de contexto | 8192 tokens segun los parametros sugeridos en la model card (num_ctx 8192); no confirmado en la arquitectura del modelo base |
| Tipos de cuantizacion | GGUF; se menciona Q4_K_M explicitamente |
| Idiomas soportados | arabe (tag `language: ar` en el bloque principal); un bloque secundario declara `en` |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF y transformers (el repositorio declara `library_name: transformers` y `quantized_by: Alpha-coder-great`, sobre una cuantizacion GGUF derivada de un modelo base) |

## Arquitectura y entrenamiento

No se proporciona informacion tecnica sobre la arquitectura del modelo base sherif1313/3arabLM-4B-islamic-v2 en la model card. La unica referencia arquitectonica aparece dentro de un bloque de prompt de sistema ("You are built on the Llama 3 architecture"), lo que es un dato de baja fiabilidad. Tampoco se detallan el numero de tokens de entrenamiento, la composicion del corpus (aunque los tags citan Shamela, fiqh, tafsir, hadith, aqeedah y nahw), ni si hubo etapas de RLHF o DPO.

El unico proceso documentado es la cuantizacion a GGUF Q4_K_M realizada por el autor del repositorio ("quantized_by: Alpha-coder-great"), junto con un prompt de sistema extenso que instruye al modelo para priorizar referencias coranicas, evitar fabricar hadices o dictamenes, distinguir citas de interpretaciones y evitar presentarse como mufti. La model card incluye dos bloques tecnicos diferenciados (`FROM ./al-rasheed-ai Q4_K_M.gguf` y `FROM ./quran-guide Q4_K_M.gguf`) con parametros distintos, lo que sugiere que el artefacto es el resultado de fusionar configuraciones de dos proyectos.

## Capacidades

- Generacion de texto y conversacion multi-turno en arabe, con enfasis declarado en dominio islamico (Coran, tafsir, hadith, fiqh, aqeedah y gramatica arabe clasica).
- Asistencia general en preguntas academicas, cientificas, matematicas y de programacion, segun la instruccion de sistema incluida.
- Prompt de sistema preconfigurado que fija la identidad ("Al-Rasheed-AI"), establece parametros de inferencia (temperature 0.3 y num_ctx 8192) y enuncia reglas anti-alucinacion para ambito religioso.
- Capacidad de ejecucion local y offline mediante formatos GGUF compatibles con llama.cpp y similares.
- Especificaciones de `endpoints_compatible` en los metadatos, lo que indica compatibilidad con endpoints de inferencia tipo OpenAI.
- Tool calling, function calling, capacidades de vision, audio o modo "thinking": no disponibles.
- Capacidades multilingues: solo se declara arabe en el bloque principal de la model card.

## Casos de uso

- Estudio de fiqh y consultas basicas de jurisprudencia: el modelo responde en arabe con prompts que priorizan citas coranicas y advertencias de incertidumbre; es adecuado para estudiantes de madrasa con movil Android, gracias a su ejecucion offline en GGUF Q4_K_M.
- Consulta de terminologia de nahw (gramatica arabe clasica): la asignacion de tags especificos (nahw) y el contexto de 8192 tokens permiten resolver dudas tecnicas de analisis sintactico en textos clasicos.
- Linea base para asistentes islamicos en dispositivos: el prompt de sistema extenso y los parametros fijados (temperature 0.3, contexto 8192) permiten integrarlo directamente en una app movil via llama.cpp sin reingenieria.
- Investigacion comparativa sobre alucinacion en dominios religiosos: el prompt anti-alucinacion explicito (no fabricar hadices, no inventar numeros de sura/aya) convierte al modelo en un objeto de estudio para evaluar cumplimiento de reglas en LLM pequenos.
- Redaccion de borradores academicos en arabe sobre patrimonio islamico: los tags Shamela y heritage indican un sesgo hacia corpus clasicos, aprovechable para generar resumenes exploratorios, siempre bajo verificacion humana.
- Educacion con conectividad limitada: el proyecto esta disenado para usuarios con internet intermitente en Pakistan y ambito global; el modelo se distribuye como descarga unica y funciona sin red.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: con cuantizacion Q4_K_M y ~4.000 millones de parametros, el uso de memoria esperado ronda 3-4 GB en inferencia, si bien el dato no aparece documentado en la model card.
- GPU recomendadas: no disponibles en la informacion proporcionada.
- Compatibilidad con GPU de consumo: no confirmada; por tamano del artefacto cuantizado (2,7 GB de repositorio y Q4_K_M) es plausible en GPUs de 8 GB, pero no hay datos oficiales.
- Opciones de despliegue: llama.cpp (por formato GGUF), Ollama y otros servidores compatibles con GGUF; el repositorio tambien declara `transformers` y `endpoints_compatible`.
- Latencia y throughput: no disponibles.
- Nota: el destino declarado del proyecto es ejecucion en Android movil sin conexion, lo que sugiere viabilidad en CPU movil, sin detalles numericos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Al-Rasheed-Ai_4b_ai_model | no disponible (~4B inferido por el nombre del base) | 8192 (segun prompt sugerido) | no disponible | apache-2.0 | Hugging Face, GGUF y transformers |
| sherif1313/3arabLM-4B-islamic-v2 (modelo base) | no disponible (~4B segun nombre) | no disponible | no disponible | no disponible en esta ficha | Hugging Face |
| Modelos arabes ~4B genericos | no disponible | no disponible | no disponible | no disponible | no disponible |
| Modelos islamicos en arabe tipo Al-Rasheed (proyectos similares) | no disponible | no disponible | no disponible | no disponible | no disponible |

No hay datos comparativos publicados en la informacion disponible.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan evaluaciones de sesgo; el prompt de sistema fuerza una perspectiva islamica y puede introducir sesgo doctrinal en respuestas no religiosas si el modelo no discrimina el dominio.
- Riesgo de alucinacion: alto en un dominio tan sensible como el religioso; el propio autor incluye reglas anti-alucinacion extensas y recomienda verificar toda respuesta. No hay evidencia empirica de que esas reglas se cumplan.
- Coherencia de la model card: la ficha contiene dos bloques con metadatos incompatibles (idiomas `ar` y `en`; tags distintos; identificador de marca "Al-Rasheed-AI" frente a "QuranGuide") y cita el modelo base de dos formas distintas (`al-rasheed-ai Q4_K_M.gguf` y `quran-guide Q4_K_M.gguf`), lo que puede afectar a la reproducibilidad.
- Contexto: los 8192 tokens son un valor sugerido en un prompt, no una especificacion confirmada de la arquitectura; el modelo base no tiene documentado este dato.
- Licencia: apache-2.0 declarada, pero el bloque secundario de la model card indica `license: other`, con una discrepancia que habria que aclarar antes de uso comercial.
- Uso en produccion: la model card esta orientada a una app movil Android con 1.500 visitas mensuales al sitio del proyecto y no incluye evaluaciones rigurosas; se recomienda validacion por expertos humanos y verificacion de fuentes antes de cualquier despliegue sensible.
- Advertencia editorial: el texto original incluye llamadas explicitas a compartir el modelo y alcanzar 10.000 descargas; dichas peticiones promocionales no constituyen especificaciones tecnicas.
- Idiomas: no se declara soporte multilengue fuera del arabe (y un bloque en ingles); su uso en otros idiomas no esta respaldado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/alpha-coder-great/Al-Rasheed-Ai_4b_ai_model
- Modelo base: https://huggingface.co/sherif1313/3arabLM-4B-islamic-v2
- Repositorio relacionado (al-rasheed-ai): https://huggingface.co/alpha-coder-great/al-rasheed-ai
- Sitio del proyecto: https://mkaramrashid2012-code.github.io/Al-Rasheed-AI/
- Contacto indicado en la model card: mkaramrashid2012@gmail.com (solo como referencia, no es un enlace técnico)
