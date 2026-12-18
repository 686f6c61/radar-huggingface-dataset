# billingsmoore/tibetan-ocr-khyentsewangpo

## Resumen

`billingsmoore/tibetan-ocr-khyentsewangpo` es un paquete de checkpoints de reconocimiento óptico de caracteres (OCR) para tibetano, publicado por Jacob Moore y Paula Lauren junto al artículo arXiv:2611.21303 "Syllable- and Word-Level Evaluation of Tibetan OCR". El repositorio no contiene un único modelo, sino cinco: un CRNN (CNN + BiLSTM + CTC), un Easter2.0 portado a PyTorch, dos TrOCR (small y base) afinados completos y un adaptador QLoRA de 4 bits sobre Qwen3-VL-2B-Instruct. Todos transcriben una única línea de texto recortada, no páginas completas.

El entrenamiento se realizó sobre el dataset `BDRC/KhyentseWangpo` (tibetano tipográfico moderno), con una partición 90/10 agrupada por página (semilla 42): 12.172 líneas de entrenamiento y 1.355 de test. El dato más relevante es el rendimiento del CRNN, con un CER de 0,0018 y un SER de 0,0041, muy por delante del resto de arquitecturas en este dominio concreto; el TrOCR-small, en cambio, apenas alcanza un CER de 0,2002. El conjunto de pesos ocupa 1,4 GB en el repositorio y se distribuye bajo licencia MIT.

El modelo es relevante para proyectos de digitalización de patrimonio documental budista, donde el OCR multilingüe genérico falla y se necesitan modelos especializados en escritura tibetana con métricas de error a nivel de sílaba, que es la unidad lingüísticamente significativa en tibetano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cinco checkpoints: CRNN (CNN + BiLSTM + CTC), Easter2.0 (CNN + CTC), TrOCR-small y TrOCR-base (VisionEncoderDecoder, encoder ViT + decoder Transformer) y Qwen3-VL-2B-Instruct con adaptador LoRA |
| Parametros totales | No disponible de forma explícita; el repositorio ocupa 1,4 GB. El checkpoint mayor es Qwen3-VL-2B (2.000 millones aproximados) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible. Las líneas de entrada están pre-recortadas a ~2000×77 px; los modelos CTC redimensionan a 64×2048 px y emiten como máximo ~511 caracteres por línea |
| Tipos de cuantizacion | Los checkpoints TrOCR están en precisión completa y admiten cuantización post-entrenamiento de 8 y 4 bits mediante `BitsAndBytesConfig` (no son checkpoints separados). El adaptador Qwen3-VL opera sobre una base cuantizada en NF4 |
| Idiomas soportados | Tibetano (código `bo`) exclusivamente |
| Licencia | MIT (código y pesos). Dataset `BDRC/KhyentseWangpo` bajo ODC-By 1.0. Modelo base Qwen3-VL-2B-Instruct bajo Apache 2.0 |
| Formato de pesos | `safetensors` (state_dict para los CTC; `VisionEncoderDecoderModel` para TrOCR; adaptador PEFT LoRA para Qwen3-VL) |

## Arquitectura y entrenamiento

El repositorio agrupa cinco enfoques distintos sobre el mismo problema. Los dos modelos CTC —CRNN y Easter2.0— se inicializaron aleatoriamente y comparten un vocabulario de 113 entradas (`ctc_vocab.json`), con el índice 0 reservado para el token blank de CTC. Los dos TrOCR se afinaron por completo desde `microsoft/trocr-small-stage1` y `microsoft/trocr-base-stage1`, usando una tokenizadora a nivel de carácter (`TibetanCharTokenizer`) y el `preprocessor_config.json` original del checkpoint base sin modificar. El quinto modelo es un adaptador PEFT LoRA de rango 8 y α=16 aplicado a las proyecciones de atención y MLP del modelo de lenguaje de Qwen3-VL-2B-Instruct, sobre una base cuantizada en NF4.

Todos los modelos se entrenaron durante 4.000 pasos con acumulación de gradiente de 8 y un 12,5 % de warmup lineal; el tamaño de batch y la tasa de aprendizaje varían según la arquitectura y están documentados en `code/src/config.py`. La partición train/test está agrupada por página para evitar fuga de datos entre líneas de la misma página. El artículo compara además tres métricas de error a nivel de palabra segmentada y cuantizaciones de 8 y 4 bits de ambos TrOCR. Como innovación destacable, el repositorio incluye el código completo de entrenamiento (notebooks 01–04 parametrizados para `papermill` y scripts `train_qwen.py`/`eval_qwen.py`), lo que permite reproducir o reajustar los modelos sobre material propio.

