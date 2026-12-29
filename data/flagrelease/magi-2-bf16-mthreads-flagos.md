# FlagRelease/Magi-2-BF16-mthreads-FlagOS

## Resumen
MAGI-2 es un modelo fundacional de generación conjunta de vídeo y audio desarrollado por Sand.ai (三呆科技), publicado en pesos abiertos el 29 de diciembre de 2026. Genera vídeo con audio sincronizado a partir de prompts de texto, y admite la primera imagen de vídeo, imágenes, vídeos y audio como entradas de referencia. El modelo base tiene 482.259.460.480 parámetros totales, con aproximadamente 27.000 millones activados por token en cada paso, y produce vídeo a 540p o 720p junto con audio estéreo a 44,1 kHz tras 16 pasos de eliminación de ruido.

Esta tarjeta concreta, `FlagRelease/Magi-2-BF16-mthreads-FlagOS`, es una adaptación del modelo original de Sand.ai realizada por la comunidad FlagOS ZhongZhi (众智) para chips Moore Threads (MUSA), en pesos BF16. El repositorio ocupa 965,1 GB y está licenciado bajo Apache-2.0. La relevancia de esta variante reside en la portabilidad: el mismo modelo funciona con aceleradores de siete fabricantes (T-Head, NVIDIA, MetaX, Hygon, Huawei Ascend, Moore Threads y Kunlunxin) bajo la pila FlagOS, y en dos nodos con 16 GPU NVIDIA H100 la versión optimizada por FlagOS redujo el tiempo mediano (P50) de generación de un vídeo de 10 segundos a 720p con audio en un 21,5 %.

La distribución es multimodal e incluye componentes auxiliares: `Qwen/Qwen3.5-27B` como codificador de texto, `Wan-AI/Wan2.2-TI2V-5B` (Wan2.2_VAE.pth) como VAE y `earlab/EAR_VAE` (ear_vae_44k.pyt) como VAE de audio.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de generación conjunta texto-a-vídeo y audio; se indica Mixture of Experts por los 482 B totales y 27 B activos, sin detalle de bloques) |
| Parametros totales | 482.259.460.480 |
| Parametros activos | ~27.000 millones por token |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (pesos distribuidos en BF16) |
| Idiomas soportados | chino (zh), inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |
| Pipeline | no disponible |
| Tamaño del repositorio | 965,1 GB |
| Pasos de inferencia | 16 pasos de eliminación de ruido |
| Resoluciones de salida | 540p y 720p, audio estéreo 44,1 kHz |
| Aceleradores soportados (FlagOS) | T-Head, NVIDIA, MetaX, Hygon, Huawei Ascend, Moore Threads, Kunlunxin |

## Arquitectura y entrenamiento
La model card describe MAGI-2 como un modelo fundacional de generación audio-vídeo conjunto que crea vídeo y audio simultáneamente a partir de texto. Con 482 B de parámetros y ~27 B activos por token, la configuración es coherente con una arquitectura de mezcla de expertos (MoE), aunque la tarjeta no detalla el número de capas, expertos ni mecanismo de atención. La generación se ejecuta en 16 pasos de denoising y produce 540p o 720p con audio estéreo de 44,1 kHz. La entrada puede ser solo texto, o incluir una primera imagen de referencia, imágenes, vídeos y audio.

El sistema completo se compone de cuatro piezas descargadas por separado en este repositorio de adaptación: los pesos base de `sand-ai/MAGI-2`, el codificador de texto `Qwen/Qwen3.5-27B`, el VAE de vídeo `Wan2.2_VAE.pth` de `Wan-AI/Wan2.2-TI2V-5B` y el VAE de audio `ear_vae_44k.pyt` de `earlab/EAR_VAE`. La model card no aporta datos sobre número de tokens de entrenamiento, composición del dataset, uso de RLHF/DPO ni innovaciones técnicas concretas de la capa de atención o decodificación.

La aportación de esta variante es de sistema: FlagOS unifica las capas de modelo, sistema y chip para ejecutar el mismo código en aceleradores de varios fabricantes, y la imagen FlagOS-Mthreads permite desplegar el modelo en contenedores con PyTorch 2.9.1 sobre Torch-MUSA 2.9.1.post2.

