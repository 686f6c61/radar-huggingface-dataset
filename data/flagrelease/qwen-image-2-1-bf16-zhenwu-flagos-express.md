# FlagRelease/Qwen-Image-2.1-BF16-zhenwu-FlagOS-Express

## Resumen

Qwen-Image-2.1-BF16-zhenwu-FlagOS-Express es una distribucion del modelo de generacion de imagenes Qwen-Image-2.1 (desarrollado originalmente por el equipo Qwen de Alibaba) publicada por FlagRelease, la plataforma de publicacion del stack FlagOS. El modelo resuelve la generacion de imagenes texto-a-imagen a partir de prompts en chino e ingles, y su valor diferencial no esta en el modelo base sino en el empaquetado: FlagOS adapta la inferencia a aceleradores heterogeneos (no solo NVIDIA) mediante su libreria de operadores Triton FlagGems, el plugin Torch-FL y el compilador FlagTree, de modo que el mismo codigo de Diffusers funciona sin modificaciones sobre distintos chips.

El repositorio contiene pesos en BF16 (7.115.124.736 parametros, 33,1 GB) para el pipeline `QwenImage21Pipeline` de la libreria diffusers, con licencia Apache 2.0. La model card documenta una validacion de consistencia frente a la implementacion nativa en NVIDIA (ClipScore 33,80 frente a 33,66 en T2I-100; 25,25 frente a 25,34 en COCO-Image), lo que indica que la fidelidad de generacion se mantiene dentro del margen de ruido.

Es relevante ahora porque demuestra que un modelo de difusion de gran tamano puede portarse a aceleradores alternativos sin reescribir el pipeline, a costa de una penalizacion de rendimiento significativa (37,44 s/imagen frente a 6,52 s/imagen en H100). Es, por tanto, una opcion de interes para entornos con hardware no NVIDIA o para investigacion sobre portabilidad de stacks de inferencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusion texto-a-imagen (pipeline `QwenImage21Pipeline`, libreria diffusers); detalles internos de la red no disponibles |
| Parametros totales | 7.115.124.736 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de imagen; no aplica ventana de contexto de texto) |
| Tipos de cuantizacion | BF16 (unico formato publicado en este repo); otras cuantizaciones no disponibles |
| Idiomas soportados | Chino (zh) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16), consumibles via diffusers y ModelScope |

## Arquitectura y entrenamiento

El repositorio no documenta la arquitectura interna del modelo base Qwen-Image-2.1 (numero de bloques, tipo de text encoder, scheduler o VAE); la model card se centra en el stack de despliegue. Lo que si se describe es la composicion del pipeline en tiempo de inferencia: un text encoder (0,03 s de media en H100, 0,116 s en el chip T-Head), un bucle de denoising de 40 pasos (6,32 s en H100, 36,86 s en T-Head, es decir, 158 ms frente a 921,5 ms por paso) y un decodificador VAE (0,13 s frente a 0,427 s). El pico de memoria medido es de 36,82 GiB en H100 y 36,8 GiB en T-Head, practicamente identico.

El entrenamiento (numero de tokens, composicion del dataset, si hubo RLHF o preferencias) no esta disponible en la informacion proporcionada. La innovacion tecnica documentada es de sistema, no de modelo: FlagOS integra FlagGems (operadores en Triton neutrales respecto al backend) mediante el plugin Torch-FL, junto con FlagScale (framework distribuido), FlagCX (comunicacion) y FlagTree (compilador unificado), permitiendo ejecutar el pipeline de Diffusers en chips alternativos con cero cambios de codigo. La model card reporta una sobrecarga del plugin Torch-FL de solo el 3,3 % frente al stack nativo del fabricante (37,44 s frente a 36,24 s), y una eficiencia por TFLOPS del 140 % relativa al chip T-Head.

## Capacidades

