# fkz1103/HPE-PEFT-ckpts

## Resumen

HPE-PEFT (Hierarchical Point Encoding for Parameter-Efficient Fine-Tuning via Group Geometry on the Positional Pathway) es un conjunto de checkpoints para ajuste fino parametro-eficiente (PEFT) de modelos de nubes de puntos basados en Point-MAE. Lo publica el usuario fkz1103 en Hugging Face, con codigo en GitHub y un articulo enviado a la revista *Pattern Recognition*. El repositorio contiene los pesos entrenados para clasificacion de objetos, segmentacion de partes y segmentacion semantica de escenas 3D.

La propuesta tecnica se centra en inyectar modulacion jerarquica en la via posicional (positional pathway) de un backbone transformer de nubes de puntos, con una dimension de cuello de botella configurable (b=16, 32, 64, 128). El backbone Point-MAE (22,8 M de parametros) permanece congelado y solo se entrenan entre 0,275 M y 2,12 M de parametros, es decir, entre el 1,24 % y el 8,87 % del total, segun la tarea y la variante.

Es relevante porque demuestra que es posible adaptar modelos 3D preentrenados a nuevas tareas de vision de nubes de puntos con una fraccion minima de parametros entrenables y sin test-time voting ni aumentos geometricos, obteniendo resultados competitivos en ModelNet40, ScanObjectNN-Hardest, ShapeNetPart y S3DIS. El repositorio ocupa 1,0 GB y los pesos se distribuyen en formato PyTorch `.pth` bajo licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de nubes de puntos (backbone Point-MAE congelado + modulo PEFT HPE en la via posicional) |
| Parametros totales | 22,10 M (clasificacion) / 22,82 M (segmentacion), incluyendo backbone congelado |
| Parametros activos | No aplica (no es un modelo MoE). Parametros entrenables: 0,275 M a 2,12 M segun checkpoint |
| Longitud de contexto | No aplica (modelo de vision 3D, no de lenguaje). Entrada: 2.048 puntos por muestra o bloque |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No aplica (modelo de vision 3D) |
| Licencia | MIT |
| Formato de pesos | PyTorch `.pth` (diccionario con `base_model`, `optimizer`, `epoch`, `metrics`, `best_metrics`) |

## Arquitectura y entrenamiento

El modelo parte de un backbone Point-MAE congelado de 22,10 M de parametros (clasificacion) o 22,82 M (segmentacion). Sobre la via posicional del transformer se inserta un modulo de codificacion jerarquica de puntos (HPE) que aplica modulacion por capas con una dimension de cuello de botella `b` configurable. Solo se optimizan los parametros de este modulo y la cabeza de tarea, manteniendo el resto del backbone sin actualizar.

El entrenamiento sigue un calendario de 150 epocas. Los resultados publicados corresponden al checkpoint de la ultima epoca (`ckpt-last`), no al de mejor metrica, porque el area de evaluacion de S3DIS no se usa para seleccionar modelo. La inferencia se realiza en un unico pase, sin aumentos geometricos y sin test-time voting. En segmentacion de objetos y partes se usan 2.048 puntos por muestra; en S3DIS, bloques de 1 m x 1 m muestreados tambien a 2.048 puntos. La matriz de confusion 13x13 de S3DIS debe acumularse sobre todos los puntos de test del area completa antes de calcular el IoU por clase.

## Capacidades

- Clasificacion de objetos 3D a partir de nubes de puntos (ModelNet40, ScanObjectNN-Hardest).
- Segmentacion de partes de objetos (ShapeNetPart).
- Segmentacion semantica de escenas interiores (S3DIS, Area 5).
- Ajuste fino parametro-eficiente sobre un backbone preentrenado congelado, con control del coste mediante la dimension de cuello de botella `b`.
- Inferencia en un solo pase, sin voting ni aumentos en test.
- Soporte de reanudacion de entrenamiento: los checkpoints incluyen estado del optimizador, epoca y metricas.
- No dispone de capacidades de generacion de texto, tool calling, agentes ni multilingues, al no ser un modelo de lenguaje.

