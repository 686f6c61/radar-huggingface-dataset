# billingsmoore/tibetan-ocr-khyentsewangpo

## Resumen

El repositorio `billingsmoore/tibetan-ocr-khyentsewangpo` es un paquete de cinco checkpoints para reconocimiento óptico de caracteres (OCR) a nivel de línea sobre tibetano impreso en tipografía moderna. Lo publica el investigador J. Moore (usuario `billingsmoore`) junto a P. Lauren en el artículo "Syllable- and Word-Level Evaluation of Tibetan OCR" (arXiv:2611.21303), y reúne en un único repositorio las implementaciones y los pesos del banco de pruebas descrito en dicho trabajo.

El paquete agrupa tres familias de arquitectura claramente diferenciadas: dos modelos CTC puramente convolucionales-recurrentes (una CRNN con CNN + BiLSTM + CTC y un port a PyTorch de Easter2.0), dos ajustes completos de TrOCR (`trocr-small` y `trocr-base`, inicializados desde `microsoft/trocr-small-stage1` y `microsoft/trocr-base-stage1`) y un adaptador QLoRA de 4 bits sobre `Qwen/Qwen3-VL-2B-Instruct`. Todos se entrenaron y evaluaron sobre el conjunto `BDRC/KhyentseWangpo` con partición 90/10 por página: 12.172 líneas de entrenamiento y 1.355 de test.

Su relevancia radica en dos factores: por un lado, permite comparar enfoques muy distintos (CNN+BiLSTM+CTC frente a encoder-decoder VisionEncoderDecoder frente a VLM con adaptador LoRA) sobre el mismo corpus y con las mismas métricas; por otro, la CRNN alcanza un CER de 0,0018 y un SER de 0,0041, valores que la sitúan como referencia práctica para digitalización masiva de textos tibetanos con licencia MIT y ejecución en CPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Varias: CRNN (CNN + BiLSTM + CTC), Easter2.0 (port a PyTorch con CTC), TrOCR (VisionEncoderDecoderModel, small y base) y Qwen3-VL-2B con adaptador QLoRA de 4 bits |
| Parametros totales | No disponible de forma desglosada por checkpoint; el repositorio ocupa 1,4 GB |
| Parametros activos | No aplica (no son modelos MoE) |
| Longitud de contexto | No aplica: entrada de una línea de texto por imagen; los modelos CTC redimensionan cada línea a 64×2048 px y emiten como máximo unos 511 caracteres por línea |
| Tipos de cuantizacion | El adaptador Qwen3-VL-2B se distribuye en QLoRA de 4 bits; los checkpoints TrOCR permiten cargarse con `BitsAndBytesConfig` en 8 y 4 bits; los modelos CTC son de precisión completa |
| Idiomas soportados | Tibetano (`bo`) |
| Licencia | MIT |
| Formato de pesos | `safetensors` (los CTC guardan un `state_dict` para las clases de `code/src/models/`; TrOCR es un `VisionEncoderDecoderModel`); el paquete incluye vocabularios (`ctc_vocab.json` de 113 entradas, `char_vocab.json`), `meta.json` y `history.json` por modelo |

## Arquitectura y entrenamiento

El paquete cubre tres aproximaciones distintas al mismo problema. La CRNN combina una columna de extracción de características convolucionales, una capa recurrente bidireccional LSTM y una cabeza CTC para decodificación sin alineación forzada; se inicializa aleatoriamente. Easter2.0 sigue un esquema parecido en su port a PyTorch, también con pérdida CTC y entrenamiento desde cero. Los dos checkpoints TrOCR son `VisionEncoderDecoderModel` inicializados desde `microsoft/trocr-small-stage1` y `microsoft/trocr-base-stage1` y ajustados por completo, con decodificador a nivel de carácter gestionado por `TibetanCharTokenizer` y un vocabulario de caracteres propio (`char_vocab.json`). Por último, el checkpoint `qwen3vl-2b-qlora` parte de `Qwen/Qwen3-VL-2B-Instruct` y aplica un adaptador QLoRA de 4 bits mediante PEFT y bitsandbytes.

El entrenamiento se hizo sobre la partición 90/10 por página de `BDRC/KhyentseWangpo`, con 12.172 líneas de entrenamiento y 1.355 de test. Las líneas de entrenamiento miden aproximadamente 2000×77 px. No se documenta en la información disponible el número de tokens de entrenamiento, la composición detallada del dataset, ni si se aplicaron etapas de RLHF o DPO; tampoco se indica ninguna innovación técnica adicional más allá del uso de CTC, la decodificación greedy del script de inferencia y el ajuste LoRA de 4 bits. El repositorio incluye `history.json` con la pérdida y la evaluación por paso de cada checkpoint.

## Capacidades

