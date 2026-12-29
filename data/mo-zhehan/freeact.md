# Mo-ZheHan/FreeAct

## Resumen

FreeAct es un conjunto de checkpoints para adaptacion de politicas de robot sin demostraciones del dominio objetivo, desarrollado por Zhe-Han Mo y colaboradores (publicado en NeurIPS 2026). El metodo entrena un modelo de accion latente (LAM) basado en un VQ-VAE sobre caracteristicas congeladas de DINOv3 ViT-B/16 que etiqueta pseudo-acciones videos generados de las tareas objetivo, y adapta con esas etiquetas una politica vision-language-action (VLA) construida sobre Qwen3-VL-4B-Instruct mediante adaptadores LoRA de rango 64 y 64 tokens de accion latente anadidos.

El problema que resuelve es la necesidad de demostraciones expertas en el entorno destino para adaptar una politica robotica: FreeAct sustituye esas demostraciones por videos generados con Wan 2.6, supervisados con el LAM y combinados con supervision de acciones del dominio fuente (DROID, LIBERO). El repositorio agrupa tres etapas de entrenamiento (LAM, VLA preentrenada y politica adaptada), variantes auto-evolucionadas y baselines con tokenizadores UniVLA y LAPA.

Es relevante ahora porque ofrece un pipeline completo y reproducible de adaptacion libre de demostraciones para manipulacion de mesa (brazo Franka en LIBERO), con pesos publicados bajo Apache-2.0 salvo el checkpoint del LAM, condicionado por la licencia de DINOv3.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLA sobre Qwen3-VL-4B-Instruct con adaptadores LoRA (rango 64) y 64 tokens de accion latente; LAM auxiliar: VQ-VAE sobre caracteristicas DINOv3 ViT-B/16 |
| Parametros totales | No disponible (el repo ocupa 18.5 GB e incluye multiples checkpoints; la base es Qwen3-VL-4B-Instruct de 4B) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (checkpoints en safetensors/PyTorch; no se documentan variantes GGUF) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0, excepto `lam/lam.ckpt`, sujeto a la licencia de DINOv3 de Meta |
| Formato de pesos | Safetensors y checkpoints PyTorch (`action_decoder.pt`, `lam.ckpt`), cargables con PEFT; estadisticas en `action_stats.json` |

## Arquitectura y entrenamiento

La politica parte de Qwen3-VL-4B-Instruct y anade adaptadores LoRA de rango 64 junto con 64 tokens de accion latente nuevos en el vocabulario. Dada una imagen de vista de agente y una instruccion en lenguaje natural, el modelo predice 4 tokens de accion latente; una cabeza continua (`action_decoder.pt`, normalizada con `action_stats.json`) decodifica los estados ocultos de esos tokens en un chunk de acciones 7D de efector final. El LAM es un VQ-VAE entrenado sobre caracteristicas congeladas de DINOv3 ViT-B/16 que codifica dos fotogramas separados 1 s en 4 tokens de un codebook de 64 entradas, con anclaje en el movimiento del efector final en el marco de camara durante el entrenamiento.

Los datos de entrenamiento incluyen DROID, demostraciones de LIBERO (regeneradas por OpenVLA), videos generados con Wan 2.6 y rollouts seleccionados por un MLLM; los conjuntos se publican en `Mo-ZheHan/FreeAct-Data` y `Mo-ZheHan/droid`. El pipeline tiene tres etapas (LAM, preentrenamiento VLA y adaptacion) y se complementa con variantes auto-evolucionadas (`self_evolve`, `self_evolve_camera`, `self_evolve_bottle`) y baselines que sustituyen el tokenizador por UniVLA o LAPA. No se documenta en la informacion disponible el uso de RLHF o DPO, ni el numero de tokens de entrenamiento.

## Capacidades

- Prediccion de acciones roboticas continuas 7D de efector final en chunks a partir de imagen e instruccion.
- Comprension visio-linguistica heredada de Qwen3-VL-4B-Instruct (interpretacion de imagen de vista de agente e instrucciones en ingles).
- Tokenizacion de acciones latentes mediante VQ-VAE con codebook de 64 entradas y 4 tokens por paso de 1 s.
- Adaptacion sin demostraciones del dominio destino mediante pseudo-etiquetado de videos generados.
- Aprendizaje auto-evolucionado a partir de rollouts seleccionados por un MLLM.
- Soporte de tool calling, agentes multi-paso, vision general o audio: no documentado para estos checkpoints en la informacion disponible.
- Capacidades multilingues: solo se declara ingles.

## Casos de uso

