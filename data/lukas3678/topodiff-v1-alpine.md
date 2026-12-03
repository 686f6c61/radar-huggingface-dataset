# Lukas3678/TopoDiff-v1-Alpine

## Resumen

TopoDiff v1 (Alpine) es un modelo de difusion para superresolucion de Modelos Digitales de Elevacion (DEM) desarrollado por Lukas3678. Se trata de una cascada de dos etapas de difusion residual con conocimiento fisico que transforma DEMs de baja resolucion (30 m) en terrenos de alta resolucion (5 m y, finalmente, 0,5 m), logrando un factor de escalado total de 60x. El modelo se publica bajo licencia Apache 2.0 y se distribuye en formato safetensors con la libreria diffusers.

La version v1-Alpine se entrena exclusivamente con datos de alta montana del conjunto SwissALTI3D a 0,5 m de resolucion, cubriendo el glaciar de Aletsch y el Matterhorn (568 km2), y se evalua de forma estrictamente fuera de distribucion en la region del Dufourspitze (94 km2). A pesar de su dominio de entrenamiento limitado (Alpes suizos, por debajo de 4.634 m), el modelo demuestra generalizacion zero-shot a regiones como el macizo del K2 en el Karakoram (hasta 8.580 m).

El modelo es relevante para la comunidad geoespacial porque aborda un problema practico: la mayoria de los DEM globales disponibles tienen resoluciones de 30 m, mientras que las aplicaciones de ingenieria, modelado de riesgos naturales y cartografia requieren resoluciones submetricas. TopoDiff ofrece una alternativa basada en aprendizaje profundo a la interpolacion bicubica clasica, con mejoras medibles en RMSE.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | UNet2DModel (difusion, v-prediction, DDIM + Classifier-Free Guidance), cascada de dos etapas |
| Parametros totales | 134,31 M (etapa 1: 57,89 M; etapa 2: 76,42 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de difusion sobre parches de imagen) |
| Tipos de cuantizacion | no disponible (pesos distribuidos en safetensors sin cuantizacion publicada) |
| Idiomas soportados | no aplica (modelo geoespacial, no linguistico) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (stage1_30m_to_5m.safetensors, stage2_5m_to_05m.safetensors) |

## Arquitectura y entrenamiento

TopoDiff emplea una cascada de dos modelos de difusion basados en UNet2DModel con prediccion de tipo v-prediction y muestreo DDIM con Classifier-Free Guidance. La etapa 1 realiza superresolucion de 30 m a 5 m (factor 6x) con un UNet de canales (64, 128, 256, 512) y 57,89 M de parametros. La etapa 2 lleva de 5 m a 0,5 m (factor 10x) con un UNet de canales (96, 192, 384, 512) y 76,42 M de parametros. El modelo incorpora condicionamiento fisico basado en pendiente y curvatura del terreno, descrito en la documentacion de arquitectura del repositorio.

El entrenamiento se realiza exclusivamente con datos SwissALTI3D a 0,5 m de resolucion en EPSG:2056, distribuyendo 662 teselas GeoTIFF: 485 del glaciar de Aletsch, 83 del Matterhorn y 94 del Dufourspitze (conjunto de test reservado). El area total de entrenamiento es de 568 km2 y el test de 94 km2. El repositorio incluye el script de entrenamiento reproducible (train_topodiff.py) y los manifiestos CSV con las URLs de descarga de los datos originales. No se especifica en la informacion disponible el numero total de tokens ni si se aplicaron tecnicas de RLHF o DPO (no aplicables en un modelo de difusion de este tipo).

## Capacidades

