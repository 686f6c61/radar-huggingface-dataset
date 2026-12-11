# JaneliaSciComp/bigstitcher-embedding-translation-stack64

## Resumen

BigStitcher interest point embedding (translation invariant, stack64) es una red neuronal convolucional 3D de pequeno tamano desarrollada por JaneliaSciComp (Janelia Research Campus, HHMI) para el alineamiento de volumenes de microscopia de hoja de luz. El modelo transforma un punto de interes detectado mediante Difference of Gaussians (DoG) en un volumen de microscopia de hoja de luz en un vector unitario de 64 dimensiones que describe su entorno a cinco escalas espaciales. Dos detecciones de la misma estructura fisica en dos vistas solapadas producen vectores similares, lo que permite a BigStitcher emparejar puntos por similitud coseno en lugar de por la geometria de sus vecinos.

El modelo resuelve un problema clasico del registro de imagenes microscopicas: el emparejamiento geometrico de descriptores falla cuando las muestras presentan estructuras repetitivas (nucleos, beads) o cuando la relacion entre vistas no es rigida. Al aprender un descriptor invariante a traslacion, el emparejamiento se vuelve mas robusto en adquisiciones por mosaicos (tiled acquisitions) y en vistas con orientacion aproximadamente comun.

Se exporta a ONNX (opset 18) y se evalua dentro de BigStitcher mediante su propio evaluador Java de ONNX, sin necesidad de runtime de Python en produccion. Es relevante ahora porque sustituye el emparejamiento puramente geometrico en flujos de stitching de microscopia de alto contenido, con mejoras medibles en pares de iluminacion de muestras multivida (99,6 % frente a 97,6 % de acierto en el vecino mas cercano) y en mosaicos de microscopia de expansion (99,8 % frente a 99,5 %).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN 3D (Conv, ReLU, MaxPool, Gemm, ReduceL2 y operaciones elementales de estandarizacion), 22 tipos de operador |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (entrada fija `[N, 5, 16, 16, 16]`) |
| Tipos de cuantizacion | no disponible (pesos exportados en float32) |
| Idiomas soportados | no aplica (modelo de vision, no linguistico) |
| Licencia | MIT |
| Formato de pesos | ONNX (opset 18) con sidecar JSON de configuracion |
| Entrada | `patches`, float32 `[N, 5, 16, 16, 16]` (N, canal, z, y, x) |
| Salida | `descriptor`, float32 `[N, 64]`, filas normalizadas L2 |
| Huella digital | `05c9b9bffc8d93d23fcab7eda3c47d3e42a7adb2e9d32c8bcffc77577be90bb9` (SHA-256 de configuracion y pesos) |

## Arquitectura y entrenamiento

La arquitectura es una CNN 3D que procesa un parche isotropo de 16³ muestras por cada uno de los cinco canales de entrada. Cada canal k corresponde a un cubo centrado en el punto con arista k x sigma, para k = 5, 8, 13, 20 y 30, donde sigma es la escala de deteccion del punto en pixeles de resolucion completa. El muestreo es trilineal desde el nivel de piramide cuya resolucion coincide con el espaciado de muestra, nunca mas fino que el nivel en el que se ejecuto la deteccion. La estandarizacion de intensidades forma parte del grafo, de modo que la entrada admite intensidades crudas con cualquier ganancia u offset; las muestras fuera de la imagen se representan como NaN y se enmascaran dentro del grafo. La salida es un vector de 64 dimensiones normalizado L2.

El entrenamiento emplea pares positivos formados por detecciones correspondientes de pares de vistas registradas (tolerancia de 2 px) procedentes de nueve conjuntos de datos de microscopia de hoja de luz: los siete conjuntos de mosaicos de la version anterior (registros basados en beads de un conjunto de stitching, de una muestra de corteza de raton, de una cabeza de raton y de dos muestras de colaboradores, ademas de detecciones de nucleos en espacio de escalas de un embrion de raton y de un cerebro de mosca), mas los pares de vistas con la misma orientacion de dos adquisiciones multivida, los pares de mosaicos de un conjunto de microscopia de expansion y los pares de direccion de iluminacion de una muestra tenida con nucleos. En total, 53.994 positivos en 125 grupos de pares, con un maximo de 2.000 por par. La funcion de perdida es HardNet con margen 0,15, con negativos duros muestreados a menos de 500 px del ancla (3 por ancla, 2 de ellos los mas cercanos) y lotes de 1.024 muestreados localmente (un par de vistas por lote). Se aplica aumento de datos con rotaciones de hasta 8 grados y jitter afin del 6 %, sigma por punto, 3.000 pasos, tasa de aprendizaje 1e-3, semilla 0 y perdida final de 0,00025 (pcmatch commit 790889c, 2026-11-03).

