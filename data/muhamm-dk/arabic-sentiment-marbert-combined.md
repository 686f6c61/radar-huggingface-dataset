# Muhamm-dk/arabic-sentiment-marbert-combined

## Resumen

`Muhamm-dk/arabic-sentiment-marbert-combined` es un modelo de clasificación de sentimiento binario para árabe, obtenido mediante ajuste fino completo de UBC-NLP/MARBERT. Lo desarrolla el usuario Muhamm-dk y resuelve la tarea de asignar polaridad (negativa o positiva) a textos en árabe estándar moderno (MSA) y en dialectos, cubriendo tanto reseñas como tuits. Su relevancia radica en que unifica en un único checkpoint cuatro corpus de dominios y registros distintos (HARD, LABR, ASTD y AJGT), con un total de 31.674 filas de entrenamiento y un protocolo de limpieza explícito de duplicados y etiquetas conflictivas.

Arquitectónicamente es un transformer encoder BERT con 162.842.882 parámetros, cabecera de clasificación de dos clases y una longitud máxima de 256 tokens. El modelo se publica en safetensors, ocupa 0,7 GB en el repositorio y solo soporta árabe. La licencia figura como "other", sin que los conjuntos de datos de origen declaren licencia, por lo que el autor restringe explícitamente el uso a investigación.

El interés práctico está en su rendimiento medido con intervalos bootstrap: macro-F1 de 0,933 en AJGT, 0,869 en ASTD, 0,908 en HARD y 0,864 en LABR. Frente a modelos MARBERT entrenados con un solo dataset, no hay diferencias detectables en AJGT, ASTD y HARD, y pierde 1,6 puntos en LABR, lo que lo convierte en una opción razonable cuando se necesita un solo clasificador para varios dominios árabes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder tipo BERT (MARBERT), con cabecera de clasificación de secuencias |
| Parametros totales | 162.842.882 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 256 tokens (truncado por encima) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se documentan variantes GGUF/ONNX) |
| Idiomas soportados | Árabe (MSA y dialectos: egipcio y jordano en entrenamiento) |
| Licencia | other (uso restringido a investigación según la model card) |
| Formato de pesos | safetensors |
| Etiquetas | `negative` (0), `positive` (1); sin clase neutra |
| Modelo base | UBC-NLP/MARBERT |
| Tamaño del repositorio | 0,7 GB |
| Pipeline | text-classification |

## Arquitectura y entrenamiento

El modelo parte de MARBERT, un encoder transformer de tipo BERT preentrenado específicamente para árabe, y se ajusta de forma completa (full fine-tuning) para clasificación binaria. El entrenamiento usa AdamW con learning rate 2e-5, weight decay 0,01, scheduler lineal con 10 % de warmup, batch size 32, 3 épocas, autocast en bf16, longitud máxima de 256 tokens y semilla 0. Se conserva la época con mejor macro-F1 de validación (época 2, 0,8984).

Los datos de entrenamiento suman 31.674 filas: reseñas de hoteles HARD (submuestra de 20.000 filas, con la frase inicial de puntuación de Booking.com eliminada por coincidencia exacta), reseñas de libros LABR (8.301), tuits egipcios ASTD (1.935, solo negativos y positivos) y tuits jordanos AJGT (1.438). Las valoraciones de 1 y 2 estrellas se mapean a negativo y las de 4 y 5 a positivo; antes del split se eliminan duplicados y textos con etiquetas en conflicto. No se documenta RLHF ni DPO, al tratarse de una tarea de clasificación supervisada.

## Capacidades

- Clasificación de sentimiento binario (negativo/positivo) de texto en árabe.
- Cobertura de árabe estándar moderno y de dialectos egipcio y jordano, según los corpus de entrenamiento.
- Funciona sobre reseñas (hoteles, libros) y tuits, con dominio mixto en un único checkpoint.
- Devuelve una puntuación de confianza basada en la mayor de las dos probabilidades softmax.
- No soporta tool calling ni function calling.
- No implementa razonamiento multi-paso ni modo agente.
- No tiene capacidades de visión, audio ni generación de texto libre.
- No dispone de modo "thinking" ni etiquetas think.
- Multilingüismo limitado exclusivamente al árabe; no se ha evaluado texto mixto con inglés o emojis.

## Casos de uso

