# luisagreda-aidev/zenith-3d

## Resumen

Zenith-3D es una familia de modelos fundacionales de clasificación de imagen médica 3D desarrollada por Luis Eduardo Agreda González (1Quant Labs, Caracas), publicada en el repositorio `luisagreda-aidev/zenith-3d` de Hugging Face. El objetivo declarado es ofrecer modelos de clasificación volumétrica en 3D con un presupuesto de parámetros extremadamente reducido (entre 27K y 100K parámetros en el backbone), pensados para despliegue en CPU sin GPU y para dispositivos de borde en entornos clínicos.

La propuesta técnica combina una arquitectura de "celdas algebraicas duales voxel-superficie" (voxel y nube de puntos de superficie derivada de Sobel), redes con bucles (looped networks), álgebra de Clifford y geometría tropical, junto con una capa de verificación formal en Lean 4 (187 teoremas públicos, 208 totales, sin `sorry`). El entrenamiento se realiza sobre las seis modalidades clínicas de MedMNIST3D (Organ, Nodule, Fracture, Adrenal, Vessel, Synapse) con resolución progresiva de 28³ a 64³.

Su relevancia actual radica en la combinación de tres factores poco habituales: tamaño sub-100KB en cuantización INT8, artefactos ONNX ejecutables en CPU con latencias de milisegundos, y certificados de verificación formal. No obstante, conviene señalar que el repositorio tiene un tamaño de 0.0 GB, 51 descargas y 2 likes en el momento de la consulta, y que los resultados reportados proceden exclusivamente de la model card del autor, sin replicación independiente conocida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Backbone 3D de celdas algebraicas duales voxel-superficie con looped networks, algebra de Clifford y geometria tropical; verificacion formal en Lean 4 |
| Parametros totales | 27.423 (Nano, 11 clases) / 100.549 (Frontier, 11 clases); variantes ONNX de 20.491 a 104.122 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de clasificacion de imagen, no de lenguaje) |
| Tipos de cuantizacion | FP32, INT8 dinamico (ONNX); pesos en safetensors y .pt |
| Idiomas soportados | en (etiqueta de idioma del repo; el modelo no procesa texto) |
| Licencia | MIT |
| Formato de pesos | safetensors, .pt (PyTorch), ONNX (FP32 e INT8 dinamico, comprimidos .gz) |

## Arquitectura y entrenamiento

La arquitectura descrita en la model card se aparta del transformer convencional: se trata de un modelo de visión 3D que procesa simultáneamente un volumen voxelizado (`[1, 1, 64, 64, 64]` en float32) y una nube de puntos de superficie Sobel (`[1, 384, 8]`). Sobre esa doble representación se aplican "celdas algebraicas duales voxel-superficie", con filtros espectrales de Chebyshev acotados, grafos k-NN sin auto-lazos y redes con bucles (looped networks). El uso de álgebra de Clifford y geometría tropical se menciona como ingrediente matemático del diseño, aunque la model card no detalla la formulación completa.

El entrenamiento se realiza estrictamente sobre los splits `train` oficiales de las seis modalidades de MedMNIST3D (Organ, Nodule, Fracture, Adrenal, Vessel, Synapse) con un esquema multigrid progresivo de 28³ a 64³. Se publican checkpoints fundacionales multi-modalidad, seis checkpoints especialistas afinados por tarea (con 3 semillas) y un ablation emparejado `ConvNeXt3D-100K` de 101.267 parámetros. No se indica en la información disponible el número de tokens, épocas, composición exacta del dataset ni si hubo RLHF/DPO (no aplica a un modelo de clasificación). La innovación destacada es la verificación formal en Lean 4.36.0: 187 teoremas públicos de 208 totales, sin `sorry` ni axiomas personalizados, que certifican coordenadas voxel antípodas, filtros de Chebyshev acotados y grafos k-NN sin auto-lazos.

## Capacidades

