# divinetribe/Huihui-gemma-4-31B-it-abliterated-4bit-mlx

## Resumen

Huihui-gemma-4-31B-it-abliterated-4bit-mlx es una conversión cuantizada a 4 bits en formato MLX del modelo Huihui-gemma-4-31B-it-abliterated, que a su vez es una versión "abliterated" (sin la dirección de rechazo) del Gemma 4 31B Instruct de Google. El modelo lo publica el usuario divinetribe en Hugging Face, mientras que la abliteración original la realiza huihui-ai. Resuelve el problema de ejecutar un modelo de 31B parámetros de forma local en Apple Silicon sin depender de la nube ni de APIs externas.

La relevancia actual radica en que permite desplegar un modelo grande (30.697.345.280 parámetros reales según safetensors) en un MacBook con 32 GB de RAM unificada, ocupando 17,3 GB en disco en 4 shards. La cuantización es afín de 4 bits con group size 64, realizada con `mlx_lm.convert`, y el formato es safetensors MLX (no GGUF, no llama.cpp).

La característica definitoria es la abliteración: la dirección de rechazo se ha ortogonalizado fuera de los pesos, de modo que el modelo responde a instrucciones que un modelo instruct estándar declinaría, manteniendo coherencia en tareas ordinarias. Es un modelo sin censura, orientado a generación de texto y conversación, con licencia Apache 2.0 y soporte declarado únicamente para inglés.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Gemma 4 (transformer decoder-only, según familia Gemma) |
| Parámetros totales | 30.697.345.280 |
| Parámetros activos | no disponible (no es MoE según la información) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | 4-bit afín, group size 64 (MLX); el repo base ofrece otras cuantizaciones no detalladas |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors MLX (4 shards, 17,3 GB); no GGUF |

## Arquitectura y entrenamiento

La arquitectura corresponde a la familia Gemma 4 de Google, un transformer decoder-only. El modelo original es Gemma 4 31B Instruct, afinado por instrucciones; sobre él, huihui-ai aplicó abliteración, una técnica que identifica la dirección de activación asociada al rechazo y la elimina (ortogonaliza) de los pesos, de modo que el modelo deja de activar respuestas de negativa ante ciertas peticiones. La información disponible no detalla el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base.

La aportación de este repositorio concreto es la conversión a MLX: cuantización afín de 4 bits con group size 64 mediante `mlx_lm.convert`, empaquetada en safetensors MLX para ejecución nativa en Apple Silicon (M1 a M5). No se documentan innovaciones adicionales como decodificación especulativa o atención lineal; la información no está disponible.

## Capacidades

- Generación de texto y conversación multi-turno en inglés.
- Razonamiento general y tareas instruct (heredadas de Gemma 4 31B Instruct).
- Respuesta a instrucciones que un modelo instruct estándar rechazaría, gracias a la abliteración.
- Carga mediante `mlx_lm`, LM Studio y cualquier herramienta compatible con modelos MLX.
- Ejecución totalmente local y on-device en Apple Silicon, sin API ni clave.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no documentado explícitamente, aunque el modelo se integra en el proyecto Claude Code Local como uno de los modelos candidatos para tareas de agente.
- Capacidades multilingües: limitadas al inglés según la model card.
- Capacidades especiales (visión, audio, thinking mode): no disponibles en la información.

## Casos de uso

