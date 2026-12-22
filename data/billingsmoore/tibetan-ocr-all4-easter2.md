# billingsmoore/tibetan-ocr-all4-easter2

## Resumen

`billingsmoore/tibetan-ocr-all4-easter2` es un checkpoint de investigación de OCR para tibetano (བོད་ཡིག) basado en la arquitectura Easter2.0, un reconocedor de líneas de texto con convoluciones 1D, bloques squeeze-and-excitation y decodificación CTC. Lo publica el investigador J. Moore (usuario `billingsmoore`) como parte de un estudio de evaluación y benchmarking sobre OCR tibetano, y no como un modelo listo para producción.

El modelo se entrenó desde inicialización aleatoria sobre cuatro corpus de distinta naturaleza: KhyentseWangpo (tipografía moderna), Karmapa8 (impresión xilográfica), Drutsa (manuscrito cursivo) y Betsug (manuscrito semicursivo). Con 6,2 millones de parámetros, procesa imágenes de línea redimensionadas a 64x2048 píxeles y está pensado para verificar y reproducir los resultados del artículo asociado, que compara 32 checkpoints de nueve configuraciones de reconocedor (CRNN, Easter2.0, TrOCR-small/base y Qwen3-VL 4-bit QLoRA) en siete condiciones de escritura.

Su relevancia radica en que ofrece un punto de partida ligero y reproducible para una lengua de bajos recursos como el tibetano, con métricas a nivel de carácter, sílaba y palabra (CER, SER, BoTok-SWER, BERT-SWER y Gem-SWER) publicadas de forma transparente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Easter2.0: convoluciones 1D con squeeze-and-excitation y CTC |
| Parametros totales | 6.205.973 (6,2M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrada de imagen fija de 64x2048 px) |
| Tipos de cuantizacion | no disponible (checkpoint en precisión completa; el estudio evalúa versiones 8-bit y 4-bit de otros reconocedores) |
| Idiomas soportados | tibetano (bo) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`model.safetensors` + `ctc_vocab.json`) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Easter2.0 descrita por Chaudhary y Bali (2022): una red de convoluciones 1D con bloques squeeze-and-excitation y una capa de salida CTC para reconocimiento de secuencias. Se reimplementó sin aumento de datos TACo ni pérdida CTC ponderada, de modo que ambos modelos CTC del estudio compartieran un único procedimiento de entrenamiento. Las imágenes de línea se redimensionan a 64x2048 píxeles y el vocabulario de caracteres se guarda en `ctc_vocab.json` con el token blank en el índice 0.

El entrenamiento parte de inicialización aleatoria (sin modelo base) y se realizó de forma conjunta sobre los cuatro corpus: KhyentseWangpo, Karmapa8, OCR-Drutsa y OCR-Betsug. Cada conjunto se dividió 90/10 agrupando por página de origen para evitar fugas entre entrenamiento y test, resultando en 89.249 líneas de entrenamiento y 9.929 de test. El presupuesto de pasos se escaló con el número de datasets para mantener aproximadamente constante el número de pasadas por ejemplo. Se usaron 16.000 pasos con un 12,5% de warmup (2.000 pasos), learning rate de 1e-3, batch efectivo de 128 (16 x 8 de acumulación de gradiente) y semilla 42.

## Capacidades

- Reconocimiento óptico de caracteres (OCR) sobre imágenes de línea en tibetano, en tres condiciones de escritura: tipografía moderna, impresión xilográfica y manuscrito (cursivo y semicursivo).
- Salida a nivel de carácter mediante decodificación CTC voraz (greedy), con vocabulario de caracteres tibetanos definido en `ctc_vocab.json`.
- Evaluación a nivel de sílaba y palabra: el estudio define métricas SER, BoTok-SWER, BERT-SWER y Gem-SWER sobre la salida del modelo.
- Entrada de imagen de tamaño fijo (64x2048 px), adecuada para líneas de texto recortadas.
- No dispone de tool calling, function calling, modo agente, razonamiento multi-paso ni capacidades multimodales más allá de image-to-text.
- No soporta otros idiomas distintos del tibetano.

## Casos de uso

- Digitalización de canon budista tibetano: el modelo puede transcribir líneas de ediciones xilográficas (como las de Karmapa8) para alimentar corpus digitales de acceso abierto, aprovechando que se entrenó específicamente sobre ese tipo de impresión.
- Reconocimiento de manuscritos cursivos y semicursivos: útil para proyectos de preservación de textos tibetanos escritos a mano (Drutsa y Betsug), donde los OCR comerciales suelen fallar por falta de datos de entrenamiento.
- Línea base de investigación en OCR de bajos recursos: con 6,2M de parámetros y código de entrenamiento público, sirve como referencia reproducible para comparar nuevas arquitecturas o técnicas de aumento de datos en tibetano.
- Reproducción y auditoría de resultados científicos: el checkpoint permite verificar las métricas del artículo arXiv:2611.21303 (CER 0,0320; SER 0,0546) sobre el mismo split de test.
- Prototipado de pipelines de OCR en entornos con recursos limitados: al ser un modelo pequeño, puede ejecutarse en CPU o GPU de gama baja para validar ideas antes de invertir en modelos mayores como TrOCR o Qwen3-VL.
- Anotación asistida de corpus tibetanos: la transcripción automática de líneas puede acelerar la creación de datos etiquetados para entrenar futuros modelos, siempre que se revise manualmente dada su tasa de error.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre el split de test conjunto de los cuatro datasets (9.929 líneas), con intervalos de confianza bootstrap del 95% entre corchetes. Las métricas se calculan con el paquete `tibetan-wer`; SER se mide sobre sílabas delimitadas por tsheg, BoTok-SWER y BERT-SWER son tasas de error a nivel de palabra tras segmentación con botok y `KoichiYasuoka/tibetan-bert-base-upos`, y Gem-SWER usa segmentación con Gemini 2.5 Flash Lite sobre un subconjunto aleatorio de 500 líneas.

