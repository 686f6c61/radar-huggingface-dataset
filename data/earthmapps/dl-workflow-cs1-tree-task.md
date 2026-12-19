# earthmapps/dl-workflow-cs1-tree-task

## Resumen

Tree-Task es un conjunto de detectores de objetos D-FINE-S ajustados para detectar plantas lenosas individuales en ortomosaicos capturados con drones (UAV) en un paisaje de tierras secas del norte de Senegal. Lo desarrolla earthmapps y forma parte del caso de estudio de árboles del preprint *From Application to Evidence: A Decision Workflow for Deep Learning in Remote Sensing*.

El repositorio incluye tres variantes de entrada: RGB, multiespectral de cuatro bandas (verde, rojo, red edge y near infrared) y una variante combinada `rgb_ms` que procesa ambos sensores con un backbone independiente por sensor y fusiona sus características mediante atención deformable. Los modelos se entrenaron con validación cruzada leave-one-area-out sobre cuatro áreas (AOI7, AOI8, AOI9 y AOI10), con tres semillas por pliegue, lo que da 36 checkpoints en total.

Su relevancia radica en que publica métricas de precisión media y F1 por área retenida, junto con umbrales de confianza calibrados en validación, lo que permite evaluar de forma reproducible el rendimiento de un detector específico de teledetección frente a alternativas con backbone congelado como DINOv3.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | D-FINE-S (detector de objetos); en `rgb_ms`, un backbone por sensor con fusión por atención deformable |
| Parametros totales | 11,7 M (`rgb`, `ms`); 14,9 M (`rgb_ms`) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrada por tesela de unos 5 m de terreno; 768 × 768 px en RGB, 544 × 544 px en AOI10) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de visión, sin componente lingüístico) |
| Licencia | cc-by-4.0 |
| Formato de pesos | safetensors (librería pytorch) |

## Arquitectura y entrenamiento

Los modelos son detectores D-FINE-S (Peng et al., 2025) inicializados desde el checkpoint `ustc-community/dfine-small-coco` (Apache 2.0) y ajustados sobre ortomosaicos de UAV. En la variante `rgb_ms`, cada sensor dispone de su propio backbone y las características se combinan en la misma posición de terreno mediante atención deformable. La entrada son teselas de aproximadamente 5 m de terreno a resolución nativa, sin reescalado, con un 50 % de solapamiento en inferencia; las detecciones se fusionan en un mapa único por área.

El entrenamiento emplea AdamW con weight decay 0,0001, learning rate de 0,0002 para la cabeza y 0,0001 para el backbone, batch de 32 teselas, aumento de datos con volteos aleatorios y rotaciones de 90°, hasta 200 épocas con parada temprana tras 10 validaciones sin mejora. Cada época incluye todas las teselas de entrenamiento con al menos un árbol y un número igual de teselas sin árboles. No se realizó búsqueda de hiperparámetros: se usaron los ajustes publicados de D-FINE-S. Los datos provienen del dataset `earthmapps/dl-workflow-cs1-tree-data`, con 3.366 registros de campo (2.546 árboles de referencia y 820 zonas de ignorar) sobre cuatro áreas voladas en abril de 2026 con un DJI Mavic 3 Multispectral.

## Capacidades

- Detección de objetos de una sola clase (árbol) con cajas y puntuación de confianza.
- Procesamiento de imágenes RGB, multiespectrales de cuatro bandas y combinación de ambos sensores.
- Inferencia sobre teselas con solapamiento del 50 % y fusión de detecciones en un mapa por área.
- Umbral de confianza por ejecución calibrado sobre el mapa de validación (registrado en `metrics.json`).
- Validación cruzada leave-one-area-out con tres semillas por pliegue (12 checkpoints por entrada, 36 en total).
- No dispone de tool calling, capacidades de agente, razonamiento multi-paso ni soporte multilingüe.

## Casos de uso

- Inventario forestal en tierras secas: el modelo detecta plantas lenosas individuales en ortomosaicos de UAV, permitiendo contar y localizar árboles en áreas de estudio con precisión media entre 0,735 y 0,920 según área e entrada.
- Seguimiento multitemporal de vegetación: al procesar vuelos repetidos de la misma zona con la misma configuración de entrada, se pueden comparar mapas de detección entre campañas para estimar cambios en la cobertura arbórea.
- Evaluación comparativa de sensores: las tres variantes (`rgb`, `ms`, `rgb_ms`) permiten cuantificar la ganancia de añadir bandas multiespectrales o de fusionar sensores; en los resultados publicados, `rgb_ms` obtiene la mejor precisión media agregada (0,848).
- Línea base para investigación en teledetección: sirve como referencia task-specific frente a modelos de fundación con backbone congelado como DINOv3 (`earthmapps/dl-workflow-cs1-tree-fm`).
- Apoyo a la gestión de recursos naturales: los mapas de detección con umbral calibrado pueden alimentar informes de densidad arbórea en paisajes semiáridos, siempre que se verifiquen los recuentos en cada nueva área.
- Integración en pipelines de procesamiento de ortomosaicos: el código del repositorio prepara las teselas con el orden de bandas, tamaño y normalización exactos del entrenamiento, lo que facilita su uso en flujos automatizados de análisis de vuelos.

