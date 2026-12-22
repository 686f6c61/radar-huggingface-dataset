# billingsmoore/tibetan-ocr-khyentsewangpo-karmapa8-trocr-small

## Resumen

`billingsmoore/tibetan-ocr-khyentsewangpo-karmapa8-trocr-small` es un modelo de reconocimiento óptico de caracteres (OCR) para tibetano, desarrollado por J. Moore (usuario `billingsmoore`) como parte del trabajo "Syllable- and Word-Level Evaluation of Tibetan OCR" (arXiv:2611.21303, 2026). Se trata de un fine-tuning completo de `microsoft/trocr-small-stage1` (arquitectura vision-encoder-decoder DeiT-Small + decodificador de 6 capas) con 28,7 millones de parámetros, en el que el vocabulario de subpalabras del decodificador se sustituye por un vocabulario de caracteres tibetanos.

El modelo está entrenado conjuntamente sobre dos corpus del Buddhist Digital Resource Center (BDRC): KhyentseWangpo (tipografía moderna) y Karmapa8 (impresión xilográfica), con 34.648 líneas de entrenamiento y 3.852 de test, particionadas por página fuente para evitar fuga de datos. Es relevante porque aborda un escenario de muy bajos recursos (tibetano, escritura con segmentación silábica no trivial) y publica métricas a nivel de carácter, sílaba y palabra (CER, SER, BoTok-SWER, BERT-SWER, Gem-SWER) con intervalos de confianza bootstrap, algo poco habitual en OCR de lenguas minoritarias. Forma parte de una colección de 32 checkpoints que cubren nueve configuraciones de reconocedor y siete condiciones de escritura.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-encoder-decoder (TrOCR-small: encoder DeiT-Small + decoder de 6 capas) |
| Parametros totales | 28.730.496 (28,7 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de imagen a texto; entrada de imagen 384x384, secuencia de salida acotada por el decodificador) |
| Tipos de cuantizacion | 8-bit y 4-bit post-entrenamiento con bitsandbytes (`load_in_8bit`, `load_in_4bit` con cómputo fp16); sin pesos separados para cuantización |
| Idiomas soportados | Tibetano (`bo`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`model.safetensors`) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura TrOCR-small: un encoder de visión DeiT-Small que procesa la imagen redimensionada a 384x384 por el procesador del checkpoint base, y un decodificador transformer de 6 capas que genera la transcripción token a token. La innovación principal respecto al checkpoint base es la sustitución del vocabulario de subpalabras por un vocabulario de caracteres tibetanos: se redimensionan y reinicializan aleatoriamente `embed_tokens` y `output_projection`, manteniendo el resto de pesos. El fine-tuning es completo (no LoRA). El tokenizador es una clase propia, `TibetanCharTokenizer`, definida en `tokenizer.py` y con vocabulario en `char_vocab.json`.

El entrenamiento conjunto usa KhyentseWangpo (tipografía moderna) y Karmapa8 (xilografía), con split 90/10 agrupado por página fuente (34.648 líneas de train, 3.852 de test). Hiperparámetros: 8.000 pasos, warmup del 12,5 % (1.000 pasos), learning rate 3,75e-5, batch efectivo 32 (4 x 8 de acumulación de gradiente), optimizador AdamW con estados en 8 bits, semilla 42. El presupuesto de pasos se escala con el número de datasets para mantener aproximadamente constante el número de pasadas por ejemplo. No se menciona RLHF ni DPO (no aplica a OCR). Las configuraciones 8-bit y 4-bit del paper son cuantizaciones post-entrenamiento aplicadas en carga con bitsandbytes, no entrenamientos separados.

## Capacidades

- Reconocimiento óptico de caracteres en tibetano (`bo`) sobre imágenes de línea de texto, tanto tipografía moderna como xilografía.
- Salida de transcripción a nivel de carácter mediante vocabulario tibetano específico (no subpalabras multilingües).
- Evaluación publicada a nivel de carácter (CER), sílaba (SER, sobre sílabas delimitadas por tsheg) y palabra tras segmentación con `botok`, `KoichiYasuoka/tibetan-bert-base-upos` y Gemini 2.5 Flash Lite.
- Pipeline de `image-to-text` compatible con `transformers` y con endpoints del Hub (`endpoints_compatible`).
- No dispone de tool calling, function calling, modo de razonamiento, capacidades de agente, visión general más allá de OCR de línea, audio ni generación de texto libre.
- Multilingüismo: únicamente tibetano; no se reporta soporte de otras lenguas.

