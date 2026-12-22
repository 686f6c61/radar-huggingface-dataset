# billingsmoore/tibetan-ocr-drutsa-betsug-crnn

## Resumen

`tibetan-ocr-drutsa-betsug-crnn` es un checkpoint de reconocimiento óptico de caracteres (OCR) para tibetano (བོད་ཡིག) en escritura manuscrita cursiva y semicursiva, desarrollado por J. Moore (usuario `billingsmoore`) como parte de un estudio de evaluación y benchmarking publicado en arXiv:2611.21303 ("Syllable- and Word-Level Evaluation of Tibetan OCR"). El modelo lee líneas individuales de texto tibetano a partir de imágenes y las transcribe a texto Unicode.

Se trata de una red CRNN (CNN + BiLSTM con decodificación CTC, siguiendo Shi et al., 2017) entrenada desde inicialización aleatoria, con 8,8 millones de parámetros. La única modificación respecto a la arquitectura original es el aumento de la altura de entrada a 64 px (frente a 32 px), necesario porque el tibetano apila hasta cuatro componentes glíficos en vertical. Las imágenes de línea se redimensionan a 64x2048 px.

El modelo es relevante porque el tibetano es un idioma de bajos recursos con escasez de modelos OCR públicos, y este checkpoint forma parte de una colección de 32 modelos que cubren nueve configuraciones de reconocedor (CRNN, Easter2.0, TrOCR-small, TrOCR-base en estándar/8 bits/4 bits, y Qwen3-VL 4 bits con QLoRA) y siete condiciones de escritura. El autor lo publica explícitamente como checkpoint de investigación para reproducir los resultados del estudio, no como modelo de producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN (CNN + BiLSTM + CTC) |
| Parametros totales | 8.787.870 (8,8 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (image-to-text; entrada de imagen 64x2048 px) |
| Tipos de cuantizacion | no disponible (checkpoint en safetensors de precisión completa) |
| Idiomas soportados | bo (tibetano) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`model.safetensors`) |

## Arquitectura y entrenamiento

La arquitectura es una CRNN clásica: extractor convolucional (CNN) seguido de capas recurrentes BiLSTM y decodificación CTC. Se entrena desde inicialización aleatoria, sin modelo base. La única desviación respecto a la publicación original de Shi et al. (2017) es la altura de entrada de 64 px en lugar de 32 px, para acomodar los apilamientos verticales de glifos tibetanos; las líneas se redimensionan a 64x2048 px.

El entrenamiento es conjunto sobre dos datasets de escritura manuscrita: Drutsa (cursiva) y Betsug (semicursiva), ambos curados por el Buddhist Digital Resource Center (BDRC) y publicados por OpenPecha. Cada dataset se divide 90/10 agrupando por página de origen, de modo que ninguna página aporta líneas a ambos splits. El conjunto total es de 54.601 líneas de entrenamiento y 6.077 de test. El presupuesto de pasos se escala con el número de datasets para mantener aproximadamente constante el número de pasadas sobre cada ejemplo. Hiperparámetros: 8.000 pasos, warmup del 12,5 % (1.000 pasos), learning rate 1e-3, batch efectivo de 128 (16 x 8 de acumulación de gradiente), semilla 42. No se menciona RLHF ni DPO (no aplica a un modelo OCR).

## Capacidades

- Reconocimiento de texto tibetano manuscrito cursivo (Drutsa) y semicursivo (Betsug) en imágenes de línea individual.
- Transcripción image-to-text con decodificación CTC voraz (greedy) y vocabulario de caracteres en `ctc_vocab.json` (blank = 0).
- Manejo de apilamientos verticales de hasta cuatro componentes glíficos gracias a la entrada de 64 px de altura.
- Salida en Unicode tibetano, evaluable a nivel de carácter (CER), sílaba delimitada por tsheg (SER) y palabra tras segmentación (SWER).
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni visión general: es un reconocedor de líneas especializado.
- Capacidad multilingüe: únicamente tibetano (`bo`).

## Casos de uso

- Digitalización de manuscritos budistas tibetanos: transcripción de líneas escaneadas de colecciones como las del BDRC, aprovechando que el modelo está entrenado específicamente sobre las escrituras cursiva y semicursiva de esos corpus.
- Reproducción y verificación de resultados de investigación: el checkpoint permite recalcular el CER (0,0332) y el SER (0,0522) del estudio sobre el split de test de 6.077 líneas y comprobar las cifras publicadas.
- Línea base para experimentos de OCR tibetano: sirve como referencia CRNN de 8,8 M de parámetros frente a la que comparar modelos mayores como TrOCR o Qwen3-VL en condiciones de cuantización estándar, 8 bits y 4 bits.
- Evaluación de métricas a nivel de sílaba y palabra: al emitir texto Unicode limpio, se puede alimentar directamente a `tibetan-wer` para calcular SER, BoTok-SWER y BERT-SWER en pipelines de evaluación propios.
- Prototipado de pipelines de OCR para archivos con presupuesto de cómputo muy limitado: con 8,8 M de parámetros y 0,1 GB de repo, cabe en CPU o en GPU de gama baja para procesar lotes de líneas.
- Punto de partida para fine-tuning en nuevas manos o libros: el autor lo describe como base para trabajo posterior, útil para ajustar sobre un corpus propio tras evaluar el rendimiento en ese dominio.

## Benchmarks y rendimiento

Resultados declarados por el autor en el split de test (6.077 líneas), promediados por línea tras eliminar espacios iniciales y finales; intervalos de confianza bootstrap del 95 % (10.000 remuestreos) entre corchetes. SER se calcula sobre sílabas delimitadas por tsheg; BoTok-SWER y BERT-SWER son tasas de error a nivel de palabra tras segmentar con botok y con `KoichiYasuoka/tibetan-bert-base-upos`; Gem-SWER usa segmentación de Gemini 2.5 Flash Lite sobre un subconjunto aleatorio de 500 líneas. Las tasas se calculan con el paquete `tibetan-wer`.

