# kopigopi/Sumitsugi-394M

## Resumen

Sumitsugi-394M (墨継ぎ, "empalme de tinta" en japones) es un modelo de lenguaje enmascarado (masked language model) especializado en la restauracion de texto OCR en japones. Lo desarrolla el autor independiente kopigopi y parte de un fine-tuning de sbintuitions/modernbert-ja-310m, un backbone ModernBERT entrenado originalmente para japones. El modelo resuelve un problema muy concreto: dado un borrador de OCR con un caracter dudoso, predecir cual es el token correcto a partir del contexto circundante.

La propuesta es practica: se sustituye el token incierto por la etiqueta mask y el modelo devuelve un ranking de candidatos con sus probabilidades. Su valor anadido frente al modelo base es notable en el dominio OCR: recupera el 62,15 % de los tokens enmascarados en primera opcion, frente al 36,91 % del ModernBERT-Ja original, y acierta el token original entre sus cinco primeras predicciones el 81,25 % de las veces.

Con 393,9 millones de parametros, licencia Apache 2.0 y un unico checkpoint en FP32, es un modelo ligero y facil de desplegar en CPU para tareas de post-procesado documental. No es un modelo generativo ni conversacional: es un componente de pipeline para limpieza y recuperacion de documentos japoneses digitalizados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (transformer encoder bidireccional), 25 capas, 12 cabezas, hidden size 768 |
| Parametros totales | 393.948.160 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrenamiento con secuencias de 2.048 tokens) |
| Tipos de cuantizacion | no disponible (checkpoint publicado en FP32) |
| Idiomas soportados | japones (ja) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (FP32) |
| Vocabulario | 102.400 entradas (tokenizer upstream sin cambios) |
| Objetivo | fill-mask (masked language modeling) |
| Modelo base | sbintuitions/modernbert-ja-310m |

## Arquitectura y entrenamiento

El modelo es un fine-tuning de ModernBERT-Ja, un encoder transformer bidireccional de 25 capas con 12 cabezas de atencion y dimension oculta de 768. Mantiene el tokenizer upstream de 102.400 entradas y separa las matrices de embedding de entrada y de decodificacion (tie_word_embeddings=false). La cabeza de prediccion opera en FP32 mientras el resto del modelo usa autocast BF16.

El entrenamiento se realizo sobre una mezcla de datos compuesta por un 75 % de japones general, un 15 % de texto documental limpio y un 10 % de OCR alineado. La estrategia de enmascaramiento es clave: un 50 % de mascaras de estilo OCR, un 25 % de mascaras parcialmente reveladas y un 25 % de mascaras aleatorias amplias. La funcion de perdida es entropia cruzada solo sobre las posiciones enmascaradas. Se uso AdamW con learning rate pico de 3e-5, 150 pasos de warmup y decaimiento coseno, con batches de 4 secuencias y 16 pasos de acumulacion, rellenando hasta 2.048 tokens. Todo el entrenamiento corrio en una unica TPU v5e.

Las fuentes de datos incluyen Wikipedia japonesa, KAKEN, Aozora Bunko, materiales de la Biblioteca Nacional de la Dieta y articulos de investigacion del Banco de Japon. La innovacion principal no esta en la arquitectura sino en el diseno del objetivo: el enmascaramiento imita los errores tipicos de sustitucion de OCR, lo que alinea el preentrenamiento con la tarea downstream.

## Capacidades

- Prediccion de tokens enmascarados en texto japones, devolviendo un ranking de candidatos con probabilidades.
- Restauracion de texto OCR: correccion de sustituciones de caracteres, errores de ancho (medio/ancho) y puntuacion.
- Manejo de multiples mascaras en una sola pasada, con una fila de logits por cada mascara en orden de lectura.
- Recuperacion de spans completos: puede predecir secuencias de varios tokens, no solo caracteres aislados.
- Diferenciacion de variantes ortograficas (kanji, hiragana, katakana) mediante ranking probabilistico, lo que permite combinarlo con puntuaciones visuales del motor OCR.
- Procesamiento de documentos con saltos de linea y estructuras de pagina (el conjunto de evaluacion incluye spans con newlines).
- No soporta generacion de texto libre, tool calling, agentes ni razonamiento multi-paso: es exclusivamente un modelo de relleno de huecos.

## Casos de uso

- Post-procesado de pipelines OCR en digitalizacion de documentos: tras el motor OCR, se enmascaran los tokens con baja confianza y Sumitsugi propone candidatos ordenados por probabilidad. Su mejora de +25 puntos en top-1 frente al modelo base lo hace directamente util para reducir la revision manual.
- Recuperacion de documentos historicos o escaneados de baja calidad: con Aozora Bunko y materiales de la Biblioteca Nacional en el entrenamiento, el modelo esta ajustado a ortografia y registro de textos japoneses antiguos.
- Correccion de sustituciones adyacentes: el mayor salto se da en errores consecutivos (48,48 % de spans recuperados frente al 16,45 % del base), un escenario frecuente en escaneos con ruido.
- Normalizacion de ancho de caracteres y puntuacion: recupera el 74,05 % de estos casos, util para unificar documentos procedentes de distintas fuentes antes de indexarlos.
- Enriquecimiento de indices de busqueda: al corregir tokens dudosos antes de la indexacion, mejora la calidad de recuperacion en motores de busqueda documental japoneses.
- Desambiguacion ortografica asistida: el ejemplo de la model card (candidatos "傘", "かさ", "カサ" para "paraguas") muestra como el ranking probabilistico permite comparar con la imagen escaneada y elegir la grafia original.
- Validacion cruzada con puntuaciones visuales del OCR: las probabilidades del modelo pueden combinarse con los scores del motor OCR para una decision final mas robusta.
- Despliegue en CPU: con 394 millones de parametros en FP32, puede ejecutarse en un servidor sin GPU para procesamiento por lotes de documentos.

