# kakanien/hofmodell

## Resumen

El Hofmodell es un ajuste fino LoRA sobre Qwen/Qwen3-14B publicado por el usuario kakanien dentro del proyecto satírico Kakanien. Su propósito no es resolver tareas técnicas nuevas, sino reescribir cualquier entrada contemporánea en el tono y la ortografía de la administración imperial austrohúngara de 1913 (la llamada "kakanische" burocracia), respondiendo en un registro administrativo arcaico que imita el estilo de la Real e Imperial Cancillería de la Corte (k. k. Hofkanzlei).

El modelo se presenta explícitamente como una sátira lingüística y un experimento de estilo, no como un asistente factual. Recibe una pregunta actual y devuelve una "Erledigung" (resolución administrativa) con abreviaturas, aforismos burocráticos, ortografía anterior a la reforma de 1902 (daß, muß, Telephon, Perzent, Jänner, Feber) y, ocasionalmente, una actitud de clase propia de la época.

Es relevante por su enfoque poco habitual: documenta un pipeline completo de relectura de texto en fraktur mediante triple OCR con Tesseract y verificación manual, y combina ese corpus histórico con pares de ajuste generados por un LLM mayor y filtrados manualmente. La licencia apache-2.0 y el hecho de ser un adaptador LoRA sobre Qwen3-14B facilitan su reproducción técnica, aunque su utilidad práctica fuera de la sátira es muy limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (ajuste LoRA sobre Qwen/Qwen3-14B) |
| Parametros totales | 14B (modelo base); parametros del adaptador LoRA no disponibles |
| Parametros activos | no disponible (no MoE) |
| Longitud de contexto | no disponible (heredada del modelo base Qwen3-14B) |
| Tipos de cuantizacion | GGUF Q4_K_M (referenciado en la model card via `kakanien/hofmodell-GGUF:Q4_K_M`); otras cuantizaciones no disponibles |
| Idiomas soportados | de (alemán; ortografía de 1902 y textos en fraktur de 1905-1913) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (via transformers); GGUF disponible en repo separado; adaptador LoRA en carpeta `adapter/` |

## Arquitectura y entrenamiento

El modelo es un ajuste fino LoRA de Qwen3-14B en varios estadios, entrenado según la model card sobre hardware de NVIDIA. La primera etapa se centró en tono y ortografía: el corpus se construyó releyendo de forma manual textos oficiales de 1905-1913, en concreto el *Amtsblatt und Kundmachungen* de la *Wiener Zeitung* (1913) y el *Österreichisches Staatswörterbuch* de Mischler y Ulbrich (2ª ed., Viena, Hölder, 1905-1909). Los escaneos proceden de ANNO e Internet Archive y se procesaron con triple lectura OCR (Tesseract con frak2021 y Fraktur, más una segunda pasada de dos escaneos de la misma página cuando fue posible); solo se incorporaron al entrenamiento aquellas frases donde las lecturas coincidían o estaban confirmadas a mano. La ortografía se validó contra el *Wörterverzeichnis* de las *Regeln für die deutsche Rechtschreibung* de 1902.

La segunda etapa se centró en el comportamiento: se entrenó con pares de entrada contemporánea y su "Erledigung" kakanische. Según la model card, la mayoría de las salidas fueron redactadas por un LLM mayor y filtradas estrictamente, mientras que un subconjunto (incluidas todas las respuestas a preguntas trampa y emergencias) se redactó manualmente. La model card menciona un sistema prompt inyectado en la plantilla de chat. La evaluación propuesta incluye 50 entradas contemporáneas en siete categorías y 16 preguntas trampa nunca vistas en entrenamiento; los números concretos de ese examen aparecen como campos sin rellenar ("FÜLLEN") en la model card, por lo que no se han publicado resultados definitivos.

## Capacidades

- Generación de texto en alemán con registro administrativo arcaico (estilo k. k. Kanzlei).
- Orthografía histórica de 1902: daß, muß, Telephon, Perzent, Jänner, Feber, entre otros.
- Reformulación satírica de peticiones, quejas, solicitudes y consultas contemporáneas.
- Reconocimiento implícito de preguntas trampa y situaciones de emergencia (la model card indica que en emergencias abandona la pose burocrática y facilita números de emergencia reales).
- Indicación explícita de que las referencias legales (números de expediente, artículos, plazos, tasas) son inventadas y no tienen validez.
- Compatibilidad con endpoints estándar (tag `endpoints_compatible`).
- Soporte de tool calling / function calling: no documentado.
- Capacidad de agentes y razonamiento multi-paso: no documentada.
- Capacidades multilingües fuera del alemán: no documentadas (el tag de idioma es únicamente `de`).
- Visión, audio, modo de razonamiento visible: no documentados; la plantilla de chat acepta `enable_thinking=False`, pero no se describe un modo "thinking" propio.
- Capacidad de generación de código, matemáticas o visión: no documentadas y probablemente degradadas por el ajuste de estilo.

## Casos de uso

