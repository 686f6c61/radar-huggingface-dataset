# aai-institute/streuobst-sam2.1-50cm

## Resumen

Streuobst-sam2.1-50cm es un modelo de segmentación semántica de imágenes aéreas especializado en la detección de Streuobstwiesen, es decir, prados con árboles frutales tradicionales dispersos, un paisaje agrario de alto valor ecológico en Europa central. Lo desarrolla el appliedAI Institute for Europe en el marco de su proyecto qgis-segment, que publica un plugin de QGIS para localizar estas superficies en ortofotografías. El modelo es un ajuste fino (fine-tune) del checkpoint SAM 2.1 hiera-b+ de Meta, del que se entrena específicamente el codificador de imágenes sobre teselas aéreas de 0,5 m por píxel.

La relevancia del modelo es operativa: permite cartografiar grandes extensiones de terreno con una ventana de tesela de 1024 px que cubre 512 m × 512 m, cuatro veces más superficie que su modelo gemelo a 0,25 m/px. Eso reduce a la cuarta parte el número de teselas necesarias y multiplica por cuatro la velocidad de inferencia (0,37 s frente a 1,52 s por km² en una V100), lo que lo convierte en la opción rápida del proyecto para regiones extensas.

El modelo tiene 80,9 millones de parámetros, se distribuye en float32 (324 MB) bajo licencia Apache-2.0 y se ofrece con umbral de decisión, polaridad de salida y parámetros de post-procesado definidos en su `metadata.json`. Su compromiso es claro: rinde casi igual que la variante de 0,25 m/px en IoU agrupado y en huertos grandes, pero pierde precisión en parcelas pequeñas (68,8 % de detección en parcelas menores de 0,5 ha frente al 74,7 % del gemelo).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SAM 2.1 (Segment Anything Model 2.1) con codificador de imágenes Hiera-B+, ajustado para segmentación binaria de imágenes aéreas |
| Parametros totales | 80,9 millones (state dict bajo la clave `model`) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión); entrada de 1024 × 1024 px por tesela |
| Tipos de cuantizacion | no disponible; pesos publicados en float32 |
| Idiomas soportados | no disponible (modelo de visión, sin componente lingüístico) |
| Licencia | Apache-2.0 (pesos y código); el modelo base SAM 2.1 hiera-b+ es también Apache-2.0 de Meta |
| Formato de pesos | PyTorch `.pt` (`sam2.1_hiera_b+_streuobst.pt`, 324 MB, float32); no se publican GGUF ni safetensors |
| Resolución de entrada | 0,5 m/px, teselas de 1024 px (512 m × 512 m de terreno) |
| Tarea | Segmentación de imágenes (image-segmentation), salida binaria con huerto como clase positiva |
| Tamaño del repositorio | 0,6 GB |

## Arquitectura y entrenamiento

El modelo parte de SAM 2.1 hiera-b+, la variante base del Segment Anything Model 2.1 de Meta, que combina un codificador de imágenes jerárquico Hiera con un decodificador de máscaras basado en prompts. En este ajuste fino se entrena el codificador de imágenes sobre teselas aéreas para producir una máscara binaria de huerto, manteniendo la arquitectura y el flujo de inferencia del modelo original. Los pesos publicados son el checkpoint final (`checkpoint_32.pt`) del run `sam2_logs/retrain_2025/E4r05s456`, solo pesos, sin estado del optimizador.

El entrenamiento usa imágenes de vuelos de 2017 y 2025 (resolución original de 0,20 m, remuestreadas bilinealmente a 0,5 m) y 6.545 teselas por vuelo, de las cuales 2.530 contienen huerto. El proceso completo son 27.968 pasos de optimizador, unas 4,5 horas con validación periódica, y se libera la semilla 456, la mejor de tres evaluadas sobre la región de calibración. La partición de datos es `data/splits/benchmark_v2/0.5` y el código corresponde al commit 6347fc2. El post-procesado se define en unidades métricas (eliminación de componentes y huecos menores de 20 m², cierre morfológico de 3,5 m, eliminación de polígonos menores de 25 m² y simplificación de contornos a 1 m), con 80 px de radio equivalente para este modelo.

## Capacidades

