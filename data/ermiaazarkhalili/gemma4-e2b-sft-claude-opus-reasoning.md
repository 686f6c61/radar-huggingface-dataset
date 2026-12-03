# ermiaazarkhalili/Gemma4-E2B-SFT-Claude-Opus-Reasoning

## Resumen

Gemma4-E2B-SFT-Claude-Opus-Reasoning es un ajuste fino del modelo multimodal `google/gemma-4-E2B-it` realizado por el usuario independiente ermiaazarkhalili. El entrenamiento emplea QLoRA con `SFTTrainer` de TRL sobre el dataset `ermiaazarkhalili/claude-reasoning-distillation`, compuesto por conversaciones cuyos turnos del asistente, junto con el razonamiento previo, fueron generados por Claude. El objetivo es destilar un formato de razonamiento explícito (etiquetas think) en un modelo pequeno de la familia Gemma 4.

El checkpoint completo pesa 5.104.297.539 parametros segun los safetensors y ocupa 10,3 GB en el repositorio. Se distribuye bajo licencia Apache 2.0, aunque el modelo base remite a la licencia de Gemma 4 de Google. El pipeline declarado es any-to-any, heredado del modelo base multimodal, pero el ajuste LoRA se aplico unicamente sobre el modelo de lenguaje y con datos de texto: las torres de vision y audio conservan los pesos originales.

Es relevante para quienes buscan un modelo compacto con comportamiento de razonamiento estilo Claude y capacidad multimodal heredada, aunque el ajuste no refuerza las modalidades no textuales. El repositorio es de noviembre de 2026, acumula 41 descargas y 0 likes, y no incluye procesadores de imagen ni audio, solo el tokenizador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Gemma4ForConditionalGeneration) con torres de vision y audio; ajuste LoRA solo en el modelo de lenguaje |
| Parametros totales | 5.104.297.539 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (max_length de entrenamiento: 2048 tokens) |
| Tipos de cuantizacion | Entrenamiento en 4-bit nf4 con compute en bfloat16; pesos publicados en safetensors (sin GGUF disponible) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 (con license_link a la licencia de Gemma 4 de Google) |
| Formato de pesos | safetensors (checkpoint completo) y adaptador LoRA en la subcarpeta `adapter/` |
| Tamano del repositorio | 10,3 GB |
| Pipeline declarado | any-to-any |
| Modelo base | google/gemma-4-E2B-it |
| Dataset de entrenamiento | ermiaazarkhalili/claude-reasoning-distillation (config `sft`) |
| Tokens de fin de generacion | `<turn|>` (106) y `<eos>` (1) |

## Arquitectura y entrenamiento

El modelo parte de `Gemma4ForConditionalGeneration`, la arquitectura multimodal de Gemma 4 que combina un modelo de lenguaje con torres de vision y audio. El ajuste se realizo con QLoRA (4-bit nf4, compute en bfloat16) usando `SFTTrainer` de TRL, con rango LoRA 16, alpha 32, dropout 0,05 y una lista extensa de modulos objetivo que incluye proyecciones de atencion y MLP de multiples capas, ademas de proyecciones especificas del modelo multimodal (`embedding_projection`, `input_proj_linear`, `per_layer_projection`, `per_layer_input_gate`, `per_layer_model_projection`, `relative_k_proj`, `input_proj`). La perdida se calculo unicamente sobre el turno del asistente.

Los datos provienen de conversaciones generadas por Claude, con el razonamiento interno incluido en el turno del asistente. El formato de salida aprendido es: primero el razonamiento entre etiquetas think y despues la respuesta. El prompt de sistema mas frecuente en el entrenamiento, y que el autor recomienda usar tambien en inferencia, es "You are a helpful AI assistant.". No se especifican el numero total de tokens de entrenamiento, la composicion del dataset ni si hubo etapas adicionales de RLHF o DPO. El ajuste cubre solo texto; vision y audio no se entrenaron.

## Capacidades

- Generacion de texto con razonamiento explicito en formato de etiquetas think antes de la respuesta final.
- Razonamiento multi-paso destilado de trazas generadas por Claude.
- Capacidad multimodal heredada del modelo base (image-text-to-text y audio), aunque no reforzada por el ajuste.
- Soporte de conversaciones multi-turno mediante la plantilla de chat del tokenizador, con turno de sistema opcional.
- No hay evidencia en la informacion disponible de soporte de tool calling o function calling.
- No hay evidencia de modos de pensamiento configurables ni de decodificacion especulativa.
- Idiomas soportados no documentados; el entrenamiento se realizo presumiblemente en el idioma del dataset, no especificado.

