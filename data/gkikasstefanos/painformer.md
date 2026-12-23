# gkikasstefanos/PainFormer

## Resumen

PainFormer es un modelo fundacional de vision desarrollado por Stefanos Gkikas, Raul Fernandez Rojas y Manolis Tsiknakis (publicado en IEEE Transactions on Affective Computing, 2025) orientado al analisis facial y de biosenales para evaluacion automatica del dolor. Con 19,60 M de parametros, recibe como entrada una imagen facial o una representacion visual de una senal biomedica (EEG, EMG, ECG, GSR) de 224 x 224 pixeles y produce un embedding de 160 dimensiones.

Su relevancia radica en que unifica en un unico espacio de representacion tareas muy dispares —reconocimiento facial, reconocimiento de emociones y analisis de biosenales— mediante preentrenamiento multi-tarea sobre 14 datasets y 10,9 M de muestras. El modelo no genera texto ni responde instrucciones: es un extractor de caracteristicas que debe combinarse con una cabeza downstream (en el paper, un Embedding-Mixer) para la tarea final.

Su tamano reducido (78 MB en safetensors, 5,82 GFLOPs de computo) lo hace especialmente adecuado para despliegue en entornos con recursos limitados, investigacion en affective computing y pipelines de analisis clinico o de monitorizacion del dolor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision transformer con codigo personalizado (`painformer.py`, `trust_remote_code=True`); detalles internos no disponibles en la informacion proporcionada |
| Parametros totales | 19,60 M (19.597.088 en metadatos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de vision; entrada fija de 224 x 224 pixeles) |
| Tipos de cuantizacion | No disponible; pesos en safetensors (fp32/fp16 segun el checkpoint, 78 MB) |
| Idiomas soportados | Ingles (etiqueta `en`; el modelo no procesa texto, la etiqueta aplica a los datasets de preentrenamiento) |
| Licencia | MIT (codigo y pesos) |
| Formato de pesos | safetensors (`model.safetensors`, 78 MB); codigo PyTorch >= 2.0 en `painformer.py` |
| Dimension de salida | Embedding de 160 dimensiones |
| Entrada | Imagen RGB 224 x 224 (rostro o representacion visual de biosenal) |
| Computo por inferencia | 5,82 GFLOPs |
| Pipeline | `image-feature-extraction` |

## Arquitectura y entrenamiento

PainFormer es un modelo de extraccion de caracteristicas visuales entrenado mediante aprendizaje multi-tarea sobre 14 tareas/datasets que suman 10,9 M de muestras. El preentrenamiento combina datasets de imagenes faciales (VGGFace2 con 3,31 M de muestras y 9.131 clases, SpeakingFaces RGB y termico con 0,76 M cada uno, DigiFace-1M, AffectNet, SFace, CASIA-WebFace, RAF-DB basic y compound, Compound FEE-DB) con datasets de biosenales representadas como imagenes (EEG-BST-SZ con 1,50 M de muestras, Silent-EMG con 0,19 M, ECG HBC Dataset con 0,45 M). La normalizacion empleada corresponde a las estadisticas de VGG-Face2 (media [0,6068, 0,4517, 0,3800], desviacion [0,2492, 0,2173, 0,2082]).

La model card no detalla la composicion interna de bloques (numero de capas, dimensiones de atencion, tipo de patch embedding) ni si se aplicaron tecnicas de ajuste como RLHF o DPO, algo por otra parte poco habitual en modelos de vision. El codigo de la arquitectura se distribuye en el propio repositorio (`painformer.py`) y requiere `trust_remote_code=True` al cargarse con `transformers`. El modelo se evalua en el paper acoplado a un modulo denominado Embedding-Mixer, que consume los embeddings de 160 dimensiones y produce la prediccion final de la tarea downstream.

## Capacidades

- Extraccion de embeddings de 160 dimensiones a partir de imagenes faciales o representaciones visuales de biosenales.
- Reconocimiento facial (identidad) como tarea de preentrenamiento.
- Reconocimiento de emociones y expresiones faciales (basicas y compuestas).
- Analisis de biosenales: EEG, EMG, ECG y GSR, siempre que se presenten como imagen o espectrograma.
- Evaluacion automatica del dolor como tarea downstream validada en el paper.
- Capacidad de servir como backbone congelado o ajustable para tareas de clasificacion y regresion sobre las representaciones extraidas.
- No soporta generacion de texto, tool calling, function calling, razonamiento multi-paso ni modo thinking.
- No dispone de capacidades de audio ni de procesamiento de lenguaje natural.

## Casos de uso

