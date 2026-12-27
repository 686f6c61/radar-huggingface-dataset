# archie-fox/vesuvius-lite-onnx

## Resumen

vesuvius-lite-onnx es un repositorio de checkpoints ONNX en precisión INT8 para detección de tinta en los papiros carbonizados de Herculano, en el marco del Vesuvius Challenge. Lo publica archie-fox y recopila ocho modelos públicos de la comunidad, exportados con la herramienta vesuvius-lite v0.10.0 mediante cuantización dinámica por convolución (DynConv) sin calibración.

La relevancia radica en que permite ejecutar estos modelos de segmentación de tinta basados en UNet 2.5D sobre CPU, sin PyTorch y con archivos de 35,96 MB, lo que facilita la inferencia en entornos con recursos limitados. Además, dos de los checkpoints (rectina-m5 y rectina-m6) admiten ejes espaciales dinámicos y tamaño de tile configurable, con paridad numérica exacta respecto a los modelos estáticos.

No es un modelo de lenguaje: es un conjunto de modelos de visión para segmentación de imágenes 2.5D aplicada a volúmenes de tomografía computarizada de papiros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | UNet 2.5D (Local3DStem2DUNet / scrollprize/ink_9um), 8 checkpoints independientes |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; soporta tiles de 128, 256, 384 px y múltiplos de 32) |
| Tipos de cuantizacion | INT8 DynConv (36 MB/45,7 MB) y FP32 ONNX (131,88 MB) |
| Idiomas soportados | no aplica (modelo de imagen) |
| Licencia | MIT |
| Formato de pesos | ONNX (INT8 y FP32) |

## Arquitectura y entrenamiento

Los ocho modelos derivan de la arquitectura UNet 2.5D usada en el Vesuvius Challenge (Local3DStem2DUNet, variante scrollprize/ink_9um), diseñada para segmentar trazos de tinta en volúmenes de CT de papiros carbonizados. Cada checkpoint procede de un autor y un entrenamiento distintos: rectina-m4/m5/m6 de evilaliv3/rectina, argus-v3 de ruiconte, reader-v3, reader-v4 y scribble-pu de domenicor046, e ink-9um de scrollprize. La cuantización se realiza con DynConv, una cuantización dinámica por convolución sin calibración que se aplica al ámbito completo de la red o solo al encoder (caso de reader-v4, que mantiene el decoder en FP32).

Los checkpoints m5 y m6 incorporan ejes espaciales dinámicos (batch, 1, 17, height, width) con tiles nativos de 128 px y 384 px respectivamente, y preservan entradas FP32 exactas en las 64 capas de InstanceNormalization. Según las métricas del autor, cuantizar no degrada apreciablemente el rendimiento: para m6 la AUC pasa de 0,9256 a 0,9262 con normalización robust_mad, con correlación de probabilidad r = 0,9996 y SQNR de logits de 32,27 dB.

## Capacidades

- Segmentación de tinta (ink detection) sobre volúmenes de CT de papiros del Vesuvius Challenge.
- Soporte de tiles de varios tamaños: 256 px en modo estático; 128 px (m5), 384 px (m6) y cualquier múltiplo de 32 en los modelos con ejes dinámicos.
- Inferencia sobre CPU sin PyTorch mediante la CLI vesuvius-lite.
- Streaming desde S3 con superficies OME-Zarr y .tifxyz (según el repositorio de código).
- Modo ensemble multi-modelo con normalización automática por modelo y mosaico quiral automático.
- Opciones de postprocesado: umbral antiflood y detección automática de polaridad.
- Ejecución en precisión automática: FP32 para x86 AVX2 sin VNNI; INT8 para ARM64 y x86 con VNNI.
- Verificación de integridad con SHA256SUMS.txt y manifest.json.

## Casos de uso

- Reconstrucción de texto en papiros de Herculano: los checkpoints segmentan trazos de tinta sobre rebanadas de CT; rectina-m6 ofrece la mejor AUC (0,9241) y es el candidato principal para una pasada única.
- Ensembles de detección: combinar rectina-m6, rectina-m5, argus-v3 y reader-v4 mediante la CLI para reducir falsos positivos y paliar la varianza entre checkpoints.
- Despliegue en CPU sin GPU: los ONNX INT8 de 36 MB permiten ejecutar detección en servidores de bajo coste o portátiles con ARM64 o x86 VNNI.
- Integración en pipelines de investigación reproducibles: el formato ONNX y los manifiestos de checksums facilitan la reproducibilidad de experimentos sobre el dataset del Vesuvius Challenge.
- Prototipado interactivo: el Space de demostración permite probar los modelos sin instalar dependencias.
- Evaluación de cuantización: el repositorio documenta deltas de AUC y SQNR frente a FP32, útil como referencia para estudios de compresión de modelos de segmentación.
- Procesado de volúmenes de gran tamaño mediante streaming desde S3 sin descargar el CT completo.

## Benchmarks y rendimiento

