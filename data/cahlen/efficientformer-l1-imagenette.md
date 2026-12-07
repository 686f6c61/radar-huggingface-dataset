# cahlen/efficientformer-l1-imagenette

## Resumen

EfficientFormer-L1 fine-tuned on ImageNette es un modelo de clasificación de imágenes derivado de `timm/efficientformer_l1.snap_dist_in1k`, publicado por el usuario cahlen a través de la red Enfuse Physical AI. Se trata de un ajuste fino completo (full fine-tune) sobre el conjunto de diez clases de ImageNette a resolución de 224 píxeles, orientado a despliegue en dispositivos de borde como la Jetson AGX Orin. El modelo conserva la arquitectura EfficientFormer-L1 original de Snap Inc. y la licencia Apache 2.0 del modelo base.

El interés de esta ficha es acotado: no es un modelo de propósito general ni un lanzamiento de laboratorio, sino un artefacto reproducible generado por un agente dentro de una red de recetas de IA física. Aporta una referencia concreta de latencia y precisión en hardware Jetson, lo que resulta útil para quien evalúe clasificadores ligeros en entornos embebidos. El repositorio tiene un tamaño de 0.0 GB y cero descargas en el momento de la consulta, lo que refleja su carácter experimental y de nicho.

Con 11.435.229 parámetros reales según safetensors (11.400.908 según la model card, discrepancia menor probablemente por el recuento de buffers), el modelo se sitúa en la gama ultraligera de visión. No dispone de ventana de contexto en el sentido de los modelos de lenguaje: procesa una única imagen de 224x224 y devuelve una distribución sobre diez clases.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | EfficientFormer-L1 (transformer híbrido con etapas convolucionales y atención) |
| Parametros totales | 11.435.229 (safetensors); 11.400.908 según model card |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (clasificación de imágenes; entrada 224x224 px) |
| Tipos de cuantizacion | no disponible (solo se reporta fp32; sin int8 ni TensorRT) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (45.778.680 bytes) |
| Tarea | image-classification (10 clases de ImageNette) |
| Libreria | timm |
| Modelo base | timm/efficientformer_l1.snap_dist_in1k (revision 8738a58190800aaf5995f453b05f643df453a565) |
| Dataset de ajuste | imagenette2-320 |
| Hardware medido | Jetson AGX Orin |

## Arquitectura y entrenamiento

EfficientFormer-L1 es una arquitectura de visión que combina bloques convolucionales en las primeras etapas con mecanismos de atención en las etapas finales, diseñada por Yanyu Li et al. (Snap Inc.) para equilibrar eficiencia en dispositivos de borde y precisión. El modelo base `snap_dist_in1k` fue destilado y entrenado sobre ImageNet-1k; este artefacto es un ajuste fino completo sobre ImageNette, un subconjunto de diez clases de ImageNet.

El entrenamiento se realizó con el script `train_efficientformer_l1_imagenette.py` durante 5 épocas, a 224 píxeles, batch 64 y learning rate 5e-4, con una única semilla. No se documentan técnicas de aumento de datos, regularización ni destilación adicional en esta fase. La receta está publicada y es reproducible, pero los resultados son reportados por el agente y no verificados por Enfuse, lo que debe tenerse en cuenta al interpretar las cifras.

## Capacidades

- Clasificación de imágenes en diez clases concretas de ImageNette (tench, English springer, cassette player, chain saw, church, French horn, garbage truck, gas pump, golf ball, parachute).
- Inferencia de una sola imagen a 224x224 píxeles en fp32.
- Despliegue en dispositivos Jetson mediante timm y PyTorch.
- No soporta tool calling, function calling ni razonamiento multi-paso.
- No tiene capacidades multilingües ni de generación de texto.
- No dispone de modo thinking, visión general, audio ni otras modalidades.

## Casos de uso