- Clasificación de imagen médica 3D en seis modalidades clínicas de MedMNIST3D (Organ, Nodule, Fracture, Adrenal, Vessel, Synapse).
- Clasificación multi-clase (11 clases en el checkpoint Organ, según el ejemplo de inferencia).
- Aprendizaje fundacional multi-modalidad: un único backbone compartido preentrenado en las seis modalidades, con evaluación zero-shot 1-for-6.
- Afinamiento por especialista: checkpoints especialistas publicados para cada una de las seis tareas.
- Inferencia en CPU sin GPU mediante ONNX Runtime (FP32 e INT8 dinámico).
- Cuantización INT8 dinámica con compresión de artefactos a decenas o centenas de KB.
- Verificación formal de propiedades matemáticas del modelo en Lean 4.
- No soporta generación de texto, tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un clasificador de imagen, no un modelo de lenguaje.

## Casos de uso

- Triaje de volumen abdominal en entornos sin GPU: el modelo Organ puede clasificar volúmenes 64³ en CPU a 64.5 FPS (variante Nano INT8), lo que permite procesar lotes completos de estudios en un portátil o un puesto clínico sin acelerador.
- Despliegue en dispositivos de borde en radiología: con artefactos INT8 de 68.8 KB a 69.1 KB comprimidos, el modelo cabe en memoria de microcontroladores o equipos embebidos y puede integrarse en un flujo OTA de actualización de modelos.
- Clasificación de nódulos y fracturas como segundo lector: los checkpoints especialistas de Nodule y Fracture permiten añadir una señal de alerta automática en pipelines PACS para priorizar revisiones.
- Prototipado rápido de investigación en MedMNIST3D: el checkpoint fundacional zero-shot 1-for-6 (AUC 0.8731 en Frontier) sirve como línea base reproducible para comparar métodos de clasificación volumétrica.
- Validación de pipelines de cuantización: los pares FP32/INT8 publicados con métricas de similitud coseno (0.9997-0.9999) y Top-1 permiten auditar el impacto de la cuantización antes de desplegar.
- Educación y demostración de verificación formal aplicada a IA médica: los 187 teoremas Lean 4 y el ablation `ConvNeXt3D-100K` permiten estudiar cómo se combina verificación formal con modelos de visión 3D.
- Selección de arquitectura en entornos con restricciones de memoria: la comparativa publicada frente a `ResNet-50 3D` (46.2M parámetros) con compresión de 443x a 2.534x facilita decisiones de diseño en sistemas empotrados.

## Benchmarks y rendimiento

Resultados reportados por el autor en la model card (MedMNIST3D, resolución 64³):

| Modelo | Parametros backbone | Zero-shot 1-for-6 AUC | Especialista 6/6 AUC medio | Especialista 6/6 ACC medio | ECE |
|---|---:|---:|---:|---:|---:|
| Zenith-3D Frontier | 100.549 | 0.8731 | 0.8880 | 80.91% | 0.0914 |
| Zenith-3D Nano | 27.423 | 0.8553 | 0.8841 | 80.10% | 0.1156 |
| ConvNeXt3D-100K (ablation) | 101.267 | 0.7588 | 0.8171 | 76.70% | 0.1173 |

Rendimiento en CPU sin GPU (Windows 11, 12 núcleos lógicos, ONNX Runtime 1.32.0, B=1, 32 volúmenes OrganMNIST3D):

| Artefacto ONNX | Parametros | Latencia FP32 | Throughput FP32 | INT8 gzip | Coseno INT8 / Top-1 |
|---|---:|---:|---:|---:|---:|
| nano_v2_organ28_int8_dyn | 20.491 | 0.12 ms | 8.088,8 FPS | 22.3 KB | 0.9997 / 96.9% |
| zenith3d_nano_organ28_int8_dyn | 29.214 | 9.11 ms | 109.8 FPS | 68.8 KB | 0.9998 / 96.9% |
| zenith3d_nano_64_organ64_int8_dyn | 29.214 | 15.51 ms | 64.5 FPS | 69.1 KB | 0.9997 / 100.0% |
| zenith3d_frontier_organ28_int8_dyn | 104.122 | 23.66 ms | 42.3 FPS | 154.6 KB | 0.9999 / 96.9% |
| zenith3d_frontier_64_organ64_int8_dyn | 104.122 | 42.57 ms | 23.5 FPS | 153.5 KB | 0.9998 / 100.0% |

