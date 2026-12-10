# mario-rc/emotional-rlaif-ppo-llama-3.2-1b-instruct

## Resumen

`mario-rc/emotional-rlaif-ppo-llama-3.2-1b-instruct` es un adaptador LoRA/PEFT entrenado sobre `meta-llama/Llama-3.2-1B-Instruct` mediante Proximal Policy Optimization (PPO) dentro de un pipeline de RLAIF (Reinforcement Learning from AI Feedback) orientado a alinear las respuestas del modelo con un comportamiento conversacional emocionalmente adecuado. Lo desarrolla el autor independiente Mario-RC como parte de un proyecto de investigacion sobre inteligencia emocional en modelos de lenguaje, publicado en el repositorio `Mario-RC/sml-emotional-rlaif`.

El modelo no es un modelo completo, sino un adaptador que debe cargarse sobre el modelo base Llama-3.2-1B-Instruct usando PEFT. El entrenamiento se realizo con LLaMA-Factory empleando la plantilla de prompt `llama3`, y combina una fase de SFT y PPO sobre el split de dialogos del dataset `mario-rc/aif-emotional-generation` con una fase de alineacion de preferencias mediante un modelo de recompensa (RM) entrenado sobre las anotaciones de preferencia del mismo dataset.

Su relevancia es acotada pero concreta: ofrece un ejemplo reproducible y ligero (1B parametros, adaptador de ~0,1 GB) de como aplicar RLAIF con PPO para modular el tono emocional de un chatbot, lo que lo hace util como referencia metodologica y como base para experimentacion en entornos con recursos limitados. No obstante, se trata de un artefacto de investigacion sin benchmarks publicados ni validacion externa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2), adaptador LoRA/PEFT sobre el modelo base |
| Parametros totales | 1B (modelo base); el adaptador LoRA es un subconjunto de parametros entrenables, no disponible el numero exacto |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base Llama-3.2-1B-Instruct) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | en (ingles) |
| Licencia | llama3.2 (Llama 3.2 Community License) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Llama-3.2-1B-Instruct, un transformer decoder-only de 1B parametros con atencion causal estandar y tokenizador Llama 3. El adaptador es de tipo LoRA/PEFT, por lo que congela los pesos del modelo base e inyecta matrices de bajo rango en las capas seleccionadas; el repositorio ocupa 0,1 GB, coherente con un adaptador de baja dimensionalidad.

El entrenamiento se realizo con LLaMA-Factory y sigue un pipeline RLAIF en dos etapas: primero SFT sobre el split `dialogues` del dataset `mario-rc/aif-emotional-generation`, y despues PPO con un modelo de recompensa alineado sobre el split `aif_annotations` (preferencias). La plantilla de prompt es `llama3`. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset, el tamano del adaptador (rango LoRA, alpha, modulos objetivo) ni hiperparametros de PPO. Tampoco se documentan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto conversacional en ingles con tono modulado por alineacion emocional (respuestas mas empaticas y socialmente adecuadas que el modelo base, segun el objetivo del entrenamiento).
- Razonamiento basico y respuesta a instrucciones heredados de Llama-3.2-1B-Instruct.
- Generacion de codigo y matematicas a nivel de modelo de 1B, sin garantias de calidad.
- Soporte de tool calling / function calling: no documentado en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingues: limitadas al ingles segun la model card.
- Capacidad especial: alineacion emocional via RLAIF-PPO; no se documenta modo thinking, vision ni audio.
- Compatible con la plantilla de prompt `llama3`, lo que facilita su integracion en pipelines que ya usan Llama 3.

## Casos de uso

- Investigacion en alineacion emocional: sirve como punto de partida reproducible para comparar PPO frente a DPO en la misma familia de modelos, ya que el autor publica adaptadores equivalentes con ambos metodos.
- Chatbots de acompanamiento o soporte emocional en prototipos: el adaptador modula el tono hacia respuestas mas empaticas, adecuado para demos y estudios de usuario, no para produccion clinica.
- Atencion al cliente en ingles con tono controlado: puede integrarse como capa de estilo sobre el modelo base en entornos de bajo coste, aunque la ventana de contexto efectiva debe validarse.
- Generacion de dialogos sinteticos para datasets: util para producir respuestas con carga emocional controlada en tareas de aumento de datos.
- Evaluacion de modelos de recompensa: el adaptador y el RM asociado permiten estudiar como las preferencias anotadas moldean el estilo de respuesta.
- Despliegue en hardware modesto: al ser un adaptador de 1B, cabe en GPUs de consumo para experimentacion, lo que facilita pruebas rapidas de tecnicas RLAIF.
- Educacion y docencia: ejemplo didactico de pipeline completo SFT + RM + PPO con LLaMA-Factory.

