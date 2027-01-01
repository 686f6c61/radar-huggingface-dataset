# cyttic/exp42-crnn-p3pre-aug-pinkasglyph-cleansim-f1k3p-llmgen-50k

## Resumen

`cyttic/exp42-crnn-p3pre-aug-pinkasglyph-cleansim-f1k3p-llmgen-50k` es un modelo de reconocimiento óptico de caracteres (OCR) entrenado específicamente sobre escritura manuscrita histórica, en concreto sobre el Pinkas Dataset (registros manuscritos judíos de la colección Pinkas, cedidos por Rabaev, Kurar Barakat y El-Sana bajo CC-BY-4.0). Lo publica el usuario `cyttic` dentro de su serie piloto `exp42`, y corresponde a la ejecución `sim_f1_pre_s42`, con semilla 42 y entrenamiento desde cero.

El modelo emplea una arquitectura CRNN (red neuronal convolucional recurrente) con decodificación CTC para leer líneas de texto manuscrito. Se ha preentrenado sobre un conjunto sintético generado por el propio autor (`cyttic/heb-pinkasglyph-cleansim-f1k3p-llmgen-50k`) y afinado sobre páginas reales del corpus, aplicando aumento de datos en tiempo de entrenamiento (rotación A1, «fold 1»). Con 5.329.926 parámetros, es un modelo muy compacto, orientado a la transcripción de manuscritos hebreos, no a generación de texto ni a tareas de lenguaje natural.

Su relevancia radica en su especialización: en lugar de un OCR genérico, se trata de un lector de escritura histórica con un protocolo de evaluación explícito (CER 0.2511 y WER 0.7381 sobre 3 páginas de desarrollo, 108 líneas, con contraste estirado y decodificación greedy), lo que permite reproducir y comparar experimentos dentro de la línea de investigación del autor.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | CRNN (CNN + capas recurrentes) con decodificación CTC |
| Parámetros totales | 5.329.926 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponibles en la model card (el corpus de entrenamiento es manuscrito hebreo histórico) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es una CRNN con salida CTC, diseñada para leer secuencias de texto a partir de imágenes de líneas manuscritas. El nombre del repositorio indica las claves del entrenamiento: preentrenamiento desde cero («p3pre»), aumento de datos activado («aug»), glyphs de Pinkas con simulación limpia («pinkasglyph-cleansim»), variante F1K3P con generación por LLM («llmgen») y 50.000 muestras («50k»). El entrenamiento usa la semilla 42 y el módulo de aumento `exp42_pinkas/pinkas_augment.py`, con rotación A1 en el fold 1.

Los datos de entrenamiento son sintéticos, generados mediante un pipeline que combina glifos de Pinkas con variantes de simulación limpia y muestras generadas por LLM; el conjunto se publica como `cyttic/heb-pinkasglyph-cleansim-f1k3p-llmgen-50k`. La evaluación se realiza sobre páginas reales retenidas (Page 130_2, 115_1, 121_2, 130_1, 107_1 y 122_1) y sobre un conjunto de desarrollo de 3 páginas y 108 líneas. No consta en la información disponible si hubo RLHF, DPO ni ningún tipo de refinamiento por preferencias, lo cual es coherente con una tarea supervisada de OCR y no de generación de lenguaje.

## Capacidades

- Reconocimiento de texto manuscrito línea a línea mediante decodificación CTC greedy.
- Transcripción de manuscritos históricos del corpus Pinkas.
- Aumento de datos durante el entrenamiento (rotación y simulaciones de degradación) que mejora la robustez frente a variaciones de escritura.
- No se ha documentado soporte de tool calling, function calling ni agentes.
- No se ha documentado soporte multilingüe ni de otros alfabetos distintos del hebreo histórico.
- No se ha documentado modo de razonamiento, visión general, audio ni capacidades multimodales más allá del OCR.
- Capacidad específica de reproducibilidad experimental: el repositorio incluye `results.json`, `dev_predictions.tsv` y el log de entrenamiento.

## Casos de uso