- Superresolucion de DEM de 30 m a 5 m (etapa 1) y de 5 m a 0,5 m (etapa 2), con cascada completa de 30 m a 0,5 m.
- Generacion de mapas de elevacion con coherencia fisica del terreno: el condicionamiento por pendiente y curvatura preserva estructuras geomorfologicas.
- Inferencia por teselas (tiled diffusion) para procesar areas extensas, con ensamblado de mosaico en vivo.
- Generalizacion zero-shot a regiones fuera de distribucion: demostrada en el macizo del K2 (Karakoram) con recortes de hasta 14.580 x 15.780 px a 0,5 m.
- Soporte de entrada y salida en GeoTIFF metrico con sistemas de referencia como EPSG:2056 y EPSG:32643.
- Interfaz de linea de comandos (topodiff_cli.py) con modo demo y API de Python.
- GUI interactiva (Tkinter + Matplotlib) que visualiza el proceso de denoising DDIM y el ensamblado de mosaicos en tiempo real.
- No dispone de tool calling, capacidades de agente, razonamiento multi-paso ni capacidades multilingues (no es un modelo de lenguaje).

## Casos de uso

- Actualizacion de cartografia de alta montana: a partir de DEM de 30 m (por ejemplo, SRTM o ALOS), generar modelos de 0,5 m para actualizar mapas topograficos de zonas alpinas, con la ventaja de que el modelo esta entrenado especificamente en terreno de alta montana suizo.
- Modelado de riesgos naturales: generar DEM submetricos para simulaciones de avalanchas, desprendimientos de roca y flujos de detritos en zonas de montana, donde la precision vertical (RMSE de 3,73 m en cascada completa) supera a la interpolacion bicubica (5,09 m).
- Planificacion de infraestructura en terreno abrupto: obtener elevaciones de detalle para trazado de pistas, telefericos o presas en zonas donde no existe levantamiento LiDAR de alta resolucion, usando el CLI con GeoTIFF de entrada.
- Visualizacion 3D y renderizado de terreno: generar hillshades y mallas de alta resolucion para QGIS u otros SIG, con GeoTIFFs pre-renderizados incluidos en el repositorio (assets/qgis_dufour/).
- Investigacion en geomorfologia: estudiar la evolucion de glaciares (el modelo se entrena con datos del glaciar de Aletsch) comparando DEM generados con levantamientos reales a distintas epocas.
- Educacion y divulgacion geoespacial: la GUI interactiva permite observar el proceso de denoising y entender como un modelo de difusion reconstruye el terreno paso a paso.
- Procesamiento por lotes de areas extensas: la inferencia por teselas permite procesar recortes grandes (el ejemplo del K2 cubre 7,29 x 7,89 km) sin requerir que el area completa quepa en memoria de GPU.

## Benchmarks y rendimiento

| Etapa | Resolucion | Arquitectura | Parametros | Benchmark Dufourspitze (held-out) |
|---|---|---|---|---|
| Etapa 1 | 30 m a 5 m (6x) | UNet2DModel (64, 128, 256, 512) | 57,89 M | RMSE 2,86 m; MAE 1,61 m (vs. bicubica: RMSE 3,87 m) |
| Etapa 2 | 5 m a 0,5 m (10x) | UNet2DModel (96, 192, 384, 512) | 76,42 M | Val-RMSE 0,70 m (epoca 23) |
| Cascada completa | 30 m a 0,5 m (60x) | Etapa 1 + Etapa 2 | 134,31 M | RMSE 3,73 m; MAE 2,20 m (vs. bicubica: RMSE 5,09 m) |

Los benchmarks se evaluan en la region del Dufourspitze (94 km2), estrictamente fuera de distribucion respecto al entrenamiento. La comparacion con bicubica se realiza sobre el nucleo de cumbre de 1,5 x 1,5 km para la cascada completa.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita en la informacion proporcionada. Con 57,89 M y 76,42 M de parametros por etapa, los pesos en fp32 ocupan aproximadamente 232 MB y 306 MB respectivamente, por lo que la VRAM necesaria es modesta y depende principalmente del tamano de tesela y del numero de pasos DDIM.
- GPU recomendadas: cualquier GPU con suficiente VRAM para el tamano de tesela elegido; el modelo es lo bastante pequeno para ejecutarse en GPUs de consumo.
- Cabe en GPU de consumo: si, previsiblemente en tarjetas como RTX 3060, RTX 4060, RTX 4090 y superiores, aunque la informacion no especifica minimos exactos.
- Opciones de despliegue: scripts propios del repositorio (topodiff_cli.py, topodiff_gui.py, topodiff_core.py) sobre diffusers y PyTorch; no se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de una comparativa con otros modelos de superresolucion de DEM basados en difusion. La unica comparacion cuantitativa incluida es frente a la interpolacion bicubica clasica, que no es un modelo de aprendizaje profundo. Se indica a continuacion la comparacion disponible:

| Referencia | Tipo | RMSE cascada 30 m a 0,5 m (Dufourspitze) |
|---|---|---|
| TopoDiff v1-Alpine | Cascada de difusion (134,31 M) | 3,73 m |
| Interpolacion bicubica | Metodo clasico | 5,09 m |

Para el resto de alternativas de la misma categoria (otros modelos de superresolucion de DEM), no disponible.

## Limitaciones y advertencias

- Dominio de entrenamiento restringido: exclusivamente alta montana suiza (Alpes, por debajo de 4.634 m). El rendimiento en desiertos, llanuras, karst o zonas costeras no esta validado; el autor planifica una v2-Global para cubrirlos.
- La generalizacion zero-shot al K2 es una demostracion cualitativa; no se aportan metricas cuantitativas de error en esa region fuera de distribucion.
- Riesgo de alucinacion topografica: como modelo generativo, puede inventar estructuras de terreno plausibles pero inexistentes, especialmente en zonas con patrones no vistos durante el entrenamiento.
- La etapa 2 tiene un Val-RMSE de 0,70 m en validacion, pero la cascada completa acumula error (RMSE 3,73 m), por lo que la precision final es menor que la de la etapa 1 aislada.
- No es un modelo de lenguaje: no soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero los datos de entrenamiento provienen de SwissALTI3D (swisstopo), cuyas condiciones de uso deben verificarse por separado para productos derivados.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta, lo que indica ausencia de validacion independiente por parte de la comunidad.
- El pipeline no esta declarado en Hugging Face (pipeline: no disponible), lo que puede complicar la integracion automatica con diffusers.
- La fecha de creacion indicada (2026-12-01) es futura respecto a la fecha habitual de consulta; conviene verificar la vigencia y el estado del repositorio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Lukas3678/TopoDiff-v1-Alpine
- Pesos etapa 1: https://huggingface.co/Lukas3678/TopoDiff-v1-Alpine/blob/main/weights/stage1_30m_to_5m.safetensors
- Pesos etapa 2: https://huggingface.co/Lukas3678/TopoDiff-v1-Alpine/blob/main/weights/stage2_5m_to_05m.safetensors
- Documentacion de arquitectura: https://huggingface.co/Lukas3678/TopoDiff-v1-Alpine/blob/main/docs/ARCHITECTURE.md
- Tutorial CLI y GUI: https://huggingface.co/Lukas3678/TopoDiff-v1-Alpine/blob/main/docs/TUTORIAL_CLI_GUI.md
- Documentacion del dataset: https://huggingface.co/Lukas3678/TopoDiff-v1-Alpine/blob/main/docs/DATASET.md
- Guia QGIS 3D: https://huggingface.co/Lukas3678/TopoDiff-v1-Alpine/blob/main/docs/QGIS_3D_GUIDE.md
- Script de entrenamiento: https://huggingface.co/Lukas3678/TopoDiff-v1-Alpine/blob/main/src/train_topodiff.py
- CLI: https://huggingface.co/Lukas3678/TopoDiff-v1-Alpine/blob/main/src/topodiff_cli.py
- GUI: https://huggingface.co/Lukas3678/TopoDiff-v1-Alpine/blob/main/src/topodiff_gui.py
- Nucleo del modelo: https://huggingface.co/Lukas3678/TopoDiff-v1-Alpine/blob/main/src/topodiff_core.py
