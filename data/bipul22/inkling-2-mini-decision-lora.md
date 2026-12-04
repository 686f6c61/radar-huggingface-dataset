# bipul22/Inkling-2-Mini-Decision-LoRA

## Resumen

Inkling-2-Mini-Decision-LoRA es una colección de adaptadores QLoRA publicada por el usuario bipul22 sobre el modelo base thinkingmachines/Inkling-2-Mini, un modelo multimodal de tipo image-text-to-text con arquitectura MoE. El repositorio no distribuye pesos completos, sino cuatro adaptadores PEFT independientes (system1-v1, system1-v2, system-1.5-self-v2 y system-1.5-cross-v2) que transforman el modelo base en un denominado "modelo de decisión" de un solo token.

La propuesta técnica consiste en convertir tareas de clasificación y decisión estructurada en una única generación de token (max_tokens=1), eliminando el coste de tokens de salida. Los adaptadores cubren tres primitivas de decisión: elección categórica entre opciones (A..Z), predicado binario Sí/No y puntuación ordinal de 0 a 9, con extracción calibrada de top_logprobs. La variante "System 1.5" destila trazas de razonamiento en cadena (System 2) en esa misma decisión de un solo token, buscando preservar calibración de incertidumbre a latencia mínima.

Es relevante para desarrolladores que necesiten clasificadores multimodales de baja latencia sobre imágenes y texto, con probabilidades calibradas en lugar de texto generado. El entrenamiento se realizó con Unsloth sobre la versión cuantizada a 4 bits del modelo base, con un 1,5121% de parámetros entrenables (405.110.784 de 26.791.523.328).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE con bucle latente (3 iteraciones) sobre transformer multimodal; adaptadores LoRA sobre atención y MoE attention_mlp de 128 expertos |
| Parametros totales | 26.791.523.328 (modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (el ejemplo de carga usa max_seq_length=4096) |
| Tipos de cuantizacion | QLoRA 4-bit (bnb-4bit) para entrenamiento; BF16 tras merge; GGUF IQ4_NL en el repositorio complementario |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptadores PEFT); GGUF en repositorio complementario |

## Arquitectura y entrenamiento

El modelo base Inkling-2-Mini emplea una arquitectura MoE con recurrencia latente en bucle (3 iteraciones) y tokenización visual de alta resolución con 2D-RoPE de 16x16, según se describe en la model card. Los adaptadores se entrenaron con Unsloth QLoRA con r=16, lora_alpha=32, aplicados sobre las capas de atención y sobre el bloque attention_mlp del MoE de 128 expertos, lo que supone 405.110.784 parámetros entrenables sobre 26.791.523.328 totales (1,5121%).

Los datos de entrenamiento combinan seis conjuntos públicos: tanganke/dtd, timm/oxford-iiit-pet, nelorth/oxford-flowers, ethz/food101, google/boolq y allenai/ai2_arc. La variante system1-v2 usa 5.000 muestras a 1024 px de cuatro dominios visuales durante una época con entropía cruzada dura; system1-v1 usa 1.200 muestras durante dos épocas. Las variantes System 1.5 aplican destilación de conocimiento desde trazas de razonamiento (enable_thinking, reasoning_effort="low") con mezcla de probabilidades suavizada por temperatura (T=3.5 y kl=0.30 en self; T=5.0 y kl=0.35 en cross, esta última destilando desde Gemma 4) junto con pérdida Brier y ordinal. El entrenamiento incluye barajado del orden de opciones para la primitiva choice.

## Capacidades

- Decisión categórica de un solo token (choice) sobre opciones A..Z con orden barajado en entrenamiento.
- Predicado binario calibrado Sí/No (noul) con probabilidad extraída de top_logprobs.
- Puntuación ordinal de 0 a 9 (score) con regularización ordinal y Brier.
- Procesamiento conjunto de imagen y texto (pipeline image-text-to-text).
- Extracción de probabilidades calibradas mediante la API /v1beta/decisions con top_logprobs.
- Destilación de razonamiento en cadena a una decisión de un solo token (System 1.5), con calibración de incertidumbre suave.
- Latencia medida de 138,3 ms para seis preguntas agrupadas y 55,5 ms por pregunta individual con prefix caching, según la model card.
- No se documentan capacidades de tool calling, agentes ni multilingüismo más allá del inglés.

## Casos de uso

- Inspección visual de objetos físicos: el adaptador permite distinguir instancias visualmente similares a partir de geometría sub-milimétrica y acabado superficial, emitiendo una decisión categórica única con latencia de decenas de milisegundos.
- Clasificación de imágenes de dominio específico: con los conjuntos DTD, Oxford-IIIT Pet, Oxford Flowers y Food-101, el modelo puede etiquetar texturas, razas, especies de flores o platos en una sola pasada.
- Filtrado y enrutamiento de peticiones: usar la primitiva noul como clasificador binario calibrado para decidir si una imagen o consulta cumple un criterio antes de enviarla a un modelo mayor.
- Puntuación ordinal en control de calidad: la primitiva score de 0 a 9 permite valorar severidad, calidad o conformidad de un producto con umbrales derivados de la calibración.
- Respuesta a preguntas de opción múltiple: con ai2_arc y boolq como datos de entrenamiento, el adaptador puede resolver preguntas de conocimiento y verificación de afirmaciones en formato de elección única.
- Sistemas de decisión de baja latencia en producción: al fijar max_tokens=1 se elimina el coste de tokens de salida, lo que resulta adecuado para pipelines con alto volumen de decisiones por segundo.
- Destilación de razonadores grandes a estudiantes pequeños: la variante System 1.5 Cross demuestra cómo transferir distribuciones de razonamiento de un modelo mayor (Gemma 4) a un estudiante de 3 iteraciones de bucle.

