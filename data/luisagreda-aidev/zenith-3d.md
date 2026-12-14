# luisagreda-aidev/zenith-3d

## Resumen

Zenith-3D es una familia de modelos de clasificación de imagen médica 3D desarrollada por Luis Eduardo Agreda Gonzalez (1Quant Labs, Caracas, Venezuela). Su propuesta central es radical: un backbone de apenas 100.549 parámetros (variante Frontier) o 27.423 parámetros (variante Nano) que, según la model card, alcanza un AUC medio de 0,8880 en las seis tareas de MedMNIST3D tras ajuste fino especializado, frente a ResNet-50 3D de 46,2 millones de parámetros. La compresión declarada respecto a ese baseline es de 443x para Frontier y 1.580x para Nano.

El modelo combina dos rutas de entrada: un volumen voxelizado y una nube de puntos de superficie derivada mediante Sobel, procesadas por lo que el autor denomina "celdas algebraicas duales voxel-superficie". La model card menciona el uso de geometría tropical, algebra de Clifford Cl+(3,0) para isometrías SO(3), filtros espectrales de Chebyshev y grafos k-NN sin auto-lazos. El repositorio incluye además 187 teoremas demostrados en Lean 4 (208 totales, sin `sorry`) orientados a verificación formal de propiedades geométricas, y artefactos ONNX FP32/INT8 para inferencia en CPU sin GPU.

Es relevante ahora por su orientación a despliegue en edge sanitario: los artefactos INT8 comprimidos ocupan entre 22,3 KB y 153,5 KB, con latencias de 9,11 ms a 42,57 ms y throughput de 23,5 a 109,8 FPS en CPU de portátil. No obstante, conviene señalar que el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y que las cifras provienen exclusivamente de la documentación del autor, sin replicación independiente conocida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Backbone dual voxel-superficie con celdas algebraicas (geometria tropical, algebra de Clifford Cl+(3,0), filtros de Chebyshev, grafos k-NN); red con bucles (looped networks) |
| Parametros totales | 100.549 (Frontier, 11 clases) / 27.423 (Nano, 11 clases); ablacion ConvNeXt3D-100K: 101.267 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de clasificacion, no generativo); entrada volumetrica de 28^3 o 64^3 vóxeles |
| Tipos de cuantizacion | FP32 y INT8 dinamico (ONNX Runtime) |
| Idiomas soportados | Ingles (metadatos de la model card); el modelo no procesa texto |
| Licencia | MIT |
| Formato de pesos | safetensors, .pt (PyTorch), ONNX (FP32 e INT8, con variante .gz para OTA) |

## Arquitectura y entrenamiento

La arquitectura se describe como un backbone compartido que procesa simultáneamente una representación volumétrica (`voxel`, tensor [1, 1, 64, 64, 64]) y una nube de puntos de superficie (`point_cloud`, tensor [1, 384, 8] generada con Sobel). Sobre esa doble representación se aplican componentes geométricos formalizados: coordenadas voxel antípodas, filtros espectrales de Chebyshev acotados, grafos k-NN sin auto-lazos, morfología tropical 3D invariante a desplazamientos de escáner, isometría cuaterniónica SO(3) vía Clifford Cl+(3,0), partición trilineal de unidad en 8 esquinas y cotas de Padé [2/2]. El autor menciona también el uso de redes con bucles (looped networks) y entrenamiento multigrid progresivo de 28^3 a 64^3.

El preentrenamiento se realizó estrictamente sobre los splits `train` oficiales de las seis modalidades clínicas de MedMNIST3D: Organ, Nodule, Fracture, Adrenal, Vessel y Synapse. No se especifica en la información disponible el número total de tokens ni volúmenes de entrenamiento, ni si hubo RLHF/DPO (no aplica a un clasificador). La verificación formal se presenta como valor añadido: 187 teoremas públicos en Lean 4.36.0 (208 totales) con 0 `sorry` y 0 axiomas personalizados, auditados junto a 52 archivos de pesos y ONNX con hashes SHA-256 en `SHA256_WEIGHTS.txt`.

## Capacidades

