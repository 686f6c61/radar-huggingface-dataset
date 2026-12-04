# liuzhuoqing/EEAfford-EECF-Net

## Resumen

EEAfford-EECF-Net es el conjunto de pesos preentrenados del modelo EECF-Net, presentado en el articulo "EEAfford: A Benchmark for Multi-End-Effector 3D Affordance Grounding" (AAAI 2027) por Zeqi Liu, Rongjiang Zhu, Junyu Chen, Shuo Yang y Xinxiao Wu. No es un modelo de lenguaje: es una red neuronal de vision 3D que resuelve el problema del "affordance grounding" sobre nubes de puntos, es decir, determinar que regiones de un objeto son manipulables por un tipo concreto de efector final robotico (pinza, ventosa, gancho o mano diestra).

El modelo recibe una nube de puntos de 2.048 puntos XYZ junto con un identificador de tarea (0 a 4) y produce dos salidas: una mascara por punto con cuatro canales (uno por tipo de efector) y un vector de factibilidad de cuatro canales que indica si cada efector puede o no agarrar el objeto. La red se construye sobre un backbone PointNeXt-S con solo 956.349 parametros, lo que la hace extremadamente ligera (los checkpoints pesan unos 12 MB cada uno).

Es relevante en el contexto de robotica de manipulacion porque unifica en un unico modelo la prediccion de affordances para multiples efectores finales, algo que la mayoria de trabajos previos abordan con modelos separados por tipo de garra. El repositorio publica tres semillas de entrenamiento (2026, 2027, 2028) y un protocolo de ensemble con umbrales de validacion congelados, lo que facilita la reproducibilidad de los resultados reportados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | PointNeXt-S (encoder de nubes de puntos) con 4 etapas de decoder y 2 capas |
| Parametros totales | 956.349 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; entrada fija de 2.048 puntos XYZ |
| Tipos de cuantizacion | no disponible (pesos en punto flotante PyTorch, sin versiones cuantizadas publicadas) |
| Idiomas soportados | no aplica (modelo de vision 3D, no procesa texto) |
| Licencia | MIT |
| Formato de pesos | `.pt` (PyTorch state dict), tres ficheros de aproximadamente 12 MB |
| Entrada | tensor `[B, 2048, 3]` mas ID de tarea `0..4` |
| Salida | mascara de puntos `[B, 2048, 4]` y logits de factibilidad `[B, 4]` |
| Orden de canales de efector | `[gripper, suction, hook, dexterous_hand]` |
| Epocas de entrenamiento | 100 |
| Batch size | 16 |
| Optimizador | AdamW (lr=1e-3, weight decay=1e-4) |

## Arquitectura y entrenamiento

EECF-Net emplea como backbone PointNeXt-S, una variante ligera de PointNeXt configurada con el fichero `cfgs/shapenetpart/pointnext-s.yaml`, con cuatro etapas de decoder y dos capas por etapa. Sobre esa representacion se anaden las cabezas de prediccion: una cabeza densa que emite logits por punto para los cuatro efectores finales y una cabeza global que emite cuatro logits de factibilidad (si el objeto es agarrable con cada efector). El modelo consume 2.048 puntos XYZ y un identificador de tarea que condiciona la prediccion.

El entrenamiento se realizo durante 100 epocas con batch size 16 y AdamW (lr=1e-3, weight decay=1e-4) sobre el split `train` del benchmark EEAfford, compuesto por 1.196 objetos con supervision In-scope-16. No se documenta en la informacion disponible el numero total de tokens ni la composicion detallada del dataset mas alla de esa cifra de objetos. Tampoco se indica si se aplicaron tecnicas de refinamiento posteriores (RLHF, DPO u otras), algo por otra parte poco habitual en modelos de vision 3D de este tipo. La innovacion principal es la formulacion multi-efector: un unico modelo condicionado por tarea que cubre cuatro tipos de garra en lugar de entrenar un modelo por efector, con supervision conjunta de mascara y factibilidad.

## Capacidades

- Prediccion de affordance 3D densa sobre nubes de puntos: genera una mascara por punto para cada uno de los cuatro efectores finales.
- Clasificacion de factibilidad de agarre: emite logits de factibilidad por efector, indicando si el objeto es manipulable con pinza, ventosa, gancho o mano diestra.
- Condicionamiento por tarea: el identificador de tarea (0 a 4) permite seleccionar el efector objetivo dentro de un mismo modelo.
- Prediccion multi-efector en una sola pasada: cubre los cuatro efectores con un unico forward pass.
- Ensemble reproducible: los tres checkpoints (semillas 2026, 2027, 2028) se combinan mediante un protocolo con umbrales congelados documentado en `eecf_ensemble_protocol.json`.
- Integracion en pipelines roboticos: el formato de salida (mascara por punto y factibilidad) encaja en planificadores de agarre y en el repositorio oficial de EEAfford.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues: es un modelo puramente perceptivo de vision 3D.

## Casos de uso

