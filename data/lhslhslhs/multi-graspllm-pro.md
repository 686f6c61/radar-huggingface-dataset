# lhslhslhs/Multi-GraspLLM-Pro

## Resumen

Multi-GraspLLM-Pro es una familia de modelos fundacionales de agarre diestro semantico para robotica, desarrollada por el autor lhslhslhs (repositorio asociado a Robo-Matrix). El modelo combina un codificador de nubes de puntos Utonia (Point Transformer v3), un LLM Qwen3.5 como motor semantico y una cabeza de generacion de poses de 12 capas DiT con flow-matching, todo integrado en un unico checkpoint autocontenido. Genera agarres continuos (traslacion, rotacion 3x3 y angulos articulares) para cinco manos roboticas distintas a partir de una nube de puntos de 8192 puntos, sin usar malla del objeto en inferencia.

Se publica en cuatro escalas (0.8B, 2B, 4B y 9B) entrenadas de extremo a extremo sobre el dataset Multi-GraspSet-16M-pro: 59.532 objetos y 16,03 millones de agarres verificados en NVIDIA Isaac Sim 6.2 sobre cinco encarnaciones roboticas. Es relevante porque unifica en un solo modelo el agarre multi-mano y multi-encarnacion, algo que normalmente requiere modelos o cabezas especificas por mano, y porque declara robustez al ruido de sensor de 2 mm en la variante de 0.8B (54,8% de exito). Es un upgrade posterior al articulo original Multi-GraspLLM (arXiv:2412.08468), con arquitectura, escala de datos y evaluacion distintas a las del paper.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Utonia (Point Transformer v3) + Qwen3.5 (LLM) + cabeza DiT de 12 capas con flow-matching + codificadores/decodificadores de mano |
| Parametros totales | Cuatro escalas: 0.8B, 2B, 4B y 9B (tamano de checkpoint 2,5 GB, 5,1 GB, 9,6 GB y 18,0 GB respectivamente) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors; no se documentan cuantizaciones GGUF/AWQ/GPTQ) |
| Idiomas soportados | No disponible (modelo orientado a robotica, no a generacion de texto libre) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

La arquitectura es un pipeline multimodal de tres etapas: un codificador de nubes de puntos Utonia basado en Point Transformer v3 extrae geometria de la nube de puntos (8192 puntos, coordenadas en metros); un LLM Qwen3.5 en la escala elegida (0.8B, 2B, 4B o 9B) aporta la comprension semantica del objeto y de la parte a agarrar; y una cabeza DiT de 12 capas con flow-matching genera la pose de agarre continua. El checkpoint incluye ademas los cinco codificadores y decodificadores de mano y el normalizador de poses, de modo que cada subcarpeta es completamente autocontenida.

El entrenamiento se realiza de extremo a extremo sobre Multi-GraspSet-16M-pro, con 16,03 millones de agarres verificados en NVIDIA Isaac Sim 6.2 y 59.532 objetos, cubriendo cinco encarnaciones: Shadow Hand (31 DoF), Allegro Hand (25 DoF), Barrett Hand (17 DoF), Jaco Hand (12 DoF) y Franka Panda (9 DoF). No se documentan en la informacion disponible el numero de tokens de entrenamiento del LLM, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO. Como innovacion tecnica destacable, el modelo usa flow-matching en lugar de regresion directa para la generacion de poses, y en evaluacion emplea Best-of-12 Consensus-Medoid con guiado por Hand-Hull SDF, ademas de un modo de guiado vectorial (`vector_guidance`) en inferencia.

## Capacidades

