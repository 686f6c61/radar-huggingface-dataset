# archie-fox/vesuvius-lite-onnx

## Resumen

vesuvius-lite-onnx es una coleccion de checkpoints ONNX cuantizados en INT8 de ocho modelos publicos del Vesuvius Challenge, la competicion de vision por computador dedicada a la lectura de papiros carbonizados de Herculano mediante tomografia. El autor es archie-fox y los modelos originales en FP32 proceden de terceros con licencia MIT: `evilaliv3/rectina`, `ruiconte/argus-v3`, `domenicor046/reader-v3`, `domenicor046/reader-v4`, `domenicor046/scribble-pu` y `scrollprize/ink_9um`.

Cada checkpoint es una red neuronal de tipo U-Net 2.5D (arquitectura `Local3DStem2DUNet`, la misma de `scrollprize/ink_9um`) que, a partir de un apilado de cortes de rayos X, predice la probabilidad de que cada voxel/superficie contenga tinta. Lo relevante ahora es la cuantizacion `DynConv` INT8 sin calibracion, que reduce cada modelo a unos 35,96 MB (45,70 MB en `reader-v4`) con perdidas de precision AP por debajo de 0,002 frente a FP32 y correlacion de probabilidades por encima de 0,998.

El objetivo practico es ejecutar la inferencia sin PyTorch: los ONNX se cargan con `vesuvius-lite v0.8.0`, que ademas implementa streaming desde S3 sobre OME-Zarr, ensembles de varios modelos, normalizacion por modelo y mosaicos quiralizados forward/reverse.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `Local3DStem2DUNet` (U-Net 2.5D con stem 3D local), 64 nodos `InstanceNormalization` |
| Parametros totales | no disponible (tamano en disco de 35,96 MB en 7 de los 8 modelos; 45,70 MB en `reader-v4`) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; entrada de tiles espaciales de 128, 256 o 384 px (multiplos de 32) con 17 canales en el eje Z en los modelos Rectina con ejes dinamicos |
| Tipos de cuantizacion | INT8 dinamico (`DynConv`, `--quant-scope auto`); `reader-v4` cuantiza solo encoder y deja decoder en FP32; tambien disponible FP32 sin cuantizar en los repos upstream |
| Idiomas soportados | no aplica (modelo de vision, sin capacidades linguisticas) |
| Licencia | MIT (checkpoints cuantizados y upstreams; atribucion `evilaliv3/rectina`, Copyright (c) 2026 Giovanni Pellerano) |
| Formato de pesos | ONNX (INT8); upstreams en PyTorch `.pth` |

## Arquitectura y entrenamiento

Todos los modelos son variantes de la familia `Local3DStem2DUNet`: una U-Net 2D cuyo primer bloque incorpora un stem convolucional 3D local, de modo que la red procesa un volumen de cortes de tomografia y produce un mapa de probabilidad de tinta sobre la superficie del papiro. Los ocho checkpoints son redistribuciones de modelos ya entrenados por sus autores originales: `rectina` (presets m4, m5 y m6), `argus-v3`, `reader-v3`, `reader-v4`, `scribble-pu` e `ink_9um` (Seed 42, paso 075000).

La innovacion aportada por este repo no esta en el entrenamiento, sino en la exportacion y cuantizacion: `vesuvius-lite v0.8.0` aplica cuantizacion dinamica por capa (`DynConv`) sin conjunto de calibracion y exporta a ONNX. En `rectina-m5` y `rectina-m6` se han fijado ejes espaciales dinamicos (`['batch', 1, 17, 'height', 'width']`) que admiten tiles nativos de 128 y 384 px o cualquier multiplo de 32, con paridad declarada bit-exacta respecto a la version estatica de 256x256 y entradas FP32 exactas en los 64 nodos `InstanceNormalization`. Los metadatos de verificacion se publican en `SHA256SUMS.txt` y `manifest.json`.

## Capacidades

- Deteccion de tinta en superficies de papiros carbonizados a partir de apilados de tomografia (2.5D) procedentes de CT.
- Inferencia sobre tiles de 128, 256 o 384 px, y sobre cualquier multiplo de 32 en los modelos Rectina con ejes espaciales dinamicos.
- Ejecucion sin dependencias de PyTorch: los ONNX se consumen directamente.
- Streaming de datos desde S3 sobre OME-Zarr junto a superficies `.tifxyz`, gestionado por la herramienta `vesuvius-lite`.
- Ensembles de varios modelos (por ejemplo `rectina-m6,rectina-m5,argus-v3,reader-v4`) con normalizacion automatica por modelo.
- Normalizacion configurable: `zscore` o `robust-mad` con percentiles `[p1, p99]`, siendo esta ultima la nativa de Rectina.
- Mosaico quiralizado automatico forward/reverse (`--auto-polarity`) y filtro antiinundacion (`--antiflood`).
- Salida de mapas de probabilidad de tinta aptos para umbralizado y generacion de mascaras.
- No dispone de capacidades de generacion de texto, razonamiento, codigo, tool calling, agentes ni procesamiento de lenguaje natural.

