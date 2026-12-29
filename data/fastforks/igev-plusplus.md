# fastforks/igev-plusplus

## Resumen
IGEV++ es un modelo de estimacion de disparidad estereo (stereo matching) publicado por Xu et al. (2025) que la organizacion fastforks empaqueta dentro de su framework homonimo. Se trata de una evolucion de IGEV-Stereo que incorpora volumenes de codificacion geometrica para rangos de disparidad pequenos, medios y grandes, agregados por separado y mezclados por pixel en la actualizacion del ConvGRU. El modelo toma un par de imagenes rectificadas (izquierda y derecha) y devuelve un mapa de disparidad en pixeles de la vista izquierda.

El repositorio de Hugging Face es unicamente una model card: no aloja pesos. fastforks descarga los pesos originales de los enlaces de los autores y los valida contra hashes SHA-256 documentados en el propio card. Se ofrecen cinco variantes segun el dataset de entrenamiento o evaluacion (eth3d, kitti12, kitti15, middlebury y sceneflow), con backend portable (PyTorch) y kernels CUDA optimizados.

Su relevancia actual radica en el rendimiento y el consumo: frente a la implementacion original en fp32 (2012 ms en Middlebury 2014 half, 994x1482), la version con kernels alcanza 332 ms (3,2x mas rapida que el backend portable y 6x frente al original) con 921 MiB de memoria reservada, con soporte adicional de `torch.compile` y TensorRT (494 ms en fp16 con 3765 MiB de pico).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red estereo con volumenes de codificacion geometrica y agregacion multi-escala (ConvGRU, 32 iteraciones) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no aplica (entrada = par de imagenes rectificadas; cualquier H x W >= 32, relleno a multiplo de 32) |
| Tipos de cuantizacion | no disponible (se menciona fp16 en pruebas de inferencia) |
| Idiomas soportados | no disponibles (tarea de vision estereo, sin procesamiento linguístico) |
| Licencia | Other / see-model-card (codigo MIT; los autores no declaran licencia separada para los pesos) |
| Formato de pesos | `.pth` (PyTorch) descargados de enlaces externos de Google Drive, validados por SHA-256 |

## Arquitectura y entrenamiento
IGEV++ extiende IGEV-Stereo con volumenes de codificacion geometrica para tres rangos de disparidad (pequeno, medio y grande), cada uno con 48 bins a 1/4 de resolucion, cubriendo hasta 768 px. Los volumenes se agregan por separado y se combinan por pixel dentro del bucle de actualizacion del ConvGRU, que ejecuta 32 iteraciones.

El entrenamiento se realiza sobre Freiburg SceneFlow (FlyingThings3D, Driving y Monkaa). Las cinco variantes publicadas cubren los datasets de referencia habituales en estereo (KITTI 2012, KITTI 2015, Middlebury, ETH3D y SceneFlow). No se proporciona informacion sobre el numero exacto de tokens o muestras, ni sobre uso de RLHF/DPO (no aplica en este dominio). La innovacion principal es la agregacion multi-escala por rangos de disparidad y el empaquetado optimizado de kernels CUDA que reduce latencia y memoria frente a la implementacion original.

## Capacidades
- Estimacion de disparidad estereo densa a partir de un par de imagenes rectificadas izquierda/derecha.
- Salida: mapa de disparidad en pixeles de la vista izquierda.
- Cobertura de rangos de disparidad amplios (hasta 768 px) gracias a los tres volumenes de 48 bins.
- Resolucion de entrada variable: cualquier H x W >= 32, con relleno a multiplo de 32. Probado hasta 1988x2880 en fp16.
- Backends: `portable` (PyTorch, CPU/CUDA) y `kernels` (kernels CUDA optimizados).
- Compatibilidad con `torch.compile` y exportacion a ONNX + TensorRT (fp16).
- No aplica: generacion de texto, tool calling, razonamiento multi-paso, capacidades linguisticas.

