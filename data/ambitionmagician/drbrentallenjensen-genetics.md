# ambitionmagician/drbrentallenjensen-genetics

## Resumen
`ambitionmagician/drbrentallenjensen-genetics` es un modelo especializado en genética publicado por el investigador independiente Dr. Brent Allen Jensen (Radical Blueprinting Research). Se trata de un fine-tuning de HuggingFaceTB/SmolLM3-3B con un adaptador de especialidad fusionado y cuantizado a GGUF Q4_K_M (aproximadamente 1,9 GB). Su objetivo es ofrecer respuestas claras y focalizadas sobre genes, herencia y variación genética en hardware convencional, sin conexión a la nube ni cuentas de usuario.

El modelo se presenta explícitamente como una demo gratuita de un kit comercial mayor ("Pro kit") que combina un especialista más grande con una biblioteca de referencia y ejemplos resueltos. Está orientado a estudiantes y profesionales que necesiten un compañero de estudio offline para resolver problemas de herencia, interpretar informes de ADN o repasar biología molecular.

Su relevancia es limitada pero concreta: demuestra el patrón de especialización mediante fine-tuning sobre un modelo base pequeño (3B) y cuantización GGUF para despliegue local. El autor reporta una mejora de +0,7057 en F1 medio de conjuntos de tokens sobre el modelo base en su examen de genética retenido, aunque advierte que esa métrica proviene de ejercicios plantillados en distribución y no constituye garantía de rendimiento en campo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de SmolLM3-3B, no se detalla en la información disponible) |
| Parametros totales | 3B (heredados del modelo base SmolLM3-3B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q4_K_M (aproximadamente 1,9 GB) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento
El modelo parte de HuggingFaceTB/SmolLM3-3B como base y añade un adaptador de especialidad en genética que se fusiona en los pesos antes de cuantizar a GGUF Q4_K_M. No se especifican en la información disponible detalles sobre el dataset de entrenamiento, el número de tokens utilizados, la composición de los datos ni si se aplicaron técnicas de RLHF, DPO o similares.

La única métrica de entrenamiento reportada por el autor es un "recibo de examen sellado" con un delta de +0,7057 en F1 medio de conjuntos de tokens sobre el modelo base en un examen de genética retenido. El autor matiza que se trata de ejercicios plantillados en distribución y que una puntuación de entrenamiento no garantiza el rendimiento en uso real.

## Capacidades
- Generación de texto en inglés centrada en genética: genes, herencia, variación genética y biología molecular.
- Resolución guiada de problemas de herencia (cruces, probabilidades, pedigríes).
- Explicación de conceptos con distintos niveles de detalle ("explicar de forma sencilla").
- Comparación de opciones o conceptos (por ejemplo, dos mecanismos de herencia).
- Recorrido de ejemplos resueltos paso a paso.
- Generación de preguntas tipo cuestionario para repaso de exámenes.
- Ayuda para redactar preguntas dirigidas a un experto real.
- Ejecución completamente offline en hardware convencional.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: limitadas al inglés según la model card.
- Capacidades especiales (modo thinking, visión, audio): no disponibles en la información proporcionada.

## Casos de uso
- Estudio de genética para exámenes: el modelo actúa como compañero de repaso generando cuestionarios y explicaciones paso a paso, adecuado porque está afinado específicamente en el dominio y funciona sin conexión.
- Resolución de problemas de herencia: permite plantear cruces y probabilidades y obtener un recorrido guiado del razonamiento, útil en entornos de estudio o aula sin acceso a internet.
- Interpretación divulgativa de informes de ADN: ayuda a entender terminología y conceptos de un informe genético en lenguaje claro, siempre como apoyo y no como diagnóstico.
- Repaso de biología molecular en campo o en vuelo: al ejecutarse en local con Ollama o llama.cpp, funciona en portátiles sin conectividad, escenario habitual en trabajo de campo o viajes.
- Generación de preguntas para expertos: el modelo puede ayudar a preparar preguntas concretas antes de una consulta con un genetista o docente, aprovechando su enfoque en el dominio.
- Prototipado de asistentes especializados offline: sirve como ejemplo reproducible de fine-tuning de un modelo de 3B con adaptador fusionado y cuantización GGUF para despliegues locales en entornos con requisitos de privacidad.
- Docencia y tutoría en asignaturas introductorias: útil para comparar conceptos (por ejemplo, herencia autosómica frente a ligada al sexo) y generar material de práctica para estudiantes.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks estandarizados (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El único dato reportado por el autor es la mejora interna en su examen de genética retenido:

| Metrica | Resultado |
|---|---|
| Delta F1 medio de conjuntos de tokens sobre SmolLM3-3B (examen de genética retenido, ejercicios plantillados) | +0,7057 |

El autor advierte que esta cifra corresponde a ejercicios en distribución y no constituye una garantía de rendimiento en uso real.

## Requisitos de hardware
- VRAM estimada para inferencia: aproximadamente 2-3 GB en cuantización GGUF Q4_K_M (archivo de unos 1,9 GB más overhead de contexto y runtime).
- GPU recomendadas: no se especifican en la información disponible; por tamaño, cualquier GPU con 4 GB o más de VRAM debería ser suficiente.
- Cabe en GPU de consumo: sí, previsiblemente en tarjetas con 4 GB o más de VRAM (por ejemplo, GTX 1650, RTX 3050, RTX 4060 y superiores), aunque no se confirma en la documentación.
- Opciones de despliegue: Ollama (`ollama run ambitionmagician/drbrentallenjensen-genetics`) y cualquier runner compatible con llama.cpp mediante el archivo GGUF.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ambitionmagician/drbrentallenjensen-genetics | 3B | no disponible | Delta +0,7057 F1 en examen de genética propio | Apache-2.0 | GGUF en HF y Ollama |
| HuggingFaceTB/SmolLM3-3B (modelo base) | 3B | no disponible | Referencia base del delta anterior | Apache-2.0 | HF |
| Otros especialistas de genética de tamano similar | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre modelos comparables adicionales en la misma categoría (especialistas de genética de 3B) en la documentación proporcionada.

## Limitaciones y advertencias
- El propio autor advierte que es un modelo pequeño y que "puede ser fluido y estar equivocado": riesgo elevado de alucinación en contenido técnico.
- No debe usarse como sustituto del juicio de un profesional licenciado, de normativa vigente ni de procedimientos de laboratorio o clínicos.
- La métrica de rendimiento reportada proviene de ejercicios plantillados en distribución; no hay evidencia de generalización a preguntas abiertas o casos reales.
- Idioma limitado al inglés; no se garantiza calidad en castellano ni en otros idiomas.
- Longitud de contexto no documentada, lo que dificulta planificar usos con documentos largos.
- Es una demo gratuita; el autor comercializa un "Pro kit" aparte, lo que implica que esta versión puede tener capacidades recortadas respecto a la oferta de pago.
- Aunque la licencia es Apache-2.0 (permite uso comercial), la naturaleza de demo y las advertencias del autor desaconsejan su uso en producción sin validación adicional.
- Cero descargas y cero likes en el momento de la consulta: no hay evidencia comunitaria de uso ni validación independiente.

## Enlaces
- Hugging Face: https://huggingface.co/ambitionmagician/drbrentallenjensen-genetics
- Ollama: https://ollama.com/ambitionmagician/drbrentallenjensen-genetics
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM3-3B
