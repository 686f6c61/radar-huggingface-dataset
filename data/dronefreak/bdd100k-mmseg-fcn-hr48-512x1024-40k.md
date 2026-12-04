# dronefreak/bdd100k-mmseg-fcn-hr48-512x1024-40k

## Resumen

El modelo `dronefreak/bdd100k-mmseg-fcn-hr48-512x1024-40k` es un checkpoint de segmentacion semantica de imagenes para escenas de conduccion, entrenado sobre el conjunto de datos BDD100K. Se trata de la reproduccion y espejo del checkpoint publicado por Berkeley en 2021, generado con la libreria MMSegmentation (version 0.14.1) y la configuracion FCN con backbone HRNetV2-W48. El autor lo distribuye junto con las predicciones de validacion originales, un entorno de dependencias fijado y un script de inferencia (`infer.py`), lo que facilita su verificacion y uso reproducible.

La tarea que resuelve es la segmentacion semantica en 19 clases de escenas de trafico (carretera, acera, coche, persona, senales, etc.), un componente clasico en pipelines de conduccion autonoma y analisis de video de trafico. El modelo no es un modelo de lenguaje ni un transformer generativo: es una red convolucional de segmentacion con backbone de alta resolucion, con 65,9 millones de parametros totales y pesos en formato safetensors.

Su relevancia actual es la de un artefacto de referencia: un checkpoint historico de Berkeley que estaba alojado en un servidor institucional y que aqui se espeja con verificacion pixel a pixel de las predicciones originales, con licencia BDD100K (uso educativo, de investigacion y sin animo de lucro) y con un `model-index` que declara un mIoU de validacion de 63,63.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FCN (Fully Convolutional Network) con backbone HRNetV2-W48; segmentacion semantica densa |
| Parametros totales | 65.944.195 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision); entrada de imagen 1280 x 720, entrenamiento con recortes de 512 x 1024 |
| Tipos de cuantizacion | no disponible (pesos en safetensors y `.pth`; no se documentan variantes GGUF/INT8) |
| Idiomas soportados | no disponible (no es un modelo linguistico) |
| Licencia | BDD100K (`license: other`, `license_name: bdd100k`); uso educativo, de investigacion y sin animo de lucro |
| Formato de pesos | safetensors (`model.safetensors`) y `.pth` original; configuracion en `config.json` y `original_config.py` |

## Arquitectura y entrenamiento

La arquitectura combina un backbone HRNetV2-W48 (Deep High-Resolution Representation Learning for Visual Recognition, TPAMI 2020) con una cabeza FCN para segmentacion semantica densa. HRNet mantiene representaciones de alta resolucion a lo largo de toda la red mediante ramas paralelas con intercambio de informacion, lo que preserva detalle espacial fino, algo critico en escenas de conduccion donde objetos pequenos (senales, peatones lejanos) deben delimitarse con precision. La salida es un mapa de 19 clases a resolucion de entrada.

El entrenamiento se realizo sobre el split `sem_seg` de BDD100K (7.000 imagenes) durante 40.000 iteraciones, con SGD (learning rate 0.01, momentum 0.9, weight decay 0.0005), scheduler polinomial, 2 imagenes por GPU, reescalado a 1280 x 720 con ratio entre 0.5 y 2.0, recortes de 512 x 1024 y augmentacion por volteo horizontal. El backbone se inicializo desde `open-mmlab://msra/hrnetv2_w48`. El checkpoint fue guardado el 19 de junio de 2021 con mmseg 0.14.1+2603216. No se documenta uso de RLHF, DPO ni tecnicas de alineacion, por tratarse de una tarea supervisada de vision.

## Capacidades

- Segmentacion semantica densa de imagenes de escenas de conduccion en 19 clases (orden definido en `config.json`).
- Procesamiento de imagen suelta, carpetas de imagenes, archivos de video y webcam mediante `infer.py`.
- Generacion opcional de mascaras PNG con ids de clase (0-18) mediante el flag `--masks`.
- Inferencia en GPU (CUDA 11.8) y en CPU (entorno `requirements-cpu.txt`).
- Verificacion de reproducibilidad: 947 de 1.000 mapas de validacion son pixel-identicos a las predicciones de Berkeley; 55 pixeles difieren en total.
- Carga estricta de pesos en la configuracion almacenada, con clases y paleta coincidentes.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues; no es un modelo generativo.

## Casos de uso

- Analisis de video de trafico: procesar grabaciones de camaras de vigilancia o dashcam con `infer.py` para obtener mapas de clases por fotograma y calcular ocupacion de carril, presencia de peatones o densidad de vehiculos.
- Preetiquetado para anotacion: usar las mascaras generadas como punto de partida en herramientas de anotacion, reduciendo el coste de etiquetar nuevas imagenes de conduccion antes de la revision humana.
- Baseline academico reproducible: servir como referencia fija (mIoU 63,63 en validacion) para comparar nuevas arquitecturas de segmentacion sobre BDD100K con un entorno y pesos verificados.
- Deteccion de zonas transitables: extraer las clases carretera y acera para alimentar modulos de planificacion de trayectoria o mapas de coste en prototipos de conduccion autonoma.
- Monitorizacion de escenas nocturnas y diurnas: el checkpoint incluye demostracion sobre clips de dia y de noche, adecuado para evaluar robustez ante cambios de iluminacion en estudios comparativos.
- Investigacion en eficiencia: medir latencia (0,071 s/imagen en RTX 4070 SUPER, 2,21 s/imagen en 8 hilos de CPU) como referencia para estudiar el coste de alternativas mas ligeras o mas pesadas.
- Auditoria de checkpoints historicos: el espejo con predicciones originales y MD5 permite reproducir y validar resultados publicados en 2021 sin depender del servidor institucional original.

