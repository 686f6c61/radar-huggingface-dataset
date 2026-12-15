# alphawolfdev/Sundance-26B-A4B-it-qat-GGUF

## Resumen

Sundance-26B-A4B-it-qat-GGUF es una cuantización en formato GGUF de un modelo derivado de la familia Gemma 4, afinado por el usuario alphawolfdev para escritura creativa y roleplay con temática de frontera del siglo XIX. El modelo parte de `gemma-4-26B-A4B-it-qat-q4_0-unquantized-uncensored-heretic-v2`, una variante descensurada del checkpoint cuantizado en QAT de Gemma 4 (26B totales, 4B activos, nomenclatura MoE), y añade un ajuste fino con tres colecciones literarias de 4.000 muestras cada una: Timberline (literatura fronteriza del XIX en inglés y español), Penny (Irish Penny Journal) y Nifty (literatura adulta en inglés y español).

El resultado es un modelo orientado a prosa de época, diálogo con voz de personaje y narrativa madura sin rechazos rígidos, con soporte bilingüe inglés-español. Su relevancia radica en cubrir un nicho concreto (ficción histórica y roleplay sin filtros) sobre una arquitectura eficiente de tipo MoE con solo 4B parámetros activos, lo que permite inferencia local en hardware de consumo mediante llama.cpp u otros motores compatibles con GGUF.

