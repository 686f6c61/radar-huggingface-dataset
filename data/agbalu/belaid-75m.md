# agbalu/Belaid-75M

## Resumen

Belaid-75M es un modelo de clasificación de tokens (token-classification) de 75,1 millones de parámetros desarrollado por el usuario agbalu, especializado en la restauración de puntuación y uso de mayúsculas (truecasing) a nivel de discurso en lengua cabilia (taqbaylit, código `kab`, escritura latina). El modelo parte del backbone agbalu/Masinissa-73M y se ha afinado para procesar texto cabilio sin puntuar ni capitalizar —típicamente la salida bruta de un sistema de reconocimiento automático del habla, subtítulos sin normalizar o transcripciones OCR— y predecir simultáneamente, para cada palabra, qué signo de puntuación la sigue y qué capitalización ortográfica requiere.

La relevancia del modelo reside en su enfoque a nivel de discurso continuo: frente a modelos de nivel de frase que procesan enunciados aislados, Belaid-75M opera sobre una ventana de contexto de 1.024 subtokens, lo que le permite identificar fronteras de cláusula, terminaciones de oración, preguntas, dos puntos, acrónimos y capitalización de clíticos con guion a lo largo de pasajes extensos de varias oraciones. Es un modelo de nicho para una lengua de bajos recursos, con licencia Apache 2.0 y un tamaño reducido que facilita su despliegue en entornos con recursos limitados.

El modelo no modifica la ortografía subyacente de las palabras: actúa como una etapa de posprocesamiento no destructiva sobre transcripciones ASR y texto sin puntuar. Con 137 descargas y sin likes en el momento de la consulta, se trata de un modelo reciente (creado en noviembre de 2026) orientado a un caso de uso muy específico dentro del ecosistema de lenguas amaziges.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (token-classification), backbone Masinissa-73M: 20 capas, hidden 512 |
| Parametros totales | 75.147.533 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1.024 subtokens |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Cabilio (taqbaylit, `kab`, escritura latina) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Pipeline | token-classification |
| Modelo base | agbalu/Masinissa-73M |
| Tamano del repo | 0,3 GB |
| Etiquetas de salida | NONE, COMMA, PERIOD, QUESTION, COLON; LOWER, UPPER_INIT, ALL_CAPS |

## Arquitectura y entrenamiento

Belaid-75M es un modelo transformer encoder de 20 capas y dimensión oculta 512, construido sobre el backbone Masinissa-73M (73M de parámetros) y afinado hasta los 75,1M de parámetros totales. La tarea es de clasificación de tokens con dos cabezas lógicas: una para el signo de puntuación que sigue a cada palabra (cinco clases: `NONE`, `COMMA`, `PERIOD`, `QUESTION`, `COLON`) y otra para la capitalización ortográfica exacta (`LOWER`, `UPPER_INIT`, `ALL_CAPS`). El modelo procesa ventanas de 1.024 subtokens, lo que le permite modelar discurso continuo de varias oraciones en lugar de enunciados aislados.

La información disponible no detalla el volumen de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO; estos datos figuran como no disponibles. La evaluación se realizó sobre un split diagnóstico retenido de discurso continuo multi-oración con 128 ventanas de contexto y 18.621 palabras, cubriendo 16 géneros diversos de cabilio (tesis, literatura, noticias, ensayos y habla transcrita). La innovación principal es el enfoque a nivel de discurso: el modelo restaura puntuación interna y terminal sin alterar la ortografía de las palabras, funcionando como una etapa de posprocesamiento no destructiva.

## Capacidades

