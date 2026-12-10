# lintw/HealthGPT-Pro-8B

## Resumen

HealthGPT-Pro-8B es un modelo de lenguaje multimodal de gran tamano (MLLM) especializado en el dominio medico, desarrollado por el autor lintw y publicado en Hugging Face bajo licencia Apache 2.0. Se construye mediante fine-tuning supervisado sobre Qwen/Qwen3-VL-8B-Instruct, lo que le aporta una base solida de instrucciones generales sobre la que se anade conocimiento medico especializado. El modelo procesa texto, imagenes medicas 2D y volumenes 3D, cubriendo catorce modalidades que incluyen tomografia computarizada, resonancia magnetica, rayos X, ecografia, histopatologia, dermatoscopia y endoscopia, entre otras.

La propuesta diferencial frente a otros Med-MLLM es su receta de entrenamiento en dos etapas: 3 millones de muestras para alineamiento y 10 millones para SFT, manteniendo una proporcion sustancial de datos generales para preservar la capacidad de seguir instrucciones. Esto evita el deterioro tipico de los modelos medicos sobreajustados al dominio. Con 8.767 millones de parametros, ocupa un punto medio en la familia HealthGPT-Pro (4B, 8B y 27B) y esta pensado para investigacion, no para diagnostico clinico.

En el momento de su publicacion, el modelo destaca por obtener resultados competitivos en benchmarks medicos de texto y multimodalidad, superando a alternativas de mayor tamano en varias tareas y situandose cerca de modelos de 32B en la media agregada de benchmarks multimodales (69,0 frente a 70,6 de Hulu-Med-32B). Su ventana de contexto y su soporte para razonamiento multimodal lo hacen relevante para pipelines de analisis medico asistido por IA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (base Qwen3-VL-8B-Instruct), vision-lenguaje |
| Parametros totales | 8.767.123.696 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Tamano del repositorio | 17,5 GB |
| Pipeline | image-text-to-image (segun metadatos de Hugging Face) |
| Modalidades de entrada | texto, imagen 2D, volumen 3D |
| Modelo base | Qwen/Qwen3-VL-8B-Instruct |

## Arquitectura y entrenamiento

HealthGPT-Pro-8B se apoya en la arquitectura de Qwen3-VL-8B-Instruct, un transformer multimodal que combina un codificador visual con un modelo de lenguaje para procesar entradas de imagen y texto. Sobre esta base, el autor aplica una receta de entrenamiento en dos etapas: una primera fase de alineamiento con 3 millones de muestras y una segunda fase de fine-tuning supervisado (SFT) con 10 millones de muestras. No se especifica en la informacion disponible si se emplearon tecnicas de RLHF o DPO adicionales.

Una decision de diseno destacable es la inclusion de una proporcion significativa de datos generales junto con los datos medicos, lo que preserva la capacidad de seguir instrucciones que suele degradarse en modelos ajustados exclusivamente en el dominio clinico. El modelo cubre catorce modalidades de imagen medica (tomografia computarizada, fotografia digital, fotografia de fondo de ojo, imagen de reflectancia infrarroja, resonancia magnetica, tomografia de coherencia optica, dermatoscopia, endoscopia, microscopia, rayos X, ecografia, histopatologia, colposcopia y texto), lo que implica un corpus de entrenamiento muy heterogeneo en formatos y escalas. No se detalla en la informacion disponible la composicion exacta del dataset ni innovaciones como decodificacion especulativa o atencion lineal.

## Capacidades

- Comprension de texto medico: responde preguntas clinicas, interpreta casos y razona sobre conocimiento biomedico.
- Analisis de imagenes medicas 2D en multiples modalidades (radiografia, ecografia, dermatoscopia, endoscopia, histopatologia, fondo de ojo, OCT, entre otras).
- Procesamiento de volumenes 3D medicos, incluyendo tomografia computarizada y resonancia magnetica volumetrica.
- Razonamiento multimodal combinando texto e imagen en una misma consulta.
- Capacidad de seguir instrucciones generales, preservada mediante la mezcla de datos generales en el entrenamiento.
- Soporte multilingue limitado a ingles y chino.
- No se especifica en la informacion disponible soporte explicito de tool calling, function calling ni modo de razonamiento extendido (etiquetas think).

## Casos de uso