- Generacion de agarres diestros continuos: traslacion, rotacion 3x3 y angulos articulares para cinco manos roboticas distintas en un unico modelo.
- Inferencia basada solo en nube de puntos: no requiere malla del objeto en tiempo de test (evaluacion 100% pure point-cloud).
- Condicionamiento semantico: acepta nombre de objeto y nombre de parte (por ejemplo, `mug` y `handle`) para guiar el agarre hacia una parte concreta.
- Guiado vectorial opcional (`vector_guidance`) y estrategia Best-of-12 Consensus-Medoid con Hand-Hull SDF.
- Multi-encarnacion: Shadow, Allegro, Barrett, Jaco y Franka Panda con un mismo checkpoint.
- Robustez declarada al ruido de sensor: la variante 0.8B alcanza 54,8% de exito con ruido de 2 mm en objetos no vistos.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, vision RGB, audio ni modo de pensamiento; el LLM actua como componente interno del pipeline de agarre, no como asistente conversacional.

## Casos de uso

- Manipulacion robotica en almacen: dado un objeto y una parte objetivo, el modelo genera una pose de agarre valida para la mano montada en el robot sin necesidad de malla CAD, lo que simplifica el pipeline de percepcion a una nube de puntos.
- Pick-and-place con manos diestras en investigacion: el soporte multi-encarnacion permite cambiar entre Shadow, Allegro, Barrett, Jaco o Franka sin reentrenar, util en laboratorios con varios robots.
- Agarre guiado por parte semantica: en tareas como agarrar el asa de una taza o el cuello de una botella, el condicionamiento por `object_name` y `part_name` dirige la pose a la region funcional correcta.
- Despliegue en borde con la variante 0.8B: su checkpoint de 2,5 GB y su mejor robustez al ruido de 2 mm (54,8%) la hacen adecuada para plataformas con GPU limitada y sensores de profundidad ruidosos.
- Generalizacion a categorias no vistas con la variante 2B: su 63,2% de exito en objetos no vistos la posiciona para escenarios donde el catalogo de objetos cambia con frecuencia.
- Evaluacion de politicas de agarre en simulacion: el modelo puede usarse como generador de candidatos de agarre dentro de Isaac Sim para validar o filtrar poses antes de ejecutarlas en hardware.
- Investigacion en modelos fundacionales encarnados: sirve como referencia reproducible con dataset publico (Multi-GraspSet-16M-pro) y codigo en GitHub para comparar arquitecturas VLA de agarre.

## Benchmarks y rendimiento

Evaluacion en Isaac Sim 6.2 (`paper_3dir`, splits limpios de 500 agarres, inferencia 100% con nube de puntos y Best-of-12 Consensus-Medoid + Hand-Hull SDF):

| Modelo | Seen SOTA SR (Joint) | Unseen SOTA SR (Joint) | Avg SR | Unseen Noisy-2mm | Seen Func (Strict / Soft30) | Unseen Func (Strict / Soft30) |
|---|---:|---:|---:|---:|---:|---:|
| Point-BERT + Vicuna-7B | 56,2% (48,0%) | 54,0% (38,5%) | 55,1% | 37,6% | 54,8% / 68,3% | 47,9% / 58,5% |
| Multi-GraspLLM-Pro / 0.8B | 58,2% (50,5%) | 59,2% (41,8%) | 58,7% | 54,8% | 55,6% / 69,0% | 47,7% / 57,7% |
| Multi-GraspLLM-Pro / 2B | 54,6% (45,6%) | 63,2% (47,8%) | 58,9% | 52,4% | 56,4% / 67,9% | 50,6% / 58,0% |
| Multi-GraspLLM-Pro / 4B | 57,2% (47,8%) | 59,6% (47,0%) | 58,4% | 46,0% | 55,5% / 66,6% | 50,8% / 58,4% |
| Multi-GraspLLM-Pro / 9B | 60,0% (47,8%) | 59,6% (45,6%) | 59,8% | 51,2% | 56,6% / 70,3% | 46,6% / 57,5% |

