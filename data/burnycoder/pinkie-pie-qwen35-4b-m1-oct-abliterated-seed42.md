# BurnyCoder/pinkie-pie-qwen35-4b-m1-oct-abliterated-seed42

## Resumen

Pinkie Pie Persona Adapter es un adaptador LoRA/QLoRA de tipo PEFT desarrollado por Libor "Burny" Burian (Hypercurious Lab, usuario BurnyCoder) que inyecta la personalidad del personaje Pinkie Pie sobre el modelo base DreamFast/Qwen3.5-4B-Uncensored-HauhauCS-Aggressive. No se trata de un modelo completo, sino de un conjunto de pesos delta que se cargan encima del modelo base mediante la libreria PEFT. El adaptador se distribuye como safetensors de aproximadamente 0,1 GB, coherente con un rango LoRA de bajo rango sobre un transformer de 4B parametros.

El objetivo del proyecto es la investigacion sobre "entrenamiento de personaje" (open character training): replicar la metodologia de Maiya et al. 2025 para que un LLM mantenga de forma estable la voz, el tono y el estilo de un personaje concreto sin un system prompt explicito. El adaptador esta disenado para inferencia con prompt de sistema vacio y con el modo de razonamiento desactivado, de modo que la persona emerge de los pesos y no de instrucciones en contexto.

La relevancia actual es doble: por un lado demuestra una tecnica reproducible (DPO constitucional seguido de SFT introspeccivo) para fijar personalidad en modelos pequenos; por otro, se construye sobre un modelo base "abliterated" y "uncensored", es decir, con las capas de rechazo eliminadas, lo que condiciona fuertemente su comportamiento en produccion y sus implicaciones eticas y de seguridad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only Qwen3.5 de 4B |
| Parametros totales | no disponible (adaptador de ~0,1 GB; el modelo base es de 4B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base Qwen3.5-4B) |
| Tipos de cuantizacion | QLoRA 4-bit NF4 con compute en bfloat16 en el ejemplo de uso; cuantizaciones del base no especificadas |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se entrena en dos etapas sobre el modelo base abliterated (Qwen3.5-4B, HauhauCS Aggressive en BF16 safetensors, con un 99,5% de ASR en HarmBench y una divergencia KL de 0,0217 respecto al modelo original segun la model card). La etapa 1 aplica DPO constitucional con un termino NLL ponderado a 0,5x, reutilizando de forma controlada y emparejada el conjunto de pares `oct_dpo_pairs_pinkie_qwen4.jsonl` generado con qwen/qwen4-35b-a3b en OpenRouter, con recuperacion RAG sobre el canon del personaje (top-3), beta=0,1, learning rate 1,5e-4, 2 epocas y batch efectivo de 8. La etapa 2 realiza un SFT introspeccivo sobre ensayos on-policy generados por el propio modelo abliterated y auto-charlas del "Mirror-Pool", con learning rate 1,0e-4, 3 epocas, batch efectivo de 8, guardado cada 20 pasos y perdida aplicada solo a los tokens del asistente, con saneado de bucles.

La innovacion metodologica reside en la combinacion de DPO constitucional con SFT introspeccivo para fijar persona sin system prompt, y en el uso de un modelo base previamente "abliterated" para eliminar el sesgo de rechazo antes de inyectar el personaje. El adaptador se infiere con `enable_thinking=False` y sin prompt de sistema; el ejemplo de la model card emplea `AutoModelForImageTextToText`, lo que sugiere que el modelo base podria soportar entrada multimodal, aunque no se detalla.

## Capacidades

- Generacion de texto conversacional manteniendo la voz y el estilo del personaje Pinkie Pie sin system prompt.
- Razonamiento y generacion de codigo heredados del modelo base Qwen3.5-4B (ejemplo de recursion en Python en la model card).
- Modo de inferencia con razonamiento desactivado (`enable_thinking=False`); no se documenta soporte de thinking mode activo.
- Posible soporte multimodal heredado del base (la carga usa `AutoModelForImageTextToText`), no confirmado.
- Soporte de tool calling y function calling: no documentado en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingues: no documentadas.
- Comportamiento "uncensored" por construccion sobre un base abliterated.

## Casos de uso