La ficha se basa en la información pública del repositorio; el autor no publica resultados de benchmarks ni detalles completos de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Gemma 4, nomenclatura MoE (A4B: ~4B parámetros activos) |
| Parametros totales | 25.233.142.046 (~25,2B) |
| Parametros activos | ~4B (según nomenclatura A4B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (repo etiquetado como qat; cuantizaciones concretas del repo no detalladas en la información disponible) |
| Idiomas soportados | Inglés y español |
| Licencia | no disponible |
| Formato de pesos | GGUF (tamaño del repo: 14,4 GB) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Gemma 4 en su variante 26B-A4B, un transformer con mezcla de expertos (MoE) que activa aproximadamente 4.000 millones de parámetros por token, lo que reduce el coste computacional de inferencia frente a un modelo denso de 26B. El checkpoint base es una versión QAT (quantization-aware training) en q4_0 descensurada ("uncensored-heretic-v2"), lo que implica que el ajuste se realizó sobre pesos ya preparados para cuantización de 4 bits.

Sobre esa base, el autor aplicó un ajuste fino supervisado con tres colecciones de 4.000 muestras cada una (12.000 muestras totales): Timberline, con literatura fronteriza del siglo XIX en inglés y español; Penny, con prosa y folclore del *Irish Penny Journal*; y Nifty, con literatura adulta en ambos idiomas. No se documenta en la información disponible el uso de RLHF, DPO ni detalles sobre el número total de tokens de entrenamiento, la composición exacta del dataset o hiperparámetros del ajuste.

## Capacidades

- Generación de texto narrativo y prosa de época con estilo del siglo XIX.
- Roleplay conversacional con voz de personaje sostenida y diálogo multi-turno.
- Escritura creativa bilingüe inglés-español, con escenas y narración en ambos idiomas.
- Ficción histórica ambientada en la frontera (salones, pueblos fronterizos, ranchos, campamentos mineros).
- Temática adulta y narrativa sin filtros rígidos (modelo etiquetado como NSFW y no apto para todos los públicos).
- Soporte de conversación multi-turno (pipeline "conversational" en los metadatos).
- Compatible con endpoints de inferencia (etiqueta endpoints_compatible).
- No se documentan en la información disponible capacidades de tool calling, agentes, visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Roleplay de mesa y ficción interactiva: el modelo mantiene personajes con voz de época y coherencia estilística en sesiones largas, gracias al ajuste específico sobre literatura del XIX y a los parámetros de muestreo recomendados (temp 1.0, top-p 0.95, min-p 0.05) que reducen la repetición.
- Escritura de relatos del Oeste y ficción histórica: útil para generar borradores de escenas, descripciones de paisajes y diálogos con registro decimonónico en inglés o español.
- Generación de cartas, diarios y documentos de época: el ajuste con el *Irish Penny Journal* y literatura fronteriza favorece registros formales y epistolares del siglo XIX.
- Narrativa bilingüe y localización creativa: permite alternar inglés y español en una misma obra o adaptar escenas entre ambos idiomas.
- Proyectos de ficción para adultos: el modelo está diseñado para tramas maduras y conflicto sin rechazos, adecuado para editoriales o plataformas de contenido para mayores de 18 años.
- Despliegue local en estaciones de trabajo: al ser GGUF y activar solo ~4B parámetros, puede ejecutarse con llama.cpp o Ollama en equipos con GPU de consumo para prototipado de aplicaciones de narrativa interactiva.
- Experimentación en investigación sobre ajuste fino de modelos descensurados: sirve como caso de estudio de cómo un ajuste pequeño (12.000 muestras) sobre un base QAT modifica el estilo y el comportamiento de rechazo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo GGUF ocupa 14,4 GB, por lo que se necesita aproximadamente esa cifra de VRAM (o RAM si se descarga en CPU) para cargar los pesos completos; con cuantizaciones más agresivas el requisito bajaría, aunque no se detallan en la información disponible.
- GPU recomendadas: no hay recomendaciones del autor; por tamaño, encajan GPU de 16-24 GB (RTX 4090, RTX 4080, A5000) para carga completa, y GPU de datacenter (A100, H100) para mayor throughput.
- Cabe en GPU de consumo: sí, en tarjetas de 16 GB o más con cuantización q4; en tarjetas de 8-12 GB requeriría cuantizaciones menores no documentadas o descarga parcial en CPU.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier motor compatible con GGUF; el modelo está etiquetado como endpoints_compatible.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sundance-26B-A4B-it-qat-GGUF | ~25,2B totales / ~4B activos | no disponible | Escritura creativa y roleplay histórico bilingüe | no disponible | GGUF en Hugging Face |
| Gemma 4 26B-A4B-it-qat (base) | ~25,2B totales / ~4B activos | no disponible | Modelo instructivo general de Google | no disponible en esta ficha | Checkpoint base referenciado |
| gemma-4-26B-A4B-it-qat-q4_0-unquantized-uncensored-heretic-v2 | ~25,2B totales / ~4B activos | no disponible | Base descensurada sin ajuste de estilo | no disponible | Hugging Face (autor alphawolfdev) |

No se dispone de datos de rendimiento comparativo (benchmarks) para establecer diferencias cuantitativas entre estas variantes.

## Limitaciones y advertencias

- Contenido para adultos: el modelo se entrenó parcialmente con literatura adulta y está marcado como NSFW y not-for-all-audiences; no es apto para menores ni para entornos sin moderación.
- Riesgo de alucinación: como todo modelo generativo de ficción, puede inventar hechos históricos o detalles inconsistentes; no debe usarse como fuente factual.
- Sesgos: el ajuste con literatura del siglo XIX puede reproducir estereotipos y lenguaje de época (coloniales, raciales o de género) presentes en las fuentes originales.
- Limitaciones de idioma: solo inglés y español; no se garantiza calidad en otros idiomas.
- Longitud de contexto no documentada: se desconoce la ventana efectiva, lo que dificulta planificar sesiones de roleplay muy largas.
- Licencia no disponible: no se puede confirmar si el uso comercial está permitido; debe verificarse antes de producción.
- Modelo descensurado: la ausencia de filtros de seguridad implica que puede generar contenido sensible sin advertencias; requiere moderación propia en despliegues públicos.
- Sin benchmarks publicados: no hay evidencia cuantitativa de calidad frente a alternativas.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: ecosistema de uso aún inexistente, sin validación comunitaria.

## Enlaces

- Repositorio GGUF: https://huggingface.co/alphawolfdev/Sundance-26B-A4B-it-qat-GGUF
- Modelo completo: https://huggingface.co/alphawolfdev/Sundance-26B-A4B-it-qat
- Modelo base: https://huggingface.co/alphawolfdev/gemma-4-26B-A4B-it-qat-q4_0-unquantized-uncensored-heretic-v2