- Restauración de puntuación a nivel de discurso: predice puntos internos y terminales, comas, dos puntos y signos de interrogación tras cada palabra.
- Truecasing exacto: distingue minúsculas, mayúscula inicial y todo en mayúsculas (`ALL_CAPS`) para acrónimos y nombres propios.
- Procesamiento de discurso continuo multi-oración en ventanas de 1.024 subtokens, identificando fronteras de cláusula y terminaciones de oración.
- Posprocesamiento de ASR: convierte transcripciones brutas sin puntuar en texto legible y capitalizado.
- Restauración de acrónimos con alta precisión (0,971), preservando sustantivos comunes en minúscula.
- Capitalización de clíticos con guion.
- No modifica la ortografía subyacente de las palabras: la restauración es no destructiva.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: limitadas al cabilio; no apto para otras variantes del tamazight.
- Modo thinking, visión o audio: no disponible.

## Casos de uso

- Posprocesamiento de reconocimiento automático del habla: el modelo recibe la salida bruta de un ASR en cabilio (texto sin puntuar ni capitalizar) y devuelve una transcripción con comas de cláusula, puntos, interrogaciones y mayúsculas correctas, lista para lectura humana. Su ventana de 1.024 subtokens permite procesar pasajes completos sin fragmentar el discurso.
- Subtitulado y captioning: para flujos de subtítulos en cabilio, el modelo inserta comas de cláusula, signos de interrogación y terminadores de oración a lo largo de un pasaje continuo, mejorando la legibilidad de los subtítulos generados automáticamente.
- Texto de archivo y OCR: sobre prosa sin capitalizar o salida de OCR, restaura mayúsculas iniciales, nombres propios, acrónimos (como MCB, HCA, FFS, RCD) y marcas sintácticas en la ortografía latina canónica del cabilio.
- Normalización de corpus para investigación lingüística: convierte transcripciones de habla y textos sin normalizar en corpus puntuados y capitalizados de forma consistente, facilitando su uso en estudios de discurso y en el entrenamiento de otros modelos.
- Preparación de datos para modelos de lenguaje en cabilio: al restaurar puntuación y mayúsculas en grandes volúmenes de texto sin normalizar, el modelo mejora la calidad de los corpus de preentrenamiento o ajuste fino para lenguas de bajos recursos.
- Enriquecimiento de documentación institucional: para tesis, noticias y ensayos en cabilio que llegan sin puntuar o sin capitalizar, el modelo aplica la puntuación interna y terminal y las mayúsculas de acrónimos con precisión alta, reduciendo la revisión manual.
- Cadena de posprocesamiento en pipelines de accesibilidad: integrado tras un ASR en aplicaciones de transcripción en vivo para hablantes de cabilio, donde la ventana de 1.024 subtokens permite mantener coherencia de puntuación entre oraciones consecutivas.

## Benchmarks y rendimiento

Resultados declarados por el autor en el split diagnóstico retenido de discurso continuo (128 ventanas, 18.621 palabras), comparados con una línea base basada en reglas que capitaliza la primera palabra del fragmento y añade un punto final:

| Metrica | Baseline de reglas | Belaid-75M |
|---|---|---|
| Exact word casing accuracy | 0,000 | 0,940 |
| Sentence-final mark accuracy | 0,925 | 0,961 |
| Period F1 (interno y terminal) | 0,000 | 0,630 |
| Comma F1 | 0,000 | 0,623 |
| Colon F1 | 0,000 | 0,600 |
| Question F1 | 0,000 | 0,526 |
| Acronym / all-caps F1 | 0,000 | 0,755 (precisión 0,971) |
| False insertions / 1.000 palabras | 0,0 | 29,9 |

Rendimiento por clase:

| Etiqueta | Soporte | Predichas | Precisión | Recall | F1 |
|---|---|---|---|---|---|
| `NONE` | 15.343 | 15.515 | 0,953 | 0,964 | 0,958 |
| `COMMA` | 1.617 | 1.632 | 0,620 | 0,626 | 0,623 |
| `PERIOD` | 1.033 | 1.035 | 0,629 | 0,630 | 0,630 |
| `COLON` | 178 | 172 | 0,610 | 0,590 | 0,600 |
| `QUESTION` | 91 | 80 | 0,563 | 0,495 | 0,526 |

Comparación con Belaid-31M (modelo del mismo autor para enunciados cortos):

