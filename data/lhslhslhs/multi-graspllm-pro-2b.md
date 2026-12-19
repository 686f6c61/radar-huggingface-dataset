# lhslhslhs/Multi-GraspLLM-Pro-2B

## Resumen

Multi-GraspLLM-Pro-2B es un modelo vision-language-action (VLA) para generacion de agarres diestros semanticos en robotica, desarrollado por el usuario lhslhslhs dentro de la familia Multi-GraspLLM-Pro (0.8B / 2B / 4B / 9B). Resuelve el problema de generar poses de agarre fisicamente validas y semanticamente coherentes (por ejemplo, agarrar el asa de una taza) a partir de una nube de puntos, con un unico checkpoint que cubre cinco manos roboticas distintas (Shadow, Allegro, Barrett, Jaco y Franka Panda).

El modelo combina un codificador de nube de puntos Utonia (backbone 3D disperso PTv3 con 256 tokens de geometria), el LLM multimodal Qwen3.5-2B como backbone y una cabeza de accion DiT de flow-matching de 12 capas con cross-attention completa sobre el VLM. Su principal reclamo es la mejor generalizacion a categorias no vistas de toda la familia: 63,2% de tasa de exito SOTA en objetos no vistos, frente al 54,0% de la linea base Point-BERT + Vicuna-7B.

Es relevante ahora porque el entrenamiento se realizo de extremo a extremo sobre Multi-GraspSet-16M-pro (59.532 objetos, 16,03 millones de agarres verificados en Isaac Sim 6.2 en cinco morfologias) y porque la inferencia funciona con nube de puntos pura, sin necesidad de malla del objeto, lo que simplifica el despliegue en pipelines de robotica real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLM multimodal (Qwen3.5-2B, GatedDeltaNet + FlashAttention-2) + codificador 3D Utonia (PTv3) + cabeza DiT flow-matching de 12 capas (768d / 12h) con cross-attention completa |
| Parametros totales | 2.695.972.236 (2,70B) segun metadatos del Hub |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (unico, 5,1 GB; repo de 5,4 GB) |

## Arquitectura y entrenamiento

El modelo sigue un diseno de tres modulos entrenados de extremo a extremo: un codificador de nube de puntos Utonia basado en el backbone 3D disperso PTv3 que produce 256 tokens de geometria y que no esta congelado durante el entrenamiento; un backbone LLM multimodal Qwen3.5-2B con relleno por la izquierda, GatedDeltaNet y FlashAttention-2; y una cabeza de accion DiT de flow-matching de 12 capas con dimension 768 y 12 cabezas, con cross-attention completa sobre el VLM y difusion repetida R=4. Como supervision auxiliar se anade una prediccion autoregresiva de pose en 256 bins (esquema FM+AR256).

El entrenamiento se realizo sobre el dataset Multi-GraspSet-16M-pro: 59.532 objetos y 16,03 millones de agarres verificados en Isaac Sim 6.2, distribuidos en cinco morfologias de mano (Shadow de 31 DoF, Allegro de 25 DoF, Barrett de 17 DoF, Jaco de 12 DoF y Franka Panda de 9 DoF). En inferencia aplica una guia SOTA 100% basada en nube de puntos (sin malla del objeto): Best-of-12 con ODE paralelo, guardia de partes mediante Consensus-Medoid, SDF de casco convexo centrado en la mano y un pulido conjunto de 10 pasos con limites articulares. El autor advierte que este modelo es una actualizacion posterior al paper original arXiv:2412.08468, con arquitectura, escala de dataset y evaluacion distintas.

## Capacidades

