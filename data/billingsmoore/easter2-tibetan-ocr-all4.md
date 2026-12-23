# billingsmoore/easter2-tibetan-ocr-all4

## Resumen

Easter2.0 Tibetan OCR all4 es un modelo de reconocimiento óptico de caracteres (OCR) a nivel de línea para texto tibetano impreso y manuscrito, desarrollado por billingsmoore (Jacob Moore) en el marco de un estudio sobre evaluación de OCR tibetano a nivel de sílaba y palabra. Se trata de una reimplementación de la arquitectura Easter2.0 (convoluciones 1D con squeeze-and-excitation y decodificación CTC) entrenada desde inicialización aleatoria, sin aumento de datos TACo ni pérdida CTC ponderada, con el objetivo de que los modelos CTC del estudio compartan un procedimiento de entrenamiento único.

El modelo resuelve un problema de bajos recursos: el OCR de tibetano, una lengua con recursos limitados y múltiples estilos de escritura (tipografía moderna, xilografía, cursiva y semicursiva). Con solo 6,2 millones de parámetros, ofrece una alternativa ligera y desplegable en hardware modesto. Su relevancia actual radica en que se entrena conjuntamente sobre cuatro corpus distintos (KhyentseWangpo, Karmapa8, Drutsa y Betsug) y publica métricas de evaluación detalladas a nivel de carácter, sílaba y palabra, algo poco común en OCR de lenguas de bajos recursos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN 1D con squeeze-and-excitation y decodificación CTC (Easter2.0) |
| Parametros totales | 6.205.973 (≈6,2 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrada de imagen de línea fijada a 64x2048 px) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | tibetano (bo) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`model.safetensors`) |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura Easter2.0, basada en convoluciones 1D con bloques de squeeze-and-excitation y una cabeza de decodificación CTC (Connectionist Temporal Classification). Las imágenes de línea se redimensionan a 64x2048 píxeles. El modelo se entrena desde inicialización aleatoria (sin modelo base), con 16.000 pasos, warmup del 12,5 % (2.000 pasos), tasa de aprendizaje 1e-3, tamaño de lote efectivo de 128 (16 x 8 de acumulación de gradiente) y semilla 42. No se emplean el aumento de datos TACo ni la pérdida CTC ponderada de la implementación original, para homogeneizar el procedimiento con los demás modelos CTC del estudio.

El entrenamiento es conjunto sobre cuatro corpus: KhyentseWangpo (tipografía moderna), Karmapa8 (xilografía), Drutsa (manuscrito cursivo) y Betsug (manuscrito semicursivo). Cada conjunto se divide 90/10 agrupado por página de origen para evitar fuga de información entre particiones, resultando en 89.249 líneas de entrenamiento y 9.929 líneas de test. El presupuesto de pasos se escala con el número de conjuntos para mantener aproximadamente constante el número de pasadas sobre cada ejemplo.

## Capacidades

- Reconocimiento óptico de caracteres a nivel de línea para tibetano impreso (tipografía moderna y xilografía) y manuscrito (cursivo y semicursivo).
- Decodificación CTC voraz (greedy) sobre secuencias de caracteres.
- Manejo de un vocabulario de caracteres tibetanos definido en `ctc_vocab.json` (con blank = 0).
- Salida de texto plano por línea de imagen, sin formato estructurado.
- No dispone de soporte de tool calling, agentes, razonamiento multi-paso ni capacidades multimodales más allá de la lectura de imágenes de línea.
- Capacidad multilingüe limitada al tibetano (código `bo`).
- No dispone de modo de razonamiento (thinking) ni de visión general más allá del OCR.

## Casos de uso

- Digitalización de textos budistas tibetanos en xilografía: el modelo puede procesar líneas de Karmapa8 y corpus similares para generar transcripciones, aprovechando su entrenamiento específico en xilografía y su bajo coste computacional.
- Transcripción de manuscritos cursivos y semicursivos: aplicable a colecciones de Drutsa y Betsug, donde el modelo ha sido entrenado conjuntamente y mantiene métricas de error bajas (CER 0,032 en el conjunto conjunto).
- Procesamiento por lotes en pipelines de digitalización de archivos: con 6,2 M de parámetros, puede ejecutarse en CPU o GPU de gama baja para procesar miles de líneas por hora en proyectos de preservación documental.
- Evaluación comparativa de OCR tibetano: el modelo sirve como referencia CTC en estudios académicos, dado que publica métricas a nivel de sílaba (SER) y palabra (BoTok-SWER, BERT-SWER, Gem-SWER) con intervalos de confianza bootstrap.
- Integración en herramientas de edición de corpus tibetanos: al exportar `ctc_vocab.json` y la definición en `easter2.py`, los desarrolladores pueden incorporar el modelo en flujos de anotación asistida de líneas.
- Investigación en lenguas de bajos recursos: el modelo y su procedimiento de entrenamiento documentado permiten reproducir experimentos y comparar arquitecturas CTC frente a otras alternativas en tibetano.
- Despliegue en entornos con recursos limitados: su tamaño reducido permite ejecutarlo en dispositivos sin GPU dedicada, útil para proyectos de campo o digitalización descentralizada.