## Casos de uso

- Digitalización de canon budista tibetano en xilografía: el modelo está entrenado específicamente sobre Karmapa8 (impresión xilográfica) y puede transcribir líneas escaneadas de ediciones de bloque, un material con ruido de tinta y variabilidad tipográfica que los OCR genéricos no manejan.
- Procesamiento de ediciones tipográficas modernas: el componente KhyentseWangpo (tipografía moderna) permite transcribir reimpresiones y libros contemporáneos en tibetano con un único modelo conjunto, evitando mantener dos pipelines separados.
- Construcción de corpus de investigación en lenguas de bajos recursos: al ser un modelo de 28,7 M de parámetros con licencia Apache 2.0, se puede ejecutar en CPU o GPU modesta para generar transcripciones preliminares que luego se revisan manualmente, alimentando corpus para entrenar modelos de lenguaje en tibetano.
- Indexación y búsqueda de archivos monásticos: integrado en un pipeline de segmentación de líneas + OCR, permite generar texto buscable a partir de escaneos de la BDRC y habilitar búsqueda por sílaba o palabra sobre colecciones de decenas de miles de páginas.
- Evaluación comparativa de OCR tibetano: el checkpoint sirve como línea base reproducible (con `tibetan-wer` y los splits publicados) para comparar nuevos reconocedores frente a CRNN, Easter2.0, TrOCR-base y Qwen3-VL 4-bit QLoRA en las mismas siete condiciones de escritura.
- Despliegue en entornos con recursos limitados: la versión 8-bit reduce el uso de memoria con una degradación moderada (CER 0,2516 frente a 0,2407 en estándar), adecuada para servidores sin GPU dedicada o para procesamiento por lotes en CPU/GPU de gama baja.
- Extracción de texto para humanidades digitales: investigadores en estudios tibetanos pueden transcribir líneas de forma automática y usar las métricas por sílaba (SER) para decidir qué páginas requieren corrección humana prioritaria.

## Benchmarks y rendimiento

Resultados en el split de test (3.852 líneas), promediados macro por línea tras eliminar espacios al inicio y al final, con intervalos bootstrap del 95 % (10.000 remuestreos) entre corchetes. SER se calcula sobre sílabas delimitadas por tsheg; BoTok-SWER y BERT-SWER son tasas de error a nivel de palabra tras segmentación con `botok` y `KoichiYasuoka/tibetan-bert-base-upos`; Gem-SWER usa segmentación de Gemini 2.5 Flash Lite sobre un subconjunto aleatorio de 500 líneas. Tasas calculadas con el paquete `tibetan-wer`.

| Configuración | CER | SER | BoTok-SWER | BERT-SWER | Gem-SWER |
|---|---|---|---|---|---|
| standard | 0,2407 [0,2357, 0,2469] | 0,4869 [0,4792, 0,4957] | 0,6153 [0,6074, 0,6237] | 0,6601 [0,6534, 0,6671] | 1,1981 [1,0931, 1,3157] |
| 8-bit | 0,2516 [0,2466, 0,2578] | 0,5089 [0,5010, 0,5178] | 0,6393 [0,6312, 0,6481] | 0,6878 [0,6810, 0,6947] | 1,2884 [1,1608, 1,4351] |
| 4-bit | 0,6481 [0,6442, 0,6532] | 1,1430 [1,1363, 1,1510] | 1,2519 [1,2440, 1,2612] | 1,2773 [1,2696, 1,2852] | 1,7019 [1,5411, 1,8778] |

