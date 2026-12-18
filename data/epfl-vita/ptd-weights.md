# epfl-vita/PTD-weights

## Resumen

PTD-weights es el repositorio de checkpoints de adaptadores LoRA publicados por el EPFL VITA Lab para su metodo Parametric Trajectory Distillation (PTD), una tecnica de destilacion de trayectorias que permite generar video en muy pocos pasos de muestreo (4 o 6) a partir de modelos de difusion de video ya entrenados. No es un modelo independiente: cada checkpoint es un conjunto de adaptadores LoRA por salto ("per-hop") que se aplica sobre un modelo base descargado aparte, ya sea MiniMax-H3, Wan2.1 T2V 14B o Wan2.1 T2V 1.3B.

El repositorio cubre cuatro recetas: dos para MiniMax-H3 (4 y 6 pasos, con decodificacion SDE) y dos para Wan2.1 T2V (14B y 1.3B, ambos a 4 pasos). El interes practico esta en la reduccion drastica del coste de inferencia: pasar de decenas de pasos de denoising a 4-6 pasos manteniendo la generacion texto-a-video, algo critico para desplegar generacion de video en produccion con latencias y costes asumibles.

El repositorio pesa 127,3 GB en total (70,1 GB si se descargan solo los checkpoints de estudiante), los pesos se distribuyen como state dicts de `torch.distributed.checkpoint` y la licencia es mixta: los adaptadores sobre MiniMax-H3 heredan la MiniMax H3 Community License Agreement y los de Wan2.1 se publican bajo Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptadores LoRA por salto sobre modelos de difusion de video (MiniMax-H3, Wan2.1 T2V) |
| Parametros totales | No disponible (depende del modelo base; los adaptadores pesan entre 2,8 GB y 39,3 GB por receta) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No aplica (modelo de generacion de video, no de texto) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (el prompt de texto depende del modelo base) |
| Licencia | Mixta: MiniMax H3 Community License Agreement (adaptadores H3) y Apache 2.0 (adaptadores Wan2.1) |
| Formato de pesos | `torch.distributed.checkpoint` state dict (adaptadores LoRA per-hop); los modelos base se descargan por separado |

## Arquitectura y entrenamiento

PTD (Parametric Trajectory Distillation) es un metodo de destilacion para modelos de difusion de video que entrena adaptadores LoRA por cada salto del proceso de muestreo, de modo que el estudiante puede aproximar la trayectoria del modelo profesor en un numero reducido de pasos. Las recetas publicadas usan muestreo SDE (`_sde`) y producen estudiantes de 4 o 6 pasos. La destilacion no modifica los pesos del modelo base: los adaptadores se cargan encima y se seleccionan por receta (`h3_4step_sde`, `h3_6step_sde`, `wan21_14b_4step_sde`, `wan21_1p3b_4step_sde`).

El entrenamiento se realizo sobre tres modelos base: MiniMax-H3 (para las recetas de 4 y 6 pasos) y Wan2.1 T2V en variantes de 14B y 1.3B (ambas a 4 pasos). No se dispone de informacion sobre el numero de tokens, la composicion del dataset de destilacion ni sobre el uso de RLHF/DPO, que en un modelo de difusion de video no aplica del mismo modo que en LLMs. La innovacion tecnica destacable es la propia formulacion de destilacion de trayectorias parametrica, que permite adaptar modelos base ya entrenados sin reentrenarlos y con un coste de almacenamiento por adaptador muy inferior al del modelo completo (2,8 GB para el adaptador de 1.3B frente a 39,3 GB para el de 14B).

## Capacidades

- Generacion de video a partir de texto (text-to-video) en 4 o 6 pasos de muestreo, segun la receta.
- Generacion de audio asociada al video, segun las etiquetas del repositorio (`audio-generation`).
- Destilacion few-step: reduce el numero de pasos de denoising respecto al modelo base, manteniendo la trayectoria aprendida del profesor.
- Compatibilidad con tres modelos base distintos (MiniMax-H3, Wan2.1 T2V 14B y Wan2.1 T2V 1.3B), lo que permite elegir el equilibrio entre calidad y coste.
- No es un modelo de lenguaje: no soporta tool calling, function calling, agentes ni razonamiento multi-paso en el sentido de un LLM.
- Capacidades multilingues: no disponibles (dependen del codificador de texto del modelo base).

## Casos de uso