- Apoyo a la lectura de radiografias en investigacion: el modelo puede recibir una imagen de rayos X junto con una pregunta en texto y generar una descripcion o respuesta estructurada, adecuado por su entrenamiento especifico en la modalidad de rayos X.
- Analisis de volumenes de tomografia computarizada: gracias a su soporte de entrada 3D, permite experimentar con tareas de clasificacion y descripcion de estudios CT en entornos de investigacion.
- Triaje asistido en imagenes de fondo de ojo: el modelo puede procesar fotografias de retina y responder preguntas sobre hallazgos, util para prototipos de cribado en investigacion oftalmologica.
- Generacion de informes descriptivos a partir de imagenes de histopatologia o dermatoscopia: su cobertura de microscopia y dermatoscopia lo hace util para experimentar con generacion de texto asociado a imagenes de tejido.
- Evaluacion comparativa de Med-MLLM: sirve como referencia en pipelines de benchmarking medico, dado que el autor publica resultados en MMMU-Med, VQA-RAD, SLAKE, PathVQA y otros conjuntos.
- Asistencia en educacion medica: puede emplearse para generar explicaciones y preguntas de practica sobre casos clinicos con soporte de imagen, manteniendo capacidad de instruccion general.
- Investigacion en alineamiento multimodal: la receta de dos etapas con mezcla de datos generales y medicos lo convierte en un caso de estudio para analizar como preservar instrucciones al especializar un modelo.

## Benchmarks y rendimiento

Resultados publicados por el autor en la model card. La columna "Avg." es la media agregada del conjunto correspondiente.

Benchmarks de texto medico:

| Modelo | MMLU-Med | MMLU-Pro-Med | MMedBench | MedBullets | MedMCQA | MedQA | MedXpertQA-Text | PubMedQA | SuperGPQA-Medical | Avg. |
|---|---|---|---|---|---|---|---|---|---|---|
| Qwen3-VL-8B | 79,8 | 57,4 | 65,9 | 51,3 | 61,1 | 65,9 | 12,8 | 76,2 | 30,2 | 55,6 |
| Lingshu-7B | 75,8 | 53,5 | 64,5 | 57,8 | 56,6 | 64,4 | 16,9 | 76,8 | 29,9 | 55,1 |
| Hulu-Med-7B | 79,5 | 60,6 | 72,8 | 61,5 | 67,6 | 73,5 | 19,6 | 77,4 | 31,1 | 60,4 |
| HealthGPT-Pro-8B | 83,1 | 64,1 | 71,4 | 60,6 | 68,5 | 71,3 | 18,3 | 79,2 | 35,4 | 61,3 |
| Lingshu-32B | 85,5 | 70,4 | 80,8 | 70,2 | 65,6 | 74,3 | 22,6 | 79,2 | 43,8 | 65,8 |
| Hulu-Med-32B | 88,1 | 73,0 | 83,6 | 71,0 | 72,3 | 80,4 | 25,0 | 80,6 | 45,4 | 68,8 |
| HealthGPT-Pro-27B | 93,2 | 73,7 | 85,0 | 80,7 | 74,9 | 84,8 | 35,0 | 80,9 | 47,2 | 72,8 |

Benchmarks multimodales medicos:

| Modelo | MMMU-Med | VQA-RAD | SLAKE | PathVQA | MedXpertQA-MM | MedFrameQA | OmniMedVQA-Mini | PMC-VQA | M3D-MCQ | CT-RATE-MCQ | AMOS-MM-MCQ | Avg. |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Qwen3-VL-8B | 46,5 | 63,4 | 80,2 | 58,3 | 18,7 | 46,4 | 73,0 | 55,6 | 59,5 | 61,6 | 51,2 | 55,9 |
| Lingshu-7B | 47,3 | 66,7 | 81,9 | 61,0 | 25,5 | 52,6 | 82,4 | 57,2 | 64,1 | 68,3 | 62,7 | 60,9 |
| Hulu-Med-7B | 50,5 | 77,2 | 85,8 | 64,2 | 28,3 | 57,4 | 77,7 | 57,3 | 80,4 | 76,2 | 70,5 | 66,0 |
| HealthGPT-Pro-8B | 54,7 | 78,4 | 85,0 | 70,7 | 25,3 | 63,6 | 80,2 | 61,1 | 81,6 | 86,0 | 72,2 | 69,0 |
| Lingshu-32B | 62,1 | 68,9 | 89,9 | 85,8 | 30,4 | 60,3 | 83,5 | 65,2 | 64,8 | 74,3 | 65,9 | 68,3 |
| Hulu-Med-32B | 42,8 | 72,9 | 91,6 | 90,0 | 35,7 | 60,9 | 81,2 | 64,3 | 79,3 | 82,8 | 75,0 | 70,6 |
| HealthGPT-Pro-27B | 68,3 | 68,9 | 92,6 | 87,2 | 44,1 | 62,6 | 79,8 | 70,0 | 84,9 | 89,9 | 80,3 | 75,3 |

