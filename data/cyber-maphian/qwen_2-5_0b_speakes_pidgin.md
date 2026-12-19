# Cyber-Maphian/qwen_2.5_0b_speakes_pidgin

## Resumen

Qwen2.5-0.5B Nigerian Pidgin (CPT) es una adaptacion por continuacion de preentrenamiento (continued pretraining, CPT) del modelo base Qwen/Qwen2.5-0.5B, desarrollada por el usuario Cyber-Maphian. El objetivo es especializar un modelo causal de 0,5 mil millones de parametros en nigerian pidgin (`pcm`), una lengua criolla de contacto entre el ingles y lenguas nigerianas, manteniendo capacidad de generacion en ingles. La adaptacion se realizo con LoRA (`r=32`, `lora_alpha=64`) sobre todas las capas lineales y los pesos del adaptador se fusionaron en el modelo base, de modo que el repositorio resultante es un checkpoint estandar de transformers sin necesidad de cargar el adaptador por separado.

El modelo se entreno durante 2 epocas (216 pasos, unos 8,19 millones de tokens) sobre el dataset Tommy0201/pidgin-to-english, con una longitud maxima de secuencia de 512 tokens. La perdida de validacion final fue de 3,0294 y la perplejidad de validacion de 20,69. Es relevante porque ejemplifica un flujo de bajo coste (menos de una hora de entrenamiento en GPU) para adaptar un modelo pequeno a una variedad linguistica de bajos recursos, con licencia Apache 2.0 y despliegue inmediato en entornos con hardware modesto.

La arquitectura subyacente es la de Qwen2.5-0.5B: un transformer causal denso con atencion por ventana deslizante y RoPE, con una ventana de contexto nativa de 32.768 tokens en el modelo base (aunque el entrenamiento de CPT se realizo con `max_length` 512). El modelo es de tipo base language modeling, no instruction-tuned, por lo que continua texto en estilo pidgin en lugar de seguir formatos de pregunta-respuesta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso (Qwen2), con atencion por ventana deslizante y RoPE |
| Parametros totales | No disponible de forma verificada; el modelo base Qwen2.5-0.5B tiene aproximadamente 0,49 mil millones de parametros |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 32.768 tokens en el modelo base; el CPT se entreno con `max_length` 512 |
| Tipos de cuantizacion | No disponible en la informacion proporcionada; al ser un checkpoint de transformers en safetensors, es convertible a GGUF/AWQ/GPTQ mediante herramientas externas |
| Idiomas soportados | Nigerian pidgin (`pcm`) e ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (checkpoint de transformers con adaptador LoRA fusionado) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen2.5-0.5B, un transformer causal denso de la familia Qwen2.5 con atencion por ventana deslizante, embeddings rotatorios (RoPE) y normalizacion RMSNorm. Sobre esa base se aplico un adaptador LoRA con rango `r=32` y `lora_alpha=64`, dirigido a todas las capas lineales (`q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj`). Tras el entrenamiento, los pesos del adaptador se fusionaron en los pesos base, de modo que el repositorio contiene un unico conjunto de tensores safetensors listo para cargar con `AutoModelForCausalLM`.

El entrenamiento consistio en 2 epocas (216 pasos totales) sobre aproximadamente 8,19 millones de tokens del dataset Tommy0201/pidgin-to-english, con `max_length` de 512. La perdida de entrenamiento paso de 3,1324 en la epoca 1 a 2,6861 en la epoca 2 (media final 2,9360), mientras que la perdida de validacion fue de 3,0624 y 3,0294 respectivamente, con una perplejidad de validacion final de 20,69. La precision media por token se mantuvo en torno a 0,424. El entrenamiento completo duro 2.858,85 segundos (aproximadamente 47 minutos y 39 segundos), con un throughput de 4,821 muestras por segundo y 0,076 pasos por segundo, y un coste computacional total de 2,208e16 FLOPs. No se menciona en la informacion disponible el uso de RLHF, DPO u otras tecnicas de alineacion.

## Capacidades

- Generacion de texto autoregresiva en nigerian pidgin y en ingles, con estilo conversacional propio de la variedad criolla.
- Continuacion de texto (base language modeling): completa prompts en lugar de seguir instrucciones estructuradas.
- Capacidad multilingue limitada a `pcm` y `en`, segun la model card.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta modo de razonamiento (etiquetas think), vision, audio ni otras modalidades.
- El modelo base Qwen2.5-0.5B soporta contexto largo (32.768 tokens), pero la adaptacion CPT se entreno con secuencias de 512 tokens, por lo que el rendimiento en pidgin mas alla de esa longitud no esta validado.

## Casos de uso

