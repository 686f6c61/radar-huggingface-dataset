# fastforks/lotus

## Resumen

Lotus es un modelo de estimacion de normales de superficie (surface normals) y profundidad monoculares desarrollado por el grupo EnVision-Research (He et al., publicado en ICLR 2025). Se construye sobre el UNet de Stable Diffusion 2, afinado para predecir el latente de normales en un solo paso. Existen dos variantes: Lotus-G (generativa, que tambien elimina ruido de un latente) y Lotus-D (determinista). La version v1.1 introduce normales alineadas.

El repositorio `fastforks/lotus` no aloja pesos: es una model card que actua como envoltorio de distribucion. El paquete `fastforks` descarga los pesos originales de los repositorios del autor (`jingheya/lotus-normal-d-v1-1` y `jingheya/lotus-normal-g-v1-1`) y los verifica contra hashes SHA-256. Proporciona dos backends de ejecucion: `portable` (PyTorch puro) y `kernels` (kernels optimizados), con aceleraciones de hasta 2,1x frente a la implementacion original.

La relevancia actual del modelo radica en su enfoque de un solo paso para una tarea tradicionalmente costosa: reutiliza un UNet de difusion preentrenado como extractor de normales sin necesidad de muestreo iterativo, lo que reduce la latencia a cientos de milisegundos en GPU de consumo. La tarea declarada es `depth-estimation` con salida de normales (`result.normals`), y esta marcado como tier experimental.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | UNet de Stable Diffusion 2 afinado (una etapa, prediccion de latente de normales) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; entrada de cualquier H x W >= 1) |
| Tipos de cuantizacion | no disponible (ejecucion en fp16/fp32 segun backend) |
| Idiomas soportados | no disponible (modelo de vision, sin procesamiento de lenguaje) |
| Licencia | openrail++ (codigo Apache-2.0; pesos con CreativeML OpenRAIL++-M) |
| Formato de pesos | safetensors (unet, vae, text_encoder) |

## Arquitectura y entrenamiento

El modelo parte del UNet de Stable Diffusion 2, un transformer convolucional con atencion, y se afina para predecir directamente el latente de normales de superficie en un unico paso (one-step). Lotus-D es determinista; Lotus-G incorpora un paso de eliminacion de ruido sobre un latente ruidoso, manteniendo la naturaleza generativa. La version v1.1 corrige la alineacion de las normales respecto a versiones anteriores.

El entrenamiento segun el paper (arXiv 2409.18124) parte de la base de Stable Diffusion 2 (subconjuntos de LAION-5B) y se afina sobre datos sinteticos: Hypersim y Virtual KITTI 2. No se documenta en la informacion disponible el numero exacto de tokens ni si hubo RLHF/DPO (no aplica a un modelo de vision de este tipo). La innovacion tecnica principal es el uso del UNet de difusion como predictor de normales en un solo paso, evitando el muestreo iterativo tipico de los modelos de difusion.

## Capacidades

- Estimacion de normales de superficie monoculares a partir de una imagen RGB.
- Salida de normales como vectores unitarios en marco de camara (`[B, H, W, 3]`, ejes x derecha, y abajo, z adelante).
- Soporte de dos variantes: determinista (Lotus-D) y generativa (Lotus-G).
- Entrada de cualquier resolucion H x W >= 1 (redimensionado o padding interno); probado hasta 3000x4000.
- Dos backends de ejecucion: `portable` (PyTorch) y `kernels` (optimizado).
- Verificacion de integridad de pesos mediante SHA-256.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues (es un modelo puramente visual).
- No dispone de modo thinking, vision general, audio ni generacion de texto.

## Casos de uso

- Reconstruccion 3D y modelado de escenas: las normales de superficie alimentan pipelines de fotogrametria y reconstruccion de malla a partir de una sola imagen, aprovechando la salida en marco de camara.
- Realce de iluminacion y renderizado: en motores graficos o pipelines de VFX, las normales permiten recalcular la iluminacion de una imagen o integrar objetos virtuales con coherencia geometrica.
- Aumento de datos para entrenamiento de percepccion: generar mapas de normales sinteticos sobre datasets reales para tareas de segmentacion o deteccion que se beneficien de informacion geometrica.
- Preprocesado en robotica y navegacion: estimar la orientacion de superficies en tiempo real (cientos de ms por imagen en GPU de consumo) para planificacion de agarre o evitacion de obstaculos.
- Inspeccion industrial y control de calidad: detectar irregularidades de superficie comparando el mapa de normales esperado con el estimado en lineas de fabricacion.
- Edicion y retoque de imagen asistido: usar las normales para separar planos de profundidad y aplicar efectos de desenfoque o relighting selectivo.
- Investigacion en vision por computador: servir como baseline reproducible de estimacion de normales monoculares con verificacion de pesos y metricas de velocidad/memoria documentadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de precision (error angular de normales, etc.) en la informacion disponible. Si se documentan metricas de velocidad y memoria en GPU RTX 5060 Ti 16 GB (fp16):

