# 96kevinli29/DeepSeek-Math-7B-Long-CoT-SFT

## Resumen

DeepSeek-Math-7B-Long-CoT-SFT es un checkpoint de ajuste supervisado (SFT) de parámetros completos construido sobre deepseek-ai/deepseek-math-7b-base, el modelo base de 7B parámetros publicado por DeepSeek en el marco del proyecto DeepSeekMath. Lo desarrolla el autor 96kevinli29 junto con la Sea-Fill Community, y su objetivo es convertir un modelo base matemático en un modelo conversacional capaz de producir razonamiento de cadena de pensamiento (chain-of-thought) en formato de etiquetas think antes de emitir una respuesta final encerrada en \boxed{}.

El entrenamiento consistió en tres épocas de SFT sobre 90.000 soluciones matemáticas: 30.371 trazas largas de razonamiento procedentes de OpenR1-Math-220k (filtradas para encajar en 3.900 tokens) y 59.829 soluciones de competiciones AMC/AIME de NuminaMath-CoT envueltas en el mismo formato de etiquetas think. El resultado es un modelo de 6.910.365.696 parámetros en safetensors, con contexto de 4.096 tokens y licencia DeepSeek.

Es relevante porque ofrece una alternativa de otra familia (DeepSeek en lugar de Qwen) a los checkpoints de SFT matemático que el mismo autor publica para Qwen3, lo que permite comparar el efecto del formato de razonamiento largo entre arquitecturas distintas. No obstante, se trata de un checkpoint de investigación: la model card no reporta ninguna evaluación cuantitativa y el propio autor advierte que dos tercios de los datos de entrenamiento son soluciones convencionales cortas envueltas como razonamiento, no trazas largas genuinas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (familia LLaMA), decoder-only |
| Parametros totales | 6.910.365.696 (~6,9B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 4.096 tokens |
| Tipos de cuantizacion | No disponible en la informacion proporcionada (el repo distribuye safetensors; al ser arquitectura LLaMA es compatible con GGUF/AWQ/GPTQ mediante herramientas externas) |
| Idiomas soportados | Ingles (segun la model card y los tags) |
| Licencia | DeepSeek (license: other, license_name: deepseek) |
| Formato de pesos | safetensors (repo de 13,8 GB) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de deepseek-math-7b-base, un transformer causal decoder-only de la familia LLaMA con aproximadamente 6,9B parámetros y contexto nativo de 4.096 tokens. Sobre esa base se aplicó un ajuste supervisado de parámetros completos durante tres épocas, usando FSDP y el framework verl sobre el clúster MeluXina de LuxProvide. El código de entrenamiento está publicado en el repositorio base-model-sft-verl del autor.

Los datos de entrenamiento son un híbrido de dos fuentes condicionado por la ventana de contexto: 30.371 trazas de razonamiento largo de OpenR1-Math-220k que caben en 3.900 tokens, y 59.829 soluciones de AMC/AIME de NuminaMath-CoT reformateadas con las etiquetas think seguidas de la respuesta en \boxed{}. No hubo etapa de RL ni de preferencias (DPO/RLHF); es exclusivamente SFT. La innovación principal es la unificación del formato de salida: todas las respuestas siguen el patrón User/Assistant con etiquetas think para el razonamiento y respuesta final en caja, lo que facilita el parseo automático de la solución. El repositorio incluye la plantilla de chat empleada en el entrenamiento.

## Capacidades

- Generación de texto y razonamiento matemático paso a paso mediante etiquetas think antes de la respuesta final.
- Resolución de problemas de competición (estilo AMC/AIME) y problemas aritméticos y algebraicos con respuesta en \boxed{}.
- Formato conversacional de un turno con plantilla de chat incluida (User/Assistant).
- Parseo estructurado de la respuesta final gracias al uso consistente de \boxed{}.
- Generación con muestreo (temperatura 0,7 en el ejemplo de la model card) para diversificar trazas de razonamiento.
- No dispone de tool calling ni function calling documentado.
- No dispone de capacidades de agente ni de razonamiento multi-paso con herramientas.
- No dispone de visión, audio ni modo thinking separado del texto generado.
- Capacidades multilingües limitadas al inglés según la model card.

## Casos de uso

- Generación de datos sintéticos de razonamiento matemático: el modelo produce trazas con etiquetas think y respuesta en caja que pueden filtrarse y reutilizarse para entrenar o destilar modelos mayores, gracias a su formato de salida consistente y parseable.
- Evaluación comparativa entre familias de modelos: al ser el equivalente DeepSeek de los checkpoints Qwen3-SFT-Math del mismo autor, sirve para estudiar cómo interactúa el formato de CoT largo con arquitecturas distintas en tareas de competición.
- Asistente de resolución de problemas para estudiantes avanzados: con contexto de 4.096 tokens puede alojar enunciados de AMC/AIME y generar una solución paso a paso en un solo turno.
- Prototipado de pipelines de verificación matemática: la respuesta final delimitada en \boxed{} permite extraerla automáticamente y compararla con soluciones de referencia en un sistema de corrección automática.
- Investigación sobre SFT de parámetros completos: el checkpoint y el código de entrenamiento (verl + FSDP) sirven como referencia reproducible para estudiar el efecto de tres épocas de SFT sobre un modelo base matemático.
- Fine-tuning posterior específico de dominio: al ser un checkpoint SFT sobre una base abierta de 7B, puede servir de punto de partida para ajustes adicionales en subáreas matemáticas concretas con recursos de una sola GPU de 24 GB en cuantización de 4 bits.
- Despliegue de bajo coste en entornos educativos: su tamaño de 6,9B permite servirlo en infraestructura modesta (una RTX 4090 o una A10) para demos interactivas de resolución de problemas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que no se reporta ninguna evaluación y que el checkpoint tiene estatus de investigación.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 14 GB solo para pesos, más overhead de activaciones y KV cache; en la práctica unos 16-18 GB para contexto completo de 4.096 tokens.
- VRAM estimada en cuantización de 8 bits: unos 7-8 GB de pesos, ~10 GB en total.
- VRAM estimada en cuantización de 4 bits (GPTQ/AWQ/GGUF Q4): unos 4-5 GB de pesos, ~6-7 GB en total.
- GPU recomendadas: A100 40/80 GB o H100 para servir en FP16 con alto throughput; L40S o A10G para producción en FP16 con un solo dispositivo; RTX 4090 (24 GB) para FP16 en local.
- Cabe en GPU de consumo: sí, en RTX 4090/3090 (24 GB) en FP16, y en RTX 4080/4070 Ti (12-16 GB) o incluso 8 GB con cuantización de 4 bits.
- Opciones de despliegue: transformers (soporte nativo, text-generation-inference y endpoints_compatible según los tags), vLLM, TGI, llama.cpp/Ollama previa conversión a GGUF. FriendliAI ofrece despliegue gestionado según los resultados de búsqueda.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Entrenamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-Math-7B-Long-CoT-SFT | ~6,9B | 4.096 | SFT (3 epocas, 90K ejemplos) sobre deepseek-math-7b-base | DeepSeek | Hugging Face, 124 descargas |
| deepseek-ai/deepseek-math-7b-instruct | ~7B | 4.096 (no confirmado en la informacion) | SFT + RL sobre la misma base | DeepSeek | Hugging Face (oficial) |
| deepseek-ai/deepseek-math-7b-rl | ~7B | 4.096 (no confirmado en la informacion) | RL sobre la misma base | DeepSeek | Hugging Face (oficial) |
| Qwen3-4B-SFT-Math (mismo autor) | ~4B | No disponible | SFT matematico sobre Qwen3-4B | No disponible | Hugging Face |
| Qwen3-8B-SFT (SeaFill2025) | ~8B | No disponible | SFT matematico sobre Qwen3-8B | No disponible | Hugging Face |

## Limitaciones y advertencias

- Ventana de contexto de solo 4.096 tokens; prompt y respuesta deben caber juntos en ese límite, lo que restringe las trazas de razonamiento a unos 3.000 tokens de salida en la práctica.
- Dos tercios de los datos de entrenamiento son soluciones convencionales cortas envueltas como razonamiento, no trazas largas genuinas; el modelo puede producir cadenas de pensamiento más superficiales de lo que sugiere el nombre.
- Solo SFT, sin etapa de RL ni de preferencias; no se ha verificado su precisión en benchmarks, por lo que no hay garantía de calidad frente a los checkpoints oficiales RL/instruct de DeepSeekMath.
- Entrenado exclusivamente en inglés; el rendimiento en castellano u otros idiomas no está evaluado y probablemente sea deficiente.
- Riesgo de alucinación matemática: sin evaluación publicada, no hay evidencia de que las respuestas en \boxed{} sean correctas con una tasa conocida.
- Licencia DeepSeek (license: other): el uso comercial está sujeto a los términos del modelo base, que deben revisarse antes de desplegarlo en producción.
- Checkpoint de investigación con 0 likes y 124 descargas; no hay garantía de mantenimiento ni de soporte por parte del autor.
- No soporta tool calling ni agentes, lo que limita su integración en pipelines que requieran verificación externa o ejecución de código.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/96kevinli29/DeepSeek-Math-7B-Long-CoT-SFT
- Modelo base: https://huggingface.co/deepseek-ai/deepseek-math-7b-base
- Repositorio oficial DeepSeek-Math: https://github.com/deepseek-ai/DeepSeek-Math
- Licencia del modelo DeepSeek: https://github.com/deepseek-ai/DeepSeek-Math/blob/main/LICENSE-MODEL
- Colección DeepSeek-Math en Hugging Face: https://huggingface.co/collections/deepseek-ai/deepseek-math
- Código de entrenamiento del autor: https://github.com/96kevinli29/base-model-sft-verl
- Framework verl: https://github.com/volcengine/verl
- Dataset OpenR1-Math-220k: https://huggingface.co/datasets/open-r1/OpenR1-Math-220k
- Dataset NuminaMath-CoT: https://huggingface.co/datasets/AI-MO/NuminaMath-CoT
- Checkpoint hermano Qwen3-4B-SFT-Math: https://huggingface.co/96kevinli29/Qwen3-4B-SFT-Math
- Checkpoint hermano Qwen3-8B-SFT: https://huggingface.co/SeaFill2025/Qwen3-8B-SFT
- Comunidad Sea-Fill: https://huggingface.co/SeaFill2025
- Página de despliegue en FriendliAI: https://friendli.ai/models/96kevinli29/DeepSeek-Math-7B-Long-CoT-SFT
- Documentación del modelo base en DeepWiki: https://deepwiki.com/deepseek-ai/DeepSeek-Math/2.2-base-model
