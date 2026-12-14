# aaroncaozj/ShowPro-VLMs

## Resumen

Show-Harness VLMs es una familia de adaptadores LoRA, publicada por aaroncaozj (showlab), que convierten modelos de vision-lenguaje (VLM) en controladores de robots. La entrada son dos vistas de camara y la salida es un unico token de accion semantica; cada unidad de accion equivale a una traslacion de 2 cm en cualquier plataforma, lo que permite mezclar datos reales y simulados sin reescalado. El repositorio agrupa seis adaptadores: cinco entrenados con corpus de robot real sobre distintas bases (Qwen3.5-0.8B, 2B, 4B, 9B y gemma-4-E4B-it) y uno de simulacion sobre Qwen3.5-2B que cubre dos simuladores (RoboLab y ManiSkill).

El interes tecnico esta en que los cinco adaptadores reales comparten datos y hiperparametros y solo difieren en el backbone, por lo que constituyen una comparacion limpia de escala de modelo bajo un mismo recipe. Ademas, el vocabulario de salida se reduce a nueve tokens, de modo que todos los backbones, incluido el de 0,8B, caben en el conjunto de entrenamiento; la comparacion relevante es la tasa de exito en bucle cerrado, no las curvas de entrenamiento.

El proyecto se distribuye como adaptadores PEFT (formato safetensors, 1,3 GB de repositorio) bajo licencia Apache-2.0, salvo el adaptador derivado de Gemma, sujeto a los terminos de uso de Gemma. El paper asociado es arXiv:2609.10522 ("Show-harness: Just a vlm agent can play robots").

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptadores LoRA (PEFT) sobre VLMs transformer con vision tower congelado |
| Parametros totales | No disponible (depende del backbone: 0,8B, 2B, 4B, 9B o gemma-4-E4B) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (entrenamiento en bf16; no se documentan cuantizaciones) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 (adaptadores Qwen3.5); Gemma Terms of Use para `gemma4_e4b` |
| Formato de pesos | safetensors (adaptadores LoRA, libreria peft) |

Detalle de adaptadores:

| Carpeta | Modelo base | Corpus | Epocas | Tamano | Licencia |
|---|---|---|---|---|---|
| qwen3_5_0_8b | Qwen3.5-0.8B | real | 40 | 87 MB | apache-2.0 |
| qwen3_5_2b | Qwen3.5-2B | real | 40 | 135 MB | apache-2.0 |
| qwen3_5_4b | Qwen3.5-4B | real | 40 | 260 MB | apache-2.0 |
| qwen3_5_9b | Qwen3.5-9B | real | 40 | 346 MB | apache-2.0 |
| gemma4_e4b | gemma-4-E4B-it | real | 40 | 311 MB | gemma |
| qwen3_5_2b_sim | Qwen3.5-2B | sim | 30 | 135 MB | apache-2.0 |

## Arquitectura y entrenamiento

Cada adaptador es un LoRA de rango 64 y alpha 128, dropout 0,05, aplicado a todos los modulos objetivo, con el vision tower del modelo base congelado. El entrenamiento usa learning rate 1e-4 con scheduler coseno y warmup ratio 0,1, precision bf16, DeepSpeed ZeRO-2 y batch efectivo de 32, mediante LLaMA-Factory. El corpus real consta de 7.933 muestras (5.070 de Franka y 2.863 de AgileX) durante 40 epocas, es decir, 9.920 pasos; el corpus de simulacion consta de 13.753 muestras (7.813 de RoboLab y 5.940 de ManiSkill) durante 30 epocas, 12.900 pasos.

La innovacion principal es la interfaz: el modelo recibe dos vistas de camara y emite un unico token de accion semantica de un vocabulario de nueve tokens, con una unidad fija de 2 cm de traslacion por unidad en todas las plataformas. Esto unifica la representacion entre robot real y simulador y permite que un solo adaptador de simulacion sirva para dos simuladores distintos. No se documentan tecnicas de decodificacion especulativa ni atencion lineal; el entrenamiento no menciona RLHF ni DPO.

## Capacidades

- Control de robot por imitacion: mapea dos vistas de camara a un token de accion semantica de un vocabulario de nueve tokens.
- Transferencia sim-a-real: la unidad de accion fija de 2 cm permite mezclar demostraciones reales y simuladas sin reescalado.
- Politica unica multi-simulador: el adaptador `qwen3_5_2b_sim` cubre RoboLab y ManiSkill con un solo conjunto de pesos.
- Comparacion de escala de backbone: cinco adaptadores reales con datos e hiperparametros identicos sobre bases de 0,8B a 9B.
- Integracion con vLLM: el despliegue y el bucle cerrado se gestionan desde el repositorio Show-Harness, que incluye el lanzamiento de vLLM, el ensamblado de prompt y el mapeo de token a movimiento.
- Soporte de multiples plataformas roboticas: Franka, AgileX, RoboLab y ManiSkill.
- No se documentan capacidades de tool calling, agentes multi-paso, vision general, audio ni modo thinking mas alla del uso como controlador.

## Casos de uso

