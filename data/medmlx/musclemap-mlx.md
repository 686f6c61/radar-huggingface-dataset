# MedMLX/musclemap-mlx

## Resumen

MuscleMap v1.4 es un modelo de segmentacion de imagenes medicas en 3D que identifica 113 estructuras anatomicas de musculo y hueso en estudios de RM y TC en formato NIfTI. El modelo original es obra del consorcio MuscleMap (McKay et al., 2024) y estos pesos han sido convertidos por MedMLX para ejecutarse en Apple Silicon mediante MLX y Metal, sin reentrenamiento ni cuantizacion.

La red es una UNet 2D de MONAI con 1 canal de entrada y 114 canales de salida (113 etiquetas anatomicas mas fondo), con 26,2 millones de parametros. Su interes practico es que lleva segmentacion anatomica multietiqueta de cuerpo entero a ordenadores personales con chip Apple, evitando depender de GPUs dedicadas en la nube para procesar volumenes medicos.

La relevancia actual reside en la combinacion de licencia MIT, paridad numerica verificada frente a la referencia en PyTorch/MONAI y un ecosistema empaquetado (paquete `musclemap-mlx` en PyPI y servidor MCP de MedMLX) que facilita integrar la inferencia en flujos de trabajo clinicos o de investigacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | UNet 2D de MONAI (1 canal de entrada, 114 canales de salida) |
| Parametros totales | 26.216.968 (46 tensores float32) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de segmentacion de imagen); procesado por bloques de 8 cortes con solapamiento gaussiano del 90 % |
| Tipos de cuantizacion | float32 (`source-fp32`, paridad con la referencia) y float16 (`fast-fp16`, por defecto); no se ha realizado cuantizacion de los pesos |
| Idiomas soportados | No disponible (no es un modelo linguistico) |
| Licencia | MIT (checkpoint y configuracion del publicador) |
| Formato de pesos | safetensors (bundle MLX), con `config.json`, `labels.json`, `conversion.json`, `LICENSE` y `NOTICE` |

## Arquitectura y entrenamiento

MuscleMap es una UNet 2D de MONAI con una unica imagen de entrada y 114 canales de salida. Las salidas corresponden a identificadores anatomicos originales (no a indices consecutivos de canal): 113 estructuras de musculo y hueso mas la clase de fondo. `labels.json` conserva los identificadores, nombres, lados y regiones anatomicas originales. La imagen se procesa por bloques de 8 cortes con un solapamiento gaussiano del 90 %, la normalizacion se calcula por bloque y los logits se restauran a la rejilla de entrada antes del argmax.

Los pesos son los publicados por el consorcio MuscleMap en Zenodo (registro 21929873), correspondientes a la revision 35a2138 del repositorio original. La conversion a MLX preserva exactamente los 46 tensores float32, sin entrenamiento ni cuantizacion adicional; `conversion.json` documenta el inventario y la revision de origen. No se han publicado detalles sobre el dataset de entrenamiento, el numero de tokens o imagenes, ni sobre el uso de RLHF/DPO (no aplicable a este tipo de modelo) en la informacion disponible.

La verificacion de paridad en precision `source-fp32` frente a MONAI 1.3.2 y PyTorch 2.4.1 muestra coincidencia voxel a voxel en los volumenes completos de test del TotalSegmentator compact (TC de 122x101x30 y RM de 117x91x20), con error maximo en logits restaurados de 9,92e-5 y 1,03e-4 respectivamente (atol=5e-4, rtol=1e-5). En modo `fast-fp16` difiere de la referencia en 17 de 369.660 voxeles en TC y 10 de 212.940 en RM.

## Capacidades

