# lovetech-ai/bioforensics-dinov2-small

## Resumen

Bioforensics-dinov2-small es un modelo de extraccion de caracteristicas visuales desarrollado por lovetech-ai, disenado especificamente para la deteccion de reutilizacion de figuras biomedicas y la verificacion de integridad cientifica. Se trata de un ViT (Vision Transformer) de 22,64 millones de parametros basado en la arquitectura DINOv2-Small, que genera embeddings globales de 256 dimensiones (con truncamiento Matryoshka a 64 y 128 dimensiones), descriptores densos y predicciones de puntos clave en una sola pasada.

El modelo aborda un problema creciente en la integridad de la investigacion cientifica: la reutilizacion no autorizada o fraudulenta de imagenes en publicaciones biomedicas, frecuentemente sometidas a ediciones controladas (recortes, recoloreado, inversion, rotacion). Con una licencia Apache-2.0 totalmente permisiva y entrenado sobre datos CC-BY/CC0 disjuntos de articulos, ofrece una alternativa de codigo abierto a modelos como SSCD de Meta (con licencia no comercial) y a emparejadores genericos como LoFTR o LightGlue.

Su relevancia practica radica en el rendimiento y la velocidad: 705,3 paneles por segundo en una sola RTX 3090 (aproximadamente 2,54 millones de paneles por hora), lo que permite indexar corpus de millones de articulos en infraestructura de GPU asequible. El repositorio ocupa 0,1 GB y los pesos estan en safetensors (86,39 MB en FP32).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (DINOv2-Small) |
| Parametros totales | 22.638.508 (22,64 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de vision; entrada RGB float32 de 252x252) |
| Tipos de cuantizacion | No disponible (pesos publicados en FP32 safetensors; la model card menciona truncamiento Matryoshka de embeddings a 64/128/256-d y un modo PQ8 de 64 dimensiones) |
| Idiomas soportados | No disponible (modelo de vision, sin capacidades linguisticas) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (86,39 MB, EMA-only FP32) |

## Arquitectura y entrenamiento

El modelo se basa en DINOv2-Small, un Vision Transformer de 22,64 millones de parametros que procesa imagenes RGB float32 de 252x252 en el rango [0, 1]. En una sola pasada produce cuatro salidas: un embedding global de 256 dimensiones con soporte Matryoshka (truncable a 64 y 128 dimensiones), un descriptor denso de 128 canales a resolucion H/4 x W/4, y dos cabezales de puntos clave (logits y offsets) tambien a H/4 x W/4. Esta combinacion permite tanto la recuperacion rapida por similitud global como la verificacion geometrica fina mediante correspondencias densas y alineamiento.

Segun la model card, el entrenamiento se realizo estrictamente sobre datos CC-BY/CC0 con articulos disjuntos (paper-disjoint), es decir, sin solapamiento entre los articulos de entrenamiento y los de evaluacion. Los pesos publicados son EMA-only en FP32, con una paridad de 0,0 de diferencia frente al checkpoint de entrenamiento. La model card no detalla el numero total de tokens ni la composicion completa del dataset de entrenamiento, aunque menciona una fase de verificacion de 5 puertas (Stage 3 5-Gate Verification) y benchmarks especificos de reutilizacion controlada. No se indica de forma explicita el uso de RLHF o DPO, algo esperable en un modelo de extraccion de caracteristicas.

## Capacidades

- Extraccion de caracteristicas de imagenes biomedicas y cientificas (paneles de Western blot, geles, tejidos, microscopia).
- Recuperacion por similitud (image retrieval) de figuras reutilizadas a gran escala, con busqueda contra galerias de decenas de miles de paneles.
- Deteccion de reutilizacion bajo ediciones controladas: recoloreado, inversion de color, recortes y transformaciones afines.
- Verificacion geometrica fina mediante descriptores densos y puntos clave (correspondencia de crops con solapamiento parcial, incluso del 10%).
- Desacoplamiento estilo-contenido para evitar falsos positivos por parecido visual superficial entre figuras distintas.
- Verificacion por puertas multiples (5-Gate Verification) con control de falsos positivos (ROC-AUC de 0,9231 en el benchmark Stage 3).
- Salida compacta mediante embeddings Matryoshka (64/128/256 dimensiones) y codificacion PQ8 de 64 dimensiones (8 bytes por panel) para indexacion a gran escala.
- No dispone de capacidades de generacion de texto, razonamiento linguistico, codigo ni tool calling, al ser un modelo exclusivamente de vision.