- Clasificación de imágenes médicas 3D en seis tareas de MedMNIST3D (Organ, Nodule, Fracture, Adrenal, Vessel, Synapse).
- Clasificación multi-clase: 11 clases en la variante de cabecera 11-cls.
- Inferencia zero-shot 1-para-6 sobre las seis modalidades con AUC de 0,8731 (Frontier) y 0,8553 (Nano).
- Ajuste fino especializado por tarea con AUC medio de 0,8880 (Frontier) y 0,8841 (Nano).
- Procesamiento dual de volumen y nube de puntos de superficie.
- Inferencia en CPU sin GPU mediante ONNX Runtime (FP32 e INT8 dinámico).
- Despliegue edge con artefactos comprimidos de 22,3 KB a 153,5 KB para actualizaciones OTA.
- Verificación formal de propiedades geométricas con certificado Lean 4.
- No soporta tool calling, function calling, agentes, generación de texto ni capacidades multilingües: es un clasificador de imagen, no un modelo de lenguaje.

## Casos de uso

- Triaje de órganos abdominales en TC: la variante Frontier a 64^3 clasifica volúmenes de OrganMNIST3D en 11 clases con AUC 0,8880 tras ajuste fino, adecuada para pre-filtrar estudios antes de la lectura radiológica.
- Detección de nódulos pulmonares en programas de cribado: el checkpoint especializado de Nodule permite un primer pase sobre volúmenes de baja resolución (28^3) en CPU, reduciendo el coste de cómputo previo a modelos de mayor tamaño.
- Análisis de fracturas óseas en urgencias: el modelo Fracture, con 69 KB en INT8, puede ejecutarse en un portátil de urgencias sin GPU dedicada a 64,5 FPS, lo que facilita la priorización de casos.
- Clasificación de vasos sanguíneos en angiografía: la ruta de nube de puntos de superficie (Sobel) captura la geometría tubular de VesselMNIST3D, útil para segmentación preliminar en pipelines de imagen vascular.
- Despliegue en dispositivos edge sanitarios (ecógrafos portátiles, estaciones de radiología de campo): los artefactos INT8 de 22,3 KB a 153,5 KB caben en memoria flash y se actualizan por OTA, con latencias de 9,11 ms a 42,57 ms en CPU de portátil.
- Investigación en modelos fundacionales médicos de bajo coste: el backbone de 100K parámetros y la ablación ConvNeXt3D-100K permiten estudiar el efecto de la geometría algebraica frente a una CNN convencional con parámetros equivalentes (AUC 0,8731 frente a 0,7588 en zero-shot).
- Docencia y validación de técnicas de verificación formal: los 187 teoremas Lean 4 sobre propiedades geométricas sirven como material reproducible para cursos de métodos formales aplicados a ML.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (MedMNIST3D, 64^3, media de 3 semillas):

| Modelo | Parametros | AUC zero-shot 1-para-6 | AUC medio FT 6/6 | Precision media FT | ECE |
|---|---:|---:|---:|---:|---:|
| Zenith-3D Frontier | 100.549 | 0,8731 | 0,8880 | 80,91% | 0,0914 |
| Zenith-3D Nano | 27.423 | 0,8553 | 0,8841 | 80,10% | 0,1156 |
| ConvNeXt3D-100K (ablacion) | 101.267 | 0,7588 | 0,8171 | 76,70% | 0,1173 |

Rendimiento edge en CPU (Windows 11, Intel de 12 núcleos lógicos, sin GPU, ONNX Runtime 1.32.0, B=1, 32 volúmenes de test de OrganMNIST3D):

| Artefacto ONNX | Parametros | Latencia FP32 | Throughput FP32 | Tamano INT8 gzip | Cosine / Top-1 INT8 |
|---|---:|---:|---:|---:|---:|
| nano_v2_organ28_int8_dyn | 20.491 | 0,12 ms | 8.088,8 FPS | 22,3 KB | 0,9997 / 96,9% |
| zenith3d_nano_organ28_int8_dyn | 29.214 | 9,11 ms | 109,8 FPS | 68,8 KB | 0,9998 / 96,9% |
| zenith3d_nano_64_organ64_int8_dyn | 29.214 | 15,51 ms | 64,5 FPS | 69,1 KB | 0,9997 / 100,0% |
| zenith3d_frontier_organ28_int8_dyn | 104.122 | 23,66 ms | 42,3 FPS | 154,6 KB | 0,9999 / 96,9% |
| zenith3d_frontier_64_organ64_int8_dyn | 104.122 | 42,57 ms | 23,5 FPS | 153,5 KB | 0,9998 / 100,0% |

No se han publicado resultados de benchmarks independientes en la información disponible; todas las cifras proceden de la documentación del autor y de sus registros en `results/`.

## Requisitos de hardware

