# agbalu/Feraoun-Pro

## Resumen

Feraoun-Pro es un modelo de reconocimiento óptico de caracteres (OCR) especializado en cabilio (taqbaylit, código ISO `kab`), una lengua bereber de Argelia con recursos digitales muy limitados. Lo desarrolla el usuario agbalu y se distribuye en Hugging Face bajo licencia Apache 2.0. Su función es transcribir imágenes de líneas de documento a texto en una sola pasada, cubriendo tanto la ortografía latina del cabilio como la escritura neo-tifinaghe.

El modelo tiene 51,44 millones de parámetros entrenables (51,57 millones de elementos tensoriales contando buffers posicionales) y emplea una arquitectura no autorregresiva basada en CTC: un vástago convolucional de 5 capas, un encoder Transformer pre-norm de 16 capas con dimensión oculta 512 y 8 cabezas de atención, y una proyección lineal final sobre 173 clases. Acepta tiras de documento de anchura variable de hasta 1.024 px con altura normalizada a 64 px, preservando la relación de aspecto.

Su relevancia radica en dos factores. Primero, ataca un idioma de bajos recursos con un vocabulario ampliado de 173 símbolos que incluye caracteres históricos del cabilio (`ţ`, `Ţ`), subpuntos enfáticos latinos (`ḍ`, `ḥ`, `ṛ`, `ṣ`, `ṭ`, `ẓ`) y 33 caracteres neo-tifinaghe. Segundo, la decodificación CTC en una sola pasada evita la latencia de los modelos autorregresivos visión-encoder-decoder, lo que lo hace adecuado para digitalización masiva de archivos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CTC no autorregresiva: vástago convolucional de 5 capas + encoder Transformer pre-norm de 16 capas (512 dim, 8 cabezas) + proyección lineal CTC |
| Parametros totales | 51.440.589 entrenables (51.572.625 elementos tensoriales con buffers); el checkpoint de entrenamiento tenía 60.158.014, incluyendo un decodificador autorregresivo auxiliar de 8,6 M descartado en la exportación |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica; entrada de imagen `(1, 3, 64, W)` con W ≤ 1.024 px |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Cabilio (`kab`), en ortografía latina y neo-tifinaghe |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`model.safetensors`, 206,3 MB) + `config.json` con `auto_map` y código personalizado (`trust_remote_code=True`) |

## Arquitectura y entrenamiento

La arquitectura es un reconocedor CTC clásico modernizado. Un vástago convolucional de 5 capas procesa la imagen de entrada con altura fija de 64 px y stride que preserva la relación de aspecto horizontal, generando una secuencia de features que alimenta un encoder Transformer pre-norm de 16 capas (512 de dimensión, 8 cabezas). La salida se proyecta linealmente sobre 173 clases y se decodifica con CTC en una sola pasada, sin generación token a token. El vocabulario cubre 4 tokens especiales, latín estándar, subpuntos enfáticos, `ţ`/`Ţ`, latín acentuado, dígitos, puntuación y 33 caracteres neo-tifinaghe.

El entrenamiento siguió un currículo de tres etapas sobre 600.000 líneas renderizadas por etapa (570.000 de entrenamiento y 30.000 de validación), con AdamW. La etapa 1 usó 100 % latín con LR pico 2e-5 para fijar la discriminación de subpuntos; la etapa 2 mezcló 60 % latín y 40 % tifinaghe con LR 2e-5 para introducir los 33 glifos nuevos; la etapa 3 refinó conjuntamente con 85 % latín y 15 % tifinaghe, LR de 5e-6 a 2,5e-7 y 8.907 pasos. La selección de checkpoint se restringió conjuntamente en ambos alfabetos para evitar regresión en latín. No se documenta uso de RLHF ni DPO, algo esperable en un modelo CTC de OCR.

## Capacidades

- Transcripción OCR de líneas de documento en cabilio con ortografía latina, incluyendo caracteres enfáticos con subpunto.
- Transcripción OCR en neo-tifinaghe (33 caracteres) en el mismo modelo y la misma pasada.
- Procesamiento de tiras de anchura variable hasta 1.024 px sin distorsión de relación de aspecto (altura normalizada a 64 px).
- Segmentación de páginas completas mediante perfil de proyección horizontal a través de `transcribe_page`.
- Diferenciación de caracteres históricos del cabilio (`ţ`, `Ţ`) frente a sus equivalentes latinos.
- Decodificación no autorregresiva de una sola pasada, con la latencia asociada.
- No soporta tool calling, function calling, razonamiento multi-paso ni agentes: es un modelo puramente perceptivo image-to-text.
- No dispone de modo thinking, visión general, audio ni generación de texto libre.

## Casos de uso