## Casos de uso

- Auditoria de integridad en editoriales cientificas: indexar los paneles de figuras de todos los articulos de un numero o de un corpus historico y buscar reutilizaciones entre articulos con el embedding de 256 dimensiones; los 705 paneles/s por RTX 3090 permiten procesar revistas completas en minutos.
- Revision de integridad en agencias de financiacion: analizar informes y publicaciones asociadas a proyectos financiados para detectar duplicaciones de paneles entre articulos de distintos autores; la licencia Apache-2.0 evita restricciones legales en uso institucional.
- Sistemas de retraccion y correccion editorial: dado un panel reportado como sospechoso, recuperar en una galeria de millones de paneles todas las apariciones previas mediante busqueda vectorial con PQ8 (8 bytes por panel), reduciendo el coste de almacenamiento del indice.
- Herramientas de prepublicacion para autores: comprobar antes del envio que ninguna figura reutiliza paneles de trabajos previos propios o ajenos, con verificacion geometrica para distinguir coincidencias legitimas (mismo gel, diferentes cultivos) de duplicaciones.
- Investigacion academica en cienciometria: construir estudios masivos sobre prevalencia de reutilizacion de imagenes en la literatura biomedica a lo largo del tiempo, combinando el modelo con una base de datos vectorial y procesamiento por lotes en una unica GPU.
- Plataformas de gestion de datos de laboratorio: integrar el modelo como microservicio que fotografia y registra paneles de experimentos, detectando automaticamente cuando una imagen nueva coincide con una ya registrada en el archivo del laboratorio.
- Sistemas de revision de ensayos clinicos y dossiers regulatorios: filtrar imagenes de historiales y expedientes en busca de reutilizacion entre distintos estudios, usando el modo de verificacion geometrica para confirmar candidatos antes de la revision humana.

## Benchmarks y rendimiento

Los siguientes resultados han sido declarados por el autor del modelo en el model-index de la model card (sin verificacion independiente, `verified: false`):

| Benchmark | Metrica | Valor |
|---|---|---|
| BioFors EDD (17.269 paneles) | Recall@20 | 95,49 |
| BioFors EDD | PQ8 64-d Recall@20 (8 B/panel) | 90,7 |
| SPP-v2 Cross-Paper (47.379 paneles) | Directed Recall@20 | 61,77 |
| SPP-v2 Cross-Paper | Query Any-Hit@20 | 97,0 |
| Controlled 19k (galeria de 23.547 paneles) | Overall Recall@20 | 94,07 |
| Controlled 19k | Recolour Recall@20 | 95,8 |
| Controlled 19k | Invert Recall@20 | 100,0 |
| TissueQuartets (500 conjuntos, held-out) | Ordering Accuracy | 99,9 |
| Stage 3 Forensics Benchmark (1.400 pares) | 5-Gate Pos TPR | 88,83 |
| Stage 3 Forensics Benchmark | ROC-AUC | 0,9231 |

La model card tambien reporta datos de la escala y rendimiento: 705,3 paneles/s en una RTX 3090 en bf16 (1,42 ms/panel, 2,54 millones de paneles por hora). No se han incluido en la informacion disponible datos de MMLU, HumanEval ni GSM8K, ya que el modelo no es de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: no se indica de forma explicita en la informacion disponible. Con 22,64 M de parametros en FP32 (86,39 MB de pesos), la huella en memoria es reducida; la model card reporta inferencia en bf16 en una RTX 3090.
- GPU recomendadas: RTX 3090 (donde se midieron 705,3 paneles/s en bf16, 1,42 ms/panel). La model card no propone otras GPU concretas ni datos para A100 o H100.
- Cabe en GPU de consumo: si, el modelo esta orientado a GPU (la model card indica "GPU-targeted" para el safetensors de 86,4 MB). Para despliegue en CPU con ONNX recomienda usar otros modelos de la familia (`bioforensics-convnextv2-tiny` o `bioforensics-nano`).
- Opciones de despliegue: frameworks de inferencia de PyTorch con safetensors; la model card menciona compatibilidad con ONNX (aunque la variante ONNX de 4 hilos esta orientada a CPU desde otros modelos de la familia). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo de vision de este tipo.
- Rendimiento estimado: 705,3 paneles/s (1,42 ms/panel) en una RTX 3090 en bf16; en el conjunto GPU Duo (concatenando con convnextv2-tiny) la velocidad baja a aproximadamente 274 paneles/s.
- Requiere entrada RGB float32 de 252x252 en [0, 1] y genera salidas de embedding global (B, 256), descriptores densos (B, 128, H/4, W/4) y puntos clave (B, 1, H/4, W/4) y (B, 2, H/4, W/4).

