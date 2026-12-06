# agbalu/Juba-27M

## Resumen

Juba-27M es un modelo de traducción secuencia a secuencia de 26,9 millones de parámetros desarrollado por el usuario agbalu para el idioma cabilio (taqbaylit, código `kab`), una lengua bereber del norte de Argelia. Su tarea concreta es la conversión de escritura neo-tifinag (`ⵜⴰⵇⴱⴰⵢⵍⵉⵜ`) a latín cabilio estándar, con restauración contextual de la vocal neutra schwa (`e`), que el tifinag estándar omite sistemáticamente.

El problema que resuelve es sutil pero relevante: aunque la correspondencia entre consonantes tifinag y latín es casi biunívoca, la posición de las vocales schwa depende de restricciones fonotácticas locales en los grupos consonánticos. Un mapeo determinista de caracteres falla estrepitosamente en esta tarea, como demuestran los datos del autor. Juba-27M aborda el problema con una arquitectura Conv-Transformer a nivel de carácter, entrenada desde cero sobre casi 500.000 pares de frases.

El modelo es relevante por su enfoque en un idioma de bajos recursos y por su eficiencia: con menos de 27 millones de parámetros y un repositorio de 0,2 GB, ofrece una precisión de frase del 94,22% y una tasa de error de carácter del 0,33% en decodificación autoregresiva libre. Está publicado bajo licencia Apache 2.0 y requiere código personalizado (`trust_remote_code=True`) para su carga.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conv-Transformer a nivel de carácter (`JubaForSeq2SeqLM`), encoder-decoder |
| Parametros totales | 26.901.888 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (el ejemplo de uso emplea `max_length=256` en generación) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Cabilio (`kab`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (145 tensores) |
| Capas encoder / decoder | 6 / 6 |
| Dimension oculta / feed-forward | 384 / 1.152 (SwiGLU) |
| Cabezas de atencion | 6 (dimensión de cabeza 64) |
| Embeddings posicionales | RoPE en autoatención |
| Stem convolucional | Convolución 1D depthwise-separable (kernels 3 y 5) |
| Vocabulario | 128 slots de carácter (96 activos; embeddings de entrada/salida atados) |
| Etiquetas especiales | No aplica (no es modelo de razonamiento) |

## Arquitectura y entrenamiento

La arquitectura es un transformer encoder-decoder a nivel de carácter con un stem convolucional previo a la atención. Ese stem aplica convoluciones 1D depthwise-separable con kernels de tamaño 3 y 5 para extraer contexto local de n-gramas sobre el esqueleto consonántico antes de que la autoatención procese la secuencia. Este sesgo inductivo local es precisamente lo que permite predecir la posición de las schwas, que dependen de restricciones fonotácticas de vecindad inmediata. La autoatención usa RoPE y el feed-forward emplea activación SwiGLU con dimensión 1.152. El vocabulario es de 128 slots con solo 96 caracteres activos y embeddings de entrada y salida atados.

El entrenamiento se realizó desde cero sobre el dataset `agbalu/KabTifinagh`, con 497.944 pares de frases (398.355 de entrenamiento, 49.794 de desarrollo y 49.795 de test). El objetivo fue entropía cruzada a nivel de carácter con label smoothing de épsilon 0,05, optimizador AdamW (lr pico 5e-4, betas 0,9 y 0,95, weight decay 0,1), micro-lote de 64 con acumulación de gradiente de 2 (lote efectivo 128), recocido coseno hasta 1e-5 durante 15.500 pasos (unas 5 épocas), clipping de norma 1,0 y semilla 42. Los objetivos en latín se normalizaron con el normalizador de referencia v1.3.0. Los pares de entrenamiento se construyeron por proyección determinista de latín a tifinag sobre texto normalizado, es decir, el modelo aprende una restauración de ida y vuelta más que una transcripción de material de archivo independiente.

## Capacidades

- Conversión de escritura neo-tifinag a latín cabilio estándar a nivel de carácter, con salida en minúsculas.
- Restauración contextual de la vocal neutra schwa (`e`) omitida en el tifinag estándar, incluyendo su posición relativa al esqueleto consonántico.
- Predicción simultánea de guiones de clíticos en cadenas complejas, aunque con mayor tasa de error.
- Decodificación autoregresiva libre (greedy) y con búsqueda por haces (`num_beams` configurable).
- Procesamiento de frases individuales o por lotes con relleno uniforme.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni modo de pensamiento.
- No tiene capacidades de visión ni audio.
- No es un modelo multilingüe: está calibrado exclusivamente para fonología cabilia.

## Casos de uso

- Digitalización de corpus en tifinag: convertir textos cabilio escritos en neo-tifinag a latín estándar para incorporarlos a pipelines de NLP posteriores (etiquetado, búsqueda, análisis morfológico), aprovechando la tasa de error de carácter del 0,33%.
- Normalización ortográfica de vocabulario: restaurar las schwas omitidas en léxicos y diccionarios bereberes no vocalizados, usando la F1 de colocación de schwa del 93,51% como referencia de calidad.
- Preprocesamiento para traducción automática: generar entradas en latín cabilio normalizado antes de pasarlas a un sistema de traducción cabilio-castellano o cabilio-francés, ya que el modelo opera como etapa de conversión de escritura, no de traducción interlingüística.
- Construcción de datasets paralelos: generar pares tifinag-latín a escala para entrenar otros modelos, dado el volumen de 497.944 pares del corpus original y la velocidad de un modelo de 27M.
- Herramientas de accesibilidad y edición: integrar la conversión en editores de texto o teclados para hablantes que escriben en tifinag pero necesitan salida en ortografía latina estándar.
- Investigación en lenguas de bajos recursos: servir como línea base reproducible para experimentos de restauración vocálica y transliteración en bereber, con receta de entrenamiento y métricas documentadas.
- Archivística y preservación: procesar documentos digitalizados en tifinag para producir versiones legibles en latín, teniendo en cuenta la limitación de que el modelo se calibró sobre alineamientos sintéticos.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre el split de test de `agbalu/KabTifinagh` (5.000 frases, decodificación autoregresiva libre, sin teacher forcing). Métricas no verificadas de forma independiente.

| Sistema | Exact match de frase | CER | F1 de colocación de schwa |
|---|---|---|---|
| Juba-27M | 94,22% | 0,33% | 93,51% |
| Búsqueda determinista de caracteres | 1,16% | 13,55% | 1,61% |

El autor indica que la mayoría de los errores residuales a nivel de frase (5,78%) se concentran en cadenas de clíticos con guiones, donde el modelo debe predecir simultáneamente vocales y guiones de frontera a partir del contexto.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 para los 26,9M de parámetros (unos 108 MB de pesos); el repositorio completo ocupa 0,2 GB.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; el modelo cabe holgadamente en RTX 3060, RTX 4060, RTX 4090 e incluso en CPU para volúmenes moderados.
- Cabe en GPU consumer: sí, en cualquier GPU con al menos 1-2 GB de VRAM, y también en inferencia por CPU.
- Opciones de despliegue: `transformers` con `AutoModelForSeq2SeqLM` y `trust_remote_code=True`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, y el uso de `custom_code` complica el soporte en servidores de inferencia estándar.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Juba-27M | 26,9M | No disponible | Transliteración tifinag a latín cabilio con restauración de schwa | Apache 2.0 | Hugging Face |
| Belaid-31M | No disponible | No disponible | Restauración de mayúsculas en cabilio (mismo autor) | No disponible | Hugging Face |
| Búsqueda determinista de caracteres | 0 | No aplica | Mapeo uno a uno sin restauración vocálica | No aplica | Referencia interna del autor |

No se dispone de datos de benchmarks de Belaid-31M ni de otros modelos comparables de transliteración cabilia en la información proporcionada. La comparativa con sistemas genéricos de traducción no es pertinente porque Juba-27M no traduce entre idiomas, sino que convierte sistemas de escritura dentro del mismo idioma.

## Limitaciones y advertencias

- Cadenas de clíticos con guiones: son la principal fuente de error, ya que exigen predecir a la vez la vocal y el guion de frontera.
- Fuente unicameral: el tifinag neo no distingue mayúsculas, por lo que la salida se emite en minúsculas; la capitalización inicial y de nombres propios requiere un modelo aparte como Belaid-31M.
- Alineamiento sintético: los pares de entrenamiento se generaron por proyección determinista de latín a tifinag sobre texto normalizado, de modo que las métricas miden restauración de ida y vuelta, no transcripción de tifinag de archivo transcrito de forma independiente.
- Alcance dialectal: calibrado para fonología cabilia; no debe usarse con tashelhit ni con tamazight del Atlas Central, ni con tifinag histórico libio-bereber o tuareg.
- Fuera de alcance: la traducción a idiomas no bereberes; el modelo no es un traductor interlingüístico pese a su etiqueta de pipeline `translation`.
- Alucinación: no se documentan tasas de alucinación, pero al ser un modelo generativo a nivel de carácter puede producir secuencias ortográficamente plausibles pero incorrectas en contextos ambiguos.
- Sesgos: no se documentan sesgos específicos; el riesgo principal es la sobrerrepresentación de la ortografía normalizada del corpus de entrenamiento frente a variantes dialectales o registros informales.
- Licencia: Apache 2.0 permite uso comercial, pero el requisito de `trust_remote_code=True` implica ejecutar código del autor, lo que conviene auditar antes de desplegar en producción.
- Atención sobre tokens de relleno: el autor advierte que la autoatención atiende a los tokens de padding durante la inferencia, coherente con la evaluación, lo que puede afectar a resultados en lotes con relleno no uniforme.
- Métricas no verificadas: los resultados del model-index están marcados como `verified: false`; no hay evaluación independiente publicada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/agbalu/Juba-27M
- Dataset de entrenamiento y evaluación: https://huggingface.co/datasets/agbalu/KabTifinagh
- Modelo complementario de capitalización: https://huggingface.co/agbalu/Belaid-31M
- Perfil del autor: https://huggingface.co/agbalu
