# AmmarAlmzayek/dfc2023-crosscity-unet-e2s0

## Resumen

El modelo `dfc2023-crosscity-unet-e2s0` es una red U-Net con encoder ResNet-34 preentrenado en ImageNet que estima, píxel a píxel, la altura normalizada de la superficie (nDSM, altura sobre el suelo en metros) a partir de una tesela RGB de satélite de 512 x 512 píxeles. Lo desarrolla Ammar Almzayek en el marco de un proyecto de curso (Advanced Computer Vision, American University of Sharjah, otoño de 2026) centrado en medir la degradación de los modelos de altura de edificios cuando se trasladan a ciudades no vistas durante el entrenamiento.

Se trata de un modelo de regresión densa continua (una altura por píxel) entrenado exclusivamente con seis ciudades fuente del DFC2023 Track 2 (Berlín, Copenhague, Portsmouth, Nueva Delhi, Sídney y São Luís): 955 teselas de entrenamiento y 86 de validación. No ha visto ninguna imagen ni etiqueta de las cinco ciudades objetivo sobre las que se evalúa (Nueva York, Barcelona, Río de Janeiro, San Diego y Brasilia), por lo que su interés es el de un baseline de transferencia directa y de estudios de adaptación de dominio.

Con 24,4 millones de parámetros y un repositorio de 0,1 GB, es un modelo ligero y de bajo coste computacional, pero su uso previsto es estrictamente de investigación: no es un modelo de altura para producción y sus propios resultados muestran fallos graves en escenarios de cambio de dominio, como el colapso a predicciones cercanas a 0 m en Nueva York.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | U-Net con encoder ResNet-34 (segmentation-models-pytorch 0.6.0), regresión densa de un valor por píxel |
| Parametros totales | 24.455.377 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada de 512 x 512 px RGB) |
| Tipos de cuantizacion | no disponible (pesos en safetensors, fp32; el ejemplo de uso emplea autocast fp16) |
| Idiomas soportados | no disponible (modelo de visión, sin procesamiento de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`model.safetensors`) + `config.json`; requiere el código del proyecto para cargar |

## Arquitectura y entrenamiento

La arquitectura es una U-Net de segmentación adaptada a regresión: el encoder es un ResNet-34 inicializado con pesos de ImageNet (torchvision) y la cabeza decodificadora produce un mapa de altura de un solo canal. La entrada es RGB de 512 x 512 píxeles, normalizada con media y desviación típica de ImageNet; la salida son metros de nDSM por píxel, con recorte a 0 m en inferencia.

El entrenamiento usa pérdida L1 sobre alturas en metros, optimizador AdamW con weight decay 1e-4, learning rate 3e-4 para todos los parámetros, 200 pasos de warmup y decaimiento coseno, durante 5000 pasos con batch efectivo de 8 y precisión mixta fp16 (autocast con GradScaler). La aumentación se limita a volteos aleatorios y rotaciones de 90 grados. Se publica el último checkpoint (paso 5000) de la semilla 0, sin early stopping ni ajuste por modelo. Los datos provienen del DFC2023 Track 2: teselas SuperView-1 a 0,5 m (940 teselas) y Gaofen-2 a 0,8 m nativo (15 teselas), con etiquetas nDSM de Gaofen-7 y WorldView estéreo a unos 2 m de resolución. Las 86 teselas de validación fuente se usaron solo para monitorización, nunca para seleccionar checkpoint.

## Capacidades

- Regresión densa de altura de edificios (nDSM en metros) por píxel a partir de una única imagen RGB de satélite.
- Estimación de altura sobre el terreno, útil como señal auxiliar para reconstrucción urbana 3D aproximada.
- Funciona con imágenes de 0,5 m de resolución (SuperView-1) y, en menor medida, con 0,8 m (Gaofen-2).
- Inferencia en fp16 con autocast, lo que reduce requisitos de memoria y acelera el cálculo.
- No soporta tool calling, function calling ni razonamiento multi-paso: es un modelo puramente visual de regresión.
- No tiene capacidades multilingües ni de generación de texto.
- No dispone de modo thinking, visión general, audio ni otras capacidades especiales más allá de la estimación de profundidad/altura.

## Casos de uso

- Baseline de transferencia entre ciudades: sirve para cuantificar cuánto se degrada un modelo de altura al aplicarse a una ciudad no vista, comparando su RMSE con el de un modelo entrenado localmente (la métrica gamma del proyecto).
- Investigación en adaptación de dominio: punto de partida para experimentos de fine-tuning, normalización de dominio o aprendizaje adversarial sobre imágenes de satélite de 0,5 m.
- Evaluación comparativa de arquitecturas: al compartir receta con otros modelos del proyecto, permite comparar U-Net/ResNet-34 frente a otras arquitecturas bajo un protocolo idéntico.
- Docencia y reproducción de experimentos: proyecto de curso con código y configuración publicados, útil para prácticas de visión por computador aplicada a teledetección.
- Generación de nDSM aproximados en regiones con sensores y morfología similares a las ciudades fuente (Europa central, Sídney), siempre como señal exploratoria y no para decisiones de ingeniería.
- Detección de anomalías urbanas a gran escala: mapas de altura de baja resolución para priorizar zonas que requieran inspección con datos de mayor calidad.
- Estudio de sesgos de altura: análisis de la subestimación sistemática de edificios altos (sesgo de -48,6 m en píxeles por encima de 30 m en Nueva York) como caso de estudio metodológico.

