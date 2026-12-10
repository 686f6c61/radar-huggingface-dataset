# hf-soo1001/adaption_ai_prompt_security_dataset_i

## Resumen

`adaption_ai_prompt_security_dataset_i` es un adaptador LoRA (PEFT) entrenado sobre el modelo base `Qwen/Qwen3.5-4B`. Lo desarrolla el usuario `hf-soo1001` utilizando AutoScientist, la plataforma de entrenamiento de Adaption Labs, mediante aprendizaje supervisado (SFT) sobre el dataset "AI Prompt Security Dataset - Injection Detection". El objetivo declarado es la deteccion de inyeccion de prompts, un problema de seguridad relevante para el despliegue de asistentes y agentes basados en LLM.

El adaptador no es un modelo completo: pesa aproximadamente 0,4 GB e incluye unicamente los pesos LoRA (r=64, alpha=128, dropout 0,05) que se fusionan con el modelo base Qwen3.5-4B de 4.000 millones de parametros. Se entreno sobre 19.019 filas con formato de chat, con un sesgo marcado hacia el dominio tecnologico (51%) y de codigo (10%).

Es relevante ahora por su enfoque especializado en seguridad de prompts: permite obtener un clasificador/detector de inyeccion sobre una base pequena (4B) que cabe en hardware de consumo, aunque la informacion publicada es escasa (sin pipeline declarado, sin benchmarks completos y con una unica tasa de victoria reportada del 42% frente al modelo base en el dominio tecnologico).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only Qwen3.5-4B |
| Parametros totales | 4B (modelo base); adaptador LoRA de ~0,4 GB |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada del base Qwen3.5-4B; no especificada en la model card) |
| Tipos de cuantizacion | no disponible (el adaptador se publica en safetensors; el base admite las cuantizaciones de Qwen3.5-4B) |
| Idiomas soportados | en (ingles) |
| Licencia | other |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |
| Modelo base | Qwen/Qwen3.5-4B |
| Metodo de entrenamiento | SFT con LoRA |
| Rango LoRA (r) | 64 |
| Alpha LoRA | 128 |
| Dropout LoRA | 0,05 |
| Modulos entrenados | k_proj, up_proj, o_proj, q_proj, down_proj, v_proj, gate_proj |
| Epocas | 3 |
| Learning rate | 0,00015 |
| Scheduler | cosine (0,5 ciclos) |
| Filas de entrenamiento | 19.019 |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen3.5-4B, un transformer decoder-only de 4.000 millones de parametros. El entrenamiento es un SFT con LoRA: se congelan los pesos del modelo base y se entrenan matrices de baja dimension en los modulos de atencion (q, k, v, o) y en el MLP (gate, up, down), con r=64, alpha=128 y dropout 0,05. Se usaron 3 epocas, learning rate 1,5e-4, weight decay 0,02, warmup ratio 0,1 y scheduler coseno con 0,5 ciclos. El formato de datos es de chat y no se entrena sobre las entradas (`train_on_inputs=false`), de modo que la perdida se calcula solo sobre las respuestas.

Los datos de entrenamiento son 19.019 filas adaptadas del dataset de deteccion de inyeccion, con una distribucion por dominio muy desequilibrada: tecnologia 51%, codigo 10%, ciencia 10%, gobernanza 7%, educacion academica 5%, matematicas 2%, how-to 2%, cultura 2%, roleplay 2%, corporativo 2%, analisis de datos/visualizacion 2% y redaccion/edicion 2%. No se documenta el numero de tokens, la composicion exacta de las muestras ni si hubo fases de RLHF o DPO. La innovacion tecnica destacable es el uso de AutoScientist de Adaption Labs para automatizar la configuracion del entrenamiento (job_id y training_experiment_id quedan registrados en la model card).

## Capacidades

- Deteccion de inyeccion de prompts (objetivo principal declarado del adaptador).
- Generacion de texto en ingles heredada del modelo base Qwen3.5-4B.
- Razonamiento y respuesta conversacional en formato de chat multi-turno.
- Especializacion en dominios tecnico y de codigo por la distribucion del dataset.
- Soporte de tool calling / function calling: no disponible en la informacion.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion.
- Capacidades multilingues: limitadas al ingles segun los tags del modelo.
- Capacidades especiales (modo thinking, vision, audio): no disponibles en la informacion.