- Digitalización de archivos periodísticos en cabilio: el modelo transcribe líneas de publicaciones históricas escaneadas en latín con un CER del 7,34 %, lo que permite indexar y buscar texto en corpus de prensa bereber.
- Recuperación de textos en neo-tifinaghe: con un CER del 0,91 % sobre líneas renderizadas, es adecuado para convertir materiales educativos y señalética en tifinaghe a texto editable y buscable.
- Construcción de corpus paralelos latín–tifinaghe: al manejar ambos alfabetos en un solo modelo, facilita alinear transcripciones de la misma obra en las dos escrituras para estudios lingüísticos.
- Preservación lingüística y lexicografía: la inclusión de `ţ`/`Ţ` y subpuntos enfáticos permite transcribir glosarios y diccionarios con notación fonética precisa sin perder diacríticos.
- Digitalización de libros de texto escolares: el procesamiento línea a línea con `transcribe_page` encaja en pipelines de escaneo de material docente de una sola columna, típico de manuales.
- Integración en pipelines de OCR masivo: al ser no autorregresivo y de solo 51 M de parámetros, se puede desplegar en CPU o GPU modesta para lotes grandes de imágenes sin el coste de decodificación secuencial.
- Preprocesamiento para motores de búsqueda documental: la salida de texto por línea permite indexar directamente en Elasticsearch u OpenSearch archivos digitalizados de bibliotecas argelinas.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index (no verificados de forma independiente). Evaluación sobre 30.000 líneas renderizadas reservadas (85 % latín, 15 % neo-tifinaghe):

| Metrica | Latin (`n` = 25.484) | Neo-tifinaghe (`n` = 4.516) | Global (`n` = 30.000) |
|---|---|---|---|
| Character error rate (CER) | 7,34 % | 0,91 % | — |
| Line exact match | — | — | 81,77 % |

El autor señala que la evaluación se realizó sobre líneas renderizadas sintéticamente; los escaneos históricos reales con envejecimiento del papel y degradación de tinta quedan pendientes de medir. No se han publicado comparativas con otros modelos de OCR en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: por debajo de 1 GB en fp32 (206,3 MB de pesos más activaciones de una tira de 64 × 1.024 px); en fp16 o bf16, aproximadamente 0,5 GB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; funciona en RTX 3060, RTX 4060, T4, L4, A10 y superiores. Para lotes grandes, A100 o H100 aportan margen de sobra.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna e incluso en iGPU con suficiente memoria compartida.
- Despliegue: el modelo requiere `trust_remote_code=True` y código personalizado, por lo que se carga con `transformers` (`AutoModel.from_pretrained`). No se documenta soporte nativo en vLLM, llama.cpp, Ollama ni TGI, dado que la entrada es imagen y la salida CTC.
- Latencia y throughput: no disponibles en la información proporcionada. Por su naturaleza no autorregresiva y su tamaño reducido, se espera un coste por línea muy inferior al de un modelo visión-encoder-decoder de tamaño comparable, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| Feraoun-Pro | 51,44 M | Tiras de hasta 1.024 px, altura 64 px | Cabilio (latín y neo-tifinaghe) | Apache 2.0 | CTC no autorregresivo, 173 símbolos |
| Feraoun-36M (mismo autor) | ~36 M | 384 × 384 fijo | Cabilio (latín y neo-tifinaghe) | No disponible | Autorregresivo, 171 símbolos, 80.000 líneas de entrenamiento |
| Tesseract | No aplica (motor clásico) | Página completa | Más de 100 idiomas, cabilio no disponible de serie | Apache 2.0 | Sin soporte nativo de tifinaghe ni de subpuntos enfáticos |
| TrOCR | ~334 M (base) / ~558 M (large) | 384 × 384 fijo | Inglés principalmente | MIT | Autorregresivo, sin cobertura de cabilio |

La comparación con Tesseract y TrOCR es orientativa: ninguno de los dos cubre el cabilio ni el neo-tifinaghe con la profundidad de vocabulario de Feraoun-Pro, pero sirven como referencia de tamaño y licencia. No hay datos de benchmarks cruzados disponibles.

## Limitaciones y advertencias

- El entrenamiento conjunto de dos alfabetos en un modelo de 51 M eleva el CER en latín al 7,34 %, frente a lo que lograrían líneas base monoalfabeto; es un compromiso explícito del autor.
- La puntuación densa adyacente a grupos de letras sin espaciado se confunde ocasionalmente; por ejemplo, un guion puede reconocerse como coma.
- `transcribe_page` segmenta por bandas horizontales y no maneja diseños multicolumna, notas al margen ni texto no rectilíneo; requiere presegmentación para esos casos.
- Fuera de alcance: documentos manuscritos.
- Evaluación realizada sobre líneas renderizadas sintéticamente; el rendimiento en escaneos históricos reales con papel envejecido y tinta degradada no está medido y probablemente será peor.
- Riesgo de alucinación bajo en un modelo CTC (no genera texto libre), pero puede producir sustituciones de caracteres plausibles en glifos degradados.
- Los resultados de benchmarks están declarados por el autor y marcados como no verificados; conviene reproducirlos antes de decisiones de producción.
- Requiere `trust_remote_code=True`, lo que implica ejecutar código del repositorio; auditar antes de desplegar en entornos sensibles.
- Licencia Apache 2.0 permite uso comercial, pero la cobertura limitada al cabilio restringe su aplicabilidad fuera de ese idioma.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/agbalu/Feraoun-Pro
- Dataset de evaluación citado: https://huggingface.co/datasets/agbalu/KabTifinagh
- Repositorio del autor en Hugging Face: https://huggingface.co/agbalu
- Paper, blog o demo adicionales: no disponibles en la información proporcionada.