## Benchmarks y rendimiento

El model-index de la model card declara el modelo `ppo-llama-3.2-1b-instruct` con una lista de resultados vacia (`results: []`). No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base de 1B en fp16 requiere aproximadamente 2-3 GB; en cuantizacion de 8 bits, en torno a 1,5 GB; en 4 bits, alrededor de 1 GB. El adaptador anade un coste marginal (repo de 0,1 GB).
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para fp16; RTX 3060, RTX 4060, RTX 4090, A100 o H100 son suficientes y sobredimensionadas para 1B.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna (GTX 1660 6 GB en adelante) y en CPU con llama.cpp para cuantizaciones bajas.
- Opciones de despliegue: al ser un adaptador PEFT, requiere cargar el modelo base y fusionar o aplicar el adaptador. Compatible con transformers + PEFT, vLLM (tras fusion del adaptador), TGI y llama.cpp/Ollama si se fusiona y convierte a GGUF.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Metodo de alineacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| emotional-rlaif-ppo-llama-3.2-1b-instruct (este) | 1B | no disponible | PPO (RLAIF) | llama3.2 | Hugging Face |
| emotional-rlaif-dpo-llama-3.2-1b-instruct | 1B | no disponible | DPO (RLAIF) | llama3.2 | Hugging Face |
| emotional-rlaif-ppo-llama-3.2-3b-instruct | 3B | no disponible | PPO (RLAIF) | llama3.2 | Hugging Face |
| Llama-3.2-1B-Instruct (base) | 1B | no disponible | RLHF de Meta | llama3.2 | Hugging Face |

La comparativa directa con el modelo base y con la variante DPO del mismo autor es la mas informativa: permite aislar el efecto de PPO frente a DPO y frente al instruct original. No se dispone de metricas de rendimiento para ninguna de las variantes en la informacion proporcionada.

## Limitaciones y advertencias

- No hay benchmarks publicados: no es posible afirmar mejoras medibles frente al modelo base; la alineacion emocional es un objetivo de entrenamiento, no una capacidad verificada.
- Riesgo de alucinacion: propio de un modelo de 1B, especialmente en tareas de conocimiento factual y razonamiento complejo.
- Sesgos: el dataset de preferencias y dialogos es de autoria unica y en ingles, por lo que puede introducir sesgos culturales y de estilo no documentados.
- Idioma: solo ingles declarado; el rendimiento en castellano no esta validado.
- Contexto: la longitud efectiva no se documenta; conviene validarla antes de usos con conversaciones largas.
- Licencia: Llama 3.2 Community License impone restricciones de uso comercial y obligaciones de atribucion; revisar los terminos antes de cualquier despliegue productivo.
- Es un adaptador, no un modelo autonomo: requiere cargar el modelo base y aplicar PEFT; un uso incorrecto puede degradar el comportamiento del instruct original.
- Caracter de investigacion: sin garantias de robustez, seguridad ni evaluacion clinica; no apto para aplicaciones de salud mental sin validacion adicional.

## Enlaces

- Hugging Face: https://huggingface.co/mario-rc/emotional-rlaif-ppo-llama-3.2-1b-instruct
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-1B-Instruct
- Dataset: https://huggingface.co/datasets/mario-rc/aif-emotional-generation
- Repositorio del proyecto: https://github.com/Mario-RC/sml-emotional-rlaif
- Variante DPO equivalente: https://huggingface.co/mario-rc/emotional-rlaif-dpo-llama-3.2-1b-instruct
- Variante PPO 3B: https://huggingface.co/mario-rc/emotional-rlaif-ppo-llama-3.2-3b-instruct
