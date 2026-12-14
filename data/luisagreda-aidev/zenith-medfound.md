# luisagreda-aidev/zenith-medfound

## Resumen

Zenith-MedFound es una familia de modelos fundacionales de visión para imagen médica desarrollada por Luis Eduardo Agreda Gonzalez (1Quant Labs, Caracas, Venezuela). Su propuesta central es radical: modelos de clasificación de imagen médica con menos de un megabyte de parámetros (desde 250.716 hasta 1.231.007) que alcanzan un AUC competitivo frente a arquitecturas convencionales tres órdenes de magnitud mayores, como MedViTV2-L (162,9M de parámetros). El modelo se distribuye como pesos preentrenados en PyTorch (safetensors y .pt) y como exportaciones ONNX optimizadas para inferencia en CPU sin GPU.

La arquitectura abandona los bloques Transformer de rejilla fija en favor de una jerarquía multigrid de cuatro etapas con "células neuronales algebraicas" verificadas formalmente: pooling de órbitas del grupo diédrico D4, rotores geométricos de Clifford, morfología tropical, SelectiveScan2D y osciladores de sincronización de fase de Kuramoto. Cada checkpoint incluye un backbone compartido más 12 cabeceras de clasificación clínica sobre MedMNIST+, preentrenadas exclusivamente con los splits oficiales de entrenamiento (518.175 imágenes a resoluciones de 28², 64², 128² y 224²).

La relevancia actual del modelo reside en su orientación a despliegue en el borde: los artefactos ONNX INT8 ocupan 317 KB de pesos y alcanzan 22-31 FPS en una CPU de portátil de 12 núcleos lógicos, sin GPU. La licencia MIT y las 66 demostraciones en Lean 4 (sin `sorry` ni axiomas personalizados) apuntan a un nicho de aplicaciones médicas con requisitos estrictos de trazabilidad formal y recursos de cómputo limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ZenithMedFoundV5 (jerarquía multigrid de 4 etapas con células neuronales algebraicas: D4 orbit pooling, Clifford Cl(2,0), morfología tropical, SelectiveScan2D, Kuramoto S1); variante ConvNeXtMedFound como ablación |
| Parametros totales | 296.487 (v5), 1.231.007 (v5.5 con DomainRand), 250.716 (ConvNeXt-MF); exportación ONNX BloodMNIST: 297.327 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de clasificación de imagen, no de texto) |
| Tipos de cuantizacion | FP32, INT8 dinámica (ONNX), INT8 QDQ (ONNX) |
| Idiomas soportados | Inglés (etiqueta de idioma del repositorio) |
| Licencia | MIT |
| Formato de pesos | safetensors, PyTorch .pt, ONNX (opset-17), ONNX gzip para OTA |

## Arquitectura y entrenamiento

Zenith Frontier v5/v5.5 sustituye los bloques Transformer de rejilla fija por una jerarquía de cuatro etapas con resolución continua. La etapa 1 aplica pooling de órbitas del grupo diédrico D4 nativo de ONNX y difusión anisotrópica de PDE preservadora de bordes (2 bucles). La etapa 2 combina rotores geométricos Clifford Cl(2,0) con morfología tropical de desplegado cero exacto (3 bucles). La etapa 3 integra SelectiveScan2D en cuatro direcciones con osciladores de sincronización de fase Kuramoto S1 (4 bucles). La etapa 4 añade SelectiveScan2D, memoria asociativa FastWeightDelta y Kuramoto S1 con mezcla de cola por entropía inversa sin parámetros (4+2 bucles). El backbone compartido se acopla a 12 cabeceras de clasificación clínica MedMNIST+.

El preentrenamiento utiliza el 100% de los splits oficiales `train` de MedMNIST+ (518.175 imágenes) en cuatro resoluciones progresivas (28², 64², 128², 224²), sin fuga de datos de validación ni de test. La variante v5.5 incorpora DomainRand (aleatorización de dominio acotada, verificada formalmente) para mejorar la generalización. La innovación técnica más destacable es la certificación formal: 66 teoremas comprobados por máquina en Lean 4.36.0 (0 `sorry`, 0 axiomas personalizados) que demuestran ausencia de singularidades, acotación uniforme de Lyapunov para profundidad de bucle K arbitraria, contracción de punto fijo de Banach geométrica (decaimiento residual empírico de 6,32x) y ratios de compresión exactos.

