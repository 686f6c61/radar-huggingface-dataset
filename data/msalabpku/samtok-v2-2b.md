# MSALabPKU/SAMTok-v2-2B

## Resumen

SAMTok-v2-2B es un modelo de lenguaje multimodal (MLLM) de 2.000 millones de parametros desarrollado por MSALabPKU (Multimedia Semantic Analytics Lab, Universidad de Pekin), construido mediante fine-tuning sobre Qwen/Qwen3.5-2B. Su propuesta central es representar cualquier objeto de una imagen como dos tokens discretos del vocabulario, de modo que el backbone Qwen, sin modificaciones estructurales, unifica segmentacion a nivel de pixel y tareas generales de vision-lenguaje mediante prediccion estandar del siguiente token. No incorpora cabezas de segmentacion externas.

El modelo forma parte de una familia (0.8B, 2B, 4B, 9B y 27B) y se apoya en dos piezas adicionales: el tokenizador flexible SAMTok-v2-Tokenizer (basado en SAM 2.1 Hiera-Large), que codifica prompts de punto, caja o mascara en un codigo fijo de 2 tokens con RVQ de 2 x 2.048 y los decodifica de vuelta a mascaras de pixel; y un entrenamiento intermedio sobre DenseWorld-v2, con 11,2 millones de imagenes SA-1B, 1.010 millones de mascaras y captions densos frase-a-mascara.

Es relevante porque aborda en un unico checkpoint tareas que habitualmente requieren arquitecturas separadas: segmentacion referida y multirronda, captioning denso con mascaras inline, comprension de regiones con prompts flexibles y VQA general. La version de 2B obtiene 79,3 en GRES y 62,2 en DGC, muy por encima de alternativas de mayor tamano como Sa2VA-8B (39,0 y 26,5 respectivamente), con licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer autoregresivo multimodal (backbone Qwen3.5) con tokenizacion discreta de objetos via RVQ |
| Parametros totales | 2B (backbone); el tokenizador SAMTok-v2-Tokenizer es un componente separado basado en SAM 2.1 Hiera-Large |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en, zh, multilingual |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers); no se mencionan GGUF ni otros formatos |

## Arquitectura y entrenamiento

SAMTok-v2 mantiene el backbone Qwen3.5-2B sin cambios estructurales y anade un vocabulario de tokens de objeto: cada objeto se representa como 2 tokens discretos producidos por un tokenizador RVQ de 2 x 2.048 entradas. El tokenizador acepta prompts flexibles (punto, caja, mascara o combinaciones) y dispone de un decodificador que reconstruye mascaras de pixel a partir de los tokens, lo que permite que la segmentacion se formule como generacion de texto estandar. El entrenamiento consta de una fase de mid-training llamada DenseWorld-v2, que escala la alineacion visual-lenguaje con 11,2 millones de imagenes SA-1B, 1.010 millones de mascaras y captions densos frase-a-mascara, seguida de una fase de RL multi-experto y destilacion (MOPD) que consolida varios expertos especializados por tarea en un unico checkpoint preservando el rendimiento general de VQA.

La innovacion principal es la unificacion de grounding a nivel de pixel y razonamiento vision-lenguaje en una sola interfaz autoregresiva, sin cabezas externas ni cambios en el backbone. El modelo se distribuye con la libreria transformers y la etiqueta endpoints_compatible, lo que sugiere compatibilidad con Inference Endpoints de Hugging Face.

## Capacidades

- Segmentacion referida (RES), segmentacion referida generalizada (GRES) y segmentacion multirronda (MRRS): segmenta objetivos unicos, multiples o ausentes a partir de expresiones en lenguaje natural, en conversaciones de uno o varios turnos.
- Captioning denso con grounding (DGC): genera descripciones detalladas de escena con mascaras de objeto inline asociadas a cada frase mencionada, incluyendo relaciones uno-a-muchos.
- Comprension de regiones con prompt flexible (REGC): describe regiones indicadas por puntos, cajas, mascaras o combinaciones de ellos.
- VQA general: conserva razonamiento multimodal y respuesta a preguntas sobre imagenes dentro del mismo checkpoint.
- Prompts visuales flexibles: el tokenizador acepta punto, caja o mascara de forma intercambiable.
- Capacidades multilingues: ingles, chino y otros idiomas (etiqueta multilingual).
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Modo thinking o etiquetas think: no disponible en la informacion proporcionada.
- Audio: no soportado segun la informacion disponible.