- Segmentación binaria de imágenes aéreas para identificar superficies de huerto tradicional (Streuobstwiese) con máscara de salida.
- Detección de parcelas de huerto de distintos tamaños: 100 % de acierto en parcelas mayores de 2 ha, 94,1 % entre 0,5 y 2 ha y 68,8 % por debajo de 0,5 ha en la región de calibración.
- Procesamiento por teselas de 1024 px con cobertura de 512 m × 512 m, apto para barridos de regiones extensas.
- Integración con el plugin de QGIS del proyecto qgis-segment, con teselado automático a la resolución del modelo y post-procesado en metros.
- Uso mediante servicio de inferencia y línea de comandos (`python -m streuobst.processing.tiling --resolution 0.5`).
- Carga programática mediante `streuobst.inference.model_specs.load_model("sam2.1-50cm")`.
- No dispone de tool calling, capacidades de agente, razonamiento multi-paso, generación de texto, código, matemáticas, visión general, audio ni multilingüismo; es exclusivamente un modelo de segmentación de imágenes.

## Casos de uso

- Cartografía regional de huertos tradicionales: el modelo permite procesar regiones extensas a 0,37 s por km² en una V100, de modo que un área de 1.000 km² se cubre en unos seis minutos de cómputo, adecuado para inventarios a escala de comarca o estado federado.
- Planificación y seguimiento ambiental: la detección de Streuobstwiesen sirve para monitorizar la evolución de estos hábitats entre vuelos (2017, 2022, 2025) y evaluar políticas de conservación agraria.
- Integración en flujos QGIS: mediante el plugin qgis-segment, un técnico puede lanzar la detección sobre la extensión visible, con teselado y post-procesado automáticos, sin escribir código.
- Análisis de subvenciones agrarias: identificación de parcelas con huerto para verificar declaraciones o priorizar inspecciones, apoyándose en la alta detección de parcelas grandes (100 % por encima de 2 ha).
- Generación de capas base para otros modelos: las máscaras producidas pueden alimentar clasificadores posteriores de cultivos, estudios de conectividad ecológica o modelos de biodiversidad.
- Procesamiento masivo por lotes: la línea de comandos permite teselar a 0,5 m/px y ejecutar la inferencia sobre directorios completos de ortofotos, con post-procesado en unidades métricas configurable por modelo.
- Detección rápida en vuelos de alta resolución: al aceptar imágenes de 0,20 m remuestreadas a 0,5 m, sirve como primera pasada de cribado para localizar zonas candidatas antes de aplicar el modelo de 0,25 m/px en las parcelas pequeñas.

## Benchmarks y rendimiento

Resultados sobre la región de calibración (113 km², nunca usada en entrenamiento), ruta de producción, vuelo de 2025:

| Modelo | IoU | Precision | Recall | Parcelas < 0,5 ha | 0,5–2 ha | > 2 ha |
|---|---|---|---|---|---|---|
| streuobst-sam2.1-50cm | 0,595 | 0,703 | 0,795 | 68,8 % (524/762) | 94,1 % (96/102) | 100 % (31/31) |
| Release anterior (solo vuelo 2017) | 0,555 | 0,794 | 0,649 | 55,1 % (420/762) | 85,3 % (87/102) | 93,5 % (29/31) |
| streuobst-sam2.1-25cm | 0,601 | 0,686 | 0,830 | 74,7 % (569/762) | 98,0 % (100/102) | 100 % (31/31) |

Resultados sobre la región de test reservada (113 km², evaluada una sola vez tras fijar el modelo), puntuación de investigación:

| Modelo | 2025 | Servicio de mapas | 2022 | 2017 |
|---|---|---|---|---|
| streuobst-sam2.1-50cm | 0,580 | 0,582 | 0,588 | 0,617 |
| Release anterior | 0,522 | 0,519 | 0,575 | 0,613 |
| streuobst-sam2.1-25cm | 0,582 | 0,581 | 0,593 | 0,616 |

En el test reservado de 2025, la precisión es 0,736 y el recall 0,732, frente a 0,767 y 0,620 del release anterior. La puntuación de investigación con tres semillas es 0,599 (desviación estándar 0,003) en 2025 y 0,654 en 2017. A través del servicio de mapas en vivo: 0,593 frente a 0,551 del release anterior. El rendimiento de inferencia es de 0,37 s por km² en una V100, frente a 1,52 s por km² del modelo de 0,25 m/px.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos en float32 ocupan 324 MB; con activaciones y buffers de tesela de 1024 px, el consumo es moderado y cabe holgadamente en GPUs de consumo con 8 GB o más.
- GPU recomendadas: V100 (medida de referencia del proyecto), A100 y H100 para procesamiento masivo; RTX 4090, RTX 3090 y RTX 4080 para uso individual. Una GPU consumer de gama media con 8–12 GB es suficiente para inferencia.
- Cabe en GPU consumer: sí, con cualquier tarjeta de 8 GB o más; también es viable en CPU para volúmenes pequeños, aunque el proyecto reporta cifras de rendimiento solo en V100.
- Opciones de despliegue: librería `sam2` de Meta, servicio de inferencia del proyecto qgis-segment, plugin de QGIS y línea de comandos del propio proyecto (`streuobst.processing.tiling`). No se documentan despliegues con vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje.
- Latencia y throughput: 0,37 s por km² en V100 (unos 2,7 km²/s), con teselas de 512 m × 512 m; el rendimiento escala linealmente con el número de GPUs.

