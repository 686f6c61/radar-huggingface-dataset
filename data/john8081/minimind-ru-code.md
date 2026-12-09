# John8081/minimind-ru-code

## Resumen

MiniMind-ru-code es una variante del proyecto MiniMind, una familia de modelos de lenguaje de escala reducida (decenas de millones de parámetros) cuyo objetivo es servir como material didáctico y de reproducción completa del ciclo de entrenamiento de un LLM desde cero. El modelo base MiniMind, desarrollado por el autor Jingyaogong, se distribuye bajo licencia Apache 2.0 y se entrena con un coste estimado de unos 3 yuanes y 2 horas en una única GPU NVIDIA 3090 para una época de SFT. La variante alojada en John8081/minimind-ru-code parece ser una adaptación orientada al ruso y al código, aunque la model card no detalla esa especialización.

La arquitectura de la línea principal (minimind-3) está alineada con el ecosistema Qwen3/Qwen3-MoE, con una versión densa de aproximadamente 64M de parámetros y una versión MoE de 198M con 64M activos, habiendo eliminado el diseño de shared expert. El repositorio ocupa 1,4 GB, lo que sugiere pesos en precisión completa o múltiples variantes, aunque el tamaño exacto de los parámetros de esta variante concreta no se especifica en la información disponible.

La relevancia de este modelo es fundamentalmente educativa: permite reproducir pretraining, SFT, LoRA, RLHF-DPO, RLAIF (PPO/GRPO/CISPO), tool use, agentic RL, razonamiento adaptativo y destilación con código PyTorch nativo, sin depender de abstracciones de terceros. No obstante, la información específica sobre esta variante ruso/código es muy limitada y no se han publicado benchmarks ni detalles de entrenamiento propios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso o MoE (alineado con Qwen3/Qwen3-MoE), implementación PyTorch nativa |
| Parametros totales | 64M (denso) o 198M (MoE) según la línea minimind-3; no especificado para esta variante |
| Parametros activos | 64M en la variante MoE (198M-A64M) |
| Longitud de contexto | No disponible (soporta extrapolación RoPE vía YaRN) |
| Tipos de cuantizacion | No disponible (compatible con llama.cpp, lo que permite cuantización GGUF) |
| Idiomas soportados | No disponibles (la variante sugiere ruso e inglés/código) |
| Licencia | Apache 2.0 (según el proyecto base MiniMind) |
| Formato de pesos | No disponible (repo de 1,4 GB; presumiblemente safetensors o binarios PyTorch) |

## Arquitectura y entrenamiento

La arquitectura sigue el diseño de la línea minimind-3, alineada con Qwen3/Qwen3-MoE. La versión densa ronda los 64M de parámetros y la versión MoE los 198M totales con 64M activos, sin shared expert. El proyecto implementa desde cero en PyTorch el tokenizer (con marcadores para tool_call, tool_response y etiquetas think), el pretraining, el SFT, LoRA, RLHF-DPO, RLAIF con PPO/GRPO/CISPO, tool use, agentic RL, razonamiento adaptativo y destilación. Se entrena con datos propios del proyecto (pretrain_t2t, sft_t2t, rlaif, agent_rl y agent_rl_math) y soporta entrenamiento en una o varias GPU con DDP y DeepSpeed.

No se dispone de información sobre el volumen de tokens de entrenamiento, la composición exacta del dataset de esta variante ni si se aplicaron técnicas de RLHF específicas para ruso o código. La model card menciona compatibilidad con transformers, trl, peft, llama.cpp, vLLM, Ollama y Llama-Factory, así como soporte de YaRN para extrapolación de contexto largo y un servidor compatible con la API de OpenAI que expone reasoning_content, tool_calls y open_thinking.

## Capacidades

- Generación de texto y razonamiento básico en un modelo de escala muy reducida.
- Generación de código (la variante se denomina "ru-code", aunque no se detalla el alcance).
- Soporte de tool calling y function calling mediante marcadores tool_call y tool_response.
- Soporte de agentes y razonamiento multi-paso vía agentic RL.
- Modo de razonamiento adaptativo controlado por etiquetas think y el flag open_thinking.
- Capacidades multilingües limitadas; la variante apunta a ruso, pero no se especifica cobertura.
- Compatibilidad con servidores OpenAI API (reasoning_content, tool_calls).
- No se mencionan capacidades de visión ni audio en esta variante (existen proyectos separados MiniMind-V y MiniMind-O).