| Configuración | CER | SER | BoTok-SWER | BERT-SWER | Gem-SWER |
|---|---|---|---|---|---|
| Easter2.0 | 0,0320 [0,0305; 0,0338] | 0,0546 [0,0524; 0,0569] | 0,0768 [0,0740; 0,0796] | 0,1305 [0,1268; 0,1343] | 0,4103 [0,3449; 0,4841] |

No se han publicado en la información disponible resultados comparativos de este checkpoint frente a las otras configuraciones del estudio (CRNN, TrOCR-small/base, Qwen3-VL), aunque el artículo de referencia los recoge.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precisión completa (6,2M de parámetros, aproximadamente 25 MB de pesos en fp32) más el coste de activaciones de las convoluciones 1D sobre entradas de 64x2048 px.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es sobrada; también es viable en CPU para lotes pequeños.
- Cabe en GPU consumer y en hardware embebido; el cuello de botella es el preprocesado de imágenes, no la memoria.
- Opciones de despliegue: carga directa con `safetensors.torch.load_file` en la clase `easter2.py` incluida en el repo; el script de inferencia de líneas con el preprocesado del artículo y decodificación voraz está en `billingsmoore/tibetan-ocr-khyentsewangpo`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / entrada | CER (test conjunto) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Easter2.0 (este checkpoint) | 6,2M | Imagen 64x2048 px | 0,0320 | Apache 2.0 | Hugging Face |
| CRNN (mismo estudio) | no disponible | no disponible | no disponible en esta ficha | no disponible | Colección Tibetan OCR de billingsmoore |
| TrOCR-small (mismo estudio) | no disponible | no disponible | no disponible en esta ficha | no disponible | Colección Tibetan OCR de billingsmoore |
| TrOCR-base (mismo estudio) | no disponible | no disponible | no disponible en esta ficha | no disponible | Colección Tibetan OCR de billingsmoore |
| Qwen3-VL 4-bit QLoRA (mismo estudio) | no disponible | no disponible | no disponible en esta ficha | no disponible | Colección Tibetan OCR de billingsmoore |

El estudio compara nueve configuraciones de reconocedor en siete condiciones de escritura; los resultados de las alternativas no se incluyen en la información proporcionada, por lo que no se puede establecer una comparativa numérica completa.

## Limitaciones y advertencias

- Checkpoint de investigación, no de producción: el propio autor advierte que se entrenó para un estudio de evaluación y benchmarking y que debe evaluarse en datos propios antes de usarlo.
- Riesgo de alucinación y errores fuera de dominio: se esperan más errores en libros, manos, escrituras o escaneos distintos de los cuatro corpus de entrenamiento.
- Sesgo de dominio: el modelo solo cubre tipografía moderna, xilografía y dos estilos de manuscrito tibetano; otras variantes de escritura o calidad de escaneo no están representadas.
- Limitación de idioma: únicamente tibetano (bo); no reconoce otros idiomas ni texto mixto.
- Restricción de licencia de datos: el modelo es Apache 2.0, pero Karmapa8 no declara licencia en su página, lo que puede afectar a la redistribución de pesos entrenados con ese corpus.
- Entrada rígida: requiere imágenes de línea redimensionadas a 64x2048 px y un vocabulario de caracteres fijo (`ctc_vocab.json`); no es un OCR de página completa.
- Sin cuantizaciones publicadas: solo se distribuye el checkpoint en precisión completa; no hay versiones GGUF, ONNX ni cuantizadas listas para usar.
- Dependencia de código externo: `easter2.py` importa `src.config` del repositorio del estudio para la altura de entrada por defecto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/billingsmoore/tibetan-ocr-all4-easter2
- Artículo: J. Moore y P. Lauren, "Syllable- and Word-Level Evaluation of Tibetan OCR", arXiv:2611.21303, 2026: https://arxiv.org/abs/2611.21303
- Colección Tibetan OCR (32 checkpoints): https://huggingface.co/collections/billingsmoore/tibetan-ocr-6b297ea7e97adc100710d74d
- Código de entrenamiento e inferencia: https://huggingface.co/billingsmoore/tibetan-ocr-khyentsewangpo
- Dataset BDRC/KhyentseWangpo: https://huggingface.co/datasets/BDRC/KhyentseWangpo
- Dataset BDRC/Karmapa8: https://huggingface.co/datasets/BDRC/Karmapa8
- Dataset openpecha/OCR-Drutsa: https://huggingface.co/datasets/openpecha/OCR-Drutsa
- Dataset openpecha/OCR-Betsug: https://huggingface.co/datasets/openpecha/OCR-Betsug
- Paquete de métricas: https://pypi.org/project/tibetan-wer/
