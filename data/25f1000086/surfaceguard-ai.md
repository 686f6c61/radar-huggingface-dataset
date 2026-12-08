# 25f1000086/surfaceguard-ai

## Resumen

SurfaceGuard AI es un conjunto de modelos de segmentación de imágenes basados en U-Net, desarrollado por Purab Jindal (usuario 25f1000086) como proyecto del programa BS de IIT Madras. El modelo detecta y delimita cuatro tipos de defectos superficiales (`defect_a`, `defect_b`, `defect_c`, `defect_d`) en imágenes industriales en escala de grises de 128 x 800 píxeles, devolviendo una máscara binaria por cada tipo de defecto.

El repositorio contiene cinco variantes de U-Net con distintos encoders (desde un U-Net desde cero de 1,94M de parámetros hasta un EfficientNet-B2 de 8,10M), de las cuales tres se combinan en un ensemble final con pesos 0,3/0,3/0,4. El entrenamiento se realizó sobre 11.393 imágenes etiquetadas de la competición Kaggle "SurfaceGuard AI", con una proporción de píxeles defectuosos de aproximadamente el 3%.

Es relevante como ejemplo práctico de segmentación industrial con clases raras y desbalanceo extremo, e incluye técnicas de TTA por volteo (12 pasadas por imagen), atención scSE y post-procesado con umbrales y tamaño mínimo por defecto. La licencia MIT permite uso comercial, aunque el modelo está fuertemente acoplado al dominio de la competición.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | U-Net con encoders ResNet34, MobileNetV3-Large y EfficientNet-B2 (scSE attention en las variantes móviles) |
| Parametros totales | 1,94M (scratch), 24,4M (ResNet34), 4,55M (MobileNetV3-Large), 8,10M (EfficientNet-B2) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada fija de 128 x 800 píxeles) |
| Tipos de cuantizacion | no disponible (pesos PyTorch `state_dict` en FP32) |
| Idiomas soportados | no aplica (modelo de visión, sin capacidades de texto) |
| Licencia | MIT |
| Formato de pesos | PyTorch `.pt` (`state_dict`) |
| Tarea | Segmentación de imágenes (multi-etiqueta, 4 máscaras binarias) |
| Entrada | Imagen en escala de grises, 128 x 800 píxeles |
| Salida | 4 máscaras binarias de 128 x 800 (una por defecto) |
| Tamaño del repositorio | 0,2 GB |

## Arquitectura y entrenamiento

Los modelos son U-Net estándar con encoder preentrenado de torchvision (ResNet34, MobileNetV3-Large) o timm (`tf_efficientnet_b2.ns_jft_in1k`), adaptando la primera capa a un único canal de entrada en escala de grises. Las variantes MobileNetV3 y EfficientNet incorporan módulos de atención scSE en el decoder. Dos de los modelos del ensemble se entrenaron sobre recortes aleatorios de 384 píxeles de ancho para aumentar la variabilidad espacial; el tercero se entrenó sobre la imagen completa.

El entrenamiento emplea pérdida BCE + Dice, optimizador AdamW con weight decay 1e-4 y decaimiento coseno del learning rate, con early stopping sobre la métrica de validación. Para mitigar el desbalanceo (los defectos ocupan ~3% de los píxeles y `defect_a`/`defect_b` son raros y pequeños) se usó muestreo ponderado (×5 para `defect_b`, ×2,5 para `defect_a`) y aumentación con volteos horizontal y vertical y recortes aleatorios. Todo el entrenamiento se ejecutó en una GPU Kaggle T4 y se monitorizó con Weights & Biases.

La inferencia final aplica TTA por volteo (4 orientaciones × 3 modelos = 12 pasadas por imagen), promedia las probabilidades con pesos 0,3/0,3/0,4 y aplica umbrales y tamaños mínimos por defecto ajustados por búsqueda en rejilla sobre validación (`defect_a` 0,3/100 px, `defect_b` 0,5/200 px, `defect_c` 0,2/200 px, `defect_d` 0,3/200 px).

## Capacidades

- Segmentación binaria multi-etiqueta de cuatro tipos de defectos superficiales en imágenes industriales en escala de grises.
- Detección simultánea de varios defectos en una misma imagen (o ninguno).
- Ensemble con TTA por volteo para reducir varianza en las predicciones.
- Post-procesado configurable con umbrales y tamaños mínimos por clase.
- Codificación RLE incluida en el script de inferencia para envío o almacenamiento de máscaras.
- No soporta tool calling, agentes, texto, visión general, audio ni razonamiento multi-paso; es un modelo puramente de segmentación de dominio específico.

## Casos de uso

