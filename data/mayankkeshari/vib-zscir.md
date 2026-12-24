# mayankkeshari/vib-zscir

## Resumen

VIB-ZSCIR es un conjunto de checkpoints para recuperación de imágenes compuesta en modo zero-shot (ZS-CIR), tarea en la que se recupera una imagen objetivo a partir de una imagen de referencia y un texto modificador. Lo publica Mayank Keshari junto al artículo "Information, Not Geometry: A Variational Information Bottleneck for Zero-Shot Composed Image Retrieval". Los pesos no son un modelo completo: son mappers de pseudo-tokens que transforman el embedding de imagen de un CLIP ViT-L/14 congelado (OpenAI) en un pseudo-token que el codificador de texto de CLIP, también congelado, compone con el modificador textual.

La aportación principal es sustituir el mapper determinista habitual por un cuello de botella de información variacional (VIB), con el objetivo de reducir cuánta información específica de la imagen de referencia codifica el pseudo-token. El entrenamiento usa aproximadamente 4 millones de imágenes de CC12M con sus captions sin utilizar, sin triplets de recuperación compuesta y sin ningún LLM. El repositorio contiene 26 ficheros (unos 57 MB) que cubren distintos valores de beta, ablaciones y variantes del protocolo de evaluación; el checkpoint principal (`vib_beta0.1.pt`) alcanza 11,78 mAP@10 en el test de CIRCO manteniendo la imagen de referencia en el ranking.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adapter (mapper de pseudo-tokens) sobre CLIP ViT-L/14 congelado; mapper determinista o variational information bottleneck (VIB) |
| Parametros totales | No disponible (los checkpoints contienen solo el mapper; el total del repo es de 0,1 GB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en PyTorch `state_dict`; se usa con CLIP en precisión estándar) |
| Idiomas soportados | No disponible (el texto modificador se procesa con el codificador de texto de CLIP ViT-L/14) |
| Licencia | MIT |
| Formato de pesos | `.pt` (PyTorch, `torch.load` con `weights_only=True`); incluye `mapper_type`, `mapper_state`, `config` y `logit_scale` |

## Arquitectura y entrenamiento

El sistema se compone de tres piezas: el codificador de imagen de CLIP ViT-L/14 (congelado), un mapper entrenable y el codificador de texto de CLIP (congelado). El mapper recibe el embedding de imagen de la referencia y produce un pseudo-token; ese token se concatena con el texto modificador y se procesa mediante el codificador de texto, que genera el embedding de consulta con el que se recupera la imagen objetivo. En la variante VIB, el mapper modela una distribución sobre el pseudo-token y se regulariza con una penalización KL controlada por el parámetro beta, de forma que el token retenga menos información específica de la referencia. Los checkpoints cubren beta = 0 (determinista), 0,1, 0,2, 0,5 y 1,0.

El entrenamiento se realizó sobre aproximadamente 4 millones de imágenes de CC12M (dataset `pixparse/cc12m-wds`), utilizando las imágenes sin sus captions, sin triplets de recuperación compuesta y sin modelos de lenguaje. La selección de checkpoint por ejecución se hizo con mAP@10 de validación de CIRCO con la referencia eliminada, criterio previo a la adopción del protocolo con referencia conservada; el artículo conserva esos checkpoints y publica en el apéndice B las selecciones alternativas bajo el protocolo final (carpeta `kept_rule_picks/`). Para 7 de las 13 ejecuciones seleccionadas por validación el criterio daría un checkpoint distinto. Los checkpoints se guardan cada 500 pasos y al final de cada época.

## Capacidades

- Recuperación de imágenes compuesta en modo zero-shot: dada una imagen de referencia y un modificador de texto, devuelve imágenes candidatas ordenadas por similitud.
- Generación e inyección de pseudo-tokens a partir de descriptores visuales de CLIP ViT-L/14.
- Composición de pseudo-tokens con el texto modificador en el espacio de texto de CLIP.
- Evaluación reutilizable sobre CIRCO con dos protocolos: referencia conservada en el ranking (protocolo del artículo) o referencia eliminada.
- Modulación de la información codificada mediante el parámetro beta del VIB (desde 0 hasta 1,0).
- No incluye generación de texto libre, visión-a-texto, tool calling ni razonamiento multi-paso fuera del pipeline de recuperación.
- Capacidad multilingüe: no disponible; depende del vocabulario y del codificador de texto de CLIP ViT-L/14.

## Casos de uso

