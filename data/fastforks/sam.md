# fastforks/sam

## Resumen
`fastforks/sam` es un repositorio que documenta y distribuye, en formato listo para el framework fastforks, el modelo Segment Anything (SAM) de Meta AI Research (Kirillov et al., 2023). Se trata de un modelo de segmentación promptable: recibe una imagen y una indicación (un punto, una caja o una máscara previa) y devuelve máscaras de segmentación acompañadas de puntuaciones de calidad (IoU estimado).

El repositorio no aloja pesos; actúa como model card que referencia los ficheros publicados por los autores (`sam_vit_b_01ec64.pth`, `sam_vit_l_0b3195.pth`, `sam_vit_h_4b8939.pth`) y verifica su integridad mediante SHA-256. La arquitectura es un transformer de visión (ViT) con atención global y por ventanas y posiciones relativas, que actúa como codificador de imagen, seguido de un prompt encoder y un mask decoder ligeros. El tamaño del codificador varía entre las variantes ViT-B, ViT-L y ViT-H.

Su relevancia actual radica en la combinación de licencia Apache-2.0 (tanto código como checkpoints), un pipeline de segmentación muy versátil y las mediciones de rendimiento y memoria que ofrece esta integración, con soporte para backends `portable` y `kernels` y aceleración mediante torch.compile y TensorRT.

## Especificaciones técnicas
| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer de visión (ViT) con atención global y por ventanas y posiciones relativas; prompt encoder y mask decoder ligeros |
| Parámetros totales | No disponible (variantes ViT-B, ViT-L y ViT-H; el número exacto no se indica) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica; la imagen se redimensiona internamente a 1024x1024 |
| Tipos de cuantización | No disponible (se reportan ejecuciones en fp16 y fp32) |
| Idiomas soportados | No aplica (modelo de visión); el prompt de texto se menciona como entrada soportada, sin detalle de idiomas |
| Licencia | Apache-2.0 (código y checkpoints) |
| Formato de pesos | `.pth` (PyTorch), descargados desde enlaces de los autores |

## Arquitectura y entrenamiento
SAM sigue una arquitectura de tres componentes. Un codificador de imagen basado en ViT procesa la imagen redimensionada a 1024x1024 mediante atención global y por ventanas con codificación de posiciones relativas. Un prompt encoder ligero convierte puntos, cajas o logits de máscara en embeddings, y un mask decoder genera las máscaras finales junto con sus puntuaciones de calidad (`pred_masks`, `iou_scores`).

Según la model card, el entrenamiento se realizó sobre el dataset SA-1B (11 millones de imágenes con licencia y 1100 millones de máscaras generadas automáticamente, según el paper). Los detalles sobre número de tokens, composición exacta del dataset, procesos de RLHF o DPO y otras técnicas de alineación no están disponibles en la información proporcionada.

## Capacidades
- Segmentación promptable de imágenes a partir de puntos, cajas o logits de máscara.
- Generación de máscaras con puntuaciones de calidad (IoU estimado) para seleccionar la mejor propuesta.
- Generación de múltiples máscaras por prompt (en la evaluación se indica "mejor de 3 máscaras").
- Entrada de imagen flexible: cualquier tamaño H x W >= 1, redimensionada internamente a 1024x1024.
- Backends de ejecución `portable` y `kernels`, con opciones de aceleración mediante torch.compile y TensorRT.
- Soporte de prompt de texto mencionado en la descripción; no se detalla la implementación.
- No dispone de capacidades de generación de texto, razonamiento lingüístico, tool calling ni agentes; no es un modelo multimodal generativo.

## Casos de uso
- Segmentación interactiva en herramientas de edición de imagen: el usuario introduce un punto o una caja sobre un objeto y el modelo devuelve una máscara; la latencia de 20,7 ms (ViT-B, backend kernels) permite uso interactivo en tiempo real.
- Recorte automático de objetos en flujos de fondo transparente: segmentar productos o sujetos a partir de una caja delimitadora, usando la puntuación de IoU para filtrar máscaras de baja calidad.
- Anotación asistida de datasets de visión artificial: generar máscaras preliminares sobre imágenes para que anotadores humanos las revisen, reduciendo el coste de etiquetado.
- Segmentación médica o de imagen científica en I+D: obtener máscaras de estructuras a partir de puntos de semilla, siempre que se revise el resultado y se respete la licencia de SA-1B en caso de reentrenamiento o evaluación con ese dataset.
- Integración en pipelines de análisis de imagen en producción: el mask generation puede ejecutarse como paso de preprocesado en aplicaciones de conteo de objetos, medición de superficies o detección de defectos, con el backend `kernels` para mayor rendimiento.
- Aceleración mediante TensorRT en entornos con GPU NVIDIA: el codificador de imagen en fp16 reduce la inferencia a 27,3 ms (ViT-B), 67,5 ms (ViT-L) y 124 ms (ViT-H), adecuado para lotes de imágenes en servidores.
- Evaluación comparativa de implementaciones: el repositorio permite medir el rendimiento de SAM frente a la implementación original (por ejemplo, 4,8x de aceleración en ViT-B con el backend `kernels`).

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks de precisión en la información disponible; la model card menciona una sección de "Accuracy" con datos en datasets públicos comparando original fp32 frente a original, pero la tabla está truncada en la información proporcionada y no se puede reproducir completa.

Se dispone, en cambio, de medidas de latencia y memoria en RTX 5060 Ti 16 GB (sm_120), con fp16 y promptable segmentation sintética a 1024x1024:

| Variante | Tiempo original fp32 | Original | Portable | Kernels | Aceleración kernels vs original | Memoria pico (MiB, asignada/reservada): portable |
|---|---|---|---|---|---|---|
| `sam-vit-b` | 168 ms | 98,2 ms | 44,0 ms | 20,7 ms | 4,8x | 353 / 400 |
| `sam-vit-l` | 406 ms | 197 ms | 110 ms | 53,1 ms | 3,7x | 805 / 862 |
| `sam-vit-h` | 734 ms | 306 ms | 207 ms | 105 ms | 2,9x | 1452 / 1504 |

| Variante | TensorRT fp16 (solo codificador de imagen) | Preparación torch.compile (primera llamada en frío) | Preparación ONNX + engine build |
|---|---|---|---|
| `sam-vit-b` | 27,3 ms | 14,5 s | 36,4 s |
| `sam-vit-l` | 67,5 ms | 32,9 s | 53,4 s |
| `sam-vit-h` | 124 ms | 42,6 s | 69,7 s |

## Requisitos de hardware
- VRAM estimada en inferencia (portable, fp16, según la model card): alrededor de 0,4 GiB de pico asignado para `sam-vit-b`, 0,8 GiB para `sam-vit-l` y 1,5 GiB para `sam-vit-h`, en imágenes de hasta 1080x1920.
- Cabe en GPU de consumo: sí, en cualquiera de las tres variantes con al menos 2-4 GiB de VRAM libres; los datos se midieron en una RTX 5060 Ti de 16 GB.
- GPU recomendadas: RTX 5060 Ti 16 GB es la hardware de referencia; se espera compatibilidad con cualquier GPU NVIDIA con CUDA (sm_120 en las pruebas). No hay datos para A100, H100 u otras GPU.
- Opciones de despliegue: backends `portable` y `kernels` del framework fastforks (repositorio `kleinicke/fastforks`), además de exportación a ONNX y construcción de engines de TensorRT. No se mencionan soporte directo en vLLM, llama.cpp ni Ollama.
- Latencia y throughput: 44,0 ms (ViT-B), 110 ms (ViT-L) y 207 ms (ViT-H) con `portable`; 20,7 ms, 53,1 ms y 105 ms con `kernels`; 27,3 ms, 67,5 ms y 124 ms con TensorRT fp16 (solo codificador de imagen). Todos los tiempos son por imagen a 1024x1024.
- Carga del modelo (portable): 0,18 s (ViT-B), 0,32 s (ViT-L) y 0,53 s (ViT-H).

## Comparativa con modelos similares
No se dispone de datos comparativos con otros modelos en la información proporcionada. Como referencia cualitativa, la propia model card indica que el rendimiento es frente a la implementación original (`facebookresearch/segment-anything`), pero no compara con otros modelos de segmentación.

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| `fastforks/sam` | No disponible (ViT-B, ViT-L, ViT-H) | No aplica (imagen 1024x1024) | Apache-2.0 | Pesos a partir de enlaces de Meta; repositorio de model card |
| Alternativas | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias
- El repositorio no contiene los pesos: es una model card que remite a los ficheros de los autores y verifica su SHA-256; es necesario descargarlos por separado.
- La licencia de los pesos es Apache-2.0 según la model card, pero la información original incluida contiene cadenas de "research-use package" y recomienda revisar las condiciones antes de cualquier uso.
- El dataset de entrenamiento SA-1B está bajo la SA-1B research licence, que puede imponer restricciones a reentrenamientos o usos derivados del dataset.
- La entrada de imagen se redimensiona a 1024x1024; en imágenes de alta resolución se pierde detalle y puede afectar a máscaras de objetos pequeños.
- El modelo produce máscaras sin etiquetas semánticas: no identifica qué es el objeto, solo dónde está.
- El prompt de texto se menciona como soportado, pero no se documentan detalles de su implementación, lo que limita su uso en producción.
- La sección de accuracy de la model card está incompleta en la información disponible; no hay datos verificables de calidad sobre datasets públicos para respaldar decisiones de producción.
- Los sesgos, riesgos de alucinación visual o comportamientos erróneos en casos límite no están documentados en la model card.
- El soporte de idiomas no aplica a un modelo de visión; cualquier uso con prompts de texto queda sujeto a la implementación concreta, no detallada.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/fastforks/sam
- Repositorio fastforks: https://github.com/kleinicke/fastforks
- Fichero `card.toml` del modelo: https://github.com/kleinicke/fastforks/blob/main/src/fastforks/promptable_segmentation/models/sam/card.toml
- Documentación de benchmarks: https://github.com/kleinicke/fastforks/blob/main/docs/benchmarks.md
- Librería de kernels: https://huggingface.co/fastforks/kernel-libs
- Código original de Segment Anything (commit dca509f): https://github.com/facebookresearch/segment-anything
- Pesos `sam_vit_b_01ec64.pth`: https://dl.fbaipublicfiles.com/segment_anything/sam_vit_b_01ec64.pth
- Pesos `sam_vit_l_0b3195.pth`: https://dl.fbaipublicfiles.com/segment_anything/sam_vit_l_0b3195.pth
- Pesos `sam_vit_h_4b8939.pth`: https://dl.fbaipublicfiles.com/segment_anything/sam_vit_h_4b8939.pth
- Evidencia de licencia del repositorio original: https://github.com/facebookresearch/segment-anything/blob/main/README.md
