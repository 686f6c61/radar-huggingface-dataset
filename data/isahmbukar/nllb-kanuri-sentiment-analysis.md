# IsahMBukar/nllb-kanuri-sentiment-analysis

## Resumen

nllb-kanuri-sentiment-analysis es un modelo de clasificación de sentimiento para kanuri central (código ISO `knc`, escritura latina) desarrollado por IsahMBukar. Se construye a partir del encoder de facebook/nllb-200-distilled-600M, al que se añade un pooling de media enmascarado y una cabeza lineal de tres clases (negativo, neutro, positivo). El decoder no se utiliza, por lo que el checkpoint resultante es notablemente compacto: unos 0,8 GB en fp16 y 413,5 millones de parámetros totales.

El modelo aborda un problema de escasez de recursos: el kanuri es una lengua minoritaria del noreste de Nigeria, Níger, Chad y Camerún con muy pocos recursos NLP públicos. Aprovechar un encoder multilingüe ya preentrenado en 200 lenguas permite obtener un clasificador funcional con un corpus relativamente pequeño (unas 10.000 frases cortas extraídas de un léxico de polaridad). Es relevante para investigadores que trabajan en lenguas de bajos recursos y para proyectos de análisis de opinión en contextos humanitarios o de desarrollo.

La calidad es moderada: macro-F1 de 0,6823 y accuracy de 0,6895 sobre un conjunto de test de 979 frases. La licencia CC-BY-NC-4.0 impide el uso comercial. El modelo requiere `trust_remote_code=True` y normalización específica de la entrada.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder (NLLB-200 distilled) con masked mean pooling y cabeza lineal de clasificación |
| Parámetros totales | 413.514.755 (solo encoder + cabeza) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible; entrenamiento con max_length 32 tokens |
| Tipos de cuantización | fp16 (usado en entrenamiento); otras cuantizaciones no documentadas |
| Idiomas soportados | kanuri central (`knc`), inglés (`en`, solo para traducciones del corpus) |
| Licencia | CC-BY-NC-4.0 (no comercial) |
| Formato de pesos | safetensors (con código custom, requiere `trust_remote_code=True`) |

## Arquitectura y entrenamiento

El modelo reutiliza el encoder de NLLB-200 distilled (600M), un transformer encoder-decoder multilingüe de Meta AI. Se descarta el decoder y se aplica masked mean pooling sobre las representaciones del encoder para obtener un vector de frase, seguido de una capa lineal que proyecta a tres logits (negativo, neutro, positivo). El checkpoint final pesa aproximadamente 0,8 GB en fp16.

El entrenamiento parte de un léxico de polaridad kanuri de unas 10.000 frases cortas con etiquetas de polaridad y traducciones al inglés. Se eliminaron filas con caracteres corruptos y frases con etiquetas contradictorias; además, una auditoría con un clasificador inglés validado por validación cruzada marcó 598 etiquetas sospechosas (7,6%) que se descartaron del conjunto de entrenamiento, dejando intactos validación y test. Se usó AdamW (3e-5 para el encoder, 2e-4 para la cabeza), batch size 32, longitud máxima 32, hasta 10 épocas con early stopping sobre macro-F1 de validación, precisión mixta fp16 y matriz de embeddings congelada. No se documenta RLHF ni DPO; es un fine-tuning supervisado de clasificación.

## Capacidades

- Clasificación de sentimiento en tres clases (negativo, neutro, positivo) para texto corto en kanuri central escrito en alfabeto latino.
- Procesamiento de frases de tipo diccionario o léxico, con normalización obligatoria (minúsculas, NFC, sustitución de apóstrofos y del dígito 3 por la vocal `ə`).
- Inferencia por lotes mediante `pipeline` de transformers o carga directa con `AutoModelForSequenceClassification`.
- No soporta generación de texto, tool calling, agentes, visión, audio ni razonamiento multi-paso.
- Capacidad multilingüe limitada: el encoder base es multilingüe, pero la cabeza está entrenada solo para kanuri.
- No dispone de modo thinking ni de etiquetas think.

## Casos de uso

