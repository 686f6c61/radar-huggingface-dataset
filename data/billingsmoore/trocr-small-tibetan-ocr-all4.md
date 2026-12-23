# billingsmoore/trocr-small-tibetan-ocr-all4

## Resumen

TrOCR-small Tibetan OCR (all4) es un modelo de reconocimiento óptico de caracteres a nivel de línea para tibetano impreso y manuscrito, desarrollado por billingsmoore. Parte del checkpoint `microsoft/trocr-small-stage1` (encoder DeiT-Small más decoder de 6 capas) y se ha ajustado completamente con un vocabulario de caracteres tibetanos que sustituye al vocabulario de subpalabras original. El resultado es un modelo de 28,7 millones de parámetros, con pesos en safetensors y licencia Apache 2.0.

Su relevancia radica en que el tibetano es un idioma de bajos recursos con escasez de modelos OCR públicos. Este checkpoint se entrena de forma conjunta sobre cuatro corpus distintos (tipografía moderna, xilografía, cursiva y semicursiva), lo que permite cubrir múltiples estilos de escritura con un solo modelo. El autor publica además métricas a nivel de sílaba y palabra (CER, SER, BoTok-SWER, BERT-SWER y Gem-SWER) en el artículo arXiv:2611.21303, lo que facilita la comparación rigurosa con futuros modelos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-encoder-decoder (DeiT-Small + decoder de 6 capas, TrOCR) |
| Parametros totales | 28.752.512 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (entrada de imagen a 384x384; salida a nivel de línea) |
| Tipos de cuantizacion | fp32/fp16 estándar; 8-bit y 4-bit vía bitsandbytes en carga |
| Idiomas soportados | tibetano (bo) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura TrOCR: un encoder visual DeiT-Small que procesa la imagen de la línea de texto (redimensionada a 384x384 por el procesador del checkpoint base) y un decoder transformer de 6 capas que genera la transcripción carácter a carácter. Antes del ajuste fino se reemplaza el vocabulario de subpalabras del decoder por un vocabulario de caracteres tibetanos, reinicializando aleatoriamente `embed_tokens` y `output_projection` y conservando el resto de pesos.

El entrenamiento se realizó de forma conjunta sobre cuatro datasets: KhyentseWangpo (tipografía moderna), Karmapa8 (xilografía), OCR-Drutsa (cursiva) y OCR-Betsug (semicursiva). Cada dataset se dividió 90/10 agrupando por página de origen para evitar fugas entre particiones, resultando en 89.249 líneas de entrenamiento y 9.929 de test. Se ejecutaron 16.000 pasos con warmup del 12,5 % (2.000 pasos), learning rate de 3,75e-5, batch efectivo de 32 (4 x 8 de acumulación de gradiente) y optimizador AdamW en 8 bits, con semilla 42. El presupuesto de pasos se escaló con el número de datasets para mantener aproximadamente constante el número de pasadas por ejemplo. No se menciona RLHF ni DPO.

## Capacidades

- Reconocimiento óptico de caracteres a nivel de línea en tibetano, tanto impreso como manuscrito.
- Cobertura de cuatro estilos de escritura: tipografía moderna, xilografía, cursiva y semicursiva.
- Generación de texto carácter a carácter mediante decodificación greedy (según el script de inferencia del autor).
- Evaluación a nivel de sílaba y de palabra mediante métricas específicas del tibetano (SER, BoTok-SWER, BERT-SWER, Gem-SWER).
- No dispone de tool calling, function calling, capacidades de agente, razonamiento multi-paso ni modo thinking.
- No es multilingüe: está especializado exclusivamente en tibetano.

## Casos de uso

- Digitalización de canon budista tibetano: el modelo transcribe líneas de xilografías (Karmapa8) y textos tipografiados (KhyentseWangpo) con un CER de 0,2115, adecuado para pipelines de preservación documental donde se requiere procesar grandes volúmenes de páginas escaneadas.
- Reconocimiento de manuscritos cursivos y semicursivos: al haberse entrenado sobre OCR-Drutsa y OCR-Betsug, puede emplearse en la transcripción de documentos históricos manuscritos que otros OCR genéricos no cubren.
- Construcción de corpus para investigación lingüística: las métricas a nivel de sílaba (SER) y palabra (BoTok-SWER, BERT-SWER) permiten integrar el modelo en flujos de anotación y evaluación de corpus tibetanos.
- Benchmarking de OCR tibetano: el autor publica los outputs de test en `billingsmoore/tibetan-ocr-eval-outputs`, por lo que el modelo sirve como línea base reproducible para comparar nuevos sistemas.
- Despliegue en entornos con recursos limitados: con 28,7 millones de parámetros y un repo de 0,1 GB, cabe en GPU de consumo y puede ejecutarse en CPU para procesamiento por lotes de digitalizaciones.
- Integración en aplicaciones de lectura asistida: al ser un modelo de 384x384 por línea y generación carácter a carácter, puede incrustarse en herramientas de consulta de textos tibetanos escaneados con latencia baja.
- Evaluación de cuantización en producción: el autor proporciona configuraciones de 8 y 4 bits vía bitsandbytes, útiles para medir el impacto de la cuantización en precisión (CER 0,2174 en 8 bits frente a 0,6531 en 4 bits).

