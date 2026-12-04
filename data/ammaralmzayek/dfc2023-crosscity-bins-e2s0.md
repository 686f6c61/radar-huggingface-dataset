# AmmarAlmzayek/dfc2023-crosscity-bins-e2s0

## Resumen

dfc2023-crosscity-bins-e2s0 es un modelo de estimación de altura de edificios a partir de una única imagen satelital RGB. Lo desarrolla AmmarAlmzayek en el marco de un proyecto de curso (Advanced Computer Vision, American University of Sharjah, otoño de 2026) centrado en medir la degradación de modelos de altura de edificios cuando se trasladan a una ciudad distinta de la de entrenamiento. El modelo predice un nDSM (modelo digital de superficie normalizado: altura sobre el suelo en metros por píxel) directamente desde la imagen.

Arquitectónicamente es una U-Net con encoder ResNet-34 preentrenado en ImageNet y una cabeza propia al estilo AdaBins: un MLP sobre la característica más profunda del encoder divide el rango 0-200 m en 128 bins adaptativos por imagen, y la altura final es el valor esperado de la distribución softmax sobre los centros de bin. Tiene 24.638.016 parámetros y un tamaño de repo de 0,1 GB, lo que lo hace muy ligero.

Es relevante como referencia metodológica para estudios de domain shift en teledetección: se libera como modelo fuente (E2) entrenado solo con seis ciudades y evaluado por transferencia directa en cinco ciudades objetivo, junto con las métricas de comparación frente a un modelo entrenado localmente (E1). Su uso previsto es exclusivamente de investigación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | U-Net con encoder ResNet-34 (ImageNet) y cabeza AdaBins-style de 128 bins adaptativos |
| Parametros totales | 24.638.016 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión por píxel; entrada de tiles de 512 x 512 px RGB) |
| Tipos de cuantizacion | no disponible (pesos en safetensors, sin variantes GGUF ni cuantizadas publicadas) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (model.safetensors) y config.json |
| Entrada | RGB, tiles de 512 x 512 px, normalización ImageNet |
| Salida | nDSM en metros por píxel, recortado a un máximo de 200 m |
| Rango de predicción | 0 a 200 m (centro del bin superior) |
| Resolución de entrenamiento | 0,5 m (SuperView-1) y 0,8 m nativo (Gaofen-2) |

## Arquitectura y entrenamiento

El modelo es una U-Net con backbone ResNet-34 inicializado con pesos ImageNet de torchvision. Sobre la característica más profunda del encoder se aplica un MLP que genera, por imagen, 128 bins adaptativos que cubren el rango 0-200 m; para cada píxel se calcula un softmax sobre esos bins y la altura predicha es la suma de probabilidad por centro de bin (valor esperado). La pérdida combina L1 sobre alturas en metros y 0,1 veces una chamfer loss que atrae los centros de bin hacia las alturas presentes en la imagen. Según la taxonomía del propio proyecto, se clasifica como M2 (distribution-aware, asignación de píxeles a bins de altura para reducir la subestimación de edificios altos poco frecuentes) y T0 (sin conocimiento adicional más allá de las etiquetas del dominio, salvo la inicialización ImageNet).

El entrenamiento usa DFC2023 Track 2 (2023 IEEE GRSS Data Fusion Contest): 955 tiles de entrenamiento de seis ciudades fuente (Berlín, Copenhague, Portsmouth, Nueva Delhi, Sídney y São Luís) más 86 tiles de validación fuente solo para monitorización. Las etiquetas nDSM provienen de Gaofen-7 y WorldView estéreo a unos 2 m de resolución. Optimizador AdamW con weight decay 1e-4, learning rate 3e-4, 200 pasos de warmup y decaimiento coseno, 5000 pasos, batch efectivo 8, precisión mixta fp16. Aumentación con volteos y rotaciones de 90 grados. Se usa el último checkpoint (paso 5000) con semilla 0, sin ajuste por modelo ni early stopping.

