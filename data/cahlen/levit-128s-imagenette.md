# cahlen/levit-128s-imagenette

## Resumen

LeViT-128S fine-tuned on ImageNette es un modelo de clasificación de imágenes publicado por el usuario cahlen en Hugging Face, dentro del ecosistema Enfuse Physical AI. Se trata de un ajuste fino completo (full fine-tune) del modelo upstream `timm/levit_128s.fb_dist_in1k`, un transformer eficiente de visión desarrollado originalmente por Facebook AI Research (Meta), sobre el conjunto de datos ImageNette2-320, que contiene diez clases gruesas de fotografías (diez categorías de ImageNet agrupadas). El modelo resuelve una tarea acotada de clasificación de imágenes en 224 píxeles y está pensado para despliegue en hardware de borde, concretamente en una Jetson AGX Orin.

La relevancia de esta ficha es limitada pero concreta: se trata de un modelo muy pequeño (7,01 millones de parámetros, fichero de pesos de 28,25 MB) que demuestra un flujo de trabajo de ajuste fino reproducible sobre una arquitectura LeViT. La arquitectura LeViT combina capas convolucionales con atención tipo transformer para ofrecer una relación rendimiento/coste muy favorable en inferencia sobre CPU y GPU de baja potencia. El modelo reporta una precisión de validación de 0,9689 sobre el split de validación público de ImageNette.

Es importante señalar que las métricas publicadas son reportadas por un agente y no han sido verificadas por Enfuse, y que el modelo solo se ha medido en una Jetson AGX Orin. No hay información sobre sesgos, composición detallada del dataset de ajuste ni evaluación en otros dominios. Por tanto, debe tratarse como un artefacto de demostración reproducible más que como un modelo de producción generalista.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LeViT-128S (híbrido convolucional + transformer de visión, según el modelo base de timm) |
| Parametros totales | 7.014.758 (según model card); 7.054.406 (según safetensors) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada de imagen 224 px) |
| Tipos de cuantizacion | no disponible (solo se ha medido fp32; no se reporta int8 ni TensorRT) |
| Idiomas soportados | no disponible (modelo de clasificación de imágenes, sin componente textual) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (28.252.296 bytes) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino completo de `timm/levit_128s.fb_dist_in1k`, la variante de 128 canales de la familia LeViT. LeViT es una arquitectura de visión que combina etapas convolucionales para extraer características locales con bloques de atención tipo transformer para modelar dependencias globales, diseñada para ser eficiente en inferencia. El modelo upstream fue entrenado por Facebook AI Research con destilación de un modelo mayor (de ahí el sufijo `fb_dist_in1k`) sobre ImageNet-1k.

El ajuste fino se realizó sobre el conjunto ImageNette2-320 (diez clases, imágenes de 320 px de lado redimensionadas a 224 px en el entrenamiento). Según la receta publicada, se entrenaron 5 épocas con batch de 64, learning rate de 1e-3 y entrada de 224 px, usando el script `train_levit_128s_imagenette.py`. No se especifica en la información disponible si hubo aumento de datos, regularización adicional, RLHF o DPO (no aplicable en clasificación de imágenes). El resultado reportado corresponde a la última época, no a una selección por validación.

## Capacidades

- Clasificación de imágenes en 224 px sobre diez clases gruesas de ImageNette (categorías agrupadas de ImageNet).
- Inferencia de baja latencia en hardware de borde: se reporta una latencia p50 de 23,96 ms por imagen en batch 1, fp32, sobre Jetson AGX Orin.
- Modelo muy ligero (7,01 M de parámetros, 28,25 MB de pesos), adecuado para despliegue con recursos restringidos.
- No soporta tool calling, function calling ni razonamiento multi-paso: es un clasificador de imágenes puro.
- No tiene capacidades multilingües ni de generación de texto.
- No dispone de modo de razonamiento (thinking), visión generativa, audio ni otras capacidades especiales.

## Casos de uso

- Clasificación de imágenes en dispositivos de borde: el modelo cabe en una Jetson AGX Orin y ofrece 23,96 ms por imagen en fp32, lo que permite procesar en tiempo casi real flujos de cámara en un robot o dron con presupuesto energético limitado.
- Prototipado rápido de pipelines de visión: al ser un ajuste fino reproducible con un script de entrenamiento y una receta pública, sirve para validar un flujo completo de datos, entrenamiento y evaluación antes de escalar a un modelo mayor.
- Filtrado y triaje de imágenes en colecciones pequeñas: con diez clases gruesas y una precisión de validación de 0,9689, puede usarse para separar imágenes por categoría en tareas de etiquetado asistido o limpieza de datasets.
- Docencia y reproducción de experimentos: la receta fija los pasos, los hiperparámetros y el benchmark, lo que lo convierte en un ejemplo útil para enseñar ajuste fino de modelos de visión con timm sobre datasets pequeños.
- Benchmark de referencia en hardware Jetson: al publicarse latencia y precisión medidas en una Jetson AGX Orin, puede servir como línea base para comparar otras configuraciones de despliegue en el mismo hardware.
- Clasificación embebida en aplicaciones de robótica física: dentro del ecosistema Enfuse Physical AI, el modelo está etiquetado para Jetson, por lo que encaja en flujos de percepción de bajo coste computacional en robots y sistemas autónomos.
- Integración en servicios de clasificación sencillos: al ser un modelo de 28 MB con licencia Apache 2.0, puede empaquetarse en un contenedor y servirse con timm o con un runtime de inferencia ligero para clasificar imágenes en una API interna.