- Reconocimiento de texto tibetano impreso en tipografía moderna a nivel de línea, con salida en formato de transcripción.
- Generación de transcripciones con dos estrategias de decodificación: CTC greedy para CRNN y Easter2.0, y decodificación autoregresiva para TrOCR y Qwen3-VL.
- Soporte de vocabulario a nivel de carácter en los modelos CTC (113 entradas, con el índice 0 reservado para el blank de CTC) y en los TrOCR (`char_vocab.json`).
- Inferencia por lotes sobre directorios completos de líneas, con salida `filename<TAB>transcription` un archivo por línea.
- Ejecución en CPU para CRNN, Easter2.0, TrOCR-small y TrOCR-base; solo el checkpoint Qwen requiere GPU CUDA con soporte de bfloat16.
- No se documentan capacidades de tool calling, function calling, razonamiento multi-paso, agentes, visión general, audio ni modo de razonamiento explícito.
- No incluye segmentación de página: la detección de líneas debe hacerse por separado (por ejemplo con `tibetan-ocr-app` de BDRC).

## Casos de uso

- Digitalización masiva de fondos tibetanos: la CRNN, con CER 0,0018 y SER 0,0041, es adecuada para procesar lotes de líneas recortadas sobre CPU, lo que abarata el coste por página en proyectos de preservación.
- Reconstrucción de ediciones de textos de Khyentse Wangpo: el paquete se entrenó específicamente sobre `BDRC/KhyentseWangpo`, por lo que sirve para transcribir ediciones modernas de ese autor con alta fidelidad de sílaba.
- Construcción de pipelines de OCR con detección de líneas previa: combinando `tibetan-ocr-app` para segmentar y este repositorio para reconocer línea a línea, se obtiene un flujo completo de página a texto.
- Evaluación comparativa de familias de modelos OCR: el paquete reúne cinco arquitecturas sobre el mismo split, lo que permite reproducir la comparativa del artículo (CTC frente a encoder-decoder frente a VLM con LoRA) como banco de pruebas interno.
- Transcripción asistida de corpus de investigación: la salida TSV por línea (`filename<TAB>transcription`) encaja directamente en procesos de revisión manual o en bases de datos de filología.
- Prototipado con VLM: el adaptador QLoRA sobre Qwen3-VL-2B permite experimentar con un modelo multimodal generalista ajustado al dominio tibetano, útil cuando se quiere explorar prompting o extracción estructurada sin reentrenar desde cero.
- Verificación cruzada de transcripciones: usar dos checkpoints del paquete (por ejemplo CRNN y Easter2.0) y marcar las líneas donde discrepan sus salidas para revisión humana.

## Benchmarks y rendimiento

Resultados declarados por el autor en el `model-index` de la model card, sobre el split `test` de `BDRC/KhyentseWangpo` (tibetano moderno tipográfico, 1.355 líneas), con promediado macro por línea:

| Modelo | CER | SER |
|---|---|---|
| CRNN (CNN + BiLSTM + CTC) | 0,0018 | 0,0041 |
| Easter2.0 (port a PyTorch, CTC) | 0,0048 | 0,0066 |
| TrOCR-small (full fine-tune) | 0,2002 | 0,4398 |
| TrOCR-base (full fine-tune) | 0,0066 | 0,0169 |
| Qwen3-VL-2B QLoRA 4 bits | 0,0172 | 0,0260 |

La CRNN es el mejor checkpoint en ambas métricas, seguida de Easter2.0 y TrOCR-base. TrOCR-small queda muy lejos del resto en este benchmark. No se han publicado en la información disponible resultados de benchmarks generalistas como MMLU, HumanEval o GSM8K, que además no son aplicables a un modelo de OCR.

## Requisitos de hardware

- CRNN, Easter2.0, TrOCR-small y TrOCR-base: ejecutan en CPU según el script `inference.py` incluido; no se documenta VRAM mínima. El repositorio completo ocupa 1,4 GB, lo que da una cota superior del espacio en disco necesario.
- Qwen3-VL-2B QLoRA: requiere GPU CUDA con soporte de bfloat16 y descarga el modelo base `Qwen/Qwen3-VL-2B-Instruct` desde el Hub.
- GPUs recomendadas: no disponible en la información proporcionada; no se especifican modelos concretos (A100, H100, RTX 4090 u otros).
- Cabe en GPU de consumo: los modelos CTC y TrOCR son lo bastante pequeños para ejecutarse en CPU y, por tamaño, en GPU de consumo, aunque no se documenta VRAM exacta. El checkpoint Qwen necesita bfloat16 en CUDA.
- Opciones de despliegue: el repositorio proporciona `inference.py` con preprocesado del artículo y decodificación greedy; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Entorno de referencia: Python 3.14, `torch==2.13.0`, `torchvision==0.28.0`, `transformers==5.15.0`; para Qwen además `peft==0.20.0` y `bitsandbytes==0.50.1`. Los checkpoints TrOCR se entrenaron bajo Python 3.13.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Enfoque | CER (KhyentseWangpo) | SER (KhyentseWangpo) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CRNN (este repo) | CNN + BiLSTM + CTC | 0,0018 | 0,0041 | MIT | Hugging Face, repo independiente |
| Easter2.0 (este repo) | CNN + CTC (port PyTorch) | 0,0048 | 0,0066 | MIT | Hugging Face, repo independiente |
| TrOCR-base (este repo) | VisionEncoderDecoder | 0,0066 | 0,0169 | MIT | Hugging Face, repo independiente |
| Qwen3-VL-2B QLoRA (este repo) | VLM + adaptador LoRA 4 bits | 0,0172 | 0,0260 | MIT | Hugging Face, requiere el base |