## Capacidades

- Estimación de altura de edificios (nDSM en metros) a partir de una única imagen RGB satelital de 512 x 512 px.
- Predicción densa por píxel con distribución de probabilidad sobre 128 bins adaptativos por imagen.
- Manejo de escenas urbanas con edificios de hasta 200 m de altura.
- Generalización entre ciudades mediante transferencia directa (sin reentrenamiento), aunque con degradación medida.
- Funciona con imágenes de al menos dos sensores (SuperView-1 a 0,5 m y Gaofen-2 a 0,8 m nativo).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un modelo puramente visual y de regresión densa.

## Casos de uso

- Evaluación de domain shift en teledetección: sirve como baseline fuente (E2) para medir cuánto empeora un modelo de altura al aplicarse a una ciudad no vista, comparando con el modelo entrenado localmente (E1) mediante la métrica gamma.
- Investigación en adaptación de dominio: punto de partida para experimentos de fine-tuning o domain adaptation sobre imágenes RGB de 0,5 m, dado que su receta y configuración están publicadas.
- Estudio de sesgos en estimación de altura: la columna de sesgo para píxeles por encima de 30 m permite analizar la subestimación sistemática de edificios altos tras la transferencia.
- Reproducción de experimentos académicos: el repositorio del proyecto incluye el código de carga, la configuración y los resultados por semilla, lo que facilita replicar las cifras publicadas.
- Comparación de arquitecturas de regresión de altura: al compartir receta con otros modelos del estudio (misma receta para los cuatro modelos), permite aislar el efecto de la arquitectura frente a la del entrenamiento.
- Docencia y proyectos de visión por computador: modelo ligero (24,6 M de parámetros, repo de 0,1 GB) adecuado para prácticas sobre U-Net, cabezas de bins adaptativos y evaluación cross-city.
- Prototipado de pipelines de inferencia sobre tiles satelitales: con 24,6 M de parámetros y fp16, se puede ejecutar en una GPU consumer para experimentos exploratorios, siempre con fines de investigación.

## Benchmarks y rendimiento

Resultados de transferencia directa en las cinco ciudades objetivo (mitad de test de cada ciudad, separada por un buffer de 256 m; predicciones recortadas a 0 m, sin test-time augmentation). E2 es este modelo (nunca vio la ciudad objetivo); E1 es la misma arquitectura entrenada en la mitad de entrenamiento local de esa ciudad; gamma = RMSE E2 / RMSE E1 sobre píxeles.

| Ciudad objetivo | E2 RMSE px (m) | E2 RMSE bldg (m) | E1 RMSE px (m) | gamma | Sesgo > 30 m (m) |
|---|---|---|---|---|---|
| NewYork | 22,85 | 35,41 | 14,78 | 1,55 | -48,2 |
| Barcelona | 11,32 | 13,50 | 8,29 | 1,36 | -17,1 |
| Rio | 11,61 | 14,76 | 12,46 | 0,93 | -27,9 |
| SanDiego | 2,40 | 3,71 | 1,96 | 1,22 | n/a |
| Brasilia | 4,04 | 5,41 | 1,62 | 2,49 | n/a |

