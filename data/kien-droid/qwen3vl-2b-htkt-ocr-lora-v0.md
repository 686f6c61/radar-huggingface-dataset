# kien-droid/qwen3vl-2b-htkt-ocr-lora-v0

## Resumen
El modelo `kien-droid/qwen3vl-2b-htkt-ocr-lora-v0` es un adaptador LoRA (Low-Rank Adaptation) de tipo SFT (supervised fine-tuning) publicado por el usuario kien-droid sobre el modelo base `unsloth/Qwen3-VL-2B-Instruct-unsloth-bnb-4bit`. Se trata, por tanto, de un fine-tuning ligero orientado a tareas de OCR (reconocimiento óptico de caracteres) sobre una variante cuantizada en 4 bits del modelo multimodal Qwen3-VL-2B-Instruct de Alibaba, distribuida por Unsloth. El adaptador se ha entrenado con las librerías TRL, PEFT y Unsloth, y se publica en formato safetensors con un tamano de repositorio de 0,2 GB, coherente con un adaptador LoRA de bajo rango y no con un modelo completo.

La relevancia de esta ficha es limitada pero concreta: se trata de un experimento de fine-tuning de un VLM pequeno (2B parametros) para extraccion de texto en imagenes, un caso de uso muy demandado en pipelines de digitalizacion documental. Al estar construido sobre un modelo base cuantizado en 4 bits y con un adaptador de bajo rango, el resultado es un artefacto ligero y desplegable en hardware modesto, aunque la model card no documenta datos de entrenamiento, evaluacion ni licencia.

Conviene subrayar que la model card publicada por el autor es practicamente una plantilla sin rellenar: la mayoria de los campos figuran como "More Information Needed". Por tanto, gran parte de las especificaciones tecnicas de esta ficha se deducen del modelo base declarado y de los metadatos de Hugging Face, no de documentacion aportada por el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformer multimodal (Qwen3-VL-2B-Instruct) |
| Parametros totales | 2B en el modelo base; adaptador LoRA de bajo rango (tamano de repo 0,2 GB) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base Qwen3-VL-2B-Instruct, no documentada en esta ficha) |
| Tipos de cuantizacion | modelo base en bnb-4bit; adaptador en safetensors (precision original del entrenamiento) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador PEFT) |
| Libreria | peft 0.22.0, transformers, trl, unsloth |
| Modelo base | unsloth/Qwen3-VL-2B-Instruct-unsloth-bnb-4bit |
| Pipeline | text-generation |
| Fecha de creacion | 2026-12-10 |

## Arquitectura y entrenamiento
El artefacto es un adaptador LoRA entrenado mediante SFT sobre el modelo Qwen3-VL-2B-Instruct, un transformer multimodal de 2.000 millones de parametros de la familia Qwen3-VL. El modelo base empleado esta cuantizado en 4 bits con bitsandbytes (bnb-4bit) y distribuido por Unsloth, lo que reduce el coste de entrenamiento e inferencia. El adaptador en si se almacena en safetensors y se carga a traves de PEFT, aplicandose sobre las capas del modelo base sin modificar sus pesos originales.

La model card no aporta informacion sobre el dataset de entrenamiento (numero de tokens, composicion, origen de las imagenes o pares imagen-texto), ni sobre hiperparametros concretos (rango LoRA, alpha, learning rate, epocas). Tampoco se documenta si hubo etapas de RLHF o DPO posteriores al SFT. La unica referencia tecnica explicita es la version de PEFT (0.22.0) y el uso de TRL y Unsloth como herramientas de entrenamiento. El tag `arxiv:1910.09700` corresponde a la calculadora de impacto ambiental de Lacoste et al. citada en la plantilla, no a un paper del modelo.

## Capacidades
- Reconocimiento optico de caracteres (OCR) sobre imagenes, segun el nombre del adaptador (`htkt-ocr`), aunque no se documenta el formato exacto de salida ni el dominio de las imagenes de entrenamiento.
- Generacion de texto conversacional, heredada del pipeline `text-generation` y del modelo base Instruct.
- Procesamiento multimodal imagen-texto, al estar construido sobre un VLM (Qwen3-VL-2B-Instruct).
- Capacidad de instrucciones en formato chat, dado que el modelo base es una variante Instruct.
- Soporte de tool calling y function calling: no disponible en la documentacion del adaptador; el modelo base Qwen3-VL podria soportarlo, pero no se confirma para este fine-tuning.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingues: no disponibles.
- Modo thinking, vision o audio: no documentado especificamente para el adaptador.

