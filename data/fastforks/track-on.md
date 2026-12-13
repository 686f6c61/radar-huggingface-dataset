# fastforks/track-on

## Resumen

Track-On2 (y su variante Track-On-R) es un modelo de seguimiento de puntos en vídeo (point tracking) desarrollado por Gorkaydemir Aydemir y colaboradores (Aydemir et al., 2025). Resuelve el problema de rastrear puntos arbitrarios a lo largo de una secuencia de vídeo de forma causal y online, es decir, procesando los fotogramas en orden y manteniendo una memoria de los últimos 72 fotogramas para mantener la identidad de cada punto consultado. El modelo se distribuye en este repositorio de Hugging Face únicamente como model card: no aloja pesos, sino que la librería `fastforks` descarga los pesos de los repositorios originales de los autores y los verifica mediante SHA-256.

La arquitectura es un ViT-Adapter construido alrededor de un DINOv3 ViT-S+/16 congelado, que codifica cada fotograma en cuatro niveles de características. Cada consulta decodifica su posición fotograma a fotograma contra las características del fotograma y su propia memoria, reordena los 16 picos de correlación más altos mediante atención deformable y refina el desplazamiento. Es relevante porque ofrece un tracker de puntos de código abierto, con backend optimizado (`kernels`) y soporte para resoluciones muy altas (probado hasta 3000x4000), lo que lo hace útil para tareas de visión por computador que requieren seguimiento denso y causal.

El modelo se encuentra en fase experimental (tier experimental) y su uso comercial está condicionado por la licencia del DINOv3 subyacente, que es gated y requiere aceptación explícita en Hugging Face.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ViT-Adapter sobre DINOv3 ViT-S+/16 congelado, con memoria de 72 fotogramas y atención deformable |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | memoria de 72 fotogramas (ventana causal) |
| Tipos de cuantizacion | fp16 (probado); no se documentan otras |
| Idiomas soportados | no disponible (modelo de visión, no lingüístico) |
| Licencia | MIT AND LicenseRef-DINOv3-License (pesos DINOv3 bajo DINOv3 License de Meta) |
| Formato de pesos | `.pt` (checkpoints de los autores) y `.safetensors` (DINOv3) |

## Arquitectura y entrenamiento

Track-On2 emplea un ViT-Adapter alrededor de un DINOv3 ViT-S+/16 congelado. Cada fotograma se codifica en cuatro niveles de características; cada consulta (punto a rastrear) decodifica su posición fotograma a fotograma contra las características del fotograma y su propia memoria de los últimos 72 fotogramas, reordena los 16 picos de correlación más altos con atención deformable y refina el desplazamiento. El procesamiento es causal (streaming tracker), lo que permite usar el modelo en vídeo en tiempo real sin necesidad de ver el futuro.

En cuanto al entrenamiento, Track-On2 se entrenó sobre Kubric MOVi-F (sintético, clips de 64 fotogramas), mientras que Track-On-R se ajustó sobre vídeos reales con pseudo-etiquetas generadas por un ensemble de trackers (verifier). El DINOv3 ViT-S+/16 congelado fue preentrenado sobre LVD-1689M (no liberado). No se documentan detalles sobre RLHF/DPO ni sobre el número total de tokens de entrenamiento.

## Capacidades

- Seguimiento de puntos arbitrarios en vídeo: dada una secuencia de fotogramas y consultas `(t, x, y)`, devuelve la posición de cada punto en cada fotograma y la probabilidad de visibilidad.
- Procesamiento causal y online: los fotogramas se procesan en orden, apto para streaming.
- Memoria de 72 fotogramas para mantener la identidad de los puntos a lo largo del tiempo.
- Soporte de resoluciones muy altas: probado hasta 3000x4000 píxeles.
- Backends `portable` y `kernels` (kernels optimizados en CUDA).
- Salidas `tracks` y `visibility`.
- No dispone de capacidades de generación de texto, código, matemáticas ni visión general; es un modelo especializado en tracking.
- No se documenta soporte de tool calling, agentes ni capacidades multilingües.

## Casos de uso

- Seguimiento de objetos en vídeo de vigilancia: el modelo puede rastrear puntos concretos (por ejemplo, esquinas de vehículos o personas) a lo largo de secuencias largas gracias a su memoria de 72 fotogramas y a su procesamiento causal, adecuado para flujos en directo.
- Análisis de movimiento en deportes: rastrear articulaciones o puntos de interés en vídeos de alta resolución (hasta 3000x4000) para extraer trayectorias y calcular velocidades o ángulos.
- Postproducción y efectos visuales: seguir puntos de referencia en planos para estabilización, matchmoving o rotoscopia asistida, aprovechando la salida de visibilidad para descartar oclusiones.
- Robótica y navegación: seguimiento de puntos característicos en vídeo de cámara a bordo para estimación de movimiento propio o seguimiento de objetos, con latencia baja gracias al backend `kernels`.
- Análisis biomédico de vídeo: seguimiento de puntos anatómicos en grabaciones de alta resolución (por ejemplo, microcirugía o ecografía), donde la memoria temporal ayuda a mantener la identidad ante oclusiones.
- Evaluación de modelos de tracking: usar Track-On2 como referencia o baseline en pipelines de investigación que comparan trackers sobre datasets sintéticos (Kubric MOVi-F) o reales con pseudo-etiquetas.
- Automatización de inspección industrial: rastrear marcas o defectos en vídeo de líneas de producción para verificar su posición a lo largo del tiempo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. Los únicos datos de rendimiento son de velocidad y memoria:

| Modelo | Entrada | Tiempo (ms) portable | Tiempo (ms) kernels | Memoria pico (MiB, portable) |
|---|---|---|---|---|
| track-on-r | 480x854 | 1150 | 1064 | 1030 / 1190 |
| track-on2 | 480x854 | 1159 | 1073 | 1030 / 1190 |
| track-on-r | 16x256x256 | 1086 | – | 1607 / 1930 |
| track-on2 | 16x256x256 | 1092 | – | no disponible |

Aceleración de `kernels` frente a portable: 1.1x en 480x854. Carga del modelo: 0.24 s (portable) y 1.11 s (kernels) para track-on-r; 1.16 s y 0.63 s para track-on2. Primera llamada: 1.99 s / 1.72 s (track-on-r) y 1.96 s / 1.76 s (track-on2).

## Requisitos de hardware

- VRAM estimada: 5.0 GiB pico asignado y 6.0 GiB reservado para entradas de 3000x4000 en fp16 (probado en RTX 5060 Ti de 16 GB).
- GPU recomendadas: RTX 5060 Ti 16 GB (probada), así como GPUs con al menos 8 GB de VRAM para resoluciones moderadas; para resoluciones muy altas se recomienda 16 GB o más.
- Cabe en GPU consumer: sí, en RTX 5060 Ti 16 GB y probablemente en GPUs de 8-12 GB para resoluciones menores.
- Opciones de despliegue: librería `fastforks` (backends `portable` y `kernels`), con soporte de `torch.compile` y TensorRT parcial (TensorRT falla en algunas entradas por el export de consultas dependientes de datos).
- Latencia y throughput: ~1.1 s por clip de 480x854 en portable y ~1.06 s en kernels; ~1.09 s para 16x256x256 en portable. La compilación con `torch.compile` tarda unos 60-66 s en frío.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye datos de otros trackers de puntos comparables (por ejemplo, TAPIR, CoTracker, BootsTAP) ni sus especificaciones, por lo que no se puede establecer una comparativa rigurosa.

## Limitaciones y advertencias

- Modelo en fase experimental (tier experimental): no se recomienda para producción sin validación adicional.
- Licencia condicionada: los pesos de DINOv3 están bajo la DINOv3 License de Meta, que impone atribución y condiciones; es necesario leerla antes de cualquier uso comercial. El código y los checkpoints de Track-On son MIT.
- Pesos no alojados en este repositorio: es solo una model card; la librería `fastforks` descarga los pesos de los repositorios de los autores y verifica su SHA-256.
- DINOv3 es gated: hay que aceptar la licencia en Hugging Face y descargar `model.safetensors` manualmente, colocándolo en `FASTFORKS_WEIGHTS_PATH`.
- Entrenamiento principalmente sintético (Kubric MOVi-F) para Track-On2; Track-On-R usa pseudo-etiquetas de un ensemble, lo que puede introducir sesgos del verifier.
- No se documentan sesgos conocidos, riesgo de alucinación (no aplica a un modelo de visión) ni limitaciones de idioma.
- TensorRT no está disponible en la API pública y falla en algunas entradas por el export de consultas dependientes de datos.
- Resolución mínima: cualquier H x W >= 32, con padding a múltiplo de 32.

## Enlaces

- Hugging Face (model card): https://huggingface.co/fastforks/track-on
- Repositorio de código de fastforks: https://github.com/kleinicke/fastforks
- Kernels para el backend `kernels`: https://huggingface.co/fastforks/kernels
- Código original: https://github.com/gorkaydemir/track_on (commit `04efe8a137bd`)
- Pesos DINOv3 ViT-S+/16: https://huggingface.co/facebook/dinov3-vits16plus-pretrain-lvd1689m
- Pesos Track-On2: https://huggingface.co/gorkaydemir/track_on2
- Pesos Track-On-R: https://huggingface.co/gorkaydemir/track_on_r
- Licencia DINOv3 (referencia): https://huggingface.co/gorkaydemir/track_on2/blob/672a47c4614f6d661edc36b7999a5bb5c3a5d2c9/README.md