## Casos de uso

- Generacion de respuestas con traza de razonamiento auditable: el modelo emite el razonamiento entre etiquetas think antes de la respuesta, lo que permite registrar y revisar el proceso en aplicaciones de soporte o analisis.
- Prototipado de asistentes conversacionales ligeros: con 5.100 millones de parametros puede desplegarse en una unica GPU consumer y sirve para validar flujos de chat multi-turno con la plantilla del tokenizador.
- Investigacion sobre destilacion de razonamiento: permite estudiar como se transfieren trazas de un modelo grande (Claude) a un modelo pequeno mediante SFT con QLoRA y comparar calidad frente al modelo base.
- Fine-tuning posterior sobre dominio especifico: al publicarse el adaptador LoRA en `adapter/`, es posible reutilizarlo o combinarlo con otros adaptadores para tareas concretas.
- Evaluacion de modelos multimodales pequenos: aunque el ajuste es textual, el checkpoint conserva las torres de vision y audio del base, util para comparar el efecto del SFT de texto sobre el comportamiento multimodal.
- Educacion y demostraciones: modelo de tamano contenido para ensenar tecnicas de QLoRA, formato de chat y evaluacion de razonamiento en entornos con recursos limitados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: en torno a 10-11 GB solo para pesos, mas overhead de activaciones y cache KV; el repositorio ocupa 10,3 GB.
- En cuantizacion de 8 bits cabria en GPUs de 12-16 GB; en 4 bits, en GPUs de 8-12 GB, aunque no se publican pesos GGUF y habria que cuantizar el checkpoint.
- GPU recomendadas: A100 o H100 para bfloat16 con contexto largo; RTX 4090 (24 GB) para bfloat16 con margen; RTX 4080/4070 Ti (16 GB) en 8 bits; RTX 3060/4060 (8-12 GB) solo en cuantizacion agresiva.
- Cabe en GPU consumer de gama alta en bfloat16 y en gama media con cuantizacion.
- Opciones de despliegue: transformers (libreria declarada), vLLM y TGI para serving; llama.cpp u Ollama requeririan conversion a GGUF no disponible en el repositorio.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Gemma4-E2B-SFT-Claude-Opus-Reasoning | 5.104.297.539 | no disponible (entrenamiento a 2048) | apache-2.0 | Ajuste QLoRA de razonamiento sobre Gemma 4 E2B; multimodal heredado |
| google/gemma-4-E2B-it (base) | no disponible en la informacion | no disponible | licencia Gemma 4 | Modelo base multimodal sin destilacion de razonamiento |
| Alternativas de ~5B con razonamiento | no disponible | no disponible | no disponible | No se dispone de datos verificables en la informacion proporcionada |

## Limitaciones y advertencias

- El ajuste se realizo solo sobre texto; las capacidades de vision y audio no fueron entrenadas y pueden degradarse o comportarse de forma inconsistente respecto al base.
- No se incluyen procesadores de imagen ni audio en el repositorio, solo el tokenizador, lo que complica el uso multimodal directo.
- Riesgo de alucinacion inherente a modelos de este tamano, agravado por la destilacion de trazas de razonamiento que pueden no ser fieles al proceso real.
- Ventana de entrenamiento de 2048 tokens; el contexto efectivo en inferencia no esta documentado y las respuestas largas pueden truncarse.
- Idiomas soportados no documentados; el rendimiento en castellano no esta verificado.
- La licencia declarada es Apache 2.0, pero el modelo base remite a la licencia de Gemma 4 de Google, que puede imponer restricciones adicionales al uso comercial; conviene revisar ambos textos.
- Modelo con 41 descargas y 0 likes: sin validacion comunitaria ni evaluaciones independientes.
- El dataset de destilacion no documenta su composicion ni el numero de ejemplos, lo que limita la reproducibilidad.
- No hay evidencia de soporte de tool calling ni de agentes multi-paso; no asumir estas capacidades en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ermiaazarkhalili/Gemma4-E2B-SFT-Claude-Opus-Reasoning
- Dataset de destilacion: https://huggingface.co/datasets/ermiaazarkhalili/claude-reasoning-distillation
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- Licencia de Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