- Inspección de calidad en líneas de fabricación de superficies planas (metal, vidrio, láminas): el modelo recibe imágenes de 128 x 800 y devuelve máscaras de defectos para marcar piezas sospechosas antes de empaquetado.
- Pre-etiquetado asistido para anotadores humanos: usar las máscaras predichas como propuesta inicial y corregir manualmente, reduciendo el coste de etiquetado en nuevas tandas de datos.
- Control estadístico de proceso: agregar las máscaras por turno y clase de defecto para detectar derivas en la línea (p. ej. aumento de `defect_c`) y disparar alertas de mantenimiento.
- Prototipado rápido en entornos de investigación: al ser un modelo pequeño (4,55M–8,10M parámetros en las variantes del ensemble) puede ejecutarse en CPU o en GPU de gama baja para validar pipelines de segmentación industrial.
- Base para fine-tuning en nuevos dominios: los encoders preentrenados y la cabeza U-Net sirven como punto de partida para otras tareas de segmentación de defectos con datasets propios.
- Integración en sistemas MES/SCADA: el script `inference.py` procesa lotes de imágenes y exporta predicciones a CSV, lo que permite conectarlo a un pipeline de inspección existente.
- Docencia y experimentación: el repositorio incluye cinco variantes con distintos encoders y estrategias de entrenamiento, útil para comparar arquitecturas en tareas con desbalanceo extremo.

## Benchmarks y rendimiento

La métrica de competición combina 0,7 × Dice (en imágenes con el defecto) + 0,2 × puntuación de falsos positivos + 0,1 × precisión en predicciones vacías.

| Metrica | Valor |
|---|---|
| Score de validación (1.709 imágenes reservadas) | 0,706 |
| Score en leaderboard público de Kaggle | 0,658 |
| Dice de validación `defect_a` | 0,416 |
| Dice de validación `defect_b` | 0,375 |
| Dice de validación `defect_c` | 0,593 |
| Dice de validación `defect_d` | 0,714 |

No se han publicado comparaciones con otros modelos en la información disponible. El propio autor advierte que el score de validación está inflado porque los umbrales y tamaños mínimos se ajustaron sobre el mismo conjunto de validación.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; el modelo más grande del ensemble tiene 8,10M de parámetros, por lo que en FP32 ocupa del orden de decenas de MB. Cabe holgadamente en cualquier GPU consumer (GTX 1060, RTX 3060, RTX 4090) e incluso en CPU.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente; una T4 (la usada en entrenamiento) es más que adecuada. Para producción de alto throughput, una GPU de gama media basta.
- Cabe en GPU consumer: sí, sin restricciones prácticas.
- Opciones de despliegue: PyTorch nativo (scripts `model.py` e `inference.py` del repositorio), exportación a TorchScript u ONNX posible pero no documentada; no hay soporte nativo para vLLM, llama.cpp ni Ollama (no aplica a un modelo de visión).
- Latencia y throughput: no disponibles de forma oficial. El autor señala que el ensemble completo realiza 12 pasadas por imagen y es "mucho más lento" que un único modelo; usar solo `kaggle_mnv3_unet_scse_e40.pt` reduce el coste en un factor aproximado de 4–12 según se combine o no con TTA.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SurfaceGuard AI (ensemble) | 4,55M + 4,55M + 8,10M | Imagen 128 x 800 gris | Score validación 0,706; Kaggle 0,658 | MIT | Hugging Face |
| U-Net ResNet34 (incluido en el repo) | 24,4M | Imagen 128 x 800 gris | No incluido en el ensemble final | MIT | Hugging Face |
| U-Net desde cero (incluido en el repo) | 1,94M | Imagen 128 x 800 gris | No incluido en el ensemble final | MIT | Hugging Face |
| Segment Anything (SAM) | 632M (ViT-H) | Imágenes generales, prompt-based | No evaluado en esta tarea | Apache 2.0 | Meta AI |

No se dispone de comparaciones cuantitativas con alternativas externas en la información proporcionada. SAM se incluye como referencia de categoría (segmentación de propósito general) pero no ha sido evaluado sobre este dataset.

## Limitaciones y advertencias

- Entrenado exclusivamente con las imágenes de la competición "SurfaceGuard AI"; no generaliza a otras superficies, iluminaciones o resoluciones sin reentrenamiento.
- `defect_a` y `defect_b` son las clases más débiles (Dice ≈ 0,4), por lo que la detección de estos defectos en producción es poco fiable.
- La regla de tamaño mínimo por defecto puede eliminar defectos reales muy pequeños, generando falsos negativos.
- El ensemble completo requiere 12 pasadas por imagen, lo que limita el throughput en líneas de alta cadencia; usar un único modelo acelera pero reduce la calidad.
- El score de validación (0,706) está inflado respecto al de Kaggle (0,658) porque los umbrales se ajustaron sobre el mismo conjunto de validación; el rendimiento real esperado es más cercano al segundo.
- No se documentan sesgos demográficos ni de otro tipo, pero al ser un modelo de visión industrial el riesgo de sesgo está ligado a la distribución de las imágenes de entrenamiento (materiales, iluminación, cámara).
- Riesgo de alucinación en el sentido de falsos positivos: el post-procesado con umbrales bajos (`defect_c` a 0,2) puede generar máscaras espurias en superficies limpias.
- Licencia MIT permite uso comercial, pero el autor no ofrece garantías ni soporte; el repositorio tiene 0 descargas y 0 likes, sin validación externa.
- Las imágenes de la competición no se distribuyen con el repositorio, por lo que no es posible reproducir los resultados sin acceso al dataset original.

## Enlaces

- Hugging Face: https://huggingface.co/25f1000086/surfaceguard-ai
- Repositorio GitHub con notebook de entrenamiento y código: https://github.com/25f1000086/dl-genai-project-26-t3
- Competición Kaggle "SurfaceGuard AI" (`industrial-surface-defect-detection`): no disponible enlace directo en la información proporcionada.
