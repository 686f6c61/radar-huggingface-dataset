# divinetribe/Huihui-gemma-4-31B-it-abliterated-4bit-mlx

## Resumen

Huihui-gemma-4-31B-it-abliterated-4bit-mlx es una conversión cuantizada a 4 bits en formato MLX de Huihui-gemma-4-31B-it-abliterated, a su vez una versión "abliterada" (sin la dirección de rechazo) del Gemma 4 31B Instruct de Google. El modelo lo publica divinetribe y está pensado para ejecutarse íntegramente en Apple Silicon (M1 a M5), sin GPU dedicada ni conexión a la nube.

La relevancia de esta ficha radica en que combina tres cosas poco habituales: un modelo de 31B de parámetros, una cuantización de 4 bits que reduce el peso en disco a 17,3 GB, y una modificación de pesos que elimina los rechazos del modelo original. El resultado es un modelo local de gran tamaño, sin censura, orientado a generación de texto conversacional en inglés y ejecutable en un Mac con 32 GB de RAM unificada.

La arquitectura subyacente es Gemma 4 (transformer), con licencia Apache 2.0 y soporte exclusivo de inglés según los metadatos. No se dispone de información detallada sobre el entrenamiento original ni sobre benchmarks en la documentación proporcionada.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Gemma 4 (transformer) |
| Parámetros totales | 31B (según nombre del modelo; recuento no verificado) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | 4-bit affine, group size 64 (vía `mlx_lm.convert`) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (4 shards, 17,3 GB en disco) |

## Arquitectura y entrenamiento

El modelo base es Gemma 4 31B Instruct de Google, sobre el que huihui-ai aplicó una técnica de "abliteration": la dirección de rechazo se ortogonaliza fuera de los pesos, de modo que el modelo responde a instrucciones que un modelo instruct estándar rechazaría, manteniendo coherencia en tareas ordinarias. Esta modificación es obra de huihui-ai; divinetribe solo realiza la conversión a MLX.

La conversión a MLX se hizo con `mlx_lm.convert` aplicando cuantización affine de 4 bits con group size 64, lo que produce pesos en formato MLX safetensors repartidos en 4 shards. No se ha publicado información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo original. No hay innovaciones técnicas adicionales documentadas (ni decodificación especulativa, ni attention linear, ni modos de razonamiento).

## Capacidades

- Generación de texto conversacional en inglés, con plantilla de chat (`apply_chat_template`).
- Respuestas a instrucciones que un modelo instruct estándar rechazaría, gracias a la abliteración de pesos.
- Coherencia mantenida en tareas ordinarias según la model card.
- Ejecución local en Apple Silicon mediante `mlx-lm`, LM Studio y otras herramientas compatibles con MLX.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento extendido.
- Capacidad multilingüe limitada al inglés según los metadatos.

## Casos de uso

- Asistente conversacional local en Mac: el modelo se carga con `mlx-lm` o LM Studio y responde en local sin API key ni conexión, adecuado para flujos de trabajo privados en un Mac con 32 GB de RAM unificada.
- Agente local en Apple Silicon: la model card lo integra en el proyecto Claude Code Local, que expone una API compatible con Anthropic sobre MLX; el modelo actúa como "fighter" dentro de ese servidor local.
- Generación de texto sin restricciones de contenido: útil para investigación sobre comportamiento de modelos, red teaming y evaluación de sesgos, donde interesa un modelo que no rechace instrucciones.
- Prototipado de aplicaciones de chat offline: con la API de `mlx_lm.generate` o `load`/`generate` se puede integrar en scripts Python sin infraestructura de servidor.
- Evaluación comparativa de modelos locales: el leaderboard Agent-12 del autor permite comparar este modelo con otros en tareas de agente reales sobre el mismo hardware.
- Experimentación con cuantización MLX: sirve como referencia de cómo se comporta un 31B en 4 bits con group size 64 en memoria unificada de Apple Silicon.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye métricas de MMLU, HumanEval, GSM8K ni similares, ni datos de latencia o throughput.

## Requisitos de hardware

- VRAM/RAM estimada: 17,3 GB en disco (4 shards); la model card recomienda 32 GB de RAM unificada en Mac, con 24 GB suficiente para contextos cortos.
- GPU recomendadas: Apple Silicon M1, M2, M3, M4 y M5. No requiere GPU dedicada; no está pensado para CUDA.
- Cabe en consumer GPU: no aplica en el sentido habitual; está diseñado para Mac con memoria unificada, no para GPUs NVIDIA/AMD.
- Opciones de despliegue: `mlx-lm` (CLI y Python), LM Studio y cualquier herramienta que lea modelos MLX. No hay GGUF ni soporte para llama.cpp, vLLM o TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Huihui-gemma-4-31B-it-abliterated-4bit-mlx (este) | 31B (no verificado) | no disponible | MLX safetensors 4-bit | Apache 2.0 | Hugging Face, solo Apple Silicon |
| huihui-ai/Huihui-gemma-4-31B-it-abliterated | 31B (no verificado) | no disponible | safetensors (sin cuantizar) | Apache 2.0 | Hugging Face, modelo base de la conversión |
| google/gemma-4-31b-it | 31B (no verificado) | no disponible | safetensors | licencia de Gemma (no confirmada en la información) | Hugging Face, modelo original |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Modelo sin censura: la abliteración elimina los rechazos, por lo que puede generar contenido que un modelo instruct estándar declinaría. El usuario es responsable del uso y del cumplimiento de la licencia del modelo base y de la legislación aplicable.
- Riesgo de alucinación: no se han publicado evaluaciones de fidelidad; al ser un modelo abliterado, la coherencia puede degradarse en tareas sensibles.
- Idioma: solo inglés según los metadatos; no hay soporte multilingüe documentado.
- Contexto: la longitud de contexto no está disponible, lo que dificulta planificar aplicaciones con ventanas largas.
- Licencia: Apache 2.0 en este repo, pero la model card remite a la licencia del modelo base de Google; conviene verificar las condiciones de uso comercial del Gemma original antes de producción.
- Hardware: exclusivo de Apple Silicon; no es desplegable en GPUs NVIDIA ni en servidores Linux con CUDA.
- Recuento de parámetros no verificado: el tamaño de 31B proviene del nombre del modelo, no de un recuento confirmado.
- Sin soporte documentado de tool calling ni agentes multi-paso fuera del proyecto Claude Code Local.

## Enlaces

- Hugging Face: https://huggingface.co/divinetribe/Huihui-gemma-4-31B-it-abliterated-4bit-mlx
- Modelo base abliterado: https://huggingface.co/huihui-ai/Huihui-gemma-4-31B-it-abliterated
- Colección de modelos abliterados MLX: https://huggingface.co/collections/divinetribe/text-abliterated-mlx-apple-silicon-6a7ecb045065b03333496ccd
- Proyecto Claude Code Local: https://github.com/nicedreamzapp/claude-code-local
- Leaderboard Agent-12: https://nicedreamzapp.github.io/agent12/
- Perfil del autor en GitHub: https://github.com/nicedreamzapp
- Perfil del autor en Hugging Face: https://huggingface.co/divinetribe
