# fastforks/pointdit

## Resumen

PointDiT es un modelo de estimación de profundidad monocular que aborda la geometría de la escena como un problema de generación. Desarrollado por Xu et al. en Google (2026), emplea un diffusion transformer en espacio de píxeles que denoisa un mapa de puntos en tres pasos de Euler, condicionado por características congeladas de DINOv3 extraídas de la imagen de entrada. El resultado es un mapa de puntos afín-invariante del que se deriva la profundidad.

La relevancia de este modelo radica en su enfoque generativo frente a los métodos discriminativos habituales de estimación de profundidad. Al formular la geometría como generación, PointDiT produce mapas de puntos densos y coherentes, y el uso de un encoder visual congelado (DINOv3) reduce el coste de entrenamiento y aprovecha representaciones visuales de alta calidad.

Esta ficha corresponde al repositorio `fastforks/pointdit`, que es únicamente una model card: no aloja pesos. La librería `fastforks` descarga los pesos de los autores (DINOv3 de Meta y PointDiT de `haofeixu`) y los verifica mediante SHA-256. El modelo se distribuye en dos variantes (base y large), ambas con resolución de trabajo de 512 píxeles y salida de profundidad relativa (afín-invariante).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion transformer en espacio de píxeles (3 pasos de Euler) condicionado por DINOv3 congelado |
| Parametros totales | No disponible (dos variantes: ViT-B/16 y ViT-L/16 como encoder) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de visión; entrada de cualquier H x W >= 1, redimensionada o con padding interno) |
| Tipos de cuantizacion | fp16 probado; fp32 en el original; no se documentan otras cuantizaciones |
| Idiomas soportados | No disponible (modelo de visión, no lingüístico) |
| Licencia | Código y pesos PointDiT: Apache-2.0; encoder DINOv3: DINOv3 License (atribución y condiciones, gated en Hugging Face) |
| Formato de pesos | `.pth` (PointDiT) y `.safetensors` (DINOv3) |

## Arquitectura y entrenamiento

PointDiT formula la geometría monocular como un proceso de generación: un diffusion transformer en espacio de píxeles parte de ruido y denoisa un mapa de puntos en solo tres pasos de Euler. La condición del proceso proviene de las características de un encoder DINOv3 congelado (ViT-B/16 o ViT-L/16, preentrenado en LVD-1689M), de modo que el modelo no aprende representaciones visuales desde cero sino que las hereda del encoder.

El entrenamiento utiliza una mezcla de datasets sintéticos y reales de mapas de puntos ("mixdata"), según el paper de PointDiT. La salida es un mapa de puntos afín-invariante y su profundidad asociada; el campo `kind` del resultado indica la semántica de los valores (`affine_invariant` o `affine_invariant_log` para profundidad relativa). La innovación destacable es el uso de muy pocos pasos de difusión (tres) para una tarea geométrica densa, lo que mantiene la latencia contenida frente a pipelines de difusión convencionales.

## Capacidades

- Estimación de profundidad monocular a partir de una única imagen RGB.
- Generación de mapas de puntos densos afín-invariantes (salida `points`) y su profundidad derivada (salida `depth`).
- Profundidad relativa: los valores son afín-invariantes (escala y desplazamiento desconocidos), no métricos en metros.
- Entrada de cualquier resolución H x W >= 1, con redimensionado o padding interno.
- Dos backends de ejecución: `portable` y `kernels` (kernels CUDA optimizados).
- Compatibilidad con `torch.compile` y TensorRT (fp16) según la model card.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües (es un modelo puramente visual).

## Casos de uso

- Reconstrucción 3D a partir de imágenes: el mapa de puntos afín-invariante sirve como base para pipelines de fotogrametría o reconstrucción densa, ya que proporciona geometría coherente por píxel.
- Realidad aumentada: inserción de objetos virtuales con oclusión correcta usando el mapa de profundidad relativa para ordenar capas de la escena.
- Segmentación asistida por profundidad: usar la profundidad como canal adicional en modelos de segmentación para separar primer plano y fondo.
- Generación de efectos de desenfoque (bokeh) sintético: la profundidad relativa permite aplicar desenfoque selectivo por distancia estimada.
- Preprocesado para navegación de robots o drones: estimación de profundidad a bordo con latencias de 20-60 ms en GPU consumer.
- Automoción y ADAS en prototipado: percepción de distancia relativa en imágenes de cámara para tareas de detección de obstáculos, con la advertencia de que no es profundidad métrica.
- Investigación en visión generativa: base para experimentar con difusión de pocos pasos aplicada a tareas geométricas densas.

## Benchmarks y rendimiento

La model card proporciona datos de velocidad y memoria, no de precisión (no hay métricas como RMSE o δ en la información disponible).

Rendimiento en profundidad sintética (994x1482):