No se han publicado en la información disponible resultados comparativos frente a CRNN, Easter2.0, TrOCR-base o Qwen3-VL 4-bit QLoRA; el paper los incluye, pero sus cifras no aparecen en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo tiene 28,7 M de parámetros; en fp32 ocupa aproximadamente 115 MB de pesos, en fp16 unos 57 MB y en 8-bit unos 29 MB, más el overhead de activaciones del encoder DeiT-Small a 384x384 y del decodificador de 6 capas (del orden de cientos de MB en total).
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM libre es suficiente; funciona en GPUs de consumo como RTX 3060, RTX 4060 o RTX 4090 sin aprovechar su capacidad, y también en GPUs de datacenter (A100, H100) donde el cuello de botella será el preprocesado de imágenes, no el modelo.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU consumer moderna e incluso en iGPU con suficiente memoria compartida.
- Opciones de despliegue: `transformers` (pipeline `image-to-text`), endpoints del Hub; la cuantización 8-bit y 4-bit se aplica en carga con `bitsandbytes`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (son orientados a LLM y este es un modelo vision-encoder-decoder pequeño).
- Latencia y throughput estimados: no disponibles en la información proporcionada. El tamaño del modelo sugiere latencias de milisegundos por línea en GPU, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / entrada | Rendimiento OCR tibetano | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tibetan-ocr-khyentsewangpo-karmapa8-trocr-small (este) | 28,7 M | Imagen 384x384, salida de línea | CER 0,2407 (estándar) en el split de test del paper | Apache 2.0 | Hugging Face, safetensors |
| microsoft/trocr-small-stage1 (base) | ~62 M (TrOCR-small original) | Imagen 384x384 | No entrenado en tibetano; vocabulario de subpalabras latinas, no aplicable directamente | MIT (según el modelo base de Microsoft) | Hugging Face |
| TrOCR-base (variante del paper) | ~334 M (TrOCR-base original) | Imagen 384x384 | Resultados publicados en el paper, no en esta model card | No disponible en esta información | Colección Tibetan OCR de billingsmoore |
| CRNN / Easter2.0 (variantes del paper) | No disponible | Línea de texto | Resultados publicados en el paper, no en esta model card | No disponible en esta información | Colección Tibetan OCR de billingsmoore |
| Qwen3-VL 4-bit QLoRA (variante del paper) | No disponible | Multimodal general | Resultados publicados en el paper, no en esta model card | No disponible en esta información | Colección Tibetan OCR de billingsmoore |

Los cinco reconocedores del paper (CRNN, Easter2.0, TrOCR-small, TrOCR-base y Qwen3-VL 4-bit QLoRA) se evalúan en las mismas siete condiciones de escritura, pero las cifras concretas de los competidores no están en la información disponible.

## Limitaciones y advertencias

- Sesgo de dominio: entrenado solo con dos corpus del BDRC (tipografía moderna y xilografía de una tradición editorial concreta); el rendimiento puede degradarse en manuscritos, ortografías arcaicas, otras escuelas tipográficas o imágenes con iluminación irregular.
- Riesgo de alucinación: como todo modelo generativo de secuencia, puede producir caracteres o sílabas plausibles pero incorrectas, especialmente en líneas dañadas o con tinta borrosa; el CER del 24 % implica que aproximadamente uno de cada cuatro caracteres falla en el test estándar.
- Limitación de idioma: únicamente tibetano; no soporta otras lenguas ni transliteraciones Wylie/Latin.
- Limitación de formato: procesa líneas individuales redimensionadas a 384x384; no hace detección de líneas ni layout, por lo que requiere un paso previo de segmentación.
- Cuantización 4-bit muy degradada: el CER sube a 0,6481 y el SER a 1,1430, más del doble que en estándar; el 4-bit no es recomendable para producción. El 8-bit es aceptable (CER 0,2516) con una pérdida moderada.
- Restricciones de licencia: el modelo es Apache 2.0, pero el dataset Karmapa8 no declara licencia en su página y KhyentseWangpo es ODC-By v1.0; conviene revisar los términos de los datos antes de uso comercial de las transcripciones derivadas.
- Caveat de producción: las métricas de palabra dependen del segmentador elegido (BoTok, BERT o Gemini) y varían notablemente; Gem-SWER supera 1,0, lo que indica que la segmentación automática introduce más errores que el propio OCR en ese escenario.
- No se han publicado mediciones de latencia ni de throughput, y el checkpoint tiene solo 25 descargas y 0 likes en el Hub, por lo que carece de validación comunitaria amplia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/billingsmoore/tibetan-ocr-khyentsewangpo-karmapa8-trocr-small
- Paper: https://arxiv.org/abs/2611.21303
- Colección Tibetan OCR (32 checkpoints): https://huggingface.co/collections/billingsmoore/tibetan-ocr-6b297ea7e97adc100710d74d
- Código de entrenamiento e inferencia: https://huggingface.co/billingsmoore/tibetan-ocr-khyentsewangpo
- Dataset KhyentseWangpo: https://huggingface.co/datasets/BDRC/KhyentseWangpo
- Dataset Karmapa8: https://huggingface.co/datasets/BDRC/Karmapa8
- Modelo base: https://huggingface.co/microsoft/trocr-small-stage1
- Paquete de evaluación `tibetan-wer`: https://pypi.org/project/tibetan-wer/
- Segmentador BERT tibetano: https://huggingface.co/KoichiYasuoka/tibetan-bert-base-upos
