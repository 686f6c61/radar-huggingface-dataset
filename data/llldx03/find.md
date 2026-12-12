# llldx03/FIND

## Resumen

FIND (Frequency Invariance Disentanglement) es un método de adaptación en tiempo de prueba (test-time adaptation, TTA) para detección de objetos 3D sobre nubes de puntos LiDAR, presentado en NeurIPS 2026. El repositorio `llldx03/FIND` no contiene un modelo de lenguaje ni un modelo generativo, sino los checkpoints preentrenados en el dominio fuente de un detector SECOND-IoU que sirven como punto de partida para el proceso de adaptación descrito en el artículo arXiv:2611.09170.

El problema que aborda es el desajuste de dominio (domain shift) que degrada a los detectores LiDAR cuando se despliegan en sensores, ciudades o condiciones meteorológicas distintas de las del entrenamiento. FIND propone desacoplar componentes invariantes y específicos de frecuencia para adaptar el detector en línea, sin etiquetas del dominio objetivo. Los checkpoints publicados cubren tres escenarios de adaptación: nuScenes a KITTI, Waymo a KITTI y KITTI a KITTI-C (variante con corrupciones).

Es relevante para investigadores en percepción 3D y conducción autónoma que quieran reproducir o comparar métodos de TTA, ya que proporciona los pesos fuente exactos usados en el artículo. El repositorio pesa 0,4 GB y la información pública disponible se limita a la model card y al código del proyecto; no se detallan hiperparámetros de entrenamiento ni resultados numéricos en la información proporcionada.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Detector LiDAR 3D SECOND-IoU (checkpoints fuente para adaptación) |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de percepción 3D, no de lenguaje) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no aplica (entrada: nubes de puntos LiDAR) |
| Licencia | no disponible |
| Formato de pesos | `.pth` (PyTorch) |

## Arquitectura y entrenamiento

Los checkpoints corresponden a un detector SECOND-IoU, una arquitectura de detección 3D sobre nubes de puntos basada en voxelización dispersa y redes convolucionales 3D con cabecera de anclas, ampliamente usada como baseline en KITTI y nuScenes. El repositorio publica tres pesos preentrenados en el dominio fuente: `n2k.pth` (entrenado en nuScenes), `w2k.pth` (entrenado en Waymo) y `k2c.pth` (entrenado en KITTI). Cada uno se emplea como inicialización para la tarea de adaptación indicada en la model card.

El método FIND, descrito en el artículo, se basa en desacoplar invarianza y especificidad de frecuencia para la adaptación en tiempo de prueba. La model card menciona que el flujo de trabajo requiere calcular estadísticas espectrales del dominio fuente y ejecutar adaptación en línea, pero no se especifican el número de tokens, la composición del dataset, ni si hubo etapas de RLHF/DPO (no aplicables en este dominio). Tampoco se detallan innovaciones de decodificación o atención, al no tratarse de un transformer de lenguaje.

## Capacidades

- Detección de objetos 3D (coches, peatones, ciclistas y otras clases) sobre nubes de puntos LiDAR.
- Adaptación en tiempo de prueba sin etiquetas del dominio objetivo (online TTA).
- Transferencia entre dominios: nuScenes a KITTI, Waymo a KITTI y KITTI a KITTI-C.
- Robustez frente a corrupciones del sensor modeladas en KITTI-C.
- Integración con el código de FIND para reproducir los experimentos del artículo.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües; no es un modelo de lenguaje.

## Casos de uso

- Reproducción de experimentos de TTA: cargar `n2k.pth` en el codebase de FIND para replicar la adaptación nuScenes a KITTI y comparar con los resultados del artículo.
- Evaluación de robustez ante corrupciones: usar `k2c.pth` para estudiar la degradación y recuperación del detector en KITTI-C con distintos tipos de corrupción LiDAR.
- Benchmarking de métodos de adaptación: emplear los checkpoints fuente como baseline fijo al comparar nuevas técnicas de TTA en detección 3D.
- Transferencia entre sensores y ciudades: adaptar un detector entrenado en Waymo (`w2k.pth`) a datos de KITTI para analizar el impacto del cambio de sensor y geografía.
- Investigación en percepción para conducción autónoma: validar pipelines de detección 3D en dominios no vistos sin coste de reetiquetado.
- Docencia y formación: usar los tres checkpoints como material práctico para explicar domain shift y adaptación en línea en cursos de visión 3D.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card remite al artículo arXiv:2611.09170 y al README de GitHub para los resultados experimentales, pero no incluye tablas numéricas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el tamaño del repositorio (0,4 GB) sugiere que los pesos caben holgadamente en GPU de consumo, pero no se especifica el consumo en ejecución.
- GPU recomendadas: no disponible en la información proporcionada; SECOND-IoU se ha ejecutado históricamente en GPUs tipo RTX 2080 Ti, RTX 3090, A100.
- Compatibilidad con GPU de consumo: probable por el tamaño de los pesos, aunque no confirmado.
- Opciones de despliegue: el codebase propio de FIND en GitHub; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Dominio | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FIND (este repo) | SECOND-IoU + TTA | LiDAR 3D | no aplica | no disponible | Hugging Face + GitHub |
| SECOND-IoU original | Detector 3D | LiDAR 3D | no aplica | según implementación (OpenPCDet) | Código abierto |
| Otros métodos TTA LiDAR | no disponible | LiDAR 3D | no aplica | no disponible | no disponible |

No se dispone de datos comparativos de rendimiento en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no admite prompts de texto, tool calling ni generación.
- La licencia no está especificada; debe consultarse el repositorio de GitHub antes de cualquier uso comercial.
- Los checkpoints están pensados exclusivamente como punto de partida para la adaptación con FIND; su uso directo fuera de ese pipeline puede dar resultados subóptimos.
- Solo cubre tres pares de dominios (nuScenes→KITTI, Waymo→KITTI, KITTI→KITTI-C); no se garantiza generalización a otros sensores o datasets.
- No se documentan sesgos, tasas de alucinación ni métricas de error en la información disponible.
- El repositorio tiene 0 descargas y 1 like, lo que indica una validación comunitaria muy limitada.
- Requiere seguir el README de GitHub para instalación, preparación de datos y estadísticas espectrales; la model card por sí sola no es suficiente para reproducir los resultados.

## Enlaces

- Hugging Face: https://huggingface.co/llldx03/FIND
- Artículo: https://arxiv.org/abs/2611.09170
- Código: https://github.com/llldx03/FIND
- README del código: https://github.com/llldx03/FIND#readme