- Digitalización de archivos históricos judíos: el modelo transcribe líneas manuscritas del Pinkas Dataset y puede integrarse en pipelines de digitalización masiva de fondos archivísticos con escritura hebrea cursiva.
- Búsqueda en archivos manuscritos: generar transcripciones indexables para habilitar búsqueda por texto sobre colecciones históricas previamente inaccesibles.
- Investigación en OCR de escritura histórica: sirve como línea base reproducible (semilla 42, conjunto sintético y páginas retenidas documentadas) para comparar nuevas arquitecturas o estrategias de aumento de datos.
- Generación de conjuntos de evaluación: el pipeline sintético del autor permite producir datos etiquetados de manuscritos para entrenar y validar otros modelos de OCR.
- Análisis filológico asistido: transcripción preliminar de líneas concretas para que el investigador revise y corrija, reduciendo el coste de la transcripción manual.
- Extracción de registros estructurados: aunque el modelo lee líneas, las transcripciones pueden alimentar postprocesos de extracción de fechas, nombres o importes típicos de registros comunales.
- Pruebas de robustez en producción: el modelo es lo bastante pequeño (5,3 M de parámetros) como para ejecutarse en entornos con recursos limitados y validar umbrales de calidad antes de escalar a modelos mayores.

## Benchmarks y rendimiento

Los únicos datos de rendimiento publicados en la información disponible son la evaluación de desarrollo:

| Métrica | Valor | Condiciones |
|---|---|---|
| CER | 0.2511 | 3 páginas de desarrollo, 108 líneas, contraste estirado, decodificación greedy |
| WER | 0.7381 | 3 páginas de desarrollo, 108 líneas, contraste estirado, decodificación greedy |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K ni similares) en la información disponible, ni comparaciones con otros modelos de OCR.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión; con 5,3 millones de parámetros en fp32 el peso ocupa aproximadamente 21 MB, por lo que cabe holgadamente en cualquier GPU consumer y en CPU.
- GPU recomendadas: no se especifican; cualquier GPU con al menos 1-2 GB de VRAM libre es suficiente para inferencia por líneas.
- Cabe en GPU consumer: sí, en prácticamente cualquier tarjeta, incluidas GTX 1050, RTX 3060 o RTX 4090, y también en CPU.
- Opciones de despliegue: no disponibles; el repositorio solo incluye `model.safetensors` y artefactos de evaluación, no scripts de inferencia ni configuraciones de vLLM, llama.cpp, Ollama o TGI. Al ser un modelo de OCR (no un LLM autoregresivo), las herramientas habituales de servido de LLM no aplican directamente.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se han encontrado referencias comparativas en la información proporcionada.

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| `cyttic/exp42-crnn-p3pre-aug-pinkasglyph-cleansim-f1k3p-llmgen-50k` | 5.329.926 | no aplica (OCR de líneas) | MIT | Hugging Face | Especializado en manuscrito hebreo histórico |
| Otros modelos de la serie `exp42` de `cyttic` | no disponible | no disponible | no disponible | Hugging Face (no verificados) | No se dispone de datos |
| Modelos genéricos de OCR para hebreo | no disponible | no disponible | no disponible | no disponible | No se dispone de comparación publicada |

## Limitaciones y advertencias

- El CER de 0.2511 y el WER de 0.7381 son altos para uso productivo sin revisión humana; conviene tratar las transcripciones como borradores.
- La evaluación se ha hecho sobre solo 3 páginas de desarrollo y 108 líneas, lo que implica baja significación estadística y riesgo de sobreajuste a ese conjunto.
- El modelo se ha entrenado específicamente sobre el corpus Pinkas; su generalización a otras colecciones manuscritas, otro tipo de letra o manuscritos no hebreos no está documentada.
- Uso comercial permitido por la licencia MIT del modelo, pero el corpus Pinkas de origen es CC-BY-4.0, por lo que la redistribución de datos derivados debe respetar la atribución de Rabaev, Kurar Barakat y El-Sana.
- Riesgo de alucinación de caracteres en decodificación CTC: aunque el modelo no genera texto libre, puede producir secuencias plausibles incorrectas en zonas degradadas o de bajo contraste.
- No se documentan sesgos demográficos ni sociolingüísticos más allá de las limitaciones del propio corpus de entrenamiento.
- No se han publicado configuraciones de inferencia, tokenizador de caracteres ni esquema de entrada; el integrador deberá reconstruir el preprocesado a partir de los artefactos `results.json` y `dev_predictions.tsv`.
- El repositorio tiene 0 descargas y 0 likes, y el tamaño del repo aparece como 0.0 GB en los metadatos del Hub, lo que puede indicar artefactos incompletos o no verificados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyttic/exp42-crnn-p3pre-aug-pinkasglyph-cleansim-f1k3p-llmgen-50k
- Conjunto sintético de entrenamiento (referenciado en la model card): https://huggingface.co/datasets/cyttic/heb-pinkasglyph-cleansim-f1k3p-llmgen-50k
- Pinkas Dataset (Rabaev, Kurar Barakat, El-Sana, Zenodo 2019, CC-BY-4.0): no se proporciona URL directa en la información disponible.
