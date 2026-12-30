# archie-fox/vesuvius-lite-onnx

## Resumen

vesuvius-lite-onnx es una coleccion de checkpoints ONNX cuantizados a INT8 (y dos variantes FP32) de los ocho modelos publicos de deteccion de tinta 2.5D del Vesuvius Challenge, un certamen para recuperar texto de los papiros carbonizados de Herculano mediante tomografia volumétrica. El repositorio lo mantiene el usuario archie-fox y agrupa exportaciones realizadas con su herramienta `vesuvius-lite` v0.10.0 (`--quant-method dynconv --quant-scope auto`), no pesos entrenados desde cero por el autor.

Los checkpoints provienen de ocho repositorios upstream (`scrollprize/ink_9um`, `ruiconte/argus-v3`, `domenicor046/reader-v3`, `reader-v4`, `scribble-pu` y `evilaliv3/rectina` m4-m6) y comparten la arquitectura `Local3DStem2DUNet` / `scrollprize/ink_9um`. El objetivo practico es permitir inferencia sin PyTorch en CPU (x86 AVX2 con y sin VNNI, ARM64) y en entornos con recursos limitados, reduciendo cada modelo a 35,96 MB de INT8 frente a los 131,88 MB de las variantes FP32.

La relevancia inmediata es la practicidad: el repositorio publica una verificacion exhaustiva contra FP32 (AUC, AP, correlacion de probabilidades, SQNR de logits y falsos positivos en un escenario de recuperacion del 80 por ciento), de modo que quien lo use sabe exactamente cuanto pierde al cuantizar. Ademas, el repo advierte de que los modelos m5 y m6 de Rectina, aunque declaran MIT, se entrenaron con etiquetas bajo CC BY-NC 4.0, una restriccion que afecta a cualquier uso comercial estricto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `Local3DStem2DUNet` (stem 3D local seguido de U-Net 2D sobre volumen 2.5D); grafo ONNX con `InstanceNormalization` |
| Parametros totales | no disponible (tamano de peso exportado entre 35,96 MB INT8 y 131,88 MB FP32) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision; ventana espacial configurable por tile) |
| Tipos de cuantizacion | INT8 `DynConv` sin calibracion (scope `all` o `encoder`), FP32 autoprecision para x86 AVX2 sin VNNI |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | MIT en el codigo `vesuvius-lite` y las exportaciones; checkpoints upstream segun su licencia original (~8 modelos MIT salvo m5/m6 con etiquetas CC BY-NC 4.0) |
| Formato de pesos | ONNX (`.onnx`) |

## Arquitectura y entrenamiento

Cada checkpoint es una U-Net 2D con un stem 3D local que ingiere un cubo 2.5D del volumen de tomografia (eje Z = profundidad del papiro) y predice un mapa de probabilidad de tinta en la superficie. Las variantes `rectina-m5` y `rectina-m6` exponen ejes espaciales dinamicos (`['batch', 1, 17, 'height', 'width']`) que admiten cualquier multiplo de 32: 128 px en m5, 256 px en los ensembles estandar y 384 px en m6. El resto de modelos usa entradas estaticas de 256x256.

Las exportaciones INT8 usan `DynConv` sin calibracion; las entradas a las 64 capas `InstanceNormalization` permanecen en FP32 exacto, lo que reduce el error de cuantizacion. Los datos de entrenamiento originales pertenecen a los upstream (Amygdala, CAMRA, LAVA y similares) y no estan descritos en el repo; este repo solo publica los resultados de cuantizacion, sin datos de entrenamiento, RLHF ni ajuste con supervision humana.

## Capacidades

- Prediccion de tinta sobre volumenes de tomografia 2.5D (Clasificacion por voxel de superficie).
- Inferencia en CPU sin PyTorch (`vesuvius-lite run`), con precision automatica segun ISA: INT8 en VNNI/ARM64, FP32 en AVX2 sin VNNI.
- Ejes espaciales dinamicos en m5/m6: admite tiles nativos de 128, 256 y 384 px y cualquier multiplo de 32.
- Ensambles de 4 modelos con normalizacion por modelo (`--norm auto`, `zscore` o `robust_mad`) y mosaico quiral automatico (`--auto-polarity`).
- Postprocesado `--antiflood` para eliminar regiones extensas de falsos positivos.
- Streaming de inputs desde S3 (OME-Zarr y superficies `.tifxyz`) en la CLI.
- Flujo de CUDA/CPU/fp32/INT8 por capa con paridad bit-exacta (diferencia maxima 0,0) frente a exportaciones estaticas de 256x256.
- Sin capacidades de texto, dialogo, tool calling, agentes, vision general ni audio.

