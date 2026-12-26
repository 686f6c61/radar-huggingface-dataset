# Hooshaai/llava-qwen-0.5b-cluster-attention-scienceqa

## Resumen

llava-qwen-0.5b-cluster-attention-scienceqa es un checkpoint multimodal de tipo vision-language derivado de llava-hf/llava-interleave-qwen-0.5b-hf, publicado por el autor Hooshaai dentro del proyecto NeuralOps (Attention Surgery Zoo). El modelo sustituye el mecanismo de atencion cuadratica estandar en 18 de las 24 capas del decodificador Qwen2 por un operador disperso denominado ClusterAttention (familia sparse), manteniendo congelados el torre de vision SigLIP, el proyector MLP de dos capas y seis capas ancla con atencion cuadratica.

El objetivo del checkpoint es demostrar una cirugia de atencion con destilacion de conocimiento offline sobre el conjunto ScienceQA (subconjunto STEM con imagenes, split de validacion), reduciendo el artefacto de pesos a 147,61 MB frente a los 1,66 GB del modelo base FP16, es decir, un 91,3 % menos de peso en disco. El modelo se distribuye bajo licencia MIT, con libreria neuralops, y esta pensado para tareas de image-text-to-text en ingles.

Con solo 32 descargas y sin likes en el momento de la consulta, se trata de un artefacto de investigacion experimental mas que de un modelo listo para produccion. Su interes radica en documentar el impacto de operadores de atencion dispersos en un VLM pequeno (0,5B) y el coste de rendimiento asociado: 57,5 % de accuracy frente al 63,75 % del profesor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLM LLaVA-Interleave: torre de vision SigLIP congelada (27 capas) + proyector MLP de 2 capas + decodificador Qwen2 de 24 capas (D=1024, H=16, head_dim=64) con atencion ClusterAttention dispersa en 18/24 capas |
| Parametros totales | 0,5B (modelo base); el artefacto serializado de pesos ocupa 147,61 MB en FP16 |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (ingles) |
| Licencia | MIT |
| Formato de pesos | safetensors (FP16) con manifiesto quirurgico JSON; artefacto modular delta |

## Arquitectura y entrenamiento

El modelo parte de llava-interleave-qwen-0.5b-hf, compuesto por una torre de vision SigLIP de 27 capas, un proyector multimodal MLP de dos capas y un decodificador Qwen2 de 24 capas con dimension oculta 1024, 16 cabezas y head_dim 64. Sobre esa base se aplica una "cirugia de atencion": se reemplaza la self-attention cuadratica en 18 de las 24 capas por el operador disperso ClusterAttention (ClusterFormer: modulo de atencion por clustering de tokens), bajo un esquema hibrido_3_1. Se mantienen intactas seis capas ancla cuadraticas en los indices [3, 7, 11, 15, 19, 23], junto con los MLP, embeddings, el proyector y toda la torre de vision congelada. Tambien se entrenan los layernorms del decodificador.

El entrenamiento se realizo mediante destilacion de conocimiento offline con la arquitectura de cache de representaciones de NeuralOps, ejecutada en una NVIDIA GeForce RTX 3090 de 24 GB con 0 MB de VRAM de profesor en GPU. Se realizaron 231 pasos de optimizacion (89 en la etapa 1 y 142 en la etapa 2) en 120,1 segundos, con un pico de VRAM de 17.650 MB. El proceso de destilacion eleva la accuracy en ScienceQA del 32,50 % (cero-shot previo) al 57,50 % tras KD, con una perplejidad que pasa de 5,12 a 2,47, acercandose al profesor (63,75 % de accuracy y 2,45 de PPL). No se especifica el numero de tokens de entrenamiento ni la composicion completa del dataset mas alla de derek-thomas/ScienceQA.

## Capacidades

- Generacion de texto e image-text-to-text orientado a preguntas visuales sobre contenido cientifico y STEM.
- Razonamiento visual sobre diagramas y figuras de ScienceQA.
- Respuesta conversacional con plantilla de chat propia (chat_template.json incluido).
- Procesamiento de imagenes mediante el preprocesador configurado para el VLM.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: solo ingles.
- Capacidades especiales: atencion dispersa ClusterAttention como innovacion tecnica; modo thinking: no disponible.

## Casos de uso

- Evaluacion academica de cirugia de atencion: usar el checkpoint para medir la degradacion (57,5 % frente a 63,75 %) al sustituir la atencion cuadratica por ClusterAttention en un VLM de 0,5B y comparar con otros operadores del mismo zoo.
- Prototipado de tutoria STEM en ingles: generar respuestas de preguntas tipo test con imagenes del conjunto ScienceQA para comprobar el comportamiento del modelo antes de escalar a variantes mayores.
- Investigacion de destilacion de conocimiento offline: reproducir el pipeline NeuralOps con cache de representaciones y 0 MB de VRAM de profesor, usando este checkpoint como referencia de resultado post-KD.
- Despliegue en entornos con memoria limitada: el artefacto de 147,61 MB en FP16 permite alojar el VLM en GPU de gama media o incluso en CPU para inferencia puntual, algo inviable con el base de 1,66 GB en el mismo espacio.
- Bancos de pruebas de pipelines vision-language: validar la integracion de la libreria neuralops y el formato de manifiesto quirurgico (surgical_manifest.json) en un sistema de despliegue propio.
- Estudio de robustez con contexto limitado: usar como baseline negativo de comparacion frente al modelo base sin cirugia para cuantificar el impacto de la poda de atencion en la precision visual.
- Demo educativa de atencion dispersa: ilustrar en docencia o charlas como un modulo de clustering de tokens puede sustituir capas cuadraticas completas manteniendo seis capas ancla.