- Evaluacion automatica del dolor en entornos clinicos: el modelo extrae embeddings de fotogramas de video (RGB, termico y profundidad) o de senales como ECG, EMG y GSR, que se alimentan a una cabeza clasificadora; en el paper alcanza un 89,08 % de exactitud combinando video y GSR en BioVid (No Pain vs. Very Severe Pain).
- Monitorizacion continua de pacientes: al ser un modelo de 19,60 M de parametros y 5,82 GFLOPs, puede ejecutarse en dispositivos con GPU modesta o incluso CPU para procesar flujos de biosenales en tiempo casi real.
- Investigacion en affective computing: sirve como extractor de caracteristicas congelado para comparar representaciones entre modalidades (facial, EEG, EMG, ECG) dentro de un mismo espacio de 160 dimensiones.
- Sistemas de triaje asistido: combinando la representacion facial con senales fisiologicas para priorizar pacientes en funcion de indicadores de dolor o estres.
- Analisis de expresiones faciales compuestas: los datasets RAF-DB compound y Compound FEE-DB (26 clases) del preentrenamiento permiten reutilizar el modelo para reconocimiento de emociones complejas.
- Clasificacion de senales EEG para deteccion de patrones neurologicos (el dataset EEG-BST-SZ aporta 1,50 M de muestras en el preentrenamiento), convirtiendo las senales en imagenes o espectrogramas.
- Desarrollo de interfaces humano-maquina sensibles al estado afectivo del usuario, usando los embeddings como entrada a politicas de interaccion.

## Benchmarks y rendimiento

Resultados publicados en el paper para la tarea downstream de evaluacion automatica del dolor (embeddings + Embedding-Mixer):

| Dataset | Modalidad | Representacion | Exactitud (%) |
|---|---|---|---|
| BioVid | Video | Fotogramas RGB, termico y profundidad | 76,55 |
| BioVid | ECG | Espectrograma-PSD | 75,49 |
| BioVid | EMG | Forma de onda y espectrograma-PSD | 72,84 |
| BioVid | GSR | Forma de onda | 88,99 |
| BioVid | Video y GSR | RGB, termico, profundidad y forma de onda | 89,08 |
| AI4Pain | Video y fNIRS | Fotogramas RGB y forma de onda | 55,69 |

BioVid: particion A, No Pain vs. Very Severe Pain, validacion cruzada leave-one-subject-out. AI4Pain: tres niveles de dolor, conjunto de test. No se han publicado en la informacion disponible resultados de benchmarks estandar como MMLU, HumanEval o GSM8K, que no aplican a un modelo de vision de este tipo.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (78 MB de pesos mas activaciones de una imagen 224 x 224); en la practica cabe en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU NVIDIA con al menos 2 GB de VRAM (GTX 1050, RTX 3050, RTX 4090, A100, H100); tambien funciona en CPU sin problemas de memoria.
- Cabe en GPU consumer: si, en practicamente todas las GPU consumer modernas e incluso en CPU.
- Opciones de despliegue: carga directa con `transformers` (`AutoModel.from_pretrained` con `trust_remote_code=True`), PyTorch >= 2.0, torchvision y Pillow. No consta soporte especifico para vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; con 5,82 GFLOPs por imagen, el coste por inferencia es muy bajo en GPU consumer.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PainFormer | 19,60 M | Imagen 224 x 224, salida 160-D | 89,08 % en BioVid (video+GSR) | MIT | Hugging Face |
| Tiny-BioMoE | No disponible | Biosenales | No disponible | No disponible | Hugging Face (mismo autor) |
| Modelos de reconocimiento facial tipo ArcFace/InsightFace | No disponible | Imagen facial | No disponible | Varía | Ampliamente disponible |
| Backbones tipo ResNet-50 o ViT-Base | 25 M – 86 M | Imagen 224 x 224 | No disponible | Varía (MIT/Apache en algunos) | Ampliamente disponible |

PainFormer se distingue de los backbones genericos por su preentrenamiento multi-tarea sobre rostro y biosenales, lo que le permite operar en un unico espacio de embedding sobre modalidades muy distintas. Frente a Tiny-BioMoE, del mismo autor, PainFormer cubre tambien imagen facial ademas de biosenales. La comparativa cuantitativa con alternativas genericas no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo es un extractor de caracteristicas: no genera texto ni respuestas, y requiere una cabeza downstream entrenada para cada tarea concreta.
- La exactitud en AI4Pain (55,69 % en tres niveles de dolor) es baja, lo que sugiere dificultades en escenarios con multiples grados de dolor.
- El preentrenamiento se basa en datasets de acceso academico; pueden existir sesgos demograficos, etnicos y de iluminacion heredados de VGGFace2, AffectNet y similares.
- La evaluacion clinica del dolor es un dominio sensible: cualquier uso en produccion sanitaria debe validarse con datos propios y supervision profesional.
- Requiere `trust_remote_code=True` al cargarse con `transformers`, lo que implica ejecutar codigo del autor; conviene auditar `painformer.py` antes de desplegarlo.
- La etiqueta de idioma es `en` y no hay capacidades multilingues; el modelo no procesa texto.
- La licencia MIT permite uso comercial sin restricciones, pero no exime de responsabilidad etica ni regulatoria en aplicaciones medicas.
- No se dispone de informacion sobre robustez frente a imagenes fuera de dominio, oclusiones faciales o calidad deficiente de senales.

## Enlaces

- Hugging Face: https://huggingface.co/gkikasstefanos/PainFormer
- Paper IEEE (open access): https://ieeexplore.ieee.org/document/11150483
- DOI: https://doi.org/10.1109/TAFFC.2025.3605475
- arXiv: https://arxiv.org/abs/2505.01571
- GitHub: https://github.com/GkikasStefanos/PainFormer
- Tiny-BioMoE (modelo relacionado del mismo autor): https://huggingface.co/gkikasstefanos/Tiny-BioMoE
- Licencia: https://huggingface.co/gkikasstefanos/PainFormer/blob/main/LICENSE
