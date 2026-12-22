# billingsmoore/tibetan-ocr-betsug-qwen3-vl-2b-lora-4bit

## Resumen

El modelo `billingsmoore/tibetan-ocr-betsug-qwen3-vl-2b-lora-4bit` es un adaptador LoRA entrenado con QLoRA de 4 bits sobre el modelo base Qwen/Qwen3-VL-2B-Instruct, especializado en reconocimiento óptico de caracteres (OCR) de escritura tibetana semi-cursiva Betsug. Lo desarrolla el autor billingsmoore (J. Moore) como parte de un estudio académico sobre evaluación de OCR tibetano a nivel de sílaba y palabra (arXiv:2611.21303), que compara 32 checkpoints de nueve configuraciones de reconocedores (CRNN, Easter2.0, TrOCR-small/base y Qwen3-VL con QLoRA de 4 bits) en siete condiciones de escritura.

El modelo resuelve un problema de recursos limitados: el tibetano dispone de pocos corpus anotados y la escritura Betsug (semi-cursiva) es especialmente difícil para los OCR convencionales. El adaptador aprovecha las capacidades de visión y el vocabulario BPE de Qwen3-VL-2B, que cubre el bloque tibetano (U+0F00-0FFF) con aproximadamente 1,33 tokens por carácter, sin necesidad de ampliar el vocabulario. Con 2,13B parámetros totales y solo 8,7M entrenables, es un ejemplo de ajuste eficiente para una tarea de nicho.

Es relevante ahora porque demuestra que un VLM pequeño de 2B con QLoRA de 4 bits puede alcanzar un CER de 0,1824 en Betsug, un resultado competitivo dentro del conjunto de reconocedores evaluados en el paper, y porque todo el código, la evaluación y los checkpoints están publicados en abierto bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre Qwen3-VL-2B-Instruct (transformer multimodal vision-language) |
| Parametros totales | 2,13B (modelo base); 8,7M entrenables en el adaptador |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | QLoRA 4 bits (NF4, doble cuantizacion, computo en bf16) durante el entrenamiento; el adaptador se distribuye en safetensors |
| Idiomas soportados | Tibetano (bo) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adapter_model.safetensors, adapter_config.json, meta.json, history.json) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA (r=8, alpha=16, dropout 0,1) aplicado sobre las proyecciones q/k/v/o y gate/up/down de Qwen3-VL-2B-Instruct. El entrenamiento se realizó con QLoRA de 4 bits (NF4, doble cuantización, cómputo en bf16), sin modificar el vocabulario del modelo base: el BPE a nivel de byte de Qwen cubre el bloque tibetano U+0F00-0FFF con unos 1,33 tokens por carácter. El prompt utilizado es la imagen de la línea junto con la instrucción "Transcribe the Tibetan text in this line image. Output only the text.", y la decodificación es greedy.

Los datos de entrenamiento provienen del dataset openpecha/OCR-Betsug (escritura semi-cursiva Betsug), con 25.485 líneas de entrenamiento y 2.833 de test, divididas 90/10 agrupadas por página de origen para evitar fuga de datos entre particiones. El entrenamiento consta de 4.000 pasos con warmup del 12,5% (500 pasos), tasa de aprendizaje 1e-4, tamaño de batch efectivo de 8 (1 x 8 de acumulación de gradiente) y semilla 42. El dataset está curado por el Buddhist Digital Resource Center (BDRC) y publicado por OpenPecha bajo licencia ODC-By v1.0.

## Capacidades

- Reconocimiento óptico de caracteres (OCR) de líneas de texto tibetano en escritura Betsug semi-cursiva.
- Conversión de imagen de línea a texto (pipeline image-to-text).
- Manejo del bloque Unicode tibetano sin tokenizador adicional, gracias al BPE a nivel de byte del modelo base.
- Inferencia con decodificación greedy y prompt fijo de transcripción.
- Capacidades heredadas del modelo base Qwen3-VL-2B-Instruct (visión y lenguaje), aunque el adaptador está especializado exclusivamente en transcripción tibetana.
- No se documentan capacidades de tool calling, agentes, modo de razonamiento ni multilingüismo más allá del tibetano.

## Casos de uso

- Digitalización de manuscritos tibetanos en Betsug: el modelo transcribe líneas de escritura semi-cursiva con un CER de 0,1824, adecuado para proyectos de preservación documental donde se requiere procesamiento masivo de imágenes de líneas.
- Construcción de corpus para investigación lingüística: al integrarse en un pipeline de OCR por líneas, permite generar transcripciones preliminares de colecciones tibetanas que después se revisan manualmente, reduciendo el coste de anotación.
- Evaluación comparativa de sistemas OCR: el adaptador forma parte de un conjunto de 32 checkpoints del paper arXiv:2611.21303, por lo que sirve como referencia reproducible para comparar con CRNN, Easter2.0 y TrOCR en las mismas condiciones.
- Aplicaciones de lectura asistida para textos budistas: integrado en una interfaz que recibe una imagen de línea y devuelve texto, puede apoyar la consulta de textos del BDRC/OpenPecha en formato digital.
- Investigación en modelos de bajo recurso: con solo 8,7M parámetros entrenables y QLoRA de 4 bits, es un caso de estudio para ajustar VLMs pequeños a lenguas con pocos datos.
- Despliegue en entornos con recursos limitados: al partir de un modelo de 2,13B, puede ejecutarse en GPU de consumo con cuantización, lo que facilita pruebas locales de OCR tibetano.
- Generación de datos sintéticos de entrenamiento: las transcripciones producidas pueden usarse como pseudoetiquetas para ampliar corpus tibetanos, siempre con revisión humana por el riesgo de alucinación.