## Requisitos de hardware

- VRAM estimada para inferencia: con pesos en safetensors (17,5 GB en bf16), se necesitan aproximadamente 18-20 GB de VRAM solo para los pesos; en cuantizacion de 8 bits, en torno a 9-10 GB, y en 4 bits, unos 5-6 GB, aunque estas cifras son estimaciones dado que el autor no publica cuantizaciones oficiales.
- GPU recomendadas: A100 40 GB, H100 80 GB o L40S para inferencia en precision completa; RTX 4090 (24 GB) puede alojar los pesos en bf16 con margen limitado para el contexto.
- Cabe en GPU de consumo: si, en RTX 4090 y potencialmente en RTX 3090 (24 GB) en bf16; en GPUs de 16 GB requeriria cuantizacion.
- Opciones de despliegue: el autor recomienda un entorno Python 3.12 con PyTorch y CUDA; al estar basado en Qwen3-VL, es compatible con frameworks como vLLM, TGI o llama.cpp en la medida en que soporten la arquitectura Qwen3-VL (no confirmado en la informacion disponible).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Avg. texto medico | Avg. multimodal | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| HealthGPT-Pro-8B | 8,8B | no disponible | 61,3 | 69,0 | Apache 2.0 | Hugging Face, ModelScope |
| Hulu-Med-7B | 7B (aprox.) | no disponible | 60,4 | 66,0 | no disponible | Hugging Face |
| Lingshu-7B | 7B (aprox.) | no disponible | 55,1 | 60,9 | no disponible | Hugging Face |
| Qwen3-VL-8B (base) | 8B (aprox.) | no disponible | 55,6 | 55,9 | no disponible | Hugging Face |

Frente a su modelo base Qwen3-VL-8B, HealthGPT-Pro-8B mejora de forma clara en ambos agregados (61,3 frente a 55,6 en texto y 69,0 frente a 55,9 en multimodal). Frente a Hulu-Med-7B, lo supera en texto y multimodal, y frente a Lingshu-7B la ventaja es aun mayor. Los modelos de 32B de la misma familia y de la competencia siguen por delante en la mayoria de tareas.

## Limitaciones y advertencias

- Uso previsto exclusivamente para investigacion; el autor advierte explicitamente que no debe sustituir el juicio clinico profesional, el diagnostico ni el tratamiento.
- Riesgo de alucinacion en respuestas medicas, especialmente en casos fuera de la distribucion del entrenamiento o con imagenes de baja calidad.
- Idiomas limitados a ingles y chino; no se garantiza un rendimiento fiable en castellano.
- Sesgos potenciales derivados de la composicion del dataset de entrenamiento (3M de alineamiento y 10M de SFT), no detallada en la informacion disponible.
- No se especifican la longitud de contexto ni los tipos de cuantizacion soportados, lo que limita la planificacion de despliegues en produccion.
- Licencia Apache 2.0 permite uso comercial, pero dada la naturaleza medica del modelo, cualquier aplicacion en salud requiere validacion regulatoria independiente.
- El pipeline declarado en Hugging Face es "image-text-to-image", lo que puede no reflejar con precision el uso principal (comprension y generacion de texto a partir de imagen); conviene verificar el comportamiento real antes de integrarlo.

## Enlaces

- Hugging Face: https://huggingface.co/lintw/HealthGPT-Pro-8B
- Modelo hermano 4B: https://huggingface.co/lintw/HealthGPT-Pro-4B
- Modelo hermano 27B: https://huggingface.co/lintw/HealthGPT-Pro-27B
- ModelScope 8B: https://modelscope.cn/models/TianweiLin/HealthGPT-Pro-8B
- ModelScope 4B: https://modelscope.cn/models/TianweiLin/HealthGPT-Pro-4B
- Pagina del proyecto: https://lin-tianwei.github.io/healthgpt-pro.github.io/
- Paper referenciado (arXiv:2502.09838): https://arxiv.org/abs/2502.09838
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-8B-Instruct
