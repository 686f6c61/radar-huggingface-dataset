# fastforks/nmrf

## Resumen

NMRF (Neural Markov Random Field) es un modelo de estimacion de disparidad estereo desarrollado por Guan et al. (2024), empaquetado para el ecosistema `fastforks` por el usuario `fastforks` en Hugging Face. Resuelve el problema del emparejamiento estereo: dado un par de imagenes rectificadas izquierda/derecha, produce un mapa de disparidad en pixeles para la vista izquierda. El modelo combina un campo aleatorio de Markov neuronal con propuestas de disparidad derivadas de un volume de costes por grupos, propagacion de semillas de etiqueta con CSWin y atencion por ventanas a 1/8 de resolucion con un refinamiento posterior a 1/4.

El repositorio de Hugging Face (`fastforks/nmrf`) es solo una model card: no aloja pesos. La libreria `fastforks` descarga los pesos originales de los autores y los verifica contra un SHA-256 documentado. El checkpoint publico es `nmrf-sceneflow`, entrenado sobre Freiburg SceneFlow (FlyingThings3D, Driving, Monkaa). Su relevancia practica radica en que es un estimador estereo de alta resolucion con tiempos de ejecucion reducidos (122 ms para 994x1482 en el backend `kernels` sobre una RTX 5060 Ti) y soporte de entradas de hasta 12 MP, lo que lo hace apto para pipelines de profundidad en produccion sobre GPU consumer.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Neural Markov Random Field con CSWin label-seed propagation y atencion por ventanas (1/8 + refinamiento 1/4) |
| Parametros totales | no disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision) |
| Tipos de cuantizacion | fp32, fp16 (por defecto en GPU) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | Codigo MIT; licencia de pesos no declarada explicitamente por los autores (una tabla de `fastforks` asume MIT a partir del codigo, con uso comercial permitido) |
| Formato de pesos | `.pth` de PyTorch (pesos originales enlazados desde Drive, no alojados en Hugging Face) |

## Arquitectura y entrenamiento

NMRF es un modelo de vision especificamente disenado para estéreo emparejamiento. Su nucleo es un campo aleatorio de Markov neuronal que infiere disparidades a partir de un volume de costes agrupado por ventanas, con propagacion de semillas de etiqueta mediante atencion CSWin y capas de atencion por ventanas calculadas a 1/8 de la resolucion de entrada, seguidas de una etapa de refinamiento a 1/4. La resolucion de entrada puede ser cualquier H x W mayor o igual que 9, con padding a multiplo de 8; se ha probado hasta 3000x4000 en fp16 sobre una RTX 5060 Ti de 16 GB (11,0 GiB de pico asignado, 13,3 GiB reservados).

El checkpoint `nmrf-sceneflow` se entrenó sobre el dataset Freiburg SceneFlow (FlyingThings3D, Driving y Monkaa). No hay informacion en la fuente sobre el numero de tokens, composicion exacta del dataset, ni sobre si se aplicaron fases de RLHF o DPO (lo cual, por otra parte, no aplica en un modelo de este tipo). La innovacion tecnica destacada es la formulacion de inferencia de disparidad como un MRF neuronal con proposiciones de coste agrupadas y atencion CSWin, que permite baja latencia a resoluciones altas.

## Capacidades

- Estimacion de disparidad esterea: dado un par de imagenes rectificadas (izquierda y derecha), devuelve un mapa de disparidad float32 [H, W] a la resolucion de entrada.
- Manejo de entradas de tamanos arbitrarios: cualquier H x W >= 9, con padding a multiplo de 8.
- Salida de profundidad indirecta: via la pipeline `depth-estimation` puede derivarse profundidad a partir de la disparidad.
- Backends multiplataforma: `portable` (PyTorch) y `kernels` (acelerado en CUDA).
- Inferencia en fp32 y fp16; fp32 por defecto en el codigo original, fp16 por defecto en GPU en `fastforks`.
- Compatibilidad con `torch.compile` y TensorRT para despliegue optimizado.
- No es un modelo de lenguaje: no soporta tool calling, agentes, capacidades multilingues ni thinking mode.