- VRAM estimada para inferencia: 0 GB. El modelo está diseñado para ejecutarse en CPU; con 100K parámetros en FP32 ocupa aproximadamente 400 KB de pesos, y en INT8 alrededor de 100 KB.
- GPU recomendadas: no requiere GPU. Cualquier GPU moderna (A100, H100, RTX 4090, RTX 3060) puede ejecutarlo, pero no aporta ventaja significativa frente a CPU dado el tamaño.
- Cabe en cualquier GPU de consumo e incluso en microcontroladores con suficiente memoria flash (los artefactos INT8 gzip van de 22,3 KB a 153,5 KB).
- Opciones de despliegue: ONNX Runtime (CPUExecutionProvider, probado con la versión 1.32.0), PyTorch nativo con safetensors o .pt. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a un clasificador de imagen.
- Latencia y throughput estimados: 9,11 ms / 109,8 FPS para Nano a 28^3; 15,51 ms / 64,5 FPS para Nano a 64^3; 23,66 ms / 42,3 FPS para Frontier a 28^3; 42,57 ms / 23,5 FPS para Frontier a 64^3, en CPU de portátil Intel de 12 núcleos lógicos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | AUC FT 6/6 | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| Zenith-3D Frontier | 100.549 | 28^3 o 64^3 vóxeles | 0,8880 (declarado) | MIT | Hugging Face, 0 descargas |
| Zenith-3D Nano | 27.423 | 28^3 o 64^3 vóxeles | 0,8841 (declarado) | MIT | Hugging Face, 0 descargas |
| ConvNeXt3D-100K (ablacion del autor) | 101.267 | 28^3 o 64^3 vóxeles | 0,8171 (declarado) | MIT | Hugging Face |
| ResNet-50 3D (baseline citado) | 46,2 M | 64^3 vóxeles | No disponible | Varía | Ampliamente disponible |

No se dispone de comparación con otros modelos fundacionales médicos 3D de referencia (por ejemplo, familias tipo MONAI o SwinUNETR) en la información proporcionada, por lo que la comparativa se limita a los artefactos incluidos por el propio autor.

## Limitaciones y advertencias

- Todas las métricas proceden exclusivamente de la model card y de los registros del autor; no hay replicación independiente conocida ni revisión por pares confirmada en la información disponible.
- El repositorio registra 0 descargas y 0 likes, lo que indica ausencia de validación por parte de la comunidad en el momento de la consulta.
- El entrenamiento se limita a MedMNIST3D, un conjunto de baja resolución (28^3 y 64^3) y preprocesado; la generalización a volúmenes clínicos reales de alta resolución (por ejemplo, TC de 512^3) no está demostrada.
- Solo soporta inglés en metadatos; no procesa texto ni otros idiomas.
- Riesgo de alucinación no aplica en el sentido generativo, pero sí existe riesgo de clasificación errónea con confianza alta; el ECE declarado (0,0914 en Frontier) indica calibración imperfecta.
- Sesgos conocidos: no se documentan análisis de sesgo por demografía, equipo de adquisición o centro hospitalario.
- La licencia MIT permite uso comercial sin restricciones, pero al tratarse de un modelo médico no validado clínicamente no debe usarse como dispositivo médico sin certificación regulatoria (CE, FDA) y validación prospectiva.
- La verificación formal en Lean 4 cubre propiedades geométricas del diseño, no el comportamiento estadístico ni la seguridad clínica del modelo.
- El uso de etiquetas think no aplica: el modelo no es generativo.

## Enlaces

- Hugging Face: https://huggingface.co/luisagreda-aidev/zenith-3d
- Repositorio GitHub: https://github.com/luisagreda-aidev/zenith-3d
- Manuscrito PDF (18 pp.): https://huggingface.co/luisagreda-aidev/zenith-3d/blob/main/zenith3d_paper_en.pdf
- Pruebas Lean 4: https://github.com/luisagreda-aidev/zenith-3d/blob/main/formal_lean/SKTPMath/Verification.lean
- Benchmark ONNX edge CPU: https://huggingface.co/luisagreda-aidev/zenith-3d/blob/main/onnx/edge_cpu_onnx_benchmark.json
- Framework 2D companion Zenith-MedFound (Zenodo): https://doi.org/10.5281/zenodo.25131443
- ORCID del autor: https://orcid.org/0009-0005-0761-9337
- MedMNIST3D (conjunto de datos): https://medmnist.com/