## Capacidades

- Reconocimiento de texto tibetano tipográfico moderno a nivel de línea completa, con salida en texto Unicode.
- Métricas de evaluación a nivel de carácter (CER) y de sílaba (SER), esta última clave en tibetano.
- Los modelos CTC (CRNN, Easter2.0) y los TrOCR funcionan en CPU; solo el adaptador Qwen3-VL requiere GPU CUDA con soporte de bfloat16.
- El adaptador Qwen3-VL hereda las capacidades del modelo base (comprensión visual general, instrucciones en lenguaje natural), aunque solo se ha evaluado para transcripción de líneas tibetanas.
- Inferencia por lotes mediante `inference.py`, con salida TSV de dos columnas (`filename<TAB>transcription`).
- Decodificación greedy y preprocesado idénticos a los del artículo; los checkpoints CRNN, Easter2.0 y ambos TrOCR reproducen exactamente las salidas registradas en las primeras 20 líneas de test.
- No dispone de segmentación de página, detección de líneas, tool calling ni capacidades de agente.

## Casos de uso

- Digitalización de colecciones del Buddhist Digital Resource Center: el CRNN, con CER de 0,0018 y SER de 0,0041, es adecuado para transcribir automáticamente miles de líneas tipográficas modernas ya recortadas, reduciendo la revisión manual a una fracción mínima de las líneas.
- Pipeline de OCR completo con detección previa: combinando una herramienta de segmentación como `buda-base/tibetan-ocr-app` para detectar y recortar líneas de una página o PDF, y después `inference.py --model crnn --dir path/to/lines/` para obtener transcripciones en TSV, se cubre el flujo de extremo a extremo.
- Evaluación comparativa de arquitecturas OCR: el repositorio permite ejecutar los cinco modelos sobre el mismo conjunto de líneas y medir CER y SER, útil para investigar qué familia de arquitecturas generaliza mejor en escrituras de bajo recurso.
- Reentrenamiento sobre nuevo material documental: el código de entrenamiento incluido (notebooks y scripts) permite afinar los checkpoints sobre líneas de otra colección, por ejemplo impresiones xilográficas o manuscritos, con la advertencia de que la precisión cae fuera del dominio tipográfico.
- Archivado y búsqueda de textos canónicos: convertir líneas escaneadas de ediciones modernas de Khyentse Wangpo en texto plano indexable para motores de búsqueda o corpus de investigación filológica.
- Integración en aplicaciones de edición colaborativa: el formato TSV y la ejecución en CPU facilitan incrustar el CRNN o TrOCR-base en un servidor modesto que sirva transcripciones preliminares a revisores humanos.
- Experimentación con adaptadores LoRA sobre modelos de visión-lenguaje: el adaptador Qwen3-VL-2B con r=8 y α=16 sirve como referencia para quien quiera reproducir el ajuste eficiente de un VLM de 2B para una tarea OCR de dominio específico.

## Benchmarks y rendimiento

Resultados del conjunto de test de `BDRC/KhyentseWangpo` (1.355 líneas, partición 90/10 agrupada por página, semilla 42), extraídos de la Tabla 6 del artículo arXiv:2611.21303:

| Modelo | Inicialización | CER | SER |
|---|---|---|---|
| CRNN (CNN + BiLSTM + CTC) | Aleatoria | 0,0018 | 0,0041 |
| Easter2.0 (puerto PyTorch, CTC) | Aleatoria | 0,0048 | 0,0066 |
| TrOCR-small, afinado completo | `microsoft/trocr-small-stage1` | 0,2002 | 0,4398 |
| TrOCR-base, afinado completo | `microsoft/trocr-base-stage1` | 0,0066 | 0,0169 |
| Qwen3-VL-2B, adaptador QLoRA 4 bits | `Qwen/Qwen3-VL-2B-Instruct` | 0,0172 | 0,0260 |

El intervalo de confianza bootstrap al 95 % para el CER del CRNN es 0,0010–0,0029. El artículo también publica tres métricas de error a nivel de palabra segmentada y las cuantizaciones de 8 y 4 bits de ambos TrOCR, obtenidas cargando los pesos de precisión completa con `BitsAndBytesConfig`.

## Requisitos de hardware

