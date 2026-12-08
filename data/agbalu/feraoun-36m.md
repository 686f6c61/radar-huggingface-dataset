# agbalu/Feraoun-36M

## Resumen

Feraoun-36M es un modelo de visión-encoder-decoder de 36,3 millones de parámetros desarrollado por el usuario agbalu para el reconocimiento óptico de caracteres (OCR) de texto impreso en cabilio (taqbaylit, código ISO `kab`), una lengua amazigh de Argelia. El modelo transcribe imágenes de líneas de texto a caracteres en dos sistemas de escritura dentro de un mismo modelo: latino cabilio (con consonantes enfáticas de punto subscrito como ḍ, ḥ, ṛ, ṣ, ṭ, ẓ) y neo-tifinagh.

El problema que resuelve es concreto: los sistemas OCR multilingües convencionales omiten o confunden sistemáticamente los caracteres enfáticos del cabilio, lo que degrada la digitalización de libros, prensa y documentos de archivo. Feraoun-36M se entrenó específicamente sobre tipografía sintética degradada para robustecer la transcripción frente a artefactos de escaneo reales.

Arquitectura TrOCR-small (encoder DeiT de 12 capas más decoder Transformer de 6 capas), vocabulario a nivel de carácter de 171 tokens y licencia Apache 2.0. Con 36 millones de parámetros y un repositorio de 0,1 GB, es un modelo ligero pensado para ejecutarse en CPU o GPU de consumo dentro de pipelines de digitalización documental.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Vision-Encoder-Decoder (TrOCR-small): encoder DeiT + decoder Transformer |
| Parámetros totales | 36.291.840 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | 256 tokens posicionales máximos (embedding sinusoidal) |
| Tipos de cuantización | no disponible (pesos safetensors en precisión original; no se documentan variantes GGUF/ONNX) |
| Idiomas soportados | cabilio (`kab`), en escritura latina y neo-tifinagh |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (con `custom_code`, requiere `trust_remote_code=True`) |

## Arquitectura y entrenamiento

El modelo sigue el esquema TrOCR-small: un encoder visual DeiT de 12 capas con dimensión oculta 384 y parches de 16×16 sobre una entrada de 384×384 píxeles, inicializado desde `microsoft/trocr-small-stage1`, acoplado a un decoder de texto de 6 capas Transformer con 6 cabezas de atención y FFN de 1.536 unidades con activación GELU. La cabeza de salida es una proyección lineal no atada de 171×384. El vocabulario es a nivel de carácter (171 tokens: latino, caracteres con punto subscrito, acentos, dígitos, puntuación y 31 caracteres tifinagh), una decisión deliberada para evitar que el decoder complete palabras inventadas sobre formas de letra rotas o de bajo contraste.

El entrenamiento se realizó sobre 80.000 líneas renderizadas sintéticamente (50% latino cabilio, 50% neo-tifinagh) con tipografías de código abierto (DejaVu, FreeFont, Liberation, Noto, Noto Sans Tifinagh), aplicando un pipeline de degradación realista: rotación y sesgo de ±2°, desenfoque por desenfoque de foco, grano de sensor, sangrado de tinta, variación de contraste de fotocopia, fondo de papel envejecido y sombras por transparencia. El texto latino proviene de AƔBALU-Text v1 (CC-BY-2.0) y el tifinagh de `agbalu/KabTifinagh`. Receta: AdamW con lr pico 1,5e-4 y weight decay 0,01, batch de 32 líneas, warmup del 5%, decaimiento coseno hasta el 5% del lr pico, clipping de norma 1,0 y 3 épocas; el checkpoint final se seleccionó en el paso 6.500 según el CER de validación.

## Capacidades

- Transcripción OCR de líneas de texto impreso en cabilio latino, incluyendo consonantes enfáticas con punto subscrito.
- Transcripción de texto en neo-tifinagh (31 caracteres en el vocabulario) sin necesidad de indicar el script de forma explícita.
- Procesamiento de páginas completas mediante el helper `transcribe_page()`, que segmenta líneas por perfiles de proyección horizontal.
- Preprocesado integrado: escalado de líneas a 52 px de altura útil sobre un lienzo de 64×512.
- Salida a nivel de carácter, lo que reduce la alucinación de palabras completas en texto degradado.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, visión general, audio ni modo thinking.

## Casos de uso