- Búsqueda visual en catálogos de comercio electrónico: dada la foto de un producto de referencia y una modificación textual ("en color azul", "con mangas largas"), el mapper genera el pseudo-token y CLIP ordena el inventario por similitud. Es adecuado porque no requiere triplets etiquetados ni fine-tuning de CLIP.
- Recomendación de moda y estilismo: el usuario aporta una prenda de referencia y una instrucción de cambio de estilo o color; el modelo reutiliza el espacio compartido de CLIP para producir candidatos, con un coste de entrenamiento muy bajo frente a modelos de recuperación compuesta supervisados.
- Organización y búsqueda en archivos fotográficos personales: permite consultas del tipo "esta escena pero de noche" sobre un índice precomputado de embeddings de imagen de CLIP, aplicando el mapper solo en tiempo de consulta.
- Prototipado de sistemas de búsqueda multimodal en investigación: los checkpoints sirven para reproducir las cifras del artículo y para experimentar con distintos valores de beta (de 0,1 a 1,0) y con las variantes de ablación publicadas (margen, ruido aditivo, normalización unitaria, penalizaciones KL parciales).
- Evaluación comparativa de protocolos: la carpeta `kept_rule_picks/` y `checkpoints.json` permiten analizar el efecto de mantener o eliminar la imagen de referencia en el ranking, útil en laboratorios que diseñan métricas de recuperación.
- Integración en pipelines de recuperación sobre grandes corpus indexados: al mantener CLIP ViT-L/14 congelado, el índice de imágenes se puede precomputar una sola vez y actualizar únicamente el mapper (unos 57 MB en todo el repositorio) por el que se recupera el embedding de consulta.

## Benchmarks y rendimiento

Los datos publicados en la model card se refieren a CIRCO test mAP@10 con la imagen de referencia conservada en el ranking, salvo indicación contraria.

| Checkpoint | Configuracion | CIRCO test mAP@10 (referencia conservada) |
|---|---|---|
| `main/baseline_deterministic.pt` | Baseline determinista (beta = 0) | 9,19 |
| `main/vib_beta0.1.pt` | VIB, beta = 0,1 (modelo principal, ejecución 1) | 11,78 |
| `main/vib_beta0.1_rerun_e02s0500.pt` | VIB, beta = 0,1, ejecución 2 independiente | 11,46 |
| `beta/vib_beta0.2_e02s3000.pt` | VIB, beta = 0,2 (checkpoint seleccionado) | 11,39 |
| `beta/vib_beta0.5_resumed_e01s2500.pt` | beta = 0,5 reanudado tras la época 0 | 7,85 |
| `beta/vib_beta1.0_resumed_e01s1000.pt` | beta = 1,0 reanudado tras la época 0 | 6,63 |
| `beta_sweep_epoch0/baseline_beta0_e00.pt` | Baseline determinista al final de la época 0 | 9,95 |
| `beta_sweep_epoch0/vib_beta0.1_e00.pt` | VIB, beta = 0,1, época 0 | 11,02 |
| `beta_sweep_epoch0/vib_beta0.2_e00.pt` | VIB, beta = 0,2, época 0 | 10,96 |
| `beta_sweep_epoch0/vib_beta0.5_e00.pt` | VIB, beta = 0,5, época 0 | 8,05 |
| `beta_sweep_epoch0/vib_beta1.0_e00.pt` | VIB, beta = 1,0, época 0 | 4,28 |
| `remedies/baseline_margin_e01s3500.pt` | Baseline + pérdida de margen | 10,76 |
| `remedies/baseline_noise_e00s3500.pt` | Baseline + ruido aditivo | 8,19 |
| `remedies/baseline_unitnorm_e01s2000.pt` | Baseline + restricción de norma unitaria | 8,79 |
| `remedies/baseline_klmu_only_e01s1000.pt` | Baseline + penalización solo sobre KL_mu | 7,00 |
| `temperature/baseline_tau_frozen_e00s1500.pt` | Mapper determinista, escala logit congelada (tau = 100) | 7,71 |
| `temperature/baseline_tau_free_e00s3500.pt` | Mapper determinista, escala logit sin tope | 8,56 |
| `temperature/baseline_tau_capped_e00s1500.pt` | Mapper determinista, escala logit limitada a 115 | 5,46 |
| `other_checkpoints/baseline_deterministic_e01.pt` | Baseline determinista al final de la época 1 | 9,13 |
| `kept_rule_picks/baseline_deterministic_e01s1000.pt` | Baseline determinista, selección con la regla final | 9,75 |
| `kept_rule_picks/vib_beta0.1_e01s2000.pt` | VIB, beta = 0,1 (ejecución 1), regla final | 11,68 |
| `kept_rule_picks/vib_beta0.5_e00s2000.pt` | beta = 0,5 antes de reanudar, regla final | 9,26 |
| `kept_rule_picks/baseline_noise_e00s2000.pt` | Baseline + ruido aditivo, regla final | 8,26 |
| `kept_rule_picks/baseline_unitnorm_e00.pt` | Baseline + norma unitaria, regla final | 8,85 |
| `kept_rule_picks/baseline_tau_free_e00s1500.pt` | Escala logit sin tope, regla final | 8,47 |
| `kept_rule_picks/baseline_tau_capped_e00s1000.pt` | Escala logit limitada a 115, regla final | 5,61 |

No hay resultados publicados (MMLU, HumanEval, GSM8K u otros) fuera de la tarea de recuperación compuesta; los checkpoints no realizan tareas generativas.

## Requisitos de hardware

