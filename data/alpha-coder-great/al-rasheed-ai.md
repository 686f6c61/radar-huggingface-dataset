# alpha-coder-great/al-rasheed-ai

## Resumen

Al-Rasheed AI es un modelo de lenguaje afinado y distribuido en formato GGUF, desarrollado por el usuario alpha-coder-great (contacto: mkaramrashid2012@gmail.com) con el objetivo de asistir en consultas sobre conocimiento islámico, referencias coránicas y cuestiones religiosas básicas. Según la model card, está construido sobre la arquitectura Llama 3 y se distribuye cuantizado en Q4_K_M, con un contexto configurado de 8192 tokens y temperatura 0.7 en la configuración de ejemplo.

El modelo forma parte de un proyecto mayor, la Al-Rasheed Islamic App, una aplicación con enfoque offline-first que integra chat con IA local y, según el autor, un modelo separado de recitación coránica que evalúa la pronunciación del usuario. La propuesta de valor es ofrecer asistencia islámica sin dependencia de servicios en la nube, priorizando privacidad y funcionamiento en dispositivo.

La información técnica publicada es escasa: no se detallan parámetros totales, composición del dataset de entrenamiento, proceso de alineación ni resultados de evaluación. La model card insiste en que el modelo es una herramienta de referencia experimental y no sustituye a muftíes, ulemas ni autoridades religiosas cualificadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Llama 3, según la model card) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 8192 tokens (valor de `num_ctx` en la configuración de ejemplo) |
| Tipos de cuantizacion | Q4_K_M (única publicada; archivo `al-rasheed-ai-Q4_K_M.gguf`) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF |
| Tamano del repositorio | 2.0 GB |
| Descargas | 2318 |
| Fecha de creacion | 2026-07-14 |
| Ultima actualizacion | 2026-12-08 |

## Arquitectura y entrenamiento

La model card indica que el modelo se basa en la arquitectura Llama 3 y que es un modelo de lenguaje afinado ("fine-tuned language model"). No se especifica el modelo base concreto, el número de parámetros, la cantidad de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de alineación como RLHF o DPO.

El prompt de sistema incluido en la model card establece la identidad del asistente como "Al-Rasheed-AI" y le instruye a no presentarse como "QuranGuide" salvo que se pregunte por su versión anterior. El nombre del archivo de origen citado (`./quran-guide Q4_K_M.gguf`) sugiere que deriva de un modelo previo del mismo autor denominado QuranGuide. No se documentan innovaciones técnicas adicionales (decodificación especulativa, atención lineal, arquitecturas híbridas, etc.).

## Capacidades

- Generación de texto conversacional orientada a consultas sobre conocimiento islámico, terminología religiosa y prácticas cotidianas.
- Asistencia en la exploración de significados y enseñanzas de pasajes coránicos, con advertencia explícita de verificación independiente.
- Información introductoria sobre dictámenes islámicos (rulings), incluyendo cuestiones más avanzadas como punto de partida para investigación posterior.
- Identificación de temas que requieren consulta con scholars cualificados.
- Ejecución local mediante software compatible con GGUF, con inferencia en el dispositivo del usuario.
- Integración en la Al-Rasheed Islamic App para chat offline.
- El proyecto menciona un modelo separado de recitación que evalúa pronunciación correcta o incorrecta; no se confirma que esta capacidad esté incluida en este checkpoint.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento extendido (thinking mode).

## Casos de uso

- Consulta de conceptos islámicos básicos: el modelo responde a preguntas sobre terminología y prácticas religiosas en conversaciones multi-turno dentro de su ventana de 8192 tokens, útil como primer punto de contacto educativo.
- Exploración de pasajes coránicos: permite obtener explicaciones introductorias sobre significados y enseñanzas, siempre con la advertencia de verificar las citas contra fuentes auténticas.
- Asistencia offline en dispositivos sin conectividad: al ejecutarse localmente en formato GGUF, resulta adecuado para entornos con restricciones de red o requisitos de privacidad.
- Integración en aplicación móvil de contenido islámico: sirve como motor de chat dentro de la Al-Rasheed Islamic App, donde la inferencia ocurre en el dispositivo.
- Punto de partida para investigación religiosa: ayuda a formular preguntas y a identificar qué temas conviene llevar a un scholar cualificado.
- Educación introductoria sobre dictámenes: ofrece información básica sobre rulings con cautela, apropiada para contextos formativos no vinculantes.
- Despliegue en hardware de consumo: su cuantización Q4_K_M y un repositorio de 2.0 GB permiten ejecución en equipos personales con software GGUF, sin infraestructura de servidor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 2.0 GB y el único archivo publicado es Q4_K_M; se puede estimar un consumo en torno a 2-3 GB incluyendo overhead de contexto, aunque no se confirma el tamaño de parámetros del modelo.
- GPU recomendadas: no disponible. Por el tamaño del archivo, es plausible su ejecución en GPUs de consumo, pero el autor no publica requisitos oficiales.
- Cabe en GPU de consumo: probablemente sí en tarjetas con 4 GB o más de VRAM dada la cuantización Q4_K_M, si bien no hay confirmación oficial.
- Opciones de despliegue: software compatible con GGUF (llama.cpp, Ollama, LM Studio y similares). El autor cita una configuración con `temperature 0.7` y `num_ctx 8192`.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. La model card no identifica el modelo base exacto ni ofrece métricas que permitan una comparación rigurosa con alternativas de la misma categoría o tamaño. Cualquier comparación numérica sería especulativa.

## Limitaciones y advertencias

- La propia model card declara que el modelo es una herramienta de referencia experimental y no un scholar, muftí ni autoridad religiosa; puede generar contenido incorrecto.
- Riesgo de alucinación en citas coránicas, referencias a hadices y dictámenes: el autor exige verificación independiente de todas las citas y opiniones.
- Calidad y precisión variables según el tema, reconocido explícitamente por el desarrollador.
- Licencia no especificada: no se puede confirmar si se permite uso comercial; conviene contactar con el autor antes de cualquier despliegue productivo.
- Idiomas soportados no documentados: no se garantiza un rendimiento adecuado fuera del idioma en que fue afinado.
- Sin datos de benchmarks, parámetros ni dataset de entrenamiento: imposible evaluar sesgos, cobertura o robustez de forma objetiva.
- Contexto limitado a 8192 tokens en la configuración de ejemplo, insuficiente para documentos extensos o conversaciones muy largas.
- Proyecto en desarrollo activo según el autor, con un modelo futuro separado planificado; la versión actual puede quedar obsoleta.
- La funcionalidad offline depende de la versión de la app, el dispositivo y el modelo seleccionado, según advierte la propia documentación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alpha-coder-great/al-rasheed-ai
- Sitio web oficial del proyecto: https://mkaramrashid2012-code.github.io/Al-Rasheed-AI/
- Contacto del autor: mkaramrashid2012@gmail.com