## Benchmarks y rendimiento

Resultados de transferencia directa publicados en la model card (semilla 0, predicciones recortadas a 0 m, sin test-time augmentation). E2 es este modelo (nunca vio la ciudad objetivo); E1 es la misma arquitectura y receta entrenada con la mitad de entrenamiento local de esa ciudad; gamma = E2 RMSE / E1 RMSE.

| Ciudad objetivo | E2 RMSE px (m) | E2 RMSE bldg (m) | E1 RMSE px (m) | gamma | Sesgo > 30 m (m) |
|---|---|---|---|---|---|
| NewYork | 22,99 | 35,63 | 14,68 | 1,57 | -48,6 |
| Barcelona | 11,21 | 13,33 | 8,29 | 1,35 | -16,0 |
| Rio | 9,43 | 14,39 | 10,66 | 0,88 | -27,9 |
| SanDiego | 2,47 | 3,82 | 1,96 | 1,26 | n/a |
| Brasilia | 3,51 | 4,99 | 1,54 | 2,27 | n/a |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible, al no ser un modelo de lenguaje. Las medias de dos semillas y los errores por bandas de altura están en el repositorio del proyecto (`results/e1e2/summary.md`).

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp16 para una tesela de 512 x 512 (24,4 M de parámetros, unos 50 MB de pesos en fp16); en fp32, alrededor de 100 MB de pesos más activaciones.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; una RTX 3060, RTX 4090, A100 o H100 son más que suficientes y el cuello de botella será el preprocesado de imágenes, no el modelo.
- Cabe holgadamente en GPU de consumo, incluidas GTX 1650, RTX 3050 y superiores; también puede ejecutarse en CPU para lotes pequeños.
- Opciones de despliegue: PyTorch nativo con el código del proyecto (obligatorio para construir el modelo y aplicar la normalización correcta); exportación a ONNX o TorchScript posible, aunque no documentada; no hay pesos GGUF ni integración con Ollama o llama.cpp, al no ser un modelo de lenguaje.
- Latencia y throughput estimados: no disponibles en la información proporcionada; por el tamaño del modelo se espera del orden de milisegundos por tesela en GPU moderna, pero no hay cifras publicadas.

## Comparativa con modelos similares

No hay una comparativa directa publicada con otros modelos de estimación de altura en la información disponible. La comparación más cercana es interna al proyecto: el propio modelo E1 (misma arquitectura entrenada localmente), que sirve como referencia de techo para cada ciudad objetivo.

| Modelo | Parámetros | Entrada | RMSE px (m) en Nueva York | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| dfc2023-crosscity-unet-e2s0 (E2) | 24,4 M | RGB 512 x 512, 0,5 m | 22,99 | Apache 2.0 | Hugging Face |
| E1 (misma arquitectura, entrenamiento local) | 24,4 M | RGB 512 x 512, 0,5 m | 14,68 | no publicada como modelo separado | resultados en repositorio del proyecto |
| Otros modelos del proyecto (no detallados) | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Colapso en Nueva York: el modelo predice aproximadamente 0 m en casi toda la imagen (baja relación señal-ruido), por lo que su gamma de 1,57 subestima la magnitud real del fallo.
- Alta variabilidad entre semillas en Brasilia: RMSE de píxel de 3,51 m con esta semilla frente a 4,25 m con la semilla 1.
- Subestimación sistemática de edificios altos, especialmente tras el cambio de dominio: sesgo de -48,6 m en Nueva York, -27,9 m en Río y -16,0 m en Barcelona para píxeles con altura real superior a 30 m.
- Receta compartida sin ajuste por modelo, sin early stopping, usando el último checkpoint y una sola semilla: los números son una comparación justa bajo el protocolo del proyecto, no el mejor resultado posible de la arquitectura.
- Entrenado con 955 teselas de seis ciudades y dos sensores; no probado en otros sensores, resoluciones o regiones geográficas.
- Uso previsto exclusivamente de investigación: no debe emplearse para decisiones de ingeniería, planificación urbanística o seguridad.
- Licencia Apache 2.0 permite uso comercial del código y los pesos, pero los datos DFC2023 no se redistribuyen y quedan sujetos a sus propios términos (IEEE DataPort, doi:10.21227/mrnt-8w27).
- El encoder parte de pesos ImageNet de torchvision (ResNet-34), con las condiciones de uso que ello implica.
- Riesgo de alucinación en el sentido de predicciones plausibles pero incorrectas en morfologías urbanas no representadas en el conjunto fuente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AmmarAlmzayek/dfc2023-crosscity-unet-e2s0
- Repositorio del proyecto: https://github.com/AmmarAlmzayek/cross-city-height-estimation
- Dataset DFC2023 en IEEE DataPort: doi:10.21227/mrnt-8w27
- Artículo del DFC2023 (IEEE GRSS Data Fusion Contest): Persello et al., IEEE Geoscience and Remote Sensing Magazine, vol. 11, n.º 1, pp. 94-97, 2023
- segmentation-models-pytorch: https://github.com/qubvel-org/segmentation_models.pytorch
