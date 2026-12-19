# lhslhslhs/Multi-GraspLLM-Pro-4B

## Resumen

Multi-GraspLLM-Pro-4B es un modelo de vision-lenguaje-accion (VLA) para generacion de agarres diestros semanticos sobre nubes de puntos 3D, desarrollado por el usuario lhslhslhs y presentado como parte de la familia Multi-GraspLLM-Pro (0.8B / 2B / 4B / 9B). Combina un codificador de nube de puntos Utonia (backbone PTv3 sparse, 256 tokens de geometria), un backbone multimodal Qwen3.5-4B y una cabeza de accion DiT de 12 capas con flow-matching, todo entrenado de extremo a extremo sobre el dataset Multi-GraspSet-16M-pro (59.532 objetos y 16,03 millones de agarres verificados en Isaac Sim 6.2 en cinco morfologias de mano).

El modelo resuelve el problema de generar poses de agarre (traslacion, rotacion y articulaciones) condicionadas semanticamente por objeto, parte y morfologia de mano, sin necesidad de malla del objeto en inferencia: usa guiado puro sobre nube de puntos con Best-of-12 ODE paralelo, guardia de parte por consenso-medoide y SDF convexo centrado en la mano. Su relevancia radica en que un unico checkpoint cubre cinco manos roboticas (Shadow 31-DoF, Allegro 25-DoF, Barrett 17-DoF, Jaco 12-DoF y Franka Panda 9-DoF) y alcanza el mejor resultado de la familia en precision funcional estricta sobre objetos no vistos (50,8% / 58,4%).

Es un modelo post-paper: la model card advierte explicitamente de que su arquitectura, escala de datos y evaluacion difieren del articulo original Multi-GraspLLM (arXiv:2412.08468).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Multimodal VLA: codificador de nube de puntos Utonia (PTv3 sparse, 256 tokens) + LLM Qwen3.5-4B (GatedDeltaNet con left-padding + FlashAttention-2) + cabeza DiT de 12 capas con flow-matching (768d / 12h, cross-attention completa al VLM, difusion repetida R=4) + supervision auxiliar AR 256-Bin Pose (FM+AR256) |
| Parametros totales | 5.148.503.116 (metadatos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors; el repo ocupa 10,3 GB) |
| Idiomas soportados | No disponibles |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (checkpoint unificado de 9,6 GB) |

## Arquitectura y entrenamiento

El modelo sigue un diseno de tres modulos acoplados de extremo a extremo. El codificador geometrico Utonia, basado en el backbone sparse PTv3, procesa nubes de puntos metricas (la API de ejemplo acepta 8192 puntos en metros) y produce 256 tokens de geometria; se mantiene descongelado durante el entrenamiento. El backbone multimodal es Qwen3.5-4B, con atencion GatedDeltaNet con left-padding y FlashAttention-2, que integra los tokens geometricos con las instrucciones semanticas (objeto, parte, mano). La cabeza de accion es un DiT de 12 capas con flow-matching (768 dimensiones, 12 cabezas) que atiende por cross-attention a todo el VLM y repite el proceso de difusion R=4 veces; se anade una supervision auxiliar autoregresiva de pose en 256 bins (FM+AR256).

El entrenamiento se realizo sobre Multi-GraspSet-16M-pro, con 59.532 objetos y 16,03 millones de agarres verificados en Isaac Sim 6.2 en cinco morfologias: Shadow Hand (31-DoF), Allegro Hand (25-DoF), Barrett Hand (17-DoF), Jaco Hand (12-DoF) y Franka Panda (9-DoF). En inferencia, el modelo aplica guiado SOTA puro sobre nube de puntos (sin malla): Best-of-12 con ODE paralelo, guardia de parte por consenso-medoide, SDF convexo centrado en la mano y pulido conjunto acotado por articulaciones en 10 pasos. No se especifican en la informacion disponible el numero exacto de tokens de entrenamiento, la composicion detallada del dataset ni si se aplicaron fases de RLHF o DPO.

## Capacidades