| Variante | Entrada | Tiempo original (ms) | Portable (ms) | Kernels (ms) | Aceleracion vs original | Memoria pico portable (MiB) | Memoria pico kernels (MiB) |
|---|---|---|---|---|---|---|---|
| lotus-normal-d-v1-1 | 994x1482 | 344 | 268 | 164 | 2,1x | 2777 / 2940 | 2351 / 2500 |
| lotus-normal-g-v1-1 | 994x1482 | 344 | 267 | 164 | 2,1x | 2777 / 2940 | 2351 / 2500 |

| Variante | Carga original (s) | Carga portable (s) | Carga kernels (s) | Primera llamada original (s) | Primera llamada portable (s) | Primera llamada kernels (s) |
|---|---|---|---|---|---|---|
| lotus-normal-d-v1-1 | 2,10 | 5,48 | 2,70 | 0,56 | 0,69 | 0,32 |
| lotus-normal-g-v1-1 | 10,43 | 4,37 | 3,49 | 1,15 | 0,59 | 0,38 |

## Requisitos de hardware

- VRAM estimada: aproximadamente 3,0 GiB pico asignados (3,7 GiB reservados) para entrada 3000x4000 en fp16 con backend portable; alrededor de 2,3-2,5 GiB con backend `kernels` para 994x1482.
- GPU probada: RTX 5060 Ti 16 GB. Cabe holgadamente en GPU de consumo con 8 GB o mas.
- GPU recomendadas: cualquier GPU NVIDIA con soporte CUDA y al menos 6-8 GB de VRAM; A100/H100 no son necesarias pero acelerarian la inferencia.
- Opciones de despliegue: paquete `fastforks` (backends `portable` y `kernels`), ademas de PyTorch nativo y `torch.compile`/TensorRT segun la model card.
- Latencia: 164 ms por imagen a 994x1482 con backend `kernels`; 268 ms con `portable`; 344 ms con la implementacion original.
- Throughput: no disponible de forma explicita; se puede inferir de la latencia por imagen.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| fastforks/lotus (Lotus-D/G v1.1) | no disponible | cualquier H x W >= 1 | Normales de superficie monoculares | openrail++ (pesos OpenRAIL++-M) | Hugging Face (via fastforks) |
| metric3d-vit-large | no disponible | imagen + intrinsecos | Profundidad metrica | no disponible | fastforks |
| da3metric-large | no disponible | imagen + intrinsecos | Profundidad metrica | no disponible | fastforks |
| unidepth-v2-vitl14 | no disponible | imagen (estima camara) | Profundidad | no disponible | fastforks |

La informacion disponible no permite comparar precision ni rendimiento frente a estas alternativas; solo se documentan diferencias de tarea (normales frente a profundidad) y de requisitos de entrada (intrinsecos de camara).

## Limitaciones y advertencias

- Modelo de vision: no procesa lenguaje, no tiene capacidades multilingues ni de texto.
- Tier experimental: la model card lo marca como experimental; no se han publicado metricas de precision en la informacion disponible.
- Salida de normales, no de profundidad metrica: la tarea declarada es `depth-estimation` pero la salida son normales; no proporciona metros ni escala absoluta.
- Licencia: los pesos derivan de Stable Diffusion 2 y estan sujetos a las restricciones de uso de CreativeML OpenRAIL++-M (Attachment A), ademas de la licencia openrail++ del repositorio; revisar antes de uso comercial.
- El repositorio no aloja pesos: depende de la disponibilidad de los repositorios del autor (`jingheya/...`) y de la verificacion SHA-256.
- Riesgo de alucinacion geometrica en escenas fuera de la distribucion de entrenamiento (Hypersim y Virtual KITTI 2, ambas sinteticas): puede degradarse en imagenes reales con iluminacion o materiales atipicos.
- Sin datos sobre sesgos especificos ni sobre rendimiento en dominios distintos a los de entrenamiento.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/fastforks/lotus
- Pesos Lotus-D v1.1: https://huggingface.co/jingheya/lotus-normal-d-v1-1
- Pesos Lotus-G v1.1: https://huggingface.co/jingheya/lotus-normal-g-v1-1
- Codigo fastforks: https://github.com/kleinicke/fastforks
- Kernels para backend `kernels`: https://huggingface.co/fastforks/kernels
- Codigo original Lotus: https://github.com/EnVision-Research/Lotus (commit b737e12238d2)
- Paper Lotus: https://arxiv.org/abs/2409.18124
- Licencia CreativeML OpenRAIL++-M: https://huggingface.co/stabilityai/stable-diffusion-2/blob/main/LICENSE-MODEL
- Evidencia de licencia (codigo): https://github.com/EnVision-Research/Lotus/blob/b737e12238d2a41fc582ee8c6c6b1104d318d799/LICENSE
