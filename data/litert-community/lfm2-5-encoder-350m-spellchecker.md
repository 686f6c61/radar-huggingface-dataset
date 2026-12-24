# litert-community/LFM2.5-Encoder-350M-Spellchecker

## Resumen

LFM2.5-Encoder-350M-Spellchecker es un modelo encoder de approximately 350 millones de parametros desarrollado por LiquidAI y convertido a LiteRT (formato `.tflite`) por la comunidad litert-community para inferencia en dispositivo (on-device). Resuelve un problema concreto: la correccion de errores gramaticales y ortograficos en ingles (grammatical error correction, GEC) mediante un enfoque GECToR de dos cabezas que predice etiquetas de edicion token a token, sin necesidad de red neuronal generativa ni conexion a internet.

La relevancia actual reside en que ofrece correccion gramatical de alta precision completamente offline y con tiempos de inferencia de 49,8 ms en Apple M4 Max (8 hilos) y 64 ms en iPhone 17 Pro, lo que lo hace adecuado para aplicaciones moviles y de escritorio donde la privacidad y la baja latencia son criticas. El artefacto ocupa 429 MB en cuantizacion int8 y 847 MB en fp16, y expone una unica firma `gec_128` con ventana de 128 tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder GECToR con dos cabezas (label_logits y detect_logits); modelo base derived de LFM2.5-Encoder-350M |
| Parametros totales | ~350M (segun nombre del modelo) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 128 tokens (firma `gec_128`) |
| Tipos de cuantizacion | int8 dynamic-range (`wi8fc`, 429 MB) y fp16 (847 MB) |
| Idiomas soportados | no disponible (el ejemplo de la model card es en ingles) |
| Licencia | lfm1.0 (license: other, license_name: lfm1.0) |
| Formato de pesos | TFLite (`.tflite`), libreria `ai-edge-litert`; tokenizer `.json` |

## Arquitectura y entrenamiento

El modelo es un GECToR-style tagger de dos cabezas: dada una secuencia de tokens de entrada (`input_ids` con logitud 128, con el token BOS `<|startoftext|>` como ancla de frase, mas `attention_mask`), genera dos salidas: `output_0` (`label_logits`) de forma `[1, 128, 128802]` que indica la etiqueta de edicion por token, y `output_1` (`detect_logits`) de forma `[1, 128, 2]` que es una puerta P(token pertenece a error). El espacio de etiquetas tiene `0 = $KEEP`, `1 = $DELETE`, `2..2+V = $REPLACE_<piece>` y `2+V..` = `$APPEND_<piece>`, con V = 64400 piezas BPE.

El entrenamiento se hereda del modelo base `LiquidAI/LFM2.5-Encoder-350M-Spellchecker`; esta conversion cubre unicamente el tagger, que es un modo soportado por el metodo `.correct()` del modelo base. El decoding sigue el algoritmo del repositorio base: argmax de las etiquetas, filtrado por `softmax(detect)[1] >= min_error_prob`, aplicacion de ediciones y repeticion (hasta 3 pasadas) hasta que el texto no cambia. El repo base tambien incluye un reranker PyTorch opcional para el punto de operacion de maxima precision, que queda fuera de este artefacto LiteRT. No se dispone de informacion sobre el numero de tokens de entrenamiento, composicion del dataset ni si se uso RLHF o DPO.

## Capacidades

- Correccion de errores ortograficos y gramaticales token a token en ingles (segun ejemplo de la model card).
- Token classification con dos salidas: etiqueta de edicion y probabilidad de error por token.
- Aplicacion iterativa de ediciones (hasta 3 pasadas) hasta estabilizacion del texto.
- Inferencia completamente offline en dispositivo (edge), sin red.
- Uso en Android/iOS mediante las APIs SignatureRunner de LiteRT y en escritorio con `ai-edge-litert`.
- Compatible con la firma unica `gec_128` (batch 1, longitud 128, padding a la derecha).
- No dispone de tool calling, generacion de texto libre, vision, audio ni modo thinking.

## Casos de uso