## Capacidades
- Generación de vídeo a partir de texto (text-to-video) con audio sincronizado generado conjuntamente.
- Generación de texto-a-vídeo con audio (text-to-audio-video) y modo imagen-a-vídeo-audio usando una primera imagen como referencia.
- Condicionamiento con vídeos e imágenes de referencia (según la descripción de entradas de referencia de la model card).
- Salida de audio estéreo a 44,1 kHz generada junto al vídeo, no como una fase separada.
- Resoluciones de 540p y 720p en 16 pasos de denoising.
- Soporte multilingüe de prompts limitado a chino e inglés.
- No se documentan capacidad de tool calling, uso como agente, razonamiento multi-paso, modo de razonamiento ampliado, visión general (más allá de la condición de vídeo) ni matemáticas.

## Casos de uso
- Generación de anuncios y piezas publicitarias cortas: el modelo produce un clip de 10 segundos en 720p con pista de audio a 44,1 kHz en una sola pasada de 16 pasos, lo que evita la alineación posterior entre vídeo y sonido.
- Prototipado de guiones para cine o animación: a partir de una primera imagen fija (`first-frame.jpg`) se puede generar la secuencia con audio de ambiente y diálogo, útil para validar una escena antes de producirla.
- Creación de contenido con doblaje o narración localizada: con prompts en chino o inglés se generan variantes de una pieza con voz y audio asociados, sin pipeline TTS independiente.
- Producción de fondos y clips para redes con audio integrado: al aceptar audio y vídeo de referencia, se puede condicionar el resultado con una pista de música o un estilo visual ya existente.
- Generación automática de material para bases de datos sintéticas de audio-vídeo: el modo texto-a-audio-vídeo permite escalar la creación de pares vídeo-sonido para entrenar modelos de detección de eventos sonoros o de sincronía audiovisual.
- Despliegue en infraestructura no NVIDIA: al estar adaptado a Moore Threads S5000 y a otros seis aceleradores vía FlagOS, permite ejecutar generación audio-vídeo en centros de datos con hardware no CUDA siguiendo el runtime MUSA.
- Evaluación de portabilidad y rendimiento de pilas de software: el repositorio incluye scripts e imagen de contenedor para reproducir el benchmark VBench++ y comparar la pila FlagOS frente a la nativa.

## Benchmarks y rendimiento
| Metrica | Magi-2-Nvidia-Origin | Magi-2-Mthreads-FlagOS |
|---|---|---|
| VBench++ (subconjunto, 30 casos) | 87,77 | 87,85 |
| Latencia de generación P50 (mismo runtime, 30 casos) | no disponible | 570,32 s |
| Latencia de generación P95 (mismo runtime, 30 casos) | no disponible | 633,73 s |

Además, la model card reporta una reducción del 21,5 % en el tiempo mediano (P50) de generación de un vídeo de 10 segundos a 720p con audio en dos nodos con 16 GPU NVIDIA H100, comparando la versión optimizada por FlagOS con la pila nativa. No se publican resultados de benchmarks de texto como MMLU, HumanEval o GSM8K, que no aplican a un generador audio-vídeo.