## Casos de uso

- Anotacion automatica de datasets de segmentacion: el modelo genera mascaras y captions densos frase-a-mascara sobre imagenes SA-1B o COCO, lo que permite preetiquetar corpus a gran escala y reducir el coste de anotacion humana antes de una revision manual.
- Edicion de imagen asistida por lenguaje: dada una expresion como "la taza de la izquierda", el modelo emite los dos tokens de objeto que el tokenizador decodifica en una mascara de pixel utilizable como mascara de inpainting o recorte.
- Asistentes conversacionales sobre imagenes: la segmentacion multirronda (MRRS, 80,4 en el benchmark) permite mantener dialogos en los que el usuario refina sucesivamente el objeto de interes sin reiniciar el contexto visual.
- Accesibilidad y descripcion de escenas: el captioning denso con mascaras inline (DGC, 62,2) sirve para generar descripciones estructuradas de imagenes en las que cada entidad mencionada queda localizada espacialmente.
- Analisis de regiones en inspeccion visual: con prompts de caja o punto, el modelo describe el contenido de una region concreta, util en control de calidad industrial o analisis de imagenes medicas asistido.
- Sistemas de busqueda visual con grounding: indexar objetos por su representacion en tokens discretos y recuperar regiones a partir de consultas textuales, apoyandose en la coherencia entre captioning y segmentacion del mismo checkpoint.
- Prototipado en entornos con recursos limitados: con solo 2B parametros y licencia Apache 2.0, es viable desplegarlo en una unica GPU consumer para demos y pipelines internos.

## Benchmarks y rendimiento

Resultados publicados en la model card (las columnas RES, Re-RES, GRES, MRRS, DGC, REGC y VQA corresponden a las metricas definidas por los autores; no se especifica el detalle de cada una en la informacion disponible):

| Metodo | Escala | RES | Re-RES | GRES | MRRS | DGC | REGC | VQA |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| SAMTok-v2-0.8B | 0,8B | 75,2 | 82,2 | 74,4 | 78,2 | 59,7 | 59,2 | 63,9 |
| **SAMTok-v2-2B** | **2B** | **77,1** | **83,9** | **79,3** | **80,4** | **62,2** | **60,8** | **73,0** |
| SAMTok-v2-4B | 4B | 78,4 | 85,0 | 79,5 | 81,7 | 65,5 | 68,6 | no disponible |
| SAMTok (Qwen3-VL-4B) | 4B | 78,7 | 85,4 | 71,3 | 80,6 | 28,4 | 62,3 | 76,6 |
| SAMTok (Qwen3-VL-8B) | 8B | 79,5 | 86,1 | 72,0 | 81,3 | 31,7 | 63,2 | 76,6 |
| Sa2VA-4B | 4B | 80,2 | 85,8 | 39,4 | 75,5 | 28,8 | 46,7 | 63,6 |
| Sa2VA-8B | 8B | 80,9 | 86,6 | 39,0 | 76,5 | 26,5 | 42,6 | 71,9 |
| HiMTok-8B | 8B | 76,5 | 80,2 | 58,9 | 11,7 | no disponible | 35,3 | 36,4 |
| STAMP-2B-uni | 2B | 80,3 | 87,5 | 36,3 | 11,8 | no disponible | 38,9 | 64,5 |
| Qwen3.5-4B | 4B | no disponible | no disponible | no disponible | no disponible | no disponible | 53,4 | 79,6 |
| Qwen3.5-9B | 9B | no disponible | no disponible | no disponible | no disponible | no disponible | 52,5 | 80,8 |

