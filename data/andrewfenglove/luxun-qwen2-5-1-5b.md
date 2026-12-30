# AndrewFengLove/luxun-qwen2.5-1.5b

## Resumen

luxun-qwen2.5-1.5b es un adaptador LoRA de transferencia de estilo en chino sobre el modelo base Qwen/Qwen2.5-1.5B-Instruct, publicado por el usuario AndrewFengLove en Hugging Face. El objetivo es convertir el tono por defecto del modelo (respuestas estructuradas en listas) en un estilo ensayístico frío e irónico inspirado en el escritor chino Lu Xun, sin recurrir a prompts de rol.

El experimento emplea 48 muestras conversacionales en formato ChatML (44 de entrenamiento y 4 de validación) y una única configuración LoRA con r=16 y 18.464.768 parámetros entrenables, el 1,1820% del total de 1.562.179.072 parámetros del modelo base. Es relevante como ejemplo reproducible de fine-tuning de bajo coste (29,4 s en una Tesla T4 con 5,12 GB de pico de VRAM) publicado junto al adaptador, el dataset, el script de entrenamiento y una versión GGUF Q8_0 lista para Ollama y llama.cpp.

El repositorio incluye además un archivo Modelfile para Ollama y notas de experimentación. Su alcance es estrictamente experimental: el propio autor advierte de que no debe emplearse en escenarios serios debido al reducido tamaño del dataset.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5) con adaptador PEFT LoRA sobre el modelo base |
| Parametros totales | 1.562.179.072 (modelo base); 18.464.768 entrenables en el adaptador (1,1820%) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible en la información proporcionada |
| Tipos de cuantizacion | GGUF Q8_0 (version del repositorio); adaptador LoRA en FP32 |
| Idiomas soportados | chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adapter_model.safetensors, FP32), GGUF (luxun-qwen2.5-1.5b-q8_0.gguf) |

| Parametro adicional | Valor |
|---|---|
| Modelo base | Qwen/Qwen2.5-1.5B-Instruct |
| Configuracion LoRA | r=16, lora_alpha=32 (escala 2,0), lora_dropout=0,1, bias="none" |
| Modulos objetivo | q_proj, k_proj, v_proj, o_proj, gate_proj, up_proj, down_proj |
| Hiperparametros de entrenamiento | epochs=4, learning_rate=6e-5, weight_decay=0,05, scheduler cosine, warmup_steps=5 |
| Batch efectivo | 2 x 2 (acumulacion de gradiente) = 4 |
| Entorno de entrenamiento | Google Colab Tesla T4 (15 GB), torch 2.14.1+cu130, transformers 5.24.1, peft 0.22.0 |
| Tiempo y VRAM de entrenamiento | 29,4 s y 5,12 GB de pico |
| Tamano del repo | 1,7 GB |

## Arquitectura y entrenamiento

La ficha corresponde a un adaptador LoRA entrenado mediante PEFT sobre Qwen/Qwen2.5-1.5B-Instruct, un transformer causal decoder-only. Los módulos adaptados cubren las proyecciones de atención (q, k, v, o) y las del bloque MLP (gate, up, down). El adaptador se ha entrenado con loss masking: solo se computa la entropía cruzada sobre los tokens de la respuesta del asistente, asignando -100 a las etiquetas de las partes system y user.

El dataset contiene 48 diálogos ChatML en chino, divididos en 44 de entrenamiento y 4 de validación. Todos los ejemplos comparten el prompt de sistema neutro «你是一个回答问题的中文助手。», de modo que el cambio de estilo se aprende del comportamiento y no de una instrucción de rol. Durante las 4 épocas se registra la curva de validación: la Val Loss pasa de 3,8791 a 3,5443 (-8,6%) y la perplexity de validación de 48,38 a 34,61, con el mejor valor en la época 4 (step 44). No se informa sobre RLHF, DPO ni composición ampliada del corpus más allá de las citadas 48 muestras.

## Capacidades

- Generación de texto en chino con estilo literario ensayístico e irónico, emulando la prosa de Lu Xun.
- Transferencia de estilo en ausencia de prompts de rol: el cambio de registro se activa con un prompt de sistema neutro.
- Conversación multi-turno en formato ChatML, compatible con la plantilla del modelo base.
- Respuestas argumentales y no estructuradas en listas cuando se usa el adaptador.
- Compatibilidad con la API conversacional de Hugging Face (endpoints_compatible) y con Ollama, llama.cpp y LM Studio a través del GGUF.
- Capacidades heredadas del modelo base Qwen2.5-1.5B-Instruct (generación, razonamiento básico, código y multilingüismo amplio), aunque la model card solo documenta y valida el comportamiento en chino.
- No se documentan capacidades de visión, audio, tool calling, agentes ni modo de razonamiento explícito en la información disponible.

## Casos de uso