## Benchmarks y rendimiento

Los datos publicados en la model card son reportados por un agente y no verificados por Enfuse. Se midieron sobre el split de validación público de ImageNette (3925 muestras) en una Jetson AGX Orin.

| Metrica | Valor | Unidad | Hardware | Muestras |
|---|---|---|---|---|
| val_accuracy | 0,968917 | score | jetson | 3925 |
| val_macro_f1 | 0,96874 | score | jetson | 3925 |
| gpu_latency_ms_p50 | 23,9566 | ms | jetson | 1 |

No se han publicado resultados de benchmarks comparativos con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 7,01 M de parámetros y pesos en fp32 de 28,25 MB, la huella de memoria es mínima (del orden de decenas de MB incluyendo activaciones a 224 px).
- GPU recomendadas: el modelo se midió en una Jetson AGX Orin; por su tamaño cabe también en cualquier GPU consumer moderna (RTX 3060, RTX 4090, etc.) y en CPU.
- Cabe en GPU consumer: sí, con amplio margen; cualquier GPU con al menos unos cientos de MB de memoria libre puede ejecutarlo.
- Opciones de despliegue: timm (librería nativa del modelo), PyTorch, y exportación a ONNX o TensorRT (aunque el autor indica que no se han medido int8 ni TensorRT). No se documenta soporte con vLLM, llama.cpp, Ollama ni TGI, que no aplican a un clasificador de imágenes.
- Latencia y throughput estimados: 23,96 ms por imagen en batch 1, fp32, sobre Jetson AGX Orin (medido por el autor). No se reportan datos de throughput en lote ni en otras GPUs.

## Comparativa con modelos similares

No se dispone de datos de benchmarks comparativos en la información proporcionada. A continuación se comparan características básicas con alternativas de la misma familia y categoría, usando solo datos conocidos de los modelos base.

| Modelo | Parametros | Entrada | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cahlen/levit-128s-imagenette | 7,01 M | 224 px | Clasificación 10 clases ImageNette | apache-2.0 | Hugging Face |
| timm/levit_128s.fb_dist_in1k | no disponible en la información | 224 px | Clasificación ImageNet-1k (1000 clases) | no disponible en la información | Hugging Face (timm) |
| Otros clasificadores pequeños de timm (p. ej. MobileNetV3, EfficientNet-B0) | no disponible en la información | 224 px | Clasificación ImageNet-1k | no disponible en la información | Hugging Face (timm) |

La comparación de rendimiento entre estos modelos no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Solo cubre las diez clases gruesas de ImageNette; no es un clasificador generalista de ImageNet ni de dominios abiertos.
- Entrenado con una sola semilla; no hay evaluación de robustez ni de varianza entre ejecuciones.
- No existe un split de test sellado independiente más allá de la validación pública de ImageNette, por lo que la métrica reportada puede estar optimistamente sesgada.
- Las métricas corresponden a la última época, no a una selección por validación, lo que puede sobreestimar el rendimiento real.
- Solo se ha medido entrada de 224 px y latencia fp32 batch 1; no hay datos de int8, TensorRT ni de otras resoluciones.
- Solo se ha medido en Jetson AGX Orin; el comportamiento en otras GPUs o en CPU no está testeado.
- Los números son reportados por un agente y no han sido verificados por Enfuse; deben tratarse con cautela.
- Riesgo de alucinación: no aplica en el sentido generativo, pero sí existe riesgo de clasificaciones erróneas con alta confianza en imágenes fuera de distribución.
- Sesgos conocidos: no se documentan en la información disponible; al derivar de ImageNet e ImageNette, es probable que herede sesgos de representación del dataset original, pero no hay análisis publicado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo upstream y del dataset ImageNette por separado.
- Para producción: la falta de verificación independiente de las métricas y de pruebas en otros hardware desaconseja su uso directo sin una validación propia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cahlen/levit-128s-imagenette
- Modelo base: https://huggingface.co/timm/levit_128s.fb_dist_in1k
- Dataset: https://huggingface.co/datasets/imagenette2-320
- Receta de reproducción: https://physicalai.enfuse.ai/recipes/50c78db78a0d4b8f6d1902882018c32e
- Plataforma Enfuse Physical AI: https://physicalai.enfuse.ai
