# billingsmoore/crnn-tibetan-ocr-drutsa-betsug

## Resumen

CRNN para OCR de líneas de texto tibetano manuscrito en escritura cursiva (Drutsa) y semicursiva (Betsug), desarrollado por billingsmoore (Jacob Moore y Paula Lauren) en el marco del estudio "Syllable- and Word-Level Evaluation of Tibetan OCR" (arXiv:2611.21303, 2026). El modelo resuelve la transcripción automática de líneas manuscritas tibetanas, un escenario de bajos recursos donde los modelos genéricos de OCR rinden mal por la complejidad del silabario y el apilamiento vertical de glifos.

La arquitectura es una CRNN clásica (CNN + BiLSTM + CTC, Shi et al., 2017) entrenada desde inicialización aleatoria, con una única modificación respecto al diseño original: altura de entrada de 64 px en lugar de 32 px, porque el tibetano apila hasta cuatro componentes de glifo en vertical. Las líneas se redimensionan a 64x2048 px. Con 8,8 millones de parámetros y un tamaño de repositorio de 0,1 GB, es un modelo muy ligero, pensado como línea base reproducible y como referencia de evaluación en métricas a nivel de sílaba y palabra.

Su relevancia actual radica en que proporciona métricas de evaluación más informativas que el CER/WER estándar para tibetano (SER sobre sílabas delimitadas por tsheg, BoTok-SWER, BERT-SWER y Gem-SWER), junto con el código de entrenamiento e inferencia y los outputs de test publicados, lo que facilita la comparación con futuros modelos de OCR tibetano.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | CRNN (CNN + BiLSTM + CTC), Shi et al. 2017, con entrada de 64 px de altura |
| Parámetros totales | 8.787.870 (8,8 M) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (entrada de imagen fija de 64x2048 px por línea) |
| Tipos de cuantización | no disponible (pesos en safetensors, sin cuantizaciones publicadas) |
| Idiomas soportados | bo (tibetano) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`model.safetensors`, `state_dict`) + `ctc_vocab.json` |

## Arquitectura y entrenamiento

CRNN end-to-end para reconocimiento de secuencias basado en imagen: extractor convolucional seguido de BiLSTM y decodificación CTC con decodificación greedy. Se entrena desde inicialización aleatoria (sin modelo base), con 8.000 pasos, warmup del 12,5 % (1.000 pasos), learning rate de 1e-3, batch efectivo de 128 (16 x 8 de acumulación de gradiente) y semilla 42. La entrada se redimensiona a 64x2048 px, el doble de altura que la CRNN original, para acomodar el apilamiento vertical de glifos tibetanos.

El entrenamiento es conjunto sobre dos datasets de OpenPecha curados por el Buddhist Digital Resource Center: OCR-Drutsa (manuscrito cursivo) y OCR-Betsug (manuscrito semicursivo). Cada dataset se divide 90/10 agrupando por página de origen, de modo que ninguna página aporta líneas a ambos splits; el resultado son 54.601 líneas de entrenamiento y 6.077 de test. El presupuesto de pasos se escala con el número de datasets para mantener aproximadamente constante el número de pasadas sobre cada ejemplo. No se menciona RLHF, DPO ni ajuste fino posterior.

## Capacidades

- Reconocimiento óptico de caracteres (OCR) a nivel de línea sobre texto tibetano manuscrito cursivo (Drutsa) y semicursivo (Betsug).
- Salida de secuencia de caracteres mediante decodificación CTC greedy, con vocabulario en `ctc_vocab.json` (blank = 0).
- Manejo de glifos apilados verticalmente hasta cuatro componentes gracias a la altura de entrada de 64 px.
- Procesamiento de líneas de hasta 2048 px de ancho tras redimensionado.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, visión general ni audio: es un modelo especializado exclusivamente en OCR de líneas tibetanas.
- No dispone de modo de razonamiento ni etiquetas think.

## Casos de uso

- Digitalización de manuscritos budistas tibetanos: el modelo transcribe líneas de escritura cursiva y semicursiva de colecciones como las del BDRC, con un CER del 3,32 % en el conjunto de test, lo que lo hace adecuado para pipelines de digitalización masiva con revisión humana posterior.
- Línea base de evaluación para nuevos modelos de OCR tibetano: al publicar métricas a nivel de sílaba y palabra (SER, BoTok-SWER, BERT-SWER, Gem-SWER) y los outputs de test, sirve como referencia reproducible para comparar arquitecturas futuras.
- Investigación en OCR de bajos recursos: con solo 8,8 M de parámetros y entrenamiento desde cero, es un punto de partida económico para estudiar el efecto de la altura de entrada, el vocabulario CTC o el escalado de pasos en lenguas con silabarios complejos.
- Integración en herramientas de transcripción de bajo coste: su tamaño (0,1 GB de repositorio) permite desplegarlo en CPU o en GPU de gama baja para procesar lotes de líneas escaneadas en entornos con recursos limitados.
- Corpus lingüísticos y estudios filológicos: la transcripción automática de líneas manuscritas facilita la construcción de corpus anotados de tibetano para análisis de vocabulario, segmentación silábica y estudios de variantes de escritura.
- Verificación de calidad de digitalizaciones existentes: comparando la salida del modelo con transcripciones humanas se pueden detectar líneas mal escaneadas, recortadas o con escritura atípica que requieran revisión manual.