- Segmentacion anatomica multietiqueta en 3D de 113 estructuras de musculo y hueso en RM y TC en formato NIfTI.
- Asignacion de identificadores separados para estructuras laterales (por ejemplo, psoas mayor izquierdo y derecho).
- Restauracion de logits a la rejilla original y remapeo de canales a identificadores anatomicos originales.
- Retencion de la componente conectada mayor por etiqueta tras el argmax.
- Ejecucion en Apple Silicon mediante MLX y Metal, con precision seleccionable (`fast-fp16` o `source-fp32`).
- Integracion via CLI de MedMLX y servidor MCP, ademas de la API Python del paquete `musclemap-mlx`.
- Medida de volumen por estructura a partir del conteo de voxeles y el espaciado del estudio.
- No dispone de capacidades de generacion de texto, razonamiento, codigo, agentes, tool calling ni multilingues.

## Casos de uso

- Cuantificacion de volumen muscular en investigacion: el modelo segmenta cada musculo con su identificador y lado, lo que permite calcular volumenes (voxeles x volumen de voxel) por estructura en cohortes de RM de cuerpo entero, definiendo previamente un alcance anatomico comun.
- Analisis de sarcopenia y composicion corporal: segmentar 113 estructuras de musculo y hueso en TC abdominal permite obtener areas y volumenes por region de forma reproducible, con una inferencia coste cero en GPU al ejecutarse en un Mac con Apple Silicon.
- Segmentacion de RM de cuerpo entero para estudios longitudinales: la paridad numerica en `source-fp32` con la referencia de MONAI y PyTorch facilita reproducir resultados publicados sin reimplementar el pipeline.
- Integracion en asistentes de analisis con MCP: el servidor MCP de MedMLX expone la segmentacion como herramienta invocable por un agente, por ejemplo para lanzar la segmentacion de un NIfTI y devolver la ruta de la mascara y el volum¬en estimado.
- Preprocesado de datasets de imagen medica: generar mascaras multietiqueta antes de entrenar otros modelos (clasificacion, registro o modelos de volumen) con una licencia MIT y sin dependencias de GPU dedicada.
- Revision rapida en escritorio: para un radiologo o investigador que trabaja en un Mac, ejecutar `medmlx run musclemap image_path=... output_dir=...` sobre estudios anonimizados reduce el coste de infraestructura frente a servidores con A100/H100.
- Comparacion de estudios con cobertura distinta: el modelo expone las etiquetas por lado y permite inspeccionar las mascaras antes de comparar volumenes, lo que ayuda a detectar diferencias de cobertura (el ejemplo de la model card muestra psoas izquierdo de 544 voxeles y derecho de 412 con voxeles de 3 mm, 14,688 y 11,124 mL, en una TC abdominal de 90 mm).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Los unicos datos cuantitativos son de paridad de implementacion, no de precision anatomica frente a segmentaciones manuales:

| Prueba | Volumen | Modo | Diferencia frente a la referencia (MONAI 1.3.2 / PyTorch 2.4.1) |
|---|---|---|---|
| Paridad TC | TotalSegmentator compact CT, 122x101x30 | source-fp32 | 0 voxeles distintos; error maximo en logits 9,92e-5 |
| Paridad TC | TotalSegmentator compact CT, 122x101x30 | fast-fp16 | 17 de 369.660 voxeles distintos |
| Paridad RM | TotalSegmentator compact MRI, 117x91x20 | source-fp32 | 0 voxeles distintos; error maximo en logits 1,03e-4 |
| Paridad RM | TotalSegmentator compact MRI, 117x91x20 | fast-fp16 | 10 de 212.940 voxeles distintos |

## Requisitos de hardware