| Configuracion | CER | SER | BoTok-SWER | BERT-SWER | Gem-SWER |
|---|---|---|---|---|---|
| CRNN | 0,0332 [0,0321; 0,0343] | 0,0522 [0,0502; 0,0543] | 0,0750 [0,0723; 0,0780] | 0,1467 [0,1420; 0,1516] | 0,4573 [0,3850; 0,5377] |

No se han publicado en la información disponible resultados comparativos de este checkpoint frente a las otras configuraciones del estudio (Easter2.0, TrOCR, Qwen3-VL); la model card remite a la colección de 32 checkpoints y al paper arXiv:2611.21303 para la comparación completa.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja. Con 8,8 M de parámetros en precisión completa (FP32), los pesos ocupan aproximadamente 35 MB; el repositorio completo pesa 0,1 GB. La memoria dominante será la de las activaciones de la CNN sobre imágenes de 64x2048 px, del orden de unos cientos de MB por lote pequeño.
- GPU recomendadas: cualquier GPU moderna sirve; no requiere A100 ni H100. Una RTX 4090, RTX 3090 o incluso una GPU consumer de gama media (RTX 3060, GTX 1660) es más que suficiente.
- Cabe en GPU consumer y también en CPU: al ser un modelo de 8,8 M de parámetros, la inferencia en CPU es viable para procesar lotes de líneas.
- Opciones de despliegue: el checkpoint se carga con `safetensors.torch.load_file` en la clase definida en `crnn.py`, que importa `src.config` del código del estudio. No se indica soporte para vLLM, llama.cpp, Ollama ni TGI (no aplica a una CRNN). El script de inferencia de líneas (`inference.py`) con el preprocesado y la decodificación voraz del paper está en el repositorio `billingsmoore/tibetan-ocr-khyentsewangpo`.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tibetan-ocr-drutsa-betsug-crnn | 8,8 M | imagen 64x2048 px | CER 0,0332; SER 0,0522 (test propio) | Apache 2.0 | Hugging Face |
| Easter2.0 (configuración del estudio) | no disponible | no disponible | no disponible en la información | no disponible | en la colección del estudio |
| TrOCR-small (configuración del estudio) | no disponible | no disponible | no disponible en la información | no disponible | en la colección del estudio |
| TrOCR-base (configuración del estudio) | no disponible | no disponible | no disponible en la información | no disponible | en la colección del estudio |
| Qwen3-VL 4-bit QLoRA (configuración del estudio) | no disponible | no disponible | no disponible en la información | no disponible | en la colección del estudio |

Los modelos comparables pertenecen al mismo estudio (colección "Tibetan OCR" de `billingsmoore`), pero la información proporcionada no incluye sus cifras de rendimiento ni sus fichas técnicas. No se dispone de datos de otros modelos OCR tibetanos públicos para comparar.

## Limitaciones y advertencias

- Checkpoint de investigación, no modelo de producción: el propio autor advierte que fue entrenado para un estudio de evaluación y benchmarking, no para ser el mejor OCR tibetano disponible.
- Rendimiento dependiente del dominio: las cifras (CER 0,0332, SER 0,0522) corresponden al split de test del estudio; se deben esperar más errores en otros libros, manos, escrituras o escaneos.
- Entrada restringida a líneas individuales de 64x2048 px: no procesa páginas completas ni layout complejo; requiere un paso previo de segmentación de líneas.
- Solo tibetano (`bo`): no cubre otros idiomas ni escrituras.
- Métricas no verificadas: los resultados del `model-index` figuran con `verified: false`, es decir, declarados por el autor sin verificación independiente.
- Riesgo de alucinación: como todo OCR generativo con CTC, puede producir transcripciones plausibles pero incorrectas en glifos ambiguos o imágenes de baja calidad; se recomienda revisión humana en digitalización patrimonial.
- Restricciones de licencia: el modelo es Apache 2.0, pero los datasets de entrenamiento (OCR-Drutsa y OCR-Betsug) están bajo Open Data Commons Attribution License (ODC-By) v1.0, que exige atribución al Buddhist Digital Resource Center (BDRC) y OpenPecha.
- Dependencia de código externo: `crnn.py` importa `src.config` del código del estudio para la altura de entrada por defecto de 64 px, lo que complica el despliegue aislado sin ese repositorio.
- Sesgos conocidos: no disponibles en la información proporcionada; cabe esperar sesgo hacia las manos y condiciones de escaneo presentes en Drutsa y Betsug.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/billingsmoore/tibetan-ocr-drutsa-betsug-crnn
- Paper: https://arxiv.org/abs/2611.21303 (J. Moore y P. Lauren, "Syllable- and Word-Level Evaluation of Tibetan OCR", 2026)
- Colección Tibetan OCR (32 checkpoints): https://huggingface.co/collections/billingsmoore/tibetan-ocr-6b297ea7e97adc100710d74d
- Código de entrenamiento e inferencia: https://huggingface.co/billingsmoore/tibetan-ocr-khyentsewangpo
- Dataset OCR-Drutsa: https://huggingface.co/datasets/openpecha/OCR-Drutsa
- Dataset OCR-Betsug: https://huggingface.co/datasets/openpecha/OCR-Betsug
- Paquete de métricas `tibetan-wer`: https://pypi.org/project/tibetan-wer/
- Segmentador BERT tibetano: https://huggingface.co/KoichiYasuoka/tibetan-bert-base-upos
