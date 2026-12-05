# iaac-maai/2627-t1-aim1-g04-sketcheat-floorplan-cvae

## Resumen

ResPlan es un autoencoder variacional condicional (CVAE) desarrollado por el equipo 4 del IAAC AI Architecture Hackathon 2026, dentro del Master in Advanced Architecture del Institute for Advanced Architecture of Catalonia. El modelo aprende representaciones latentes de plantas de vivienda residencial a partir del dataset ResPlan y permite reconstruir e interpolar entre configuraciones espaciales. No es un modelo de lenguaje: es un modelo generativo de imagen especializado en geometria arquitectonica rasterizada.

La variante publicada, CVAE_z64, tiene 2,32 millones de parametros y un espacio latente de 64 dimensiones. Trabaja sobre una representacion de 14 canales geometricos a resolucion de 64 x 64 pixeles, condicionada por tres variables numericas (area neta, area y profundidad de muro). Se distribuye exclusivamente en formato ONNX para inferencia con ONNX Runtime.

Su relevancia es acotada y experimental: sirve como herramienta de exploracion de diseno para arquitectos e investigadores, no como sistema de produccion de planos constructivos. El propio autor lo declara adecuado para investigacion exploratoria y descarta explicitamente su uso para generacion de planos listos para obra. Con 73 descargas y sin likes, su adopcion es marginal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conditional Variational Autoencoder (CVAE) convolucional |
| Parametros totales | 2,32 M (variante CVAE_z64) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de imagen, no de texto) |
| Tipos de cuantizacion | no disponible (exportacion ONNX en precision original) |
| Idiomas soportados | no disponible (no procesa texto) |
| Licencia | other (ver advertencias) |
| Formato de pesos | ONNX (`resplan_cvae.onnx`) |

Especificaciones adicionales:

| Parametro | Valor |
|---|---|
| Dimension latente | 64 |
| Entrada geometrica | `(batch, 14, 64, 64)`, valores binarios 0/1 |
| Entrada de condicionamiento | `(batch, 3)` — area neta, area, profundidad de muro |
| Salida | 14 canales a 64 x 64 |
| Runtime | ONNX Runtime |
| Tamano del repositorio | 0,0 GB (pesos por debajo del umbral de redondeo) |

## Arquitectura y entrenamiento

El modelo es un CVAE con encoder convolucional que procesa el tensor de 14 canales junto con las tres caracteristicas numericas de condicionamiento, y un decoder que reconstruye los 14 canales a partir del vector latente y de las mismas condiciones. Durante el entrenamiento se aplica el truco de reparametrizacion para muestrear del espacio latente. La funcion objetivo combina perdida de reconstruccion y divergencia KL, con ponderacion no especificada en la model card.

Se entrenaron tres configuraciones con el mismo split de datos: CVAE_z32 (32 dimensiones, 1,92 M de parametros), CVAE_z64 (64 dimensiones, 2,32 M) y CVAE_z128 (128 dimensiones, 3,11 M). La variante z64 obtuvo el mejor objetivo de test (187,84) frente a z128 (196,96) y z32 (205,52). La divergencia KL crece con la dimension latente (7,21 / 15,88 / 22,79), lo que sugiere que el modelo de mayor capacidad no compensa el coste de regularizacion en este dataset.

El dataset ResPlan contiene aproximadamente 17.000 plantas residenciales con geometria de muros, puertas, ventanas, balcones y estancias. No se documentan en la model card el numero de tokens, la composicion detallada del split, el numero de epocas, el tamano de batch ni si se aplico ajuste fino adicional. Tampoco se especifica la arquitectura interna de las capas (numero de bloques, canales por capa, uso de normalizacion).

## Capacidades

- Reconstruccion de plantas residenciales en 14 canales geometricos (muro, puerta, ventana, puerta de entrada, dormitorio, bano, cocina, salon, interior, balcon, jardin, aparcamiento, piscina y terreno).
- Interpolacion en el espacio latente entre dos plantas, generando representaciones espaciales intermedias.
- Condicionamiento numerico por area neta, area total y profundidad de muro.
- Exploracion de patrones espaciales aprendidos del dataset ResPlan.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingues: no procesa texto.
- No dispone de modo thinking, vision general, audio ni otras modalidades fuera del raster geometrico de 14 canales.

## Casos de uso

- Exploracion de variantes de planta en fase conceptual: el arquitecto introduce dos plantas de referencia y obtiene interpolaciones latentes que sugieren configuraciones espaciales intermedias, utiles para romper bloqueos creativos en etapas tempranas.
- Investigacion academica sobre modelos generativos en arquitectura: el modelo sirve como baseline reproducible de CVAE sobre ResPlan para comparar con GANs, difusiones o transformers aplicados a generacion de plantas.
- Docencia en diseno computacional: estudiantes pueden inspeccionar el espacio latente, visualizar reconstrucciones y entender el efecto de la dimension latente (32, 64, 128) sobre la calidad y la divergencia KL.
- Estudio de sensibilidad al condicionamiento: modificando area neta, area o profundidad de muro se puede analizar como responde la reconstruccion, util para investigar la relacion entre metricas programaticas y geometria resultante.
- Prototipado rapido de interfaces de diseno generativo: al ser ONNX de 2,32 M de parametros, se puede integrar en una aplicacion web o plugin de escritorio con ONNX Runtime sin infraestructura GPU dedicada.
- Generacion de datasets sinteticos de baja resolucion para pruebas de pipelines: las reconstrucciones a 64 x 64 pueden alimentar tests de preprocesamiento, aumentacion o visualizacion antes de disponer de datos reales anotados.
- Analisis de colapso del espacio latente: la comparativa entre z32, z64 y z128 permite estudiar el equilibrio entre reconstruccion y regularizacion KL en un dominio geometrico concreto.

