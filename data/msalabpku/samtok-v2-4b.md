# MSALabPKU/SAMTok-v2-4B

## Resumen

SAMTok-v2-4B es un modelo multimodal de lenguaje y vision (MLLM) desarrollado por MSALabPKU (Multimedia Semantic Analytics Lab de la Universidad de Pekin) que representa cualquier objeto de una imagen como dos tokens discretos del vocabulario del modelo. En lugar de acoplar cabezas de segmentacion externas, SAMTok-v2 reutiliza el backbone de Qwen3.5-4B sin modificar y unifica la segmentacion a nivel de pixel con tareas generales de vision-lenguaje mediante prediccion estandar del siguiente token.

El modelo forma parte de una familia que cubre 0.8B, 2B, 4B, 9B y 27B parametros, todos con licencia Apache 2.0. La innovacion central es el tokenizador de prompts flexibles SAMTok-v2-Tokenizer (basado en SAM 2.1 Hiera-Large), que codifica prompts de punto, caja o mascara en un codigo fijo de dos tokens (RVQ de 2 x 2.048) y los decodifica de vuelta a mascaras de pixel.

Es relevante ahora porque aborda la fragmentacion tipica de los pipelines de segmentacion (detector + SAM + LLM) en una sola interfaz autorregresiva, y lo hace con un mid-training a gran escala sobre 11,2 millones de imagenes de SA-1B con 1.010 millones de mascaras y leyendas densas frase-a-mascara. Su tamano de 4B lo hace desplegable en GPUs de consumo con cuantizacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal autorregresivo (backbone Qwen3.5-4B) con tokenizador visual RVQ externo (SAMTok-v2-Tokenizer, SAM 2.1 Hiera-Large) |
| Parametros totales | 4B (backbone); el tokenizador es un componente separado |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en, zh, multilingual |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

SAMTok-v2-4B se construye sobre Qwen3.5-4B como modelo base mediante fine-tuning. La pieza diferencial es el tokenizador SAMTok-v2-Tokenizer, que convierte prompts visuales (punto, caja, mascara o combinaciones) en un codigo discreto de dos tokens con cuantizacion residual vectorial (RVQ) de 2 x 2.048 entradas, y decodifica esos tokens en mascaras de pixel. Asi, el backbone Qwen no necesita cabezas de segmentacion adicionales: la segmentacion se expresa como generacion de tokens dentro del vocabulario estandar.

El entrenamiento incluye una fase de mid-training llamada DenseWorld-v2, que escala la alineacion visual-lenguaje con grounding a 11,2 millones de imagenes SA-1B, 1.010 millones de mascaras y leyendas densas frase-a-mascara. Despues se aplica un esquema de RL multi-experto con destilacion (MOPD) que consolida varios expertos especializados por tarea en un unico checkpoint, preservando el rendimiento general de VQA. La model card no detalla el numero total de tokens de entrenamiento ni la composicion exacta del dataset de RL.

## Capacidades

- Segmentacion referida (RES) y segmentacion referida generalizada (GRES): segmenta uno, varios o ningun objetivo a partir de expresiones en lenguaje natural.
- Segmentacion multi-turno (MRRS): mantiene conversaciones de varios turnos para refinar la segmentacion.
- Leyendas densas con grounding (DGC): genera descripciones detalladas de escena con mascaras de objeto en linea asociadas a cada frase, incluyendo relaciones uno-a-muchos.
- Comprension de regiones con prompts flexibles (REGC): describe regiones indicadas por puntos, cajas, mascaras o combinaciones.
- VQA general: conserva razonamiento multimodal y respuesta a preguntas sobre imagenes en el mismo checkpoint.
- Soporte multilingue en ingles, chino y otros idiomas (etiqueta multilingual).
- No se documenta soporte de tool calling ni de modo thinking en la informacion disponible.

## Casos de uso

- Anotacion automatica de datasets de segmentacion: el modelo genera mascaras y leyendas densas frase-a-mascara sobre imagenes SA-1B o COCO, reduciendo el coste de etiquetado manual en pipelines de datos para entrenar otros modelos.
- Edicion de imagen asistida por lenguaje: dada una expresion como "la taza de la izquierda", el modelo devuelve la mascara del objeto, que se puede usar como seleccion para inpainting o recorte.
- Analisis de imagenes medicas o de satelite con prompts de caja: el usuario delimita una region con una caja y el modelo describe su contenido, util para triaje o inventario.
- Asistentes conversacionales sobre imagenes: la segmentacion multi-turno permite refinar la seleccion ("no, la otra silla") en dialogos de varios turnos sin reiniciar el contexto.
- Moderacion y catalogacion de contenido visual: la leyenda densa con mascaras permite indexar objetos concretos de una imagen para busqueda o filtrado.
- Robotica y vision industrial: la salida de mascaras a nivel de pixel a partir de instrucciones en lenguaje natural sirve para tareas de manipulacion o inspeccion donde se necesita localizacion precisa.
- Control de calidad en e-commerce: describir y segmentar productos y sus partes a partir de fotos de catalogo con prompts de punto o caja.

## Benchmarks y rendimiento

Resultados publicados en la model card (las celdas vacias no aparecen en la fuente):

