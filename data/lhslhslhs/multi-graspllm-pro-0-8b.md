# lhslhslhs/Multi-GraspLLM-Pro-0.8B

## Resumen

Multi-GraspLLM-Pro-0.8B es un modelo vision-language-action (VLA) especializado en generacion de agarres diestros (dexterous grasping) semanticamente guiados para robotica, desarrollado por el usuario lhslhslhs y presentado como miembro ligero de la familia Multi-GraspLLM-Pro, una actualizacion open source posterior al paper CoRL 2026 (arXiv:2412.08468). El modelo combina un codificador de nubes de puntos 3D Utonia (backbone sparse PTv3 con 256 tokens de geometria), un backbone LLM multimodal Qwen3.5-0.8B y una cabeza de accion DiT flow-matching de 12 capas con cross-attention completa al VLM.

La propuesta resuelve un problema concreto: generar poses de agarre (traslacion, rotacion y articulaciones de la mano) a partir exclusivamente de una nube de puntos, sin necesidad de malla del objeto, y con un unico checkpoint que cubre cinco morfologias roboticas distintas (Shadow Hand 31-DoF, Allegro 25-DoF, Barrett 17-DoF, Jaco 12-DoF y Franka Panda 9-DoF). Se entrena de extremo a extremo sobre el dataset Multi-GraspSet-16M-pro (59.532 objetos y 16,03 millones de agarres verificados en Isaac Sim 6.2).

Su relevancia actual radica en que, con menos de 1B de parametros en el LLM y 2,5 GB de safetensors totales, supera en sus benchmarks internos a un baseline de 7B (Point-BERT + Vicuna-7B) en tasa de exito media (+3,6 pp) y bajo ruido de sensor de 2 mm (+17,2 pp), lo que lo hace apto para despliegue en hardware de borde en pipelines de robotica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLA hibrida: encoder 3D Utonia (PTv3 sparse) + LLM Qwen3.5-0.8B (GatedDeltaNet + FlashAttention-2) + cabeza DiT flow-matching de 12 capas (768d / 12h) |
| Parametros totales | 1.309.330.828 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (repo de 2,6 GB; 2,5 GB segun la model card) |

## Arquitectura y entrenamiento

El modelo sigue un diseno de tres modulos entrenados de extremo a extremo. El encoder de nube de puntos es Utonia, un backbone sparse PTv3 que produce 256 tokens de geometria y que no se congela durante el entrenamiento. El backbone multimodal es Qwen3.5-0.8B con padding a la izquierda, GatedDeltaNet y FlashAttention-2. La cabeza de accion es un DiT de flow-matching de 12 capas con dimension 768 y 12 cabezas, con cross-attention completa contra el VLM y difusion repetida con R=4, complementada con una supervision auxiliar de pose AR de 256 bins (esquema FM+AR256).

El entrenamiento se realiza sobre Multi-GraspSet-16M-pro: 59.532 objetos y 16,03 millones de agarres verificados en Isaac Sim 6.2, distribuidos entre cinco encarnaciones roboticas. La model card no detalla el numero de tokens de texto ni si hubo fases de RLHF o DPO. En inferencia, el modelo aplica una guia SOTA en tiempo de test basada solo en nube de puntos: Best-of-12 con ODE paralelo, Consensus-Medoid part guard, SDF de convex hull centrado en la mano y un pulido conjunto de 10 pasos con limites articulares, sin requerir malla del objeto.

## Capacidades

- Generacion de poses de agarre 6-DoF (traslacion y rotacion) mas valores articulares para manos multi-dedo.
- Procesamiento de nubes de puntos 3D metricas (por ejemplo, 8192 puntos en metros) como unica entrada geometrica, sin malla.
- Soporte multi-encarnacion con un unico checkpoint: Shadow Hand (31-DoF), Allegro (25-DoF), Barrett (17-DoF), Jaco (12-DoF) y Franka Panda (9-DoF).
- Guiado semantico por objeto y por parte del objeto (por ejemplo, objeto "mug", parte "handle").
- Generacion guiada por vector guidance opcional y Best-of-12 con ODE paralelo.
- Inferencia robusta a ruido de sensor en la nube de puntos (evaluado con ruido de 2 mm).
- API Python (`generate_for_pointcloud`, `load_model_and_tokenizer`) y script de evaluacion `grasp_inference.py`.
- No se documentan capacidades de tool calling, agentes, vision 2D general, audio ni modo de razonamiento extendido.

## Casos de uso