## Casos de uso

- Clasificacion de objetos 3D en pipelines de vision industrial: cargar `hpe_modelnet40.pth` o `hpe_scanobjectnn.pth` y clasificar nubes de puntos de 2.048 puntos con un backbone congelado, utiles cuando no se dispone de presupuesto para reentrenar el modelo completo.
- Segmentacion semantica de escenas interiores: emplear `hpe_s3dis.pth` para etiquetar bloques de 1 m x 1 m en escenas de interior, con 0,98 M de parametros entrenables frente a los 22,8 M del modelo completo.
- Segmentacion de partes de objetos CAD: usar `hpe_shapenetpart.pth` para etiquetar componentes de mallas o nubes de puntos de 2.048 puntos, con 0,99 M de parametros entrenables (4,34 %).
- Investigacion en PEFT para vision 3D: reproducir los experimentos de ablacion sobre la dimension de cuello de botella (b=16, 32, 64, 128) con los checkpoints `hpe_ablation_b*.pth` y comparar frente a linear probing, LoRA y adapters.
- Prototipado rapido en entornos con recursos limitados: al congelar el backbone y entrenar solo entre 0,275 M y 2,12 M de parametros, el ajuste cabe en GPU de gama media y reduce el coste de almacenamiento de estados de optimizador.
- Evaluacion comparativa de metodos PEFT en 3D: los checkpoints de linear probing, LoRA y adapter incluidos en el repositorio permiten reproducir la tabla comparativa de S3DIS sin reentrenar desde cero.
- Despliegue en sistemas de robotica o realidad aumentada que requieran segmentacion de escenas con modelos ligeros y licencia permisiva (MIT).

## Benchmarks y rendimiento

Clasificacion de objetos:

| Checkpoint | Dataset | Parametros entrenables | OA | mAcc |
|---|---|---|---|---|
| `hpe_modelnet40.pth` | ModelNet40 | 310,3 K (1,40 %) | 93,35 | 90,33 |
| `hpe_scanobjectnn.pth` | ScanObjectNN-Hardest | 303,9 K (1,38 %) | 79,90 | 77,21 |

Segmentacion de partes (ShapeNetPart):

| Checkpoint | Parametros entrenables | Part-mIoU | Inst-mIoU | Cls-mIoU | Acc |
|---|---|---|---|---|---|
| `hpe_shapenetpart.pth` | 0,99 M (4,34 %) | 81,32 | 91,26 | 89,58 | 93,40 |

Segmentacion semantica (S3DIS, Area 5), mismo backbone Point-MAE congelado y mismo protocolo de inferencia en un pase:

| Checkpoint | Metodo | Config | Parametros entrenables | mIoU | OA | mAcc |
|---|---|---|---|---|---|---|
| `hpe_s3dis.pth` | HPE-PEFT (propuesto) | b=64, modulacion por capas | 0,98 M (4,30 %) | 62,12 | 88,05 | 74,77 |
| `linear_s3dis.pth` | Linear probing | solo cabeza de tarea | 0,93 M (4,11 %) | 59,02 | 87,13 | 71,86 |
| `lora_s3dis.pth` | LoRA | r=4, alpha=1, qkv de atencion | 1,01 M (4,41 %) | 59,39 | 86,83 | 71,92 |
| `adapter_s3dis.pth` | Adapter | b=64, dentro del bloque | 2,12 M (8,87 %) | 67,22 | 89,46 | 78,28 |

Ablacion de la dimension de cuello de botella (ScanObjectNN-Hardest, clasificacion):

| Checkpoint | Dimension b | Parametros entrenables | OA |
|---|---|---|---|
| `hpe_ablation_b16.pth` | 16 | 0,275 M (1,24 %) | 78,40 |
| `hpe_ablation_b32.pth` | 32 | 0,283 M (1,28 %) | 78,60 |
| `hpe_ablation_b128.pth` | 128 | 0,360 M (1,62 %) | 79,70 |

