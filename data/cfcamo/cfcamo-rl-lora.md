# cfcamo/cfcamo-rl-lora

## Resumen

CFCamo-4B (RL-LoRA) es un adaptador LoRA entrenado mediante aprendizaje por refuerzo sobre el modelo base cfcamo/cfcamo-sft-4b, que a su vez parte de Qwen3-VL-4B-Instruct. Lo desarrolla el autor cfcamo (Suhang Li, Osamu Yoshie y Yuya Ieiri, segun la cita del paper) y esta orientado a la deteccion de objetos camuflados (camouflaged object detection, COD), una tarea de vision por computador en la que el modelo debe localizar objetos que se confunden visualmente con el fondo.

El modelo resuelve el problema de decidir entre detectar o abstenerse (detect-or-abstain) en escenarios con objetos camuflados, mediante un esquema de refuerzo denominado Counterfactual Sequence Policy Optimization (CSPO) con una recompensa Counterfactual Paired Reward (CPR). El checkpoint publicado corresponde al paso 252 (epsilon=0.5) sobre un conjunto de RL de 4040 pares, y se presenta como la alternativa de un solo GPU grande frente a la version completa cfcamo/cfcamo-rl-full.

Es relevante porque aplica RL sobre un modelo vision-language de 4B parametros con un adaptador LoRA de r=64, lo que reduce los requisitos de hardware para reproducir los resultados del paper frente a un ajuste completo. La arquitectura subyacente es un transformer vision-language (Qwen3-VL) con capacidades de image-text-to-text.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer vision-language (Qwen3-VL-4B-Instruct como base) con adaptador LoRA |
| Parametros totales | 4B (modelo base); el adaptador LoRA es un subconjunto adicional (r=64) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA (r=64) aplicado sobre cfcamo/cfcamo-sft-4b, un modelo vision-language construido a partir de Qwen3-VL-4B-Instruct mediante un cold-start de SFT. Sobre esa base se aplica aprendizaje por refuerzo con Counterfactual Sequence Policy Optimization (CSPO) y una recompensa Counterfactual Paired Reward (CPR) con eta=1.0. El entrenamiento se realizo en un unico GPU de gran capacidad, lo que constituye la principal ventaja practica frente a la variante de ajuste completo.

El checkpoint publicado corresponde al paso 252, con epsilon=0.5, sobre un conjunto de RL de 4040 pares. La innovacion tecnica central es el esquema de recompensa contrafactual emparejado, disenado para la tarea de detect-or-abstain: el modelo aprende a decidir cuando emitir una deteccion y cuando abstenerse en presencia de objetos camuflados. No se dispone de informacion sobre el numero de tokens de entrenamiento ni sobre la composicion detallada del dataset mas alla del conjunto CF-COD.

## Capacidades

- Deteccion de objetos camuflados (COD) en imagenes, con comportamiento de detect-or-abstain.
- Razonamiento vision-language sobre pares imagen-texto (pipeline image-text-to-text).
- Decision de abstrucion: el modelo puede optar por no emitir deteccion cuando la evidencia es insuficiente.
- Procesamiento de imagenes con objetos que se confunden con el fondo.
- Capacidades heredadas del modelo base Qwen3-VL-4B-Instruct (no detalladas en la informacion disponible).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun la model card.
- Modo thinking, vision o audio especial: no disponible en la informacion proporcionada.

## Casos de uso