## Benchmarks y rendimiento

Los unicos resultados publicados son los objetivos de entrenamiento/test del propio autor, sin comparacion con modelos externos.

| Modelo | Parametros | Dim. latente | Objetivo test | Perdida reconstruccion | Divergencia KL |
|---|---:|---:|---:|---:|---:|
| CVAE_z32 | 1,92 M | 32 | 205,52 | 205,51 | 7,21 |
| CVAE_z64 | 2,32 M | 64 | 187,84 | 187,82 | 15,88 |
| CVAE_z128 | 3,11 M | 128 | 196,96 | 196,94 | 22,79 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ni metricas especificas de dominio como IoU por canal, FID o precision/recall geometrico. Tampoco se documentan tiempos de entrenamiento ni puntuaciones de validacion.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB. Con 2,32 M de parametros en precision FP32, los pesos ocupan aproximadamente 9,3 MB; el grueso del consumo viene de las activaciones del decoder a 14 x 64 x 64.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM. El modelo funciona en CPU sin problema; una GTX 1650, RTX 3050 o incluso una iGPU reciente son suficientes.
- Cabe en cualquier GPU de consumo, incluidas integradas. No requiere A100, H100 ni RTX 4090.
- Opciones de despliegue: ONNX Runtime (CPU o CUDA), integracion en Python via `onnxruntime.InferenceSession`, o exportacion a otros runtimes compatibles con ONNX (TensorRT, OpenVINO). No se distribuyen pesos en formato PyTorch, GGUF ni safetensors.
- Latencia y throughput: no disponibles en la informacion proporcionada. Por el tamano del modelo, se espera latencia de milisegundos por muestra en CPU moderna, pero el autor no publica mediciones.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables en la documentacion proporcionada. La model card no cita alternativas ni baselines externos. Como referencia cualitativa del mismo dominio, existirian aproximaciones como House-GAN y sus variantes, o los modelos de difusion aplicados a plantas (por ejemplo, los trabajos derivados de RPLAN), pero no se han proporcionado sus datos en esta busqueda y no se pueden comparar cifras sin inventarlas.

| Criterio | ResPlan CVAE_z64 | Alternativas del dominio |
|---|---|---|
| Parametros | 2,32 M | no disponible |
| Contexto / resolucion | 64 x 64, 14 canales | no disponible |
| Licencia | other (ambigua) | no disponible |
| Formato | ONNX | no disponible |

## Limitaciones y advertencias

- Resolucion muy baja: 64 x 64 pixeles impide representar detalles geometricos finos. El propio autor reconoce que los detalles quedan borrosos o incompletos en la reconstruccion.
- No apto para produccion arquitectonica: el autor declara explicitamente que el modelo es para investigacion exploratoria y no para generar planos listos para construccion.
- Licencia ambigua: la licencia figura como "other" y la model card advierte de declaraciones contradictorias en el repositorio upstream de ResPlan. Es imprescindible consultar a los mantenedores del dataset antes de cualquier uso comercial.
- Riesgo de alucinacion geometrica: al ser un modelo generativo, las interpolaciones pueden producir configuraciones espaciales fisicamente inviables (estancias sin acceso, muros desconectados, huecos en la envolvente).
- Sesgo del dataset: entrenado exclusivamente con plantas residenciales de ResPlan, sin documentacion sobre distribucion geografica, tipologia o periodo. Probablemente no generaliza a usos no residenciales ni a tipologias ausentes del dataset.
- Sin metricas de calidad por canal: no se publican IoU, precision ni recall por elemento geometrico, por lo que no se puede evaluar que canales reconstruye bien y cuales falla.
- Preprocesamiento acoplado: las condiciones numericas se escalan con parametros ajustados que deben recuperarse de `config.json`. Un escalado incorrecto degrada la salida sin aviso.
- Sin soporte de texto ni de instrucciones: no es un modelo conversacional; cualquier interfaz debe construirse alrededor del tensor de entrada.
- Repositorio practicamente vacio en cuanto a documentacion operativa: no se detallan hiperparametros, split exacto ni procedimiento de entrenamiento reproducible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/iaac-maai/2627-t1-aim1-g04-sketcheat-floorplan-cvae
- Repositorio del dataset ResPlan: https://github.com/m-agour/ResPlan
- No se han encontrado en la busqueda web papers, blogs, demos ni repositorios adicionales asociados al modelo.