- Digitalización de libros cabilio impresos: el modelo transcribe líneas escaneadas de obras en latino cabilio con un CER del 2,85%, adecuado para generar corpus de texto reutilizables en investigación lingüística.
- Recuperación de prensa histórica: periódicos y revistas argelinas en cabilio pueden procesarse página a página con `transcribe_page()` y revisión humana posterior, dado el 70,20% de coincidencia exacta de línea.
- Creación de corpus paralelos latino-tifinagh: al manejar ambos scripts en un único modelo, permite transcribir ediciones bilingües sin cambiar de herramienta.
- Preservación de patrimonio documental en archivos: el pipeline de degradación sintética (rotación, sangrado de tinta, papel envejecido) está pensado para escaneos de calidad irregular de documentos de archivo.
- Indexación y búsqueda full-text de fondos documentales: la salida a nivel de carácter permite alimentar índices de búsqueda sobre colecciones digitalizadas que de otro modo serían inaccesibles.
- Investigación en lenguas de bajos recursos: sirve como línea base reproducible para experimentos de OCR en amazigh, con receta de entrenamiento y datos sintéticos documentados.
- Extracción de texto para TTS o traducción automática: el texto transcrito puede alimentar etapas posteriores de un pipeline de procesamiento lingüístico del cabilio.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados de forma independiente), sobre 1.000 líneas retenidas renderizadas con ocho tipografías no vistas en entrenamiento (Times New Roman, Times, Arial, Helvetica, Georgia, Baskerville, Courier New, Didot):

| Métrica | Cabilio latino (1.000 líneas) | Doble script: latino + neo-tifinagh (1.000 líneas) |
|---|---|---|
| Character error rate (CER) | 2,85% | 1,64% |
| Word error rate (WER) | 13,20% | 7,12% |
| Line exact match | 70,20% | 79,50% |
| F1 posicional de diacríticos | 0,8538 (P: 0,8416 / R: 0,8664) | no disponible |

La puntuación F1 posicional de diacríticos evalúa los puntos subscritos enfáticos alineando posiciones exactas de carácter en lugar de contar caracteres de forma agregada. No se han publicado resultados de benchmarks en la información disponible para tareas estándar como MMLU, HumanEval o GSM8K, que no aplican a este modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precisión original (36,3 M de parámetros, aproximadamente 145 MB en fp32); el repositorio completo ocupa 0,1 GB.
- GPU recomendadas: cualquier GPU moderna sirve; el modelo es viable en CPU para volúmenes moderados. Para procesamiento por lotes de páginas completas se recomienda una GPU de consumo como RTX 3060 o superior.
- Cabe holgadamente en cualquier GPU de consumo, incluida una GTX 1650 o una iGPU con suficiente memoria compartida.
- Opciones de despliegue: `transformers` con `trust_remote_code=True` es la vía documentada; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, y el código personalizado del modelo hace improbable su soporte directo en esos motores sin adaptación.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| Feraoun-36M | 36,3 M | 256 tokens | cabilio (latino y tifinagh) | Apache 2.0 | OCR especializado, CER 2,85% en latino cabilio |
| TrOCR-small (Microsoft) | ~62 M | 256 tokens | inglés principalmente | MIT | Base de la que se inicializa el encoder; no cubre enfáticos del cabilio |
| Tesseract | no aplica (motor clásico) | no aplica | multilingüe, cabilio limitado | Apache 2.0 | No es un modelo neuronal; suele fallar en puntos subscritos |
| OCR multilingües comerciales | no disponible | no disponible | amplio | propietaria | No disponibles como pesos abiertos |

No se dispone de datos comparativos de benchmarks frente a estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- La letra `ţ` (U+0163) no está incluida en el vocabulario de 171 caracteres; los textos que la contienen se decodifican como `<unk>` o como `ṭ`.
- `transcribe_page()` segmenta líneas por perfiles de proyección horizontal y no realiza análisis de columnas ni de tablas; los documentos multicolumna deben recortarse por columna antes del procesamiento.
- Entrenado exclusivamente con tipografía impresa: la escritura manuscrita queda fuera de dominio.
- El modelo solo cubre cabilio; no debe esperarse calidad en otras lenguas amazigh ni en otros idiomas.
- Los benchmarks son declarados por el autor y no están verificados de forma independiente; además se evalúan sobre líneas renderizadas sintéticamente, no sobre escaneos reales, lo que puede sobreestimar el rendimiento en documentos históricos con ruido no modelado.
- Riesgo de alucinación reducido por el vocabulario a nivel de carácter, pero persisten errores en formas de letra de bajo contraste y en diacríticos posicionales (F1 de 0,8538, no perfecto).
- Requiere `trust_remote_code=True`, lo que implica ejecutar código del repositorio; conviene auditar el código personalizado antes de desplegarlo en producción.
- Licencia Apache 2.0 permite uso comercial, pero no se ofrece garantía alguna sobre la exactitud de las transcripciones; en flujos críticos se recomienda revisión humana.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/agbalu/Feraoun-36M
- Dataset de texto AƔBALU-Text: https://huggingface.co/datasets/agbalu/AGBALU-Text
- Dataset de texto tifinagh: https://huggingface.co/datasets/agbalu/KabTifinagh
- Modelo base del encoder: https://huggingface.co/microsoft/trocr-small-stage1
