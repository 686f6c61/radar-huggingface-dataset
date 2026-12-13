# cellmap/onnx-web-models

## Resumen

CellMap ONNX web models es una coleccion de modelos de segmentacion 3D de organulos celulares en imagenes de microscopia electronica FIB-SEM, desarrollada por el equipo CellMap y publicada en Hugging Face bajo el identificador `cellmap/onnx-web-models`. No se trata de un modelo de lenguaje, sino de una familia de redes neuronales convolucionales 3D (U-Net y ResU-Net con convoluciones validas) exportadas a formato ONNX para su ejecucion en el navegador mediante `onnxruntime-web` y WebGPU, integradas en el cliente serverless de cellmap-flow.

El repositorio agrupa seis configuraciones de modelo (`setup_53`, `setup_54`, `setup_55`, `setup_56`, `setup_61` y `setup_67`) que cubren tres dianas biologicas: afinidades de mitocondrias (mito_affinities), nucleos (nuc) y retículo endoplasmico (er). Los tamanos oscilan entre 5,6M y 10,7M de parametros, con resoluciones de voxel de 8, 16, 128 y 256 nanometros segun el organulo. Cada modelo se ofrece en dos variantes de grafo (reescritura Conv3d a Conv2d sobre batch plegado en profundidad, recomendada para WebGPU, y Conv3d nativo para runtimes con convolucion 3D rapida) y en precision fp32 y fp16.

La relevancia actual radica en que demuestra la viabilidad de ejecutar segmentacion volumetrica de imagenes de microscopia electronica directamente en el navegador del cliente, sin necesidad de infraestructura GPU en servidor, gracias a la reescritura de convoluciones 3D y al uso de WebGPU. El repositorio ocupa 3,1 GB e incluye pesos en formato ONNX.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN 3D: ResUNet3DValid y Unet3dIso (convoluciones validas, sin padding) |
| Parametros totales | 5,6M (Unet3dIso) y 10,7M (ResUNet3DValid) por modelo |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; tamano de bloque de entrada fijo por fichero (`_in<N>` = N³ voxels), p. ej. 116³, 132³, 148³, 172³ |
| Tipos de cuantizacion | fp32 y fp16 (no se documentan otras cuantizaciones como int8) |
| Idiomas soportados | no aplica (modelo de vision cientifica, no linguistico) |
| Licencia | no disponible |
| Formato de pesos | ONNX (ficheros `.onnx` por variante de precision y tamano de bloque) |

## Arquitectura y entrenamiento

Los modelos son redes totalmente convolucionales 3D con convoluciones validas, lo que implica que la salida es de tamano N−88 por eje para una entrada de N³ voxeles (88 voxeles de contexto se pierden por eje y por bloque). Se ofrecen dos familias: `Unet3dIso` (5,6M de parametros) y `ResUNet3DValid` (10,7M de parametros), esta ultima con conexiones residuales. Las salidas son logits crudos en float32 con forma `[1,C,z',y',x']`, sobre los que debe aplicarse sigmoide o umbralizarse en cero. La normalizacion de entrada es `uint8 / 255 * 2 - 1`.

El repositorio incluye dos disposiciones de grafo con los mismos pesos: la variante recomendada reescribe cada Conv3d como Conv2d sobre un batch plegado en profundidad, lo que acelera la inferencia aproximadamente 16× en WebGPU; la variante `conv3d/` mantiene nodos Conv3d nativos para runtimes con convolucion 3D rapida (onnxruntime CUDA/CPU, TensorRT). Se documentan checkpoints de entrenamiento (p. ej. 260000, 340000, 350000, 20000 pasos) y valores de F1 de validacion, pero no se detalla la composicion del dataset de entrenamiento, el numero de tokens (no aplica) ni si hubo tecnicas de refinamiento tipo RLHF (no aplica a vision).

## Capacidades

- Segmentacion volumetrica 3D de mitocondrias mediante mapas de afinidad en tres ejes (mito_aff_z, mito_aff_y, mito_aff_x) a 16 nm de voxel.
- Segmentacion de nucleos (canal unico `nuc`) a 128 nm y 256 nm de voxel.
- Segmentacion de retículo endoplasmico (canal unico `er`) a 8 nm de voxel.
- Inferencia en navegador con `onnxruntime-web` y WebGPU, con fallback a WASM (CPU) en fp32.
- Soporte de precision fp16 con cambios en menos del 0,05% de las decisiones `logit > 0` respecto a fp32.
- Procesamiento por bloques con solapamiento implicito de contexto (88 voxeles por eje).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues; es un modelo puramente de vision cientifica.

