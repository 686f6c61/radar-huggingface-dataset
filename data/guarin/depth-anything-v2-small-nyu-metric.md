# guarin/depth-anything-v2-small-nyu-metric

## Resumen

Depth Anything V2 Small (NYU metric) es un modelo de estimacion de profundidad monocular publicado en Hugging Face por el usuario `guarin`. Se trata de un ajuste fino sobre la arquitectura Depth Anything V2 en su variante "Small", especializado en producir mapas de profundidad metrica calibrados en el dominio del dataset NYU Depth V2, es decir, salidas en metros en lugar de profundidad relativa. El modelo cuenta con 24.785.089 parametros (aproximadamente 24,8 millones) y se distribuye en formato safetensors con un tamano de repositorio de 0,1 GB.

El modelo resuelve el problema de la estimacion de profundidad densa a partir de una unica imagen RGB, una tarea fundamental en vision por computador con aplicaciones en robotica, conduccion autonoma, realidad aumentada y reconstruccion 3D. La variante "Small" de Depth Anything V2 esta disenada para inferencia eficiente, lo que la hace adecuada para despliegues en tiempo real o en hardware con recursos limitados.

La relevancia de esta ficha radica en que el modelo es un ajuste comunitario con documentacion practicamente inexistente: la model card es la plantilla automatica de Hugging Face sin rellenar. Por tanto, la mayoria de los datos tecnicos sobre entrenamiento, licencia y evaluacion no estan disponibles y deben tratarse con cautela antes de cualquier uso en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Depth Anything V2 (encoder tipo DINOv2 Small + decoder de profundidad), no confirmado en la model card |
| Parametros totales | 24.785.089 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de texto) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizacion a FP16/INT8 posible via herramientas externas) |
| Idiomas soportados | no disponible (modelo de vision, independiente del idioma) |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura corresponde a Depth Anything V2, un modelo de estimacion de profundidad monocular que combina un backbone de vision (en la familia Depth Anything V2, la variante Small emplea un encoder DINOv2 Small) con un cabezal de decodificacion densa que predice un mapa de profundidad por pixel. La variante "NYU metric" indica que el modelo ha sido ajustado para predecir profundidad metrica en el rango tipico del dataset NYU Depth V2 (interiores, hasta aproximadamente 10 metros), a diferencia de los modelos de profundidad relativa que solo preservan el orden de distancias.

No se dispone de informacion sobre el numero de tokens o imagenes de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de destilacion, ajuste supervisado o refinamiento con datos sinteticos. La model card no documenta hiperparametros, regimen de entrenamiento ni innovaciones tecnicas especificas de este ajuste. El tag `arxiv:1910.09700` presente en el repositorio corresponde a la referencia generica del calculador de impacto ambiental (Lacoste et al., 2019) que aparece en la plantilla, no a un paper del modelo.

## Capacidades

- Estimacion de profundidad monocular densa a partir de una imagen RGB.
- Salida de profundidad metrica (en metros) calibrada en el dominio de interiores tipo NYU Depth V2.
- Inferencia por imagen individual, integrable en pipelines de `transformers` con el pipeline `depth-estimation`.
- Compatible con endpoints de Hugging Face (tag `endpoints_compatible`).
- No soporta generacion de texto, codigo, matematicas ni razonamiento linguistico.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No dispone de capacidades multilingues (es un modelo puramente visual).
- No dispone de modo thinking, vision-language, audio ni otras capacidades especiales.

## Casos de uso