- Análisis de opinión en encuestas comunitarias en kanuri: el modelo puede etiquetar respuestas cortas de encuestados como positivas, neutras o negativas, aprovechando su entrenamiento sobre frases léxicas del mismo dominio.
- Monitorización de comentarios en medios locales o radios comunitarias: para textos breves y normalizados, permite filtrar rápidamente el tono de mensajes en kanuri antes de una revisión humana.
- Investigación lingüística y de recursos de bajos recursos: sirve como línea base reproducible para experimentos de clasificación de sentimiento en kanuri, con métricas y semillas documentadas.
- Etiquetado asistido de corpus: puede pre-anotar frases de léxicos o glosarios para que anotadores humanos revisen y corrijan, reduciendo el coste de creación de datasets.
- Sistemas de alerta temprana en contextos humanitarios: clasificar mensajes cortos de la población en kanuri para detectar quejas o malestar, siempre con supervisión humana y sin uso para decisiones sobre personas.
- Integración en pipelines de análisis de datos multilingües: como componente de clasificación ligero (0,8 GB en fp16) que se ejecuta en CPU o GPU modesta junto a otros modelos de procesamiento de lenguas africanas.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados de forma independiente):

| Métrica | Valor |
|---|---|
| Macro-F1 (test) | 0,6823 |
| Accuracy (test) | 0,6895 |
| Macro-F1 (validación) | 0,7103 |

Conjunto de test: 979 frases del split held-out del léxico de polaridad kanuri (semilla 42). El macro-F1 en test varió entre 0,676 y 0,691 en tres semillas de entrenamiento; con este tamaño de test, diferencias de ~0,03 están dentro del ruido. No se han publicado comparaciones con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,8 GB en fp16 para los pesos; en la práctica, menos de 2 GB contando activaciones para lotes pequeños y longitud 32.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM; funciona en RTX 3050, RTX 4060, T4, e incluso en CPU para lotes pequeños.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna (GTX 1650 o superior) y en CPU.
- Opciones de despliegue: transformers (pipeline o carga directa con `trust_remote_code=True`); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, y el uso de código custom complica su integración en algunos servidores.
- Latencia y throughput: no disponibles en la información proporcionada; por el tamaño del modelo y la longitud máxima de 32 tokens, se espera un throughput alto en GPU y aceptable en CPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| nllb-kanuri-sentiment-analysis | 413,5 M (encoder) | 32 tokens (entrenamiento) | Clasificación de sentimiento kanuri | CC-BY-NC-4.0 | Hugging Face |
| facebook/nllb-200-distilled-600M | 600 M | 1024 tokens (aprox.) | Traducción multilingüe | CC-BY-NC-4.0 | Hugging Face |
| Modelos de sentimiento multilingües genéricos (p. ej. XLM-R base) | ~278 M | 512 tokens | Clasificación multilingüe | MIT / CC-BY-NC según variante | Hugging Face |

La comparación directa con clasificadores multilingües genéricos no está disponible en la información proporcionada; el modelo base NLLB-200 distilled es el referente arquitectónico inmediato, mientras que XLM-R se cita como alternativa típica para lenguas de bajos recursos, sin datos de rendimiento comparables en kanuri.

## Limitaciones y advertencias

- Entrenado sobre frases cortas de tipo diccionario; puede degradarse en frases largas, texto conversacional o publicaciones de redes sociales.
- Las etiquetas provienen de un léxico, no de anotación a nivel de frase en uso real; algunas son subjetivas.
- Rendimiento moderado (macro-F1 ~0,68): no debe usarse para tomar decisiones sobre personas.
- La entrada debe normalizarse exactamente como en el entrenamiento (minúsculas, NFC, sustitución de apóstrofos y del dígito 3 por `ə`); el tokenizer distingue mayúsculas.
- El widget de inferencia alojado en Hugging Face no ejecuta modelos con código custom; hay que usar los fragmentos de código localmente.
- Licencia CC-BY-NC-4.0: prohíbe el uso comercial; además, deben revisarse los términos del léxico antes de reutilizar los datos.
- Riesgo de sesgo y alucinación: al ser un clasificador, no genera texto, pero puede asignar etiquetas erróneas en dominios no representados; se recomienda validación humana en producción.
- Solo cubre kanuri central en escritura latina; no cubre otras variedades ni la escritura árabe.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/IsahMBukar/nllb-kanuri-sentiment-analysis
- Modelo base: https://huggingface.co/facebook/nllb-200-distilled-600M