## Comparativa con modelos similares

| Modelo | Parametros | Licencia | Contexto / tarea | Rendimiento reportado | Disponibilidad |
|---|---|---|---|---|---|
| bioforensics-dinov2-small | 22,64 M | Apache-2.0 | Recuperacion y verificacion de figuras biomedicas | BioFors 95,49 %; Ctrl19k 94,07 %; SPP-v2 61,77 %; TissueQuartets 99,9 % | Hugging Face, abierto |
| SSCD-R50 (Meta) | No disponible en la informacion | No comercial (segun la model card) | Deteccion de copias generica | La model card indica que bioforensics-dinov2-small lo supera en todos los benchmarks de recuperacion; valores concretos de SSCD no disponibles | Disponible, uso restringido en comercial |
| BioCopy-V2 Base | 88 M (segun la model card) | No disponible | Deteccion de copias biomedicas | La model card indica que bioforensics-dinov2-small lo supera en todos los benchmarks; valores concretos no disponibles | No disponible en la informacion |
| bioforensics-convnextv2-tiny | 29,0 M | No disponible en la informacion | Deteccion de copias biomedicas (CNN) | En conjunto ViT+CNN: 96,26 % BioFors, 62,47 % SPP-v2, 94,65 % Ctrl 19k | Hugging Face, en el mismo perfil lovetech-ai |
| LoFTR / EfficientLoFTR / LightGlue | No disponible | No disponible (los dos primeros con restricciones segun la model card) | Emparejamiento geometrico generico | La model card indica que bioforensics-dinov2-small los supera ampliamente; valores concretos no disponibles | Disponibles |

## Limitaciones y advertencias

- Los resultados de benchmarks son declarados por el autor (`verified: false`) y no han sido verificados de forma independiente; el repositorio registra 0 descargas y 0 likes en el momento de la consulta, lo que sugiere una validacion externa muy limitada.
- El modelo esta especializado en figuras biomedicas y cientificas; su uso fuera de ese dominio (imagenes naturales, documentos, rostros) no esta evaluado y los resultados no son predecibles.
- La recuperacion entre articulos distintos (SPP-v2) muestra un Directed Recall@20 de 61,77, notablemente inferior al resto de benchmarks; la deteccion de reutilizacion cross-paper sigue siendo el escenario mas dificil y requiere verificacion adicional.
- El modelo genera embeddings y correspondencias, no una decision final de fraude; las salidas deben interpretarse como candidatos que requieren revision humana o una etapa de verificacion (por ejemplo, el esquema de 5 puertas).
- No dispone de capacidades linguisticas: no puede generar explicaciones, informes ni etiquetas textuales.
- La licencia Apache-2.0 permite uso comercial, pero la model card indica que el entrenamiento se realizo con datos CC-BY/CC0; quien lo despliegue debe valorar los requisitos de atribucion de las fuentes de datos originales no detalladas.
- No se documentan sesgos especificos, pero cualquier desequilibrio en las modalidades o tipos de figura presentes en el entrenamiento (por ejemplo, dominancia de Western blots frente a microscopia) puede trasladarse a un rendimiento desigual por tipo de imagen.
- El modelo esta orientado a GPU; el despliegue en CPU con el safetensors de 86,4 MB no esta recomendado por el propio autor, que sugiere usar otros modelos de la familia para ese escenario.
- Los datos de cuantizacion, latencia en otras GPU y comportamiento en FP16/INT8 no estan disponibles en la informacion proporcionada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/lovetech-ai/bioforensics-dinov2-small
- Modelo complementario (CNN) para el conjunto GPU Duo: https://huggingface.co/lovetech-ai/bioforensics-convnextv2-tiny
- Repositorio de la model card (README y activos visuales): https://huggingface.co/lovetech-ai/bioforensics-dinov2-small/tree/main
- Papers, blogs, repositorios y demos adicionales: no disponibles en la informacion proporcionada.