## Casos de uso

- Segmentacion interactiva de mitocondrias en el navegador: un investigador puede cargar un volumen FIB-SEM y obtener mapas de afinidad mitocondriales sin instalar software ni enviar datos a un servidor, usando `setup_54` o `setup_53` con bloques de 148³ o 172³ y precision fp16.
- Analisis de morfologia nuclear en cribados de alto rendimiento: `setup_56` y `setup_55` permiten cuantificar volumenes y formas nucleares a 128 nm de voxel directamente en el cliente web, util para experimentos de imagen de celulas completas.
- Segmentacion de retículo endoplasmico a alta resolucion: `setup_67` a 8 nm de voxel sirve para estudiar la continuidad y morfologia del ER en reconstrucciones de volumen de alta resolucion.
- Integracion en pipelines de microscopia electronica basados en web: el cliente serverless de cellmap-flow puede encadenar la descarga del bloque, la inferencia ONNX y la visualizacion, reduciendo costes de infraestructura GPU.
- Prototipado rapido y docencia: al ejecutarse en WebGPU sobre GPUs de portatil (Apple M-series documentado), permite demostraciones y validacion de hipotesis sin cluster.
- Preprocesado en el borde para reducir transferencia de datos: la segmentacion se realiza en el navegador del microscopista y solo se envian las mascaras resultantes, lo que disminuye el ancho de banda y mejora la privacidad de los datos biologicos.
- Comparacion de arquitecturas (Unet3dIso frente a ResUNet3DValid) sobre los mismos datos, ya que ambos grafos comparten pesos y salidas hasta el redondeo en coma flotante.

## Benchmarks y rendimiento

La model card proporciona F1 de validacion por modelo y tiempos de inferencia en WebGPU (Chrome, GPU Apple M-series, EM real). No se han publicado resultados de benchmarks estandar tipo MMLU, HumanEval o GSM8K, que no aplican a este dominio.

| Modelo | Diana | Voxel | Arquitectura | Parametros | Checkpoint | F1 validacion |
|---|---|---|---|---|---|---|
| setup_54 | mito_affinities (3 ch) | 16 nm | ResUNet3DValid | 10,7M | 260000 | 0,958 |
| setup_53 | mito_affinities (3 ch) | 16 nm | Unet3dIso | 5,6M | 340000 | 0,955 |
| setup_56 | nuc (1 ch) | 128 nm | ResUNet3DValid | 10,7M | 350000 | 0,765 |
| setup_55 | nuc (1 ch) | 128 nm | Unet3dIso | 5,6M | 330000 | 0,645 |
| setup_61 | nuc (1 ch) | 256 nm | ResUNet3DValid | 10,7M | 20000 | 0,738 |
| setup_67 | er (1 ch) | 8 nm | ResUNet3DValid | 10,7M | 20000 | 0,806 |

Rendimiento en WebGPU (ms por bloque en estado estacionario y Mvox/s de salida):

| Modelo | Bloque entrada → salida | fp32 ms | fp16 ms | Aceleracion fp16 | Mvox/s fp32 / fp16 |
|---|---|---|---|---|---|
| setup_54 | 148³ → 60³ | 1203 | 905 | 1,33× | 0,18 / 0,24 |
| setup_54 | 132³ → 44³ | 796 | 573 | 1,39× | 0,11 / 0,15 |
| setup_54 | 116³ → 28³ | 516 | 323 | 1,60× | 0,04 / 0,07 |
| setup_53 | 172³ → 84³ | 1137 | 741 | 1,53× | 0,52 / 0,80 |
| setup_53 | 140³ → 52³ | 533 | 336 | 1,59× | 0,26 / 0,42 |
| setup_53 | 124³ → 36³ | 348 | 157 | 2,22× | 0,13 / 0,30 |
| setup_56 | 148³ → 60³ | 1208 | 921 | 1,31× | 0,18 / 0,23 |
| setup_56 | 132³ → 44³ | 811 | 574 | 1,41× | 0,11 / 0,15 |
| setup_56 | 116³ → 28³ | 527 | 324 | 1,63× | 0,04 / 0,07 |
| setup_55 | 172³ → 84³ | 1080 | 758 | 1,42× | 0,55 / 0,78 |