- Correccion en teclados y aplicaciones de mensajeria movil: integrar el modelo como corrector offline en un teclado Android/iOS usando SignatureRunner, con latencia de 64 ms en iPhone 17 Pro y 49,8 ms en Apple M4 Max, sin enviar texto a servidores.
- Edicion y escritura asistida en escritorio: procesar frases en editores de texto o correo con el archivo fp16 o int8 via Python/Numpy, corrigiendo errores antes de enviar.
- Filtrado de calidad de textos generados por usuarios: usar la salida `detect_logits` como puerta P(error) para marcar frases que requieren revision humana o reescritura.
- Procesamiento por lotes de correcciones en pipelines de contenido: aplicar correcciones en ingles a grandes volumenes de frases cortas con el archivo int8 (429 MB) y CPU, repitiendo hasta 3 pasadas.
- Herramientas de accesibilidad: asistencia en la escritura con texto en vivo en dispositivos moviles sin conexion, util para entornos con baja conectividad.
- Normalizacion de entrada para otros modelos: corregir gramatica y ortografia de prompts o corpus antes de alimentar sistemas de NLP o agentes, mejorando la calidad de entrada en 128 tokens.
- Puntos de operacion de alta precision: combinar el tagger LiteRT con el reranker PyTorch opcional del repo base en escritorio para reducir falsos positivos en aplicaciones editoriales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card incluye una medicion de latencia de una pasada `gec_128` con int8 (`wi8fc`) en CPU:

| Dispositivo | Hilos | `gec_128` |
|---|---|---|
| Apple M4 Max (macOS) | 8 | 49,8 ms |
| iPhone 17 Pro | 6 | 64 ms |

Los datos de Mac son la mediana de 20 ejecuciones en caliente (`ai-edge-litert` 2.1.6, XNNPACK). No se dispone de resultados de MMLU, HumanEval, GSM8K ni otras metricas de calidad.

## Requisitos de hardware

- VRAM/RAM: archivo int8 (`wi8fc`) de 429 MB y archivo fp16 de 847 MB; el fp16 esta orientado a CPU de escritorio y al NPU Snapdragon (Hexagon, compilado AOT); la model card indica que el fp16 puede exceder limites de memoria de CPU movil por el desempaquetado fp32 por firma de XNNPACK.
- GPU recomendadas: no disponible; el despliegue principal es en CPU movil, CPU de escritorio y NPU Snapdragon (Hexagon, con archivo fp16 compilado AOT).
- Consumer GPU: no se documenta soporte en GPU consumer; no disponible.
- Opciones de despliegue: `ai-edge-litert` (Interpreter/SignatureRunner en Python, APIs C/SignatureRunner en Android e iOS), TFLite C API, XNNPACK; el tokenizer es el `tokenizer.json` estandar de Hugging Face. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia: 49,8 ms por pasada en Apple M4 Max (8 hilos) y 64 ms en iPhone 17 Pro (6 hilos); throughput no disponible (batch 1, hasta 3 pasadas por frase).

## Comparativa con modelos similares

No se dispone de datos comparativos de benchmarks en la informacion proporcionada para comparar especificaciones de forma numerica con alternativas como modelos GEC basados en T5 o LLM generativos. La comparativa disponible se limita a caracteristicas declaradas:

| Aspecto | LFM2.5-Encoder-350M-Spellchecker (LiteRT) | Alternativas GEC generativas |
|---|---|---|
| Parametros | ~350M | no disponible |
| Contexto | 128 tokens | no disponible |
| Formato | TFLite on-device | no disponible |
| Rendimiento | no disponible (sin benchmarks publicados) | no disponible |
| Licencia | lfm1.0 | no disponible |

## Limitaciones y advertencias

- Ventana de contexto maxima de 128 tokens: el script de ejemplo lanza error si la frase supera ese limite.
- El artefacto cubre solo el tagger; el reranker PyTorch opcional (punto de maxima precision) no esta incluido y debe ejecutarse en host de escritorio.
- La model card no declara idiomas soportados de forma explicita; no hay datos de rendimiento en castellano.
- Riesgo de alucinacion: no aplica en el sentido generativo, pero el tagger puede introducir ediciones erroneas; la puerta `min_error_prob` y el maximo de 3 pasadas condicionan la salida.
- Restricciones de licencia: licencia `lfm1.0` (license: other); debe revisarse el archivo LICENSE antes de uso comercial; no se detallan condiciones en la informacion disponible.
- Tamano del repo de 3,9 GB, mayor que los pesos individuales, por lo que conviene descargar solo el archivo `.tflite` y `tokenizer.json` necesarios.
- Compatibilidad de memoria en CPU movil con el archivo fp16 por el desempaquetado fp32 por firma de XNNPACK; para movil se recomienda el archivo int8.
- Fecha de creacion 2026-08-04 y actualizacion 2026-12-23; descargas 250 y 0 likes en el momento del registro, lo que indica una adopcion todavia reducida.

## Enlaces

- Hugging Face: https://huggingface.co/litert-community/LFM2.5-Encoder-350M-Spellchecker
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-Encoder-350M-Spellchecker
- Demo Space: https://huggingface.co/spaces/LiquidAI/spellchecker
- Licencia (archivo LICENSE en el repo): https://huggingface.co/litert-community/LFM2.5-Encoder-350M-Spellchecker/blob/main/LICENSE