## Casos de uso

- Docencia y reproducción de LLM: permite a estudiantes entrenar un modelo completo desde cero en una sola GPU consumer, siguiendo el ciclo pretraining-SFT-RLHF.
- Experimentación con tool calling: el tokenizer incluye marcadores nativos para tool_call y tool_response, lo que facilita prototipar agentes ligeros en local.
- Pruebas de pipelines de RL: al implementar PPO, GRPO y CISPO desde cero, sirve para validar configuraciones de RLAIF antes de escalar a modelos mayores.
- Desarrollo de asistentes de código en entornos con recursos limitados: la variante ru-code podría emplearse para autocompletado o generación de fragmentos cortos en ruso, aunque sin benchmarks que lo respalden.
- Integración en herramientas de chat locales: compatible con llama.cpp y Ollama, permite desplegar un chatbot mínimo en CPU o GPU de gama baja para demos.
- Evaluación de técnicas de cuantización y despliegue: su tamaño reducido permite comparar latencia y calidad entre vLLM, llama.cpp y Ollama con rapidez.
- Investigación en destilación: el proyecto incluye código de destilación, útil para estudiar cómo transferir conocimiento de modelos mayores a uno de 64M.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp16 para la variante densa de 64M; en torno a 0,5-1,5 GB para la MoE de 198M según cuantización.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es suficiente; el entrenamiento de referencia se hizo en una NVIDIA 3090.
- Cabe en GPU consumer y también en CPU mediante llama.cpp u Ollama.
- Opciones de despliegue: transformers, llama.cpp, vLLM, Ollama, Llama-Factory y servidor OpenAI-compatible incluido en el proyecto.
- Latencia y throughput: no disponibles; por el tamaño, se espera muy baja latencia en GPU consumer, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| MiniMind-ru-code (esta ficha) | 64M / 198M-A64M (línea base) | No disponible | Apache 2.0 (proyecto base) | Hugging Face |
| MiniMind-3 (original) | 64M denso / 198M-A64M MoE | No disponible | Apache 2.0 | Hugging Face, ModelScope |
| SmolLM-135M | 135M | 2K-8K según versión | Apache 2.0 | Hugging Face |
| Qwen2.5-0.5B | 500M | 32K | Apache 2.0 | Hugging Face |

La comparación con SmolLM y Qwen2.5-0.5B es orientativa por escala; no hay benchmarks de esta variante que permitan comparar rendimiento real.

## Limitaciones y advertencias

- Modelo de escala muy reducida (decenas de millones de parámetros): capacidad de razonamiento y conocimiento factual muy limitada frente a modelos de miles de millones.
- Riesgo elevado de alucinación y de respuestas incoherentes en tareas complejas.
- No hay información sobre sesgos específicos ni sobre la composición del dataset de esta variante.
- La especialización en ruso y código no está documentada con métricas; no debe asumirse calidad en producción.
- La licencia Apache 2.0 corresponde al proyecto base; la model card de esta variante no la declara explícitamente, por lo que conviene verificar antes de uso comercial.
- Contexto máximo no especificado; el soporte de YaRN es experimental.
- Sin descargas ni likes en el momento de la consulta, lo que indica ausencia de validación comunitaria.
- No apto para tareas críticas sin evaluación previa y sin benchmarks publicados.

## Enlaces

- Hugging Face: https://huggingface.co/John8081/minimind-ru-code
- Repositorio GitHub del proyecto base: https://github.com/jingyaogong/minimind
- Colección MiniMind en Hugging Face: https://huggingface.co/collections/jingyaogong/minimind-66caf8d999f5c7fa64f399e5
- Demo en ModelScope: https://www.modelscope.cn/studios/gongjy/MiniMind
- Vídeo de presentación: https://www.bilibili.com/video/BV12dHPeqE72
- Perfil ModelScope: https://www.modelscope.cn/profile/gongjy
- MiniMind-V (visión): https://github.com/jingyaogong/minimind-v
- MiniMind-O (omni): https://github.com/jingyaogong/minimind-o
