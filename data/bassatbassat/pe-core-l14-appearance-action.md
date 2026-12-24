# bassatbassat/pe-core-l14-appearance-action

## Resumen

PE-Core-L/14 (336 px): appearance + action es un ajuste fino de `timm/PE-Core-L-14-336`, un codificador multimodal CLIP (open_clip) de tipo ViT-L/14 con resolución de entrada de 336 px, especializado en recuperación de personas mediante texto (text-to-video person retrieval). El modelo puntúa *tracklets* (secuencias cortas de recortes de una misma persona) frente a descripciones textuales del tipo "un hombre con chaqueta negra hablando por teléfono", combinando atributos de apariencia y de acción.

Lo publica el usuario `bassatbassat` bajo licencia Apache 2.0, con pesos en formato PyTorch (`best.pt`, diccionario de estado de open_clip) y dos exportaciones ONNX cuantizadas (INT8 e INT4) del codificador de imagen. El repositorio ocupa 6,8 GB y no registra descargas ni *likes* en el momento de la consulta. El ajuste se realizó con LoRA de rango 16 sobre ambos codificadores y el proyector de imagen, con una mezcla de conjuntos públicos de descripciones de personas (BenSMOT, HC-STVG, RSTPReid, partes de TVPReid y Yamaguchi et al.).