## Benchmarks y rendimiento

Resultados declarados por el autor en el split de test (6.077 líneas), macro-promediados por línea tras eliminar espacios iniciales y finales; intervalos bootstrap del 95 % (10.000 remuestreos) entre corchetes. SER se calcula sobre sílabas delimitadas por tsheg; BoTok-SWER y BERT-SWER son tasas de error a nivel de palabra tras segmentación con botok y con `KoichiYasuoka/tibetan-bert-base-upos`; Gem-SWER usa segmentación de Gemini 2.5 Flash Lite sobre un subconjunto aleatorio de 500 líneas. Las tasas se calculan con el paquete `tibetan-wer`. Las métricas están marcadas como no verificadas (`verified: false`) en el model-index.

| Configuración | CER | SER | BoTok-SWER | BERT-SWER | Gem-SWER |
|---|---|---|---|---|---|
| CRNN | 0.0332 [0.0321, 0.0343] | 0.0522 [0.0502, 0.0543] | 0.0750 [0.0723, 0.0780] | 0.1467 [0.1420, 0.1516] | 0.4573 [0.3850, 0.5377] |

No se han publicado en la información disponible resultados comparativos con otros modelos en esta tabla.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja, por debajo de 1 GB en fp32 dado el tamaño de 8,8 M de parámetros (unos 35 MB de pesos) más las activaciones de las líneas de 64x2048 px; no se han publicado mediciones exactas.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es sobrada; también funciona en CPU, aunque el throughput no está documentado.
- Cabe en GPU consumer: sí, en cualquier GPU con al menos unos pocos cientos de MB de VRAM, e incluso en CPU.
- Opciones de despliegue: el autor proporciona `crnn.py` (definición del modelo, que importa `src.config` del código del estudio) y un script `inference.py` con el preprocesado y la decodificación greedy del paper, dentro de `billingsmoore/tibetan-ocr-khyentsewangpo-bundle`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que además no aplican a un modelo de OCR de este tipo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se han publicado en la información disponible comparativas con modelos alternativos de OCR tibetano. El propio estudio define esta CRNN como línea base frente a la cual evaluar otros enfoques, pero los resultados de esos otros modelos no aparecen en la información proporcionada.

| Modelo | Parámetros | Contexto | CER (test) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CRNN Drutsa+Betsug (este modelo) | 8,8 M | no aplica (línea de 64x2048 px) | 0.0332 | Apache 2.0 | Hugging Face |
| Alternativas de OCR tibetano | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Entrenado exclusivamente con datos de Drutsa y Betsug; el rendimiento fuera de esos estilos de escritura (por ejemplo, escritura impresa u otros estilos manuscritos) no está documentado.
- El modelo procesa líneas individuales ya segmentadas; no incluye detección ni segmentación de líneas o páginas, que deben hacerse con un paso previo.
- La entrada está fijada a 64x2048 px tras redimensionado; líneas muy largas o con glifos muy pequeños pueden degradar la transcripción.
- Las métricas del model-index están marcadas como no verificadas (`verified: false`), por lo que conviene reproducirlas con los outputs publicados antes de usarlas como referencia en producción.
- Gem-SWER (0,4573) se calcula sobre solo 500 líneas y con intervalos de confianza amplios ([0.3850, 0.5377]); no es directamente comparable con las métricas sobre el test completo.
- La licencia del modelo es Apache 2.0, pero los datasets de entrenamiento (OCR-Drutsa y OCR-Betsug) están bajo ODC-By v1.0, que exige atribución; hay que respetar esa atribución en productos derivados.
- Riesgo de alucinación en el sentido de transcripciones incorrectas en líneas degradadas o atípicas; se recomienda revisión humana en flujos de digitalización patrimonial.
- No es un modelo de propósito general: no genera texto libre, no razona y no soporta instrucciones; solo transcribe imágenes de líneas tibetanas.
- El código `crnn.py` importa `src.config` del bundle del estudio para la altura de entrada por defecto de 64, por lo que la carga requiere ese contexto de código y no es autocontenida.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/billingsmoore/crnn-tibetan-ocr-drutsa-betsug
- Paper: https://arxiv.org/abs/2611.21303
- Outputs de evaluación en test: https://huggingface.co/datasets/billingsmoore/tibetan-ocr-eval-outputs (split `drutsa_betsug`, columna `crnn`)
- Colección de checkpoints de OCR tibetano: https://huggingface.co/collections/billingsmoore/tibetan-ocr-6b297ea7e97adc100710d74d
- Código de entrenamiento e inferencia: https://huggingface.co/billingsmoore/tibetan-ocr-khyentsewangpo-bundle
- Dataset OCR-Drutsa: https://huggingface.co/datasets/openpecha/OCR-Drutsa
- Dataset OCR-Betsug: https://huggingface.co/datasets/openpecha/OCR-Betsug
- Paquete `tibetan-wer`: https://pypi.org/project/tibetan-wer/
- Segmentador BERT usado en la evaluación: https://huggingface.co/KoichiYasuoka/tibetan-bert-base-upos