- Monitorización de reputación en reseñas de hoteles: clasificar automáticamente reseñas en árabe de plataformas de viajes para agregar la polaridad por establecimiento; el modelo se entrenó con HARD, por lo que el dominio es directamente afín.
- Análisis de opinión en redes sociales: procesar tuits en árabe egipcio y jordano para medir sentimiento de campañas o eventos; ASTD y AJGT cubren estos registros y dialectos.
- Moderación de comentarios y foros: etiquetar comentarios negativos para priorizar revisión humana, usando la puntuación de confianza solo para ordenar candidatos, no como probabilidad calibrada.
- Investigación en procesamiento de lengua árabe: servir como línea base reproducible para comparar clasificadores de sentimiento en MSA y dialectos, dado el protocolo documentado y los intervalos bootstrap publicados.
- Análisis de reseñas de productos editoriales: aplicar el modelo a reseñas de libros en árabe (dominio LABR) para estudios de recepción o cuadros de mando editoriales.
- Enriquecimiento de datasets: etiquetar grandes volúmenes de texto árabe no anotado para preentrenar o filtrar corpus posteriores, aceptando el truncado a 256 tokens.
- Extracción de señal en encuestas abiertas: convertir respuestas de texto libre en árabe en una variable binaria de sentimiento para análisis estadístico, con revisión de los casos de confianza baja.

## Benchmarks y rendimiento

Resultados publicados por el autor (macro-F1 sobre splits de test reservados, una semilla, intervalo bootstrap del 95 %):

| Dataset | Filas de test | Macro-F1 | Intervalo 95 % |
|---|---|---|---|
| AJGT | 180 | 0,933 | [0,898, 0,967] |
| ASTD | 242 | 0,869 | [0,823, 0,914] |
| HARD (descriptor eliminado) | 10.707 | 0,908 | [0,902, 0,913] |
| LABR | 2.283 | 0,864 | [0,849, 0,877] |

Comparación declarada frente a modelos MARBERT entrenados con un solo dataset: sin diferencias detectables en AJGT, ASTD y HARD, y 1,6 puntos inferior en LABR (intervalo pareado [-2,8, -0,4]). No se publican resultados de MMLU, HumanEval ni GSM8K, que no aplican a esta tarea.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,65 GB solo para pesos (162,8 M de parámetros), más activaciones y overhead; en la práctica cabe en cualquier GPU con 2 GB o más.
- En bf16/fp16 los pesos ocupan unos 0,33 GB, por lo que la inferencia es viable incluso en CPU para lotes pequeños.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es sobredimensionada para este modelo; A100/H100 solo tienen sentido para procesar grandes volúmenes en lote.
- Cabe holgadamente en GPU consumer, incluidas GTX 1650 o superiores, y en iGPU con suficiente memoria compartida.
- Opciones de despliegue: transformers con PyTorch, pipelines de Hugging Face, ONNX Runtime si se exporta, y servidores de inferencia tipo TGI o vLLM (soporte de encoders BERT) para alto throughput.
- Latencia y throughput estimados: no disponibles en la información proporcionada; al ser un encoder de 162 M de parámetros con secuencias de 256 tokens, el coste por muestra es bajo en GPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muhamm-dk/arabic-sentiment-marbert-combined | 162,8 M | 256 tokens | Sentimiento binario árabe (MSA y dialectos) | other (investigación) | Hugging Face |
| UBC-NLP/MARBERT (base) | ~163 M | 256 tokens | Encoder preentrenado árabe, sin cabecera de sentimiento | no disponible en la información | Hugging Face |
| MARBERT ajustado a un solo dataset (referencia del autor) | ~163 M | 256 tokens | Sentimiento binario en un único dominio | no disponible | No publicado como checkpoint comparado |

No se dispone de datos de benchmarks de alternativas externas en la información proporcionada para establecer una comparación numérica adicional.

## Limitaciones y advertencias

- Solo clasificación binaria: no existe clase neutra, por lo que texto neutro o factual se fuerza a una polaridad.
- La puntuación de confianza está sobreconfiada: en LABR, predicciones con confianza entre 0,7 y 0,99 acertaron entre el 65 % y el 88 %, y las de 0,99 o más alrededor del 98 %. Debe usarse para ordenar, no como probabilidad real de acierto.
- Los conjuntos de test AJGT (180 filas) y ASTD (242 filas) son pequeños, de modo que diferencias de pocos puntos quedan dentro del ruido.
- En tuits políticos las etiquetas suelen seguir la postura del autor y no el texto, y el modelo falla en esos casos.
- Las reseñas mixtas ("bueno pero...") son una fuente frecuente de error.
- La eliminación de la frase de puntuación de HARD también borró títulos de usuario citados en aproximadamente el 6 % de las filas.
- No se usaron etiquetas de dialecto en el entrenamiento; una comprobación con un clasificador de terceros no detectó brecha en LABR y HARD, pero no se evaluó texto del Golfo ni magrebí.
- No se ha probado en otros dominios, mensajes muy cortos ni texto mezclado con inglés o emojis.
- Los cuatro datasets de entrenamiento no declaran licencia; el autor indica uso exclusivamente de investigación y recomienda verificar las fuentes originales antes de cualquier uso comercial.
- El truncado a 256 tokens puede perder información en reseñas largas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Muhamm-dk/arabic-sentiment-marbert-combined
- Repositorio con código, benchmark, análisis de errores y guía de estudio: https://github.com/Muhamm-dk/arabic-sentiment-benchmark
- Modelo base MARBERT: https://huggingface.co/UBC-NLP/MARBERT