- Seleccion de efector final en celulas roboticas: dado un objeto escaneado como nube de puntos, el modelo predice que efectores son factibles (salida `[B, 4]`) y permite a un planificador elegir entre pinza, ventosa, gancho o mano diestra antes de ejecutar el agarre.
- Planificacion de puntos de agarre: la mascara densa `[B, 2048, 4]` identifica las regiones del objeto donde cada efector puede actuar, que se usan como candidatos para algoritmos de grasp planning.
- Bin picking industrial: con objetos de geometria variada, la prediccion de factibilidad por efector ayuda a descartar garras no viables y reducir intentos fallidos en lineas de picking automatizado.
- Robotica de servicio y manipulacion domestica: la salida de affordance sobre nubes de puntos de objetos cotidianos permite a un robot de asistencia decidir como agarrar utensilios o envases con distintos efectores.
- Investigacion en affordance grounding: el modelo y sus tres semillas sirven como linea base reproducible para comparar metodos de affordance 3D multi-efector sobre el benchmark EEAfford.
- Prototipado rapido en laboratorio: al pesar unos 12 MB y tener menos de un millon de parametros, se puede ejecutar en GPUs modestas o incluso en CPU para pruebas de concepto y validacion de pipelines antes de desplegar en el robot real.
- Etiquetado asistido de datos: las predicciones del ensemble pueden preanotar nubes de puntos para acelerar la creacion de nuevos conjuntos de entrenamiento de affordances.

## Benchmarks y rendimiento

Resultados reportados del ensemble sobre el split final In-scope-16 del benchmark EEAfford:

| Metrica | Valor |
|---|---:|
| U-mIoU (up) | 61,0 % |
| G-mIoU (up) | 54,4 % |
| Feasibility F1 (up) | 80,1 % |
| AUPRC (up) | 86,8 % |
| FAR (down) | 9,3 % |
| FRR (down) | 13,7 % |

No se han publicado en la informacion disponible resultados comparativos frente a otros modelos en estos benchmarks, ni cifras por semilla individual.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con 956.349 parametros y checkpoints de unos 12 MB, la inferencia cabe holgadamente en menos de 1 GB de VRAM incluso con lotes grandes de nubes de 2.048 puntos.
- GPU recomendadas: cualquier GPU moderna sirve; para entrenamiento o evaluacion del ensemble se recomienda una GPU con al menos 8 GB (RTX 3060, RTX 4090, A100, H100). Para inferencia puntual, una GPU integrada o incluso CPU es suficiente.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU de consumo actual y en muchas integradas.
- Opciones de despliegue: PyTorch nativo con los scripts del repositorio oficial (`scripts/evaluate_ensemble.sh`); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo de lenguaje.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por el tamano del modelo se espera latencia de milisegundos por muestra en GPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de resultados de modelos comparables sobre el benchmark EEAfford ni de una tabla comparativa con otros metodos de affordance 3D. Como referencia estructural, el backbone PointNeXt-S es una variante ligera de PointNeXt, y la formulacion multi-efector se diferencia de trabajos de affordance 3D de un solo efector, pero no se aportan numeros para establecer una comparacion rigurosa.

| Modelo | Parametros | Contexto/entrada | Licencia | Disponibilidad |
|---|---|---|---|---|
| EECF-Net (este) | 956.349 | 2.048 puntos XYZ | MIT | Pesos en Hugging Face y codigo en GitHub |
| Alternativas de affordance 3D | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Modelo especializado: no es un modelo de lenguaje ni un modelo multimodal general; solo procesa nubes de puntos XYZ y un ID de tarea. No admite texto, imagenes RGB ni audio.
- Entrada fija de 2.048 puntos: objetos con geometria muy compleja pueden perder detalle al submuestrearse a esa resolucion.
- Dominio acotado: entrenado exclusivamente sobre el split `train` de EEAfford (1.196 objetos, supervision In-scope-16); el rendimiento fuera de esa distribucion de objetos y efectores no esta documentado.
- Cuatro efectores fijos en orden predefinido (`gripper, suction, hook, dexterous_hand`): no generaliza a otros tipos de garra sin reentrenamiento.
- Riesgo de falsos negativos y positivos en factibilidad: el propio ensemble reporta FAR del 9,3 % y FRR del 13,7 %, cifras relevantes para aplicaciones de produccion donde un agarre fallido tiene coste fisico.
- Sin datos publicados sobre sesgos: no se documentan analisis de sesgo por categoria de objeto, material o geometria.
- Licencia MIT: permisiva para uso comercial, pero conviene citar el articulo de AAAI 2027 y verificar los terminos del dataset EEAfford, que puede tener su propia licencia independiente.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: ecosistema de validacion externa practicamente inexistente; la reproducibilidad depende de los scripts oficiales y de los checksums SHA256 publicados.
- Los pesos se distribuyen como state dict de PyTorch; requieren cargar la definicion del modelo desde el repositorio GitHub, no son autocontenidos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/liuzhuoqing/EEAfford-EECF-Net
- Repositorio GitHub oficial: https://github.com/N6isy/EEAfford
- Articulo: EEAfford: A Benchmark for Multi-End-Effector 3D Affordance Grounding, Liu, Zhu, Chen, Yang y Wu, AAAI 2027 (referencia bibliografica en la model card; no se proporciona enlace directo al paper)
- PointNeXt (backbone): no se proporciona enlace en la informacion disponible