- Generacion de imagenes texto-a-imagen a partir de prompts en chino e ingles.
- Ejecucion del pipeline estandar de diffusers (`QwenImage21Pipeline`), lo que permite reutilizar schedulers, callbacks y utilidades de la libreria.
- Inferencia multi-chip mediante el backend `flagos` (seleccionable con `--device flagos --devices flagos:0`).
- Integracion documentada con AnythingLLM para interaccion conversacional sobre el servidor de inferencia.
- Despliegue containerizado con la imagen FlagOS-T-Head, con parametros de hardware y software preconfigurados.
- No se documentan capacidades de tool calling, agentes, vision de entrada, audio ni modo de razonamiento extendido; es un modelo generativo de imagen, no un LLM.

## Casos de uso

- Generacion de ilustraciones para publicaciones en chino e ingles: el modelo acepta prompts en ambos idiomas, lo que permite producir material grafico para audiencias bilingues sin cambiar de modelo.
- Prototipado de conceptos visuales en estudios de diseno: con 40 pasos de denoising y un pipeline diffusers estandar, se puede integrar en scripts de exploracion de variaciones de prompt y semilla.
- Validacion de portabilidad en clusters heterogeneos: sirve para comprobar que un pipeline de difusion complejo (text encoder + denoising + VAE) se ejecuta correctamente sobre aceleradores no NVIDIA usando FlagGems y Torch-FL, comparando ClipScore contra la referencia NVIDIA.
- Benchmarking de stacks de inferencia: la model card proporciona metricas de latencia por etapa (text encoder, bucle de denoising, VAE) que permiten aislar cuellos de botella al migrar entre plataformas.
- Despliegue en entornos con hardware T-Head: la imagen Docker preconfigurada y los scripts de arranque reducen el tiempo de puesta en marcha a minutos, sin necesidad de escribir kernels especificos.
- Investigacion sobre operadores Triton: al depender de FlagGems, el modelo sirve como carga de trabajo realista para medir la cobertura y el rendimiento de la libreria de operadores en nuevas arquitecturas.
- Generacion de imagenes en pipelines internos con requisitos de licencia permisiva: la licencia Apache 2.0 facilita su integracion en productos comerciales sin obligaciones de atribucion copyleft.

## Benchmarks y rendimiento

Calidad de generacion (ClipScore, mayor es mejor):

| Metrica | Qwen-Image-2.1 NVIDIA (original) | Qwen-Image-2.1 T-Head (FlagOS) |
|---|---|---|
| T2I-100 (ClipScore) | 33,66 | 33,80 |
| COCO-Image (ClipScore) | 25,34 | 25,25 |

Rendimiento de inferencia (BF16, una tarjeta):

| Metrica | NVIDIA H100 nativo | T-Head BF16 (FlagOS) |
|---|---|---|
| TFLOPS por tarjeta | 989 | 123 |
| Latencia mediana (s/imagen) | 6,52 | 37,44 |
| Throughput (imagenes/s) | 0,1534 | 0,0267 |
| Text encoder (media, s) | 0,03 | 0,116 |
| Bucle de denoising (media, s) | 6,32 | 36,86 |
| Decodificador VAE (media, s) | 0,13 | 0,427 |
| Tiempo por paso de denoising (ms) | 158 | 921,5 |
| Sobrecarga Torch-FL frente a nativo | 1,0 | 1,033 |
| Memoria pico (GiB) | 36,82 | 36,8 |
| Throughput / TFLOPS | 0,00015508 | 0,00021715 (140 %) |

No se han publicado resultados de benchmarks de calidad tipo FID, MMLU, HumanEval o GSM8K en la informacion disponible; las unicas metricas de calidad son las de ClipScore recogidas arriba.

## Requisitos de hardware

- VRAM estimada: 36,8-36,82 GiB de pico medido en BF16, tanto en H100 como en T-Head. No cabe en GPUs de consumo de 24 GB en BF16.
- GPU recomendadas: NVIDIA H100 (referencia de rendimiento); aceleradores T-Head con soporte FlagOS. No se documentan otros chips validados.
- GPU de consumo: no cabe en RTX 4090 (24 GB) en BF16; no se ha publicado una version cuantizada (FP8, GGUF, INT8) que permita reducir el requisito.
- Opciones de despliegue: diffusers con backend `flagos` mediante el script `run.sh infer` del repositorio PyTorch-Plugin-FL; imagen Docker `harbor.baai.ac.cn/flagrelease-public/qwen-image2.1-...`; descarga de pesos via ModelScope. No se mencionan vLLM (mas alla de la version incluida en la imagen), llama.cpp, Ollama ni TGI para este modelo de imagen.
- Latencia y throughput: 6,52 s/imagen en H100 (0,153 img/s) y 37,44 s/imagen en T-Head (0,027 img/s), con 40 pasos de denoising.
- Requisitos del contenedor: Docker 29.7.2, sistema operativo 24.04.2 LTS, acceso a dispositivos `/dev/alixpu_ctl` y `/dev/alixpu`, `--ipc=host` y limites de memoria desbloqueada (`memlock`).

