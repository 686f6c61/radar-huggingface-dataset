# arun-AiBharat/FAct-imagenet1k-checkpoints

## Resumen

FAct-imagenet1k-checkpoints es un repositorio de puntos de control (checkpoints) de PyTorch procedentes de varias ejecuciones de entrenamiento sobre ImageNet-1K, publicados por el usuario arun-AiBharat. No es un modelo final ajustado para uso en producción, sino un archivo de respaldo de experimentos de investigación que cubre varias escalas de Vision Transformer (ViT) y distintas variantes de activación, incluidas las activaciones FAct (con K=2, aprendibles y congeladas), líneas base de activación fija y variantes cuantizadas.

El repositorio incluye cuatro escalas aproximadas: ViT-L (~300M parámetros), ViT-Base con pesos compartidos (~86M), un ViT de profundidad 12 y dimensión de embedding 384 (~22M) y un ViT de profundidad 6 (~3M). El tamaño total del repositorio es de 23,4 GB, coherente con la inclusión de estados de optimizador y series por época. La licencia es Apache 2.0 y la librería declarada es PyTorch.

Su relevancia es acotada: resulta útil para reproducir o auditar experimentos sobre funciones de activación en ViT, pero el propio autor advierte de que los checkpoints no están ajustados para uso downstream.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT) en varias escalas (ViT-L, ViT-Base con pesos compartidos, ViT depth-12/embed-384, ViT depth-6) |
| Parametros totales | ~300M (ViT-L), ~86M (ViT-Base), ~22M (depth-12/embed-384), ~3M (depth-6) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (modelo de visión, sin contexto textual) |
| Tipos de cuantizacion | variantes cuantizadas incluidas en el repositorio; no se detallan los esquemas concretos |
| Idiomas soportados | no disponible (modelo de clasificación de imágenes) |
| Licencia | Apache 2.0 |
| Formato de pesos | checkpoints de PyTorch (`.pt`), cargados con `torch.load` |

## Arquitectura y entrenamiento

Todos los checkpoints pertenecen a la familia Vision Transformer (ViT), con variantes que abarcan desde un ViT de profundidad 6 (~3M parámetros) hasta un ViT-L (~300M parámetros), pasando por un ViT-Base con pesos compartidos (~86M) y un ViT de profundidad 12 con dimensión de embedding 384 (~22M). El repositorio organiza los experimentos replicando la estructura de directorios original de las ejecuciones de entrenamiento en un host H200.

Las variantes de activación cubren FAct con K=2 (tanto con parámetros aprendibles como congelados), líneas base de activación fija y variantes cuantizadas. Cuando existen, se conservan series por época bajo rutas del tipo `*_epochs/epochNNN.pt`, además de checkpoints `best.pt`. No se especifican en la información disponible el número total de tokens o imágenes vistas, la composición exacta del dataset más allá de ImageNet-1K, ni si se aplicaron técnicas de ajuste posteriores como RLHF o DPO (poco habituales en clasificación de imágenes).

## Capacidades

- Clasificación de imágenes sobre ImageNet-1K (1.000 clases) mediante cabeceras ViT.
- Extracción de características visuales a partir de los checkpoints de distintas escalas.
- Evaluación comparativa de funciones de activación (FAct con K=2 aprendible y congelada frente a activaciones fijas).
- Experimentación con variantes cuantizadas para estudiar el impacto de la cuantización en la precisión.
- Reproducción de curvas de entrenamiento por época gracias a las series `epochNNN.pt`.
- No incluye soporte de tool calling, agentes, razonamiento multi-paso ni capacidades multilingües, al tratarse de un modelo exclusivamente de visión.

## Casos de uso