- Adaptacion de politica a una nueva mesa o entorno de laboratorio: generar videos de la tarea con Wan 2.6, pseudo-etiquetarlos con el LAM y afinar la politica con supervisión del dominio fuente, evitando teleoperar demostraciones.
- Investigacion en manipulacion de mesa con LIBERO: usar `stage3/` o `self_evolve/` como linea base reproducible en tareas tabletop con brazo Franka.
- Comparativa de tokenizadores de accion latente: los checkpoints `baselines/univla/` y `baselines/lapa/` permiten medir el efecto del tokenizador frente al LAM propuesto en igualdad de condiciones.
- Estudio de auto-evolucion de politicas: emplear `self_evolve_camera/` y `self_evolve_bottle/` para analizar como los rollouts seleccionados por MLLM modifican el comportamiento en variantes de tarea.
- Generacion de datos sinteticos de accion: usar el LAM para etiquetar videos nuevos y construir datasets de acciones latentes para otros entrenamientos.
- Prototipado en simulacion con PyTorch o Jittor: cargar `stage3/*` con el codigo del repositorio para evaluar el pipeline completo antes de plantear validacion en hardware real.
- Analisis de chunking de acciones: el decodificador continuo con `action_stats.json` permite estudiar la granularidad de chunks de acciones 7D en tareas de recogida y colocacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible en la informacion proporcionada. Como referencia, la base Qwen3-VL-4B-Instruct en BF16 requiere del orden de 8-10 GB solo para pesos, mas adaptadores LoRA, tokens adicionales y cabeza de accion; el repo completo ocupa 18.5 GB en disco.
- GPU recomendadas: no disponibles de forma explicita; por tamano de la base, una GPU con 16-24 GB (RTX 4090, A6000, A100) es el escenario razonable, sin dato confirmado por el autor.
- Cabe en GPU de consumo: no confirmado; previsiblemente si en GPUs de 24 GB en BF16 o menos con cuantizacion, pero no se documentan cuantizaciones.
- Opciones de despliegue: implementaciones PyTorch y Jittor del repositorio (`Mo-ZheHan/FreeAct` y `Mo-ZheHan/FreeAct-Jittor`), carga via PEFT y descarga con `hf download`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FreeAct | Base 4B + LoRA | No disponible | VLA con acciones latentes LAM y videos generados | Apache-2.0 (LAM bajo licencia DINOv3) | Hugging Face, codigo PyTorch y Jittor |
| UniVLA (baseline incluido) | No disponible | No disponible | VLA con tokenizador de acciones UniVLA | No disponible | Baseline en este repo y repo OpenDriveLab/UniVLA |
| LAPA (baseline incluido) | No disponible | No disponible | Pretrenamiento de acciones latentes LAPA | No disponible | Baseline en este repo y repo LatentActionPretraining/LAPA |
| OpenVLA | No disponible | No disponible | VLA sobre LLM con datos LIBERO regenerados | No disponible | Repo openvla/openvla |

## Limitaciones y advertencias

- Los checkpoints estan entrenados para un brazo Franka en tareas tabletop de LIBERO y no se han validado en robots reales; el despliegue real queda fuera de alcance sin validacion adicional.
- Solo se declara soporte de ingles.
- El checkpoint `lam/lam.ckpt` contiene pesos de DINOv3 ViT-B/16 de Meta y esta sujeto a la licencia de DINOv3, lo que impone condiciones adicionales frente al resto del repo (Apache-2.0).
- Dependencia de videos generados con Wan 2.6: la calidad de la adaptacion depende de la fidelidad fisica de esos videos.
- Riesgo de alucinacion visio-linguistica heredado de Qwen3-VL-4B-Instruct no cuantificado en la informacion disponible.
- No se documentan sesgos conocidos, cuantizaciones ni metricas de latencia.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de uso en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Mo-ZheHan/FreeAct
- Paper (arXiv): https://arxiv.org/abs/2611.40406
- PDF del paper: https://freeact.pages.dev/FreeAct.pdf
- Pagina del proyecto: https://freeact.pages.dev/
- Codigo PyTorch: https://github.com/Mo-ZheHan/FreeAct
- Codigo Jittor: https://github.com/Mo-ZheHan/FreeAct-Jittor
- Dataset FreeAct-Data: https://huggingface.co/datasets/Mo-ZheHan/FreeAct-Data
- Dataset DROID: https://huggingface.co/datasets/Mo-ZheHan/droid
- Modelo base Qwen3-VL-4B-Instruct: https://huggingface.co/Qwen/Qwen3-VL-4B-Instruct
- Repositorio Qwen3-VL: https://github.com/QwenLM/Qwen3-VL
- DINOv3: https://github.com/facebookresearch/dinov3
- Licencia DINOv3: https://huggingface.co/Mo-ZheHan/FreeAct/blob/main/lam/DINOv3_LICENSE.md
- DROID: https://droid-dataset.github.io/
- LIBERO: https://github.com/Lifelong-Robot-Learning/LIBERO
- OpenVLA: https://github.com/openvla/openvla
- Wan Video: https://github.com/Wan-Video
- UniVLA: https://github.com/OpenDriveLab/UniVLA
- LAPA: https://github.com/LatentActionPretraining/LAPA
- OpenReview: https://openreview.net/forum?id=wNWxVVntG2