| | Belaid-31M | Belaid-75M |
|---|---|---|
| Backbone | Masinissa-31M, 12 capas, hidden 384 | Masinissa-73M, 20 capas, hidden 512 |
| Contexto | 128 subtokens, un enunciado | 1.024 subtokens, discurso continuo |
| Period F1 | 0,977 sobre 5.160 oraciones | 0,630 sobre puntos internos y terminales en prosa corrida |
| Significado de "exacto" | 86,3% de oraciones completamente correctas | 94,0% de palabras capitalizadas correctamente |
| Preguntas | 0,898 F1 sobre 861 preguntas | 0,526 F1 dentro de discurso continuo |
| `ALL_CAPS` | limitado a dos clases de capitalización | 0,755 F1, 0,971 precisión |
| Marcas sobre palabras que la referencia deja sin puntuar | — | 29,9 por 1.000 palabras |

## Requisitos de hardware

- VRAM estimada para inferencia: con 75,1M de parámetros en precisión completa (fp32) se requieren aproximadamente 0,3 GB solo para los pesos; en fp16/bf16, unos 0,15 GB. El repo ocupa 0,3 GB.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM libre es suficiente; el modelo cabe holgadamente en tarjetas de consumo como RTX 3060, RTX 4060, RTX 4090, así como en A100 y H100 (ampliamente sobredimensionadas para este tamaño).
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna e incluso en CPU para cargas moderadas.
- Opciones de despliegue: transformers (librería nativa, con `custom_code`), y previsiblemente exportación a ONNX o conversión a GGUF para llama.cpp/Ollama si se generan los artefactos; vLLM y TGI no están confirmados para este modelo.
- Latencia y throughput estimados: no disponibles en la información proporcionada; por el tamaño (75M) se espera una latencia baja en GPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Belaid-75M | 75,1M | 1.024 subtokens | Puntuación y truecasing en discurso continuo (cabilio) | Apache 2.0 | Hugging Face |
| Belaid-31M | ~31M (backbone Masinissa-31M, 12 capas) | 128 subtokens | Puntuación y truecasing en enunciados aislados (cabilio) | no disponible | Hugging Face |
| Masinissa-73M | ~73M | no disponible | Modelo base (backbone) | no disponible | Hugging Face |

No se dispone de información sobre otros modelos comparables de restauración de puntuación para cabilio u otras lenguas amaziges en la documentación proporcionada.

## Limitaciones y advertencias

- Solo apto para cabilio: no debe usarse con otras lenguas ni con variantes del tamazight como tashelhit, tarifit o shawiya, que tienen marcadores léxicos y sintácticos distintos.
- No apto para sistemas de toma de decisiones que afecten a personas.
- Riesgo de inserción de puntuación falsa: 29,9 marcas por cada 1.000 palabras sobre palabras que la referencia deja sin puntuar, lo que puede introducir puntuación no deseada en el texto.
- Rendimiento moderado en signos de interrogación (F1 0,526) y en dos puntos (F1 0,600), con menor recall que precisión en interrogaciones (0,495 frente a 0,563); revisar estos casos en producción.
- Riesgo de alucinación: como clasificador de tokens, no genera texto libre, pero puede asignar etiquetas incorrectas de puntuación o capitalización en contextos ambiguos.
- Los resultados de benchmarks son declarados por el autor y no están verificados de forma independiente (campo `verified: false` en el model-index).
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base Masinissa-73M, cuya licencia no se detalla en la información disponible.
- El modelo requiere `custom_code` en transformers, lo que implica cargar código personalizado del repositorio; auditar dicho código antes de desplegarlo en producción.
- No modifica la ortografía de las palabras, por lo que no corrige errores léxicos del ASR u OCR subyacentes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/agbalu/Belaid-75M
- Modelo base Masinissa-73M: https://huggingface.co/agbalu/Masinissa-73M
- Modelo comparable Belaid-31M: https://huggingface.co/agbalu/Belaid-31M
