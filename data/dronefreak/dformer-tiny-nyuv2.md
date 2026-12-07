# dronefreak/dformer-tiny-nyuv2

## Resumen

DFormer-Tiny es un modelo de segmentación semántica RGB-D (imagen en color más mapa de profundidad) desarrollado por el grupo VCIP de la Universidad de Nankai (Bowen Yin, Xuying Zhang, Zhong-Yu Li, Li Liu, Ming-Ming Cheng y Qibin Hou) y presentado en el artículo "DFormer: Rethinking RGBD Representation Learning for Semantic Segmentation" (ICLR 2024). El repositorio `dronefreak/dformer-tiny-nyuv2` es un espejo no oficial que redistribuye los pesos originales del checkpoint DFormer-Tiny entrenado sobre el dataset NYUv2 de interiores, sin modificarlos, y añade una copia en formato `safetensors` junto con un `config.json` descriptivo.

El modelo resuelve la tarea de segmentación semántica densa en escenas de interior, asignando una clase (suelo, pared, mesa, silla, etc.) a cada píxel a partir de una imagen RGB y su profundidad asociada. Con solo 6.008.760 parámetros, es una variante "tiny" pensada para entornos con recursos limitados, y según los autores alcanza un mIoU de 51,8 en NYUv2 a escala única.

Su relevancia actual radica en que demuestra que un modelo de menos de 10 millones de parámetros puede obtener resultados razonables en segmentación RGB-D de interiores, lo que lo hace atractivo para robótica móvil, realidad aumentada o domótica embebida. No es un modelo de lenguaje: no genera texto ni procesa instrucciones, sino que produce mapas de segmentación por píxel. El contexto de "ventana" de tokens no aplica aquí.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DFormer (transformer RGB-D con encoder preentrenado en ImageNet-1K con profundidad y decoder ligero) |
| Parametros totales | 6.008.760 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de lenguaje) |
| Tipos de cuantizacion | no disponible (pesos en FP32; no se documentan variantes cuantizadas) |
| Idiomas soportados | no aplica (modelo de visión; sin capacidades lingüísticas) |
| Licencia | MIT |
| Formato de pesos | `.pth` (checkpoint original), `model.safetensors` (pesos bit-exactos), `.pth.tar` (encoder preentrenado) |

## Arquitectura y entrenamiento

DFormer es un transformer específicamente diseñado para RGB-D. La innovación principal del artículo es el uso de un encoder preentrenado en ImageNet-1K que incorpora información de profundidad desde la fase de preentrenamiento, en lugar de fusionar RGB y profundidad solo en etapas tardías. El modelo completo combina ese encoder con un decoder ligero que produce la segmentación densa. La variante Tiny es la de menor capacidad de la familia.

El checkpoint de este repositorio se ha entrenado sobre NYUv2, un dataset de escenas de interior con anotaciones semánticas por píxel y mapas de profundidad. La model card no detalla el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de ajuste fino adicionales (RLHF, DPO u otras), por lo que esos datos deben considerarse no disponibles. El repositorio incluye además el encoder DFormer-Tiny preentrenado en `pretrained/DFormer_Tiny.pth.tar`, que según la model card almacena argumentos de entrenamiento y requiere cargarse con `weights_only=False`.

## Capacidades

- Segmentación semántica densa por píxel sobre imágenes RGB-D de escenas de interior (NYUv2: 40 clases).
- Fusión multimodal RGB + profundidad mediante encoder preentrenado con información de profundidad.
- Inferencia a escala única con un mIoU reportado de 51,8 sobre NYUv2.
- Modelo extremadamente compacto (6,0 M de parámetros), apto para despliegue en dispositivos con recursos limitados.
- Sin soporte de tool calling ni function calling (no es un modelo de lenguaje).
- Sin capacidades de agente ni razonamiento multi-paso.
- Sin capacidades multilingües (no procesa texto).
- Sin modo "thinking", visión generativa, audio ni otras capacidades especiales más allá de la segmentación.

## Casos de uso

