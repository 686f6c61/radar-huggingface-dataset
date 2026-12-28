# ASPal8/torsa-54m-bn-punct

## Resumen

torsa-54m-bn-punct es un modelo de lenguaje de 54,54 millones de parámetros desarrollado por ASPal8, diseñado específicamente para restaurar puntuación y formato en transcripciones de ASR (reconocimiento automático del habla) en bengalí. El modelo añade signos como el dari (`।`), coma, signos de interrogación y exclamación, dos puntos, punto y coma, guiones y comillas a texto sin puntuar procedente de sistemas como Whisper, IndicConformer o Google STT.

Se trata de un ajuste fino del modelo base ASPal8/torsa-54m-base, un Qwen3 entrenado desde cero para bengalí dentro de la serie Nadi. El ajuste se realizó sobre aproximadamente 90.000 pares autosupervisados de tipo `(raw_asr, punctuated)` con enmascaramiento de pérdida `-100` en la parte de respuesta, lo que enseña al modelo a generar únicamente la versión puntuada.

Su relevancia radica en que resuelve un problema concreto de postprocesado de ASR en un idioma con recursos limitados, con un tamaño lo suficientemente pequeño para ejecutarse en CPU o en el navegador mediante una exportación ONNX cuantizada en QUInt8 dinámico incluida en el repositorio.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Qwen3 (transformer decoder-only), según el tag `qwen3` y el modelo base |
| Parámetros totales | 54.540.288 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | QUInt8 dinámico (ONNX); pesos en bfloat16 para PyTorch |
| Idiomas soportados | Bengalí (bn) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors y ONNX (`onnx/model_quantized.onnx`) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino de ASPal8/torsa-54m-base, un Qwen3 de 54,54 millones de parámetros entrenado desde cero para bengalí. La arquitectura es la de un transformer decoder-only propio de la familia Qwen3, con tokenizador SentencePiece (`spm.model`) y una plantilla de conversación basada en etiquetas tipo ChatML (`<|im_start|>user`, `<|im_start|>assistant`).

El entrenamiento de ajuste se realizó sobre aproximadamente 90.000 pares autosupervisados de transcripción cruda de ASR y su versión puntuada, construidos a partir de corpus limpios en bengalí: Wikimedia Wikipedia, Wikimedia Wikisource y FineWeb-2. Se aplicó enmascaramiento de pérdida `-100` sobre la entrada para que el modelo aprenda únicamente a predecir la salida puntuada. El autor menciona además un componente opcional de "Word-Preserving Guard" combinado con un chunker de ventana deslizante para transcripciones largas (más de 120 palabras), que garantiza la preservación literal de las palabras del ASR original.

## Capacidades

- Restauración de puntuación en bengalí: dari (`।`), coma, signo de interrogación, signo de exclamación, dos puntos, punto y coma, guion, raya y comillas.
- Postprocesado de salida de sistemas ASR como Whisper, IndicConformer o Google STT.
- Generación de texto condicionada a una instrucción en bengalí ("বিরামচিহ্ন বসাও:").
- Modo de evaluación con protección de palabras (Word-Preserving Guard) para mantener el texto original intacto.
- Despliegue en CPU o en navegador mediante ONNX cuantizado y Transformers.js.
- Compatibilidad con text-generation-inference y endpoints compatibles.
- Soporte exclusivo de bengalí; no se documentan capacidades multilingües, de código, matemáticas, visión ni tool calling.

## Casos de uso

- Postprocesado de subtítulos generados por ASR: el modelo recibe la salida cruda de Whisper o IndicConformer y devuelve la misma secuencia con puntuación bengalí, mejorando la legibilidad de subtítulos en vídeo o audio.
- Transcripción de reuniones y entrevistas en bengalí: se aplica tras el ASR para segmentar frases con dari y comas, facilitando la lectura y el análisis posterior del texto.
- Normalización de contenidos para publicación: textos dictados o transcritos que van a publicarse en web o blogs se pasan por el modelo para añadir puntuación y formato antes de la revisión editorial.
- Integración en pipelines de accesibilidad: generación de transcripciones puntuadas para herramientas de lectura de pantalla o subtitulado en directo en bengalí.
- Procesado en el navegador: gracias a la exportación ONNX QUInt8 y a Transformers.js, se puede ejecutar la restauración de puntuación en cliente sin enviar audio o texto a servidores.
- Preparación de corpus para entrenamiento: conversión de transcripciones ASR sin puntuar en texto puntuado para construir datasets de entrenamiento de modelos de lenguaje en bengalí.
- Limpieza previa a análisis lingüístico: separación de frases y cláusulas mediante puntuación para tareas de segmentación, resumen o traducción posteriores.

