# FortunatoC/ChemMind-V3

## Resumen

ChemMind-V3 (etiquetado V3.10.0) es un modelo de reconocimiento de entidades nombradas (NER) de vocabulario abierto especializado en texto químico y de materiales, desarrollado por FortunatoC. Resuelve la extraccion de menciones de entidades quimicas y de materiales en cuatro clases (ORGANIC, INORGANIC, POLYMER y CHEM_OR_MAT) mediante un esquema de spans acotados y clasificacion multi-etiqueta, en lugar del etiquetado BIO clasico.

El modelo tiene 15.422.345 parametros (12,8 millones corresponden a la tabla hash de subwords y 2.622.345 al backbone) y se distribuye como artefacto de despliegue: un maestro en safetensors float32 de 61,7 MB y un grafo ONNX opset 20 de 62,1 MB para inferencia en CPU sin PyTorch. La licencia es Apache-2.0 y el unico idioma declarado es ingles.

Su relevancia actual radica en que ofrece una alternativa ligera y sin dependencias de framework pesado para pipelines de extraccion de datos cientificos, con paridad bit a bit entre la implementacion de referencia y el script de inferencia standalone.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder de subwords por hash (xxh64, 100.000 buckets, d_w=128) + Byte CharCNN (257 simbolos, kernels 2/3/4/5, d_c=128) + ID-CNN dilatado de 8 bloques (d_h=256) + constructor de spans acotados + cabeza de clasificacion multi-etiqueta de 4 clases |
| Parametros totales | 15.422.345 (12.800.000 en la tabla hash, 2.622.345 en el backbone) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Campo receptivo de aproximadamente 40+ tokens; spans acotados a L_max=12 tokens |
| Tipos de cuantizacion | no disponible (float32 en ONNX y safetensors) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (float32, 61,7 MB) y ONNX opset 20 (343 nodos, 62,1 MB, ejes dinamicos de batch/secuencia/subwords/bytes, CPU float32) |

## Arquitectura y entrenamiento

El modelo es un token classifier de spans acotados con backbone ID-CNN dilatado. La entrada pasa por una normalizacion Unicode y un tokenizador quimico, seguido de un encoder de features de subwords por hash (xxh64 sobre n-gramas de 3 a 6, 100.000 buckets, d_w=128, media enmascarada con padding_idx=0) y un Byte CharCNN que opera sobre bytes UTF-8 (257 simbolos, kernels de 2, 3, 4 y 5, maximo 24 bytes por token, d_c=128). El contexto se modela con 8 bloques de ID-CNN con dilataciones (1, 2, 4, 8, 1, 2, 4, 1), d_h=256, GELU exacta y LayerNorm, con un campo receptivo de aproximadamente 40+ tokens.

Sobre las representaciones se construye un generador de spans de longitud L=1..12 con features [h_start; h_end; len_emb], cuello de botella de span de 192 y de interior de 64, e interaccion densa sobre la rejilla (T, L). La cabeza final es multi-etiqueta de 4 clases con temperatura por clase y umbrales calibrados en `calib.json`; el umbral de ORGANIC para el esquema polyabs se selecciona automaticamente en el split de validacion. Se incluyen ademas una cabeza auxiliar de mentionness (poda desactivada por defecto, epsilon=0) y una cabeza residual PolyabsAdapter (cuello de botella 32) para el esquema `schema="polyabs"`. El backbone se preentreno con aprendizaje autosupervisado sobre un corpus sin fugas y se usaron pesos EMA. Los datasets declarados son open-mixb/sofc-exp, lamm-mit/bio-materials-text-60K y Ayodele01/PolyDB-SFT-Open; no se especifica el numero total de tokens de entrenamiento ni si hubo RLHF o DPO.

## Capacidades

- Reconocimiento de entidades quimicas y de materiales en cuatro clases: ORGANIC, INORGANIC, POLYMER y CHEM_OR_MAT.
- Esquema de spans acotados (L=1..12 tokens) con clasificacion multi-etiqueta por span, en lugar de etiquetado BIO.
- Vocabulario abierto: al basarse en features de subwords por hash y bytes, no depende de un diccionario cerrado de entidades.
- Dos esquemas de decodificacion: `general` y `polyabs` (este ultimo enruta por la cabeza residual PolyabsAdapter).
- Filtrado post-decodificacion de solventes y tampones (agua, DMSO, PBS, etc.) mediante `stoplist.txt`; el acronimo PBS se compara sensible a mayusculas para preservar PbS (sulfuro de plomo).
- Inferencia determinista en modo umbral, con temperatura y umbrales por clase calibrados.
- Inferencia en CPU sin PyTorch: script standalone `inference.py` con dependencias numpy, xxhash, onnxruntime y huggingface_hub.
- Soporte de GPU opcional via CUDAExecutionProvider de ONNX Runtime.
- No dispone de generacion de texto, razonamiento, codigo, matematicas, vision, tool calling ni modo thinking: es exclusivamente un modelo de etiquetado de tokens.

## Casos de uso

