# ai-journey-india/sadak-suraksha-rtdetr

## Resumen
Sadak Suraksha RT-DETRv2 es un modelo de detección de objetos especializado en daños en la carretera (baches y tres tipos de grietas: longitudinal, transversal y piel de cocodrilo) entrenado por Raj Patil y Bhavesh Patil dentro del proyecto ai-journey-india. Se construye sobre el detector RT-DETRv2 con backbone ResNet-18 de PekingU (licencia Apache-2.0) y añade cabezas de clasificación propias para las cuatro clases del dataset RDD2022. El objetivo declarado es didáctico: aprender cómo funciona la detección de objetos y mostrar cuánto depende la puntuación del país de origen de las imágenes.

Es relevante como ejemplo abierto, pequeño y reproducible de un detector especializado en dominio, entrenado en su totalidad en una única GPU de portátil (RTX 3050 Ti de 4 GB) durante 63 minutos. El repo pesa 0,1 GB (80,5 MB los pesos safetensors y 40,5 MB la versión ONNX en 16 bits), con 20,1 millones de parámetros y entrada fija de 512x512, lo que permite ejecutarlo directamente en navegador o en CPU.

La model card es explícita sobre su alcance: no es una herramienta para inspección oficial de carreteras, planes de reparación o avisos a conductores. En carreteras indias detecta aproximadamente uno de cada cinco daños reales.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | RT-DETRv2 con backbone ResNet-18 (R18vd) y cabezas de clase nuevas |
| Parámetros totales | 20.112.132 (metadatos del Hub); 20.077.024 según la model card |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica; imagen RGB fija de 512x512 con valores en [0, 1] |
| Tipos de cuantización | ONNX con pesos en 16 bits (model.onnx, 40,5 MB); safetensors en el bloque principal de Transformers |
| Idiomas soportados | No aplica (modelo de visión); metadatos: en, hi |
| Licencia | CC BY-SA 4.0 (condición share-alike heredada de RDD2022) |
| Formato de pesos | safetensors (Transformers) y ONNX (navegador) |
| Salida | 300 cajas con puntuación para grieta longitudinal, grieta transversal, piel de cocodrilo y bache; sin NMS |
| Versión | v0.1.0 |
| Tamaño del repo | 0,1 GB |

## Arquitectura y entrenamiento
RT-DETRv2 es un transformer de detección de objetos sin NMS, que predice directamente un conjunto de 300 cajas mediante consultas aprendidas. La base es PekingU/rtdetr_v2_r18vd, preentrenada en COCO, sobre la que se sustituyeron las capas de clase para las cuatro categorías de daño vial. La entrada se estira a 512x512 y se normaliza a valores entre 0 y 1.

El entrenamiento usa el dataset RDD2022 (Arya et al., 2022, arXiv:2209.08538): 21.455 fotos de entrenamiento, 3.713 de validación y 5.757 de test, procedentes de India, Japón, Chequia, Noruega, Estados Unidos y China. Se excluyeron 1.533 imágenes casi duplicadas de alguna de test y se tomaron las etiquetas del archivo oficial de los autores (la copia dronefreak/RDD2022 del Hub tiene etiquetas incorrectas de baches). Se entrenó durante 4 épocas con una RTX 3050 Ti (4 GB) en fp16, batch 8 con dos pasos de acumulación de gradiente, AdamW (1e-4, y 1e-5 para el backbone) y planificador coseno, en 63 minutos. Se aplicaron aumentos de ventanas aleatorias, espejo horizontal y cambios ligeros de iluminación; el 80% de las fotos de entrenamiento contienen daños y el 20% son carreteras limpias. Se conservó la época con mejor mAP@0.5 en validación.

## Capacidades
- Detección de baches y tres tipos de grietas (longitudinal, transversal, piel de cocodrilo) en fotos RGB de carretera.
- Predicción end-to-end de 300 cajas con puntuación por clase, sin necesidad de supresión de no máximos.
- Exportación a ONNX para inferencia en navegador con pesos en 16 bits.
- Compatibilidad directa con Transformers vía `pipeline("object-detection")`.
- No dispone de generación de texto, tool calling, razonamiento multi-paso, agentes ni capacidades multimodales más allá de la entrada de imagen única.

## Casos de uso
- Práctica didáctica de detección de objetos: ciclo completo de sustitución de cabezas de clase sobre un detector preentrenado y ajuste con un dataset de dominio, reproducible en hardware de consumo.
- Estudio de sesgo geográfico en visión artificial: el propio autor lo propone para mostrar cómo varía el rendimiento entre India (mAP@0.5 de 0,179) y los otros cinco países del dataset (0,427).
- Demo web en navegador: el model.onnx de 40,5 MB permite inferencia cliente en el Space asociado al proyecto, sin servidor GPU.
- Prototipado de clasificación de fotos en campo con filtro grueso: descartar imágenes sin daño o priorizar revisiones manuales, siempre como herramienta de triaje y no como certificación.
- Benchmark interno de modelos pequeños: comparar SSDLite y RT-DETRv2 sobre el mismo split de RDD2022 para decidir cuál desplegar en un escenario dado.
- Investigación sobre calidad de etiquetado: el proyecto documenta el impacto de etiquetas inconsistentes y de duplicados casi idénticos en la métrica, útil como caso de estudio reproducible.

