# MSALabPKU/SAMTok-v2-Tokenizer

## Resumen

SAMTok-v2-Tokenizer es un tokenizador de regiones y objetos desarrollado por el laboratorio MSALabPKU. Su funcion no es generar texto ni imagenes, sino convertir cualquier region de una imagen (definida mediante un punto, una caja, una mascara o una combinacion de ellos) en dos codigos discretos, y reconstruir a partir de esos dos codigos una mascara de pixeles. Se trata, por tanto, de un componente de infraestructura para modelos multimodales que necesitan representar objetos de forma compacta y unificada.

El modelo se inicializa a partir de SAM 2.1 Hiera-L de Meta (los codificadores de imagen y de prompt permanecen congelados durante el entrenamiento) y anade un cuantizador VQ residual de dos niveles con 2.048 entradas por nivel. El resultado es un vocabulario de objetos de 2.048 x 2.048 combinaciones posibles, mapeadas a etiquetas especiales del tipo token de inicio, codigo de nivel 1, codigo de nivel 2 y token de fin. Con 584 millones de parametros y un repositorio de 3,2 GB, es el tokenizador compartido por toda la familia SAMTok-v2 de modelos MLLM (0,8B, 2B, 4B, 9B y 27B).

Su relevancia actual radica en que resuelve el problema de la representacion discreta de regiones con un unico formato independiente del tipo de prompt: puntos, cajas y mascaras se proyectan al mismo espacio de dos tokens gracias al entrenamiento con prompt dropout sobre SA-1B. Frente a la primera version de SAMTok, las metricas de reconstruccion de mascara mejoran de forma muy sustancial (por ejemplo, IoU con prompt de punto pasa de 5,6 a 62,6), lo que lo convierte en una pieza practica para tareas de segmentacion y captioning de regiones dentro de pipelines multimodales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (backbone SAM 2.1 Hiera-L) con cuantizador VQ residual de dos niveles |
| Parametros totales | 584.225.846 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; procesa imagenes y prompts de region) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de vision, sin capacidades linguisticas) |
| Licencia | Apache 2.0 (con excepcion: los tensores no usados del text encoder de SAM 3 se rigen por la SAM License) |
| Formato de pesos | safetensors (model.safetensors + config.json); checkpoint de inicializacion sam2.1_hiera_large.pt |
| Libreria | sam2 |
| Pipeline | mask-generation |
| Modelo base | facebook/sam2.1-hiera-large (finetune) |
| Tamano del repositorio | 3,2 GB |
| Variante | t2d2k2048 (2 tokens, 2048 entradas por nivel) |

## Arquitectura y entrenamiento

La arquitectura parte de SAM 2.1 Hiera-L: un codificador de imagen jerarquico y un codificador de prompt que se mantienen congelados durante el entrenamiento. Sobre esa base se anade un cuantizador de cuantizacion vectorial residual (RVQ) de dos niveles, cada uno con un codebook de 2.048 entradas. La salida del codificador se cuantiza en dos pasos residuales, de modo que cada region queda representada por el par (c1, c2), que se serializa como una secuencia de etiquetas especiales: token de inicio, token del codigo c1 con formato de cuatro digitos, token del codigo 2048+c2 y token de fin.

El entrenamiento se realizo sobre SA-1B con prompt dropout, una tecnica que fuerza al modelo a mapear puntos, cajas y mascaras al mismo espacio latente de dos tokens, de forma que la representacion sea agnostica al tipo de prompt de entrada. El modelo card no detalla el numero exacto de tokens de entrenamiento ni si se emplearon tecnicas de RLHF o DPO (no aplicables en un tokenizador de este tipo). La innovacion principal es precisamente esa unificacion de prompts y la compresion extrema de una region a solo dos codigos discretos, lo que facilita su insercion en el vocabulario de un MLLM. Los tensores del text encoder de SAM 3 presentes en el checkpoint no se utilizan en inferencia y se omiten al cargar el modelo.

## Capacidades

- Codificacion de regiones de imagen a dos codigos discretos a partir de un punto, una caja, una mascara o combinaciones de ellos.
- Decodificacion de dos codigos de vuelta a una mascara de pixeles booleana con dimensiones (1, H, W).
- Representacion unificada: puntos, cajas y mascaras producen tokens en el mismo espacio latente.
- Re-codificacion de mascaras generadas para alimentar modelos SAMTok-v2 en tareas de captioning de regiones.
- Soporte de entrada por lotes mediante `encode_prompts` y `decode` con tensores de pixeles.
- Integracion con la familia de MLLM SAMTok-v2 (0,8B, 2B, 4B, 9B y 27B) como tokenizador de objetos compartido.
- Generacion de mascaras de segmentacion (pipeline mask-generation).
- No dispone de capacidades de generacion de texto, razonamiento linguistico, codigo, matematicas, tool calling ni agentes: es un componente puramente visual.

## Casos de uso

- Segmentacion interactiva en herramientas de anotacion: el usuario hace clic en un punto o dibuja una caja y el tokenizador devuelve la mascara del objeto, lo que permite acelerar el etiquetado de datasets de vision por computador.
- Captioning de regiones en pipelines multimodales: se codifica una region a dos tokens, se decodifica a mascara y se re-codifica para alimentar un MLLM SAMTok-v2 que describe el objeto; el formato de dos tokens reduce la longitud de secuencia frente a representaciones densas.
- Integracion en asistentes visuales: dado un objeto seleccionado por el usuario, el sistema obtiene una representacion discreta compacta que puede insertarse directamente en el vocabulario de un modelo de lenguaje multimodal.
- Preprocesado para tareas de edicion o manipulacion de imagenes: la mascara reconstruida sirve como region de interes para modelos posteriores de inpainting o edicion guiada.
- Busqueda y recuperacion de objetos por region: los codigos discretos permiten indexar regiones de forma compacta y comparar representaciones entre imagenes de un mismo dominio.
- Automatizacion de anotacion en dominios especificos (medico, satelital, industrial): el modelo acepta mascaras y cajas como prompt, lo que permite reutilizar anotaciones parciales existentes para generar mascaras completas.
- Evaluacion y control de calidad de segmentaciones: la re-codificacion de una mascara y su decodificacion posterior permite medir la fidelidad de la representacion (IoU y Boundary F) en un pipeline de validacion.

