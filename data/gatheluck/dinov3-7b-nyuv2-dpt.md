# gatheluck/dinov3-7b-nyuv2-dpt

## Resumen

DINOv3-7B NYUv2 DPT es un cabezal de estimacion de profundidad metrica (DPT) entrenado sobre el encoder congelado facebook/dinov3-vit7b16-pretrain-lvd1689m de Meta. Lo publica el equipo Vision Model Baselines (usuario gatheluck) como parte de los experimentos unificados del trabajo *Revisiting Vision Model Baselines in the Deep Learning Era*. No es un modelo generativo ni un modelo de lenguaje: es un componente de vision que predice mapas de profundidad en metros a partir de imagenes RGB de interior, siguiendo la geometria nativa de 224x224 pixeles y una rejilla de parches de 14x14.

El repositorio no contiene el encoder: solo incluye los pesos entrenados del cabezal DPT (48 tensores, en BF16) para tres semillas independientes, cada una entrenada durante 30 epocas. El encoder DINOv3 ViT-7B debe descargarse por separado desde el repositorio oficial de Meta en la revision indicada. Esto implica que el tamano real del repo (0,3 GB) no refleja el coste de inferencia completo, que depende del encoder de aproximadamente 7.000 millones de parametros.

Su relevancia es doble: por un lado, sirve como linea base reproducible para estimacion de profundidad metrica sobre NYU Depth V2 con un backbone de ultima generacion; por otro, documenta un protocolo de empaquetado y verificacion byte a byte de los tensores, con comprobacion de predicciones identicas en 50.176 pixeles de tres imagenes de test por semilla. La licencia es la DINOv3 License, no una licencia permisiva estandar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DPT (Dense Prediction Transformer) sobre encoder ViT congelado DINOv3 ViT-7B/16 |
| Parametros totales | No disponible (el repo solo contiene el cabezal DPT; el encoder se obtiene aparte) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de vision; entrada 224x224 RGB, rejilla 14x14) |
| Tipos de cuantizacion | Pesos en BF16; no se documentan otras cuantizaciones |
| Idiomas soportados | No disponible (no es un modelo linguistico) |
| Licencia | DINOv3 License (license_name: dinov3-license) |
| Formato de pesos | safetensors (un fichero por semilla: weights/seed-0.safetensors, seed-1, seed-2) |

## Arquitectura y entrenamiento

El modelo combina un encoder ViT DINOv3 de Meta (facebook/dinov3-vit7b16-pretrain-lvd1689m, congelado durante el entrenamiento) con un cabezal DPT entrenado. El cabezal tiene anchura oculta de 512 y kernels de fusion 3x3, e incluye normalizacion de taps, proyecciones, bloques de fusion y capas de prediccion. Los cuatro bloques de lectura (readout) con indice base cero son 9, 19, 29 y 39, con 4.096 canales cada uno. El estado entrenable contiene 48 tensores y no constituye un encoder completo: hay que construir el modelo nativo, cargar el fichero con safetensors.torch.load_file, verificar nombres y formas de todos los parametros entrenables y copiar los valores.

El entrenamiento se realizo sobre NYU Depth Dataset V2 (Silberman, Kohli, Hoiem y Fergus, ECCV 2012) para profundidad metrica, con tres semillas separadas y 30 epocas por semilla. No se documentan en la informacion disponible el numero de tokens, la composicion exacta del dataset ni el uso de RLHF/DPO (no aplicable a este tipo de modelo). La innovacion principal es metodologica: un protocolo de empaquetado reproducible con verificacion de integridad de bytes y comprobacion de predicciones identicas entre el modelo nativo y el empaquetado en 50.176 pixeles por semilla sobre tres imagenes reales de test.

## Capacidades

- Estimacion de profundidad metrica (en metros) a partir de imagenes RGB de interior, con geometria nativa 224x224 y rejilla de parches 14x14.
- Prediccion densa por pixel mediante el cabezal DPT con fusion multi-escala de cuatro bloques de lectura.
- Extraccion de caracteristicas visuales de alta calidad mediante el encoder DINOv3 ViT-7B subyacente (utilizable por separado para otras tareas de vision).
- Reproducibilidad por semilla: tres checkpoints finales independientes para analisis de varianza.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni generacion de texto.
- No dispone de capacidades multilingues ni de modalidades adicionales (audio, video).
- No dispone de modo thinking ni de decodificacion especulativa.

## Casos de uso