## Capacidades

- Clasificación de imágenes médicas en 12 modalidades MedMNIST+ (incluye BloodMNIST, entre otras) a resolución 224×224.
- Extracción de características mediante backbone fundacional compartido reutilizable para nuevas cabeceras clínicas.
- Inferencia en CPU sin GPU mediante exportaciones ONNX (FP32, INT8 dinámica, INT8 QDQ).
- Cuantización INT8 con fidelidad verificada: coseno 0,9977 y 93,75% de Top-1 frente a FP32 en BloodMNIST.
- Despliegue en el borde con artefactos comprimidos para actualización OTA (470,6 KB gzip).
- Verificación formal de propiedades matemáticas del modelo (66 teoremas en Lean 4).
- Soporte de tool calling / function calling: no disponible (modelo de visión, no de lenguaje).
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible (etiqueta de idioma inglés, sin tareas de texto).
- Modo thinking, visión generativa o audio: no disponible.

## Casos de uso

- Triaje de frotis sanguíneos en dispositivos de borde: la exportación ONNX INT8 de BloodMNIST (317 KB) permite clasificar muestras en una CPU de portátil a 22 FPS, adecuada para laboratorios con hardware limitado o entornos sin GPU.
- Detección precoz en clínicas rurales: el checkpoint v5 (296K parámetros, 1,2 MB en safetensors) cabe en dispositivos de memoria restringida y puede ejecutarse sobre imágenes de 224×224 sin infraestructura de cómputo dedicada.
- Actualización remota de modelos diagnósticos: el artefacto INT8 comprimido en gzip (470,6 KB) permite distribuir nuevas versiones por OTA a flotas de dispositivos médicos con ancho de banda reducido.
- Investigación en modelos fundacionales eficientes: el backbone compartido con 12 cabeceras sirve como base para experimentos de transferencia a nuevas modalidades con presupuestos de parámetros por debajo del megabyte.
- Validación regulatoria con trazabilidad formal: las 66 pruebas en Lean 4 aportan garantías matemáticas de estabilidad y acotación que pueden documentarse en expedientes de certificación de software médico.
- Prototipado rápido en entornos de investigación: la licencia MIT y los formatos safetensors/ONNX facilitan la integración en pipelines de PyTorch, ONNX Runtime y herramientas de experimentación sin restricciones de uso comercial.
- Ablación arquitectónica controlada: la variante ConvNeXtMedFound (250.716 parámetros) permite comparar el diseño algebraico frente a una referencia convolucional con presupuesto de parámetros equivalente.

## Benchmarks y rendimiento

Resultados de test retenidos sobre 12 conjuntos MedMNIST+ a 224×224 (AUC):

| Modelo | Parametros | AUC medio test (single / Ens3) |
|---|---:|---:|
| Zenith v5 | 297K | 0,9355 / 0,9394 |
| Zenith v5.5 (+DR) | 1,23M | 0,9454 / 0,9462 |
| ConvNeXt-MF | 251K | 0,9392 / 0,9400 |

Resultados de validación de fase 1 (12 conjuntos): 0,9227 (v5), 0,9279 (v5.5), 0,9278 (ConvNeXt-MF).

Rendimiento en CPU (Intel de 12 núcleos lógicos, sin GPU, lote 1 / lote 8):

| Artefacto | Tamano pesos | Latencia (B=1) | Throughput (B=1 / B=8) | Fidelidad |
|---|---:|---:|---:|---|
| ONNX FP32 | 1.152,9 KB | 32,33 ms | 30,93 / 35,56 FPS | max_diff 1,29e-5; 100% Top-1 |
| ONNX INT8 dinámica | 317,0 KB | 45,38 ms | 22,04 / 23,16 FPS | cos 0,9977; 93,75% Top-1 |
| ONNX INT8 gzip (OTA) | 470,6 KB | 45,38 ms | 22,04 / 23,16 FPS | bit-exact vs INT8 |