- El repositorio contiene solo los mappers (26 ficheros, unos 57 MB en total), por lo que su huella en VRAM es mínima; el coste real de inferencia lo marca el CLIP ViT-L/14 congelado que hay que cargar junto al mapper.
- Una GPU de consumo con al menos 8-12 GB de VRAM permite ejecutar CLIP ViT-L/14 en FP16 y el mapper en memoria; CLIP ViT-L/14 requiere aproximadamente 600 millones de parámetros y el índice de embeddings de la base de imágenes es el que domina el coste de memoria según el tamaño del corpus.
- GPU recomendadas: RTX 3090, RTX 4090, L4, A10G, A100 o H100 para servir lotes grandes de consultas o precomputar índices de millones de imágenes.
- Opciones de despliegue: scripts de evaluación de PyTorch del repositorio (`evaluation/eval_circo_v2.py` y `load_model`); los pesos son `state_dict` de PyTorch cargables con `torch.load(..., weights_only=True)`. No se documentan conversiones a GGUF, ONNX ni integración directa con vLLM, TGI u Ollama.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Backbone | Entrenamiento | Licencia | Disponibilidad | Resultado publicado |
|---|---|---|---|---|---|---|
| VIB-ZSCIR (`vib_beta0.1.pt`) | Mapper VIB para ZS-CIR | CLIP ViT-L/14 congelado | 4M imágenes de CC12M sin captions | MIT | Hugging Face (`mayankkeshari/vib-zscir`) y GitHub | 11,78 mAP@10 en CIRCO test con referencia conservada |
| VIB-ZSCIR baseline determinista | Mapper determinista para ZS-CIR | CLIP ViT-L/14 congelado | 4M imágenes de CC12M sin captions | MIT | Mismo repositorio | 9,19 mAP@10 en el mismo protocolo |
| Otros métodos ZS-CIR (p. ej. métodos basados en triplets o LLM) | Mappers para ZS-CIR | Distintos backbones de CLIP | Triplets de recuperación compuesta o anotaciones con LLM | No disponible | No disponible | No disponibles en la información proporcionada |
| CLIP ViT-L/14 sin mapper | Recuperación imagen-texto | CLIP ViT-L/14 | Preentrenamiento de OpenAI | No disponible en la información | `openai/CLIP` | No disponible para ZS-CIR sin componente de composición |

No se han proporcionado datos de modelos comparables de ZS-CIR (tasaciones de LinCIR, MagicLens, CoVR u otros) en la información disponible, por lo que no se incluyen cifras comparativas adicionales.

## Limitaciones y advertencias

- Los checkpoints no incluyen los pesos de CLIP ViT-L/14: es imprescindible descargar por separado la versión oficial de `openai/CLIP` y respetar su licencia. La licencia MIT de este repositorio solo cubre los mappers publicados.
- El rendimiento en CIRCO es considerablemente más bajo con valores altos de beta (4,28 mAP@10 con beta = 1,0 al final de la época 0) y con la escala logit limitada a 115 (5,46). La selección de checkpoint no es trivial: el criterio de validación original (referencia eliminada) elegiría checkpoints distintos en 7 de las 13 ejecuciones.
- Dos de los checkpoints (`beta/vib_beta0.5_resumed_e01s2500.pt` y `beta/vib_beta1.0_resumed_e01s1000.pt`) se reanudaron tras la época 0 y, según el autor, no corresponden al beta indicado; no deben usarse como referencia de esos valores.
- El artículo indica que el valor de beta se especifica por muestra: la primera época de entrenamiento y la ejecución principal sumaron el KL de forma distinta; conviene revisar la configuración (`config` en cada `.pt`) antes de reproducir resultados.
- La evaluación se realizó en CIRCO con el protocolo de referencia conservada; las métricas no son directamente comparables con números publicados bajo el protocolo de referencia eliminada.
- El modelo solo resuelve recuperación compuesta: no genera texto, no responde preguntas visuales y no tiene modo de razonamiento. No hay datos sobre sesgos; al estar basado en CLIP ViT-L/14 y en CC12M, hereda los sesgos conocidos del backbone y del corpus, aunque el VIB reduce la información específica de la referencia.
- Riesgo de alucinación: no aplica estrictamente por ser un modelo de recuperación, pero el ranking puede devolver imágenes que no cumplen el modificador textual cuando la distribución de la consulta se aleja de la de CLIP.
- Idiomas soportados y calidad multilingüe: no disponibles; dependen del codificador de texto de CLIP ViT-L/14, entrenado principalmente en inglés.
- El repositorio tiene 0 descargas y 0 likes en el momento de redactar la ficha; el autor no documenta despliegue en producción, ni latencias, ni pruebas fuera de CIRCO, por lo que debe validarse antes de adoptarlo en entornos productivos.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/mayankkeshari/vib-zscir
- Código y scripts de evaluación: https://github.com/mk-44/vib-zscir
- Modelo base de la arquitectura: https://github.com/openai/CLIP (`openai/clip-vit-large-patch14`)
- Dataset de entrenamiento: https://huggingface.co/datasets/pixparse/cc12m-wds
- Ficheros de metadata del repositorio: `checkpoints.json` y `SHA256SUMS.txt` dentro de la página de Hugging Face del modelo.