- Asistencia de código local en Mac: el modelo se integra en Claude Code Local, un servidor nativo MLX con API de Anthropic, permitiendo ejecutar un agente de código 100 % on-device en un MacBook con 32 GB de RAM.
- Conversación sin restricciones para investigación: útil para estudiar comportamiento de modelos sin la capa de rechazo, evaluar sesgos y analizar respuestas ante prompts sensibles en entornos controlados.
- Prototipado de aplicaciones de texto en local: desarrolladores que quieran iterar sobre prompts y flujos conversacionales sin coste de API ni latencia de red, usando `mlx_lm.generate` o LM Studio.
- Evaluación comparativa de cuantizaciones: sirve como referencia para medir la pérdida de calidad de una cuantización 4-bit MLX frente al modelo base de 31B en tareas de razonamiento y generación.
- Generación de contenido en inglés para pipelines internos: resúmenes, reescritura y borradores donde se requiera un modelo grande sin dependencia de servicios externos.
- Experimentación con agentes locales: al integrarse en el leaderboard Agent-12 de tareas reales de agente, permite comparar su rendimiento como agente frente a otros modelos locales en el mismo hardware.
- Docencia y demos de IA local: ejecutar un modelo de 31B en un portátil Apple para mostrar inferencia on-device sin infraestructura de GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/RAM unificada: 32 GB recomendados; 24 GB suficientes para contextos cortos.
- Tamaño en disco: 17,3 GB en 4 shards.
- GPU: no requiere GPU dedicada; se ejecuta en Apple Silicon (M1, M2, M3, M4, M5) mediante Metal y MLX.
- Cabe en consumer hardware: sí, en Mac con 32 GB de memoria unificada (y 24 GB para contextos cortos).
- Opciones de despliegue: `mlx-lm` (CLI y API Python), LM Studio y cualquier herramienta que lea modelos MLX. No compatible con llama.cpp, GGUF, vLLM ni TGI según la información.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Huihui-gemma-4-31B-it-abliterated-4bit-mlx (este) | 30,7B | no disponible | MLX safetensors 4-bit | Apache 2.0 | Abliterated, solo Apple Silicon, inglés |
| huihui-ai/Huihui-gemma-4-31B-it-abliterated | 31B (aprox.) | no disponible | safetensors (base) | Apache 2.0 | Mismo modelo sin cuantizar MLX; requiere más memoria |
| google/gemma-4-31b-it | 31B (aprox.) | no disponible | safetensors | Términos Gemma | Modelo instruct original con rechazo activo |
| Llama 3.3 70B (MLX, colección divinetribe) | 70B | no disponible | MLX | Llama license | Alternativa mayor de la misma colección; más RAM necesaria |

## Limitaciones y advertencias

- Modelo sin censura: la abliteración elimina la dirección de rechazo, por lo que puede generar contenido que un modelo estándar declinaría; el usuario es responsable del uso y del cumplimiento legal.
- Solo inglés: la model card declara únicamente `en`; el rendimiento en castellano no está garantizado.
- Riesgo de alucinación: inherente a los modelos generativos; la cuantización 4-bit puede agravar la degradación en tareas de precisión.
- Pérdida por cuantización: la conversión afín de 4 bits con group size 64 introduce degradación respecto al modelo base de 31B, no cuantificada en la información.
- Sesgos: no documentados en la información; el modelo base Gemma puede arrastrar sesgos de sus datos de entrenamiento.
- Restricciones de licencia: se declara Apache 2.0, pero el modelo base es Gemma de Google, cuyos términos pueden imponer condiciones adicionales al uso comercial; conviene verificar la licencia del modelo original.
- Plataforma: exclusivo de Apple Silicon y MLX; no ejecutable en GPU NVIDIA ni mediante llama.cpp, GGUF, vLLM o TGI.
- Memoria: requiere 32 GB de RAM unificada recomendados; en 24 GB solo funciona con contextos cortos.
- Longitud de contexto no documentada: limita la planificación de cargas con prompts largos.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/divinetribe/Huihui-gemma-4-31B-it-abliterated-4bit-mlx
- Modelo base abliterated: https://huggingface.co/huihui-ai/Huihui-gemma-4-31B-it-abliterated
- Modelo original: google/gemma-4-31b-it (referenciado en la model card)
- Colección Abliterated MLX for Apple Silicon: https://huggingface.co/collections/divinetribe/abliterated-mlx-for-apple-silicon
- Perfil del autor en Hugging Face: https://huggingface.co/divinetribe
- Repositorio Claude Code Local: https://github.com/nicedreamzapp/claude-code-local
- Perfil GitHub del autor: https://github.com/nicedreamzapp
- Leaderboard Agent-12: https://nicedreamzapp.github.io/agent12/
- GitHub Sponsors: https://github.com/sponsors/nicedreamzapp