## Casos de uso

- **Investigacion de papiros de Herculano**: reconstruir regiones de tinta sobre superficies de la Camara de los Papiros enviando subvolumenes 2.5D a `vesuvius-lite`, con el modelo `rectina-m6` (propio para tiles de 384 px y mejor AUC, 0,9241) como primera opcion.
- **Ensambles para validacion cientifica**: combinar `rectina-m6`, `rectina-m5`, `argus-v3` y `reader-v4` con normalizacion automatica y mosaico quiral para reducir varianza por superficie; el repo ofrece el comando `ensemble` y los resultados comparados sobre 4 rollos y 8 chips.
- **Despliegue en CPU sin GPU**: usar las exportaciones INT8 en servidores ARM64 (Ampere/Altra) o x86 con AVX-VNNI para ejecutar inferencia en 0,8 GB de repositorio, con respuesta subsegundo por tile segun el hardware.
- **Evitar dependencia de PyTorch en produccion**: sustituir checkpoints `.pth` por ONNX en pipelines existentes usando `onnxruntime` (CPU o CUDA), reduciendo el tamano del contenedor y los requisitos de instalacion.
- **Analisis de la region 20260220213127 (segmento de referencia)**: para comparar falsos positivos a 80 por ciento de recuperacion, el repo reporta 1.667 con m6, 4.677 con m5 y 8.038 con ink-9um; util para elegir la precision que minimiza falsos positivos en ese caso.
- **Flujos de investigacion con etiquetado abierto**: utilizar `reader-v4`, `argus-v3` o `rectina-m4` en proyectos que exijan licencia MIT pura, evitando m5/m6 por las etiquetas CC BY-NC 4.0.
- **Demos interactivos**: el Space `archie-fox/vesuvius-lite-demo` permite probar el flujo con datos de ejemplo sin instalar nada; util para validar el pipeline antes de montar un cluster con CTs propios.

## Benchmarks y rendimiento

Resultados verificados sobre `onesheet-bench-pairs` (4 rollos, 8 chips, protocolo `zscore`). La columna `FP@80%rec` es el numero de falsos positivos en el escenario 20260220213127 a 80 por ciento de recuperacion (menor es mejor; el signo en parentesis indica la variacion frente a FP32).

| Preset | Archivo | Tamano | AUC 4 rollos (DynConv) | Delta AP vs FP32 | r de probabilidad | SQNR de logits | FP@80%rec |
|---|---|---|---|---|---|---|---|
| rectina-m6 | rectina-m6-int8.onnx | 35,96 MB | 0,9241 (0,9262 con robust_mad) | -0,00070 (+0,00020) | 0,9994 | 30,80 dB | 1.667 (+112) |
| rectina-m5 | rectina-m5-int8.onnx | 35,96 MB | 0,9164 (0,9193 con robust_mad) | +0,00047 (+0,00014) | 0,9992 | 29,52 dB | 4.677 (-24) |
| rectina-m4 | rectina-m4-int8.onnx | 35,96 MB | 0,9129 | -0,00047 | 0,9993 | 30,67 dB | 1.891 (-107) |
| argus-v3 | argus-v3-int8.onnx | 35,96 MB | 0,9096 | -0,00139 | 0,9996 | 31,01 dB | 2.178 (-34) |
| reader-v4 | reader-v4-int8.onnx | 45,70 MB | 0,9007 | -0,00188 | 0,9997 | 34,23 dB | 2.594 (-16) |
| reader-v3 | reader-v3-int8.onnx | 35,96 MB | 0,8942 | +0,00094 | 0,9994 | 30,94 dB | 4.107 (+10) |
| scribble-pu | scribble-pu-int8.onnx | 35,96 MB | 0,8520 | -0,00081 | 0,9995 | 31,60 dB | 6.093 (-53) |
| ink-9um | ink-9um-int8.onnx | 35,96 MB | 0,7190 | -0,00026 | 0,9982 | 28,78 dB | 8.038 (-59) |

No se han publicado resultados de benchmarks configurables tipo MMLU/HumanEval porque no es un modelo de lenguaje. los AUC y AP corresponden al dominio especifico de la tarea.