Lectura destacada: SAMTok-v2-2B supera en GRES (79,3) y DGC (62,2) a todos los modelos comparados de mayor tamano, incluidos Sa2VA-8B y SAMTok-8B, y mantiene un VQA de 73,0, por encima de Sa2VA-8B (71,9) y STAMP-2B (64,5), aunque por debajo de los Qwen3.5 base (79,6-80,8).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Como referencia orientativa por tamano, un modelo de 2B en FP16 requiere aproximadamente 4-5 GB solo para pesos, a los que hay que sumar el tokenizador SAM 2.1 Hiera-Large y las activaciones de vision; en cuantizacion de 8 bits o 4 bits el consumo baja sustancialmente, pero no se han publicado cifras oficiales.
- GPU recomendadas: no disponible. Por tamano, el modelo es compatible con GPUs consumer de gama media-alta; no se especifican modelos concretos.
- Cabe en GPU consumer: previsiblemente si, dado el tamano de 2B, aunque no hay confirmacion oficial en la informacion disponible.
- Opciones de despliegue: libreria transformers; la etiqueta endpoints_compatible sugiere despliegue en Hugging Face Inference Endpoints. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | GRES | DGC | VQA | Licencia | Disponibilidad |
|---|---:|---|---:|---:|---:|---|---|
| SAMTok-v2-2B | 2B | no disponible | 79,3 | 62,2 | 73,0 | Apache 2.0 | Hugging Face |
| Sa2VA-8B | 8B | no disponible | 39,0 | 26,5 | 71,9 | no disponible | Hugging Face |
| SAMTok (Qwen3-VL-8B) | 8B | no disponible | 72,0 | 31,7 | 76,6 | no disponible | Hugging Face |
| STAMP-2B-uni | 2B | no disponible | 36,3 | no disponible | 64,5 | no disponible | Hugging Face |

SAMTok-v2-2B ofrece el mejor equilibrio entre tareas de grounding (GRES, DGC) y VQA de la comparativa, con la mitad de parametros que Sa2VA-8B y SAMTok-8B, y bajo licencia Apache 2.0. Su punto debil relativo es RES y Re-RES, donde Sa2VA-8B y STAMP-2B obtienen valores ligeramente superiores.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la informacion disponible; al derivar de Qwen3.5 y de datos SA-1B/COCO, es previsible heredar sesgos de esos corpus, pero no hay analisis publicado.
- Riesgo de alulcinacion: no cuantificado en la model card; como modelo generativo autoregresivo, puede producir frases o mascaras no fieles a la imagen, especialmente en escenas densas.
- Limitaciones de contexto e idioma: la longitud de contexto no se especifica; los idiomas declarados son ingles, chino y multilingue, sin garantias explicitas para el castellano.
- Dependencia del tokenizador externo: la segmentacion requiere cargar SAMTok-v2-Tokenizer (SAM 2.1 Hiera-Large) ademas del modelo de lenguaje, lo que incrementa los requisitos de memoria y la complejidad del pipeline.
- Plantillas de prompt pendientes: la model card indica "coming soon" para las plantillas de prompt y ejemplos de inferencia de las cuatro capacidades, por lo que la integracion practica exige consultar el repositorio de GitHub.
- Paper no publicado: el enlace al paper apunta a un identificador arXiv placeholder (XXXX.XXXXX), sin referencia verificable.
- Licencia: Apache 2.0 permite uso comercial, pero conviene revisar las condiciones de los modelos base (Qwen3.5) y del tokenizador (SAM 2.1) antes de desplegar en produccion.
- Madurez: el modelo se publico el 8 de diciembre de 2026 con 0 descargas y 0 likes en el momento de la consulta, por lo que carece de validacion independiente de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MSALabPKU/SAMTok-v2-2B
- Pagina del proyecto: https://samtok-v2.harboryuan.workers.dev/
- Repositorio GitHub: https://github.com/Multimedia-Semantic-Analytics-Lab/SAMTok-v2
- Paper: https://arxiv.org/abs/XXXX.XXXXX (identificador placeholder, no verificable)
- Coleccion en Hugging Face: https://huggingface.co/collections/MSALabPKU/samtok-v2-6b1752ff172c86ff9f674555
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Tokenizador: https://huggingface.co/MSALabPKU/SAMTok-v2-Tokenizer
- Dataset DenseWorld-v2: https://huggingface.co/datasets/MSALabPKU/DenseWorld-v2
- Dataset Re-RES: https://huggingface.co/datasets/MSALabPKU/Re-RES
- Dataset DGC-Bench: https://huggingface.co/datasets/MSALabPKU/DGC-Bench
- Variantes de la familia: https://huggingface.co/MSALabPKU/SAMTok-v2-0.8B, https://huggingface.co/MSALabPKU/SAMTok-v2-4B, https://huggingface.co/MSALabPKU/SAMTok-v2-9B, https://huggingface.co/MSALabPKU/SAMTok-v2-27B
- Modelos comparados: https://huggingface.co/ByteDance/Sa2VA-8B, https://huggingface.co/zhouyik/Qwen3-VL-8B-SAMTok, https://huggingface.co/JiaZL/STAMP-2B-uni, https://huggingface.co/yayafengzi/InternVL2_5-HiMTok-8B