## Benchmarks y rendimiento

El autor publica métricas de evaluación propias sobre el conjunto de validación:

| Modo | Core-4 Macro-F1 (`। , ? !`) | Full-9 Macro-F1 | WPR (%) | Exact Word Match (%) | Velocidad |
|---|---|---|---|---|---|
| Generación cruda | 0,5772 | 0,4441 | 98,85 % | 84,5 % | 40,3 palabras/s |
| Con Word-Preserving Guard | 0,5815 | 0,4494 | 99,99 % | 99,5 % | 40,3 palabras/s |

F1 por signo en modo con protección de palabras:

| Signo | Nivel | Precisión | Recuerdo | F1 |
|---|---|---|---|---|
| `।` | Core-4 | 0,7836 | 0,8537 | 0,8171 |
| `,` | Core-4 | 0,6334 | 0,5710 | 0,6006 |
| `?` | Core-4 | 0,6364 | 0,6512 | 0,6437 |
| `!` | Core-4 | 0,2571 | 0,2727 | 0,2647 |
| `:` | Rich-5 | 0,8235 | 0,8235 | 0,8235 |
| `;` | Rich-5 | 0,0000 | 0,0000 | 0,0000 |
| `-` | Rich-5 | 0,6122 | 0,7317 | 0,6667 |
| `—` | Rich-5 | 0,1667 | 0,1818 | 0,1739 |
| `"` | Rich-5 | 0,0333 | 0,1429 | 0,0541 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo tiene 54,54 millones de parámetros; en bfloat16 ocupa aproximadamente 110 MB de pesos, y en ONNX QUInt8 en torno a 55 MB. La memoria total dependerá del contexto y del runtime.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM es suficiente; no requiere A100 ni H100. Funciona en GPUs consumer como GTX 1650, RTX 3060 o superiores, y también en CPU.
- Cabe en cualquier GPU consumer y en dispositivos de borde; el autor ofrece una exportación ONNX específica para CPU o navegador.
- Opciones de despliegue: transformers (PyTorch + SentencePiece), ONNX Runtime, Transformers.js, text-generation-inference y endpoints compatibles.
- Latencia y throughput: el autor reporta 40,3 palabras por segundo en el modo de evaluación; no se especifica el hardware empleado para esa medición.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| ASPal8/torsa-54m-bn-punct | 54,54 M | No disponible | Apache 2.0 | Hugging Face, ONNX incluido |
| ASPal8/torsa-54m-base | 54,54 M | No disponible | No disponible | Hugging Face |
| Modelos de restauración de puntuación multilingües (p. ej. familia xlm-roberta punctuation) | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos comparativos de otros modelos de restauración de puntuación específicos para bengalí en la información proporcionada.

## Limitaciones y advertencias

- Entrenado sobre corpus limpios de bengalí (Wikipedia, Wikisource, FineWeb-2); las transcripciones con disfluencias marcadas (`উম`, `আহ`) o con código mezclado banglish pueden requerir una limpieza previa.
- Riesgo de alucinación y de alteración de palabras en generación libre: sin la protección de palabras, el WPR baja al 98,85 % y el Exact Word Match al 84,5 %.
- Para transcripciones de más de 120 palabras el autor recomienda usar el chunker de ventana deslizante y el Word-Preserving Guard del script `scripts/infer_punct.py` para garantizar la preservación literal del texto del ASR.
- Rendimiento muy bajo en varios signos: F1 de 0,0000 en punto y coma, 0,0541 en comillas, 0,1739 en raya y 0,2647 en exclamación; el modelo es fiable sobre todo en dari, dos puntos, coma, interrogación y guion.
- Solo soporta bengalí; no se documentan capacidades multilingües ni otros idiomas.
- Licencia Apache 2.0: permite uso comercial con las condiciones habituales de atribución y aviso de licencia.
- Modelo pequeño (54,54 M), por lo que su capacidad de razonamiento y de generalización fuera del dominio de puntuación es limitada.
- No se documenta la longitud máxima de contexto soportada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ASPal8/torsa-54m-bn-punct
- Modelo base: https://huggingface.co/ASPal8/torsa-54m-base