## Benchmarks y rendimiento

Datos declarados por el autor en el `model-index` y en la model card (mIoU en porcentaje sobre 19 clases; validacion con 1.000 imagenes, test con 2.000):

| Fuente | mIoU val | mIoU test |
|---|---|---|
| Berkeley, reportado | 63,63 | 56,11 |
| Predicciones de validacion de Berkeley, recalculadas aqui | 63,71 | no disponible |
| Esta copia (GPU) | 63,71 | no disponible |
| SysCV zoo, misma configuracion (ejecucion distinta) | 63,37 | 56,01 |

Notas del autor: las filas recalculadas usan las 1.000 mascaras del release `sem_seg` de 2018 con una unica matriz de confusion; los ficheros de puntuaciones de Berkeley listan valores por clase bajo nombres de clase desordenados (por ejemplo, el valor bajo `bicycle` corresponde al IoU de coche). El valor de validacion del `model-index` (63,63) es el reportado por Berkeley, marcado como no verificado.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; con 65,9 millones de parametros y entrada de 1280 x 720, el checkpoint cabe holgadamente en GPUs de consumo (el autor reporta ejecucion en una RTX 4070 SUPER).
- GPU recomendadas: cualquier GPU NVIDIA con CUDA 11.8 y al menos unos pocos GB de VRAM; el autor valida en RTX 4070 SUPER. No se documentan pruebas en A100 o H100.
- Cabe en GPU de consumo: si, segun la verificacion del autor en RTX 4070 SUPER.
- Opciones de despliegue: MMSegmentation 0.30.0 con mmcv-full 1.7.2, torch 2.0.1 y Python 3.10 (entornos `requirements-cu118.txt` y `requirements-cpu.txt`); script `infer.py` incluido. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: 0,071 s/imagen en RTX 4070 SUPER (incluyendo decodificacion JPEG) y 2,21 s/imagen en 8 hilos de CPU. El throughput agregado por lote no se documenta.

## Comparativa con modelos similares

No se dispone de datos de otros checkpoints en la informacion proporcionada mas alla de las dos ejecuciones de la misma configuracion (Berkeley y SysCV zoo). Comparativa disponible:

| Modelo | Parametros | Contexto/entrada | mIoU val | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (FCN + HRNetV2-W48, Berkeley) | 65,9 M | 1280 x 720 | 63,63 (reportado) / 63,71 (recalculado) | BDD100K (uso no comercial) | Hugging Face |
| SysCV zoo, misma configuracion (ejecucion distinta) | no disponible | no disponible | 63,37 | no disponible | pesos perdidos segun la model card |

No se han encontrado en la informacion disponible otros modelos comparables con especificaciones verificables.

## Limitaciones y advertencias

- Licencia restrictiva: BDD100K permite uso educativo, de investigacion y sin animo de lucro; el uso comercial requiere atencion a los terminos del `LICENSE.txt`.
- Dominio limitado: entrenado exclusivamente en escenas de conduccion de BDD100K; el rendimiento fuera de ese dominio (interiores, imagenes aereas, otros paises) no esta caracterizado.
- Solo 19 clases: no cubre categorias fuera del esquema de BDD100K; las clases no representadas se asignaran a alguna de las existentes.
- Sin datos de sesgo: no se documentan analisis de sesgo por geografia, iluminacion, clima o demografia.
- Riesgo de error en objetos pequenos o lejanos: aunque HRNet preserva alta resolucion, no hay metricas por clase publicadas en la informacion disponible.
- Discrepancias menores de reproducibilidad: 55 pixeles difieren en total respecto a las predicciones de Berkeley en GPU, con causa desconocida; los ficheros de puntuaciones originales tienen nombres de clase desordenados.
- Sin cuantizaciones documentadas: no hay variantes INT8/FP16 validadas ni formatos alternativos (ONNX, TensorRT) en el repositorio.
- Entorno antiguo: depende de torch 2.0.1, mmcv-full 1.7.2 y mmsegmentation 0.30.0; la integracion con stacks modernos puede requerir adaptaciones.
- No es un modelo generativo: no admite prompts, tool calling ni razonamiento; cualquier expectativa de ese tipo es inaplicable.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/bdd100k-mmseg-fcn-hr48-512x1024-40k
- Licencia BDD100K: https://huggingface.co/dronefreak/bdd100k-mmseg-fcn-hr48-512x1024-40k/blob/main/LICENSE.txt
- Dataset espejo: https://huggingface.co/datasets/dronefreak/BDD100K-Semantic-Segmentation
- Paper del metodo (HRNet, TPAMI 2020): https://arxiv.org/abs/1908.07919
- Paper de BDD100K (CVPR 2020): https://arxiv.org/abs/1908.07919 (referencia citada en la model card para el dataset; el bibtex de BDD100K figura en la propia model card)
- Servidor original de Berkeley (checkpoints mmseg): http://128.32.162.150/bdd100k/models/mmseg/
- Demo banner (video): https://huggingface.co/dronefreak/bdd100k-mmseg-fcn-hr48-512x1024-40k/resolve/main/assets/demo_banner.mp4
