# billingsmoore/tibetan-ocr-drutsa-betsug-easter2

## Resumen

Easter2.0 es un checkpoint de reconocimiento óptico de caracteres (OCR) para tibetano (བོད་ཡིག) entrenado sobre escritura manuscrita cursiva (Drutsa) y semicursiva (Betsug). Lo publica el investigador billingsmoore como parte de un estudio de evaluación y benchmarking sobre OCR tibetano (Moore y Lauren, arXiv:2611.21303, 2026), y no como un modelo de producción.

La arquitectura es Easter2.0 (convoluciones 1D con squeeze-and-excitation y decodificación CTC, según Chaudhary y Bali, 2022), reimplementada sin aumento de datos TACo ni pérdida CTC ponderada para que ambos modelos CTC del estudio compartan un mismo procedimiento de entrenamiento. El modelo tiene 6,2 millones de parámetros, se entrenó desde inicialización aleatoria y procesa imágenes de línea redimensionadas a 64x2048 píxeles.

Su relevancia radica en que el tibetano es un idioma de bajos recursos con escasez de modelos OCR públicos y reproducibles. Este checkpoint forma parte de un conjunto de 32 checkpoints que respaldan las nueve configuraciones de reconocedores del estudio (CRNN, Easter2.0, TrOCR-small y TrOCR-base en estándar/8-bit/4-bit, y Qwen3-VL 4-bit QLoRA) sobre siete condiciones de escritura, lo que permite verificar y reproducir los resultados del paper.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Easter2.0: convoluciones 1D con squeeze-and-excitation y CTC |
| Parametros totales | 6.194.174 (6,2 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (OCR de línea; entrada de imagen 64x2048 px) |
| Tipos de cuantizacion | no disponible (el estudio evalúa variantes estándar/8-bit/4-bit de otros reconocedores; este checkpoint se publica en precisión estándar) |
| Idiomas soportados | bo (tibetano) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`model.safetensors`) |

## Arquitectura y entrenamiento

Easter2.0 es una red de convoluciones 1D con bloques squeeze-and-excitation y cabeza CTC, entrenada desde inicialización aleatoria (sin modelo base). La reimplementación del estudio omite el aumento de datos TACo y la pérdida CTC ponderada del trabajo original para alinear el procedimiento con el otro modelo CTC evaluado. Las imágenes de línea se redimensionan a 64x2048 píxeles antes de la inferencia.

El entrenamiento se realizó de forma conjunta sobre Drutsa (manuscrito cursivo, `openpecha/OCR-Drutsa`) y Betsug (manuscrito semicursivo, `openpecha/OCR-Betsug`), ambos curados por el Buddhist Digital Resource Center (BDRC) y publicados por OpenPecha bajo licencia ODC-By v1.0. Cada conjunto se dividió 90/10 agrupando por página de origen para evitar fuga entre particiones, resultando en 54.601 líneas de entrenamiento y 6.077 de test. El presupuesto de pasos se escala con el número de conjuntos para mantener aproximadamente constante el número de pasadas por ejemplo. Hiperparámetros: 8.000 pasos, warmup del 12,5 % (1.000 pasos), learning rate 1e-3, batch efectivo de 128 (16 x 8 de acumulación de gradiente) y semilla 42.

## Capacidades

- Reconocimiento de texto tibetano manuscrito cursivo (Drutsa) y semicursivo (Betsug) a partir de imágenes de línea.
- Salida de secuencia de caracteres mediante decodificación CTC voraz (greedy), con vocabulario en `ctc_vocab.json` (blank = 0).
- Procesamiento de líneas de imagen redimensionadas a 64x2048 píxeles.
- Evaluación a nivel de carácter (CER), sílaba (SER) y palabra tras segmentación con botok y con `KoichiYasuoka/tibetan-bert-base-upos` (BoTok-SWER, BERT-SWER), además de segmentación con Gemini 2.5 Flash Lite (Gem-SWER).
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, visión general ni audio: es exclusivamente un reconocedor OCR de línea.

## Casos de uso

- Digitalización de manuscritos tibetanos cursivos y semicursivos: el modelo convierte imágenes de línea en texto tibetano con un CER de 0,0468 en el conjunto de test del estudio, adecuado para proyectos de preservación documental con revisión humana posterior.
- Reproducción de resultados de investigación: permite verificar las cifras del paper arXiv:2611.21303 sobre el conjunto Drutsa + Betsug, ya que el checkpoint y el código de inferencia son públicos.
- Punto de partida para fine-tuning: al ser un checkpoint de 6,2 M de parámetros entrenado desde cero, sirve como base para adaptar el reconocimiento a otras manos, libros o condiciones de escaneo con datos propios.
- Evaluación comparativa de reconocedores CTC: comparte procedimiento de entrenamiento con el modelo CRNN del estudio, lo que facilita comparaciones controladas entre arquitecturas.
- Pipeline de OCR en colecciones de bajos recursos: puede integrarse en flujos de digitalización de textos tibetanos donde no existen modelos comerciales específicos.
- Benchmarking de métricas a nivel de sílaba y palabra: el modelo se evaluó con métricas específicas del tibetano (SER, BoTok-SWER, BERT-SWER) y el paquete `tibetan-wer`, útil para estudios de evaluación lingüística.