- Generacion de poses de agarre 6D (traslacion y rotacion 3x3) y articulaciones para manos diestras a partir de nubes de puntos metricas (por ejemplo, 8192 puntos en metros).
- Condicionamiento semantico por objeto y por parte del objeto (por ejemplo, `object=mug`, `part=handle`).
- Soporte multi-embodiment con un unico checkpoint: Shadow Hand (31 DoF), Allegro Hand (25 DoF), Barrett Hand (17 DoF), Jaco Hand (12 DoF) y Franka Panda (9 DoF).
- Guia vectorial en tiempo de inferencia (`vector_guidance=True`) con Best-of-12 y ODE paralelo para mejorar la validez fisica.
- Robustez a ruido en la nube de puntos (evaluado con perturbacion Noisy-2mm).
- Generalizacion a categorias de objetos no vistas durante el entrenamiento.
- No se documentan capacidades de tool calling, agentes, vision general, audio ni modo de razonamiento extendido; el pipeline declarado es `robotics`.

## Casos de uso

- Planificacion de agarres en manipulacion robotica de laboratorio: dada una nube de puntos capturada por una camara RGB-D, el modelo devuelve traslacion, rotacion y articulaciones listas para ejecutar en la mano Shadow o Allegro, eliminando la necesidad de reconstruir malla.
- Pick-and-place industrial con objeto y parte especificados: el condicionamiento por `object_name` y `part_name` permite pedir explicitamente el asa de una taza o el cuello de una botella, util en lineas de ensamblaje donde la zona de agarre esta restringida.
- Transferencia entre morfologias: al cubrir cinco manos en un mismo checkpoint, se puede desplegar el mismo modelo en un brazo Franka Panda de 9 DoF y en una mano Allegro de 25 DoF sin reentrenar.
- Generacion de datos sinteticos de agarre: el modelo puede usarse como generador de poses candidatas en pipelines de aumento de datos o para pre-filtrar agarres antes de validarlos en simulacion fisica.
- Robotica de servicio con objetos no vistos: su mejor generalizacion a categorias no vistas (63,2% SOTA SR) lo hace adecuado para entornos domesticos donde el catalogo de objetos no esta cerrado.
- Evaluacion de robustez sensorial: con un 52,4% de exito en nubes de puntos con ruido de 2 mm, sirve para prototipar sistemas cuyo sensor RGB-D tiene precision limitada.
- Investigacion en VLA y flow-matching: la combinacion de LLM multimodal, codificador 3D disperso y cabeza DiT con cross-attention completa es una referencia reproducible para estudiar politicas de accion basadas en difusion.

## Benchmarks y rendimiento

Resultados en Isaac Sim 6.2 (`paper_3dir`, splits limpios y descontaminados de 500 agarres):

| Modelo | SR SOTA visto (conjunta) | SR SOTA no visto (conjunta) | SR medio | No visto con ruido 2 mm | Func. visto (estricta / Soft30) | Func. no visto (estricta / Soft30) |
|---|---:|---:|---:|---:|---:|---:|
| Point-BERT + Vicuna-7B | 56,2% (48,0%) | 54,0% (38,5%) | 55,1% | 37,6% | 54,8% / 68,3% | 47,9% / 58,5% |
| Multi-GraspLLM-Pro-0.8B | 58,2% (50,5%) | 59,2% (41,8%) | 58,7% | 54,8% | 55,6% / 69,0% | 47,7% / 57,7% |
| Multi-GraspLLM-Pro-2B (este modelo) | 54,6% (45,6%) | 63,2% (47,8%) | 58,9% | 52,4% | 56,4% / 67,9% | 50,6% / 58,0% |
| Multi-GraspLLM-Pro-4B | 57,2% (47,8%) | 59,6% (47,0%) | 58,4% | 46,0% | 55,5% / 66,6% | 50,8% / 58,4% |
| Multi-GraspLLM-Pro-9B | 60,0% (47,8%) | 59,6% (45,6%) | 59,8% | 51,2% | 56,6% / 70,3% | 46,6% / 57,5% |

El 2B lidera la generalizacion a categorias no vistas (63,2% SOTA SR, +9,2 puntos porcentuales sobre Point-BERT + Vicuna-7B) y la precision funcional en no visto estricta (50,6%), aunque el 9B obtiene mejor SR medio (59,8%) y el 0.8B mejor robustez a ruido (54,8%).

## Requisitos de hardware