- Deteccion de fauna camuflada en imagenes de vida salvaje: el modelo puede localizar animales que se mimetizan con el entorno, aprovechando el entrenamiento especifico en objetos camuflados y la capacidad de abstenerse cuando no hay evidencia suficiente.
- Inspeccion industrial de defectos ocultos: en control de calidad, el modelo puede identificar defectos que se confunden con la textura del material y abstenerse en casos ambiguos para reducir falsos positivos.
- Busqueda y rescate en entornos naturales: localizacion de personas o equipos camuflados en imagenes aereas o terrestres, donde el comportamiento detect-or-abstain ayuda a priorizar revisiones humanas.
- Analisis de imagenes medicas con lesiones de bajo contraste: el esquema de abstrucion permite marcar casos dudosos para revision en lugar de forzar una deteccion, adecuado para flujos de triaje.
- Vigilancia y seguridad perimetral: deteccion de intrusiones en entornos con camuflaje o baja visibilidad, con abstrucion para evitar alarmas falsas en escenas sin objetos relevantes.
- Investigacion en vision por computador: reproduccion de los resultados del paper sobre el benchmark CF-COD usando el adaptador LoRA en un unico GPU grande, como base para experimentos de RL en tareas de deteccion.
- Evaluacion comparativa de metodos de RL: el checkpoint en el paso 252 con epsilon=0.5 sirve como referencia reproducible para comparar CSPO/CPR frente a otras politicas de refuerzo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite al benchmark CF-COD y al paper (IEEE Transactions on Multimedia, 2026) para las cifras, pero no incluye valores numericos en el texto proporcionado.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el modelo base es de 4B parametros, por lo que en precision completa (fp16) requeriria del orden de 8-10 GB solo para pesos, mas memoria para el adaptador y las activaciones.
- GPU recomendadas: el autor indica que el adaptador esta pensado como alternativa de "un solo GPU grande"; se menciona un unico GPU de gran capacidad para el entrenamiento (sin modelo concreto en la informacion disponible).
- Cabe en GPU consumer: no confirmado en la informacion proporcionada; por tamano (4B) es plausible en GPUs consumer de gama alta con cuantizacion, pero no se detalla.
- Opciones de despliegue: carga via PEFT (PeftModel) sobre transformers con AutoModelForImageTextToText; se ofrece un script de fusion (merge_lora.py) para generar un modelo standalone. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CFCamo-4B (RL-LoRA) | 4B (base) + LoRA r=64 | no disponible | COD / detect-or-abstain | Apache 2.0 | Hugging Face (adaptador PEFT) |
| cfcamo/cfcamo-rl-full | 4B (base) | no disponible | COD / detect-or-abstain | no disponible | Hugging Face (ajuste completo) |
| cfcamo/cfcamo-sft-4b | 4B | no disponible | Vision-language (SFT cold-start) | no disponible | Hugging Face (modelo base) |

La comparativa se limita a las variantes del propio proyecto CFCamo, ya que la informacion proporcionada no incluye otros modelos de deteccion de objetos camuflados con los que contrastar parametros, contexto o rendimiento. No se dispone de datos de benchmarks para comparar numericamente.

## Limitaciones y advertencias

- Entrenado y evaluado principalmente en ingles; el soporte multilingue no esta garantizado.
- Especializado en deteccion de objetos camuflados; su rendimiento en tareas genericas de vision-language puede diferir del modelo base.
- Riesgo de alucinacion inherente a los modelos vision-language, especialmente en escenas ambiguas donde el comportamiento de abstrucion debe calibrarse.
- El checkpoint corresponde a un paso concreto (252, epsilon=0.5); no representa necesariamente el mejor punto de entrenamiento para todos los escenarios.
- Requiere cargar el modelo base cfcamo/cfcamo-sft-4b ademas del adaptador, o bien fusionar los pesos previamente.
- No se detallan sesgos conocidos en la informacion proporcionada.
- Licencia Apache 2.0 permite uso comercial, pero debe verificarse la licencia del modelo base subyacente (Qwen3-VL) para produccion.
- No se especifican limitaciones de longitud de contexto ni requisitos de hardware exactos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cfcamo/cfcamo-rl-lora
- Modelo base (SFT): https://huggingface.co/cfcamo/cfcamo-sft-4b
- Variante de ajuste completo: https://huggingface.co/cfcamo/cfcamo-rl-full
- Dataset CF-COD: https://huggingface.co/datasets/cfcamo/CF-COD
- Codigo y receta de entrenamiento: https://github.com/suhang2000/CFCamo
- Paper (arXiv): https://arxiv.org/abs/2606.11231
- Paper (DOI IEEE TMM): https://doi.org/10.1109/TMM.2026.3761066