Evaluación `onesheet-bench-pairs` (4 rollos / 8 fragmentos, protocolo `zscore`):

| Preset | Archivo | Tamano | AUC 4 rollos (DynConv) | Delta AP medio vs FP32 | r prob. medio | SQNR logit medio |
|---|---|---|---|---|---|---|
| rectina-m6 | rectina-m6-int8.onnx | 35,96 MB | 0,9241 (0,9262*) | -0,00070 (+0,00020*) | 0,9994 | 30,80 dB |
| rectina-m5 | rectina-m5-int8.onnx | 35,96 MB | 0,9164 (0,9193*) | +0,00047 (+0,00014*) | 0,9992 | 29,52 dB |
| rectina-m4 | rectina-m4-int8.onnx | 35,96 MB | 0,9129 | -0,00047 | 0,9993 | 30,67 dB |
| argus-v3 | argus-v3-int8.onnx | 35,96 MB | 0,9096 | -0,00139 | 0,9996 | 31,01 dB |
| reader-v4 | reader-v4-int8.onnx | 45,70 MB | 0,9007 | -0,00188 | 0,9997 | 34,23 dB |
| reader-v3 | reader-v3-int8.onnx | 35,96 MB | 0,8942 | +0,00094 | 0,9994 | 30,94 dB |
| scribble-pu | scribble-pu-int8.onnx | 35,96 MB | 0,8520 | -0,00081 | 0,9995 | 31,60 dB |
| ink-9um | ink-9um-int8.onnx | 35,96 MB | 0,7190 | -0,00026 | 0,9982 | 28,78 dB |

\* Con normalización nativa `[p1, p99]` `robust_mad`. El autor informa de falsos positivos a 80 % de recuerdo sobre `20260220213127`: 1.667 para m6, 4.677 para m5, 1.891 para m4, 2.178 para argus-v3, 2.594 para reader-v4, 4.107 para reader-v3, 6.093 para scribble-pu y 8.038 para ink-9um.

## Requisitos de hardware

- VRAM: no aplica estrictamente; la inferencia está orientada a CPU. El modelo m6 en FP32 ocupa 131,88 MB en memoria, y los INT8 36 MB por checkpoint.
- GPU: no se documenta uso de GPU; el autor prioriza ruta CPU (instrucciones AVX2 y VNNI en x86, ARM64).
- Cabe en cualquier equipo consumer: los archivos de 36 a 132 MB se ejecutan en CPU sin GPU dedicada.
- Despliegue: CLI vesuvius-lite (sin PyTorch), ONNX Runtime implícito; la arquitectura ONNX permite integración con otros runtimes.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Tamano ONNX | AUC 4 rollos | Licencia | Origen |
|---|---|---|---|---|
| rectina-m6-int8 | 35,96 MB | 0,9241 | MIT | evilaliv3/rectina |
| rectina-m5-int8 | 35,96 MB | 0,9164 | MIT | evilaliv3/rectina |
| argus-v3-int8 | 35,96 MB | 0,9096 | MIT | ruiconte/argus-v3 |
| reader-v4-int8 | 45,70 MB | 0,9007 | MIT | domenicor046/reader-v4 |
| ink-9um-int8 | 35,96 MB | 0,7190 | MIT | scrollprize/ink_9um |

Los ocho checkpoints pertenecen a la misma categoría (detección de tinta en CT de papiros); la diferencia principal es la AUC: rectina-m6 es la mejor opción individual, mientras que ink-9um actúa como referencia base con un rendimiento notablemente inferior.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto ni mantiene conversación; solo produce mapas de probabilidad de tinta.
- La cuantización INT8 introduce pequeñas diferencias frente a FP32 (hasta 0,00188 de delta AP en reader-v4), aceptables pero no nulas.
- El rendimiento varía considerablemente entre checkpoints (AUC de 0,7190 a 0,9241); la elección del modelo y la normalización (`zscore` frente a `robust_mad`) afecta al resultado.
- Requiere subvolúmenes de CT alineados con el formato del Vesuvius Challenge y superficies .tifxyz para el flujo completo.
- Soporte de tiles limitado a múltiplos de 32 en los modelos dinámicos; m5 y m6 tienen tamaños nativos preferentes (128 y 384 px).
- Aunque la licencia es MIT, algunos checkpoints proceden de terceros y conservan sus atribuciones (evilaliv3, ruiconte, domenicor046, scrollprize); conviene revisarlas antes de uso comercial.
- No se documentan sesgos demográficos ni de idioma porque el modelo no procesa texto.

## Enlaces

- Hugging Face: https://huggingface.co/archie-fox/vesuvius-lite-onnx
- Repositorio de código: https://github.com/archie-fox/vesuvius-lite
- Demo en Spaces: https://huggingface.co/spaces/archie-fox/vesuvius-lite-demo
- Checkpoints de origen: evilaliv3/rectina, ruiconte/argus-v3, domenicor046/reader-v3, domenicor046/reader-v4, domenicor046/scribble-pu, scrollprize/ink_9um (en Hugging Face)