- Creación de contenido satírico o humor burocrático: el modelo produce resoluciones administrativas arcaicas a partir de solicitudes actuales, útil para piezas periodísticas, blogs o proyectos de ficción ambientados en la Austria imperial.
- Prototipado de personajes históricos en videojuegos o narrativa interactiva: puede dotar a un NPC de una voz burocrática de 1913 de forma coherente, aunque con la advertencia de que puede reproducir prejuicios de época.
- Experimentación en estilometría y NLP histórico: sirve como caso de estudio para evaluar cómo un modelo moderno puede adaptarse a ortografía pre-reforma y registro administrativo austrohúngaro.
- Demo de fine-tuning LoRA sobre Qwen3-14B: su pipeline de datos (OCR fraktur, filtrado, validación ortográfica) es reutilizable como referencia metodológica en proyectos de humanidades digitales.
- Análisis de sesgos históricos: el propio modelo documenta que puede reproducir actitudes de clase de 1905-1913; por ello funciona como objeto de análisis en estudios de sesgos lingüísticos, más que como herramienta desplegable.
- Ejercicio de estilo en talleres de escritura creativa: los usuarios envían preguntas actuales y obtienen respuestas que imitan actas oficiales, útil como disparador creativo.
- Advertencia importante: no debe usarse para consultas legales, sanitarias, financieras ni para obtener información factual sobre administraciones reales; la model card lo desaconseja explícitamente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card incluye una tabla de examen con las columnas "Grundmodell mit Vorspann" (modelo base con preámbulo) y "Hofmodell" y las filas "Wörter je Erledigung (Median)", "Formen vor 1902 je 1.000 Wörter" y "Hausstil (daß, Telephon, Perzent …) in Perzent der Fälle", pero los valores aparecen sustituidos por marcadores `<!-- FÜLLEN -->`. No hay datos de MMLU, HumanEval, GSM8K ni de benchmarks estándar.

## Requisitos de hardware

- VRAM para el modelo base Qwen3-14B: aproximadamente 28-30 GB en bf16/fp16, unos 14-16 GB en 8 bits y unos 8-10 GB en cuantización 4 bits (Q4_K_M).
- El adaptador LoRA por sí solo añade un sobrecoste de VRAM mínimo (decenas de MB), pero la inferencia requiere cargar el modelo base completo.
- GPU recomendadas para bf16: A100 40 GB, H100 80 GB, o dos RTX 4090 de 24 GB con tensor parallelism.
- GPU de consumidor: es viable en una sola RTX 4090 (24 GB) en 8 bits; en 4 bits cabe en tarjetas de 12-16 GB como RTX 4080, 4070 Ti Super o similares.
- Opciones de despliegue: `transformers` (script de ejemplo en la model card), `Ollama` o `LM Studio` mediante `hf.co/kakanien/hofmodell-GGUF:Q4_K_M`, y cualquier runtime compatible con GGUF. vLLM y TGI son compatibles en la medida en que soporten el modelo base Qwen3-14B y la arquitectura LoRA servida vía el tokenizador/PEFT, aunque no hay documentación específica para este modelo.
- Latencia y throughput: no disponibles; no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kakanien/hofmodell | 14B (base Qwen3-14B) + LoRA | no disponible | Satira burocratica alemana de 1913 | apache-2.0 | Hugging Face, GGUF via Ollama |
| Qwen/Qwen3-14B (modelo base) | 14B | no disponible en esta ficha | LLM generalista multilingüe | apache-2.0 | Hugging Face, amplia integración |
| Modelos de estilo histórico alemán (Fraktur / 1902) | no disponible | no disponible | no disponible | no disponible | no disponible |

No se conocen otros modelos directamente comparables en la categoría de "satira burocratica austrohungara". La alternativa más cercana para el mismo tamaño es el propio Qwen3-14B sin ajustar, con mayor cobertura idiomática y capacidad factual pero sin el estilo histórico; cualquier comparación con otros modelos de ajuste estilístico en alemán antiguo requeriría datos no disponibles.

## Limitaciones y advertencias

- Sesgos conocidos: la model card advierte que el modelo aprendió el tono de textos de 1905-1913 y puede reproducir "Standesdünkel, Bevormundung, das Herabsehen auf Völker und Stände" (prejuicios de clase, tutela y desprecio hacia pueblos y estamentos). Esos sesgos son parte de la sátira, no una postura del autor.
- Alucinación: por diseño, los números de expediente, artículos de ley, plazos y tasas que menciona son inventados; ninguna de esas referencias tiene validez legal.
- Nombres reales: puede mencionar lugares, cargos y personas reales atribuyéndoles declaraciones que no hicieron.
- Limitaciones de alcance: no está capacitado para derecho, medicina, finanzas u otros consejos profesionales; la model card lo excluye explícitamente. Solo responde en alemán (tag `de`).
- Restricciones de licencia: apache-2.0 permite uso comercial del adaptador y del modelo resultante, pero conviene verificar las condiciones del modelo base Qwen3-14B por si fueran distintas en el despliegue final.
- Caveats de producción: es un proyecto satírico con documentación incompleta (varios campos "FÜLLEN" sin rellenar, versión indicada como v0.1 sin publicar, sin tabla de resultados definitiva). No es apto para sistemas de atención al usuario reales sin salvaguardas adicionales. El uso de la plantilla de chat requiere verificar que el system prompt esté correctamente inyectado.
- Idiomas: solo alemán; no se garantiza rendimiento en otros idiomas ni en alemán contemporáneo fuera del registro kakanische.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/kakanien/hofmodell
- Repositorio GGUF (referenciado en la model card): https://huggingface.co/kakanien/hofmodell-GGUF
- Proyecto Kakanien: https://kakanien.net
- Modelo base: https://huggingface.co/Qwen/Qwen3-14B
- Organización Qwen: https://huggingface.co/Qwen
- Dataset planificado (pendiente de publicación): `kakanien/staatswoerterbuch` (no disponible todavía)
- Fuentes citadas en la model card: *Wiener Zeitung* (Amtsblatt und Kundmachungen, 1913) en ANNO e Internet Archive; *Österreichisches Staatswörterbuch*, Mischler y Ulbrich, 2ª ed., Viena, Hölder, 1905-1909.
