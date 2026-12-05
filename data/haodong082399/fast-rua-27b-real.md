# Haodong082399/Fast-RUA-27B-Real

## Resumen

Fast-RUA-27B-Real es un checkpoint de Qwen3.8-27B afinado para su despliegue en robot real, derivado del trabajo Fast-RUA: Post-Training a a Real-Time Robot-Use Agent. Lo desarrolla el autor Haodong082399 y se distribuye con licencia Apache 2.0. El modelo resuelve el problema de convertir un modelo de lenguaje multimodal de proposito general en un agente que opera un manipulador Franka Research 3 (FR3) en tareas de manipulacion de horizonte largo, partiendo de observaciones de camara reales.

La diferencia clave frente a los checkpoints de simulacion (Fast-RUA-27B-SFT y Fast-RUA-27B-RL) es que esta version amplia la etapa de SFT con entornos de simulacion personalizados que reproducen los puntos de vista de camara, la cinematica y las tareas fisicas del FR3. El objetivo es reducir la brecha sim-a-real antes del despliegue. Se sirve con vLLM en configuracion de tensor parallelism 2 y admite decodificacion especulativa DFlash2 opcional con latencia inferior a un segundo.

El modelo es relevante porque aborda el cuello de botella de latencia en agentes roboticos basados en LLM: un robot-use agent necesita responder en tiempo real para controlar el manipulador, y Fast-RUA propone tecnicas de post-entrenamiento y decodificacion para lograrlo. La ficha se basa exclusivamente en la informacion publicada en Hugging Face y en los enlaces referenciados; los datos no presentes se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), basado en Qwen3.8-27B |
| Parametros totales | 27B (heredados del modelo base) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato estandar de transformers; no se especifica en la model card) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.8-27B, un transformer multimodal de 27.000 millones de parametros con pipeline image-text-to-text. Sobre esa base se aplica un post-entrenamiento en dos fases descrito en el paper Fast-RUA: primero SFT y despues RL (los checkpoints de simulacion se denominan Fast-RUA-27B-SFT y Fast-RUA-27B-RL). El checkpoint Real extiende la fase de SFT con entornos de simulacion adicionales construidos a medida para replicar los puntos de vista de camara, la cinematica y las tareas de manipulacion de horizonte largo del Franka Research 3, con el fin de alinear el dominio de entrenamiento con el despliegue fisico.

La innovacion tecnica destacada es la orientacion a tiempo real: el modelo se sirve con vLLM en TP=2 y admite decodificacion especulativa DFlash2 opcional con latencia inferior a un segundo, requisito critico para el control de un manipulador. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO en esta variante concreta.

## Capacidades

- Razonamiento multimodal image-text-to-text: procesa observaciones de camara junto con instrucciones en lenguaje natural.
- Control de robot manipulador: genera acciones para un Franka Research 3 en tareas de manipulacion fisica.
- Ejecucion de tareas de horizonte largo: el checkpoint se entreno especificamente para tareas prolongadas en robot real.
- Agente robotico multi-paso (robot-use agent): planifica y ejecuta secuencias de acciones orientadas a un objetivo.
- Despliegue en tiempo real: soporte de decodificacion especulativa DFlash2 con latencia inferior a un segundo.
- Servido compatible con vLLM y endpoints compatibles (tag endpoints_compatible).
- Capacidades multilingues: no disponible.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Modo thinking, vision o audio adicional: no disponible.

## Casos de uso

- Manipulacion robotica en laboratorio: el modelo recibe imagenes de las camaras del FR3 e instrucciones en lenguaje natural y genera las acciones de control para tareas de pick-and-place, apilado o ensamblaje, aprovechando el entrenamiento especifico en los puntos de vista y la cinematica del FR3.
- Investigacion en embodied AI: sirve como referencia reproducible para comparar agentes roboticos basados en LLM frente a los checkpoints de simulacion SFT y RL del mismo proyecto.
- Tareas de horizonte largo en robot real: al haberse entrenado con entornos que replican tareas prolongadas del FR3, es adecuado para secuencias de manipulacion que requieren decenas de pasos y mantener el estado a lo largo de la ejecucion.
- Prototipado de pipelines de robot-use agent: el despliegue con vLLM en TP=2 y la decodificacion especulativa DFlash2 permiten montar un bucle cerrado de percepcion-accion con latencia inferior a un segundo, adecuado para pruebas de concepto en laboratorio.
- Evaluacion sim-a-real: al estar afinado sobre entornos de simulacion adaptados al hardware fisico, permite medir la brecha de rendimiento entre simulacion y robot real en un mismo modelo base.
- Reproduccion de resultados academicos: los enlaces al paper, la pagina del proyecto y el repositorio de codigo permiten replicar el entrenamiento y el despliegue del checkpoint en un entorno controlado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Con 27B parametros, en BF16 se necesitan aproximadamente 54 GB de pesos, mas overhead de KV cache; el autor indica servir con tensor parallelism 2, lo que sugiere dos GPUs.
- GPU recomendadas: el script de servido usa CUDA_VISIBLE_DEVICES=0,1 con TP=2; no se especifican modelos concretos de GPU.
- Ajuste en GPU de consumo: no disponible; un modelo de 27B en BF16 no cabe en una unica GPU de consumo de 24 GB sin cuantizacion, y no se documentan opciones de cuantizacion.
- Opciones de despliegue: vLLM (script serving/serve_vllm.sh), con decodificacion especulativa DFlash2 opcional. No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: se indica latencia inferior a un segundo con DFlash2; no se publican cifras de throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Fast-RUA-27B-Real | 27B | no disponible | Robot-use agent para FR3 real | Apache 2.0 | Hugging Face |
| Fast-RUA-27B-SFT | 27B | no disponible | Robot-use agent, benchmark de simulacion | Apache 2.0 (heredada) | Hugging Face |
| Fast-RUA-27B-RL | 27B | no disponible | Robot-use agent, benchmark de simulacion con RL | Apache 2.0 (heredada) | Hugging Face |
| Qwen3.8-27B (base) | 27B | no disponible | LLM multimodal generalista | no disponible | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Especializacion estrecha: el modelo esta afinado para el Franka Research 3 y sus puntos de vista de camara; su rendimiento fuera de ese hardware o configuracion de sensores no esta documentado.
- Riesgo de alucinacion: como LLM multimodal, puede generar acciones o descripciones inconsistentes con la escena; en robotica esto implica riesgo fisico y requiere capas de seguridad externas.
- Sesgos: no se documentan sesgos conocidos en la model card.
- Idiomas: no se especifican los idiomas soportados; no se garantiza un rendimiento multilingue.
- Contexto: no se publica la longitud de contexto, lo que dificulta planificar tareas de horizonte muy largo.
- Licencia: Apache 2.0 permite uso comercial, pero el modelo base Qwen3.8-27B puede tener condiciones adicionales que conviene verificar antes de un despliegue en produccion.
- Madurez: el repositorio registra 0 descargas y 0 likes en el momento de la consulta, y la model card es minima; se recomienda validar el checkpoint de forma independiente antes de usarlo en un robot real.
- Despliegue: requiere al menos dos GPUs para TP=2 segun el script de servido; no se documentan alternativas de cuantizacion para hardware mas limitado.

## Enlaces

- Hugging Face: https://huggingface.co/Haodong082399/Fast-RUA-27B-Real
- Paper: https://arxiv.org/abs/2612.06021
- Pagina del proyecto: https://roboterax.github.io/Fast-RUA/
- Codigo: https://github.com/roboterax/Fast-RUA
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