| Modelo | Tiempo portable (ms) | Tiempo kernels (ms) | Aceleración kernels vs portable | Memoria pico portable (MiB) | Memoria pico kernels (MiB) |
|---|---|---|---|---|---|
| `pointdit-b-512` | 31,1 | 20,5 | 1,5x | 446 / 504 | 462 / 630 |
| `pointdit-l-512` | 94,6 | 61,3 | 1,5x | 1297 / 1430 | 1310 / 1676 |

Rendimiento en Middlebury 2014 half (994x1482):

| Modelo | Tiempo original fp32 (ms) | Tiempo portable (ms) | Memoria pico original (MiB) |
|---|---|---|---|
| `pointdit-b-512` | 105 | 48,7 | 1214 / 1246 |
| `pointdit-l-512` | 335 | 112 | 3953 / 4010 |

Carga y primera llamada:

| Modelo | Carga original (s) | Carga portable (s) | Carga kernels (s) | Primera llamada original (s) | Primera llamada portable (s) |
|---|---|---|---|---|---|
| `pointdit-b-512` | 2,57 | 1,67 | 1,74 | 0,11 | 0,18 |
| `pointdit-l-512` | 9,47 | 3,96 | 3,91 | 0,12 | 0,25 |

No se han publicado resultados de benchmarks de precisión (MMLU, HumanEval, GSM8K u otros) en la información disponible, por tratarse de un modelo de visión.

## Requisitos de hardware

- VRAM estimada: `pointdit-b-512` con 0,8 GiB pico asignado (1,0 reservado) a 3000x4000 en fp16; `pointdit-l-512` con 1,6 GiB pico asignado (2,2 reservado) a la misma resolución.
- GPU probada en la model card: RTX 5060 Ti de 16 GB (backend portable, fp16).
- Cabe holgadamente en GPU consumer: cualquier GPU con 4 GB o más de VRAM es suficiente para ambas variantes a resoluciones habituales.
- Opciones de despliegue: librería `fastforks` (backends `portable` y `kernels`), con soporte de `torch.compile` y TensorRT (fp16).
- Latencia: 20-31 ms para la variante base y 61-95 ms para la large a 994x1482 en GPU consumer; la variante original fp32 tarda 105 ms (base) y 335 ms (large) en Middlebury.
- Throughput: no disponible de forma explícita; puede inferirse de las latencias anteriores.

## Comparativa con modelos similares

| Modelo | Tipo | Salida | Licencia | Contexto/entrada | Rendimiento |
|---|---|---|---|---|---|
| PointDiT (este) | Diffusion transformer + DINOv3 | Puntos y profundidad afín-invariante | Apache-2.0 + DINOv3 License | Cualquier H x W >= 1 | 20-95 ms a 994x1482 |
| Depth Anything V2 (da3mono-large) | Modelo discriminativo | Profundidad relativa | No disponible en la información | Resolución variable | No disponible |
| Metric3D (metric3d-vit-large) | Modelo métrico con intrínsecos | Profundidad métrica (metros) | No disponible en la información | Requiere K | No disponible |
| UniDepth v2 (unidepth-vitl14) | Modelo métrico auto-calibrado | Profundidad métrica | No disponible en la información | Estima la cámara | No disponible |

La model card menciona estos modelos como alternativas del ecosistema `fastforks`, pero no proporciona sus parámetros ni métricas de precisión comparables.

## Limitaciones y advertencias

- La salida es profundidad relativa (afín-invariante), no métrica: los valores no están en metros y no deben usarse para medición de distancias absolutas.
- El repositorio no contiene pesos: es solo una model card; la descarga y verificación de pesos depende de enlaces externos.
- El encoder DINOv3 está bajo la DINOv3 License de Meta (atribución y condiciones, gated en Hugging Face), lo que puede condicionar el uso comercial aunque el código PointDiT sea Apache-2.0.
- Modelo de tier experimental según la propia model card; no hay benchmarks de precisión publicados en la información disponible.
- Riesgo de artefactos en regiones con geometría ambigua o texturas repetitivas, inherente a los métodos de profundidad monocular.
- No soporta entrada de vídeo ni múltiples vistas de forma nativa; procesa una imagen por llamada.
- No hay información sobre sesgos demográficos o de escena; al ser un modelo visual, puede heredar sesgos de los datasets de entrenamiento (no detallados).
- El uso en producción requiere validar la semántica de la salida (`kind`) y, si se necesita escala métrica, un paso de calibración externo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/fastforks/pointdit
- Pesos PointDiT del autor: https://huggingface.co/haofeixu/pointdit
- Encoder DINOv3 ViT-B/16: https://huggingface.co/facebook/dinov3-vitb16-pretrain-lvd1689m
- Encoder DINOv3 ViT-L/16: https://huggingface.co/facebook/dinov3-vitl16-pretrain-lvd1689m
- Código original de PointDiT (Google Research): https://github.com/google-research/pointdit
- Licencia de PointDiT: https://github.com/google-research/pointdit/blob/11f53a30aeb4d34d49d2beda655ee6f19b2ad7f8/LICENSE
- Código de la librería fastforks: https://github.com/kleinicke/fastforks
- Kernels para el backend `kernels`: https://huggingface.co/fastforks/kernels