- Traduccion y adaptacion pidgin-ingles: el modelo se entreno sobre un dataset paralelo pidgin-to-english, por lo que puede usarse como base para tareas de traduccion o normalizacion entre ambas lenguas, aunque al ser un modelo CPT sin instruction tuning requerira prompts de continuacion bien disenados.
- Generacion de contenido en nigerian pidgin: redaccion de mensajes, publicaciones o dialogos en pidgin para aplicaciones de comunicacion dirigidas a comunidades nigerianas, aprovechando el estilo conversacional aprendido.
- Prototipado de asistentes conversacionales en pidgin: al caber en GPU de consumo y en CPU con cuantizacion, sirve para experimentar con chatbots de bajo coste en entornos con recursos limitados.
- Investigacion en adaptacion linguistica de bajos recursos: el modelo documenta un flujo completo (LoRA + fusion de pesos + metricas de entrenamiento) replicable para otras lenguas de bajos recursos con datasets pequenos.
- Fine-tuning posterior para tareas especificas: al ser un checkpoint estandar de transformers con licencia Apache 2.0, puede servir como punto de partida para instruction tuning o clasificacion en pidgin.
- Educacion y divulgacion: generacion de ejemplos de texto en pidgin para materiales didacticos o corpus sinteticos, con revision humana dado el riesgo de alucinacion.
- Despliegue en entornos edge: con cuantizacion a 4 bits el modelo ocupa del orden de 300-400 MB, lo que permite inferencia local en portatiles o dispositivos con poca memoria.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Las unicas metricas reportadas son de entrenamiento y validacion:

| Metrica | Epoca 1 | Epoca 2 | Final |
|---|---|---|---|
| Perdida de entrenamiento | 3,1324 | 2,6861 | 2,9360 (media) |
| Perdida de validacion | 3,0624 | 3,0294 | 3,0294 |
| Entropia | 3,0938 | 2,7735 | no disponible |
| Precision media por token | 0,4241 | 0,4247 | no disponible |
| Tokens procesados | 4.658.688 | 8.186.880 | 8,19 M |
| Perplejidad de validacion | no disponible | no disponible | 20,69 |

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp16/bf16): aproximadamente 1 GB para pesos, mas overhead de activaciones y cache KV; en la practica, entre 1,5 y 2 GB.
- VRAM estimada con cuantizacion de 4 bits: del orden de 300-500 MB, apta para GPUs de gama baja y CPU.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es sobrada; tambien cabe en GPUs de datacenter como A100 o H100, aunque estan muy sobredimensionadas para este tamano.
- Cabe en GPU consumer y en CPU: si, con cuantizacion GGUF puede ejecutarse en CPU con llama.cpp u Ollama.
- Opciones de despliegue: transformers (metodo documentado en la model card), text-generation-inference (el tag `text-generation-inference` y `endpoints_compatible` estan presentes), vLLM, llama.cpp u Ollama tras conversion a GGUF.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; el unico dato de rendimiento es el del entrenamiento (4,821 muestras/s, 0,076 pasos/s en el hardware usado, no especificado).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| Cyber-Maphian/qwen_2.5_0b_speakes_pidgin | ~0,5B (base Qwen2.5-0.5B) | 32.768 en base; CPT con 512 | pcm, en | Apache 2.0 | CPT con LoRA fusionado sobre dataset pidgin-to-english |
| Qwen/Qwen2.5-0.5B | ~0,5B | 32.768 | multilingue (incluye en, no pcm especifico) | Apache 2.0 | Modelo base sin adaptacion a pidgin |
| Qwen/Qwen2.5-0.5B-Instruct | ~0,5B | 32.768 | multilingue | Apache 2.0 | Version instruction-tuned del base; no especializada en pidgin |
| Otros modelos pequenos ajustados a pidgin | no disponible | no disponible | pcm, en | no disponible | No se han identificado alternativas comparables en la informacion proporcionada |

## Limitaciones y advertencias

- Es un modelo de tipo base language modeling, no instruction-tuned: no sigue instrucciones ni formatos de pregunta-respuesta de forma fiable; responde continuando texto.
- La longitud de entrenamiento fue de 512 tokens, por lo que la calidad en pidgin mas alla de esa ventana no esta validada aunque el modelo base soporte 32.768 tokens.
- Dataset de entrenamiento pequeno (unos 8,19 millones de tokens en 2 epocas), lo que limita la cobertura lexica y gramatical del pidgin aprendido.
- Riesgo de alucinacion y de mezcla de ingles y pidgin en la generacion, especialmente en prompts ambiguos.
- No se documentan evaluaciones de sesgo; al derivar de Qwen2.5-0.5B hereda los sesgos del modelo base y del dataset paralelo utilizado.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen2.5-0.5B tambien es Apache 2.0, por lo que no hay restricciones adicionales conocidas; aun asi, conviene revisar los terminos del dataset Tommy0201/pidgin-to-english antes de usos comerciales.
- El repositorio tiene 69 descargas y 0 likes en el momento de la consulta, lo que indica una validacion comunitaria muy limitada; no hay benchmarks independientes.
- El nombre del repositorio en la model card (`qwen_2.5_0b_speakes_pidgin_cpt`) difiere del ID del repositorio actual (`Cyber-Maphian/qwen_2.5_0b_speakes_pidgin`), lo que puede causar confusion al cargar el modelo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Cyber-Maphian/qwen_2.5_0b_speakes_pidgin
- Repositorio CPT referenciado en la model card: https://huggingface.co/Cyber-Maphian/qwen_2.5_0b_speakes_pidgin_cpt
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B
- Dataset de entrenamiento: https://huggingface.co/datasets/Tommy0201/pidgin-to-english