## Capacidades

- Extraccion de descriptores de puntos de interes en volumenes 3D de microscopia de hoja de luz.
- Invariabilidad a traslacion: los descriptores de la misma estructura en vistas con orientacion aproximadamente comun son comparables por similitud coseno.
- Descripcion multiescala del entorno del punto mediante cinco cubos de tamanos crecientes (k x sigma para k = 5, 8, 13, 20, 30).
- Normalizacion L2 de los descriptores de salida, apta para emparejamiento por similitud coseno.
- Enmascaramiento interno de muestras fuera de la imagen (NaN), lo que evita relleno artificial en puntos proximos al borde.
- Estandarizacion de intensidades integrada en el grafo: admite entradas con ganancia u offset arbitrarios.
- Emparejamiento con test de ratio en espacio de similitud (0,85) y umbral de similitud de 0,3, seguido de RANSAC para estimar la transformacion entre vistas.
- Evaluacion en Java puro dentro de BigStitcher, sin runtime de Python.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades linguisticas: es un extractor de caracteristicas de vision 3D.

## Casos de uso

- Stitching de adquisiciones por mosaicos en microscopia de hoja de luz: el modelo genera descriptores de los puntos detectados en cada mosaico y BigStitcher los empareja por similitud coseno, lo que permite alinear mosaicos con estructuras repetitivas donde el emparejamiento geometrico falla.
- Registro de muestras con beads fluorescentes: los positivos de entrenamiento incluyen registros basados en beads, de modo que el descriptor reconoce patrones de beads entre vistas solapadas y estima la transformacion mediante RANSAC.
- Alineamiento de muestras de cerebro y embrion con detecciones de nucleos: los conjuntos de entrenamiento incluyen detecciones de nucleos en espacio de escalas de embrion de raton y cerebro de mosca, lo que hace al modelo adecuado para registrar muestras tenidas con nucleos.
- Microscopia de expansion: los mosaicos de microscopia de expansion forman parte del entrenamiento y alcanzan un 99,8 % de acierto en el vecino mas cercano, por lo que el modelo sirve para registrar este tipo de preparaciones con alta densidad de estructuras.
- Adquisiciones multivida con vistas en la misma orientacion: los pares de direccion de iluminacion de una muestra tenida con nucleos alcanzan un 99,6 % de acierto en el vecino mas cercano, util para fusionar vistas de iluminacion en muestras multivida cuando no hay rotacion entre ellas.
- Integracion en pipelines de BigStitcher sin Python: al evaluarse con el evaluador Java de ONNX de BigStitcher, el modelo se puede desplegar en entornos de produccion donde no se permite un runtime de Python, manteniendo la compatibilidad mediante la huella digital del modelo.
- Control de calidad de registros: la huella digital SHA-256 permite verificar que todos los vectores de un experimento se generaron con el mismo modelo, ya que BigStitcher rechaza emparejar vectores con huellas distintas.

## Benchmarks y rendimiento

| Comparacion | Version actual | Version anterior (2026-10-28) |
|---|---|---|
| Correspondencias verdaderas, conjunto de stitching, radio de busqueda 20 px | 1.946 | 1.954 |
| Correspondencias verdaderas, cabeza de raton, radio de busqueda 500 px | 10.538 | 10.461 |
| Vecino mas cercano correcto, pares de iluminacion de muestra multivida tenida con nucleos | 99,6 % | 97,6 % |
| Vecino mas cercano correcto, mosaicos de microscopia de expansion | 99,8 % | 99,5 % |
| Diferencia maxima absoluta frente a onnxruntime 1.31.1 (64 puntos) | 3,7e-7 | no disponible |
| Similitud coseno minima frente a onnxruntime (64 puntos) | 0,9999998 | no disponible |
| Reproduccion del evaluador Java de BigStitcher frente a pcmatch (fixture de 256 puntos) | 1,6e-6 | no disponible |