## Benchmarks y rendimiento

Resultados declarados por el autor en el conjunto de test (6.077 líneas), promediados por línea tras eliminar espacios iniciales y finales, con intervalos bootstrap del 95 % (10.000 remuestreos) entre corchetes:

| Configuración | CER | SER | BoTok-SWER | BERT-SWER | Gem-SWER |
|---|---|---|---|---|---|
| Easter2.0 | 0,0468 [0,0455; 0,0483] | 0,0796 [0,0768; 0,0826] | 0,1129 [0,1091; 0,1168] | 0,1724 [0,1670; 0,1779] | 0,5544 [0,4846; 0,6282] |

SER se calcula sobre sílabas delimitadas por tsheg; Gem-SWER se evaluó sobre un subconjunto aleatorio de 500 líneas. No se han publicado en la información disponible resultados comparativos de otros modelos en esta misma tabla.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con 6,2 M de parámetros en precisión estándar (float32) el peso ocupa aproximadamente 25 MB, por lo que cabe en cualquier GPU consumer y en CPU.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU, RTX 3060, RTX 4090, A100 o H100 sin restricciones de memoria.
- Cabe en GPU consumer: sí, en cualquier GPU con al menos unos pocos cientos de MB libres, e incluso en CPU.
- Opciones de despliegue: carga directa con `safetensors.torch.load_file` en la clase de `easter2.py`; el script de inferencia (`inference.py`) con el preprocesamiento y la decodificación voraz del paper está en el repositorio `billingsmoore/tibetan-ocr-khyentsewangpo`. No se indica soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

El estudio del que forma parte este checkpoint evalúa nueve configuraciones de reconocedores (CRNN, Easter2.0, TrOCR-small y TrOCR-base en estándar/8-bit/4-bit, y Qwen3-VL 4-bit QLoRA) sobre siete condiciones de escritura, pero en la información disponible solo se publican los resultados de Easter2.0.

| Modelo | Parámetros | Contexto | CER (Drutsa+Betsug) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Easter2.0 (este checkpoint) | 6,2 M | no disponible | 0,0468 | Apache 2.0 | Hugging Face |
| CRNN (estudio) | no disponible | no disponible | no disponible | no disponible | colección Tibetan OCR |
| TrOCR-small / TrOCR-base (estudio) | no disponible | no disponible | no disponible | no disponible | colección Tibetan OCR |
| Qwen3-VL 4-bit QLoRA (estudio) | no disponible | no disponible | no disponible | no disponible | colección Tibetan OCR |

## Limitaciones y advertencias

- Es un checkpoint de investigación, no un modelo de producción: se publica para verificar y reproducir los resultados del estudio, no como el mejor OCR tibetano disponible.
- El rendimiento fuera del conjunto de test del estudio puede degradarse notablemente en otros libros, manos, escrituras o escaneos; el autor recomienda evaluarlo con datos propios antes de usarlo.
- Sesgos conocidos: no se documentan sesgos específicos en la información disponible, aunque el entrenamiento se limita a dos estilos de manuscrito (cursivo y semicursivo) y a las fuentes de BDRC/OpenPecha.
- Riesgo de alucinación: en OCR, el riesgo se manifiesta como sustituciones y omisiones de caracteres; el CER de 0,0468 implica que aproximadamente un 4,7 % de los caracteres son erróneos en el test del estudio.
- Limitación de idioma: solo tibetano (bo); no reconoce otros idiomas ni escrituras.
- Restricciones de licencia: el modelo es Apache 2.0, pero los datos de entrenamiento (OCR-Drutsa y OCR-Betsug) están bajo ODC-By v1.0, que exige atribución.
- Caveat de producción: el modelo procesa líneas individuales de 64x2048 px; no incluye detección de líneas ni segmentación de página, y la decodificación es CTC voraz sin modelo de lenguaje.
- Los resultados de benchmarks están declarados por el autor y marcados como no verificados (`verified: false`).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/billingsmoore/tibetan-ocr-drutsa-betsug-easter2
- Paper: https://arxiv.org/abs/2611.21303
- Colección Tibetan OCR (32 checkpoints): https://huggingface.co/collections/billingsmoore/tibetan-ocr-6b297ea7e97adc100710d74c
- Código de entrenamiento e inferencia: https://huggingface.co/billingsmoore/tibetan-ocr-khyentsewangpo
- Dataset OCR-Drutsa: https://huggingface.co/datasets/openpecha/OCR-Drutsa
- Dataset OCR-Betsug: https://huggingface.co/datasets/openpecha/OCR-Betsug
- Paquete de métricas `tibetan-wer`: https://pypi.org/project/tibetan-wer/
