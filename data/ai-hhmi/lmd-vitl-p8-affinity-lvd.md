# ai-hhmi/lmd-vitl-p8-affinity-lvd

## Resumen

lmd-vitl-p8-affinity-lvd es un modelo de segmentación de imágenes volumetricas 3D especializado en microscopia electronica y de expansion, desarrollado por AI-HHMI. Su tarea concreta es predecir afinidades por voxel para la segmentacion de neuronas en volúmenes de conectomica a una resolucion isotropica de 8 nm. El modelo combina un encoder Vision Transformer 3D derivado de DINOv3 ViT-L con un decoder UNETR ligero, y se distribuye como checkpoint de un entrenamiento supervisado de 100.000 pasos sobre 41 volúmenes anotados.

La relevancia del modelo radica en su enfoque de transferencia: parte de un encoder preentrenado con DINOv3 (LVD-1689M) y posteriormente adaptado con SimMIM al dominio de microscopia (LMD), lo que permite aprovechar representaciones visuales genericas en un dominio cientifico con datos escasos y costosos de anotar. El resultado es un modelo de 304,8 millones de parametros totales (303 M del encoder mas 1,85 M del decoder) que genera mapas de afinidad de 6 canales listos para su uso en pipelines de segmentacion por watershed.

El modelo esta pensado para investigadores en neurociencia y conectomica que necesitan segmentar neuronas en grandes volúmenes de imagen. Su licencia DINOv3 impone restricciones de uso comercial, y su explotacion practica requiere el codigo de entrenamiento del repositorio mia-train, lo que lo convierte en una herramienta de investigacion mas que en un componente listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer 3D (encoder DINOv3 ViT-L) + decoder UNETR |
| Parametros totales | 304.815.008 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de imagen 3D; ventana de inferencia 256³ voxeles) |
| Tipos de cuantizacion | no disponible (pesos en fp32) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | dinov3-license (other) |
| Formato de pesos | safetensors (fp32, 1,22 GB) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura encoder-decoder. El encoder es un DINOv3 ViT-L adaptado a 3D con parches de 8³ voxeles, heredado de lmd-vitl-p8-simmim-lvd, que a su vez parte de DINOv3 ViT-L/16 (LVD-1689M) y se adapto al dominio de microscopia mediante SimMIM durante 100.000 pasos. El decoder es una cabeza UNETR de 1,85 M de parametros que lee los bloques 8, 16 y 24 del encoder (skip_layers [7, 15, 23], indexados desde 0) junto con la imagen cruda, y realiza tres upsamplings por factor 2 con 64, 32 y 16 canales en strides 4, 2 y 1.

El entrenamiento de la tarea de afinidades se hizo end-to-end durante 100.000 pasos sobre 41 volúmenes etiquetados, partiendo del encoder SimMIM. La salida son 6 canales de logits de afinidad, uno por cada offset definido en la configuracion: (1,0,0), (0,1,0), (0,0,1), (10,0,0), (0,10,0) y (0,0,10) en voxeles. Cada canal predice si un voxel y su vecino desplazado pertenecen al mismo objeto; el fondo no es afin a nada. Para evaluacion sobre volúmenes completos, el autor predice ventanas de 256³ con stride de 128 voxeles en autocast bf16, aplica sigmoid(0,2 * logit), promedia ventanas solapadas con pesos lineales desde los bordes al centro, ejecuta un mutex watershed y elimina segmentos menores de 20.000 voxeles.

## Capacidades

- Prediccion de afinidades por voxel (6 canales) para segmentacion de neuronas en imagenes 3D de microscopia electronica y de expansion.
- Segmentacion de instancias mediante post-proceso con mutex watershed sobre los mapas de afinidad generados.
- Procesamiento de volúmenes 3D completos mediante ventanas deslizantes de 256³ voxeles con solapamiento.
- Extraccion de caracteristicas intermedias del encoder (bloques 8, 16 y 24) reutilizables para otras cabezas de tarea.
- Inferencia en precision mixta bf16 sobre GPU, con autocast.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues: es un modelo puramente visual y 3D.

## Casos de uso