- Generación de textos satíricos o de opinión en chino: el adaptador reproduce un registro ensayístico frío e irónico, útil para piezas de blog o comentarios culturales redactados con esa voz estilística.
- Experimentos académicos de transferencia de estilo: las 44 muestras y el script de entrenamiento permiten replicar el estudio con otras figuras literarias y comparar curvas de validación.
- Prototipado de chatbots con personalidad literaria fija: sirve para demos locales en Ollama ejecutables en un portátil sin GPU discreta.
- Investigación sobre LoRA y loss masking: el repositorio publica el script train_luxun_lora.py con las etiquetas -100 y la monitorización por época, útil como material docente.
- Evaluación comparativa automática de estilo: el dataset jsonl y los cuatro ejemplos de validación permiten medir diferencias entre el modelo base y el adaptado en registro, longitud y estructura.
- Demos interactivas en entornos con pocos recursos: el GGUF Q8_0 de aproximadamente 1,65 GB se carga en llama.cpp o LM Studio para pruebas rápidas sin necesidad de GPU de gama alta.
- Pruebas de resistencia a alucinaciones: puede utilizarse como caso de estudio de cómo un ajuste con 44 ejemplos produce deriva semántica en temas ajenos al corpus.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible (MMLU, HumanEval, GSM8K u otros). El único dato cuantitativo reportado es la curva de validación del propio conjunto:

| Epoca | Step | Train Loss | Val Loss | Val PPL | Learning Rate |
|---|---|---|---|---|---|
| 0 (antes del ajuste) | 0 | no disponible | 3,8791 | 48,38 | no disponible |
| 1 | 11 | 3,8340 | 3,7058 | 40,68 | 5,76e-05 |
| 2 | 22 | 3,4698 | 3,5658 | 35,37 | 3,83e-05 |
| 3 | 33 | 3,2007 | 3,5461 | 34,68 | 1,30e-05 |
| 4 (mejor) | 44 | 3,0941 | 3,5443 | 34,61 | 9,73e-08 |

## Requisitos de hardware

- Adaptador LoRA en FP32: 73,9 MB adicionales sobre el modelo base, sin requisitos propios de VRAM.
- Inferencia con el modelo base en FP16: aproximadamente 3,09 GB de VRAM, según los datos del entrenamiento; el pico durante el ajuste fue de 5,12 GB.
- GGUF Q8_0: archivo de aproximadamente 1,65 GB, ejecutable en CPU y en GPU de gama media y baja.
- GPU recomendadas: Tesla T4 (15 GB) fue suficiente para entrenar; para inferencia basta con una RTX 3060 o superior con 8 GB o menos de memoria, y también funciona en Apple Silicon vía MPS o en CPU con el GGUF.
- Despliegue: Ollama (archivo Modelfile incluido), llama.cpp, LM Studio y Transformers + PEFT. No se documenta soporte con vLLM ni TGI en la información proporcionada.
- Latencia y throughput: no disponibles.
- Parámetros recomendados en el Modelfile: temperature=0,7, top_p=0,9, repeat_penalty=1,1.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque | Disponibilidad |
|---|---|---|---|---|---|
| luxun-qwen2.5-1.5b | 1,56B base + 18,5M LoRA | no disponible | Apache 2.0 | Transferencia de estilo chino (Lu Xun) | Hugging Face (adaptador + GGUF) |
| Qwen/Qwen2.5-1.5B-Instruct | 1,56B | no disponible | Apache 2.0 | Modelo base instructivo general | Hugging Face, Ollama, llama.cpp |
| Qwen2.5-1.5B (modelo preentrenado) | 1,56B | no disponible | Apache 2.0 | Generación general sin ajuste instructivo | Hugging Face |
| Alternativas de estilo literario en chino | no disponible | no disponible | no disponible | no disponible | no disponible |

La única comparación documentada por el autor es frente al modelo base, con los dos ejemplos de microajuste mostrados en la model card.

## Limitaciones y advertencias

- Dataset de solo 44 ejemplos de entrenamiento y 4 de validación: riesgo elevado de sobreajuste y de deriva semántica; los ejemplos muestran respuestas incoherentes en temas fuera del corpus.
- El propio autor indica que el repositorio es solo para aprendizaje personal y experimentos de transferencia de estilo, y pide no usarlo en escenarios serios.
- Riesgo de alucinación alto en contenidos factuales: las respuestas son imitación estilística, no conocimiento fiable.
- Solo validado en chino; el comportamiento en otros idiomas no está documentado.
- La longitud de contexto no está especificada en la información disponible y depende del modelo base.
- La licencia Apache 2.0 cubre el adaptador y el modelo base; aun así, conviene verificar los términos del modelo base antes de uso comercial.
- Las respuestas pueden incluir tono irónico o crítico no apto para entornos de atención al cliente o generación institucional.
- No se documentan mitigaciones de sesgos ni evaluaciones de seguridad.
- El estado del repositorio es muy reciente (creado el 30 de diciembre de 2026) y con cero descargas en el momento del registro; no hay validación independiente.

## Enlaces

- Hugging Face: https://huggingface.co/AndrewFengLove/luxun-qwen2.5-1.5b
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información proporcionada.