- Linea base academica para profundidad metrica: usar los tres checkpoints como referencia reproducible en NYUv2 para comparar nuevos cabezales o encoders, gracias a las metricas RMSE publicadas por semilla.
- Robotica de interior y navegacion: estimar distancias metricas a obstaculos en escenas indoor a partir de una unica imagen RGB, aprovechando la calibracion metrica del modelo (RMSE no alineado en torno a 0,40 m).
- Reconstruccion 3D y mapeo: generar mapas de profundidad densos por fotograma para pipelines de fotogrametria o SLAM monocular en interiores.
- Realidad aumentada: colocar objetos virtuales con oclusion correcta estimando la profundidad de la escena en tiempo de captura.
- Analisis de escenas interiores: segmentacion asistida por profundidad, deteccion de superficies de soporte y estimacion de dimensiones de habitaciones.
- Investigacion en representaciones visuales: evaluar la calidad de las caracteristicas del encoder DINOv3 ViT-7B congelado mediante una sonda lineal DPT, aislando el rendimiento del backbone.
- Verificacion de empaquetado de pesos: usar el protocolo y los checksums del repo como plantilla para publicar cabezales de forma auditable.

## Benchmarks y rendimiento

Resultados de la evaluacion original sobre el conjunto de test de 654 imagenes de NYUv2 (menor es mejor):

| Semilla | RMSE sin alinear (m) | RMSE alineado por mediana de imagen (m) |
| ---: | ---: | ---: |
| 0 | 0,4013 | 0,3889 |
| 1 | 0,4007 | 0,3909 |
| 2 | 0,4025 | 0,3942 |

No se han publicado en la informacion disponible resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros), ni comparaciones numericas con modelos alternativos de profundidad.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma exacta en la informacion proporcionada. El encoder DINOv3 ViT-7B en BF16 requiere del orden de 14 GB solo para pesos, mas activaciones; el cabezal DPT anade una cantidad comparativamente pequena.
- GPU recomendadas: A100 (40/80 GB) o H100 para el pipeline completo en BF16; el encoder de 7B no cabe holgadamente en GPUs de consumo de 24 GB con precision completa.
- GPU de consumo: posible en RTX 4090 (24 GB) solo con cuantizacion o descarga parcial del encoder; no documentado por el autor.
- Opciones de despliegue: carga manual con safetensors.torch.load_file y construccion del modelo nativo segun task_config.json; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DINOv3-7B NYUv2 DPT (este) | Cabezal DPT + encoder ViT-7B | 224x224 RGB | Profundidad metrica | DINOv3 License | Hugging Face (cabezal) + encoder Meta aparte |
| Otros cabezales DPT sobre DINOv3 | No disponible | No disponible | Profundidad | No disponible | No disponible en la informacion proporcionada |
| Alternativas de profundidad metrica (p. ej. Depth Anything, MiDaS) | No disponible | No disponible | Profundidad | No disponible | No disponible en la informacion proporcionada |

No se dispone de datos comparativos verificables en la informacion proporcionada para establecer una comparativa numerica con alternativas.

## Limitaciones y advertencias

- El repositorio no incluye el encoder: sin descargar facebook/dinov3-vit7b16-pretrain-lvd1689m en la revision b80367753773648a6793235ab9c65cdbb029506f el modelo no es funcional.
- El estado entrenable (48 tensores) no es un modelo completo; cargarlo como si lo fuera produce errores o predicciones invalidas.
- Entrenado exclusivamente en NYUv2 (interiores); el rendimiento en escenas exteriores, nocturnas o con geometria atipica no esta documentado y probablemente degrade.
- Entrada fija de 224x224: escenas de alta resolucion requieren redimensionado, con perdida de detalle fino.
- RMSE en torno a 0,40 m implica errores de decenas de centimetros, inaceptables para aplicaciones de precision subcentimetrica.
- Riesgo de alucinacion geometrica en superficies reflectantes, transparentes o con iluminacion extrema; no cuantificado en la model card.
- Licencia DINOv3 License: revisar las condiciones de uso y redistribucion antes de empleo comercial; no es una licencia permisiva estandar.
- Solo se valido el empaquetado con tres imagenes de test por semilla; la evaluacion completa no se repitio en la comprobacion del paquete.
- Sin soporte documentado de cuantizacion, exportacion a ONNX/TensorRT ni despliegue en entornos de produccion estandarizados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/gatheluck/dinov3-7b-nyuv2-dpt
- Encoder base (Meta): https://huggingface.co/facebook/dinov3-vit7b16-pretrain-lvd1689m
- Revision del encoder adoptada: https://huggingface.co/facebook/dinov3-vit7b16-pretrain-lvd1689m/tree/b80367753773648a6793235ab9c65cdbb029506f
- Proyecto y resultados: https://gatheluck.github.io/VisionModelBaselines/
- Codigo y protocolo: https://github.com/gatheluck/VisionModelBaselines
- Configuracion y checksums: https://huggingface.co/gatheluck/dinov3-7b-nyuv2-dpt/blob/main/task_config.json
- Dataset NYU Depth V2: https://cs.nyu.edu/~fergus/datasets/nyu_depth_v2.html
- Licencia: https://huggingface.co/gatheluck/dinov3-7b-nyuv2-dpt/blob/main/LICENSE
- Aviso legal: https://huggingface.co/gatheluck/dinov3-7b-nyuv2-dpt/blob/main/NOTICE