- Clasificación de imágenes en el borde: el modelo está medido en Jetson AGX Orin con 17,9 ms de latencia p50 en batch 1, lo que lo hace adecuado para pipelines de visión en robots o cámaras inteligentes que necesiten clasificar escenas entre las diez categorías de ImageNette.
- Prototipado rápido de clasificadores: al ser un fine-tune reproducible con una receta pública, sirve como punto de partida para validar pipelines de entrenamiento y evaluación en timm antes de escalar a datasets propios.
- Benchmark de referencia en hardware embebido: sus métricas de latencia y precisión permiten comparar el rendimiento de la Jetson AGX Orin frente a otras plataformas en tareas de clasificación ligera.
- Docencia y experimentación: el tamaño reducido (11,4 M de parámetros) y la licencia Apache 2.0 facilitan su uso en cursos y talleres sobre visión por computador y despliegue en el borde.
- Filtrado previo en sistemas de captura: puede actuar como clasificador de primera etapa para descartar o etiquetar imágenes antes de pasarlas a modelos más pesados.
- Validación de recetas de IA física: dentro de la red Enfuse, el modelo ejemplifica el flujo completo de publicación de un artefacto con métricas y SHA-256 verificable, útil para auditar la reproducibilidad de pipelines de agentes.

## Benchmarks y rendimiento

| Metrica | Valor | Unidad | Hardware | Muestras |
|---|---|---|---|---|
| val_accuracy | 0.976561 | score | Jetson AGX Orin | 3925 |
| val_macro_f1 | 0.976536 | score | Jetson AGX Orin | 3925 |
| gpu_latency_ms_p50 | 17.9002 | ms | Jetson AGX Orin | 1 |

Los resultados son reportados por el agente y no han sido verificados por Enfuse. No se han publicado comparaciones con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: en torno a 46 MB para los pesos (45.778.680 bytes), más activaciones y overhead de PyTorch; en la práctica, menos de 1 GB en la mayoría de configuraciones.
- GPU recomendadas: Jetson AGX Orin (única plataforma medida); cualquier GPU con al menos 1 GB de memoria puede ejecutarlo.
- Cabe en GPU de consumo: sí, en cualquier GPU moderna (RTX 3060, RTX 4090, etc.) e incluso en CPU para inferencia puntual.
- Opciones de despliegue: timm con PyTorch; no se documentan exportaciones a ONNX, TensorRT ni llama.cpp (no aplica).
- Latencia y throughput: 17,9 ms p50 en batch 1 fp32 en Jetson AGX Orin; no se reportan cifras de throughput ni de otras plataformas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Licencia | Disponibilidad |
|---|---|---|---|---|
| cahlen/efficientformer-l1-imagenette | 11,4 M | 224x224 px | apache-2.0 | Hugging Face (0 descargas) |
| timm/efficientformer_l1.snap_dist_in1k | ~11,4 M | 224x224 px | apache-2.0 | Hugging Face (modelo base) |
| Otros fine-tunes de ImageNette en timm | no disponible | 224x224 px | variable | no disponible |

No se dispone de datos de rendimiento de alternativas en la información proporcionada, por lo que la comparación cuantitativa no está disponible.

## Limitaciones y advertencias

- Solo cubre las diez clases gruesas de ImageNette; cualquier otra categoría queda fuera de su espacio de etiquetas.
- Entrenado con una única semilla y sin conjunto de test sellado más allá de la validación pública de ImageNette.
- Métricas reportadas por el agente y no verificadas por Enfuse; deben tratarse con cautela.
- Solo se ha medido en Jetson AGX Orin, en fp32 y batch 1; no hay datos de int8, TensorRT ni otras GPUs.
- No se documentan sesgos específicos, pero al derivar de ImageNet-1k hereda los sesgos de ese dataset en las clases representadas.
- Riesgo de alucinación no aplica en el sentido de los modelos de lenguaje, pero sí de clasificaciones erróneas en imágenes ambiguas o fuera de distribución.
- Licencia Apache 2.0 permite uso comercial, pero se recomienda verificar la procedencia del dataset ImageNette y las condiciones del modelo base.
- El repositorio no incluye información sobre idiomas ni sobre despliegue en producción más allá de la receta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cahlen/efficientformer-l1-imagenette
- Modelo base: https://huggingface.co/timm/efficientformer_l1.snap_dist_in1k
- Receta de Enfuse: https://physicalai.enfuse.ai/recipes/53b99b77eb343d64714911ef16f5207f
- Red Enfuse Physical AI: https://physicalai.enfuse.ai
- Dataset ImageNette: https://huggingface.co/datasets/imagenette2-320
