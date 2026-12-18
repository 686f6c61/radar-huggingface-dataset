# alpha-coder-great/Al-Rasheed-Ai_4b_ai_model

## Resumen

Al-Rasheed-AI es un modelo de lenguaje de tipo GGUF, presentado como un asistente conversacional especializado en conocimiento islámico ("The Islamic Companion"), publicado por el usuario alpha-coder-great en Hugging Face. El repositorio ocupa 2,7 GB y contiene al menos un archivo `al-rasheed-ai-Q4_K_M.gguf`, lo que sugiere un modelo con cuantización Q4_K_M y un número de parámetros en el entorno de los 4.000 millones, coherente con el nombre del repositorio (`4b`).

El modelo se distribuye como un archivo GGUF acompañado de un system prompt muy extenso que fija la identidad del asistente, sus reglas anti-alucinación y su enfoque en referencias coránicas y sunna auténtica. La model card menciona que está construido sobre la arquitectura Llama 3 y que deriva de un proyecto anterior llamado QuranGuide. El proyecto tiene como objetivo declarado ofrecer asistencia islámica offline en Android para estudiantes y usuarios con conectividad limitada.

La información técnica disponible es escasa: no se detallan el dataset de entrenamiento, el proceso de ajuste fino, los idiomas soportados ni la licencia. La ficha refleja únicamente lo que puede verificarse a partir del repositorio y de la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Llama 3 (según la model card) |
| Parametros totales | Alrededor de 4.000 millones (inferido del nombre del repositorio `4b`; no confirmado en la model card) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | 8192 tokens (según el parámetro `num_ctx` de la model card) |
| Tipos de cuantizacion | Q4_K_M (GGUF); no se indican otras variantes en el repositorio |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | GGUF (`al-rasheed-ai-Q4_K_M.gguf`, 2,7 GB de repositorio) |

## Arquitectura y entrenamiento

La model card indica que el modelo está construido sobre la arquitectura Llama 3, sin especificar la variante exacta ni el número de capas, dimensiones ocultas o cabezas de atención. El artefacto distribuido es un GGUF cuantizado en Q4_K_M, lo que implica que el modelo original se convirtió a formato llama.cpp para ejecución en CPU y GPU de consumo. El tamaño del repositorio (2,7 GB) es consistente con un modelo de aproximadamente 4.000 millones de parámetros cuantizado a 4 bits.

No se proporciona información sobre el número de tokens de entrenamiento, la composición del dataset, si hubo ajuste supervisado, RLHF o DPO, ni sobre innovaciones técnicas como decodificación especulativa o atención lineal. La model card menciona que el modelo evolucionó desde un proyecto previo llamado QuranGuide, pero no detalla el proceso de ajuste ni los datos utilizados. El system prompt incluido en la model card establece reglas de comportamiento (identidad, anti-alucinación, priorización de fuentes islámicas auténticas) que se aplican en tiempo de inferencia, no como parte del entrenamiento.

## Capacidades

- Generación de texto conversacional en el dominio islámico: preguntas sobre el Corán, sunna, prácticas religiosas y doctrina, con instrucciones explícitas de no inventar versículos, hadices ni dictámenes.
- Asistencia general: la model card indica que responde preguntas académicas, científicas, matemáticas, de programación y técnicas, manteniendo una perspectiva islámica solo cuando es relevante.
- Reglas anti-alucinación integradas en el system prompt: el modelo debe reconocer incertidumbre, no fabricar citas ni referencias y recomendar scholars cualificados para dictámenes complejos.
- Identidad fija: el system prompt fuerza la respuesta "Hello! My name is Al-Rasheed-AI, The Islamic Companion." ante preguntas sobre su identidad.
- Capacidad multilingüe: no disponible. La model card está en inglés y no se especifican idiomas soportados, aunque el público objetivo incluye usuarios de Pakistán y del mundo musulmán global.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Modo thinking, visión o audio: no disponible.

## Casos de uso