## Casos de uso
- Digitalizacion de documentos escaneados: el adaptador puede aplicarse sobre el modelo base para extraer texto de facturas, formularios o tickets, aprovechando el fine-tuning especifico de OCR. Es adecuado por su bajo coste computacional al ser un adaptador sobre un modelo de 2B.
- Procesamiento por lotes de imagenes en pipelines ETL: al ser un adaptador ligero, puede cargarse junto al modelo base cuantizado en 4 bits y ejecutarse en GPUs de gama media para procesar grandes volumenes de imagenes de forma secuencial.
- Extraccion de texto en aplicaciones moviles o edge: el modelo base de 2B en 4 bits y un adaptador de 0,2 GB permiten un despliegue relativamente contenido, aunque la latencia real no esta documentada.
- Prototipado rapido de soluciones OCR: util para investigadores que quieran evaluar la calidad de un fine-tuning LoRA sobre Qwen3-VL antes de invertir en un modelo mayor o en datos propios.
- Investigacion sobre fine-tuning eficiente de VLMs: el artefacto sirve como ejemplo reproducible de SFT con Unsloth, TRL y PEFT sobre un modelo multimodal cuantizado.
- Integracion en asistentes de accesibilidad: lectura de texto en imagenes para personas con discapacidad visual, siempre que se valide la calidad del OCR en el dominio concreto.
- Automatizacion de archivo y clasificacion documental: combinado con un clasificador posterior, el texto extraido puede alimentar sistemas de gestion documental.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye seccion de evaluacion rellenada ni metricas de OCR (por ejemplo, CER, WER o exactitud por caracter) sobre conjuntos como SROIE, FUNSD o DocVQA.

## Requisitos de hardware
- VRAM estimada para inferencia: el modelo base en 4 bits ocupa aproximadamente 1,2-1,5 GB de pesos; sumando el adaptador y el overhead de activaciones y KV cache, se estima un consumo en torno a 3-5 GB para contextos moderados (estimacion basada en el tamano del modelo base, no confirmada por el autor).
- GPU recomendadas: cualquier GPU con al menos 6-8 GB de VRAM, como RTX 3060, RTX 4060, RTX 4070 o superiores; A100/H100 no son necesarias para un modelo de este tamano.
- Cabe en GPU de consumo: si, previsiblemente en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070 y superiores.
- Opciones de despliegue: transformers + PEFT (carga del adaptador sobre el modelo base), vLLM con soporte de adaptadores LoRA, y potencialmente llama.cpp/Ollama si se convierte el modelo fusionado a GGUF (no documentado por el autor).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kien-droid/qwen3vl-2b-htkt-ocr-lora-v0 | 2B (base) + LoRA | no disponible | OCR sobre VLM | no disponible | Hugging Face (0 descargas) |
| Qwen3-VL-2B-Instruct (modelo base) | 2B | no disponible en esta ficha | VLM generalista | segun licencia de Qwen | Hugging Face |
| PaddleOCR / Tesseract | no aplica (no neuronal generativo) | no aplica | OCR clasico | Apache 2.0 / Apache 2.0 | Ampliamente disponible |

No se dispone de datos de rendimiento comparativo entre este adaptador y alternativas como PaddleOCR o Tesseract, por lo que la comparativa se limita a aspectos estructurales. La ventaja principal del adaptador es su naturaleza generativa y multimodal, que permite combinar OCR con comprension del documento; su desventaja es la ausencia de evaluacion publica y de licencia clara.

## Limitaciones y advertencias
- La model card esta practicamente vacia: no se documentan datos de entrenamiento, hiperparametros, evaluacion ni limitaciones conocidas.
- No se especifica la licencia, lo que impide determinar si el uso comercial esta permitido. Es un riesgo juridico importante para produccion.
- Al ser un adaptador LoRA, requiere cargar el modelo base `unsloth/Qwen3-VL-2B-Instruct-unsloth-bnb-4bit`; no es un modelo autonomo.
- El modelo base esta cuantizado en 4 bits, lo que puede degradar la precision respecto a la version en fp16/bf16, especialmente en tareas de OCR donde los detalles finos importan.
- Riesgo de alucinacion inherente a los modelos generativos: el OCR puede producir texto plausible pero incorrecto, especialmente en imagenes de baja calidad o con tipografias inusuales.
- No hay informacion sobre sesgos, idiomas soportados ni dominio de las imagenes de entrenamiento; el rendimiento fuera de ese dominio es incierto.
- El repositorio tiene 0 descargas y 0 likes, lo que sugiere que no ha sido validado por la comunidad.
- No se documenta el formato de salida esperado del OCR (texto plano, JSON, bounding boxes), lo que complica su integracion en pipelines productivos.

## Enlaces
- Hugging Face: https://huggingface.co/kien-droid/qwen3vl-2b-htkt-ocr-lora-v0
- Modelo base: https://huggingface.co/unsloth/Qwen3-VL-2B-Instruct-unsloth-bnb-4bit
- PEFT: https://github.com/huggingface/peft
- TRL: https://github.com/huggingface/trl
- Unsloth: https://github.com/unslothai/unsloth
- Calculadora de impacto ambiental (Lacoste et al., 2019): https://arxiv.org/abs/1910.09700