## Requisitos de hardware

- VRAM estimada: los ficheros ONNX pesan entre 11 MB (fp16, Unet3dIso) y 43 MB (fp32, ResUNet3DValid), por lo que la huella de pesos en GPU es minima; el consumo dominante es el de las activaciones intermedias del bloque de entrada (hasta 172³ voxeles).
- GPU recomendadas: el benchmark documentado usa GPU Apple M-series; para la variante `conv3d/` nativa se sugiere onnxruntime CUDA/CPU o TensorRT, lo que implica GPUs NVIDIA (A100, H100, RTX 4090) como opciones naturales, aunque no se aportan cifras concretas para ellas.
- Cabe en GPUs de consumo: si, la variante WebGPU esta pensada para ejecutarse en el navegador sobre GPUs integradas o de portatil; no se documenta el rendimiento en RTX 4090 ni en GPUs de escritorio.
- Opciones de despliegue: `onnxruntime-web` con WebGPU (recomendado para la variante Conv2d reescrita) y fallback WASM en fp32; `onnxruntime` CUDA/CPU o TensorRT para la variante Conv3d nativa.
- Latencia y throughput: entre 157 ms y 1208 ms por bloque segun modelo y precision, con tasas de 0,04 a 0,80 Mvox/s de salida; fp16 es entre 1,31× y 2,22× mas rapido que fp32.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada. La model card no incluye comparaciones con otras soluciones de segmentacion de microscopia electronica (por ejemplo, variantes de CellMap fuera de este repositorio u otros modelos de segmentacion 3D), por lo que la comparativa se limita a las diferencias internas entre las seis configuraciones ya tabuladas en la seccion de benchmarks.

## Limitaciones y advertencias

- La licencia no esta disponible en la informacion proporcionada, por lo que no puede confirmarse el uso comercial; es imprescindible verificar los terminos antes de cualquier despliegue en produccion.
- Las convoluciones son validas: se pierden 88 voxeles de contexto por eje en cada bloque, lo que obliga a solapar bloques y descarta los bordes de cada inferencia.
- El tamano de entrada es fijo por fichero; no hay soporte documentado para resoluciones arbitrarias sin reexportar el grafo.
- Los modelos estan especializados en tres organulos (mitocondrias, nucleos, ER) sobre datos FIB-SEM; no se documenta su generalizacion a otras modalidades de imagen ni a otras especies o condiciones experimentales.
- El F1 de validacion varia notablemente: 0,958 para mitocondrias frente a 0,645 para nucleos con Unet3dIso a 128 nm, lo que indica un rendimiento desigual entre dianas.
- La variante fp16 altera hasta un 0,05% de las decisiones de umbral, aceptable en la mayoria de casos pero no exacto.
- El rendimiento medido corresponde a WebGPU en Chrome sobre GPU Apple M-series; no se garantizan las mismas cifras en otros navegadores, GPUs o el fallback WASM.
- No se documentan sesgos, riesgos de alucinacion ni limitaciones idiomaticas porque el modelo no genera texto; los riesgos se limitan a errores de segmentacion y a la calidad de los datos de entrada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/cellmap/onnx-web-models
- Cliente serverless de cellmap-flow: https://github.com/mzouink/cellmap-flow/tree/serverless
- onnxruntime-web: https://onnxruntime.ai/
- Ficheros de ejemplo (setup_54, fp32, 148³): https://huggingface.co/cellmap/onnx-web-models/resolve/main/setup_54/setup_54_mito_affinities_16nm_in148_fp32.onnx
- Ficheros de ejemplo (setup_54, fp16, 148³): https://huggingface.co/cellmap/onnx-web-models/resolve/main/setup_54/setup_54_mito_affinities_16nm_in148_fp16.onnx
- Ficheros de ejemplo (setup_53, fp32, 172³): https://huggingface.co/cellmap/onnx-web-models/resolve/main/setup_53/setup_53_mito_affinities_16nm_in172_fp32.onnx
- Ficheros de ejemplo (setup_56, fp32, 148³): https://huggingface.co/cellmap/onnx-web-models/resolve/main/setup_56/setup_56_nuc_128nm_in148_fp32.onnx
- Ficheros de ejemplo (setup_55, fp32, 172³): https://huggingface.co/cellmap/onnx-web-models/resolve/main/setup_55/setup_55_nuc_128nm_in172_fp32.onnx