- Generacion de poses de agarre diestro (traslacion, rotacion 3x3 y articulaciones) a partir de nubes de puntos 3D y contexto semantico (nombre de objeto y parte).
- Soporte multi-morfologia con un unico checkpoint: Shadow Hand, Allegro Hand, Barrett Hand, Jaco Hand y Franka Panda.
- Condicionamiento semantico por parte del objeto (por ejemplo, asir el asa de una taza).
- Inferencia sin malla del objeto: guiado puro sobre nube de puntos con Best-of-12 ODE paralelo y pulido conjunto en 10 pasos.
- Integracion con el ecosistema transformers (pipeline_tag: robotics) y endpoints compatibles segun los metadatos del Hub.
- Capacidades de LLM subyacente (Qwen3.5-4B) no documentadas en la model card: no se detalla soporte de tool calling, agentes, vision 2D ni modo de razonamiento.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Manipulacion robotica en almacen con objetos desconocidos: el modelo genera agarres sobre nubes de puntos de objetos no vistos (59,6% de tasa de exito en el split Unseen) sin requerir malla ni reentrenamiento, lo que permite desplegarlo en lineas de picking con catalogo cambiante.
- Control de manos antropomorficas de alta dimension: con un unico checkpoint se cubren Shadow (31-DoF), Allegro (25-DoF), Barrett (17-DoF) y Jaco (12-DoF), de modo que un mismo pipeline de inferencia sirve para distintas plataformas de investigacion en laboratorio.
- Agarre guiado por parte en tareas de precision: la condicion semantica de parte (por ejemplo, asa de una taza o mango de una herramienta) permite dirigir el agarre a la zona funcional; el modelo logra 50,8% de precision funcional estricta en objetos no vistos, el mejor valor de la familia.
- Agarre con brazo paralelo Franka Panda en entornos de fabricacion: la morfologia Panda (9-DoF) esta soportada por el mismo modelo, lo que facilita integrar generacion de agarres en celdas de pick-and-place con brazos de 7 ejes.
- Evaluacion y benchmark de investigacion en grasping: el modelo y el dataset Multi-GraspSet-16M-pro permiten reproducir splits Seen/Unseen con 500 agarres descontaminados en Isaac Sim 6.2, utiles como linea base para nuevos metodos VLA.
- Prototipado rapido en robotica de investigacion: la API de Python (load_model_and_tokenizer y generate_for_pointcloud) permite obtener traslacion, rotacion y articulaciones desde un array NumPy (8192, 3) en metros, adecuado para iterar sobre politicas de agarre en simulacion.
- Generacion de datos sinteticos de agarre: el modelo puede usarse para preanotar poses candidatas sobre nubes de puntos nuevas antes de validarlas en simulador, reduciendo el coste de anotacion manual.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre Isaac Sim 6.2 (`paper_3dir`, splits descontaminados de 500 agarres). SR = tasa de exito; Joint = exito conjunto; Func = precision funcional (Strict / Soft30).

| Modelo | Seen SOTA SR (Joint) | Unseen SOTA SR (Joint) | Avg SR | Unseen Noisy-2mm | Seen Func (Strict / Soft30) | Unseen Func (Strict / Soft30) |
|---|---:|---:|---:|---:|---:|---:|
| Point-BERT + Vicuna-7B | 56,2% (48,0%) | 54,0% (38,5%) | 55,1% | 37,6% | 54,8% / 68,3% | 47,9% / 58,5% |
| Multi-GraspLLM-Pro-0.8B | 58,2% (50,5%) | 59,2% (41,8%) | 58,7% | 54,8% | 55,6% / 69,0% | 47,7% / 57,7% |
| Multi-GraspLLM-Pro-2B | 54,6% (45,6%) | 63,2% (47,8%) | 58,9% | 52,4% | 56,4% / 67,9% | 50,6% / 58,0% |
| **Multi-GraspLLM-Pro-4B** | 57,2% (47,8%) | 59,6% (47,0%) | 58,4% | 46,0% | 55,5% / 66,6% | **50,8%** / 58,4% |
| Multi-GraspLLM-Pro-9B | 60,0% (47,8%) | 59,6% (45,6%) | 59,8% | 51,2% | 56,6% / 70,3% | 46,6% / 57,5% |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. El checkpoint unificado en safetensors ocupa 9,6 GB (repo de 10,3 GB), por lo que en precision nativa (probablemente bf16/fp16) se requiere del orden de 10-12 GB de VRAM solo para pesos, mas activaciones del codificador de nube de puntos y del DiT; con cuantizacion a 8 bits o 4 bits (no documentada por el autor) cabria en GPUs consumer de 12-16 GB.
- GPU recomendadas: no especificadas por el autor. Por tamano, encaja en A100 40/80 GB, H100, L40S o RTX 4090 (24 GB) en precision nativa; en RTX 3090/4080 (16-24 GB) es probable que funcione con margen reducido.
- Cabe en GPU consumer: si, previsiblemente en RTX 4090, RTX 3090 y RTX 4080/5080 (24 GB o mas) con precision nativa; en GPUs de 12-16 GB requeriria cuantizacion no documentada.
- Opciones de despliegue: el autor documenta instalacion via `pip install -e .` del repositorio GitHub Multi-GraspLLM-Pro y scripts propios (`graspllm/eval/grasp_inference.py`); los metadatos indican compatibilidad con transformers y endpoints. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. La inferencia incluye Best-of-12 ODE paralelo y un pulido de 10 pasos, lo que anade coste computacional no cuantificado en la model card.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (Unseen SR / Func Strict) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Point-BERT + Vicuna-7B | 7B (LLM) | No disponible | 54,0% / 47,9% | No disponible | Baseline del paper |
| Multi-GraspLLM-Pro-0.8B | ~0,8B | No disponible | 59,2% / 47,7% | Apache-2.0 | Hugging Face |
| Multi-GraspLLM-Pro-2B | ~2B | No disponible | 63,2% / 50,6% | Apache-2.0 | Hugging Face |
| **Multi-GraspLLM-Pro-4B** | 5,15B | No disponible | 59,6% / 50,8% | Apache-2.0 | Hugging Face |
| Multi-GraspLLM-Pro-9B | ~9B | No disponible | 59,6% / 46,6% | Apache-2.0 | Hugging Face |