No se han publicado resultados de benchmarks independientes en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible como dato explícito; por el tamaño de los pesos (decenas de KB en INT8, hasta ~410 KB en FP32), la huella en memoria es mínima y no requiere GPU.
- GPU recomendadas: no aplica; el diseño está orientado a CPU. Cualquier GPU moderna puede ejecutar los artefactos ONNX, pero no es el escenario objetivo.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer e incluso en CPU de portátil; el benchmark de referencia se ejecutó en un portátil Windows 11 con CPU Intel de 12 hilos lógicos y cero GPU.
- Opciones de despliegue: ONNX Runtime (CPUExecutionProvider), PyTorch (safetensors y .pt), y exportación a otros runtimes compatibles con ONNX. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un clasificador de imagen).
- Latencia y throughput estimados: 0.12 ms a 42.57 ms por volumen según variante y resolución (28³ o 64³), con 8.088,8 FPS en la variante más pequeña y 23.5 FPS en la Frontier a 64³, siempre en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento (6/6 ACC) | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| Zenith-3D Frontier | 100.549 | Volumen 64³ + nube de puntos | 80.91% | MIT | Hugging Face + GitHub |
| Zenith-3D Nano | 27.423 | Volumen 64³ + nube de puntos | 80.10% | MIT | Hugging Face + GitHub |
| ConvNeXt3D-100K (ablation del autor) | 101.267 | Volumen 64³ | 76.70% | MIT | Incluido en el repo |
| ResNet-50 3D (referencia citada) | 46.2M | Volumen 3D | no disponible | no disponible | no disponible |

La model card cita `ResNet-50 3D` de 46.2M parámetros como referencia de compresión, pero no aporta sus métricas de rendimiento en la información disponible. No se han identificado otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles explícitamente; el entrenamiento se limita a MedMNIST3D, un dataset de investigación con clases y distribuciones acotadas, por lo que la generalización a datos clínicos reales es incierta.
- Riesgo de alucinación: no aplica en el sentido de generación de texto, pero sí existe riesgo de clasificación errónea; el ECE reportado (0.0914-0.1173) indica una calibración moderada, no perfecta.
- Limitaciones de contexto o idioma: el modelo no procesa texto ni lenguaje natural; la etiqueta `en` del repo es informativa y no implica capacidades multilingües.
- Restricciones de licencia: licencia MIT, permisiva para uso comercial, pero al tratarse de un modelo médico conviene revisar requisitos regulatorios (por ejemplo, marcado CE o aprobación FDA) antes de cualquier uso clínico real.
- Caveat importante para producción: los resultados proceden únicamente de la model card del autor, sin replicación independiente conocida; el repositorio tiene 51 descargas y 2 likes, y el tamaño reportado es 0.0 GB, lo que sugiere que los artefactos pueden no estar completamente alojados o que las métricas no han sido auditadas por terceros.
- La verificación formal en Lean 4 certifica propiedades matemáticas del diseño (coordenadas, filtros, grafos), no la corrección clínica ni el rendimiento del modelo.
- El uso de álgebra de Clifford, geometría tropical y looped networks no está acompañado de una descripción reproducible completa en la información disponible; la reproducibilidad independiente queda por verificar.

## Enlaces

- Hugging Face: https://huggingface.co/luisagreda-aidev/zenith-3d
- GitHub (código y 187 pruebas Lean 4): https://github.com/luisagreda-aidev/zenith-3d
- Preprint en Zenodo (DOI): https://doi.org/10.5281/zenodo.25175776
- Framework 2D complementario Zenith-MedFound (DOI): https://doi.org/10.5281/zenodo.25131443
- ORCID del autor: https://orcid.org/0009-0005-0761-9337
- Verificación Lean 4 (archivo citado en la model card): https://github.com/luisagreda-aidev/zenith-3d/blob/main/formal_lean/SKTPMath/Verification.lean