El baseline de ajuste fino completo en S3DIS (22,8 M de parametros entrenables) es el modelo PointTransformerSeg estandar del repositorio Point-MAE; no se redistribuye en este repositorio.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo completo ronda los 22,8 M de parametros, por lo que en precision FP32 ocupa aproximadamente 90 MB de pesos; con activaciones y lotes pequenos de 2.048 puntos cabe holgadamente en cualquier GPU consumer moderna (8 GB o menos).
- GPU recomendadas: no se especifican en la documentacion. Por tamano, el modelo es apto para RTX 3060, RTX 4070, RTX 4090, A100 o H100; las GPU de gama alta solo aportan ventaja en velocidad de entrenamiento y en lotes grandes.
- Cabe en GPU consumer: si, practicamente en cualquier GPU con al menos 4-6 GB de VRAM para inferencia y lotes pequenos.
- Opciones de despliegue: al ser pesos PyTorch `.pth` con un backbone Point-MAE, el despliegue se realiza con PyTorch y el codigo del repositorio GitHub; no se documentan exportaciones a ONNX, TensorRT, vLLM, llama.cpp ni Ollama (no aplicables a un modelo de vision 3D).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros entrenables | Contexto / entrada | Rendimiento S3DIS mIoU | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HPE-PEFT (este) | 0,98 M (4,30 %) | 2.048 puntos por bloque de 1 m x 1 m | 62,12 | MIT | Hugging Face + GitHub |
| Linear probing (incluido) | 0,93 M (4,11 %) | 2.048 puntos | 59,02 | MIT | Hugging Face |
| LoRA r=4 (incluido) | 1,01 M (4,41 %) | 2.048 puntos | 59,39 | MIT | Hugging Face |
| Adapter b=64 (incluido) | 2,12 M (8,87 %) | 2.048 puntos | 67,22 | MIT | Hugging Face |
| PointTransformerSeg completo (baseline Point-MAE) | 22,8 M | 2.048 puntos | No reportado en el repositorio | No disponible | Repositorio Point-MAE (reentrenable) |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos; al entrenarse sobre ModelNet40, ScanObjectNN, ShapeNetPart y S3DIS, el rendimiento fuera de esas distribuciones (objetos sinteticos, escenas exteriores, nubes de puntos con otro muestreo) no esta garantizado.
- Riesgo de alucinacion: no aplica en el sentido de generacion de texto, pero si existe riesgo de predicciones erroneas en clases no vistas o con oclusiones severas, propio de cualquier clasificador 3D.
- Limitaciones de contexto: la entrada esta fijada a 2.048 puntos por muestra o bloque; no se documenta soporte para otras resoluciones ni para secuencias de nubes de puntos.
- Restricciones de licencia: MIT, permisiva para uso comercial; el backbone Point-MAE subyacente puede tener su propia licencia que conviene revisar antes de redistribuir.
- El articulo esta enviado a *Pattern Recognition* y aun no publicado; los resultados deben considerarse preliminares hasta la revision por pares.
- Los checkpoints incluyen el backbone completo congelado y el estado del optimizador, lo que infla el tamano del repositorio (1,0 GB) frente al numero real de parametros entrenables.
- Para reproducir S3DIS es imprescindible acumular la matriz de confusion 13x13 sobre todos los puntos de test del area antes de calcular el IoU por clase; promediar por bloques da un mIoU incorrecto y mas bajo.
- Los resultados publicados usan el checkpoint de la ultima epoca, no el de mejor metrica, por lo que no hay seleccion de modelo basada en validacion en S3DIS.
- No se proporcionan datos de cuantizacion, latencia ni throughput, lo que limita las estimaciones de despliegue en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/fkz1103/HPE-PEFT-ckpts
- Codigo: https://github.com/fkz1103/HPE-PEFT
- Articulo: enviado a *Pattern Recognition* (sin enlace publico disponible)