## Benchmarks y rendimiento

Resultados declarados por el autor en el split de test (9.929 líneas), promediados macro por línea tras eliminar espacios iniciales y finales; intervalos bootstrap del 95 % (10.000 remuestreos) entre corchetes:

| Configuración | CER | SER | BoTok-SWER | BERT-SWER | Gem-SWER |
|---|---|---|---|---|---|
| Easter2.0 | 0,0320 [0,0305; 0,0338] | 0,0546 [0,0524; 0,0569] | 0,0768 [0,0740; 0,0796] | 0,1305 [0,1268; 0,1343] | 0,4103 [0,3449; 0,4841] |

SER se calcula sobre sílabas delimitadas por tsheg; BoTok-SWER y BERT-SWER son tasas de error a nivel de palabra tras segmentación con botok y `KoichiYasuoka/tibetan-bert-base-upos`, respectivamente; Gem-SWER usa segmentación de Gemini 2.5 Flash Lite sobre un subconjunto aleatorio de 500 líneas. Las tasas se calculan con el paquete `tibetan-wer`. No se han publicado resultados de benchmarks comparativos con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precisión completa (6,2 M de parámetros, ≈25 MB en fp32), más el espacio de activaciones para imágenes de 64x2048 px.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es sobrada; también funciona en GPUs de gama baja o integradas.
- Cabe en GPU consumer y en CPU: sí, en cualquier GPU consumer y en CPU con tiempos de inferencia razonables para procesamiento por lotes.
- Opciones de despliegue: carga directa con `safetensors.torch.load_file` en la clase de `easter2.py`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (el modelo no es un LLM y no usa esos formatos).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone de datos comparativos con otros modelos de OCR tibetano en la información proporcionada. El estudio de referencia (arXiv:2611.21303) evalúa varios modelos CTC, pero los resultados de esos modelos no se incluyen en la ficha.

| Modelo | Parámetros | Contexto | CER (all4) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Easter2.0 Tibetan OCR all4 | 6,2 M | no disponible | 0,0320 | Apache 2.0 | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: el modelo se entrena exclusivamente con cuatro corpus concretos (KhyentseWangpo, Karmapa8, Drutsa, Betsug), por lo que su rendimiento puede degradarse en otros estilos caligráficos, épocas o calidades de escaneo no representados.
- Riesgo de alucinación: al ser un modelo CTC de OCR, puede producir caracteres espurios o sustituciones en imágenes de baja calidad, con errores especialmente visibles en la segmentación de palabras (Gem-SWER de 0,4103 indica alta sensibilidad a la segmentación).
- Limitaciones de contexto o idioma: solo soporta tibetano (`bo`); no reconoce otros idiomas ni texto mixto. La entrada está fijada a imágenes de línea de 64x2048 px, lo que limita el procesamiento de líneas muy largas o de resoluciones atípicas.
- Restricciones de licencia: el modelo es Apache 2.0, pero los datos de entrenamiento incluyen Karmapa8, cuya página de dataset no declara licencia, lo que puede afectar a la redistribución o uso comercial de derivados.
- Caveats para producción: la decodificación es voraz (greedy), sin modelo de lenguaje externo; para mejorar la precisión en producción podría requerirse post-procesado o corrección con un LM tibetano. El modelo no incluye cuantización documentada ni scripts de despliegue estándar (vLLM, Ollama), por lo que la integración requiere cargar manualmente los pesos con safetensors.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/billingsmoore/easter2-tibetan-ocr-all4
- Paper: https://arxiv.org/abs/2611.21303
- Paper de referencia de Easter2.0 (Chaudhary & Bali, 2022): https://arxiv.org/abs/2205.14879
- Salidas de evaluación: https://huggingface.co/datasets/billingsmoore/tibetan-ocr-eval-outputs
- Colección de checkpoints de OCR tibetano: https://huggingface.co/collections/billingsmoore/tibetan-ocr-6b297ea7e97adc100710d74d
- Código de entrenamiento e inferencia: https://huggingface.co/billingsmoore/tibetan-ocr-khyentsewangpo-bundle
- Dataset KhyentseWangpo: https://huggingface.co/datasets/BDRC/KhyentseWangpo
- Dataset Karmapa8: https://huggingface.co/datasets/BDRC/Karmapa8
- Dataset OCR-Drutsa: https://huggingface.co/datasets/openpecha/OCR-Drutsa
- Dataset OCR-Betsug: https://huggingface.co/datasets/openpecha/OCR-Betsug
- Paquete `tibetan-wer`: https://pypi.org/project/tibetan-wer/