| Metodo | Escala | RES | Re-RES | GRES | MRRS | DGC | REGC | VQA |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| SAMTok (Qwen3-VL-4B) | 4B | 78,7 | 85,4 | 71,3 | 80,6 | 28,4 | 62,3 | 76,6 |
| SAMTok (Qwen3-VL-8B) | 8B | 79,5 | 86,1 | 72,0 | 81,3 | 31,7 | 63,2 | 76,6 |
| Sa2VA-4B | 4B | 80,2 | 85,8 | 39,4 | 75,5 | 28,8 | 46,7 | 63,6 |
| Sa2VA-8B | 8B | 80,9 | 86,6 | 39,0 | 76,5 | 26,5 | 42,6 | 71,9 |
| HiMTok-8B | 8B | 76,5 | 80,2 | 58,9 | 11,7 | — | 35,3 | 36,4 |
| STAMP-2B | 2B | 80,3 | 87,5 | 36,3 | 11,8 | — | 38,9 | 64,5 |
| Qwen3.5-4B | 4B | — | — | — | — | — | 53,4 | 79,6 |
| Qwen3.5-9B | 9B | — | — | — | — | — | 52,5 | 80,8 |
| SAMTok-v2-0.8B | 0,8B | 75,2 | 82,2 | 74,4 | 78,2 | 59,7 | 59,2 | 63,9 |
| SAMTok-v2-2B | 2B | 77,1 | 83,9 | 79,3 | 80,4 | 62,2 | 60,8 | 73,0 |
| SAMTok-v2-4B | 4B | 78,4 | 85,0 | 79,5 | 81,7 | 65,5 | 68,6 | no disponible |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Como referencia orientativa para un backbone de 4B en transformers, en fp16 se situaria en torno a 8-10 GB solo para pesos, mas el tokenizador visual y las activaciones; en cuantizacion de 4 bits podria reducirse a unos 3-4 GB, aunque no hay cifras oficiales.
- GPU recomendadas: no disponible. Por tamano, cabria esperar GPUs de 16-24 GB (RTX 4090, A10G, L4) para fp16 y GPUs de 8-12 GB con cuantizacion.
- Cabe en GPU de consumo: probablemente si, en modelos como RTX 4090 o RTX 3090 en fp16, y en GPUs de 8 GB con cuantizacion; no confirmado por el autor.
- Opciones de despliegue: transformers (libreria declarada). Otros runners (vLLM, llama.cpp, Ollama, TGI) no se mencionan en la model card.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | RES | GRES | DGC | REGC | VQA | Licencia |
|---|---:|---|---:|---:|---:|---:|---:|---|
| SAMTok-v2-4B | 4B | no disponible | 78,4 | 79,5 | 65,5 | 68,6 | no disponible | Apache 2.0 |
| Sa2VA-4B | 4B | no disponible | 80,2 | 39,4 | 28,8 | 46,7 | 63,6 | no disponible |
| SAMTok (Qwen3-VL-4B) | 4B | no disponible | 78,7 | 71,3 | 28,4 | 62,3 | 76,6 | no disponible |
| STAMP-2B | 2B | no disponible | 80,3 | 36,3 | — | 38,9 | 64,5 | no disponible |

SAMTok-v2-4B destaca sobre todo en GRES (79,5 frente a 39,4 de Sa2VA-4B) y en DGC (65,5 frente a 28,8), manteniendo un RES competitivo. La comparativa de licencias y contextos de los rivales no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- La model card no publica el resultado de VQA para la variante de 4B, por lo que no se puede verificar la preservacion del rendimiento general en este tamano concreto.
- No hay informacion sobre sesgos demograficos, geograficos o culturales; los datos de entrenamiento se basan en SA-1B y COCO, con posibles sesgos de dominio.
- Riesgo de alucinacion en leyendas densas y descripciones de regiones: el modelo puede generar frases sin mascara asociada o asociar mascaras incorrectas.
- La longitud de contexto no esta documentada; no se recomienda asumir ventanas largas en produccion.
- Idiomas: aunque la etiqueta es multilingual, solo se declaran explicitamente ingles y chino; el rendimiento en castellano no esta verificado.
- Licencia Apache 2.0 permite uso comercial, pero el tokenizador SAMTok-v2-Tokenizer deriva de SAM 2.1 Hiera-Large (Meta) y conviene revisar la licencia de ese componente por separado.
- Los pesos estan en safetensors para transformers; no se documentan conversiones a GGUF ni soporte en runners ligeros, lo que puede limitar el despliegue en entornos sin GPU.
- La model card marca plantillas de prompt e inferencia como "coming soon", por lo que el uso correcto requiere consultar el repositorio de GitHub.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MSALabPKU/SAMTok-v2-4B
- Pagina del proyecto: https://samtok-v2.harboryuan.workers.dev/
- Repositorio GitHub: https://github.com/Multimedia-Semantic-Analytics-Lab/SAMTok-v2
- Paper: https://arxiv.org/abs/XXXX.XXXXX (enlace placeholder en la model card)
- Coleccion en Hugging Face: https://huggingface.co/collections/MSALabPKU/samtok-v2-6b1752ff172c86ff9f674555
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Tokenizador: https://huggingface.co/MSALabPKU/SAMTok-v2-Tokenizer
- Dataset DenseWorld-v2: https://huggingface.co/datasets/MSALabPKU/DenseWorld-v2
- Dataset Re-RES: https://huggingface.co/datasets/MSALabPKU/Re-RES
- Dataset DGC-Bench: https://huggingface.co/datasets/MSALabPKU/DGC-Bench
