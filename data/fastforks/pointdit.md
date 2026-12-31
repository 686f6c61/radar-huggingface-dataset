# fastforks/pointdit

## Resumen

PointDiT es un modelo de estimacion de profundidad monoculo que reformula la geometria como un problema de generacion: un transformer de difusion en espacio de pixeles elimina ruido sobre un mapa de puntos en tres pasos de Euler, condicionado por caracteristicas congeladas de DINOv3 extraidas de la imagen de entrada. Lo desarrolla Google Research (Xu et al., 2026) y esta repositorio `fastforks/pointdit` es unicamente una model card de envoltorio que no aloja pesos: descarga los pesos de los autores y los verifica contra SHA-256.

El modelo produce un mapa de puntos afin-invariante y su profundidad asociada, con dos variantes segun el encoder congelado: `pointdit-b-512` (ViT-B/16) y `pointdit-l-512` (ViT-L/16). Resulta relevante porque demuestra que la difusion generativa en espacio de pixeles puede resolver tareas geometricas densas con muy pocos pasos de denoising (3 pasos de Euler), lo que reduce drasticamente el coste frente a difusiones convencionales de decenas de pasos.

La ficha se enmarca en un pipeline de `depth-estimation` con dos backends (`portable` y `kernels`), soporte CUDA/PyTorch y un nivel de madurez marcado como experimental por el propio autor del envoltorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusion en espacio de pixeles (denoising) condicionado por encoder DINOv3 congelado |
| Parametros totales | no disponible (depende del encoder: ViT-B/16 o ViT-L/16 de DINOv3, mas el denoiser) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision); entrada de cualquier H x W >= 1 redimensionada o con padding interno, probado hasta 3000x4000 |
| Tipos de cuantizacion | fp16 (backend `portable` y `kernels`); fp32 en la implementacion original |
| Idiomas soportados | no disponible (modelo de vision, sin componentes de texto) |
| Licencia | Codigo y pesos PointDiT: Apache-2.0; encoder DINOv3 ViT-B/16 y ViT-L/16: DINOv3 License (Meta, con attribution y condiciones, gated en Hugging Face) |
| Formato de pesos | Safetensors (encoder DINOv3) y `.pth` (denoiser PointDiT) |

## Arquitectura y entrenamiento

PointDiT aborda la geometria monoculo como generacion: parte de un mapa de puntos ruidoso en espacio de pixeles y aplica un transformer de difusion que denoisa en tres pasos de Euler, condicionado en cada paso por los features congelados de un encoder DINOv3 (ViT-B/16 o ViT-L/16) extraidos de la imagen RGB de entrada. La salida es un mapa de puntos afin-invariante junto con su profundidad derivada, que el envoltorio `fastforks` expone como `points` y `depth`.

El entrenamiento usa una mezcla de datasets sinteticos y reales de mapas de puntos ("mixdata") segun el paper de PointDiT. El encoder DINOv3 se mantiene congelado (LVD-1689M, no liberado publicamente) y el denoiser se entrena sobre el. La innovacion tecnica principal es la reduccion del numero de pasos de denoising a tres, lo que permite tiempos de inferencia Bajos (18,7 ms en `pointdit-b-512` con backend `kernels` a 994x1482) frente a esquemas de difusion clasicos.

## Capacidades

- Estimacion de profundidad monoculo a partir de una unica imagen RGB.
- Generacion de mapas de puntos afin-invariantes (`points`) y profundidad (`depth`).
- Salida en unidades relativas afin-invariantes (escala y desplazamiento desconocidos); no produce profundidad metrica en metros.
- Soporte de cualquier resolucion de entrada H x W >= 1 con redimensionado o padding interno.
- Dos backends de ejecucion: `portable` (PyTorch) y `kernels` (kernels optimizados CUDA).
- Integracion con `torch.compile` y TensorRT (fp16) segun la model card.
- No dispone de tool calling, agentes, capacidades multilingues ni modo de razonamiento: es un modelo puramente de vision.

## Casos de uso

- Reconstruccion 3D a partir de fotografia unica: el modelo genera un mapa de puntos afin-invariante que puede alimentar pipelines de fotogrametria o generacion de mallas en prototipado rapido, gracias a su salida `points` directamente en espacio de pixeles.
- Realidad aumentada en movil: con 29,1 ms por inferencia en `pointdit-b-512` a 994x1482 (backend `portable`), el modelo puede ejecutarse en tiempo real para estimar profundidad de la escena y colocar objetos virtuales.
- Automocion y robotica: la estimacion de profundidad relativa permite detectar obstaculos y planificar trayectorias en robots de bajo coste que no llevan LiDAR, aprovechando el bajo consumo de memoria (0,8 GiB peak en B, 1,6 GiB en L para 3000x4000 fp16).
- Procesado por lotes de imagenes satelitales o aereas: la capacidad de procesar hasta 3000x4000 sin romper memoria lo hace adecuado para estimacion de elevacion relativa en ortomosaicos.
- Efectos de post-procesado en videojuegos y cine: generacion de mapas de profundidad para bokeh sintetico, niebla volumetrica o desplazamiento de paralaje a partir de material rodado.
- Inspeccion industrial: estimacion de profundidad relativa en imagenes de lineas de produccion para detectar piezas ausentes o mal posicionadas, sin necesidad de calibrar la camara.

## Benchmarks y rendimiento

La model card no reporta metricas de calidad (AbsRel, delta1, RMSE) en datasets de evaluacion; solo cifras de velocidad y memoria.