- Robótica móvil de interior: el modelo recibe el par RGB + profundidad de una cámara (por ejemplo, RealSense) y produce un mapa semántico que permite a un robot identificar suelo transitable, obstáculos y mobiliario con solo 6 M de parámetros, lo que facilita su ejecución en la computadora embebida del robot.
- Realidad aumentada: superponer etiquetas o efectos sobre superficies y objetos de una habitación en tiempo real, aprovechando que el modelo es lo bastante pequeño para ejecutarse en un dispositivo móvil con GPU integrada.
- Domótica y asistentes de hogar: interpretar la escena de una habitación para que un asistente responda preguntas del tipo "¿dónde está la mesa?" o active rutinas según la presencia de objetos, usando la segmentación como entrada a un sistema de reglas.
- Mapeo semántico en SLAM: integrar las predicciones por fotograma en un mapa 3D semántico de un edificio, ya que el modelo procesa RGB-D de forma compatible con pipelines de odometría visual.
- Análisis de accesibilidad: detectar obstáculos, escalones o zonas no transitables en imágenes de interior para aplicaciones de navegación asistida.
- Preetiquetado y aumento de datos: usar el modelo como anotador automático de imágenes de interior para acelerar la creación de datasets de segmentación, dado su bajo coste computacional.
- Investigación y docencia: servir de referencia compacta para experimentos de segmentación RGB-D y para comparar arquitecturas con presupuestos de parámetros reducidos.

## Benchmarks y rendimiento

| Benchmark | Metrica | DFormer-Tiny (NYUv2) |
|---|---|---|
| NYUv2 | mIoU (single-scale) | 51,8 |

El único dato de rendimiento publicado en la información disponible es el mIoU de 51,8 reportado por los autores para esta variante sobre NYUv2 a escala única. No se han publicado en la información disponible resultados de otros benchmarks ni comparaciones numéricas con modelos alternativos.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP32 para los pesos (6 M de parámetros, ~24 MB) más las activaciones; en la práctica cabe holgadamente en cualquier GPU con 2 GB o más.
- GPU recomendadas: cualquier GPU moderna sirve; para tiempo real se sugiere RTX 3060/4060 o superiores, así como A100/H100 si se procesan lotes grandes.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer con al menos 2 GB de VRAM; también es viable en CPU para inferencia no interactiva.
- Opciones de despliegue: el código oficial de VCIP-RGBD/DFormer (PyTorch) es la vía documentada; no se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Tarea | Contexto/entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DFormer-Tiny (este) | 6,0 M | Segmentación RGB-D | Imagen RGB + profundidad | MIT | Hugging Face (espejo) + repo oficial |
| DFormer (variantes mayores) | no disponible | Segmentación RGB-D | Imagen RGB + profundidad | MIT | Repo oficial VCIP-RGBD/DFormer |
| Otros modelos de segmentación RGB-D | no disponible | Segmentación RGB-D | Imagen RGB + profundidad | no disponible | no disponible |

La información disponible solo permite comparar con las demás variantes de la familia DFormer, cuyos recuentos de parámetros y resultados no se detallan en la model card. No se dispone de datos suficientes para una comparación numérica con alternativas de otros autores.

## Limitaciones y advertencias

- Es un espejo no oficial: los pesos son idénticos a los originales, pero el mantenimiento y el soporte dependen de un tercero; para producción conviene partir del repositorio oficial.
- El mIoU de 51,8 es moderado; en escenas complejas o con clases poco representadas la precisión por clase puede ser baja.
- Entrenado exclusivamente en NYUv2 (interiores); el rendimiento en exteriores u otros dominios no está garantizado y requeriría ajuste fino.
- No es un modelo de lenguaje: no procesa texto, no responde preguntas y no admite instrucciones en lenguaje natural.
- Riesgo de alucinación en el sentido de predicciones erróneas de clase en píxeles ambiguos u ocluidos; no debe usarse como única fuente en aplicaciones críticas de seguridad.
- Sesgos potenciales derivados de la distribución del dataset NYUv2 (tipologías de habitación, iluminación y mobiliario limitadas).
- Licencia MIT, que permite uso comercial, pero se recomienda citar el trabajo original y conservar los avisos de atribución.
- El encoder preentrenado se distribuye como `.pth.tar` con argumentos de entrenamiento; cargarlo requiere `weights_only=False`, lo que implica riesgos de seguridad si el archivo no es de confianza.

## Enlaces

- Repositorio del modelo: https://huggingface.co/dronefreak/dformer-tiny-nyuv2
- Paper (arXiv): https://arxiv.org/abs/2309.09668
- Código oficial: https://github.com/VCIP-RGBD/DFormer
- Dataset mirror en Hugging Face: https://huggingface.co/datasets/dronefreak/NYUv2