- Generacion de video en produccion con baja latencia: usar la receta de 4 pasos sobre Wan2.1 1.3B (adaptador de 2,8 GB) para generar clips cortos en entornos con GPU limitada, reduciendo el coste por inferencia frente al modelo base sin destilar.
- Prototipado rapido de pipelines texto-a-video: la receta `ptd_h3_4step_sde` (11,2 GB) permite iterar sobre prompts y estilos con 4 pasos de muestreo, acelerando la experimentacion frente a un muestreo completo de MiniMax-H3.
- Generacion de video de mayor calidad con presupuesto controlado: la receta `ptd_wan21_14b_4step_sde` (39,3 GB) ofrece la calidad del modelo de 14B con solo 4 pasos, adecuada para renderizado offline de clips de mayor fidelidad.
- Investigacion en destilacion de modelos de difusion: el repositorio sirve como referencia reproducible para comparar recetas de 4 y 6 pasos (`h3_4step_sde` frente a `h3_6step_sde`) y estudiar el compromiso calidad-pasos.
- Integracion en servicios de generacion de video bajo demanda: el formato de adaptadores LoRA permite cargar y descargar recetas sobre un mismo modelo base en memoria, facilitando servir distintas configuraciones de calidad desde una misma infraestructura.
- Evaluacion comparativa de modelos base: al compartir el metodo PTD, las recetas permiten comparar MiniMax-H3, Wan2.1 14B y Wan2.1 1.3B bajo el mismo esquema de destilacion few-step.
- Generacion de video con audio: las etiquetas del repositorio incluyen `audio-generation`, por lo que las recetas sobre MiniMax-H3 pueden emplearse en escenarios que requieran video acompanado de audio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. Como referencia, los adaptadores ocupan entre 2,8 GB (Wan2.1 1.3B, 4 pasos) y 39,3 GB (Wan2.1 14B, 4 pasos), y deben sumarse a la memoria necesaria para cargar el modelo base correspondiente.
- GPU recomendadas: no disponibles en la informacion proporcionada. Por el tamano de los adaptadores y de los modelos base, las recetas sobre Wan2.1 14B y MiniMax-H3 requieren GPUs de datacenter (A100, H100) o GPUs consumer de gama alta con suficiente VRAM; la receta de 1.3B es la unica plausible en GPUs consumer de gama media.
- Cabe en GPU consumer: la receta `ptd_wan21_1p3b_4step_sde` (adaptador de 2,8 GB) es la candidata mas realista para GPUs consumer; el resto depende del modelo base y no hay datos confirmados.
- Opciones de despliegue: el repositorio proporciona instrucciones de inferencia en el repositorio `vita-epfl/PTD-inference` de GitHub, pasando el directorio del checkpoint como `--ckpt` y la receta como `--recipe`. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a modelos de difusion de video).
- Latencia y throughput estimados: no disponibles. La reduccion a 4-6 pasos de muestreo implica una aceleracion proporcional frente al muestreo completo del modelo base, pero no se publican cifras concretas.

## Comparativa con modelos similares

| Modelo | Tipo | Pasos de muestreo | Tamano del artefacto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PTD sobre MiniMax-H3 (4 pasos) | Adaptador LoRA de destilacion | 4 | 11,2 GB | MiniMax H3 Community License | Hugging Face (epfl-vita/PTD-weights) |
| PTD sobre MiniMax-H3 (6 pasos) | Adaptador LoRA de destilacion | 6 | 16,8 GB | MiniMax H3 Community License | Hugging Face (epfl-vita/PTD-weights) |
| PTD sobre Wan2.1 T2V 14B | Adaptador LoRA de destilacion | 4 | 39,3 GB | Apache 2.0 | Hugging Face (epfl-vita/PTD-weights) |
| PTD sobre Wan2.1 T2V 1.3B | Adaptador LoRA de destilacion | 4 | 2,8 GB | Apache 2.0 | Hugging Face (epfl-vita/PTD-weights) |
| Modelos base (MiniMax-H3, Wan2.1 T2V) | Modelos de difusion de video completos | No disponible | No disponible | Segun cada modelo base | Hugging Face (MiniMaxAI, Wan-AI) |

No se dispone de comparativas con otros metodos de destilacion few-step (por ejemplo, destilaciones de consistencia o adversariales) en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo autonomo: requiere descargar el modelo base correspondiente (MiniMax-H3, Wan2.1 T2V 14B o 1.3B) y cargar los adaptadores con la receta correcta; usar una receta con un checkpoint equivocado no funcionara.
- Licencia mixta: los adaptadores sobre MiniMax-H3 son "Model Derivatives" bajo la MiniMax H3 Community License Agreement, con posibles restricciones de uso comercial; los adaptadores sobre Wan2.1 son Apache 2.0. Es necesario revisar `LICENSE-MiniMax-H3.txt` y `NOTICE` antes de un uso comercial.
- El repositorio pesa 127,3 GB en total; la descarga completa de todos los estudiantes son 70,1 GB, por lo que conviene descargar solo la receta necesaria con `--include`.
- Los pesos estan en formato `torch.distributed.checkpoint`, no en safetensors ni GGUF; la conversion a otros formatos no esta documentada.
- No hay informacion sobre sesgos, riesgo de alucinacion visual, idiomas soportados ni limitaciones de contexto del codificador de texto.
- El numero de pasos reducido (4-6) puede implicar una perdida de calidad frente al muestreo completo del modelo base; no se publican metricas que cuantifiquen esa diferencia.
- El repositorio tiene 0 descargas y 4 likes en el momento de la consulta, lo que sugiere un uso muy incipiente y poca validacion comunitaria.
- La revision del modelo base MiniMax-H3 esta fijada en `42ed227ee7df40d41602854ae760620d6eb651fe`; usar otra revision puede romper la compatibilidad de los adaptadores.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/epfl-vita/PTD-weights
- Modelo base MiniMax-H3: https://huggingface.co/MiniMaxAI/MiniMax-H3
- Modelo base Wan2.1 T2V 14B: https://huggingface.co/Wan-AI/Wan2.1-T2V-14B-Diffusers
- Modelo base Wan2.1 T2V 1.3B: https://huggingface.co/Wan-AI/Wan2.1-T2V-1.3B-Diffusers
- Codigo de inferencia PTD: https://github.com/vita-epfl/PTD-inference
- Paper (arXiv): https://arxiv.org/abs/2610.11498
- Licencia MiniMax-H3: https://huggingface.co/epfl-vita/PTD-weights/blob/main/LICENSE-MiniMax-H3.txt
- Licencia Apache 2.0 (adaptadores Wan2.1): https://huggingface.co/epfl-vita/PTD-weights/blob/main/LICENSE-Apache-2.0.txt
- Aviso legal (NOTICE): https://huggingface.co/epfl-vita/PTD-weights/blob/main/NOTICE