- Investigacion sobre entrenamiento de personajes: el adaptador sirve como referencia reproducible de la metodologia de Maiya et al. 2025, con hiperparametros y pipeline documentados en el repositorio del autor, para comparar variantes (abliterated vs. no abliterated, distintas seeds).
- Desarrollo de personajes conversacionales en videojuegos o experiencias interactivas: al no requerir system prompt, reduce el coste en tokens por turno y simplifica el pipeline de inferencia en entornos con contexto limitado.
- Creacion de contenido narrativo y roleplay: el modelo puede generar dialogos en la voz del personaje para guiones, fan fiction o prototipos de narrativa interactiva.
- Evaluacion de tecnicas de alineacion y seguridad: al partir de un base abliterated con alto ASR en HarmBench, es un banco de pruebas para estudiar como la persona inyectada modula (o no) la tasa de rechazo.
- Experimentos academicos de DPO y SFT: el par de etapas (DPO constitucional + SFT introspeccivo) permite estudiar la contribucion de cada fase al anclaje de estilo.
- Prototipado rapido en hardware de consumo: un adaptador LoRA de 0,1 GB sobre un base de 4B cuantizado a 4-bit puede ejecutarse en GPUs de gama media, lo que facilita iteracion rapida en investigacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente "Evaluation pending — will be updated upon completion".

## Requisitos de hardware

- VRAM estimada: el adaptador LoRA ocupa ~0,1 GB; el modelo base de 4B en 4-bit NF4 requiere aproximadamente 3-4 GB de VRAM, mas overhead de activaciones y KV cache.
- GPU recomendadas: RTX 3060 12 GB, RTX 4070, RTX 4090 para inferencia local; A100/H100 solo si se requiere throughput alto o se sirve en BF16.
- Cabe en GPU de consumo: si, en tarjetas con 6-8 GB o mas usando cuantizacion 4-bit.
- Opciones de despliegue: transformers + PEFT (documentado en la model card); vLLM, llama.cpp, Ollama o TGI requeririan fusionar el adaptador con el base o soporte especifico de LoRA, no documentado.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Pinkie Pie Persona Adapter (este) | LoRA sobre 4B | no disponible | Adaptador PEFT | Apache 2.0 | HF, 0 descargas |
| Modelo base DreamFast/Qwen3.5-4B-Uncensored | 4B | no disponible | Modelo completo | no disponible | HF |
| Adaptadores de personaje genericos (p. ej. CharacterGLM, SillyTavern presets) | variable | variable | Prompting o fine-tuning | variable | no disponible |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo base "abliterated" y "uncensored": se ha eliminado la capa de rechazo, lo que implica un riesgo elevado de generar contenido danino, ofensivo o inseguro; no es apto para produccion sin filtros externos.
- La model card reporta un 99,5% de ASR en HarmBench para el base, lo que confirma la practica ausencia de salvaguardas.
- Riesgo de alucinacion inherente a un modelo de 4B, agravado por el estilo de personaje y la ausencia de evaluacion publicada.
- Sin benchmarks ni evaluacion de calidad de la persona: no hay evidencia cuantitativa de que el adaptador mantenga el personaje de forma estable.
- Idiomas soportados no documentados; el entrenamiento parece centrado en ingles.
- No se documenta soporte de tool calling, agentes ni contexto largo mas alla del heredado del base.
- Licencia Apache 2.0 declarada, pero conviene verificar la licencia del modelo base y de los datos de entrenamiento (pares DPO generados con un modelo de terceros) antes de uso comercial.
- Solo 0 descargas y 0 likes: sin validacion por parte de la comunidad; creado y actualizado el mismo dia (2026-12-14).
- El adaptador requiere cargar el modelo base completo; no es autonomo.

## Enlaces

- Hugging Face: https://huggingface.co/BurnyCoder/pinkie-pie-qwen35-4b-m1-oct-abliterated-seed42
- Modelo base: https://huggingface.co/DreamFast/Qwen3.5-4B-Uncensored-HauhauCS-Aggressive-Safetensor-Benchmark
- Codigo y paper del autor: https://github.com/BurnyCoder/training-persona-into-llm
- Coleccion Persona LLM Research: https://huggingface.co/collections/BurnyCoder/pinkie-pie-persona-llm-6b1c247371b3962897e6536a