## Benchmarks y rendimiento
Resultados declarados por el autor (no verificados) sobre el split de test de RDD2022:

| Conjunto de test | Métrica | SSDLite | RT-DETRv2 |
|---|---|---|---|
| India (1.155 fotos) | mAP@0.5 | **0,208** (IC 0,175-0,260) | 0,179 (IC 0,162-0,204) |
| India | mAP@0.5:0.95 | **0,076** | 0,073 |
| India | AP@0.5 baches | 0,175 | **0,230** |
| India | AP@0.5 piel de cocodrilo | **0,488** | 0,353 |
| India | AP@0.5 grieta longitudinal | 0,089 | **0,119** |
| Otros cinco países (4.602 fotos) | mAP@0.5 | 0,297 (IC 0,279-0,313) | **0,427** (IC 0,409-0,446) |
| Otros cinco países | mAP@0.5:0.95 | 0,120 | **0,211** |
| CPU, ONNX, una foto, p95 | tiempo de inferencia | **35 ms** | 176 ms |

En India la diferencia entre ambos modelos no es concluyente según los intervalos de confianza. El test indio contiene solo 13 grietas transversales, por lo que esa clase no permite conclusiones.

## Requisitos de hardware
- VRAM estimada: 4 GB fueron suficientes en entrenamiento (fp16, batch 8 con acumulación) en una RTX 3050 Ti; en inferencia cabe holgadamente en cualquier GPU de consumo, incluidas integradas.
- GPU recomendadas: cualquiera con al menos 4 GB para reproducción del entrenamiento; para inferencia basta CPU.
- Inferencia en navegador con ONNX 16 bits; CPU con ONNX: 176 ms p95 por foto.
- Opciones de despliegue: Transformers (PyTorch), ONNX Runtime (CPU o navegador) y el Space de demonstración del proyecto; no se han publicado configuraciones específicas para vLLM, TGI o llama.cpp, que no aplican a un detector de este tipo.
- Throughput no disponible; el único dato de latencia publicado es el tiempo CPU con ONNX.

## Comparativa con modelos similares

| Modelo | Parámetros | Entrada | Licencia | mAP@0.5 India | mAP@0.5 otros | Notas |
|---|---|---|---|---|---|---|
| sadak-suraksha-rtdetr (este) | 20,1 M | 512x512 | CC BY-SA 4.0 | 0,179 | 0,427 | 176 ms p95 en CPU |
| sadak-suraksha-ssdlite | No disponible | No disponible | No disponible | 0,208 | 0,297 | 35 ms p95 en CPU |
| PekingU/rtdetr_v2_r18vd (base) | No disponible en la información | 512x512 | Apache-2.0 | No disponible (COCO) | No disponible (COCO) | Preentrenado en COCO; clase distinta de tareas |

No se han facilitado resultados de otros detectores de daño vial de terceros para comparar.

## Limitaciones y advertencias
- Bajo rendimiento en India: con un umbral de confianza del 45% detecta el 21% del daño total y el 21% de los baches, con un 42% de cajas correctas.
- Los baches pequeños son el caso más difícil: del quinto más pequeño (menos del 6% del ancho de la foto) detecta solo el 14%.
- Confunde sombras, zonas húmedas, líneas de carril desgastadas y rastros de gotas de aceite con daños.
- No aprendió carreteras mojadas: casi todas las fotos indias son de días secos y soleados.
- La representación de India se limita a Delhi, Gurugram y Haryana vistos desde un coche; faltan zonas de montaña, costeras y carreteras rurales.
- Etiquetado imperfecto: hay daños claros sin etiquetan y zonas agrietadas con varias cajas, lo que perjudica el entrenamiento y endurece la métrica.
- Puede haber imágenes de la misma carretera en ambos lados de los splits: se eliminaron duplicados cercanos pero no todos.
- Restricción de licencia: CC BY-SA 4.0 obliga a compartir trabajos derivados bajo la misma licencia y a citar el dataset RDD2022. El código del proyecto es MIT.
- Uso prohibido por el propio autor: inspección oficial de carreteras, planes de reparación, pagos a contratistas, seguros y avisos a conductores.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/ai-journey-india/sadak-suraksha-rtdetr
- Modelo base: https://huggingface.co/PekingU/rtdetr_v2_r18vd
- Modelo comparado (SSDLite): https://huggingface.co/ai-journey-india/sadak-suraksha-ssdlite
- Demo (Space): https://huggingface.co/spaces/ai-journey-india/sadak-suraksha
- Repositorio del proyecto: https://github.com/bhaveshvinodpatil20/ai-journey/tree/main/04-sadak-suraksha
- Notebook de evaluación: https://github.com/bhaveshvinodpatil20/ai-journey/blob/main/04-sadak-suraksha/notebooks/03_evaluation.ipynb
- Dataset RDD2022 (DOI): https://doi.org/10.6084/m9.figshare.21431547
- Artículo RDD2022: https://arxiv.org/abs/2209.08538
- Perfil de Raj Patil: https://github.com/rajpatil1390
- Perfil de Bhavesh Patil: https://github.com/bhaveshvinodpatil20