- Modelo de 26,2 millones de parametros: los pesos en float32 ocupan aproximadamente 105 MB; el repositorio completo ocupa 0,1 GB.
- VRAM/memoria estimada para inferencia: no disponible de forma explicita; el modelo se ejecuta en memoria unificada de Apple Silicon mediante MLX y Metal.
- GPU recomendadas: chips de Apple Silicon (serie M, con Metal); no se indican modelos concretos de GPU NVIDIA en la informacion proporcionada.
- No se indica compatibilidad con GPU de consumo tipo RTX 4090; en esos entornos habria que usar el checkpoint original con MONAI/PyTorch en lugar de la conversion MLX.
- Opciones de despliegue: CLI de MedMLX (`medmlx run musclemap ...`), servidor MCP de MedMLX, paquete Python `musclemap-mlx>=0.5.3` y uso de una copia local del bundle como `weights_path`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de datos comparativos con modelos equivalentes (segmentacion anatomica multietiqueta en RM/TC), salvo la referencia a TotalSegmentator como origen de los volumenes de prueba y a MONAI 1.3.2 / PyTorch 2.4.1 como implementacion de referencia para la paridad. No se comparan parametros, contexto ni rendimiento porque esos datos no estan disponibles.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MuscleMap v1.4 (MLX) | 26.216.968 | No aplica | No disponible | MIT | Hugging Face (`MedMLX/musclemap-mlx`), Zenodo y GitHub original |
| MuscleMap v1.4 (original, MONAI/PyTorch) | No disponible | No aplica | Referencia de paridad | MIT | GitHub `MuscleMap/MuscleMap`, Zenodo 21929873 |
| Otros modelos de segmentacion anatomica | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- La paridad verificada es de implementacion (salida identica o casi identica a la referencia) sobre dos volumenes compactos de test; no mide la precision anatomica frente a segmentaciones manuales ni la cobertura de todas las estructuras.
- Los datos de entrenamiento, la composicion del dataset y posibles sesgos no se documentan en la informacion disponible; pueden existir sesgos de poblacion o de protocolo de adquisicion propios del modelo original.
- El tamano de bloque (chunk size) afecta a la normalizacion; hay que usar el mismo tamano en comparaciones con la referencia.
- `fast-fp16` introduce pequenas diferencias frente a la referencia (17 y 10 voxeles en los volumenes de prueba); para reproducir mascaras de manera estricta se recomienda `source-fp32`.
- Los volumenes calculados describen solo la parte de la estructura incluida en el campo de vision del estudio; estudios con distinta cobertura pueden producir volumenes diferentes de forma artificial.
- La licencia MIT del checkpoint y la configuracion no incluye, en la informacion disponible, aclaraciones sobre uso clinico ni regulacion de dispositivos medicos; no debe asumirse idoneidad para diagnostico sin validacion adicional.
- El modelo no es linguistico ni tiene capacidades de generacion, razonamiento o tool calling; cualquier uso en agentes debe orquestarse externamente (por ejemplo, mediante el servidor MCP de MedMLX).
- Requiere formato NIfTI y ejecucion nativa en Apple Silicon (MLX/Metal); no hay metricas publicadas de latencia ni de rendimiento en GPU NVIDIA en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/MedMLX/musclemap-mlx
- Pagina del modelo: https://medmlx.org/models/musclemap-mlx/
- Empezar con MedMLX: https://medmlx.org/get-started/
- Repositorio GitHub de MedMLX MuscleMap: https://github.com/MedMLX/musclemap-mlx
- Documentacion tecnica de la conversion: https://github.com/MedMLX/musclemap-mlx/blob/main/docs/technical.md
- Repositorio MedMLX (CLI y servidor MCP): https://github.com/MedMLX/medmlx
- Paquete en PyPI: https://pypi.org/project/musclemap-mlx/
- Checkpoint original en Zenodo: https://zenodo.org/records/21929873
- Repositorio original MuscleMap: https://github.com/MuscleMap/MuscleMap
- Revision de origen 35a2138: https://github.com/MuscleMap/MuscleMap/tree/35a2138a4a3a63be713bae5584632ffc6433b960
- Flujo de medicion de volumen: https://medmlx.org/workflows/muscle-volume/
- Articulo de MuscleMap (J Imaging, 2024): https://doi.org/10.3390/jimaging10110262
- Articulo de MedMLX (medRxiv, 2026): https://www.medrxiv.org/content/10.64898/2026.10.28.26366762v1
- Archivos del repositorio en Hugging Face: https://huggingface.co/MedMLX/musclemap-mlx/tree/main