## Requisitos de hardware
- Los pesos BF16 suman 482.259.460.480 parámetros; el repositorio completo ocupa 965,1 GB, por lo que el despliegue requiere almacenamiento de al menos 1 TB además de los componentes auxiliares (codificador Qwen3.5-27B, VAE de vídeo y VAE de audio).
- La configuración documentada por el autor es de dos servidores con 8 aceleradores cada uno: Moore Threads S5000 × 16 en total, con driver/SDK 5.3.0-server y MUSA 5.3.0, red InfiniBand con RDMA y `shm-size` de 64 GB.
- Con 16 GPU NVIDIA H100 (dos nodos) se midió el rendimiento de la comparativa de latencia; no se detalla la VRAM consumida por GPU.
- No cabe en GPU de consumo (RTX 4090 o similar): el tamaño del modelo base (482 B) exige paralelismo multi-nodo y no hay variantes cuantizadas publicadas en esta tarjeta (solo BF16).
- Opciones de despliegue: imagen de contenedor `flagrelease-mthreads-release-model_magi-2-tree_44-gems_...` en `harbor.baai.ac.cn/flagrelease-public/`, con scripts de inferencia `run_magi2.sh`; el runtime requiere Docker 24.0.9 con el runtime de contenedores de Moore Threads. No se documentan vLLM, llama.cpp, Ollama ni TGI para este modelo.
- Latencia observada por el autor: P50 de 570,32 s y P95 de 633,73 s para la tarea de benchmark de 30 casos; no se especifica el throughput.
- La model card incluye una guía de integración con AnythingLLM, aunque el uso descrito en ella corresponde a un flujo de chat genérico y no describe la invocación real del generador de vídeo.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Modalidad de salida | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MAGI-2 (Sand.ai / FlagOS MThreads, esta tarjeta) | 482 B totales, ~27 B activos | no disponible | vídeo 540p/720p + audio 44,1 kHz | Apache-2.0 | pesos abiertos en Hugging Face |
| Wan2.2-TI2V-5B (Wan-AI) | ~5 B (VAE usado por MAGI-2) | no disponible | vídeo (VAE de vídeo) | no disponible en esta ficha | Hugging Face |
| Qwen3.5-27B (codificador de texto de MAGI-2) | ~27 B | no disponible | texto | no disponible en esta ficha | Hugging Face |

No se dispone de resultados de benchmark comparativos frente a otros generadores audio-vídeo como Veo, Sora o Kling, ni de sus fichas técnicas en la información proporcionada; la única comparación disponible es la interna entre la versión nativa NVIDIA y la adaptación FlagOS (VBench++ 87,77 frente a 87,85).

## Limitaciones y advertencias
- Solo se soportan prompts en chino e inglés; el rendimiento en otros idiomas no está documentado.
- No se han publicado datos sobre sesgos, composición del dataset de entrenamiento ni filtros de seguridad, lo que dificulta evaluar riesgos de contenido generado.
- Riesgo de alucinación y artefactos temporales propio de los modelos de generación vídeo-audio; la model card no documenta evaluaciones específicas de coherencia temporal o sincronía labial.
- La licencia Apache-2.0 permite uso comercial, pero los componentes auxiliares (`Qwen/Qwen3.5-27B`, `Wan2.2-TI2V-5B`, `EAR_VAE`) se descargan por separado y pueden tener licencias distintas que deben verificarse antes de un despliegue comercial.
- Los pesos están en BF16 y el repositorio requiere ~1 TB de disco y paralelismo multi-nodo; no hay cuantizaciones GGUF ni versiones para GPU de consumo.
- La integración de AnythingLLM descrita en la model card es genérica y no refleja el uso real del modelo como generador de vídeo; conviene usar los scripts `run_magi2.sh` incluidos.
- El tamaño de contexto y la longitud máxima de prompt no están documentados, lo que limita el diseño de entradas largas o multi-referencia.

## Enlaces
- Tarjeta de la variante FlagOS MThreads: https://huggingface.co/FlagRelease/Magi-2-BF16-mthreads-FlagOS
- Pesos base de Sand.ai: https://huggingface.co/sand-ai/MAGI-2
- Codificador de texto: https://huggingface.co/Qwen/Qwen3.5-27B
- VAE de vídeo: https://huggingface.co/Wan-AI/Wan2.2-TI2V-5B
- VAE de audio: https://huggingface.co/earlab/EAR_VAE
- Repositorio de imagen FlagOS: harbor.baai.ac.cn/flagrelease-public/flagrelease-mthreads-release-model_magi-2-tree_44-gems_0.0.0.dev0.g610dac04453e-cx_0.15.0rc2.dev26.gba5183f598fc.dirty-python_3.10.12-torch_musa-2.9.1-pcp_5.3.0-gpu_mthreads001-arc_amd64-driver_5.3.0-server:202612291757
- AnythingLLM: https://anythingllm.com/