La familia Multi-GraspLLM-Pro comparte dataset, arquitectura y protocolo de evaluacion, por lo que la comparativa interna es directa: el 4B no lidera en SR medio (58,4% frente a 59,8% del 9B) pero si en precision funcional estricta sobre objetos no vistos (50,8%), con un equilibrio entre coste y rendimiento. No se dispone de datos de otros modelos de grasping VLA ajenos a esta familia en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo post-paper: la model card advierte de que la arquitectura, la escala del dataset y la evaluacion difieren del articulo original Multi-GraspLLM (arXiv:2412.08468); no debe citarse como reproduccion del paper.
- Rendimiento moderado en ruido: en el split Unseen Noisy-2mm el 4B obtiene 46,0%, por debajo del 0.8B (54,8%), el 2B (52,4%) y el 9B (51,2%); la robustez ante ruido de nube de puntos es inferior a la de modelos mas pequenos de la familia.
- Sesgos conocidos: no documentados. El entrenamiento con datos sinteticos de Isaac Sim 6.2 puede inducir una brecha de dominio (sim-to-real) no cuantificada en la model card.
- Riesgo de alucinacion: no evaluado para el componente LLM; el modelo esta orientado a salida de pose y articulaciones, no a generacion de texto libre.
- Limitaciones de contexto e idioma: no disponibles; los idiomas soportados no se especifican.
- Restricciones de licencia: Apache-2.0, permisiva para uso comercial con atribucion y sin garantia; no se indican restricciones adicionales.
- Caveats para produccion: no se documentan latencias, requisitos de VRAM oficiales ni cuantizaciones soportadas; la inferencia depende de un paquete propio (`graspllm`) fuera del ecosistema estandar de transformers, lo que anade coste de integracion y mantenimiento. El modelo tiene 0 descargas y 0 likes en el Hub en el momento de la consulta, por lo que no hay validacion de la comunidad.
- Dependencia del simulador: las metricas reportadas provienen de Isaac Sim 6.2; el rendimiento en robot real no esta verificado en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/lhslhslhs/Multi-GraspLLM-Pro-4B
- Repositorio de codigo (GitHub): https://github.com/a1885199500-lgtm/Multi-GraspLLM-Pro
- Dataset Multi-GraspSet-16M-pro: https://huggingface.co/datasets/RoboMatrix/Multi-GraspSet-16M-pro
- Pagina del proyecto: https://multi-graspllm.github.io/
- Paper original (arXiv:2412.08468): https://arxiv.org/abs/2412.08468
- Modelos de la familia: https://huggingface.co/lhslhslhs/Multi-GraspLLM-Pro-0.8B , https://huggingface.co/lhslhslhs/Multi-GraspLLM-Pro-2B , https://huggingface.co/lhslhslhs/Multi-GraspLLM-Pro-9B