No se han publicado en la informacion disponible resultados de benchmarks estandar de LLM (MMLU, HumanEval, GSM8K) para este modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Como referencia, los checkpoints ocupan 2,5 GB (0.8B), 5,1 GB (2B), 9,6 GB (4B) y 18,0 GB (9B) en safetensors, por lo que la VRAM necesaria sera al menos ese tamano mas el overhead de activaciones y del codificador de nubes de puntos.
- GPU recomendadas: no se especifican en la model card. Por tamano, las variantes 0.8B y 2B son candidatas a GPU de consumo (por ejemplo, RTX 4090 de 24 GB), mientras que 4B y 9B encajan mas comodamente en A100/H100 o GPUs de 24-48 GB segun precision.
- Cabe en consumer GPU: probablemente 0.8B y 2B en RTX 4090 o similares; no confirmado en la informacion disponible.
- Opciones de despliegue: el modelo se distribuye via `transformers` y el repositorio de codigo GitHub `Robo-Matrix/Multi-GraspLLM-Pro` con scripts de inferencia (`graspllm/eval/grasp_inference.py`) y API Python (`load_model_and_tokenizer`, `generate_for_pointcloud`). No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento de agarre | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Point-BERT + Vicuna-7B | ~7B (LLM) | No disponible | Avg SR 55,1%; Unseen 54,0% (38,5% Joint) | No disponible | Baseline citado en la model card |
| Multi-GraspLLM-Pro / 0.8B | 0.8B | No disponible | Avg SR 58,7%; Unseen Noisy-2mm 54,8% | Apache 2.0 | Hugging Face + GitHub |
| Multi-GraspLLM-Pro / 2B | 2B | No disponible | Avg SR 58,9%; Unseen 63,2% (47,8% Joint) | Apache 2.0 | Hugging Face + GitHub |
| Multi-GraspLLM-Pro / 9B | 9B | No disponible | Avg SR 59,8%; Seen 60,0% | Apache 2.0 | Hugging Face + GitHub |

El unico baseline comparable presente en la informacion es Point-BERT + Vicuna-7B. No se dispone de datos de otros modelos de agarre (por ejemplo, familias tipo GraspNet o Diffusion Policy) en la informacion proporcionada.

## Limitaciones y advertencias

- Es un modelo de robotica especializado, no un LLM conversacional: no debe esperarse generacion de texto, razonamiento general ni soporte multilingue.
- No se documentan sesgos conocidos ni evaluacion de sesgos; el dataset proviene de simulacion (Isaac Sim 6.2), por lo que puede existir una brecha de dominio simulacion-a-realidad no cuantificada.
- Riesgo de alucinacion en el sentido de poses de agarre fisicamente invalidas fuera de la distribucion de entrenamiento; la model card aplica filtrado Best-of-12 con Hand-Hull SDF, pero no se reportan tasas de fallo en hardware real.
- Longitud de contexto e idiomas no disponibles: no se puede planificar su uso en tareas de lenguaje largo.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se debe conservar el aviso de licencia y el reconocimiento; el dataset asociado puede tener condiciones propias no detalladas aqui.
- Caveat importante: la model card advierte explicitamente de que Multi-GraspLLM-Pro es un upgrade posterior al articulo arXiv:2412.08468, con arquitectura, escala de datos y evaluacion distintas; no se deben atribuir los resultados del paper a estos checkpoints.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y la fecha de creacion indicada es 2026-12-19; conviene verificar la procedencia y reproducibilidad antes de usarlo en produccion.
- No se documentan cuantizaciones ni formatos ligeros (GGUF), lo que limita el despliegue en entornos sin `transformers`/PyTorch.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/lhslhslhs/Multi-GraspLLM-Pro
- Codigo en GitHub: https://github.com/Robo-Matrix/Multi-GraspLLM-Pro
- Dataset Multi-GraspSet-16M-pro: https://huggingface.co/datasets/RoboMatrix/Multi-GraspSet-16M-pro
- Pagina del proyecto: https://multi-graspllm.github.io/
- Articulo arXiv (Multi-GraspLLM original): https://arxiv.org/abs/2412.08468