- Reproducción de experimentos académicos: cargar los checkpoints `best.pt` y las series por época para replicar las curvas de precisión de ImageNet-1K y validar los resultados publicados sobre FAct.
- Estudio de funciones de activación en ViT: comparar directamente las variantes FAct (K=2 aprendible y congelada) con las líneas base de activación fija usando la misma arquitectura y datos.
- Análisis de cuantización: evaluar las variantes cuantizadas incluidas para medir la degradación de precisión frente a los checkpoints en precisión completa.
- Investigación sobre eficiencia de parámetros: utilizar el ViT-Base con pesos compartidos (~86M) y el ViT de profundidad 6 (~3M) para estudiar compromisos entre tamaño y rendimiento.
- Punto de partida para ajuste fino en tareas de visión específicas: los checkpoints de mayor escala (ViT-L, ~300M) pueden servir como inicialización, aunque el autor advierte de que no están optimizados para uso downstream.
- Auditoría de artefactos de entrenamiento: inspeccionar estados de optimizador (hasta 3483 MiB en ViT-L) y configuraciones para depurar o documentar pipelines de entrenamiento en H200.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el ViT-L (~300M parámetros) requiere aproximadamente 1,2 GB en precisión de 16 bits solo para pesos; el ViT-Base (~86M) unos 348 MiB; el ViT de ~22M unos 84 MiB; el ViT de ~3M unos 11,7 MiB.
- Con estado de optimizador, el ViT-L ocupa unos 3483 MiB, lo que refleja el uso previsto para reanudar entrenamiento más que para inferencia.
- GPU recomendadas: los checkpoints se generaron en un host H200; para inferencia, cualquier GPU con suficiente VRAM (A100, H100, RTX 4090, RTX 3090) es adecuada dado el tamaño moderado de los modelos.
- Cabe en GPU de consumo: sí, todas las escalas caben en GPUs de consumo como RTX 4090, RTX 3090 o incluso modelos con 8 GB de VRAM para las escalas pequeñas.
- Opciones de despliegue: al ser checkpoints de PyTorch en formato `.pt`, la carga directa con `torch.load` es la vía documentada; no se mencionan exportaciones a ONNX, GGUF ni integraciones con vLLM, llama.cpp u Ollama (no aplicables a un modelo de visión de este tipo).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FAct-imagenet1k-checkpoints | ~3M a ~300M (varias escalas ViT) | no aplica | no disponible | Apache 2.0 | Hugging Face (repo de checkpoints) |
| ViT-Base estándar (ImageNet-1K) | ~86M | no aplica | referencia habitual en la literatura ViT | Apache 2.0 / MIT según implementación | Ampliamente disponible |
| ViT-L estándar (ImageNet-1K) | ~300M | no aplica | referencia habitual en la literatura ViT | Apache 2.0 / MIT según implementación | Ampliamente disponible |
| DeiT (Data-efficient ViT) | ~5M a ~86M | no aplica | benchmarks públicos en ImageNet-1K | Apache 2.0 | Hugging Face / repos oficiales |

La comparación es aproximada: este repositorio no publica métricas propias, por lo que no es posible establecer una comparación cuantitativa directa con los modelos de referencia.

## Limitaciones y advertencias

- El autor indica explícitamente que son checkpoints de investigación publicados como respaldo y que no están ajustados para uso downstream.
- No se han publicado resultados de benchmarks, por lo que no hay evidencia de rendimiento en ImageNet-1K ni en otras tareas.
- El repositorio tiene 0 descargas y 0 likes, lo que sugiere que no ha sido validado por la comunidad.
- El tamaño del repositorio (23,4 GB) incluye estados de optimizador y series por época, lo que complica su uso directo en producción.
- Al tratarse de un modelo de clasificación de imágenes, no ofrece capacidades de texto, tool calling, agentes ni multilingüismo.
- La licencia Apache 2.0 permite uso comercial, pero la ausencia de métricas y de ajuste downstream desaconseja su empleo en producción sin una evaluación previa.
- Riesgo de sesgos y alucinación: no aplica al no ser un modelo generativo; los sesgos dependerían de la composición de ImageNet-1K, no detallada en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/arun-AiBharat/FAct-imagenet1k-checkpoints
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información proporcionada.