## Benchmarks y rendimiento

Resultados declarados por el autor en el split de test (9.929 líneas), con intervalos de confianza bootstrap del 95 % entre corchetes:

| Configuracion | CER | SER | BoTok-SWER | BERT-SWER | Gem-SWER |
|---|---|---|---|---|---|
| standard | 0,2115 [0,2063, 0,2166] | 0,3546 [0,3497, 0,3596] | 0,4444 [0,4391, 0,4498] | 0,5152 [0,5099, 0,5204] | 0,9812 [0,8777, 1,1058] |
| 8-bit | 0,2174 [0,2121, 0,2226] | 0,3644 [0,3595, 0,3694] | 0,4572 [0,4519, 0,4626] | 0,5276 [0,5223, 0,5327] | 0,9817 [0,8941, 1,0784] |
| 4-bit | 0,6531 [0,6468, 0,6594] | 1,1225 [1,1173, 1,1281] | 1,1037 [1,0993, 1,1082] | 1,1128 [1,1054, 1,1204] | 1,5870 [1,4293, 1,7714] |

No se han publicado en la información disponible resultados comparativos frente a otros modelos en estos mismos benchmarks.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (28,7 millones de parámetros), aproximadamente 60 MB en fp16; las configuraciones de 8 y 4 bits reducen aún más el consumo.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM es suficiente; no requiere A100 ni H100. Funciona en RTX 4090, RTX 3060, T4 y GPUs integradas.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU consumer, e incluso en CPU para procesamiento por lotes.
- Opciones de despliegue: transformers (librería nativa), con cuantización vía bitsandbytes (`BitsAndBytesConfig` con `load_in_8bit=True` o `load_in_4bit=True` con cómputo en fp16). No se mencionan vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| billingsmoore/trocr-small-tibetan-ocr-all4 | 28,7 M | no disponible (imagen 384x384) | Apache 2.0 | Hugging Face |
| microsoft/trocr-small-stage1 | no disponible en la información | no disponible | no disponible en la información | Hugging Face |
| Otros modelos OCR tibetanos | no disponible | no disponible | no disponible | no disponible |

El único comparable directo identificado es el checkpoint base `microsoft/trocr-small-stage1`, del que este modelo deriva por ajuste fino. No se dispone de datos de rendimiento de ese checkpoint en tibetano ni de otros modelos OCR tibetanos en la información proporcionada.

## Limitaciones y advertencias

- El modelo está especializado exclusivamente en tibetano; no debe esperarse rendimiento en otros idiomas.
- La cuantización a 4 bits degrada gravemente la precisión: el CER sube de 0,2115 a 0,6531 y el SER de 0,3546 a 1,1225, por lo que no se recomienda para producción.
- El rendimiento en segmentación de palabras es limitado: el BoTok-SWER de 0,4444 y el BERT-SWER de 0,5152 indican errores frecuentes a nivel de palabra, aunque el CER sea moderado.
- Gem-SWER alcanza 0,9812, lo que sugiere una discrepancia muy alta frente a la segmentación de Gemini 2.5 Flash Lite; debe interpretarse con cautela.
- Riesgo de alucinación en líneas con ruido, manchas o escritura muy degradada: al ser un modelo generativo carácter a carácter, puede producir transcripciones plausibles pero incorrectas.
- El modelo opera a nivel de línea; no realiza detección ni segmentación de líneas por sí mismo.
- Licencia Apache 2.0: permite uso comercial, pero los datasets de entrenamiento tienen licencias propias (ODC-By v1.0 para tres de ellos; Karmapa8 sin licencia declarada en su página), lo que conviene revisar antes de usos comerciales.
- Los resultados de benchmarks están declarados por el autor y marcados como no verificados (`verified: false`).
- No se han publicado datos de sesgos conocidos ni de latencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/billingsmoore/trocr-small-tibetan-ocr-all4
- Artículo: https://arxiv.org/abs/2611.21303
- Outputs de evaluación: https://huggingface.co/datasets/billingsmoore/tibetan-ocr-eval-outputs
- Colección Tibetan OCR: https://huggingface.co/collections/billingsmoore/tibetan-ocr-6b297ea7e97adc100710d74d
- Código de entrenamiento e inferencia: https://huggingface.co/billingsmoore/tibetan-ocr-khyentsewangpo-bundle
- Dataset BDRC/KhyentseWangpo: https://huggingface.co/datasets/BDRC/KhyentseWangpo
- Dataset BDRC/Karmapa8: https://huggingface.co/datasets/BDRC/Karmapa8
- Dataset openpecha/OCR-Drutsa: https://huggingface.co/datasets/openpecha/OCR-Drutsa
- Dataset openpecha/OCR-Betsug: https://huggingface.co/datasets/openpecha/OCR-Betsug
- Paquete tibetan-wer: https://pypi.org/project/tibetan-wer/
- Modelo base: https://huggingface.co/microsoft/trocr-small-stage1
