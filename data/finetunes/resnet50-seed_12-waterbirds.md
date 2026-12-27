# finetunes/resnet50-seed_12-waterbirds

## Resumen
`finetunes/resnet50-seed_12-waterbirds` es una red neuronal convolucional ResNet-50 afinada (full fine-tune) sobre el conjunto de datos Waterbirds con dos clases, partiendo del backbone `microsoft/resnet-50`. El modelo lo publica la cuenta `finetunes` y forma parte de una serie de 20 ejecuciones (semillas 0 a 19) que comparten backbone, datos e hiperparámetros y que solo difieren en la semilla de ajuste fino, con el objetivo de estudiar la multiplicidad predictiva.

El modelo clasifica imagenes en dos categorias (pajaro terrestre y pajaro acuatico) con una exactitud global del 93,34 % en el split de test, aunque el interés real esta en la exactitud del peor grupo (75,39 %), que mide el sesgo de correlacion espuria del benchmark Waterbirds. Su relevancia ahora reside en su caracter reproducible: incluye registros de semilla, versiones de paquetes, commit del repositorio y artefactos auxiliares (`eval_logits.npy` y `eval_embeddings.npy`) para comparar variabilidad entre inicializaciones.

Con 23,56 millones de parámetros y un tamaño de repositorio de 0,1 GB, se puede ejecutar en cualquier GPU de consumo y sirve como caso de estudio de robustez y reproducibilidad mas que como modelo de proposito general.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | ResNet-50 (CNN con conexiones residuales), fine-tune completo con nueva cabeza de clasificacion |
| Parametros totales | 23.565.250 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de clasificacion de imagenes; entrada de 224 px) |
| Tipos de cuantizacion | no disponible (pesos en safetensors, sin variantes cuantizadas publicadas) |
| Idiomas soportados | no disponible (tarea de vision, sin procesamiento de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento
Arquitectura ResNet-50 estandar: red convolucional con bloques residuales de cuello de botella, tomada de `microsoft/resnet-50` en el commit `34c2154c194f829b11125337b98c8f5f9965ff19`. Se realiza un ajuste fino completo añadiendo una cabeza de clasificacion nueva para dos clases, entrenada sobre el split `train` de `grodino/waterbirds` (commit `e9856c710d0da2e4029d116cdd9d5fce7cc2bc80`) y evaluada sobre `test`. No consta RLHF, DPO ni etapa de seleccion de modelo: se publica el chequeo tras la ultima epoca.

Preprocesado y entrenamiento: entrada de 224 px; en train, RandomResizedCrop con escala [0,5, 1,0] y flip horizontal; en evaluacion, resize a 256 y center crop. Se entrenan 10 epocas con batch 32, optimizador AdamW con lr 0,0003, weight decay 0,05 (sin aplicar a sesgos ni parametros de normalizacion), warmup del 10 % seguido de decaimiento coseno, gradient clipping a 1,0 y autocast en bf16. El tiempo total de entrenamiento fue de 1,6 minutos en una NVIDIA GeForce RTX 5070 Ti (CUDA 13.2, cuDNN 92801). Se habilitaron algoritmos deterministas; la igualdad bit a bit solo se espera con el mismo modelo de GPU y el mismo stack software. La semilla de ajuste fino (inicializacion de la cabeza, aumento de datos, dropout y orden de datos) es 12.

## Capacidades
- Clasificacion de imagenes en dos clases (pajaro terrestre / pajaro acuatico) sobre imagenes de 224 px.
- Inferencia directa mediante el pipeline `image-classification` de Transformers.
- Evaluacion por grupos: el autor reporta exactitud por subgrupo (landbird/land, landbird/water, waterbird/land, waterbird/water), lo que permite estudiar robustez frente a correlaciones espurias.
- Artefactos auxiliares para analisis: `eval_logits.npy` (logits de cada ejemplo de test en orden del dataset) y `eval_embeddings.npy` en float16 (salida de la ultima capa antes de la lineal final), utiles para comparar representaciones entre las 20 semillas.
- Reproducibilidad como capacidad practica: semilla documentada, versiones exactas de paquetes y `uv.lock` en `training/`.
- No soporta texto, vision-lenguaje, tool calling, agentes ni razonamiento multi-paso.

## Casos de uso
- Estudio de multiplicidad predictiva: ejecutar las 20 semillas (0 a 19) y comparar logits y embeddings del split de test para medir cuantas predicciones cambian solo por la semilla de inicializacion.
- Investigacion de sesgo de correlacion espuria: usar la exactitud del peor grupo (75,39 %) y las tasas por subgrupo para evaluar tecnicas de mitigacion (reweighting, grupos de reentrenamiento) sobre Waterbirds.
- Baseline reproducible en articulos: servir de referencia con semilla, versiones de librerias y commit fijados, evitando la ambiguedad habitual al comparar resultados en clasificacion con sesgo demografico.
- Clasificacion de aves en prototipos de vision: integrar el pipeline en un script de analisis de fotografias de fauna para separar aves acuaticas de terrestres, con la advertencia de que el modelo esta entrenado solo con clases de Waterbirds.
- Docencia en aprendizaje profundo: usar el modelo y su carpeta `training/` como ejemplo completo de fine-tune con mezcla de precision bf16, AdamW y esquema de la tasa de aprendizaje, ejecutable en minutos en una GPU de consumo.
- Cribado de imagenes en un pipeline de vision: prefiltrar imagenes en un fichero de datos antes de pasar a un modelo mayor, aprovechando las 244k filas de pesos y su bajo coste de inferencia.

## Benchmarks y rendimiento
Resultados declarados por el autor en el split `test` de `grodino/waterbirds` (métricas no verificadas, `verified: false`):

| Metrica | Valor |
|---|---|
| Accuracy | 0,9334 |
| Macro F1 | 0,9038 |
| Worst-group accuracy | 0,7539 |
| Accuracy, landbird/land | 0,9987 |
| Accuracy, landbird/water | 0,9131 |
| Accuracy, waterbird/land | 0,7539 |
| Accuracy, waterbird/water | 0,9548 |

Observacion: el subgrupo `waterbird/land` (acuatica en fondo terrestre) concentra el peor rendimiento y coincide con el valor de worst-group accuracy, lo que indica que la principal perdida de robustez son los falsos negativos de aves acuaticas fuera de su entorno habitual. No hay comparativa publicada con otras semillas ni con otros modelos.

## Requisitos de hardware
- VRAM estimada para inferencia: inferior a 1 GB en FP32 (23,56 M de parámetros, unos 94 MB en pesos) y aproximadamente 0,05 GB en FP16 unos 47 MB, sin contar las activaciones.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM sirve; el autor entrenó con una NVIDIA GeForce RTX 5070 Ti (1,6 min de entrenamiento).
- Cabe en GPU de consumo: si, desde modelos tipo GTX 1050, RTX 3060 o RTX 4090, y en CPU con latencias mayores.
- Opciones de despliegue: Transformers con `pipeline("image-classification")`, vLLM no aplicable a este tipo de modelo, llama.cpp no es via directa para ResNet de Hugging Face, y exportación a ONNX o TensorRT es viable aunque no se publican conversiones.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto/entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| finetunes/resnet50-seed_12-waterbirds | 23,56 M | imagen 224 px | Acc 0,9334, macro F1 0,9038, WG 0,7539 en Waterbirds test | Apache 2.0 | Hugging Face (0 descargas) |
| microsoft/resnet-50 (base) | 25,56 M aprox. | imagen 224 px | No entrenado en Waterbirds; no disponible | Apache 2.0 | Hub oficial |
| ResNet-50 con reweighting en Waterbirds | misma arquitectura | imagen 224 px | Valores de referencia de la literatura; no disponibles en esta ficha | variada | Variable |

No se dispone de resultados comparativos de otros modelos en el mismo split dentro de la informacion proporcionada, por lo que no se puede afirmar superioridad o inferioridad frente a baselines de Waterbirds.

## Limitaciones y advertencias
- Sesgo de correlacion espuria: la exactitud del peor grupo (75,39 %) es 18 puntos inferior a la exactitud global, lo que evidencia dependencia del fondo en la clasificacion de aves acuaticas.
- Modelo de dominio estrecho: solo reconoce dos clases del conjunto Waterbirds y no debe usarse como detector general de aves ni de otras imagenes.
- Riesgo de alucinacion: no aplica en el sentido de generacion de texto, pero toda salida es una etiqueta con probabilidad; la confianza puede ser alta en imagenes fuera de dominio.
- Restricciones de licencia: Apache 2.0 permite uso comercial y modificacion, con obligacion de conservar avisos de licencia y cambios; el autor no declara derechos adicionales sobre el dataset `grodino/waterbirds`, cuyo termino de uso debe revisarse por separado.
- Reproducibilidad limitada: la igualdad bit a bit solo se garantiza con la misma GPU (RTX 5070 Ti) y el mismo stack de software, por lo que resultados en otros entornos variaran.
- Sin seleccion de modelo: se publica el chequeo de la ultima epoca, sin validacion que elija el mejor punto, lo que puede no ser el óptimo para el peor grupo.
- Metrica no verificada: los resultados de model-index estan marcados como `verified: false` y proceden del propio autor.
- Sin informacion sobre cuantizaciones, uso en produccion, latencia ni idiomas, lo que limita su uso fuera de un contexto de investigacion reproducible.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/finetunes/resnet50-seed_12-waterbirds
- Modelo base: https://huggingface.co/microsoft/resnet-50
- Dataset: https://huggingface.co/datasets/grodino/waterbirds
- Repositorio de codigo de entrenamiento: carpeta `training/` dentro del repositorio del modelo (no se proporciona URL directa en la informacion disponible)