En BloodMNIST, Zenith v5 (297K) alcanza AUC 0,9994 en single y 0,9995 en Ens3, frente a 0,999 de MedViTV2-L (162,9M) y 0,998 del mejor oficial v2. La comparativa completa por dataset figura en la model card; los datos de los 11 conjuntos restantes no se reproducen íntegramente en la información disponible.

## Requisitos de hardware

- VRAM estimada: no aplica para las exportaciones ONNX, diseñadas para CPU; para los checkpoints PyTorch, el tamaño (1,2-4,9 MB en safetensors) permite inferencia en cualquier GPU con más de 1 GB de VRAM.
- GPU recomendadas: no se especifican; el modelo está optimizado para CPU. Cualquier GPU consumer (GTX 1650, RTX 3060, RTX 4090) puede ejecutar los checkpoints PyTorch sin problemas de memoria.
- Cabe en GPU consumer: sí, holgadamente, dado el rango de 250K a 1,23M de parámetros.
- Opciones de despliegue: ONNX Runtime (FP32, INT8 dinámica, INT8 QDQ), PyTorch nativo con safetensors o .pt.
- Latencia y throughput: 32,33 ms y 30,93 FPS (FP32) o 45,38 ms y 22,04 FPS (INT8) en CPU Intel de 12 núcleos lógicos con lote 1; 35,56 FPS (FP32) y 23,16 FPS (INT8) con lote 8.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | AUC medio test | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| Zenith v5 | 297K | Imagen 224×224 | 0,9355 | MIT | Hugging Face, ONNX, PyTorch |
| Zenith v5.5 (+DR) | 1,23M | Imagen 224×224 | 0,9454 | MIT | Hugging Face, PyTorch |
| MedViTV2-L | 162,9M | Imagen 224×224 | 0,999 en BloodMNIST (referencia) | No disponible en la información | Referencia comparativa en la model card |
| ResNet-50 | 25,6M | Imagen 224×224 | 0,997 en BloodMNIST (referencia) | No disponible en la información | Referencia comparativa en la model card |

La comparación directa con MedViTV2-L y ResNet-50 solo está documentada para BloodMNIST en la información proporcionada; los valores del resto de conjuntos no se detallan. La ventaja de Zenith es la compresión de huella (548x frente a MedViTV2-L en el caso v5) a costa de un AUC ligeramente inferior en el conjunto sanguíneo.

## Limitaciones y advertencias

- Sesgos conocidos: el preentrenamiento se limita a MedMNIST+, un conjunto de imágenes médicas de baja resolución y dominios acotados; la generalización a imágenes clínicas reales de alta resolución o a poblaciones no representadas no está validada.
- Riesgo de alucinación: no aplica en el sentido generativo, pero sí existe riesgo de falsos positivos y negativos en clasificación; el AUC de 0,9355-0,9454 implica una tasa de error no despreciable para uso diagnóstico directo.
- Limitaciones de contexto o idioma: el modelo no procesa texto; la etiqueta de idioma inglés es informativa y no implica capacidades lingüísticas.
- Restricciones de licencia: MIT permite uso comercial, pero la ausencia de validación clínica externa y de certificación regulatoria (CE, FDA) impide su uso como dispositivo médico sin evaluación adicional.
- Caveats para producción: el rendimiento INT8 (93,75% Top-1 en BloodMNIST) degrada la precisión frente a FP32; la cuantización debe validarse por modalidad. El repositorio registra 0 descargas y 1 like en el momento de la consulta, lo que indica ausencia de validación comunitaria independiente. La fecha de creación (2026-12-14) y el tamaño del repo (0,0 GB) deben verificarse contra los artefactos reales antes de desplegar.

## Enlaces

- Hugging Face: https://huggingface.co/luisagreda-aidev/zenith-medfound
- DOI (Zenodo): https://doi.org/10.5281/zenodo.25131443
- GitHub (código y pruebas Lean 4): https://github.com/luisagreda-aidev/zenith
- Verificación formal Lean 4: https://github.com/luisagreda-aidev/zenith/blob/master/formal_lean/ZenithMath/Verification.lean
- Benchmark ONNX CPU: onnx/edge_cpu_onnx_benchmark.json (dentro del repositorio)
- ORCID del autor: https://orcid.org/0009-0005-0761-9337