- VRAM estimada: no disponible en la informacion proporcionada. Como referencia por tamano, 2,70B parametros en bf16 requieren en torno a 5,4 GB solo de pesos, mas overhead de activaciones y del codificador 3D; en cuantizacion de 4 bits bajaria a unos 1,5-2 GB, pero no hay cifras oficiales publicadas.
- GPU recomendadas: no disponible. El quickstart usa `device="cuda"` sin especificar modelo de GPU.
- Cabe en GPU de consumo: previsiblemente si en tarjetas con 8-12 GB en bf16 y en tarjetas de 6-8 GB con cuantizacion, pero es una estimacion, no un dato publicado.
- Opciones de despliegue: el repo oficial Multi-GraspLLM-Pro (`pip install -e .`) con `graspllm/eval/grasp_inference.py` y API Python (`generate_for_pointcloud`, `load_model_and_tokenizer`). No se documentan soportes de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. La inferencia incluye Best-of-12 con ODE paralelo y un pulido de 10 pasos, lo que anade coste computacional no cuantificado en la model card.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | SR no visto (SOTA) | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| Multi-GraspLLM-Pro-2B | 2,70B | no disponible | 63,2% | Apache-2.0 | Hugging Face (lhslhslhs) |
| Multi-GraspLLM-Pro-0.8B | no disponible | no disponible | 59,2% | Apache-2.0 | Hugging Face (lhslhslhs) |
| Multi-GraspLLM-Pro-4B | no disponible | no disponible | 59,6% | Apache-2.0 | Hugging Face (lhslhslhs) |
| Multi-GraspLLM-Pro-9B | no disponible | no disponible | 59,6% | Apache-2.0 | Hugging Face (lhslhslhs) |
| Point-BERT + Vicuna-7B | 7B (Vicuna) + codificador 3D | no disponible | 54,0% | no disponible | linea base del paper |

Frente a la linea base Point-BERT + Vicuna-7B, el 2B mejora la generalizacion a no visto en 9,2 puntos y la robustez a ruido en 14,8 puntos (52,4% frente a 37,6%), con menos parametros de LLM. Dentro de la propia familia, el 2B es el mejor en no visto y el 9B el mejor en visto y SR medio.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos; el modelo esta entrenado exclusivamente con agarres sinteticos verificados en Isaac Sim 6.2, por lo que puede presentar brecha sim-a-real no evaluada en la informacion disponible.
- Riesgo de alucinacion: no aplica en el sentido textual, pero si existe riesgo de poses de agarre fisicamente invalidas o de colision; el pipeline mitiga esto con SDF de casco convexo, guardia de partes y pulido con limites articulares.
- Limitaciones de contexto e idioma: no se especifican longitud de contexto ni idiomas soportados; el condicionamiento semantico se realiza con nombres de objeto y parte en ingles (`mug`, `handle`).
- Restricciones de licencia: Apache-2.0 permite uso comercial con atribucion y sin garantia; el dataset Multi-GraspSet-16M-pro tiene su propia licencia no detallada aqui.
- Caveats para produccion: es una actualizacion posterior al paper arXiv:2412.08468 con arquitectura y evaluacion distintas, por lo que los resultados del paper no son directamente comparables; el repo tiene 0 descargas y 0 likes en el momento de la consulta, sin senales de adopcion; no hay datos de latencia, cuantizacion ni despliegue en servidores de inferencia; el rendimiento en robotica real no esta documentado.

## Enlaces

- Hugging Face: https://huggingface.co/lhslhslhs/Multi-GraspLLM-Pro-2B
- Dataset: https://huggingface.co/datasets/RoboMatrix/Multi-GraspSet-16M-pro
- Codigo: https://github.com/a1885199500-lgtm/Multi-GraspLLM-Pro
- Pagina del proyecto: https://multi-graspllm.github.io/
- Paper: https://arxiv.org/abs/2412.08468
- Variantes de la familia: https://huggingface.co/lhslhslhs/Multi-GraspLLM-Pro-0.8B , https://huggingface.co/lhslhslhs/Multi-GraspLLM-Pro-4B , https://huggingface.co/lhslhslhs/Multi-GraspLLM-Pro-9B