Valores con semilla 0. Rio presenta gamma por debajo de 1 porque sus dos mitades difieren y su conjunto local de entrenamiento es pequeño (36 tiles). San Diego y Brasilia no tienen píxeles por encima de 30 m en su mitad de test, de ahí el n/a. Las medias de dos semillas y los errores por banda de altura están en el repositorio del proyecto (results/e1e2/summary.md). No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) porque no aplican a este tipo de modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con 24,6 M de parámetros en fp16, el modelo ocupa aproximadamente 50 MB de pesos, más activaciones para tiles de 512 x 512 px. Cabe holgadamente en cualquier GPU con 4 GB o más.
- GPU recomendadas: cualquier GPU moderna con soporte CUDA; para lotes grandes o evaluación masiva, A100 o H100 no son necesarias, una RTX 4090 o incluso una RTX 3060 bastan.
- Cabe en GPU consumer: sí, en cualquier GPU consumer con al menos 4 GB de VRAM (GTX 1650, RTX 3050, RTX 4060, etc.).
- Opciones de despliegue: el modelo requiere el código del proyecto (repositorio de GitHub y entorno conda `height`); se carga con PyTorch y safetensors. No hay variantes GGUF ni soporte directo en llama.cpp, Ollama, vLLM o TGI, ya que no es un modelo de lenguaje.
- Latencia y throughput estimados: no disponibles en la información proporcionada; al ser una U-Net pequeña con entrada de 512 x 512 px, se espera un throughput alto por GPU, pero no se han publicado cifras.

## Comparativa con modelos similares

No se dispone de datos de otros modelos comparables en la información proporcionada más allá del modelo E1 del mismo estudio (misma arquitectura entrenada localmente en cada ciudad objetivo), cuyos RMSE se recogen en la tabla de benchmarks. La model card menciona explícitamente que este modelo no es HTC-DC Net ni HeightCLIP, pero no aporta cifras de esos modelos para comparar.

| Modelo | Parámetros | Contexto/entrada | RMSE (referencia) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| dfc2023-crosscity-bins-e2s0 (este) | 24,6 M | tiles RGB 512 x 512 px | 2,40-22,85 m px según ciudad | Apache 2.0 | Hugging Face |
| E1 (misma arquitectura, entrenamiento local) | 24,6 M | tiles RGB 512 x 512 px | 1,62-14,78 m px según ciudad | no disponible | solo resultados en el proyecto |
| HTC-DC Net | no disponible | no disponible | no disponible | no disponible | no disponible |
| HeightCLIP | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Colapso en Nueva York: las predicciones se acercan a 0 m en la mayoría de los píxeles, igual que ocurre con la U-Net del estudio.
- La cabeza de bins no corrige el sesgo de subestimación de edificios altos al cambiar de ciudad; el sesgo medio para píxeles por encima de 30 m es de -48,2 m en Nueva York y -27,9 m en Rio.
- La salida no puede superar el centro del bin superior de la imagen (como máximo 200 m); el rango no es la causa del colapso, ya que menos del 0,07% de los píxeles objetivo quedan por encima del bin superior.
- Brasilia varía mucho entre semillas: RMSE de píxel E2 de 4,04 m con esta semilla frente a 6,68 m con la semilla 1.
- Receta compartida sin ajuste por modelo: sin early stopping, último checkpoint y una sola semilla; las cifras son una comparación justa bajo su protocolo, no el mejor resultado de cada arquitectura.
- Entrenado con 955 tiles de seis ciudades y dos sensores; no probado en otros sensores, resoluciones o regiones.
- Uso previsto exclusivamente de investigación; no debe emplearse para decisiones de ingeniería, planificación o seguridad.
- Licencia Apache 2.0 permite uso comercial del modelo, pero los datos DFC2023 no se redistribuyen y quedan sujetos a sus propios términos (IEEE DataPort, doi:10.21227/mrnt-8w27).
- Riesgo de alucinación en el sentido de predicciones plausibles pero incorrectas en escenas o ciudades no representadas en el entrenamiento; no hay evaluación fuera del dominio DFC2023.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AmmarAlmzayek/dfc2023-crosscity-bins-e2s0
- Repositorio del proyecto: https://github.com/AmmarAlmzayek/cross-city-height-estimation
- Datos DFC2023 Track 2 (IEEE DataPort): doi:10.21227/mrnt-8w27
- Pesos ImageNet ResNet-34 de torchvision (inicialización del encoder): no disponible como enlace específico en la información proporcionada
- Paper, blog o demo adicionales: no disponibles en la información proporcionada
