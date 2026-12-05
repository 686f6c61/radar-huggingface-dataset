# canvit/canvitb16-add-vpe-detect-g128px-s512px-coco-from-archctrl-2026-07-27-nnx

## Resumen

CanViT-B con cabeza CenterNet es un detector de objetos COCO 2017 construido sobre CanViT (Canvas Vision Transformer), un modelo de visión activa presentado en NeurIPS 2026 por Yohaï-Eliel Berreby, Sabrina Du, Audrey Durand y B. Suresh Krishna. A diferencia de un ViT convencional que procesa la imagen completa de una vez, CanViT percibe la escena mediante una secuencia de "glimpses" (vistas parciales) y acumula la información en un lienzo (canvas) de memoria de 32 × 32 celdas, emitiendo predicciones de cajas tras cada glimpse.

Este checkpoint concreto parte del modelo preentrenado por destilación desde DINOv3 (variante `archctrl`, resolución de escena 512 px, glimpse de 128 px, preentrenado en ImageNet-1k) y se afina de extremo a extremo para detección sobre COCO train2017. La arquitectura es un transformer de visión con 97,5 millones de parámetros totales, licencia MIT y pesos en safetensors para el ecosistema JAX/Flax NNX (librería `canvit-nnx`).

Su relevancia radica en que explora un paradigma de visión activa con cómputo adaptativo: el rendimiento en AP mejora de forma monótona con el número de glimpses (0,1201 AP con 0 glimpses hasta 0,1902 AP con 4), lo que permite ajustar el coste computacional a la precisión requerida en tiempo de inferencia. No es un detector de propósito general competitivo con los detectores densos modernos, sino una pieza de investigación sobre modelos fundacionales de visión activa.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Canvas Vision Transformer (ViT-B/16) con cabeza CenterNet y memoria canvas 32 × 32 |
| Parámetros totales | 97.545.684 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; escenas de 512 px, glimpses de 128 px, canvas de 32 × 32 |
| Tipos de cuantización | no disponible (pesos safetensors en precisión de entrenamiento) |
| Idiomas soportados | no aplica (modelo de visión; sin capacidades de texto) |
| Licencia | MIT (preentrenamiento por destilación desde DINOv3, sujeto a la DINOv3 License) |
| Formato de pesos | safetensors (JAX/Flax NNX) |

## Arquitectura y entrenamiento

CanViT es un transformer de visión de tipo ViT-B/16 que recibe glimpses de 128 × 128 px extraídos de una escena de 512 × 512 px en viewpoints seleccionados por una política. Cada glimpse se codifica y se integra en un canvas de memoria de 32 × 32 celdas que representa la escena completa; sobre ese canvas se aplica una cabeza CenterNet que produce mapas de calor, tamaños y offsets, decodificados a cajas normalizadas (ymin, xmin, ymax, xmax) con puntuaciones y las 80 clases de COCO. El modelo mantiene un estado recurrente (`init_state`) que se actualiza glimpse a glimpse, de modo que las predicciones se refinan de forma iterativa.

El preentrenamiento se realizó por destilación desde DINOv3 sobre ImageNet-1k con la configuración `archctrl` (control arquitectónico del paper). El afinamiento para detección usa COCO train2017 con 256 escenas por paso, 5 glimpses por rollout y la política coarse-to-fine (C2F); el checkpoint publicado corresponde al paso 16.000 de 92.411, por lo que el entrenamiento no está completado. La receta exacta se documenta en `provenance.json` del repositorio. La innovación técnica principal es el bucle de visión activa: la política selecciona dónde mirar y el canvas acumula evidencia, lo que permite un compromiso explícito entre número de glimpses y precisión.

## Capacidades

- Detección de objetos en 80 clases COCO sobre escenas de 512 × 512 px.
- Predicción iterativa de cajas tras cada glimpse, con refinamiento progresivo de las detecciones.
- Visión activa: selección de viewpoints mediante la política coarse-to-fine incluida en la librería.
- Estado recurrente de escena (canvas 32 × 32) que integra información de múltiples vistas parciales.
- Salida decodificable a cajas normalizadas con puntuaciones y índices de clase COCO.
- No soporta tool calling, agentes de texto, generación de lenguaje ni capacidades multilingües: es un modelo exclusivamente visual.
- No dispone de modo de razonamiento textual ni de etiquetas think.

## Casos de uso

- Investigación en visión activa: reproducción de los experimentos del paper (curvas AP por timestep con política C2F) usando `python -m canvit_nnx.detect.evaluate` sobre COCO val2017.
- Detección con presupuesto de cómputo ajustable: en entornos con recursos limitados se pueden usar 0 o 1 glimpses (AP 0,1201 / 0,1441) y aumentar el número cuando la latencia lo permita (hasta 0,1902 AP con 4).
- Prototipado de sistemas de percepción con fóvea: aplicaciones de robótica o visión embarcada donde solo se muestrea una región de la escena por paso y se mantiene memoria del entorno.
- Base para fine-tuning en dominios específicos: al ser un backbone ViT-B/16 preentrenado por destilación de DINOv3 con licencia MIT, sirve como punto de partida para detectores en datasets propios.
- Docencia y divulgación: ejemplo ejecutable en JAX/Flax NNX de un pipeline completo de detección con estado recurrente y política de muestreo.
- Comparación de políticas de muestreo: evaluación de políticas alternativas de selección de viewpoints frente a coarse-to-fine usando el mismo detector y canvas.

