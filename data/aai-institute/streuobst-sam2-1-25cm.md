# aai-institute/streuobst-sam2.1-25cm

## Resumen

Streuobst SAM 2.1 25cm es un modelo de segmentacion de imagenes aereas desarrollado por el appliedAI Institute for Europe (aai-institute) dentro de su proyecto qgis-segment. Se trata de un ajuste fino (fine-tuning) del encoder de imagen de SAM 2.1 hiera-b+ de Meta, entrenado especificamente para delimitar Streuobstwiesen (praderas de arbolado tradicional, tambien llamadas orchard meadows) en ortofotos RGB de Baden-Wuerttemberg.

El modelo parte de los 80,9 millones de parametros del checkpoint original de Meta (encoder Hiera con cuello de piramide de caracteristicas, encoder de prompts y decoder de mascaras) y entrena unicamente el encoder de imagen (69,1M parametros), manteniendo intactos el encoder de prompts y el decoder de mascaras. La entrada es un tile RGB de 1024 x 1024 pixeles a 0,25 m/pixel (256 m x 256 m sobre el terreno), con una unica caja delimitadora que cubre todo el tile como prompt, y la salida es una puntuacion por pixel (logit) que indica presencia de arbolado.

Su relevancia radica en que ofrece una solucion lista para produccion para la deteccion automatizada de ecosistemas agrarios tradicionales en cartografia oficial, con una licencia permisiva (Apache 2.0) y unos resultados de IoU agrupado de 0,608 en region de calibracion y 0,584 en region de test no vista, sobre el vuelo de 2025 del LGL.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SAM 2.1 hiera-b+ (encoder Hiera con feature pyramid neck, prompt encoder y mask decoder) |
| Parametros totales | 80,9 M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de vision; entrada 1024 x 1024 px a 0,25 m/px) |
| Tipos de cuantizacion | No disponible; pesos en float32 |
| Idiomas soportados | No aplica (modelo de segmentacion de imagen) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch state dict (.pt), 324 MB, SHA-256 `5db8dccf...f4a29` |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura SAM 2.1 de Meta (Ravi et al., 2024), un sistema de segmentacion de imagenes y video con encoder Hiera y cuello de piramide de caracteristicas. En este caso los modulos de memoria de video no se utilizan, ya que el modelo opera sobre imagenes individuales. El ajuste fino afecta unicamente al encoder de imagen (69,1M parametros, todos los pesos, sin adaptadores), mientras que el encoder de prompts y el decoder de mascaras permanecen como los publico Meta.

El entrenamiento se realizo en dos etapas: la version 2.0 se entreno desde el checkpoint de Meta sobre los vuelos de 2017 y 2025, y la version 2.1 (esta) se ajusto adicionalmente sobre tiles con nitidez variable para hacer el modelo robusto frente a diferencias de enfoque. Los datos proceden de ortofotos digitales RGB del LGL de Baden-Wuerttemberg (vuelos de 2017 y 2025, 0,20 m/px remuestreados bilinealmente a 0,25 m/px) y las etiquetas de referencia son los 13.083 poligonos del censo Streuobst de la RVNA de 2021. El area de entrenamiento abarca 1.778 km^2 con 27.133 tiles por vuelo (6.541 con arbolado), y la separacion entre conjuntos se hace sobre el terreno (no por tile) para evitar fuga de informacion.

El proceso de entrenamiento utilizo una unica NVIDIA Tesla V100-SXM2 de 32 GB, con 27.936 pasos de optimizador y lotes de 4 tiles (112k vistas de tile), completandose en aproximadamente 5,4 horas.

## Capacidades

- Segmentacion binaria de arbolado tradicional (Streuobstwiesen) en imagenes aereas RGB a 0,25 m/px.
- Inferencia sobre tiles de 1024 x 1024 px (256 m x 256 m en el terreno) con un prompt de caja delimitadora que cubre el tile completo.
- Salida de puntuacion por pixel (logit), con umbral de decision configurable (positivo para arbolado si la puntuacion supera 0).
- Robustez frente a variaciones de nitidez en los tiles de entrada (mejora introducida en la version 2.1 respecto a la 2.0).
- Integracion con el ecosistema qgis-segment: plugin de QGIS, servicio de inferencia y linea de comandos (`streuobst-segment --model sam2.1-25cm`).
- Carga mediante `streuobst.inference.model_specs.load_model("sam2.1-25cm")`.
- No dispone de capacidades de generacion de texto, razonamiento, codigo, tool calling ni agentes.

## Casos de uso