| Modelo | Entrada | Tiempo (ms) portable | Tiempo (ms) kernels | Aceleracion kernels vs portable | Memoria peak portable (MiB alloc/res) | Memoria peak kernels (MiB alloc/res) |
|---|---|---|---|---|---|---|
| `pointdit-b-512` | 994x1482 (sintetico) | 29,1 | 18,7 | 1,6x | 444 / 504 | 446 / 548 |
| `pointdit-l-512` | 994x1482 (sintetico) | 90,6 | 45,7 | 2,0x | 1297 / 1366 | 1282 / 1448 |
| `pointdit-b-512` | 994x1482 (Middlebury 2014 half) | – | – | – | 1214 / 1246 (original fp32: 105 ms) | – |
| `pointdit-l-512` | 994x1482 (Middlebury 2014 half) | – | – | – | 3953 / 4010 (original fp32: 335 ms) | – |

Tiempos de carga y primera llamada (portable frente a kernels, entrada 518x770):
- `pointdit-b-512`: carga 0,62 s (portable) / 1,70 s (kernels); primera llamada 0,20 s / 0,18 s.
- `pointdit-l-512`: carga 0,91 s (portable) / 0,85 s (kernels); primera llamada 0,25 s / 0,12 s.

No se han publicado resultados de benchmarks de calidad en la informacion disponible.

## Requisitos de hardware

- Inferencia en fp16 con backend `portable` o `kernels`: `pointdit-b-512` requiere unos 0,8 GiB peak a 3000x4000 y `pointdit-l-512` unos 1,6 GiB peak (cifras medidas en RTX 5060 Ti de 16 GB).
- GPU recomendadas: cualquier GPU NVIDIA con soporte CUDA. Para `kernels` se recomienda arquitectura Ampere o superior; el autor ha medido sobre RTX 5060 Ti.
- Cabe en GPU consumer: si, tanto en tarjetas de 8 GB como en GPUs de gama media; los datos de memoria para entrada 994x1482 son 444-548 MiB (B) y 1282-1448 MiB (L) en backend `kernels`.
- Opciones de despliegue: libreria `fastforks` (backends `portable` y `kernels`), `torch.compile` y TensorRT en fp16. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI (no son aplicables a un modelo de vision).
- Latencia y throughput: 18,7 ms por imagen para `pointdit-b-512` a 994x1482 con `kernels`; 45,7 ms para `pointdit-l-512`. Equivalente aproximado de 53 imagenes/s (B) y 22 imagenes/s (L) en una unica GPU, sin medir throughput con batching.

## Comparativa con modelos similares

| Modelo | Parametros | Tipo de salida | Profundidad metrica | Licencia | Backend / disponibilidad |
|---|---|---|---|---|---|
| PointDiT (fastforks) | ViT-B/16 o ViT-L/16 + denoiser | Mapa de puntos afin-invariante + profundidad relativa | No | Apache-2.0 + DINOv3 License | fastforks, portable/kernels |
| `metric3d-vit-large` | ViT-L | Profundidad metrica | Si (requiere intrinsics) | no disponible | Referenciado en la model card |
| `da3metric-large` | ViT-L | Profundidad metrica | Si (requiere intrinsics, metros = salida x focal / 300) | no disponible | Referenciado en la model card |
| `depth-pro` | no disponible | Profundidad relativa con estimacion de camara | No | no disponible | Referenciado en la model card |
| `MoGe` (mencionado como MoGe) | no disponible | Profundidad relativa con estimacion de camara | No | no disponible | Referenciado en la model card |

La comparativa se limita a lo citado en la model card del envoltorio; no se dispone de cifras de calidad comparadas entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- La salida de profundidad de PointDiT es afin-invariante: no esta en metros y no se puede convertir a profundidad metrica sin informacion externa de escala.
- Requiere descargar el encoder DINOv3 ViT-B/16 o ViT-L/16 desde Hugging Face (facebook/dinov3-...), que esta gated y sujeto a la DINOv3 License de Meta: leer los terminos antes de uso comercial.
- La model card del envoltorio marca el modelo como `Tier: experimental`; el codigo y los pesos PointDiT son Apache-2.0, pero el envoltorio `fastforks` se describe como "research-use package" en el campo de licencia.
- Los datos de velocidad recogidos por el autor son sobre RTX 5060 Ti y resolucion 994x1482; extrapolar a otras GPUs puede introducir desviaciones.
- El backend `kernels` solo funciona en CUDA; en entornos sin GPU CUDA hay que usar `portable`.
- No hay informacion disponible sobre sesgos, dominios de fallo ni calidad en escenas fuera del entrenamiento; el modelo data mixta sintetica y real, pero no se documentan limitaciones por dominio.
- No hay soporte de texto ni de instrucciones en lenguaje natural: la entrada es unicamente una imagen RGB (y opcionalmente `intrinsics` en otros modelos del ecosistema, aunque PointDiT por su salida afin-invariante no necesita focal).

## Enlaces

- Hugging Face (model card fastforks): https://huggingface.co/fastforks/pointdit
- Repositorio del envoltorio fastforks: https://github.com/kleinicke/fastforks
- Kernels backend: https://huggingface.co/fastforks/kernel-libs
- Codigo original PointDiT (Google Research): https://github.com/google-research/pointdit
- Licencia del codigo original (commit 11f53a30aeb4): https://github.com/google-research/pointdit/blob/11f53a30aeb4d34d49d2beda655ee6f19b2ad7f8/LICENSE
- Pesos PointDiT (autor): https://huggingface.co/haofeixu/pointdit
- Encoder DINOv3 ViT-B/16 (LVD-1689M): https://huggingface.co/facebook/dinov3-vitb16-pretrain-lvd1689m
- Encoder DINOv3 ViT-L/16 (LVD-1689M): https://huggingface.co/facebook/dinov3-vitl16-pretrain-lvd1689m
- Card TOML con hashes SHA-256 completos: https://github.com/kleinicke/fastforks/blob/main/src/fastforks/depth/models/pointdit/card.toml