- Los modelos CTC (CRNN y Easter2.0) y ambos TrOCR se ejecutan en CPU; no se especifica VRAM mínima en la documentación.
- El adaptador Qwen3-VL requiere una GPU CUDA con soporte de bfloat16 y descarga del modelo base desde el Hub. La base está cuantizada en NF4, por lo que el consumo de VRAM es reducido para un modelo de 2B, aunque no se publica una cifra concreta.
- El repositorio completo ocupa 1,4 GB en disco.
- Opciones de despliegue: `inference.py` incluido en el repositorio, con soporte para los cinco modelos; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Entorno de referencia del artículo: Python 3.14, `torch==2.13.0`, `torchvision==0.28.0`, `transformers==5.15.0`, `peft==0.20.0`, `bitsandbytes==0.50.1` (los checkpoints TrOCR se entrenaron bajo Python 3.13).
- Latencia y throughput no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parámetros | Contexto / entrada | CER (test KhyentseWangpo) | Licencia |
|---|---|---|---|---|---|
| CRNN (este repo) | CNN + BiLSTM + CTC | No disponible | Línea 64×2048 px, máx. ~511 caracteres | 0,0018 | MIT |
| Easter2.0 (este repo) | CNN + CTC | No disponible | Línea 64×2048 px | 0,0048 | MIT |
| TrOCR-base (este repo) | ViT + Transformer decoder | No disponible | Línea ~2000×77 px | 0,0066 | MIT (base Microsoft) |
| Qwen3-VL-2B + LoRA (este repo) | VLM con adaptador PEFT | ~2.000 M | Imagen de línea | 0,0172 | MIT (adaptador), Apache 2.0 (base) |
| TrOCR-small (este repo) | ViT + Transformer decoder | No disponible | Línea ~2000×77 px | 0,2002 | MIT (base Microsoft) |

No se dispone de datos de benchmarks de modelos OCR tibetanos externos a este repositorio en la información proporcionada, por lo que la comparativa se limita a los cinco checkpoints publicados por el mismo autor bajo condiciones idénticas.

## Limitaciones y advertencias

- Solo líneas: ningún modelo segmenta páginas ni lee PDFs; es obligatorio detectar y recortar las líneas con una herramienta externa como `buda-base/tibetan-ocr-app` antes de la inferencia.
- Un único dominio de escritura: los modelos solo han visto líneas tipográficas modernas de Khyentse Wangpo, pre-recortadas a ~2000×77 px. El artículo demuestra que la precisión depende fuertemente del dominio, por lo que no cabe esperar estos errores en impresiones xilográficas ni en *dbu med* manuscrito; hay que evaluar sobre material propio y reajustar si es necesario.
- Límite de salida: los modelos CTC redimensionan cada línea a 64×2048 px y emiten como máximo ~511 caracteres por línea, lo que puede truncar líneas muy largas.
- Vocabulario cerrado: un carácter fuera del vocabulario se descarta de los objetivos de entrenamiento CTC y se mapea a `[UNK]` en TrOCR; ampliar el vocabulario exige aumentar la capa de salida o los embeddings del decoder antes de entrenar.
- Riesgo de alucinación en el adaptador Qwen3-VL: al ser un VLM generativo, puede producir texto plausible ausente de la imagen, a diferencia de los modelos CTC.
- Restricciones de licencia: los pesos y el código son MIT, pero el dataset `BDRC/KhyentseWangpo` es ODC-By 1.0 y exige atribución a BDRC; los modelos base conservan sus propios términos (Qwen3-VL-2B-Instruct es Apache 2.0).
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso en producción ni de validación comunitaria independiente.
- Requisito de hardware para Qwen3-VL: necesita GPU CUDA con bfloat16; el resto de checkpoints funcionan en CPU pero sin cifras publicadas de latencia.
- Sesgos: no se documentan sesgos específicos, pero al entrenarse exclusivamente sobre la obra de un autor tibetano, el modelo puede tener un rendimiento desigual frente a otras variantes ortográficas o ediciones.

## Enlaces

- Hugging Face: https://huggingface.co/billingsmoore/tibetan-ocr-khyentsewangpo
- Dataset de entrenamiento: https://huggingface.co/datasets/BDRC/KhyentseWangpo
- Artículo: https://arxiv.org/abs/2611.21303
- Herramienta de segmentación de líneas de BDRC: https://github.com/buda-base/tibetan-ocr-app
- Modelo base TrOCR-small: https://huggingface.co/microsoft/trocr-small-stage1
- Modelo base TrOCR-base: https://huggingface.co/microsoft/trocr-base-stage1
- Modelo base Qwen3-VL-2B-Instruct: https://huggingface.co/Qwen/Qwen3-VL-2B-Instruct