## Casos de uso

- Reconstruccion 3D en robotica movil: a partir de un par estereo, el modelo genera un mapa de disparidad que se convierte en profundidad densa por triangulacion. Es interesante por su baja latencia (122 ms a 994x1482) y su capacidad de procesar hasta 12 MP, lo que permite trabajar con camaras de alta resolucion.
- Pipelines de vision para conduccion autonoma: la estimacion de disparidad a alta resolucion permite detectar obstaculos y calcular distancias en tiempo real usando GPU consumer (RTX 5060 Ti o superiores) con fp16.
- Telemetria y captura volumetrica con camaras estereo: el modelo acepta pares rectificados de cualquier resolucion hasta 12 MP y devuelve un mapa denso listo para conversion a nube de puntos.
- Inspeccion industrial con camaras estereo de alta resolucion: escenas con objetos pequenos se benefician del refinamiento a 1/4 de la resolucion, con tiempos de entre 315 ms (1080x1920) y 2 s (12 MP) en el backend `portable`.
- Investigacion en estereo matching: comparativa de referencia con otros estimadores sobre ETH3D y Middlebury, disponible con dos backends intercambiables para aislar el efecto de optimizaciones.
- Despliegue en contenedor o servicio web con `fastforks`: la API Python `stereo.load("nmrf-sceneflow")` devuelve directamente el tensor de disparidad y el backend usado, lo que facilita la integracion en CI o en microservicios de vision.

## Benchmarks y rendimiento

Precision en datasets publicos (todos los valores comparados con el codigo original):

| Variante | Dataset | Original fp32 | Original fp16 | Portable | Portable fp32 | Kernels | Metrica |
|---|---|---|---|---|---|---|---|
| `nmrf-sceneflow` | ETH3D two-view train | 3,78 | 3,81 | 3,81 | 3,78 | 3,81 | bad > 1 px % / EPE |
| `nmrf-sceneflow` | ETH3D two-view train | 0,311 | 0,312 | 0,311 | 0,311 | 0,311 | EPE |
| `nmrf-sceneflow` | Middlebury 2014 trainingH | 13,36 | 13,35 | 13,35 | 13,36 | 13,35 | bad > 2 px % / EPE |
| `nmrf-sceneflow` | Middlebury 2014 trainingH | 2,920 | 2,914 | 2,915 | 2,921 | 2,915 | EPE |

Latencia y memoria sobre RTX 5060 Ti (sm_120), Middlebury 2014 half (994x1482):

| Variante | Backend | Tiempo (ms) | Pico asignado / reservado (MiB) |
|---|---|---|---|
| `nmrf-sceneflow` | original fp32 | 445 | 1656 / 2054 |
| `nmrf-sceneflow` | original | 313 | — |
| `nmrf-sceneflow` | portable | 208 | 1201 / 1290 |
| `nmrf-sceneflow` | kernels | 122 | 771 / 846 |
| `nmrf-sceneflow` | TensorRT (fp16) | 184 | 1027 / 1134 |
| `nmrf-sceneflow` | `torch.compile` | 161 | 854 / 1104 |

La mejora del backend `kernels` respecto al original es de 2,6x en tiempo, y el pico de memoria se reduce a menos de la mitad (771 MiB frente a 1656 MiB).

## Requisitos de hardware