- Segmentacion de neuronas en conectomica: el modelo genera mapas de afinidad que, tras un mutex watershed, producen instancias neuronales en volúmenes de microscopia electronica a 8 nm, base para reconstruir el conectoma.
- Analisis de microscopia de expansion: al estar entrenado tambien en este dominio, permite segmentar muestras expandidas con la misma convencion de entrada (voxeles de 8 nm, intensidades en [0,1]).
- Preprocesado en pipelines de reconstruccion: los mapas de afinidad de 6 canales sirven como entrada a algoritmos de agrupamiento (watershed, connected components) para generar etiquetas de instancia.
- Extraccion de caracteristicas para tareas derivadas: el encoder puede inicializar otras cabezas (por ejemplo, clasificacion de organulos, como en lmd-vitl-p8-cellmap-lvd) reutilizando los pesos bajo el prefijo `encoder.`.
- Investigacion en neurociencia computacional: evaluacion comparativa de estrategias de inicializacion (DINOv3 frente a entrenamiento desde cero) sobre la misma tarea de afinidades.
- Procesamiento por lotes de volúmenes grandes: la estrategia de ventanas de 256³ con stride 128 y promedio ponderado permite cubrir volúmenes de varios gigavoxeles en GPU con memoria acotada.
- Generacion de datos de entrenamiento semi-automaticos: las segmentaciones resultantes pueden servir como pseudoetiquetas para refinar modelos o anotar nuevos volúmenes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos en fp32 ocupan 1,22 GB; con activaciones de una ventana de 256³ voxeles en bf16 se requiere una GPU con al menos 16-24 GB de VRAM para comodidad, aunque no se dispone de mediciones oficiales.
- GPU recomendadas: no disponibles de forma explicita; por tamano y tipo de carga, GPU de datacenter como A100 o H100 son adecuadas para procesar volúmenes completos, y GPU consumer de gama alta (RTX 4090, 24 GB) pueden manejar ventanas individuales.
- Cabe en GPU consumer: probablemente si, con ventanas de 128³ o 256³ y bf16, aunque el dato no esta confirmado por el autor.
- Opciones de despliegue: PyTorch 2.13 con el codigo de mia-train (commit 0fe3872) en el path; tambien es posible usar el trainer o `predict.py` de mia-train, que requiere `miao-io` y `connected-components-3d`. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Inicializacion | Entrenamiento | Parametros | Tarea | Licencia |
|---|---|---|---|---|---|
| lmd-vitl-p8-affinity-lvd | lmd-vitl-p8-simmim-lvd | afinidades, 100k pasos | 304,8 M | Afinidades de neurona | dinov3-license |
| lmd-vitl-p8-affinity-scratch | lmd-vitl-p8-simmim-scratch | afinidades, 75k pasos | no disponible | Afinidades de neurona | dinov3-license |
| lmd-vitl-p8-simmim-lvd | DINOv3 ViT-L/16, LVD-1689M | SimMIM, 100k pasos | 303 M (encoder) | Preentrenamiento auto-supervisado | dinov3-license |
| lmd-vitl-p8-cellmap-lvd | lmd-vitl-p8-simmim-lvd | clases de organulos CellMap, 15k pasos | no disponible | Segmentacion de organulos | dinov3-license |

## Limitaciones y advertencias

- Modelo especializado en un unico dominio (microscopia electronica y de expansion a 8 nm); no es un modelo de proposito general ni un modelo de lenguaje.
- La entrada debe cumplir estrictamente las convenciones: un canal, ejes (x, y, z), voxeles isotropicos de 8 nm, intensidades en [0,1] normalizadas por volumen y lados multiplos de 8. Datos fuera de estas condiciones requieren remuestreo y reescalado previos.
- El autor solo evaluo ventanas de 256³; el comportamiento a otros tamanos no esta validado.
- La licencia dinov3-license impone restricciones que deben revisarse antes de cualquier uso comercial; no es una licencia permisiva tipo Apache o MIT.
- El uso del modelo requiere clonar mia-train en un commit concreto y anadir `mia-train/src` al path, ya que sus paquetes de nivel superior (`models`, `layers`, `utils`, `distributed`, `data`) colisionan con paquetes de terceros como Dask.
- Riesgo de errores en regiones con baja relacion senal-ruido o morfologias atipicas; el post-proceso elimina segmentos menores de 20.000 voxeles, lo que puede descartar estructuras pequenas.
- No se han publicado metricas de rendimiento en la informacion disponible, por lo que no es posible cuantificar su calidad frente a alternativas.
- No dispone de soporte multilingue, tool calling ni razonamiento, por lo que no debe emplearse en tareas de lenguaje.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ai-hhmi/lmd-vitl-p8-affinity-lvd
- Modelo base (encoder SimMIM): https://huggingface.co/ai-hhmi/lmd-vitl-p8-simmim-lvd
- Variante desde cero: https://huggingface.co/ai-hhmi/lmd-vitl-p8-simmim-scratch
- Variante de afinidades desde cero: https://huggingface.co/ai-hhmi/lmd-vitl-p8-affinity-scratch
- Variante de organulos CellMap: https://huggingface.co/ai-hhmi/lmd-vitl-p8-cellmap-lvd
- Repositorio de codigo mia-train: https://github.com/AI-HHMI/mia-train
- Repositorio de evaluacion mia-evals: https://github.com/AI-HHMI/mia-evals
- Licencia DINOv3: https://ai.meta.com/resources/models-and-libraries/dinov3-license
- Paper referenciado (arXiv:2508.10104): https://arxiv.org/abs/2508.10104