Su relevancia radica en que demuestra mejoras sustanciales en tareas de reidentificación guiada por lenguaje sobre datos públicos (RSTPReid: 39,9 → 55,8 de Rank-1; PRID: 35,9 → 60,6) y publica además un protocolo de evaluación uniforme y pesos INT8 que reducen el codificador de imagen de 1224 MB a 321 MB. Es, por tanto, una pieza útil para pipelines de búsqueda de personas en vídeo con restricciones de cómputo, aunque con limitaciones claras en consultas puramente de acción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CLIP / open_clip, ViT-L/14 con entrada 336 px (codificador de imagen y codificador de texto) |
| Parametros totales | no disponible (repositorio de 6,8 GB; codificador de imagen FP32 de referencia de 1224 MB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (en texto, ventana estándar del tokenizador CLIP de PE-Core) |
| Tipos de cuantizacion | FP32 (referencia), INT8 (PTQ, ModelOpt), INT4 (PTQ, ModelOpt) |
| Idiomas soportados | no disponible (consultas de ejemplo en inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (`.pt`, state dict de open_clip), ONNX (codificador de imagen INT8 e INT4) |

## Arquitectura y entrenamiento

El modelo parte de `timm/PE-Core-L-14-336`, un CLIP con codificador visual ViT-L/14 a 336×336 y codificador de texto, cargable vía `open_clip.create_model_from_pretrained("hf-hub:timm/PE-Core-L-14-336")`. El ajuste añade LoRA de rango 16 sobre los dos codificadores y el proyector de imagen, entrenando con pérdida InfoNCE + SDM, *batch* de 512 sobre 2 × Tesla T4, tasa de aprendizaje 0,00028 y hasta 30 épocas con *early stopping* (16,0 GPU-horas).

Los datos de entrenamiento son las particiones de entrenamiento de BenSMOT, las descripciones de personas en vídeo de Yamaguchi et al., HC-STVG, RSTPReid y las partes PRID e iLIDS de TVPReid. No se usó DukeMTMC. El autor indica además que este modelo es uno de cuatro entrenados con los mismos datos, semilla, *batch* y receta, con una única semilla (0).

La inferencia sigue un protocolo concreto: los recortes se rellenan (*letterbox*) hasta un cuadrado con fondo (127,127,127) antes del preprocesado; para un *tracklet* se muestrean fotogramas a 8 fps (máximo 16), se promedian las incrustaciones en ventanas de 8 fotogramas con paso 4, se normalizan y se puntúa la consulta por su mejor ventana. Los pesos publicados en `best.pt` son los ajustados sin mezclar; el modelo reportado aplica WiSE-FT con α = 0,5 (media de los pesos ajustados y los originales), por lo que hay que mezclarlos explícitamente antes de evaluar.

## Capacidades

- Clasificación de imágenes de cero disparos (*zero-shot-image-classification*), etiqueta de *pipeline* declarada en el repositorio.
- Recuperación de personas guiada por texto sobre *tracklets* de vídeo, puntuando por similitud coseno entre la descripción y las incrustaciones normalizadas.
- Combinación de atributos de apariencia (ropa, color, accesorios) y de acción (hablar por teléfono, caminar, etc.) en una única consulta textual.
- Recuperación texto-vídeo de personas a partir de secuencias cortas de recortes, con agregación temporal por ventanas.
- Extracción de incrustaciones de imagen compatibles con búsqueda vectorial (ANN) para indexar *tracklets*.
- Exportación del codificador de imagen a ONNX (INT8 e INT4) para despliegue en CPU o GPU sin PyTorch.
- No soporta *tool calling*, agentes, razonamiento multi-paso, visión-a-texto generativo ni modo *thinking*: es un modelo de representación de doble torre, no un LLM.

## Casos de uso

- Búsqueda de personas en archivos de CCTV con consultas en lenguaje natural: se indexan los *tracklets* del archivo con las incrustaciones del codificador de imagen y se recuperan los candidatos por similitud con la descripción; el modelo está entrenado expresamente para relacionar apariencia y acción en este escenario.
- Reidentificación asistida en investigación forense sobre grabaciones legales: el protocolo de puntuación por mejor ventana temporal (8 fps, ventanas de 8 fotogramas, paso 4) permite localizar el momento del *tracklet* en que el atributo descrito aparece, no solo si aparece.
- Etiquetado de conjuntos de vídeo para *datasets* de personas: las consultas textuales generan etiquetas de apariencia y acción de forma automática sobre recortes ya segmentados.
- Despliegue en *edge* o CPU con los ONNX cuantizados: `vision_int8_ptq.onnx` (321 MB) reduce el tamaño frente a FP32 (1224 MB) y acelera en CPU (1796 ms/fotograma frente a 3111 ms/fotograma) con Rank-1 de 82,9 en el conjunto de campus, por encima de la referencia FP32 (79,8).
- Evaluación comparativa de modelos de reidentificación guiada por lenguaje: el repositorio publica un protocolo fijo y resultados para seis conjuntos, útil como referencia en experimentos propios.
- Filtrado de contenido en plataformas o estudios de comportamiento: localizar apariciones de personas descritas por ropa y acción sin necesidad de un detector de acciones específico.
- Recuperación texto-vídeo con presupuesto de memoria reducido en GPU T4: `vision_int4_ptq.onnx` ocupa 180 MB y mantiene 79,1 de Rank-1 en campus y 32,3 en GroOT combinado, a ~126 ms/fotograma.

## Benchmarks y rendimiento

Tracklet Rank-1 (%) con un protocolo fijo, semilla de entrenamiento 0:

| Conjunto de prueba | Antes del ajuste | **α = 0,5 (reportado)** | α = 0,9 (elegido en validación) | α = 1 |
|---|---:|---:|---:|---:|
| CCTV de campus, 129 consultas (reservado, privado) | 80,6 | **79,8** | 79,8 | 80,6 |
| GroOT-MOT17 combinado (reservado) | 29,7 | **35,8** | 34,9 | 32,6 |
| GroOT-MOT17 apariencia (reservado) | 25,9 | **30,8** | 30,2 | 30,5 |
| GroOT-MOT17 solo acción (reservado) | 3,5 | **3,7** | 3,3 | 3,3 |
| RSTPReid test | 39,9 | **55,8** | 56,2 | 56,2 |
| TVPReid PRID test | 35,9 | **60,6** | 66,9 | 67,6 |
| TVPReid iLIDS test | 21,3 | **34,0** | 42,0 | 41,3 |

Rendimiento y tamaño del codificador de imagen cuantizado (medido en ONNX Runtime):

| Codificador de imagen | Tamaño (MB) | Campus Rank-1 | GroOT combinado Rank-1 | T4 ms/fotograma | CPU ms/fotograma |
|---|---:|---:|---:|---:|---:|
| FP32 (referencia, no incluido en el repositorio) | 1224 | 79,8 | 35,8 | 127,5 | 3111 |
| `vision_int8_ptq.onnx` | 321 | 82,9 | 35,8 | 137,3 | 1796 |
| `vision_int4_ptq.onnx` | 180 | 79,1 | 32,3 | 126,3 | 2944 |

## Requisitos de hardware

- Codificador de imagen FP32: ~1,2 GB de pesos; el resto del modelo base (codificador de texto y proyector) añade unos cientos de MB adicionales, que no están cuantizados en este repositorio.
- Codificador de imagen INT8: 321 MB; INT4: 180 MB. Ambas exportaciones ONNX son solo del codificador de imagen.
- GPU recomendadas: el propio repositorio mide en Tesla T4 (≈126–137 ms/fotograma); por la escala de cómputo del ViT-L/14 a 336 px, caben GPU de 16 GB en adelante (RTX 4090, A10, L4), aunque no hay medidas publicadas para ellas.
- Cabe en GPU de consumo: sí, en cualquier GPU con al menos 6–8 GB de VRAM usando las exportaciones ONNX cuantizadas y procesando fotogramas en lote.
- Despliegue: PyTorch + `open_clip` y `huggingface_hub` para `best.pt`; ONNX Runtime para las exportaciones INT8/INT4. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo generativo de lenguaje.
- Latencia publicada: T4 ≈127,5 ms/fotograma en FP32 y ≈137,3 ms/fotograma en INT8; CPU ≈1796 ms/fotograma en INT8 y 3111 ms/fotograma en FP32. En T4 la cuantización reduce memoria pero no acelera de forma apreciable; en CPU, INT8 es el más rápido.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en reidentificación por texto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PE-Core-L/14-336 appearance+action (este modelo) | ViT-L/14 a 336 px | no disponible | RSTPReid 55,8; PRID 60,6; iLIDS 34,0; GroOT combinado 35,8 | Apache 2.0 | Hugging Face, ONNX INT8/INT4 |
| `timm/PE-Core-L-14-336` (base, sin ajuste) | ViT-L/14 a 336 px | no disponible | RSTPReid 39,9; PRID 35,9; iLIDS 21,3; GroOT combinado 29,7 | Apache 2.0 (según licencia base) | Hugging Face |
| Otros modelos de reidentificación guiada por texto (p. ej. CLIP genérico) | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparación directa más fiable es con el propio modelo base: el ajuste gana entre 15 y 27 puntos de Rank-1 en los conjuntos de reidentificación (RSTPReid, PRID, iLIDS) y unos 6 puntos en GroOT combinado, mientras pierde 0,8 puntos en el conjunto privado de campus (80,6 → 79,8), dentro del ruido con 129 consultas (0,78 puntos por consulta). El autor indica que este es uno de cuatro modelos entrenados con la misma receta; no se publican resultados de los otros tres en la información disponible.

## Limitaciones y advertencias

- Uso solo para investigación: la licencia Apache 2.0 cubre los pesos, pero los conjuntos de entrenamiento se publicaron con fines de investigación y deben revisarse sus términos antes de cualquier otro uso.
- Las consultas que describen solo una acción fallan casi siempre (3,7 de Rank-1 en GroOT action only); el modelo es fundamentalmente de apariencia con apoyo de acción.
- Los resultados de GroOT usan las leyendas originales; hay una versión corregida en preparación y las filas cambiarán.
- El conjunto de campus tiene 129 consultas, de modo que diferencias de pocos puntos son ruido estadístico (0,78 puntos por consulta).
- Un único entrenamiento y una única semilla (0): no hay evidencia de varianza entre semillas.
- Riesgo de alucinación en el sentido de falsos positivos en la recuperación: la similitud coseno puede puntuar alto descripciones de apariencia genéricas; el umbral de decisión no viene calibrado en el repositorio.
- Sesgos no evaluados en la información disponible: al entrenarse con conjuntos públicos de reidentificación, es esperable un sesgo hacia la demografía y la ropa representadas en esos *datasets*; no se publican métricas desagregadas.
- Uso responsable: la tecnología sirve para vigilancia; debe emplearse solo donde sea legal y con las personas informadas, y no para identificar o seguir a alguien sin consentimiento.
- Caveat de despliegue: los ONNX cuantizados cubren solo el codificador de imagen; el codificador de texto debe seguir ejecutándose en PyTorch, y hay que aplicar la mezcla WiSE-FT α = 0,5 antes de evaluar, además del relleno *letterbox* de los recortes.

## Enlaces

- Hugging Face: https://huggingface.co/bassatbassat/pe-core-l14-appearance-action
- Modelo base: https://huggingface.co/timm/PE-Core-L-14-336
- Repositorio open_clip: no disponible (dependencia estándar recomendada en la model card, sin enlace directo en la información disponible)
- Paper, blog o demo: no disponible en la información proporcionada.