## Casos de uso

- **Lectura de papiros de Herculano en volumenes de tomografia completos**: aplicar `rectina-m6-int8.onnx` con tiles de 384 px y normalizacion `robust-mad` sobre OME-Zarr servido desde S3, obteniendo mapas de probabilidad de tinta con AUC de 0,9241-0,9262 en el benchmark `onesheet-bench-pairs` sin necesidad de instalar PyTorch.
- **Ensembles de alta precision en produccion**: combinar `rectina-m6`, `rectina-m5`, `argus-v3` y `reader-v4` en un unico pipeline para reducir falsos positivos; el preset `rectina-m5` baja a 4.677 falsos positivos a 80 % de recall frente a 8.038 de `ink-9um`.
- **Despliegue en infraestructura modesta**: cada modelo pesa menos de 46 MB en INT8, de modo que la inferencia cabe en CPUs o GPUs de gama baja, algo relevante para equipos de investigacion sin clústeres dedicados.
- **Procesado por lotes de miles de fragmentos**: los scripts de `vesuvius-lite` permiten ejecutar `run` o `ensemble` sobre directorios de subvolumenes `.npy`, automatizando la generacion de mascaras de tinta para conjuntos grandes de chips.
- **Reproducibilidad y auditoria de resultados cientificos**: `SHA256SUMS.txt` y `manifest.json` permiten verificar que un resultado publicado se obtuvo con exactamente el mismo checkpoint cuantizado y la misma normalizacion.
- **Prototipado de nuevas variantes y Conv-LoRA**: el repositorio GitHub de `vesuvius-lite` incluye codigo, CLI y utilidades de verificacion que permiten comparar los ONNX frente a los `.pth` originales antes de entrenar adaptadores o ajustar hiperparametros.
- **Integracion de inferencia en aplicaciones web o moviles**: al ser ONNX, los modelos se pueden cargar con el runtime ONNX de distintos lenguajes sin arrastrar el ecosistema Python/PyTorch completo.

## Benchmarks y rendimiento

Resultados de `onesheet-bench-pairs` (4 rollos, 8 chips, protocolo `zscore`), tomados de la model card:

| Preset | Fichero | Checkpoint upstream | Tamano | Ambito de cuantizacion | AUC 4 rollos (DynConv) | Delta AP medio vs FP32 | r medio prob. | SQNR medio logit | FP@80%rec en `20260220213127` |
|---|---|---|---|---|---|---|---|---|---|
| `rectina-m6` | `rectina-m6-int8.onnx` | `evilaliv3/rectina` (`m6/ckpt_020000.pth`) | 35,96 MB | `all` (din.) | 0,9241 (0,9262 con `robust_mad`) | -0,00070 (+0,00020 con `robust_mad`) | 0,9994 | 30,80 dB | 1.667 (+112) |
| `rectina-m5` | `rectina-m5-int8.onnx` | `evilaliv3/rectina` (`m5/ckpt_040000.pth`) | 35,96 MB | `all` (din.) | 0,9164 (0,9193 con `robust_mad`) | +0,00047 (+0,00014 con `robust_mad`) | 0,9992 | 29,52 dB | 4.677 (-24) |
| `rectina-m4` | `rectina-m4-int8.onnx` | `evilaliv3/rectina` (`m4/ckpt_020000.pth`) | 35,96 MB | `all` | 0,9129 | -0,00047 | 0,9993 | 30,67 dB | 1.891 (-107) |
| `argus-v3` | `argus-v3-int8.onnx` | `ruiconte/argus-v3` (`argus-v3.pth`) | 35,96 MB | `all` | 0,9096 | -0,00139 | 0,9996 | 31,01 dB | 2.178 (-34) |
| `reader-v4` | `reader-v4-int8.onnx` | `domenicor046/reader-v4` (`reader-v4.pth`) | 45,70 MB | `encoder` (decoder FP32) | 0,9007 | -0,00188 | 0,9997 | 34,23 dB | 2.594 (-16) |
| `reader-v3` | `reader-v3-int8.onnx` | `domenicor046/reader-v3` (`reader-v3.pth`) | 35,96 MB | `all` | 0,8942 | +0,00094 | 0,9994 | 30,94 dB | 4.107 (+10) |
| `scribble-pu` | `scribble-pu-int8.onnx` | `domenicor046/scribble-pu` (`reader-pu-bhand.pth`) | 35,96 MB | `all` | 0,8520 | -0,00081 | 0,9995 | 31,60 dB | 6.093 (-53) |
| `ink-9um` | `ink-9um-int8.onnx` | `scrollprize/ink_9um` (`step-075000.pth`, seed 42) | 35,96 MB | `all` | 0,7190 | -0,00026 | 0,9982 | 28,78 dB | 8.038 (-59) |

Detalle adicional de los dos modelos con ejes dinamicos:

| Metrica | `rectina-m6-int8.onnx` | `rectina-m5-int8.onnx` |
|---|---|---|
| Tile nativo | 384 px | 128 px |
| Paridad vs estatico 256x256 | 0,0 max abs diff | 0,0 max abs diff |
| SQNR logit / prob. (`robust_mad`) | 32,27 dB / 40,15 dB | 30,42 dB / 38,45 dB |
| r (`robust_mad`) | 0,9996 | 0,9994 |

## Requisitos de hardware

- No se publican cifras de VRAM ni de latencia. Con pesos de 35,96-45,70 MB en INT8, la huella de memoria de los pesos es inferior a 50 MB; las activaciones de mayor tamano aparecen en los tiles de 384 px con 17 canales de profundidad.
- La ejecucion no requiere GPU: al ser ONNX, puede correr en CPU con el runtime de ONNX o con ONNX Runtime, y en GPU mediante los ejecution providers CUDA o TensorRT.
- No se especifican GPU recomendadas ni umbrales concretos para A100, H100 o RTX 4090.
- Opciones de despliegue: ONNX Runtime (varios lenguajes), las utilidades `vesuvius-lite run` y `vesuvius-lite ensemble`, y cualquier pipeline que acepte ONNX. No hay soporte declarado para vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje.
- El despliegue con S3 streaming y mosaico quiralizado se gestiona mediante el repositorio `archie-fox/vesuvius-lite`.

## Comparativa con modelos similares

| Modelo | Tamano | Ambito cuantizacion | AUC 4 rollos | Delta AP vs FP32 | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `rectina-m6-int8` | 35,96 MB | `all` | 0,9241 (0,9262 con `robust_mad`) | -0,00070 | MIT | Hub (este repo) |
| `rectina-m5-int8` | 35,96 MB | `all` | 0,9164 | +0,00047 | MIT | Hub (este repo) |
| `argus-v3-int8` | 35,96 MB | `all` | 0,9096 | -0,00139 | MIT | Hub (este repo) |
| `reader-v4-int8` | 45,70 MB | `encoder` | 0,9007 | -0,00188 | MIT | Hub (este repo) |
| `ink-9um-int8` | 35,96 MB | `all` | 0,7190 | -0,00026 | MIT | Hub (este repo) |

Los ocho presets comparten arquitectura y protocolo de evaluacion, por lo que la comparativa refleja el compromiso entre AUC y falsos positivos a recall fijo, no diferencias de tamano o licencia. No se dispone de comparacion con modelos de otras familias en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo de vision especializado: no procesa texto, no tiene capacidades multilingues y no sirve para tareas fuera del dominio de deteccion de tinta en tomografia.
- Las metricas dependen del protocolo de normalizacion: la AUC de `rectina-m6` pasa de 0,9241 a 0,9262 segun se use `zscore` o `robust_mad`; hay que fijar el protocolo al comparar resultados.
- Requisitos de entrada estrictos: tiles multiplos de 32 (128, 256, 384 px en los modelos Rectina dinamicos) y 17 canales en el eje Z; una entrada mal alineada invalida el resultado.
- `reader-v4` cuantiza solo el encoder y mantiene el decoder en FP32, por lo que su peso en disco (45,70 MB) y su comportamiento de memoria son distintos del resto.
- El repo original tiene 0 descargas y 1 like, y fue creado el 20 de diciembre de 2026: la validacion externa por terceros es practicamente inexistente y conviene verificar los hashes antes de usarlo.
- La licencia MIT permite uso comercial, pero obliga a conservar las atribuciones de los upstreams: `evilaliv3/rectina` (Copyright (c) 2026 Giovanni Pellerano), `ruiconte/argus-v3`, `domenicor046/reader-v3`, `domenicor046/reader-v4`, `domenicor046/scribble-pu` y `scrollprize/ink_9um`.
- No hay informacion sobre sesgos, robustez fuera de distribucion ni rendimiento en rollos distintos de los evaluados; la AUC cae de 0,924 a 0,719 entre el mejor y el peor preset, por lo que nunca debe asumirse un comportamiento uniforme.
- El benchmark de falsos positivos se refiere solo al fraccionamiento `20260220213127`, no a un conjunto amplio, lo que limita la generalizacion de esas cifras.

## Enlaces

- Hugging Face: https://huggingface.co/archie-fox/vesuvius-lite-onnx
- Repositorio GitHub de `vesuvius-lite`: https://github.com/archie-fox/vesuvius-lite
- Checkpoint upstream `evilaliv3/rectina`: https://huggingface.co/evilaliv3/rectina
- Checkpoint upstream `ruiconte/argus-v3`: https://huggingface.co/ruiconte/argus-v3
- Checkpoint upstream `domenicor046/reader-v3`: https://huggingface.co/domenicor046/reader-v3
- Checkpoint upstream `domenicor046/reader-v4`: https://huggingface.co/domenicor046/reader-v4
- Checkpoint upstream `domenicor046/scribble-pu`: https://huggingface.co/domenicor046/scribble-pu
- Checkpoint upstream `scrollprize/ink_9um`: https://huggingface.co/scrollprize/ink_9um