- Manipulacion robotica en laboratorio con Franka: el adaptador `qwen3_5_2b` o `qwen3_5_9b` se sirve con vLLM y el repositorio Show-Harness traduce cada token de accion a una traslacion de 2 cm, adecuado para tareas de pick-and-place en 17 tareas reales.
- Despliegue en plataforma AgileX: usando el mismo adaptador real, con el caveat de intercambiar `MV_FWD` y `MV_BACK` porque la camara de AgileX es en primera persona y la convencion de direcciones se define desde la vista exocentrica cenital de Franka.
- Entrenamiento y validacion en simulacion antes de pasar a hardware: el adaptador `qwen3_5_2b_sim` permite evaluar politicas en RoboLab y ManiSkill con un unico checkpoint, reduciendo el coste de iteracion frente a entrenar un modelo por simulador.
- Investigacion sobre escalado de VLMs como controladores: los cinco adaptadores reales comparten recipe y datos, por lo que sirven para medir como varia la tasa de exito en bucle cerrado entre 0,8B y 9B con un presupuesto de computo controlado.
- Experimentos de sim-a-real con datos mixtos: la unidad de accion de 2 cm homogenea permite combinar episodios de las dos fuentes en un mismo entrenamiento sin recalibrar las etiquetas.
- Prototipado de bajo coste en GPU de consumo: el adaptador de 0,8B (87 MB) sobre Qwen3.5-0.8B es el punto de entrada mas ligero para validar el pipeline de prompt v3 y el mapeo de tokens antes de escalar a backbones mayores.
- Reproduccion de resultados del paper: el codigo, el dataset (164 episodios reales en 17 tareas y 230 simulados) y los adaptadores estan publicados, lo que permite replicar la evaluacion en bucle cerrado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; depende del backbone. Los adaptadores LoRA ocupan entre 87 MB y 346 MB, pero requieren cargar el modelo base completo (Qwen3.5-0.8B a 9B o gemma-4-E4B-it).
- GPU recomendadas: no documentadas. El despliegue oficial usa vLLM, lo que en la practica implica GPUs con suficiente memoria para el backbone elegido.
- GPU de consumo: el adaptador de 0,8B sobre Qwen3.5-0.8B es el candidato mas viable para GPUs de consumo; no se confirma compatibilidad con modelos concretos.
- Opciones de despliegue: vLLM a traves de `scripts/serve_vlm.sh` del repositorio Show-Harness, con la variable `LORA` indicando el adaptador y `--version v3` para el prompt unificado. No se documentan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Show-Harness VLMs (esta ficha) | LoRA sobre 0,8B-9B y gemma-4-E4B | No disponible | VLM como controlador robotico, token de accion unico | Apache-2.0 / Gemma Terms | Hugging Face, codigo y dataset publicos |
| Alternativas de VLA (p. ej. familias tipo RT-2, OpenVLA) | No disponible en la informacion proporcionada | No disponible | Vision-lenguaje-accion | No disponible | No disponible |

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la informacion proporcionada, por lo que no es posible establecer una comparacion cuantitativa.

## Limitaciones y advertencias

- Plantilla de chat: cada carpeta incluye un `chat_template.jinja` que reproduce exactamente lo visto en entrenamiento, no el del modelo base. La plantilla oficial de Qwen3.5 emite un bloque think vacio tras el turno del asistente incluso con `enable_thinking=false`, mientras que la de entrenamiento no emite nada; servir la plantilla incorrecta produce respuestas fuera de distribucion sin fallo visible.
- Convencion de direcciones: todas las direcciones siguen la vista exocentrica cenital de Franka. En AgileX, que observa en primera persona, es obligatorio intercambiar `MV_FWD` y `MV_BACK`; Franka y simulacion no requieren conversion.
- Version de prompt: todos los adaptadores se entrenaron con el prompt unificado v3 y deben servirse con `--version v3`; otra version degrada el comportamiento sin error explicito.
- Vocabulario de salida muy reducido (nueve tokens): el modelo no es un VLM de proposito general, solo emite acciones de un conjunto cerrado.
- Licencia: el adaptador `gemma4_e4b` deriva de google/gemma-4-E4B-it y se rige por los Gemma Terms of Use, no por Apache-2.0; la etiqueta de licencia a nivel de repositorio no puede expresar ambas.
- Sesgos, alucinacion y cobertura idiomatica: no documentados en la informacion disponible.
- Dependencia de infraestructura externa: el despliegue y el mapeo token-movimiento viven en el repositorio Show-Harness, no en el repositorio de adaptadores.
- Datos de entrenamiento limitados: 164 episodios reales en 17 tareas y 230 simulados, lo que restringe la generalizacion a tareas y plataformas no vistas.

## Enlaces

- Hugging Face: https://huggingface.co/aaroncaozj/ShowPro-VLMs
- Paper: https://arxiv.org/abs/2609.10522
- Codigo: https://github.com/showlab/Show-Harness
- Dataset: https://huggingface.co/datasets/showlab/Show-Harness-Data
- Pagina del proyecto: https://showlab.github.io/Show-Harness/
- Modelo base Qwen3.5-0.8B: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Modelo base Qwen3.5-2B: https://huggingface.co/Qwen/Qwen3.5-2B
- Modelo base Qwen3.5-4B: https://huggingface.co/Qwen/Qwen3.5-4B
- Modelo base Qwen3.5-9B: https://huggingface.co/Qwen/Qwen3.5-9B
- Modelo base gemma-4-E4B-it: https://huggingface.co/google/gemma-4-E4B-it
- Terminos de uso de Gemma: https://ai.google.dev/gemma/terms
- LLaMA-Factory: https://github.com/hiyouga/LLaMA-Factory