- Extraccion de entidades en literatura cientifica de quimica y materiales: el modelo identifica menciones de compuestos organicos, inorganicos y polimeros en abstracts y articulos, con spans de hasta 12 tokens, lo que permite poblar bases de datos estructuradas a partir de texto no estructurado.
- Procesamiento de patentes y documentos tecnicos: la inferencia en CPU con ONNX permite ejecutar el pipeline sobre grandes volumenes de documentos sin GPU, integrándolo en procesos batch de digitalizacion.
- Curado de bases de datos de polimeros: con `schema="polyabs"` y la cabeza PolyabsAdapter, el modelo esta orientado a abstracts de polimeros, util para normalizar nombres de materiales en catalogos.
- Analisis de articulos sobre celdas de combustible de oxido solido (SOFC): el dataset open-mixb/sofc-exp figura entre los datos de entrenamiento, por lo que el modelo es adecuado para extraer materiales y compuestos en este dominio concreto.
- Integracion en pipelines de extraccion de informacion sin dependencias de PyTorch: al distribuirse como grafo ONNX y script de una sola pieza, se puede desplegar en entornos con restricciones de dependencias o en contenedores ligeros.
- Preprocesado para sistemas de recuperacion de informacion (RAG) cientifica: las entidades extraidas permiten indexar documentos por compuesto o material y mejorar la busqueda facetada.
- Validacion y control de calidad de datos: el filtrado de solventes y tampones reduce falsos positivos en conjuntos de entidades quimicas antes de alimentar modelos mayores o bases de conocimiento.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| macro-F1 en validacion | 0,8451 |
| NLL en validacion | 0,004483 |
| macro-F1 en test | 0,8339 |
| golden-200 (Pareto 2026), strict | 0,7703 |
| golden-200 (Pareto 2026), relaxed | 0,8378 |
| golden-200 (Pareto 2026), macro | 0,5503 |
| original5 macro-F1 | 0,5875 |
| polymerabstracts-ORGANIC strict | 0,3130 |

No se han publicado resultados de benchmarks comparativos con otros modelos en la informacion disponible, salvo la referencia a que un trabajo externo (Shetty et al., RSC Advances, 2026-12-22) reporta un SOTA de F1 <= 37% con arquitecturas hibridas de deep learning sobre el mismo subconjunto PolymerAbstracts ORGANIC.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el grafo ONNX pesa 62,1 MB en float32 y esta disenado para ejecucion en CPU, por lo que la huella de memoria es reducida (del orden de cientos de MB incluyendo el runtime de ONNX).
- GPU recomendadas: no se especifican; el modelo esta pensado para CPUExecutionProvider por defecto, con opcion de CUDAExecutionProvider.
- Cabe en GPU consumer: si, aunque no es su escenario principal; cualquier GPU con soporte CUDA y ONNX Runtime puede ejecutarlo.
- Opciones de despliegue: ONNX Runtime (CPU o CUDA), script standalone `inference.py` con numpy, xxhash, onnxruntime y huggingface_hub. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un token classifier de este tipo.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ChemMind-V3 (V3.10.0) | 15.422.345 | Campo receptivo ~40+ tokens; spans L_max=12 | NER quimico de spans acotados, ONNX sin PyTorch | Apache-2.0 | Hugging Face y GitHub |
| Modelos hybrid-DL de PolymerAbstracts (Shetty et al., 2026) | no disponible | no disponible | Extraccion de datos de polimeros con arquitecturas hibridas | no disponible | Referencia en publicacion |
| Otros modelos NER quimicos (p. ej. basados en BERT) | no disponible | no disponible | Token classification BIO clasico | no disponible | no disponible |

La comparativa cuantitativa con alternativas concretas no esta disponible en la informacion proporcionada; el unico punto de referencia es el SOTA reportado de F1 <= 37% en PolymerAbstracts ORGANIC frente al 0,3130 strict de ChemMind-V3 en ese mismo subconjunto.

## Limitaciones y advertencias

- El subconjunto PolymerAbstracts ORGANIC tiene un techo bajo: el propio autor indica que valores por debajo de 0,35 deben tratarse como limite de los datos y no como un fallo del modelo (V3.10.0 obtiene 0,3130 strict).
- El subconjunto original5, heterogeneo y externo, es dificil: macro-F1 de 0,5875.
- Los spans estan limitados a L_max=12 tokens; los macrociclos IUPAC extremos lo exceden y requieren reensamblar fragmentos contiguos con `chemmind.decoding.merge_adjacent_entities`.
- `model.onnx` es un grafo de inferencia (eval/float32, sin operaciones de entrenamiento); el entrenamiento reside en el repositorio de GitHub.
- La decodificacion es determinista en modo umbral; la poda por mentionness esta desactivada por defecto (epsilon=0).
- Solo soporta ingles; no hay capacidades multilingues declaradas.
- Riesgo de alucinacion: no aplica en el sentido generativo, pero si existe riesgo de falsos positivos y falsos negativos en la delimitacion de spans y en la asignacion de clase.
- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible.
- Restricciones de licencia: codigo y pesos bajo Apache-2.0, lo que permite uso comercial; la model card se trunca en la seccion de licencia al mencionar terceros, por lo que las condiciones de componentes de terceros no estan disponibles.
- El repositorio tiene un volumen bajo de adopcion (67 descargas, 1 like) y fue creado en diciembre de 2026, por lo que la validacion comunitaria es escasa.

## Enlaces

- Hugging Face: https://huggingface.co/FortunatoC/ChemMind-V3
- GitHub (codigo y pipeline de entrenamiento): https://github.com/FortunatoC/ChemMind-V3
- Dataset open-mixb/sofc-exp: https://huggingface.co/datasets/open-mixb/sofc-exp
- Dataset lamm-mit/bio-materials-text-60K: https://huggingface.co/datasets/lamm-mit/bio-materials-text-60K
- Dataset Ayodele01/PolyDB-SFT-Open: https://huggingface.co/datasets/Ayodele01/PolyDB-SFT-Open
- Referencia externa citada en la model card: Shetty et al., "Polymer data extraction using hybrid deep learning architectures", RSC Advances (2026-12-22); sin enlace disponible.