## Comparativa con modelos similares

| Modelo | Parámetros | Resolución de entrada | IoU (calibración, 2025) | Detección < 0,5 ha | Velocidad | Licencia |
|---|---|---|---|---|---|---|
| streuobst-sam2.1-50cm | 80,9 M | 0,5 m/px (512 m × 512 m por tesela) | 0,595 | 68,8 % | 0,37 s/km² | Apache-2.0 |
| streuobst-sam2.1-25cm | 80,9 M (misma base) | 0,25 m/px (256 m × 256 m por tesela) | 0,601 | 74,7 % | 1,52 s/km² | Apache-2.0 |
| Release anterior (solo vuelo 2017) | no disponible | no disponible | 0,555 | 55,1 % | no disponible | Apache-2.0 |
| SAM 2.1 hiera-b+ (Meta, sin ajuste) | 80,9 M | resolución nativa variable | no disponible para esta tarea | no disponible | no disponible | Apache-2.0 |

La comparación directa con el gemelo de 0,25 m/px muestra que el modelo de 0,5 m/px pierde 0,006 puntos de IoU en calibración y 0,002 en el test de 2025, pero gana en velocidad por un factor de cuatro y detecta mejor las parcelas grandes a costa de las pequeñas. No se dispone de comparación con otros modelos de segmentación de huertos de terceros.

## Limitaciones y advertencias

- Menor detección de parcelas pequeñas: 68,8 % en parcelas menores de 0,5 ha frente al 74,7 % del modelo de 0,25 m/px; para esos casos el autor recomienda usar `sam2.1-25cm`.
- Contornos más amplios y expansión hacia bordes boscosos, según advierte la model card; esto puede inflar ligeramente las máscaras en zonas limítrofes.
- Entrenado con imágenes de vuelos de 2017 y 2025 de una región concreta (Neckar-Alb, Baden-Württemberg); el rendimiento puede degradarse en otras regiones, tipos de ortofoto o condiciones estacionales no representadas.
- Dependencia de la resolución: la entrada debe remuestrearse a 0,5 m/px; usar otra resolución sin el teselado adecuado altera los resultados.
- El post-procesado por defecto está calibrado para este modelo (80 px de radio equivalente); cambiarlo sin reevaluar puede reducir la calidad de las máscaras.
- Licencia Apache-2.0 permite uso comercial, pero deben conservarse `LICENSE` y `NOTICE` en cada copia de los pesos; el `NOTICE` incluye créditos a Meta (modelo base), LGL Baden-Württemberg (imágenes, dl-de/by-2-0) y Regionalverband Neckar-Alb (etiquetas de referencia).
- Los pesos no contienen imágenes ni polígonos de etiquetas, pero el uso de los datos originales está sujeto a sus propias licencias.
- No es un modelo generativo: no produce texto, código ni razonamiento; cualquier uso fuera de segmentación de imágenes aéreas de huertos no está soportado.
- El repositorio del código (qgis-segment) aún no era público en el momento de la publicación; las rutas `config/...` y `models/...` de la model card remiten a él.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/aai-institute/streuobst-sam2.1-50cm
- Modelo gemelo de 0,25 m/px: https://huggingface.co/aai-institute/streuobst-sam2.1-25cm
- Modelo base SAM 2.1 hiera-b+ de Meta: https://huggingface.co/facebook/sam2.1-hiera-base-plus
- Repositorio SAM 2 de Meta: https://github.com/facebookresearch/sam2
- appliedAI Institute for Europe: https://www.appliedai.de
- Fuente de imágenes LGL Baden-Württemberg: https://www.lgl-bw.de
- Licencia de datos dl-de/by-2-0: https://www.govdata.de/dl-de/by-2-0