## Benchmarks y rendimiento

| Adaptador | Modo y profesor | Precisión de validación pública | Calibración (C / N / S) |
|---|---|---|---|
| system1-v1 | Duro / destilación v1, 1.200 muestras, 2 épocas | 92,5% | 1,75 / 2,60 / 1,80 |
| system1-v2 | System 1 duro con entropía cruzada, 5.000 muestras a 1024 px, 1 época | 86,75% | 1,35 / 2,45 / 1,55 |
| system-1.5-self-v2 | System 1.5 Self (reasoning_effort="low", T=3,5, kl=0,30) | 85,75% | 1,65 / 2,35 / 1,80 |
| system-1.5-cross-v2 | System 1.5 Cross (Gemma 4 enable_thinking, T=5,0, kl=0,35) | 85,00% | 2,00 / 2,50 / 2,95 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Las cifras anteriores corresponden a validación pública sobre los conjuntos de entrenamiento y a métricas de calibración internas.

## Requisitos de hardware

- El repositorio de adaptadores ocupa 6,5 GB; cada adaptador pesa aproximadamente 1,6 GB, por lo que se requiere además cargar el modelo base completo.
- El modelo base tiene 26.791.523.328 parámetros; en BF16 necesita del orden de 53 GB de VRAM, inasumible para GPU de consumo.
- El entrenamiento y la carga en 4 bits con Unsloth (load_in_4bit=True) reducen el requisito a aproximadamente 15-18 GB de VRAM, lo que permite ejecución en una RTX 4090 de 24 GB.
- Para despliegue en vLLM con imagen vllm/vllm-openai:inkling-2-mini se recomienda hardware Hopper o Blackwell (SM90+); para Ampere y Ada (SM80/SM86/SM89) el autor indica usar los GGUF IQ4_NL del repositorio complementario con llama.cpp.
- Opciones de despliegue documentadas: Unsloth para carga directa, vLLM tras merge a BF16 y llama.cpp mediante GGUF.
- Latencia declarada: 138,3 ms para seis preguntas agrupadas y 55,5 ms por pregunta individual con prefix caching.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini-Decision-LoRA | 26,8B (base) | no disponible | Decisión de un token sobre multimodal MoE | apache-2.0 | Hugging Face |
| Gemma-4-26B-A4B-Decision-LoRA | 26B (A4B) | no disponible | Decisión de un token, adaptadores para vLLM | no disponible en la información | Hugging Face |
| thinkingmachines/Inkling-2-Mini | 26,8B | no disponible | Modelo base multimodal MoE bucleado | apache-2.0 | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- Solo se declara soporte de inglés; no hay evidencia de capacidades multilingües.
- El modelo está especializado en decisiones de un solo token; no es adecuado para generación de texto libre, código o razonamiento abierto sin el adaptador correspondiente.
- Las precisiones declaradas (85-92,5%) proceden de validación pública sobre los mismos dominios de entrenamiento y no garantizan generalización a otros conjuntos.
- El autor retiene intencionadamente los resultados de ablaciones y benchmarks de visión fina; no hay evaluación independiente publicada.
- Riesgo de sobreajuste a las seis tareas de entrenamiento y de calibración degradada fuera de distribución.
- La licencia Apache 2.0 está sujeta a los términos de atribución del modelo base Thinking Machines; conviene revisar dichos términos antes de uso comercial.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, sin validación comunitaria.
- La fecha de creación indicada (2026-11-29) es posterior a la fecha habitual de consulta, lo que conviene verificar.

## Enlaces

- Repositorio del modelo: https://huggingface.co/bipul22/Inkling-2-Mini-Decision-LoRA
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Versión cuantizada del base para entrenamiento: https://huggingface.co/unsloth/Inkling-2-Mini-unsloth-bnb-4bit
- GGUF complementarios: https://huggingface.co/bipul22/Inkling-2-Mini-Decision-GGUF
- Adaptadores Gemma 4 26B-A4B: https://huggingface.co/bipul22/Gemma-4-26B-A4B-Decision-LoRA
- Conjuntos de datos: https://huggingface.co/datasets/tanganke/dtd, https://huggingface.co/datasets/timm/oxford-iiit-pet, https://huggingface.co/datasets/nelorth/oxford-flowers, https://huggingface.co/datasets/ethz/food101, https://huggingface.co/datasets/google/boolq, https://huggingface.co/datasets/allenai/ai2_arc