## Requisitos de hardware

- **CPU**: ejecucion sin GPU con ONNX Runtime; INT8 en x86 con AVX-VNNI y ARM64, FP32 en x86 AVX2 sin VNNI (seleccion automatica con `--precision auto`).
- **GPU opcional**: `onnxruntime-gpu` con CUDA; no se especifican modelos concretos, y desde luego cabe en tarjetas de consumo (RTX 3060 o superiores) porque los modelos son de menos de 50 MB.
- **Memoria**: el repositorio completo ocupa 0,8 GB; cada peso pesa 35,96 MB o 131,88 MB, mas el activo de la inferencia (decisivo el tamano del tile).
- **Opciones de despliegue**: `vesuvius-lite` CLI, `onnxruntime` programatico, Hugging Face Spaces; vLLM, llama.cpp, Ollama o TGI no aplican (no es un modelo de lenguaje).
- **Latencia y throughput**: no disponible de forma numerica en el repo; solo se afirma respuesta subsegundo en hardware de consumo, sin especificar CPU, memoria ni tamano de tile.

## Comparativa con modelos similares

| Modelo | Tamano | AUC 4 rollos | Licencia | Notas |
|---|---|---|---|---|
| rectina-m6 (INT8, este repo) | 35,96 MB | 0,9241 (0,9262 robust_mad) | MIT declarado; etiquetas upstream CC BY-NC 4.0 | Mejor AUC, nativo 384 px |
| reader-v4 (INT8) | 45,70 MB | 0,9007 | MIT | Cuantizacion solo encoder, decodificador FP32 |
| argus-v3 (INT8) | 35,96 MB | 0,9096 | MIT | Referencia externa |
| ink-9um (INT8) | 35,96 MB | 0,7190 | MIT | Arquitectura original del challenge |

No hay modelos comparables fuera del Vesuvius Challenge publicados en este repositorio; la comparativa disponible es interna entre los 8 checkpoints.

## Limitaciones y advertencias

- **Restricciones de licencia**: aunque los pesos upstream `m5` y `m6` declaran MIT, se entrenaron con `evilaliv3/vesuvius-supervised-labels` (CC BY-NC 4.0), lo que puede impedir su uso comercial pese al MIT del repo. Para flujos MIT-only usar `rectina-m4`, `argus-v3`, `reader-v4`, `reader-v3`, `scribble-pu` o `ink-9um`.
- **Depende de los upstream**: este repositorio no entrena ni ajusta; su calidad y sesgos heredan integramente de los repositorios de origen.
- **Naturaleza especializada**: no es un modelo de lenguaje y no debe usarse para texto, codigo ni razonamiento; usarlo fuera del dominio de tomografia de papiros produce resultados sin sentido.
- **Sensibilidad al protocolo de normalizacion**: con `zscore` frente a `robust_mad` cambia la AUC (m5 y m6) y el error de cuantizacion; usar `--norm auto` para emular la normalizacion nativa del upstream.
- **Tamano de tile**: los modelos INT8 con ejes dinamicos admiten multiplos de 32; tiles fuera de esa rejilla no son validos y fuerzan pad o reescalado.
- **Cuantizacion**: las variantes INT8 tienen SQNR entre 28,78 y 34,23 dB; para resultados mas finos, usar las dos variantes FP32 (`rectina-m5-fp32.onnx` y `rectina-m6-fp32.onnx`).
- **Sesgo de dominio**: los AUC provienen de 4 rollos y 8 chips del challenge, no de datos generales de papiros; el rendimiento fuera de esa distribucion (otros procesamientos de CT, otras superficies) no esta cuantificado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/archie-fox/vesuvius-lite-onnx
- Repositorio GitHub (`vesuvius-lite`, CLI, streaming S3, Conv-LoRA, verificacion): https://github.com/archie-fox/vesuvius-lite
- Demo interactivo en CPU: https://huggingface.co/spaces/archie-fox/vesuvius-lite-demo
- Checkpoints upstream: `scrollprize/ink_9um`, `ruiconte/argus-v3`, `domenicor046/reader-v3`, `domenicor046/reader-v4`, `domenicor046/scribble-pu`, `evilaliv3/rectina`
- Etiquetas supervisadas (CC BY-NC 4.0): `evilaliv3/vesuvius-supervised-labels`
- Verificacion: `SHA256SUMS.txt` y `manifest.json` en el repositorio de Hugging Face