## Benchmarks y rendimiento

Resultados declarados por el autor en el split de test de openpecha/OCR-Betsug (2.833 líneas), con intervalos de confianza bootstrap del 95% (10.000 remuestreos):

| Configuración | CER | SER | BoTok-SWER | BERT-SWER | Gem-SWER |
|---|---|---|---|---|---|
| Qwen3-VL-2B (4-bit QLoRA) | 0,1824 [0,1749; 0,1905] | 0,3284 [0,3212; 0,3357] | 0,4115 [0,4035; 0,4197] | 0,4985 [0,4870; 0,5115] | 1,0023 [0,9190; 1,0963] |

SER se calcula sobre sílabas delimitadas por tsheg; BoTok-SWER y BERT-SWER son tasas de error a nivel de palabra tras segmentación con botok y con `KoichiYasuoka/tibetan-bert-base-upos`, respectivamente; Gem-SWER usa segmentación con Gemini 2.5 Flash Lite sobre un subconjunto aleatorio de 500 líneas. Las métricas se computan con el paquete `tibetan-wer`. No se han publicado en la información disponible resultados comparativos de este checkpoint frente a las otras configuraciones del paper.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; al partir de un modelo de 2,13B, la inferencia en bf16 requeriría aproximadamente 4-5 GB de VRAM, y en cuantización de 4 bits alrededor de 2-3 GB (estimación orientativa, no confirmada por el autor).
- GPU recomendadas: no disponible; por tamaño, cabría en GPU de consumo como RTX 3060 12 GB, RTX 4070, RTX 4090, así como en A100/H100 para lotes grandes.
- Cabe en GPU de consumo: sí, previsiblemente en tarjetas con 6-8 GB o más, aunque el autor no publica requisitos concretos.
- Opciones de despliegue: el adaptador es PEFT sobre Qwen3-VL-2B-Instruct; se puede cargar con la librería `peft` y el script `inference.py` del repositorio billingsmoore/tibetan-ocr-khyentsewangpo. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento en Betsug | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tibetan-ocr-betsug-qwen3-vl-2b-lora-4bit | 2,13B (8,7M entrenables) | No disponible | CER 0,1824; SER 0,3284; BoTok-SWER 0,4115 | Apache 2.0 | Hugging Face (10 descargas) |
| CRNN (configuración del paper) | No disponible | No disponible | No disponible en esta ficha | No disponible | Colección Tibetan OCR de billingsmoore |
| Easter2.0 (configuración del paper) | No disponible | No disponible | No disponible en esta ficha | No disponible | Colección Tibetan OCR de billingsmoore |
| TrOCR-small / TrOCR-base (configuración del paper) | No disponible | No disponible | No disponible en esta ficha | No disponible | Colección Tibetan OCR de billingsmoore |

Los tres modelos alternativos pertenecen al mismo estudio (32 checkpoints en la colección Tibetan OCR de billingsmoore) y se evaluaron en las mismas siete condiciones de escritura, pero los valores concretos de cada uno no figuran en la información proporcionada.

## Limitaciones y advertencias

- Especialización estrecha: el adaptador está entrenado solo para líneas de escritura Betsug semi-cursiva; no se ha evaluado en otras escrituras tibetanas (Uchen, etc.) ni en otros idiomas.
- Riesgo de alucinación: como VLM generativo, puede producir texto plausible pero incorrecto, especialmente en líneas degradadas o con caracteres ambiguos; el CER de 0,1824 implica errores frecuentes a nivel de carácter.
- Métricas no verificadas: los resultados del model-index tienen `verified: false`, es decir, son declarados por el autor y no han sido verificados de forma independiente.
- Gem-SWER superior a 1,0: la tasa de error a nivel de palabra con segmentación Gemini 2.5 Flash Lite (1,0023) indica que la segmentación automática puede inflar los errores; conviene interpretar esta métrica con cautela.
- Dependencia del modelo base: requiere cargar Qwen3-VL-2B-Instruct junto con el adaptador PEFT; no es un modelo autónomo.
- Contexto no documentado: no se especifica la longitud máxima de contexto ni el tamaño máximo de imagen admitido.
- Licencia del dataset: aunque el modelo es Apache 2.0, los datos de entrenamiento (OCR-Betsug) están bajo ODC-By v1.0, que exige atribución; conviene revisar obligaciones de atribución en usos derivados.
- Uso comercial: la licencia Apache 2.0 permite uso comercial, pero no hay garantías de precisión para producción sin revisión humana.
- Repositorio con pocas descargas (10) y sin likes: ecosistema de soporte limitado y poca validación comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/billingsmoore/tibetan-ocr-betsug-qwen3-vl-2b-lora-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-2B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/openpecha/OCR-Betsug
- Paper: https://arxiv.org/abs/2611.21303
- Colección Tibetan OCR (32 checkpoints): https://huggingface.co/collections/billingsmoore/tibetan-ocr-6b297ea7e97adc100710d74d
- Código de entrenamiento e inferencia: https://huggingface.co/billingsmoore/tibetan-ocr-khyentsewangpo
- Paquete de evaluación: https://pypi.org/project/tibetan-wer/
- Segmentador BERT tibetano: https://huggingface.co/KoichiYasuoka/tibetan-bert-base-upos