- Pick-and-place industrial con manos antropomorficas: el modelo recibe la nube de puntos del objeto y devuelve traslacion, rotacion y articulaciones para una Shadow Hand o Allegro, lo que permite integrarlo en un pipeline de manipulacion sin modelado CAD previo de cada pieza.
- Manipulacion en almacenes con robot colaborativo: para una Franka Panda (9-DoF) se puede generar el agarre de un objeto nuevo a partir de la nube de puntos del sensor de profundidad y ejecutarlo en el lazo de control, aprovechando que el modelo no necesita malla.
- Guiado semantico por parte del objeto: en tareas como servir una taza por el asa o coger una botella por el cuello, el parametro `part_name` permite condicionar el agarre a una region concreta, algo util en robots de servicio domestico.
- Despliegue en hardware de borde: con menos de 1B de parametros en el LLM y 2,5 GB de pesos, el modelo cabe en GPUs de consumo y en plataformas embebidas con GPU, lo que habilita inferencia a bordo en robots moviles.
- Evaluacion y benchmarking de politicas de agarre: el script `grasp_inference.py` y el dataset Multi-GraspSet-16M-pro permiten reproducir las metricas de JointSoft30 y funcionalidad estricta/suave para comparar metodos.
- Investigacion en VLA multi-encarnacion: un unico checkpoint para cinco manos simplifica experimentos de transferencia entre morfologias y sirve de base para fine-tuning en nuevas manos.
- Control robusto con sensores ruidosos: la evaluacion con ruido de 2 mm y la ganancia de +17,2 pp frente al baseline de 7B lo hacen adecuado para camaras de profundidad de bajo coste en entornos reales.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre Isaac Sim 6.2 (`paper_3dir`, splits limpios y descontaminados de 500 agarres):

| Modelo | Seen SOTA SR (JointSoft30) | Unseen SOTA SR (JointSoft30) | Avg SR | Unseen Noisy-2mm | Seen Func (Strict / Soft30) | Unseen Func (Strict / Soft30) |
|---|---:|---:|---:|---:|---:|---:|
| Point-BERT + Vicuna-7B | 56,2% (48,0%) | 54,0% (38,5%) | 55,1% | 37,6% | 54,8% / 68,3% | 47,9% / 58,5% |
| Multi-GraspLLM-Pro-0.8B | 58,2% (50,5%) | 59,2% (41,8%) | 58,7% | 54,8% | 55,6% / 69,0% | 47,7% / 57,7% |

La model card reporta una mejora de +3,6 pp en Avg SR, +5,2 pp en Unseen SR y +17,2 pp bajo ruido de 2 mm frente al baseline Point-BERT + Vicuna-7B. No se han publicado resultados de benchmarks de proposito general (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repo de pesos ocupa 2,6 GB en safetensors (2,5 GB segun la model card), por lo que en precision nativa se situa en torno a 3-4 GB de VRAM, y menos con cuantizacion (no documentada).
- GPU recomendadas: no disponibles en la informacion proporcionada; por tamano, el modelo es compatible con GPUs de consumo tipo RTX 4090 y con GPUs de datacenter como A100 o H100.
- Cabe en GPU de consumo: si, dado que el total de parametros es de aproximadamente 1,3B y los pesos ocupan 2,5-2,6 GB.
- Opciones de despliegue: la model card solo documenta el paquete `Multi-GraspLLM-Pro` con `transformers` y un script de inferencia (`graspllm/eval/grasp_inference.py`); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. La model card menciona "high-throughput" y Best-of-12 con ODE paralelo, pero sin cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Avg SR (benchmark de la model card) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Multi-GraspLLM-Pro-0.8B | 1.309.330.828 totales | no disponible | 58,7% | Apache-2.0 | Hugging Face y GitHub |
| Point-BERT + Vicuna-7B | 7B en el LLM (mas encoder) | no disponible | 55,1% | no disponible en la informacion | baseline del paper |
| Otros modelos de la familia Multi-GraspLLM-Pro | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica comparativa con datos en la informacion proporcionada es frente a Point-BERT + Vicuna-7B, que el modelo supera en todas las metricas principales salvo en Unseen Func Strict (47,7% frente a 47,9%, una diferencia de 0,2 pp).

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible.
- Riesgo de alucinacion: el modelo genera poses fisicas, no texto libre; el riesgo se traduce en agarres invalidos o colisiones, mitigado parcialmente por el pulido con limites articulares y la SDF de convex hull, pero no eliminado.
- Limitaciones de contexto o idioma: la longitud de contexto y los idiomas soportados no estan disponibles; el modelo esta orientado a robotica y no a generacion de texto general.
- Restricciones de licencia: Apache-2.0 permite uso comercial con atribucion y sin garantias; no se indican restricciones adicionales.
- Caveat importante: la model card aclara que Multi-GraspLLM-Pro es una actualizacion open source posterior al paper CoRL 2026 (arXiv:2412.08468) y que su arquitectura, escala de dataset y evaluacion difieren del paper original; los benchmarks reportados son internos del autor y no han sido replicados de forma independiente en la informacion disponible.
- El modelo no incluye malla del objeto en inferencia, pero depende de nubes de puntos metricas de calidad razonable; el rendimiento cae con ruido, aunque la evaluacion a 2 mm sigue siendo competitiva.
- No se documentan opciones de cuantizacion ni formatos GGUF, lo que limita el despliegue en herramientas de inferencia estandar fuera de `transformers`.

## Enlaces

- Hugging Face: https://huggingface.co/lhslhslhs/Multi-GraspLLM-Pro-0.8B
- Dataset Multi-GraspSet-16M-pro: https://huggingface.co/datasets/RoboMatrix/Multi-GraspSet-16M-pro
- Repositorio GitHub: https://github.com/a1885199500-lgtm/Multi-GraspLLM-Pro
- Pagina del proyecto: https://multi-graspllm.github.io/
- Paper arXiv: https://arxiv.org/abs/2412.08468