## Benchmarks y rendimiento

Resultados sobre el conjunto de desarrollo OCR (84 paginas con localizaciones de sustitucion conocidas, 3.083 tokens, 1.410 spans):

| Metrica | Casos | Base (ModernBERT-Ja) | Sumitsugi | Cambio (pp) |
|---|---:|---:|---:|---:|
| Token, top 1 | 3.083 | 36,91 % | 62,15 % | +25,24 |
| Token, top 5 | 3.083 | 54,01 % | 81,25 % | +27,25 |
| Span, coincidencia exacta | 1.410 | 41,28 % | 60,21 % | +18,94 |
| Sustitucion aislada | 1.179 | 46,14 % | 62,51 % | +16,37 |
| Sustituciones adyacentes | 231 | 16,45 % | 48,48 % | +32,03 |
| Puntuacion o ancho de caracter | 370 | 48,11 % | 74,05 % | +25,95 |
| Sonorizacion de kana | 65 | 69,23 % | 64,62 % | −4,62 |

El unico retroceso se da en sonorizacion de kana (marcas dakuten/handakuten), donde el modelo base rinde mejor. En sustituciones adyacentes, Sumitsugi recupera 112 de 231 spans completos frente a 38 del base. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el checkpoint en FP32 ocupa aproximadamente 1,6 GB, por lo que la inferencia cabe en cualquier GPU consumer con 2 GB o mas; en BF16 o FP16 rondaria los 800 MB.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU con PyTorch y Transformers. Cualquier GPU moderna (RTX 3060 en adelante, A100, H100) acelera el procesamiento por lotes.
- Cabe en GPU consumer: si, en practicamente todas (GTX 1650, RTX 3050, RTX 4090, etc.).
- Opciones de despliegue: PyTorch con Transformers (version 5.27.1 segun la model card), exportacion a ONNX o cuantizacion a GGUF no documentada por el autor. No se menciona soporte nativo en vLLM, TGI ni Ollama.
- Latencia y throughput: no disponibles en la informacion proporcionada. El procesamiento de multiples mascaras en una sola pasada reduce el coste frente a evaluaciones iterativas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sumitsugi-394M | 393,9 M | no disponible (entrena a 2.048) | Fill-mask japones, restauracion OCR | Apache 2.0 | Hugging Face |
| sbintuitions/modernbert-ja-310m | ~310 M | no disponible | Fill-mask japones general | no disponible en la informacion | Hugging Face |
| ModernBERT base (multilingue/general) | ~149 M / ~395 M | hasta 8.192 tokens | Fill-mask, clasificacion, retrieval | Apache 2.0 | Hugging Face |

Frente a su modelo base, Sumitsugi mejora de forma consistente en todas las metricas OCR salvo sonorizacion de kana, a costa de unos 84 millones de parametros adicionales. No se dispone de datos de otros modelos especializados en restauracion OCR japonesa en la informacion proporcionada.

## Limitaciones y advertencias

- Solo japones: no soporta otros idiomas, y su rendimiento fuera del dominio documental japones no esta evaluado.
- Modelo de relleno de huecos, no generativo: no puede producir texto libre ni mantener conversaciones; requiere que el usuario introduzca las etiquetas mask.
- Cada etiqueta mask representa un unico token, que puede abarcar varios caracteres; el usuario debe conocer el numero de tokens a predecir, lo que exige alineacion previa con el OCR.
- Retroceso medido en sonorizacion de kana (−4,62 pp frente al base), por lo que en ese caso concreto conviene comparar con el modelo original.
- Riesgo de sesgo derivado del corpus de entrenamiento (Wikipedia, Aozora Bunko, documentos oficiales japoneses), que puede infrarepresentar registros coloquiales o variantes regionales.
- Riesgo de alucinacion acotado por la tarea: el modelo propone candidatos probabilisticos, no afirmaciones; aun asi, el ranking puede favorecer formas gramaticales plausibles que no coincidan con el original escaneado.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias ni soporte; el modelo tiene 0 descargas y 1 like en el momento de la consulta, lo que indica ausencia de validacion por la comunidad.
- Dependencia de una version concreta de Transformers (5.27.1) segun la model card; conviene fijar la version en produccion.
- No hay datos publicados de latencia, throughput ni comportamiento con secuencias superiores a 2.048 tokens.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kopigopi/Sumitsugi-394M
- Repositorio GitHub: https://github.com/kopigopi/Sumitsugi
- Guia de entrenamiento: https://github.com/kopigopi/Sumitsugi/blob/main/docs/recipe.md
- Resultados de desarrollo: https://github.com/kopigopi/Sumitsugi/blob/main/results/dev-750.json
- Documentacion en japones: https://github.com/kopigopi/Sumitsugi/blob/main/docs/ja.md
- Documentacion en chino simplificado: https://github.com/kopigopi/Sumitsugi/blob/main/docs/zh-CN.md
- Manifiesto de fuentes de datos: https://github.com/kopigopi/Sumitsugi/blob/main/configs/sources.json
- Inventario de PDF: https://github.com/kopigopi/Sumitsugi/blob/main/configs/pdf.json
- Licencia: https://github.com/kopigopi/Sumitsugi/blob/main/LICENSE
- Modelo base: https://huggingface.co/sbintuitions/modernbert-ja-310m