## Benchmarks y rendimiento

Resultados declarados por el autor (model-index, no verificados) en ScienceQA (Image-Bearing STEM Subset, split de validacion):

| Metrica | Profesor (baseline) | Cero-shot previo a KD | Final tras KD | Delta |
|---|---:|---:|---:|---:|
| Accuracy (%) | 63,75 | 32,50 | 57,50 | +25,00 |
| Perplejidad (PPL) | 2,45 | 5,12 | 2,47 | -2,65 |

Telemetria de entrenamiento: 231 pasos (89 + 142), 120,1 s, pico de 17.650 MB de VRAM en RTX 3090, fecha UTC 2026-11-11. No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el artefacto serializado ocupa 147,61 MB (delta FP16); la memoria real de inferencia depende de cargar el modelo base completo mas el delta y de la resolucion de imagen, no disponible como cifra oficial.
- GPU recomendadas: NVIDIA GeForce RTX 3090 (la usada en entrenamiento con 17.650 MB de pico), y por tamano del modelo cabe en GPUs de consumo tipo RTX 3060, RTX 4060, RTX 4070 o RTX 4090 con holgura.
- Cabe en GPU consumer: si, el modelo tiene 0,5B de parametros y el artefacto delta es de 147,61 MB.
- Opciones de despliegue: la model card documenta carga via neuralops.hub.load_surgeried_model; no se especifica soporte de vLLM, llama.cpp, Ollama o TGI. Al ser safetensors + Qwen2 + SigLIP, cualquier runtime compatible con transformers/LLaVA requeriria reconstruir el modelo con el operador ClusterAttention antes de cargar.
- Latencia y throughput estimados: no disponible. Solo se conoce la duracion de entrenamiento (120,1 s para 231 pasos en RTX 3090).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| llava-qwen-0.5b-cluster-attention-scienceqa | 0,5B (delta 147,61 MB) | no disponible | ScienceQA val: 57,5 % acc / 2,47 PPL (autor) | MIT | Hugging Face (32 descargas) |
| llava-hf/llava-interleave-qwen-0.5b-hf (profesor) | 0,5B (1,66 GB FP16) | no disponible | ScienceQA val: 63,75 % acc / 2,45 PPL | MIT | Hugging Face, oficial |
| Otros operadores del Attention Surgery Zoo (NeuralOps) | 0,5B | no disponible | no disponible | MIT | no disponible |

El delta de 6,25 puntos de accuracy frente al profesor es el coste principal de la cirugia; la perplejidad final es practicamente identica (2,47 frente a 2,45). No se han publicado comparativas con otros VLM de tamano similar en la informacion disponible.

## Limitaciones y advertencias

- Sesgos conocidos: no hay documentacion sobre sesgos del modelo; el entrenamiento se limita a ScienceQA, por lo que puede heredar sesgos del dataset y de su modelo base.
- Riesgo de alucinacion: elevado fuera del dominio ScienceQA; la atencion dispersa reduce la precision visual (32,50 % en cero-shot frente al 63,75 % del profesor).
- Limitaciones de contexto o idioma: solo ingles; no se especifica la longitud de contexto; el uso esta orientado a preguntas con imagen del dominio STEM y no se documenta su comportamiento en texto libre.
- Restricciones de licencia: MIT, permite uso comercial, pero el repositorio no ofrece garantias ni soporte y procede de un proyecto personal (tahamajs/NeuralOps); verificar la cadena de licencias de llava-interleave-qwen-0.5b-hf y SigLIP.
- Caveats para produccion: los benchmarks son declarados por el autor y aparecen como no verificados; requiere la libreria neuralops y reconstruir el modelo con ClusterAttention; el repo pesa 0,6 GB pero el artefacto de pesos es un delta sobre el modelo base; hay que comprobar que la cirugia de atencion se aplique correctamente al cargar; sin soporte de cuantizacion documentado; actividad minima en la comunidad (32 descargas, 0 likes).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Hooshaai/llava-qwen-0.5b-cluster-attention-scienceqa
- Modelo base: https://huggingface.co/llava-hf/llava-interleave-qwen-0.5b-hf
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Implementacion de ClusterAttention: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/layers/sparse/cluster_attention.py
- Licencia MIT: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Dataset ScienceQA: https://huggingface.co/datasets/derek-thomas/ScienceQA