## Benchmarks y rendimiento

Resultados de IoU y Boundary F-score (%) sobre 5.000 mascaras de COCO, LVIS, ADE20K, EntitySeg y Cityscapes (tabla 1 y apendice D.1 del paper):

| Tokenizador | Metrica | Point | Box | Mask | Point + Box | Point + Mask | Box + Mask |
|---|---|---|---|---|---|---|---|
| SAMTok | IoU | 5,6 | 12,3 | 22,7 | 14,8 | 40,6 | 71,2 |
| SAMTok-v2 | IoU | 62,6 | 67,7 | 70,9 | 69,6 | 71,9 | 71,8 |
| SAMTok | Boundary F | 10,0 | 18,1 | 29,1 | 20,8 | 49,7 | 87,6 |
| SAMTok-v2 | Boundary F | 79,9 | 86,9 | 86,7 | 88,2 | 90,2 | 90,6 |

No se han publicado en la informacion disponible resultados de benchmarks de otros modelos comparables (MMLU, HumanEval, GSM8K u otros), ya que no aplican a un tokenizador de regiones.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 584 millones de parametros en precision completa (fp32) el peso ronda los 2,3 GB, y en fp16/bf16 alrededor de 1,2 GB, a lo que hay que sumar la memoria del codificador de imagen y de las activaciones.
- GPU recomendadas: cualquier GPU con al menos 4-8 GB de VRAM para inferencia en fp16; el ejemplo oficial usa `cuda` sin especificar modelo.
- Cabe en GPU de consumo: si, previsiblemente en tarjetas como RTX 3060, RTX 4060, RTX 4070 o superiores, dado el tamano del modelo.
- Opciones de despliegue: el paquete oficial `SAMTok-v2` con extra `[inference]` (PyTorch y libreria sam2). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Tipo de representacion | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SAMTok-v2-Tokenizer | 584 M | 2 tokens discretos (RVQ 2x2048) | no aplica | Apache 2.0 (con excepcion SAM 3) | Hugging Face |
| SAMTok (v1) | no disponible | tokens discretos | no aplica | no disponible | Hugging Face |
| SAM 2.1 Hiera-L (base) | no disponible | mascaras densas | no aplica | Apache 2.0 | Hugging Face / GitHub |

La comparacion cuantitativa disponible se limita a las metricas de reconstruccion frente a SAMTok v1 recogidas en la seccion de benchmarks, donde SAMTok-v2 supera ampliamente a su predecesor en todos los ajustes de prompt. No se dispone de datos de otros tokenizadores de regiones comparables en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no razona linguisticamente y no soporta tool calling ni agentes.
- La calidad de reconstruccion depende del tipo de prompt: con un unico punto el IoU es de 62,6, mientras que con mascara alcanza 70,9-71,9; conviene usar cajas o mascaras cuando la precision sea critica.
- La compresion a solo dos codigos impone un limite teorico de fidelidad en objetos muy complejos o con bordes finos.
- Los tensores no usados del text encoder de SAM 3 (`model.text_encoder.*` y `model.text_proj.*`) no estan cubiertos por Apache 2.0 y se rigen por la SAM License; deben revisarse antes de un uso comercial que los involucre.
- Las imagenes de entrenamiento SA-1B no se redistribuyen con el modelo.
- No se documentan sesgos especificos ni tasas de alucinacion (no aplica el concepto de alucinacion textual, aunque si puede haber mascaras incorrectas en regiones ambiguas).
- Requiere Python >= 3.10 y una version de PyTorch compatible con el driver CUDA; el repositorio debe clonarse con submodulos.
- No se dispone de informacion sobre cuantizaciones oficiales ni sobre rendimiento en produccion a gran escala.

## Enlaces

- Hugging Face: https://huggingface.co/MSALabPKU/SAMTok-v2-Tokenizer
- Pagina del proyecto: https://samtok-v2.harboryuan.workers.dev/
- GitHub: https://github.com/Multimedia-Semantic-Analytics-Lab/SAMTok-v2
- Paper (arXiv 2612.14240): https://arxiv.org/abs/2612.14240
- Coleccion SAMTok-v2 en Hugging Face: https://huggingface.co/collections/MSALabPKU/samtok-v2-6b1752ff172c86ff9f674555
- Notebook de demostracion: https://github.com/Multimedia-Semantic-Analytics-Lab/SAMTok-v2/blob/main/notebooks/demo.ipynb
- Paper SAM 2 (arXiv 2408.00714): https://arxiv.org/abs/2408.00714
- Repositorio SAM 2: https://github.com/facebookresearch/sam2
- Repositorio SAM 3 y licencia: https://github.com/facebookresearch/sam3
- Modelos de la familia: https://huggingface.co/MSALabPKU/SAMTok-v2-0.8B, https://huggingface.co/MSALabPKU/SAMTok-v2-2B, https://huggingface.co/MSALabPKU/SAMTok-v2-4B, https://huggingface.co/MSALabPKU/SAMTok-v2-9B, https://huggingface.co/MSALabPKU/SAMTok-v2-27B
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