## Comparativa con modelos similares

| Modelo | Parametros | Formato | Licencia | Enfoque | Rendimiento publicado |
|---|---|---|---|---|---|
| Qwen-Image-2.1-BF16-zhenwu-FlagOS-Express (este) | 7,12 B | safetensors BF16 | Apache 2.0 | Difusion T2I multi-chip via FlagOS | ClipScore 33,80 (T2I-100); 37,44 s/img en T-Head |
| Qwen-Image-2.1 (implementacion NVIDIA original) | 7,12 B (mismo modelo base) | no disponible en esta busqueda | Apache 2.0 | Difusion T2I en stack NVIDIA | ClipScore 33,66 (T2I-100); 6,52 s/img en H100 |
| Qwen-Image-2.1-BF16-zhenwu-FlagOS (variante no Express) | 7,12 B | safetensors BF16 | Apache 2.0 | Misma adaptacion FlagOS, empaquetado alternativo | No disponible |
| Otros modelos T2I de tamano comparable | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparacion mas informativa es contra la implementacion nativa del mismo modelo base, ya que la unica diferencia medible es el stack de ejecucion. No se dispone de datos de otros modelos T2I comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Solo genera imagenes en chino e ingles; no se documenta soporte de otros idiomas.
- El rendimiento en hardware no NVIDIA es aproximadamente 5,7 veces inferior en latencia que en H100 (37,44 s frente a 6,52 s por imagen), lo que limita su uso interactivo en esos entornos.
- El requisito de memoria (casi 37 GiB en BF16) impide su ejecucion en GPUs de consumo; no hay cuantizaciones publicadas en este repositorio.
- El repositorio tiene un volumen de adopcion muy bajo (2 descargas, 0 likes en el momento de la consulta), por lo que no hay validacion independiente de la comunidad.
- La model card no documenta sesgos del modelo base, tasa de alucinacion visual ni limitaciones de fidelidad de prompt; se desconoce el comportamiento en prompts ambiguos o adversarios.
- La integracion con AnythingLLM descrita en la model card parece generica y orientada a modelos de lenguaje; no queda claro que el servidor expuesto en `run.sh` implemente una API compatible con ese cliente para generacion de imagenes.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base subyacente (Qwen-Image-2.1) deberia verificarse de forma independiente antes de un despliegue en produccion.
- El contenedor requiere privilegios (`--privileged`) y acceso a dispositivos especificos del fabricante, lo que puede no ser aceptable en entornos con politicas de seguridad estrictas.
- No se han publicado resultados de benchmarks estandar de calidad de imagen (FID, CLIP en otros conjuntos) mas alla de los dos recogidos en la model card.

## Enlaces

- Hugging Face (este repositorio): https://huggingface.co/FlagRelease/Qwen-Image-2.1-BF16-zhenwu-FlagOS-Express
- Hugging Face (variante FlagOS): https://huggingface.co/FlagRelease/Qwen-Image-2.1-BF16-zhenwu-FlagOS
- ModelScope (Express): https://www.modelscope.cn/models/FlagRelease/Qwen-Image-2.1-BF16-zhenwu-FlagOS-Express
- ModelScope (variante FlagOS): https://www.modelscope.cn/models/FlagRelease/Qwen-Image-2.1-BF16-zhenwu-FlagOS
- Hugging Peers (espejo): https://huggingpeers.co/models/FlagRelease/Qwen-Image-2.1-BF16-zhenwu-FlagOS-Express
- AnythingLLM: https://anythingllm.com/
- Triton (dependencia de FlagGems): https://github.com/openai/triton