- Cartografia automatica de ecosistemas agrarios: el modelo segmenta praderas de arbolado tradicional en ortofotos oficiales a 0,25 m/px, permitiendo generar capas vectoriales actualizadas sin trabajo manual de fotointerpretacion.
- Monitorizacion de cambios en el paisaje: al procesar vuelos de distintos anos (2017 y 2025) sobre una misma rejilla de tiles, se pueden detectar perdidas o recuperaciones de superficie de arbolado tradicional.
- Integracion en QGIS para tecnicos forestales y agrarios: el plugin qgis-segment permite al usuario cargar ortofotos y obtener la delimitacion de Streuobstwiesen directamente en su entorno SIG.
- Planificacion de politicas agroambientales: las administraciones pueden cuantificar la superficie de estos habitats para subvenciones o programas de conservacion, usando el modelo como primera pasada que luego se revisa manualmente.
- Inventario de biodiversidad: las praderas de arbolado tradicional son habitats de alto valor ecologico; el modelo facilita inventarios a escala regional (el area de entrenamiento abarca 1.778 km^2 de la RVNA).
- Analisis de series temporales en teledeteccion: al ser robusto a variaciones de nitidez entre vuelos, permite comparar ortofotos de diferentes fechas o proveedores sin perder deteccion de arbolado.
- Generacion de datos de entrenamiento para otros modelos: las segmentaciones producidas pueden servir como pseudoetiquetas para entrenar clasificadores o modelos de segmentacion semantica de mayor alcance.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre el vuelo de 2025 del LGL, procesados con el pipeline del plugin:

| Metrica | Version 2.1 (este modelo) | Version 2.0 |
|---|---|---|
| IoU agrupado en region de calibracion (no vista en entrenamiento) | 0,608 | 0,601 |
| IoU agrupado en region de test retenida | 0,584 | 0,587 |

El autor indica que los contornos de la version 2.1 son ligeramente mas ajustados: una mayor proporcion de lo marcado como arbolado pertenece al censo, aunque se detecta una fraccion ligeramente menor del censo. No se han publicado otros resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos ocupan 324 MB en float32; con el encoder Hiera y el decoder de mascaras activos, la inferencia sobre un tile de 1024 x 1024 px requiere aproximadamente 2-4 GB de VRAM, aunque no se proporciona una cifra oficial.
- GPU recomendadas: el entrenamiento se realizo en una NVIDIA Tesla V100-SXM2 de 32 GB; para inferencia son suficientes GPUs consumer modernas (RTX 3060 o superiores) o GPUs de datacenter (A100, H100) para procesamiento por lotes.
- Cabe en GPU consumer: si, dado el tamano reducido (80,9M parametros) y la resolucion de entrada fija.
- Opciones de despliegue: el modelo se distribuye como checkpoint de PyTorch (.pt) para la libreria sam2; el proyecto qgis-segment ofrece plugin de QGIS, servicio de inferencia y CLI (`streuobst-segment`). No se mencionan soportes para vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de segmentacion).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Streuobst SAM 2.1 25cm (este) | 80,9 M | Tile 1024 x 1024 px a 0,25 m/px | IoU 0,584-0,608 en ortofotos LGL 2025 | Apache 2.0 | Hugging Face (aai-institute) |
| SAM 2.1 hiera-b+ (Meta) | 80,9 M | Imagen general | Segmentacion generalista; no especializado en ortofotos ni arbolado | Apache 2.0 | Hugging Face (facebook) |
| Streuobst SAM 2.1 25cm v2.0 | 80,9 M | Tile 1024 x 1024 px | IoU 0,601 calibracion / 0,587 test | Apache 2.0 | Mismo repositorio, tag `v2.0` |

No se dispone de comparativas con otros modelos especializados en segmentacion de arbolado en imagenes aereas en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo esta especializado exclusivamente en Streuobstwiesen de la region de la RVNA (Baden-Wuerttemberg); su rendimiento fuera de esa zona o con otras practicas agrarias no esta validado.
- Requiere ortofotos RGB a 0,25 m/px y tiles de 1024 x 1024 px generados con la herramienta de tiling del proyecto; desviaciones en resolucion o formato pueden degradar los resultados.
- La salida es una puntuacion por pixel con umbral 0; el umbral de decision esta documentado en `metadata.json` y debe respetarse para reproducir los resultados publicados.
- Riesgo de confusion con otras cubiertas arborizadas (bosque, plantaciones regulares) no cuantificado en la informacion disponible.
- El sesgo geografico y temporal es significativo: entrenado con vuelos de 2017 y 2025 y censo de 2021; cambios en las practicas agrarias o en los sensores pueden afectar la generalizacion.
- La licencia Apache 2.0 permite uso comercial, pero el autor exige conservar `LICENSE` y `NOTICE` con cada copia de los pesos.
- El codigo del proyecto qgis-segment aun no es publico en el momento de redactar esta ficha (el autor indica que se enlazara cuando lo sea), lo que limita la reproducibilidad completa del pipeline.
- No se han publicado datos de latencia, throughput ni requisitos de VRAM oficiales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/aai-institute/streuobst-sam2.1-25cm
- Modelo base SAM 2.1 hiera-b+ (Meta): https://huggingface.co/facebook/sam2.1-hiera-base-plus
- Paper SAM 2 (Ravi et al., 2024): no disponible en la informacion proporcionada
- Repositorio qgis-segment: no disponible (el autor indica que se enlazara cuando sea publico)
- Demo o espacio: no disponible