- VRAM estimada: 390/454 MiB a 480x640 (portable) y 247/298 MiB (kernels); 953/1094 MiB a 720x1280; 2040/2402 MiB a 1080x1920; 11,0 GiB asignados y 13,3 GiB reservados a 12 MP (3000x4000) en fp16.
- GPU recomendada: la fuente valida sobre una NVIDIA GeForce RTX 5060 Ti de 16 GB (sm_120). Para 12 MP se requiere entorno de 16 GB; para resoluciones de 1080x1920 basta con 4 GB de VRAM.
- GPU consumer: cabe en RTX 5060 Ti 16 GB (probado); para 480x640 o 720x1280 cabe en GPUs consumer de 4 GB.
- Backends de despliegue: `portable` (PyTorch), `kernels` (CUDA acelerado), `torch.compile`, TensorRT (ONNX + engine). No hay soporte de llama.cpp, vLLM, TGI ni Ollama porque no es un modelo de lenguaje.
- Latencia: 35,9 ms (480x640) a 2021 ms (12 MP) en portable; 31,7 ms a 1834 ms en kernels. La primera llamada consume entre 0,49 y 0,77 s segun backend.
- Compilacion: `torch.compile` tiene 84,8 s de primera llamada en frio; la preparacion ONNX + engine TensorRT supone 142 s.

## Comparativa con modelos similares

No se han publicado en la informacion proporcionada comparativas directas con otros modelos estereo (como RAFT-Stereo, CREStereo o IGEV-Stereo). La unica referencia disponible es el propio codigo original como linea base, contra el cual `fastforks` reporta paridad de precision y mejoras de 2,6x en velocidad.

| Modelo | Parametros | Contexto | Precision (Middlebury bad > 2 px) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `nmrf-sceneflow` (fastforks) | no disponible | no aplica | 13,35 % / EPE 2,915 | Codigo MIT; pesos sin licencia explicita | Hugging Face (card) + pesos desde Drive de los autores |
| RAFT-Stereo | no disponible | no aplica | no disponible | no disponible | no disponible |
| CREStereo | no disponible | no aplica | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El repositorio de Hugging Face no aloja pesos: contiene solo la model card. El despliegue requiere descargar los `.pth` originales desde Drive y verificar su SHA-256.
- La licencia de los pesos no esta declarada explicitamente por los autores. `fastforks` asume MIT a partir del codigo y marca uso comercial como permitido, pero el uso comercial deberia verificarse con los autores antes de llevarlo a produccion.
- El modo fp16 falla en el codigo original (`RuntimeError: expected scalar type Float but found Half`); el entorno `fastforks` lo resuelve, pero el original debe ejecutarse en fp32.
- Diferencia entre backends: ONNX Runtime resuelve empates top-k de forma distinta en pares ruidosos, con diferencias de hasta 0,56 px (media 0,006 px) sobre un par sintetico texturado.
- La precision EPE en Middlebury 2014 trainingH (2,920 en fp32) es elevada en relacion a estimadores estado del arte; el modelo esta orientado a resolucion alta y velocidad, no a maxima precision.
- No se han publicado benchmarks comparativos con otros estimadores estereo en la informacion disponible.
- Requiere pares de imagenes rectificadas: la rectificacion de entrada es responsabilidad del usuario.
- Use con cautela en escenas no representadas en SceneFlow (interiores poco texturados, reflejos, superficies especulares): puede degradarse.

## Enlaces

- Hugging Face: https://huggingface.co/fastforks/nmrf
- Repositorio `fastforks`: https://github.com/kleinicke/fastforks
- Kernels para el backend `kernels`: https://huggingface.co/fastforks/kernel-libs
- Codigo original (NMRF): https://github.com/aeolusguan/NMRF
- README del codigo original (licencia): https://github.com/aeolusguan/NMRF/blob/a50bd8f407ae481c38f95cf141e1b5256e962cb7/README.md#L103
- Pesos `nmrf-sceneflow`: https://drive.usercontent.google.com/download?export=download&confirm=t&id=1VI-vyMIeNs_jMD6TVTNqFl70nQVgMSIR
- `card.toml` con hashes completos: https://github.com/kleinicke/fastforks/blob/main/src/fastforks/stereo/models/nmrf/card.toml
- Benchmarks y protocolo: https://github.com/kleinicke/fastforks/blob/main/docs/benchmarks.md