## Casos de uso
- Reconstruccion 3D y nubes de puntos: a partir del mapa de disparidad junto con la calibracion de la camara estereo se derivan profundidades que alimentan pipelines de reconstruccion (SLAM, fotogrametria). Adecuado porque produce disparidad densa a resoluciones altas (hasta 1988x2880 en fp16).
- Robotica movil y navegacion autonomica: percepcion de obstaculos con camaras estereo en tiempo real; con el backend de kernels a 332 ms en 994x1482 (y con TensorRT a 494 ms en fp16) cumple requisitos de baja latencia.
- Automocion (ADAS): la variante KITTI 2015 esta entrenada sobre conduccion real; util para deteccion de vehiculos y estimacion de profundidad a distancias de carretera.
- Drones y UAV: pares estereo con resolucion reducida en tiempo real sobre GPU consumer; el modelo funciona en RTX 5060 Ti 16 GB con picos de 6 GiB a alta resolucion.
- Inspeccion industrial: medicion de profundidad de piezas con camaras estereo calibradas; apto por su relleno a multiplos de 32 y soporte de resoluciones arbitrarias.
- Integracion en pipelines de vision por computador: exportar a ONNX/TensorRT y desplegar en servicios de inferencia; el tiempo de construccion de engine es de ~425 s una sola vez.
- Investigacion comparativa en estereo: las variantes eth3d, middlebury y sceneflow permiten evaluar y reproducir resultados en los datasets estandar de la literatura.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks cuantitativos (EPE, D1, Three-pixel error, MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Si se publican metricas de velocidad y memoria:

### Latencia y memoria (Middlebury 2014 half, 994x1482)

| Variante | Original fp32 (ms) | Original (ms) | Portable (ms) | Kernels (ms) | Compilado (ms) | TensorRT fp16 (ms) | Peak MiB portable | Peak MiB kernels |
|---|---|---|---|---|---|---|---|---|
| igev-plusplus-eth3d | 2012 | 1278 | 1069 | 332 | 716 | 494 | 1583 / 1836 | 921 / 1112 |
| igev-plusplus-kitti12 | no disponible | no disponible | 1069 | 333 | 718 | 494 | 1583 / 1836 | 921 / 1112 |
| igev-plusplus-kitti15 | no disponible | no disponible | 1069 | 333 | 718 | 494 | 1583 / 1836 | 921 / 1114 |
| igev-plusplus-middlebury | no disponible | no disponible | 1069 | 333 | 718 | 494 | 1583 / 1836 | 921 / 1112 |
| igev-plusplus-sceneflow | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

Speedup de kernels frente a portable: 3,2x. Frente al original fp32: ~6x (variante eth3d). Memoria medida en RTX 5060 Ti 16 GB.

### Tamano maximo probado (fp16, portable)

Las cinco variantes soportan entrada 1988x2880 con 6,0 GiB pico asignados y 10,2 GiB reservados.

### Tiempos de arranque (375x1242)

| Variante | Load original (s) | Load portable (s) | Load kernels (s) | First call original (s) | First call portable (s) | First call kernels (s) |
|---|---|---|---|---|---|---|
| eth3d | 0.42 | 0.35 | 0.62 | 2.33 | 0.83 | 0.17 |
| kitti12 | 0.42 | 0.36 | 0.60 | 2.33 | 0.82 | 0.17 |
| kitti15 | 0.42 | 0.35 | 0.60 | 2.33 | 0.82 | 0.17 |
| middlebury | 0.42 | 0.36 | 0.61 | 2.33 | 0.82 | 0.17 |

## Requisitos de hardware
- VRAM estimada: 921 MiB asignados / 1112 MiB reservados por inferencia con backend `kernels` a 994x1482; 1583 / 1836 MiB con `portable`; 3765-3821 MiB con TensorRT (incluyendo torch). 6,0 GiB asignados / 10,2 GiB reservados a 1988x2880 en fp16.
- GPU recomendadas: RTX 5060 Ti 16 GB (medida de referencia), cualquier GPU Ampere/Ada/Blackwell con >= 4 GB para resoluciones medias; A100/H100 solo con fines de alto throughput o batch grande.
- Cabe en GPU consumer: si, en tarjetas con >= 4 GB de VRAM para resoluciones hasta ~1000x1500; >= 10-12 GB para resoluciones de 1988x2880.
- Opciones de despliegue: PyTorch (`portable`), `kernels` CUDA, `torch.compile`, ONNX Runtime, TensorRT fp16. No compatible con llama.cpp, vLLM, Ollama ni TGI (no es un LLM).
- Latencia y throughput: 332 ms por par 994x1482 con kernels; 494 ms con TensorRT fp16; 1069 ms con portable. Tiempo de compilacion `torch.compile`: ~159 s (primera llamada en frio). Tiempo de construccion de engine ONNX + TensorRT: ~425 s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| IGEV++ (este) | no disponible | imagen estereo hasta 1988x2880 | 332 ms (kernels) 994x1482 | MIT codigo / pesos sin declarar | HF card + Google Drive autores |
| IGEV-Stereo (original) | no disponible | imagen estereo | Inferior segun datos del card (~2012 ms fp32) | MIT | GitHub gangweix |
| RAFT-Stereo | no disponible | imagen estereo | no disponible | BSD-3 (habitual) | GitHub princeton-vl |
| CREStereo | no disponible | imagen estereo | no disponible | no disponible | GitHub megvii-research |

Nota: los datos de RAFT-Stereo y CREStereo no se han proporcionado en la informacion disponible; la comparativa se limita a la variante IGEV++ frente a su predecesor IGEV-Stereo.

## Limitaciones y advertencias
- Modelo de vision estereo especializado: no procesa lenguaje ni genera texto; no es un LLM.
- Requiere imagenes rectificadas y calibradas; sin rectificacion previa la disparidad resultante sera incorrecta.
- La entrada debe rellenarse a multiplos de 32; resoluciones no multiplos de 32 pueden requerir padding manual.
- La licencia de los pesos no esta declarada por los autores originales; el card indica que el codigo es MIT y que el uso de los pesos debe verificarse antes de uso comercial ("MIT (assumed from code)").
- Las cinco variantes estan entrenadas sobre datasets especificos (KITTI, ETH3D, Middlebury, SceneFlow); no se garantiza generalizacion fuera del dominio de entrenamiento.
- Riesgo de degradacion en condiciones de iluminacion adversa, texturas repetitivas o superficies reflectantes, tipico de los metodos estereo.
- No hay resultados publicados de metricas de error (EPE, D1) en la informacion disponible; la comparativa de calidad frente a otros metodos no puede establecerse.
- Los pesos se descargan de Google Drive (enlaces de los autores), no del repositorio de Hugging Face; la disponibilidad depende de esos enlaces y de la integridad de los SHA-256.
- La variante sceneflow no aparece en las tablas de rendimiento del card; se desconoce su tiempo de inferencia exacto.
- No se recomienda su uso en sistemas de seguridad critica sin validacion exhaustiva, dado que la licencia declarada es "other" y la documentacion de metricas de calidad es limitada.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/fastforks/igev-plusplus
- Framework fastforks: https://github.com/kleinicke/fastforks
- Kernels backend: https://huggingface.co/fastforks/kernel-libs
- Codigo original IGEV++ (commit 099dec979897): https://github.com/gangweix/IGEV-plusplus
- Licencia original (README L23): https://github.com/gangweix/IGEV-plusplus/blob/099dec97989780d151700459c682df1cc2c18e88/README.md#L23
- Pesos autor (eth3d.pth): https://drive.usercontent.google.com/download?export=download&confirm=t&id=1gN8J9YVJMupJVjUAUMSJ0jldkqH1YJUo
- Pesos autor (kitti2012.pth): https://drive.usercontent.google.com/download?export=download&confirm=t&id=1j5grw6AKhwhJNWJXn_RfhpFfiWBYboqH
- Pesos autor (kitti2015.pth): https://drive.usercontent.google.com/download?export=download&confirm=t&id=15kWs23CO4bBDy3DJE4kNv_tlbeEvp1bk
- Pesos autor (middlebury.pth): https://drive.usercontent.google.com/download?export=download&confirm=t&id=1R9a2YP4kaAv4oT0wtwTnWXrb82Shpp3O
- Pesos autor (sceneflow.pth): https://drive.usercontent.google.com/download?export=download&confirm=t&id=1n8tu7eoByY_Xpyox5XJnjJC_bGBM2r4M
- card.toml con hashes SHA-256 completos: https://github.com/kleinicke/fastforks/blob/main/src/fastforks/stereo/models/igev_plusplus/card.toml
