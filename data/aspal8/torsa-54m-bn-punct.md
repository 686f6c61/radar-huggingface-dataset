# ASPal8/torsa-54m-bn-punct

## Resumen

torsa-54m-bn-punct es un modelo de lenguaje de 54,54 millones de parámetros desarrollado por ASPal8, especializado en restaurar puntuación y formato en transcripciones de ASR (reconocimiento automático del habla) en bengalí. Se obtiene mediante ajuste fino del modelo base ASPal8/torsa-54m-base, un Qwen3 de 54,54M entrenado desde cero dentro de la Nadi Series para bengalí, sobre aproximadamente 90.000 pares autosupervisados de transcripción sin puntuar y texto puntuado.

El modelo resuelve un problema concreto de los pipelines de ASR en bengalí: las salidas de Whisper, IndicConformer o Google STT suelen carecer de puntuación, lo que dificulta la legibilidad y el procesamiento posterior. torsa-54m-bn-punct inserta signos como `।`, `,`, `?`, `!`, `:`, `;`, `-`, `—` y `"` manteniendo intactas las palabras originales, con un guard de preservación de palabras incluido en el flujo de inferencia recomendado.

Su relevancia actual radica en su tamaño reducido (0,3 GB de repositorio, exportación ONNX cuantizada QUInt8 incluida), que permite desplegarlo en CPU, en el navegador con Transformers.js o en dispositivos de borde, con un rendimiento de 40,3 palabras por segundo y una tasa de preservación de palabras del 99,99 % en modo protegido. La licencia es Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Qwen3 (serie Nadi), ajuste fino del modelo base ASPal8/torsa-54m-base |
| Parametros totales | 54.540.288 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | ONNX dinámico QUInt8; pesos PyTorch en bfloat16 en la model card |
| Idiomas soportados | bengalí (bn) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, ONNX (model_quantized.onnx), SentencePiece (spm.model) y tokenizer.json |

## Arquitectura y entrenamiento

El modelo parte de ASPal8/torsa-54m-base, una arquitectura Qwen3 de 54,54 millones de parámetros entrenada desde cero para bengalí. El ajuste fino se realizó sobre aproximadamente 90.000 pares autosupervisados de tipo (raw_asr, punctuated), es decir, transcripciones sin puntuar emparejadas con su versión puntuada, con enmascaramiento de pérdida `-100` sobre el prompt (solo se calcula la pérdida en la respuesta). Los corpus de texto de partida son Wikimedia Wikipedia, Wikimedia Wikisource y HuggingFaceFW/fineweb-2, todos en bengalí.

El modelo usa un formato de chat explícito estilo ChatML con etiquetas de tipo im_start e im_end, tal como muestra el quickstart de la model card, y dispone de dos tokenizadores: un SentencePiece Unigram nativo (spm.model) y un tokenizer.json con byte_fallback=True compatible con AutoTokenizer y con Transformers.js. Para transcripciones largas (más de 120 palabras), el autor recomienda un chunker de ventana deslizante junto con un guard de preservación de palabras implementado en scripts/infer_punct.py, que garantiza el 99,99 % de preservación literal de las palabras del ASR. No se documenta en la información disponible el uso de RLHF ni DPO.

## Capacidades

- Restauración de puntuación en texto bengalí generado por ASR, insertando los signos `।`, `,`, `?`, `!`, `:`, `;`, `-`, `—` y `"`.
- Preservación de palabras: el flujo con Word-Preserving Guard mantiene el 99,99 % de coincidencia literal con la entrada, con un 99,5 % de coincidencia exacta de palabra.
- Generación de texto condicionada por prompt en formato ChatML, con decodificación greedy (do_sample=False) en el ejemplo oficial.
- Integración en pipelines de postprocesado de ASR mediante chunker de ventana deslizante para entradas largas.
- Despliegue en CPU o en navegador mediante la exportación ONNX QUInt8 y tokenizer.json compatible con Transformers.js.
- Compatibilidad con text-generation-inference y endpoints compatibles, según las etiquetas del repositorio.
- Capacidades multilingües: solo bengalí (bn); no se documentan otros idiomas.
- No se documentan capacidades de tool calling, agentes, visión ni audio en la información disponible.

## Casos de uso

- Postprocesado de transcripciones de Whisper en bengalí: insertar puntuación en la salida bruta del ASR mediante el prompt ChatML del quickstart, usando el Word-Preserving Guard para garantizar que no se altere ninguna palabra reconocida.
- Subtitulado y transcripción de vídeo o audio para medios bengalíes: el modelo añade comas, puntos de interrogación y exclamación que mejoran la legibilidad de subtítulos y permiten segmentar frases con reglas simples.
- Pipelines de atención al cliente con voz: restaurar puntuación en transcripciones de llamadas antes de pasarlas a un sistema de análisis de sentimiento o de resumen, donde la segmentación por frases es necesaria.
- Generación de actas y notas de reuniones en bengalí: el chunker de ventana deslizante procesa transcripciones de más de 120 palabras manteniendo el 99,99 % de las palabras originales, lo que permite un postprocesado posterior del texto.
- Despliegue en navegador o dispositivo de borde: la exportación ONNX QUInt8 con tokenizer.json permite ejecutar la restauración de puntuación en el cliente con Transformers.js, sin enviar el audio o la transcripción a un servidor.
- Normalización de corpus de texto: procesar grandes volúmenes de transcripciones sin puntuar a 40,3 palabras por segundo en un modelo de 54,54M de parámetros, viable en CPU para tareas por lotes.
- Evaluación y entrenamiento de sistemas ASR: usar el modelo como referencia para medir la calidad de la puntuación en transcripciones candidatas antes de integrarlas en un dataset de entrenamiento.