## Benchmarks y rendimiento

Resultados por árbol sobre el mapa fusionado del área retenida, media ± desviación estándar sobre tres semillas (de `metrics.json`):

| Entrada | Área retenida | Average precision | F1-score |
|---|---|---|---|
| rgb | AOI7 | 0,899 ± 0,008 | 0,848 ± 0,009 |
| rgb | AOI8 | 0,841 ± 0,007 | 0,809 ± 0,003 |
| rgb | AOI9 | 0,735 ± 0,011 | 0,714 ± 0,010 |
| rgb | AOI10 | 0,812 ± 0,011 | 0,716 ± 0,030 |
| rgb | todas | 0,822 | 0,772 |
| ms | AOI7 | 0,920 ± 0,006 | 0,833 ± 0,005 |
| ms | AOI8 | 0,885 ± 0,005 | 0,832 ± 0,004 |
| ms | AOI9 | 0,777 ± 0,007 | 0,718 ± 0,012 |
| ms | AOI10 | 0,774 ± 0,009 | 0,718 ± 0,031 |
| ms | todas | 0,839 | 0,775 |
| rgb_ms | AOI7 | 0,912 ± 0,007 | 0,841 ± 0,011 |
| rgb_ms | AOI8 | 0,866 ± 0,006 | 0,817 ± 0,014 |
| rgb_ms | AOI9 | 0,796 ± 0,005 | 0,756 ± 0,004 |
| rgb_ms | AOI10 | 0,818 ± 0,012 | 0,735 ± 0,006 |
| rgb_ms | todas | 0,848 | 0,787 |

El F1-score se calcula con el umbral de confianza seleccionado sobre el mapa de validación de cada ejecución.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; con 11,7 M y 14,9 M de parámetros, el modelo es muy ligero y cabe con holgura en GPUs de consumo.
- GPU recomendadas: no se especifican en la documentación; por tamaño, cualquier GPU consumer moderna (RTX 3060 o superior) debería ser suficiente.
- Cabe en GPU consumer: sí, previsiblemente en cualquier GPU con varios GB de VRAM.
- Opciones de despliegue: el repositorio de GitHub (`cs1_multispectral_drone/`) proporciona el código de carga y preprocesado con PyTorch y safetensors; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tree-Task (este) | 11,7 M (`rgb`, `ms`); 14,9 M (`rgb_ms`) | Teselas de ~5 m; 768 × 768 px RGB | AP 0,822–0,848 agregada | cc-by-4.0 | Hugging Face + GitHub |
| earthmapps/dl-workflow-cs1-tree-fm | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| D-FINE-S COCO (checkpoint base) | no disponible en la información | no disponible | no disponible | Apache 2.0 | `ustc-community/dfine-small-coco` |

La comparación detallada con el modelo de backbone DINOv3 congelado se remite al preprint del autor, cuyos enlaces no están disponibles en la información proporcionada.

## Limitaciones y advertencias

- Entrenados y evaluados en cuatro áreas de un único paisaje, en una sola estación (abril de 2026, estación seca) y con un único dron (DJI Mavic 3 Multispectral); no se han probado en otros paisajes, estaciones o sensores.
- La referencia son las plantas lenosas visibles en al menos una imagen para los anotadores, no todas las plantas del área.
- Con el umbral seleccionado en validación, los mapas contuvieron demasiados pocos árboles en tres de las cuatro áreas retenidas (hasta el 63–66 % de los árboles de referencia en AOI10); es necesario comprobar los recuentos en cada nueva área.
- Las entradas deben prepararse exactamente como en entrenamiento: orden de bandas, tamaño de tesela y normalización; el código del repositorio realiza esta preparación.
- Licencia cc-by-4.0: permite uso comercial con atribución, pero conviene verificar los términos completos antes de desplegar.
- Riesgo de alucinación y sesgos: no disponible en la información proporcionada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/earthmapps/dl-workflow-cs1-tree-task
- Dataset: https://huggingface.co/datasets/earthmapps/dl-workflow-cs1-tree-data
- Modelo comparativo con backbone DINOv3: https://huggingface.co/earthmapps/dl-workflow-cs1-tree-fm
- Código: https://github.com/earthmapps-io/dl4rs-decision-workflow (carpeta `cs1_multispectral_drone/`)
- Checkpoint base: `ustc-community/dfine-small-coco` (referencia en `config.json`)
- Preprint: enlace no disponible (marcado como TODO en la model card)