## Casos de uso

- Filtro de seguridad en asistentes conversacionales: el adaptador puede clasificar entradas de usuario y detectar intentos de inyeccion de prompts antes de que lleguen al LLM principal, gracias a su entrenamiento especifico sobre el dataset de injection detection.
- Moderacion de entradas en agentes autonomos: integrado como paso previo en un pipeline de agentes, permite marcar prompts sospechosos y evitar secuestros de instrucciones en flujos multi-paso.
- Pasarela de seguridad en APIs de LLM: desplegado como microservicio junto al modelo base, inspecciona las peticiones entrantes y bloquea patrones maliciosos con baja latencia al ser un modelo de 4B.
- Proteccion de aplicaciones RAG: valida las consultas del usuario y el contenido recuperado antes de inyectarlos en el contexto del modelo principal, reduciendo ataques de prompt injection indirectos.
- Evaluacion de calidad de seguridad en pipelines de CI/CD: uso como clasificador de referencia para testear defensas de prompts en entornos de desarrollo antes de desplegar asistentes.
- Investigacion en seguridad de LLM: base para experimentos de deteccion de inyeccion y comparacion de tecnicas de mitigacion, al ser un adaptador ligero y facil de fusionar con el base.
- Clasificacion de contenido en ingles para equipos de trust and safety: analisis de entradas en dominios tecnico y de codigo, donde el adaptador concentra la mayor parte de su entrenamiento.

## Benchmarks y rendimiento

La model card reporta una unica metrica de evaluacion, la tasa de victoria (win rate) frente al modelo base en el conjunto de test en distribucion:

| Dominio | Win rate vs. modelo base |
|---|---|
| technology | 42% |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El win rate del 42% en tecnologia indica que el adaptador no supera al modelo base en ese dominio segun la propia evaluacion del autor.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador en safetensors ocupa ~0,4 GB; fusionado con Qwen3.5-4B en FP16 requiere aproximadamente 8 GB de VRAM; en cuantizacion de 4 bits (si se aplica al base) puede reducirse a unos 3-4 GB.
- GPU recomendadas: A100 o H100 para despliegue en produccion con mayor throughput; RTX 4090 o RTX 3090 para desarrollo e inferencia local en FP16.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas de VRAM (RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4090), especialmente con cuantizacion del modelo base.
- Opciones de despliegue: transformers + peft (fusion con `merge_and_unload`), vLLM, TGI y llama.cpp/Ollama tras convertir el modelo fusionado a GGUF.
- Latencia y throughput estimados: no disponibles en la informacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| adaption_ai_prompt_security_dataset_i | 4B (base) + LoRA | no disponible | Deteccion de inyeccion de prompts | other | Hugging Face (0 descargas) |
| Qwen/Qwen3.5-4B (base) | 4B | no disponible | Modelo generalista | segun Qwen | Hugging Face |
| Adaptadores de seguridad para deteccion de prompt injection | variable | no disponible | Seguridad de LLM | variable | no disponible |

No se dispone de datos de benchmarks comparativos con alternativas de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- El adaptador solo esta entrenado en ingles; su rendimiento en castellano u otros idiomas no esta garantizado.
- La evaluacion publicada es muy limitada: una unica tasa de victoria del 42% en tecnologia, sin benchmarks estandar ni metricas de deteccion (precision, recall, F1).
- El dataset de entrenamiento esta fuertemente sesgado hacia tecnologia (51%) y codigo (10%), lo que puede degradar el rendimiento en otros dominios.
- Riesgo de alucinacion y de falsos positivos/negativos en la deteccion de inyecciones: no se documentan tasas de error.
- La licencia "other" no especifica condiciones de uso comercial; es necesario revisar los terminos del autor y del modelo base Qwen3.5-4B antes de usarlo en produccion.
- El repositorio tiene 0 descargas y 0 likes, sin validacion externa de la comunidad.
- No se declara pipeline ni formato de inferencia estandar; el uso requiere fusionar manualmente el adaptador con el modelo base.
- Al ser un adaptador LoRA, hereda cualquier sesgo o limitacion del modelo base Qwen3.5-4B.

## Enlaces

- Hugging Face: https://huggingface.co/hf-soo1001/adaption_ai_prompt_security_dataset_i
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Adaption Labs: https://adaptionlabs.ai