## Benchmarks y rendimiento

La model card publica métricas de evaluación del propio modelo en dos modos:

| Modo | Core-4 Macro-F1 (`।,? !`) | Full-9 Macro-F1 | WPR (%) | Exact Word Match (%) | Velocidad |
|---|---|---|---|---|---|
| Generación bruta | 0,5772 | 0,4441 | 98,85 % | 84,5 % | 40,3 palabras/s |
| + Word-Preserving Guard | 0,5815 | 0,4494 | 99,99 % | 99,5 % | 40,3 palabras/s |

F1 por signo en modo protegido:

| Signo | Nivel | Precisión | Recall | F1 |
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

No se han publicado comparativas con otros modelos (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 110 MB de pesos (54,54M de parámetros), por lo que cabe holgadamente en cualquier GPU y en CPU.
- GPU recomendadas: no se indican modelos concretos en la información disponible; el tamaño del modelo permite ejecutarlo en GPUs de consumo como RTX 4090, RTX 3060 o inferiores, así como en CPU.
- Cabe en GPU de consumo: sí, con un peso de menos de 0,2 GB en bfloat16 y una versión ONNX QUInt8 aún menor.
- Opciones de despliegue: transformers (PyTorch + SentencePiece), ONNX Runtime, Transformers.js en navegador, text-generation-inference y endpoints compatibles según las etiquetas del repositorio.
- Latencia y throughput estimados: 40,3 palabras por segundo según la model card; no se detalla el hardware de medición.
- Repositorio completo: 0,3 GB, incluida la exportación ONNX y los tokenizadores.

## Comparativa con modelos similares

No se dispone de comparativas publicadas con modelos alternativos de restauración de puntuación para bengalí en la información proporcionada. Como referencia estructural dentro de la misma serie:

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia |
|---|---|---|---|---|
| torsa-54m-bn-punct | 54,54M | no disponible | Core-4 F1 0,5815; Full-9 F1 0,4494 (con guard) | Apache-2.0 |
| ASPal8/torsa-54m-base | 54,54M | no disponible | no disponible | no disponible en la información proporcionada |
| Otros modelos de puntuación para bengalí | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: el entrenamiento se realizó sobre corpus limpios en bengalí (Wikipedia, Wikisource, FineWeb-2); el modelo puede reflejar los estilos y sesgos de esas fuentes.
- Riesgo de alucinación: en modo de generación bruta, la tasa de preservación de palabras baja al 98,85 % y la coincidencia exacta de palabra al 84,5 %; se recomienda el Word-Preserving Guard para evitar cambios en el texto original.
- Rendimiento bajo en signos poco frecuentes: F1 de 0,0000 en `;`, 0,0541 en `"`, 0,1739 en `—` y 0,2647 en `!`; estos signos no deberían considerarse fiables en producción.
- Limitaciones de idioma: el modelo solo soporta bengalí (bn); no se documenta su comportamiento en otros idiomas.
- Limitaciones de entrada: disfluencias pesadas (por ejemplo, muletillas del habla) o transcripciones ruidosas con mezcla de inglés y bengalí pueden requerir una limpieza previa; no se ha evaluado su rendimiento en esos casos.
- Longitud de contexto: no disponible en la información proporcionada; para transcripciones de más de 120 palabras se recomienda usar el chunker de ventana deslizante en scripts/infer_punct.py.
- Restricciones de licencia: los pesos y el código son Apache-2.0, pero los corpus de entrenamiento imponen condiciones adicionales: Wikimedia Wikipedia y Wikisource (CC BY-SA 4.0) y FineWeb-2 (ODC-By 1.0).
- Uso en producción: el modelo debe ejecutarse con decodificación determinista y con el guard de preservación de palabras activado si se necesita fidelidad literal al ASR.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ASPal8/torsa-54m-bn-punct
- Modelo base: https://huggingface.co/ASPal8/torsa-54m-base
- Script de inferencia y guard: https://github.com/AnandaSP/bn-asr-punctuation/blob/main/scripts/infer_punct.py
- Dataset Wikimedia Wikipedia: https://huggingface.co/datasets/wikimedia/wikipedia
- Dataset Wikimedia Wikisource: https://huggingface.co/datasets/wikimedia/wikisource
- Dataset FineWeb-2: https://huggingface.co/datasets/HuggingFaceFW/fineweb-2