El paquete en sí funciona como comparativa interna de cinco enfoques. No se dispone en la información proporcionada de datos de modelos OCR tibetanos externos con los que contrastar los resultados, por lo que la comparativa con alternativas fuera de este repositorio se considera no disponible.

## Limitaciones y advertencias

- Alcance restringido a líneas ya recortadas: no hay segmentación de página, por lo que una imagen de página completa no se procesa correctamente sin un paso previo de detección de líneas.
- Dominio limitado a tibetano impreso moderno del corpus `BDRC/KhyentseWangpo`; no se ha validado sobre manuscritos, xilografías u otras ediciones.
- Los modelos CTC emiten como máximo unos 511 caracteres por línea tras redimensionar a 64×2048 px, lo que puede truncar líneas muy largas.
- TrOCR-small muestra un error muy alto en este benchmark (CER 0,2002, SER 0,4398) y no es recomendable como opción por defecto.
- El checkpoint Qwen3-VL-2B QLoRA exige GPU CUDA con bfloat16 y la descarga del modelo base, lo que complica el despliegue en entornos sin GPU.
- Riesgo de alucinación: los modelos generativos (TrOCR y Qwen3-VL) pueden producir transcripciones plausibles pero incorrectas en caracteres poco representados; los modelos CTC tienden a errores de sustitución localizados.
- No se documentan sesgos específicos ni evaluaciones de robustez frente a ruido, inclinación o mala calidad de escaneo.
- Aunque la licencia es MIT, el adaptador Qwen3-VL-2B depende del modelo base `Qwen/Qwen3-VL-2B-Instruct`, cuyas condiciones deben revisarse por separado antes de uso comercial.
- Los resultados del banco de pruebas no están marcados como verificados (`verified: false`) en el `model-index`, y proceden de una única partición de test.
- No se documentan latencias ni throughput en producción; cualquier estimación de coste debe medirse en el entorno real.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/billingsmoore/tibetan-ocr-khyentsewangpo
- Colección de OCR tibetano: https://huggingface.co/collections/billingsmoore/tibetan-ocr-6b297ea7e97adc100710d74d
- Salidas de evaluación (split `khyentsewangpo`): https://huggingface.co/datasets/billingsmoore/tibetan-ocr-eval-outputs
- Dataset de entrenamiento: https://huggingface.co/datasets/BDRC/KhyentseWangpo
- Checkpoint CRNN: https://huggingface.co/billingsmoore/crnn-tibetan-ocr-khyentsewangpo
- Checkpoint Easter2.0: https://huggingface.co/billingsmoore/easter2-tibetan-ocr-khyentsewangpo
- Checkpoint TrOCR-small: https://huggingface.co/billingsmoore/trocr-small-tibetan-ocr-khyentsewangpo
- Checkpoint TrOCR-base: https://huggingface.co/billingsmoore/trocr-base-tibetan-ocr-khyentsewangpo
- Checkpoint Qwen3-VL-2B QLoRA: https://huggingface.co/billingsmoore/qwen3-vl-2b-qlora-tibetan-ocr-khyentsewangpo
- Paquete descargable: https://huggingface.co/billingsmoore/tibetan-ocr-khyentsewangpo-bundle
- Artículo principal (Moore y Lauren, 2026): https://arxiv.org/abs/2611.21303
- Referencia Easter2.0: https://arxiv.org/abs/2205.14879
- Referencia adicional citada: https://arxiv.org/abs/2511.21631
- Herramienta de detección de líneas de BDRC: https://github.com/buda-base/tibetan-ocr-app
- Modelo base TrOCR-small: https://huggingface.co/microsoft/trocr-small-stage1
- Modelo base TrOCR-base: https://huggingface.co/microsoft/trocr-base-stage1
- Modelo base Qwen3-VL-2B: https://huggingface.co/Qwen/Qwen3-VL-2B-Instruct