- Asistencia islámica offline en Android: el modelo está pensado para integrarse en una app de descarga única que funcione sin conexión, orientada a estudiantes de escuela, madrasa y universidad con internet limitada o poco fiable. El formato GGUF Q4_K_M permite ejecución en dispositivos con recursos moderados.
- Consulta de referencias coránicas y sunna: el system prompt instruye al modelo a priorizar referencias auténticas y distinguir citas directas, traducciones e interpretaciones, lo que lo hace adecuado para consultas de estudio donde el usuario necesita saber qué es cita y qué es explicación.
- Apoyo educativo en madrasas: como herramienta de repaso para estudiantes que necesitan explicaciones básicas de conceptos islámicos, con la advertencia explícita de verificar y consultar a scholars cualificados.
- Asistente general con perspectiva islámica: para preguntas académicas, científicas o técnicas donde el usuario quiere una respuesta que respete creencias musulmanas sin forzar referencias religiosas en temas no relacionados.
- Prototipado de aplicaciones de chat con llama.cpp u Ollama: el archivo GGUF se puede cargar directamente en llama.cpp, Ollama o servidores compatibles, lo que facilita integrarlo en demos y apps locales.
- Filtro de primera línea para preguntas religiosas: el modelo puede actuar como primer contacto que responde con cautela y deriva a scholars cuando la consulta requiere un dictamen, reduciendo el riesgo de respuestas erróneas en temas sensibles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo Q4_K_M ocupa aproximadamente 2,7 GB, por lo que se necesita alrededor de 3-4 GB de memoria (RAM o VRAM) para cargar el modelo, más el espacio para la ventana de contexto de 8192 tokens.
- GPU recomendadas: no se especifican. Por tamaño, el modelo cabe en GPU de consumo como RTX 3060 (12 GB), RTX 4060 (8 GB) o RTX 4090 (24 GB) con holgura; también en GPUs de datacenter como A100 o H100, aunque no se aprovecharía su capacidad.
- Cabe en consumer GPU: sí, en cualquier GPU con 4 GB o más de VRAM; también puede ejecutarse en CPU con llama.cpp.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF (por ejemplo, servidores basados en llama.cpp). No se mencionan vLLM ni TGI, que requieren formatos de pesos distintos (safetensors).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones detalladas que permitan una comparativa rigurosa con modelos de la misma categoría. La model card menciona que el modelo está construido sobre Llama 3, por lo que un punto de comparación natural sería la familia Llama 3 de 8B parámetros, pero no se aportan métricas que permitan comparar rendimiento, contexto o calidad. Tampoco se conocen otros modelos especializados en conocimiento islámico en GGUF con los que contrastarlo. Comparativa: no disponible.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan. El system prompt impone una perspectiva islámica y reglas de comportamiento, lo que puede sesgar las respuestas en temas religiosos y en la forma de presentar información.
- Riesgo de alucinación: la model card reconoce explícitamente que "AI can make mistakes" y pide verificar las respuestas. Aunque el system prompt incluye reglas anti-alucinación, no hay garantía de que el modelo las cumpla en todos los casos, especialmente en citas coránicas, hadices y dictámenes.
- Limitaciones de contexto o idioma: la ventana de contexto es de 8192 tokens; no se especifican idiomas soportados, lo que impide confirmar el rendimiento en árabe, urdu u otros idiomas relevantes para el público objetivo.
- Restricciones de licencia: la licencia no está disponible, por lo que no puede confirmarse si se permite el uso comercial. Cualquier uso en producción debería aclararse con el autor.
- Caveats para producción: el modelo se distribuye solo como GGUF cuantizado Q4_K_M, sin pesos originales en safetensors; no hay información sobre el proceso de entrenamiento ni sobre evaluación independiente. La identidad del modelo está fijada por el system prompt, lo que puede interferir con instrucciones del usuario. El proyecto pide explícitamente ayuda para alcanzar 10.000 descargas, lo que sugiere que es un proyecto personal en fase temprana.

## Enlaces

- Hugging Face: https://huggingface.co/alpha-coder-great/Al-Rasheed-Ai_4b_ai_model
- Sitio web del proyecto: mkaramrashid2012-code.github.io/Al-Rasheed-AI/
- Contacto indicado en la model card: mkaramrashid2012@gmail.com