## Benchmarks y rendimiento

COCO val2017 (5.000 imágenes), política C2F, medias sobre 5 sorteos independientes de viewpoints, con intervalos bootstrap del 95 %:

| Glimpse | AP | AP50 | AP75 |
|---|---|---|---|
| 0 | 0,1201 | 0,2445 | 0,1071 |
| 1 | 0,1441 [0,1432, 0,1450] | 0,2823 [0,2805, 0,2841] | 0,1330 [0,1320, 0,1339] |
| 2 | 0,1616 [0,1610, 0,1622] | 0,3114 [0,3102, 0,3127] | 0,1505 [0,1496, 0,1512] |
| 3 | 0,1767 [0,1761, 0,1773] | 0,3376 [0,3366, 0,3388] | 0,1657 [0,1648, 0,1666] |
| 4 | 0,1902 [0,1899, 0,1904] | 0,3606 [0,3596, 0,3615] | 0,1807 [0,1799, 0,1814] |

Estos valores coinciden con la fila "CanViT-B (architecture control)" de la tabla "COCO val2017 AP by timestep, C2F policy" del apéndice de detección del paper. No se han publicado en la información disponible resultados de MMLU, HumanEval, GSM8K ni de otros benchmarks de lenguaje, que no aplican a este modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 97,5 M de parámetros en safetensors (repo de 0,4 GB) el modelo cabe holgadamente en GPUs de consumo, pero el consumo real depende del backend JAX y del tamaño de lote.
- GPU recomendadas: cualquier GPU compatible con JAX/CUDA; para evaluación completa sobre COCO val2017 conviene una GPU de datacenter (A100, H100) por throughput, aunque no se publican cifras.
- Cabe en GPU de consumo: sí, por tamaño de parámetros (menos de 100 M), si bien no se documentan requisitos mínimos ni GPUs concretas verificadas.
- Opciones de despliegue: JAX/Flax NNX mediante la librería `canvit-nnx` (`uv add canvit-nnx`); para evaluación, `canvit-nnx[train]`. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este modelo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CanViT-B CenterNet (este) | 97,5 M | escena 512 px, glimpse 128 px, canvas 32 × 32 | 0,1902 AP COCO val2017 con 4 glimpses | MIT (con caveat DINOv3) | Hugging Face, JAX/Flax NNX |
| DINOv3 (backbone del preentrenamiento) | no disponible en la información | no disponible | no disponible | DINOv3 License | GitHub de Meta |
| Detectores densos COCO (p. ej. Faster R-CNN, YOLO) | no disponible en la información | imagen completa | no disponible en la información | varía | amplia |

No se dispone en la información proporcionada de cifras comparables de otros detectores sobre COCO val2017 ni de sus especificaciones, por lo que la comparación cuantitativa queda como "no disponible".

## Limitaciones y advertencias

- Checkpoint intermedio: corresponde al paso 16.000 de 92.411 del entrenamiento de detección, por lo que el rendimiento publicado no refleja el modelo totalmente entrenado.
- Precisión modesta: 0,1902 AP con 4 glimpses está muy por debajo de los detectores densos modernos; no es adecuado como detector de producción de propósito general.
- Dependencia de la política de muestreo: los resultados se obtienen con la política coarse-to-fine y varían con el sorteo de viewpoints (de ahí los intervalos de confianza); otras políticas pueden degradar el AP.
- Resolución fija: escenas de 512 px y glimpses de 128 px; no se documenta comportamiento con otras geometrías.
- Sesgos: no se documentan análisis de sesgo; al entrenarse en COCO y destilarse de DINOv3, hereda los sesgos de esos datos y del modelo profesor.
- Riesgo de alucinación: propio de un detector, se traduce en falsos positivos y cajas mal localizadas, especialmente con pocos glimpses.
- Licencia: el checkpoint es MIT, pero el preentrenamiento destila de DINOv3, liberado bajo la DINOv3 License; conviene revisar esa licencia antes de un uso comercial del backbone.
- Ecosistema restringido: requiere JAX/Flax NNX y la librería `canvit-nnx`; no hay pesos GGUF ni soporte en runtimes de inferencia convencionales.
- Idiomas: no aplica; el modelo no procesa texto.

## Enlaces

- Hugging Face: https://huggingface.co/canvit/canvitb16-add-vpe-detect-g128px-s512px-coco-from-archctrl-2026-07-27-nnx
- Modelo base (preentrenado): https://huggingface.co/canvit/canvitb16-add-vpe-pretrain-g128px-s512px-in1k-dv3b16-archctrl-2026-07-26-nnx
- Paper (NeurIPS 2026, OpenReview): https://openreview.net/forum?id=cnV9GA4pKU
- arXiv: https://arxiv.org/abs/2603.22570
- Código: https://github.com/m2b3/CanViT
- Documentación de evaluación de detección: https://github.com/m2b3/CanViT/blob/main/canvit-nnx/canvit_nnx/detect/README.md
- Página del proyecto: https://m2b3.github.io/CanViT/
- Todos los checkpoints: https://huggingface.co/canvit
- DINOv3 (modelo profesor): https://github.com/facebookresearch/dinov3
- Licencia DINOv3: https://github.com/facebookresearch/dinov3/blob/main/LICENSE.md