No se han publicado resultados de benchmarks en la informacion disponible para tareas estandar de vision como MMLU, HumanEval o GSM8K, que no aplican a este modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el modelo es de pequeno tamano (repositorio de 0,0 GB) y procesa lotes de parches de 5 x 16 x 16 x 16 en float32, por lo que la huella de memoria es reducida.
- GPU recomendadas: no disponible; al ejecutarse mediante el evaluador Java de ONNX de BigStitcher, puede funcionar en CPU o en GPU segun la implementacion de ONNX disponible en el entorno.
- Apta para GPU de consumo: si, dado el reducido tamano del grafo y de la entrada; no se especifican modelos concretos.
- Opciones de despliegue: evaluador Java de ONNX integrado en BigStitcher; onnxruntime 1.31.1 (verificado); cualquier runtime compatible con ONNX opset 18.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Invariabilidad | Dimension del descriptor | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| bigstitcher-embedding-translation-stack64 | CNN 3D, ONNX | Traslacion (aumento de +-8 grados) | 64 | MIT | Hugging Face |
| bigstitcher-embedding-rotinv-stack64 | CNN 3D, ONNX | Rotacion y reflexion | 64 | MIT (segun repositorio hermano) | Hugging Face |
| Version anterior translation-stack64 (2026-10-28) | CNN 3D, ONNX | Traslacion | 64 | MIT | Hugging Face (commit `d90228e27803fe0675751f7adb7004d6d8ff0b97`) |

No se dispone de datos sobre otros modelos comparables de descriptores de puntos de interes 3D en la informacion proporcionada.

## Limitaciones y advertencias

- Solo invariante a traslacion: las vistas deben tener una orientacion aproximadamente comun; el aumento de entrenamiento cubre solo +-8 grados. Para vistas rotadas o reflejadas hay que usar el modelo rotinv enlazado.
- Entrenado sobre beads y estructuras similares a nucleos detectadas mediante DoG; otras estructuras pueden generar descriptores de baja calidad.
- Los puntos a menos de unas 15 sigma del borde de la imagen pierden parte de sus cubos mayores (enmascarados, no rellenados con ceros); en volumenes grandes hay muchos menos puntos afectados.
- BigStitcher rechaza emparejar vectores con huellas digitales distintas: es obligatorio re-embeddar todas las vistas con un mismo modelo antes de emparejar.
- Los archivos ONNX y su sidecar JSON deben mantenerse juntos con los nombres emparejados; separarlos rompe la carga del modelo.
- Riesgo de alucinacion: no aplica en el sentido linguistico, pero el emparejamiento puede producir correspondencias falsas si la similitud supera el umbral en estructuras repetitivas; el test de ratio y RANSAC mitigan parcialmente este riesgo.
- Licencia MIT: permite uso comercial y modificacion, con la obligacion habitual de incluir el aviso de copyright y la licencia.
- No se han publicado datos sobre sesgos del modelo; su ambito es acotado a microscopia de hoja de luz.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/JaneliaSciComp/bigstitcher-embedding-translation-stack64
- Modelo invariante a rotacion y reflexion: https://huggingface.co/JaneliaSciComp/bigstitcher-embedding-rotinv-stack64
- Version anterior (commit): https://huggingface.co/JaneliaSciComp/bigstitcher-embedding-translation-stack64/tree/d90228e27803fe0675751f7adb7004d6d8ff0b97
- URI fijada de la version anterior: hf://JaneliaSciComp/bigstitcher-embedding-translation-stack64@d90228e27803fe0675751f7adb7004d6d8ff0b97/translation-stack_sigma5-30_mask_floor_ds1345678_p2000_s0_local_neg3r500.onnx
- Repositorio pcmatch (commit 790889c): no disponible como enlace directo en la informacion proporcionada
- Documentacion de BigStitcher: no disponible como enlace directo en la informacion proporcionada
