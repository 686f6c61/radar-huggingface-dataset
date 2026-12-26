# jibaoyuan/GenRe-Models

## Resumen
GenRe-Models es un paquete de pesos preentrenados para robótica desarrollado por el usuario jibaoyuan, centrado en la evaluación y reordenación (*reranking*) de calidad de agarres 6-DoF. No es un modelo de lenguaje: agrupa un conjunto de puntuadores neuronales (*scorers*) que estiman la calidad de un agarre candidato a partir de datos de nube de puntos, y cuyo objetivo es filtrar y reordenar propuestas generadas por algoritmos de generación de agarres antes de ejecutar el agarre en un robot real.

El repositorio distribuye 46 *checkpoints* preentrenados (unos 598,74 MiB en total): 36 de protocolo `generalist` (18 puntuadores × las cámaras RealSense y Kinect) y 10 de protocolo `zeroshot` (5 puntuadores × RealSense y Kinect). Los modelos se entrenaron sobre datos de GraspNet-1Billion y la implementación de referencia se asocia a GE-HGN (Graph Neural Network heterogénea orientada a agarres).

Su relevancia radica en que ofrece, empaquetado y con una CLI propia (`genre fetch`), un conjunto amplio de evaluadores de agarre comparables entre sí y disponibles para dos protocolos de cámara, lo que permite reproducir y comparar métodos de *reranking* sin entrenar desde cero. El tamaño reducido de cada checkpoint (desde ~478 KiB hasta ~154 MiB) facilita el despliegue en sistemas embebidos ligados a robots con sensores RGB-D.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal (grafo/point cloud; el repositorio cita GE-HGN, Graph Neural Network heterogénea) |
| Parametros totales | No disponible (tamaños por checkpoint entre 478 KiB y 154 MiB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (no es un modelo de lenguaje) |
| Tipos de cuantizacion | No disponible (pesos PyTorch `.pt` en precisión de entrenamiento) |
| Idiomas soportados | Inglés (documentación); la tarea es espacial/robótica, no lingüística |
| Licencia | mitnc-1.0 (LicenseRef-MITNC-1.0, licencia personalizada «other») |
| Formato de pesos | PyTorch (`.pt`) |
| Framework | PyTorch |
| Protocolos | `generalist` (36 checkpoints) y `zeroshot` (10 checkpoints) |
| Sensores soportados | RealSense y Kinect (RGB-D / nube de puntos) |
| Tarea | Evaluación y reranking de calidad de agarres 6-DoF |
| Dataset | GraspNet-1Billion |
| Tamaño total del repo | 598,74 MiB (46 checkpoints) |

## Arquitectura y entrenamiento
Cada checkpoint corresponde a un puntuador de calidad de agarres 6-DoF que recibe información geométrica (nubes de puntos o grafos de puntos del objeto/escena) y una pose de agarre candidata, y produce una puntuación que refleja la probabilidad de éxito del agarre. El paquete cubre 18 familias de puntuadores distintas (`edge_grasp`, `gehgn`, `generalizing_grasp`, `giga`, `gpd`, `gpnet`, `grare`, `graspgen`, `gtg2`, `l2g`, `mscq_opnet`, `neugraspnet`, `pointnetgpd`, `regnet`, `se3_dif`, `sixdof_graspnet` y otras), algunas de ellas con arquitecturas basadas en redes sobre grafos (GE-HGN) y otras en redes tipo PointNet/PointNet++ o modelos generativos de agarre.

El entrenamiento se realizó sobre GraspNet-1Billion, con ejecuciones de 80 épocas por combinación de modelo y cámara (`*_rs_80ep` para RealSense y `*_kn_80ep` para Kinect). Existe un protocolo `generalist` (entrenamiento generalista sobre el dataset) y un protocolo `zeroshot` (evaluación sin ajuste al objeto). Un detalle relevante: el checkpoint `pointnetgpd_kinect_generalist.pt` usa pesos con BatchNorm recalibrado (`final_bn_recal.pt`), mientras que los otros 45 provienen de `final.pt`. No se documentan en la información disponible detalles sobre funciones de pérdida, aumentos de datos, ni uso de RLHF/DPO (no aplica al ser modelos no lingüísticos).

## Capacidades
- Evaluación de calidad de agarres 6-DoF a partir de geometría (nube de puntos) y poses candidatas.
- Reranking de propuestas de agarre generadas por otros métodos (GraspNet, GPD, etc.).
- Funcionamiento en dos protocolos: `generalist` (requiere entrenamiento/ajuste) y `zeroshot` (sin ajuste al objeto).
- Compatibilidad con dos pipelines de sensor: RealSense y Kinect.
- 18 puntuadores distintos comparables entre sí para *ensembling* o selección de modelo.
- Salida numérica escalar por agarre (puntuación de calidad), apta para filtrado por umbral.
- Ejecución en CPU o GPU con PyTorch (no requiere GPU dedicada para inferencia individual).
- CLI `genre fetch` para descarga selectiva por modelo, cámara y protocolo.
- No soporta generación de texto, código, visión genérica, tool calling ni agentes: su dominio es exclusivamente robótico.

## Casos de uso
- **Reranking de agarres en robot de manipulación**: tras generar N agarres candidatos con un método como GraspNet, se puntúan con un checkpoint GenRe y se ejecuta el de mayor puntuación. Es el uso principal y está directamente soportado por el diseño del repositorio.
- **Selección de puntuador por sensor**: en una celda con RealSense se usan los pesos `*_realsense_*` y en una con Kinect los `*_kinect_*`, evitando el desajuste de dominio por ruido y sesgo del sensor.
- **Evaluación *zero-shot* de generalización**: con los checkpoints `zeroshot` se puede medir si un puntuador transfiere a objetos no vistos sin reentrenar, útil para *benchmarking* académico.
- **Ensemble de puntuadores**: combinar las salidas de varios de los 18 modelos (p. ej. `gehgn`, `graspgen`, `gpd`) para reducir falsos positivos en la selección de agarre antes de la ejecución física.
- **Validación offline de pipelines de agarre**: integrar los puntuadores en un script de evaluación sobre GraspNet-1Billion para comparar variantes de generador de agarres sin tocar el robot.
- **Despliegue en brazos colaborativos con cómputo limitado**: los checkpoints más pequeños (`gtg2` ~478 KiB, `grare` ~1,6 MiB) caben en memoria de un ordenador de borde o Raspberry Pi/Jetson Nano y permiten filtrar agarres en tiempo real.
- **Investigación reproducible**: el repositorio cita arXiv:2612.38039 y publica la tabla completa de *checkpoints*, lo que facilita reproducir experimentos y comparar métodos de *grasp reranking*.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas de tasa de éxito de agarre, precisión de *ranking* ni comparaciones cuantitativas con otros métodos; únicamente enumera los 46 checkpoints con sus tamaños, número de claves de estado y origen.

## Requisitos de hardware
- VRAM estimada: no disponible de forma explícita, pero por los tamaños de checkpoint (de ~0,5 MiB a ~154 MiB) la inferencia cabe holgadamente en menos de 1 GB de VRAM incluso el modelo más grande (`graspgen`).
- GPU recomendadas: cualquiera con CUDA ≥ 2 GB (GTX 1060, RTX 3060, RTX 4090, A100, H100); no se requiere GPU de datacenter.
- Cabe en GPU *consumer*: sí, todos los checkpoints caben en cualquier GPU moderna de consumo e incluso en muchas iGPU; también en CPU.
- Opciones de despliegue: PyTorch nativo (carga directa con `torch.load`), o exportación a ONNX/TorchScript si el pipeline lo requiere. No se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI (son motores para modelos de lenguaje, no aplicables aquí).
- Latencia y throughput: no disponibles; dependen del tamaño de la nube de puntos y del modelo. Los modelos de ~0,5–6 MiB deberían puntuar decenas de agarres por segundo en GPU moderna, pero no hay cifras publicadas.
- Almacenamiento: 598,74 MiB para el conjunto completo; se puede descargar solo lo necesario con la CLI.

## Comparativa con modelos similares

| Modelo | Tipo | Tamaño aprox. | Sensores | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GenRe-Models (este repo) | 46 checkpoints de reranking de agarre | 598,74 MiB total (478 KiB–154 MiB por ckpt) | RealSense, Kinect | mitnc-1.0 (other) | Hugging Face, PyTorch |
| GraspNet-1Billion (baseline de referencia) | Generador de agarres 6-DoF | No disponible en la ficha | RealSense | Licencia académica | Código público |
| PointNetGPD | Puntuador de agarre | Incluido en este repo (~6,27 MiB por ckpt) | RealSense, Kinect | MIT (original) | Repo propia + este repo |
| GPD (Grasp Pose Detection) | Puntuador/generador | Incluido aquí (~14,10 MiB) | RealSense, Kinect | MIT (original) | Repo propia + este repo |

No se dispone de cifras de rendimiento comparado para otros métodos en la información proporcionada; la comparativa se limita a aspectos de tamaño, sensores y licencia.

## Limitaciones y advertencias
- **Licencia no estándar**: la licencia `mitnc-1.0` (LicenseRef-MITNC-1.0) es personalizada y no queda claro si permite uso comercial sin restricciones; hay que leer `LICENSE` antes de desplegar en producción.
- **Dominio estrecho**: son puntuadores geométricos de agarre; no sirven para tareas de visión general, lenguaje ni razonamiento. Aplicarlos fuera de robótica de manipulación no tiene sentido.
- **Dependencia del sensor**: los pesos son específicos de RealSense o Kinect; usarlos con otro sensor introduce *domain shift* no evaluado.
- **Entrenamiento sobre un único dataset**: GraspNet-1Billion; la generalización a escenas fuera de distribución (objetos deformables, transparentes, reflexivos) no está cuantificada.
- **Checkpoint con tratamiento especial**: `pointnetgpd_kinect_generalist.pt` usa pesos con BatchNorm recalibrado, lo cual puede afectar a comparaciones estrictas entre protocolos.
- **Sin métricas publicadas**: no hay benchmarks en la model card; cualquier afirmación de rendimiento requiere evaluación propia sobre el dataset o con el robot.
- **Riesgo de alucinación**: no aplica en sentido lingüístico, pero sí existe riesgo de falsos positivos en la puntuación de agarres, con el consiguiente fallo físico en el robot.
- **Idioma**: documentación y etiquetas en inglés; no hay soporte multilingüe ni es relevante para la tarea.
- **Repositorio con actividad muy baja**: 0 descargas y 0 *likes* en el momento de la consulta, por lo que no hay evidencia comunitaria de uso en producción.

## Enlaces
- Hugging Face: https://huggingface.co/jibaoyuan/GenRe-Models
- Paper citado (arXiv): https://arxiv.org/abs/2612.38039
- Dataset GraspNet-1Billion: no disponible como enlace directo en la información proporcionada
- Repositorio de código o CLI `genre`: no disponible como enlace directo en la información proporcionada (la model card menciona la CLI `genre fetch` sin URL)