- Robotica de interiores: el modelo proporciona profundidad metrica calibrada en escenas indoor, lo que permite a un robot movil estimar distancias reales a obstaculos y planificar trayectorias con un unico sensor RGB de bajo coste.
- Realidad aumentada: la profundidad metrica permite anclar objetos virtuales a superficies reales con escala correcta en aplicaciones de AR movil, donde la variante Small ofrece latencia reducida.
- Reconstruccion 3D de interiores: a partir de secuencias de imagenes, los mapas de profundidad metrica se pueden fusionar en nubes de puntos o mallas con escala fisica, util para escaneo de viviendas o gemelos digitales.
- Edicion fotografica y efecto bokeh: la profundidad densa permite segmentar primer plano y fondo para desenfoque sintetico o recorte selectivo en herramientas de postproduccion.
- Navegacion asistida para personas con discapacidad visual: la estimacion de distancias en metros alimenta avisos de proximidad de obstaculos en tiempo real, aprovechando el bajo coste computacional de la variante Small.
- Preprocesado para modelos 3D o de captura de movimiento: la profundidad metrica sirve como entrada auxiliar para estimacion de pose, reconstruccion de cuerpo completo o generacion de escenas 3D.
- Control de calidad industrial en interiores: medicion aproximada de distancias a piezas o superficies en entornos controlados donde el rango metrico de NYU es suficiente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de error (AbsRel, RMSE, delta<1.25) ni comparaciones con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP32 para los 24,8 millones de parametros (los pesos ocupan aproximadamente 100 MB); en FP16, alrededor de 50 MB.
- GPU recomendadas: cualquier GPU moderna es suficiente; una NVIDIA RTX 3060, RTX 4090, A100 o H100 ejecutaran la inferencia sin problemas, pero el modelo esta sobredimensionado para estas GPU y puede correr en hardware mucho mas modesto.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer e incluso en CPU para inferencia por imagen con latencia aceptable.
- Opciones de despliegue: `transformers` con pipeline `depth-estimation`, exportacion a ONNX, TensorRT, o integracion en servicios de inferencia que soporten safetensors. No se documenta soporte oficial para llama.cpp u Ollama (no aplica a modelos de vision de este tipo).
- Latencia y throughput: no disponibles en la informacion proporcionada; por el tamano del modelo se espera latencia de milisegundos en GPU moderna, pero no hay datos confirmados.

## Comparativa con modelos similares

| Modelo | Parametros | Tipo de profundidad | Licencia | Disponibilidad |
|---|---|---|---|---|
| guarin/depth-anything-v2-small-nyu-metric | 24,8 M | Metrica (NYU) | no disponible | Hugging Face |
| Depth Anything V2 Small (original, Li et al.) | ~24,8 M | Relativa | Apache 2.0 (segun publicacion original) | Hugging Face |
| Depth Anything V2 Base (original) | ~97 M | Relativa | Apache 2.0 (segun publicacion original) | Hugging Face |
| MiDaS Small | ~24 M | Relativa | MIT (segun publicacion original) | Hugging Face / torch.hub |

No se dispone de datos de rendimiento comparativo para este ajuste concreto. La comparativa se limita a parametros y licencia; los datos de licencia de los modelos originales se citan como referencia general y deben verificarse en sus repositorios oficiales.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos; al ser un ajuste sobre NYU Depth V2, el modelo puede estar sesgado hacia escenas de interiores y degradarse en exteriores, escenas nocturnas o condiciones de iluminacion atipicas.
- Riesgo de alucinacion de profundidad en regiones ambiguas, superficies reflectantes, transparentes o con texturas repetitivas, comun en todos los modelos de profundidad monocular.
- La calibracion metrica esta limitada al dominio de NYU Depth V2 (interiores, rango de aproximadamente 10 metros); fuera de ese rango las distancias pueden ser inexactas.
- No se dispone de informacion sobre la licencia, lo que impide confirmar si el uso comercial esta permitido; es imprescindible contactar con el autor o verificar la licencia antes de un despliegue en produccion.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, sin validacion comunitaria ni evidencia de calidad mas alla del ajuste declarado.
- No hay documentacion sobre el proceso de ajuste, los datos utilizados ni la evaluacion, por lo que no se puede garantizar la fidelidad de la calibracion metrica.
- No apto para tareas de texto, codigo, razonamiento linguistico ni agentes; su uso esta restringido a vision por computador.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/guarin/depth-anything-v2-small-nyu-metric
- Referencia del calculador de impacto ambiental citada en la plantilla (Lacoste et al., 2019): https://arxiv.org/abs/1910.09700
- Calculador de impacto ambiental: https://mlco2.github.io/impact
- No se han encontrado en la busqueda web papers, blogs, repositorios ni demos adicionales especificos de este ajuste.
