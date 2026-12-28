# divinetribe/Huihui-Qwen3-8B-abliterated-v2-4bit-mlx

## Resumen

Huihui-Qwen3-8B-abliterated-v2-4bit-mlx es una cuantización en 4 bits con formato MLX de Huihui-Qwen3-8B-abliterated-v2, una variante "abliterated" del Qwen3-8B de Alibaba. La abliteración (eliminación ortogonal de la dirección de rechazo en los pesos) la realiza huihui-ai; la conversión a MLX 4 bits la publica el usuario divinetribe. El resultado es un modelo de 8.000 millones de parámetros que responde a instrucciones que un modelo instruct estándar rechazaría, manteniendo coherencia en tareas ordinarias.

La relevancia de esta ficha es práctica: ocupa 4,6 GB en disco y está pensada para ejecutarse íntegramente en Apple Silicon (M1 a M5) mediante `mlx-lm`, LM Studio o cualquier runtime compatible con MLX. No requiere GPU dedicada ni servicios en la nube. La arquitectura subyacente es Qwen3 con 36 capas, y el repositorio declara licencia Apache 2.0 heredada del modelo base Qwen/Qwen3-8B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3 (transformer denso, 36 capas) |
| Parametros totales | 8B (según nombre del modelo y model card; no verificado en el recuento) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | 4-bit affine, group size 64 (via `mlx_lm.convert`) |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (no GGUF, no llama.cpp) |

Otros datos del repositorio: tamaño en disco de 4,6 GB, librería `mlx`, pipeline `text-generation`, 2.538 descargas y 1 like en el momento de la consulta.

## Arquitectura y entrenamiento

El modelo es un Qwen3-8B denso de 36 capas, adaptado por huihui-ai mediante abliteración: se calcula la dirección de rechazo en el espacio de activaciones y se ortogonaliza fuera de los pesos, de modo que el modelo pierde la tendencia a rechazar peticiones sin reentrenar. Sobre esa variante, divinetribe aplica `mlx_lm.convert` con cuantización 4-bit affine de group size 64, produciendo pesos safetensors en formato MLX.

No se proporciona información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base Qwen3-8B dentro de la información disponible. Tampoco se documentan innovaciones específicas de decodificación especulativa ni atención lineal en los materiales consultados.

## Capacidades

- Generación de texto y conversación multi-turno en inglés.
- Respuesta a instrucciones que un modelo instruct estándar rechazaría (comportamiento "uncensored" derivado de la abliteración).
- Razonamiento y generación de código en la medida en que lo soporta el Qwen3-8B base; la model card no detalla capacidades específicas de tool calling ni de agentes.
- Integración con `mlx-lm`, LM Studio y runtimes MLX mediante API de Python o CLI.
- Capacidades multilingües limitadas al inglés según el campo `language` del repositorio.
- No se documentan capacidades de visión, audio ni modo thinking en la información proporcionada.

## Casos de uso

- Inferencia local en MacBook: el modelo carga con `mlx_lm` en equipos con 16 GB de RAM unificada, permitiendo uso sin conexión y sin API key para prototipos personales.
- Agente local en Apple Silicon: forma parte de la colección Claude Code Local, donde se usa como "fighter" en un servidor MLX con API de Anthropic ejecutado 100% en local.
- Investigación sobre alineación y seguridad: permite estudiar cómo se comporta un modelo tras eliminar la dirección de rechazo frente a un instruct convencional.
- Evaluación comparativa de cuantizaciones: sirve para medir la degradación de calidad del Qwen3-8B original al pasar a 4 bits MLX.
- Generación de texto creativo sin filtros: escenarios donde el modelo base rechazaría contenido y el desarrollador necesita control total sobre las respuestas.
- Benchmarking de hardware Apple Silicon: con 4,6 GB en disco y 36 capas, es una carga reproducible para medir throughput de MLX en M1 a M5.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- RAM recomendada: 16 GB unificada en Mac ("comfortable on a 16 GB Mac" según la model card).
- Tamaño en disco: 4,6 GB.
- GPU compatibles: Apple Silicon M1, M2, M3, M4 y M5 (ejecución totalmente on-device). No requiere GPU NVIDIA ni CUDA.
- No cabe en GPU consumer NVIDIA mediante este formato; para esas GPUs habría que usar la variante original en GGUF o safetensors.
- Opciones de despliegue: `mlx-lm` (CLI y librería Python), LM Studio y cualquier runtime que lea modelos MLX.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Huihui-Qwen3-8B-abliterated-v2-4bit-mlx | 8B | no disponible | MLX 4-bit | Apache 2.0 | Hugging Face, 2.538 descargas |
| huihui-ai/Huihui-Qwen3-8B-abliterated-v2 | 8B | no disponible | safetensors (base sin cuantizar) | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-8B | 8B | no disponible | safetensors | Apache 2.0 | Hugging Face |

La diferencia principal entre estas tres variantes es el formato y la abliteración: la versión de divinetribe está optimizada para Apple Silicon en 4 bits, la de huihui-ai es la abliterada sin cuantización específica de MLX y la de Qwen es el modelo original con alineación estándar. Los datos de contexto y benchmarks de las tres no están disponibles en la información proporcionada.

## Limitaciones y advertencias

- El modelo es "uncensored": no aplica los rechazos del Qwen3-8B original, por lo que el usuario asume la responsabilidad del uso y del cumplimiento legal.
- Riesgo de alucinación presente, como en cualquier modelo de 8B; la abliteración puede aumentar la tendencia a responder con confianza ante preguntas sensibles.
- Idiomas soportados limitados al inglés según el repositorio, aunque el modelo base Qwen3 tiene capacidades multilingües que no se documentan aquí.
- Licencia Apache 2.0 heredada del modelo base; conviene revisar los términos de Qwen3-8B si se utiliza en producción.
- Al ser una conversión no oficial del modelo abliterado, no hay garantías de soporte por parte del autor original ni de huihui-ai en este repositorio concreto.
- Requiere hardware Apple Silicon; no es utilizable en GPUs NVIDIA ni en CPU convencional sin conversión adicional.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/divinetribe/Huihui-Qwen3-8B-abliterated-v2-4bit-mlx
- Modelo base abliterado: https://huggingface.co/huihui-ai/Huihui-Qwen3-8B-abliterated-v2
- Modelo base original: https://huggingface.co/Qwen/Qwen3-8B
- Colección Abliterated MLX for Apple Silicon: https://huggingface.co/collections/divinetribe/text-abliterated-mlx-apple-silicon-6a7ecb045065b03333496ccd
- Perfil del autor en Hugging Face: https://huggingface.co/divinetribe
- Repositorio Claude Code Local: https://github.com/nicedreamzapp/claude-code-local
- Leaderboard local de agentes: https://nicedreamzapp.github.io/agent12/
- Perfil GitHub del autor: https://github.com/nicedreamzapp
- GitHub Sponsors: https://github.com/sponsors/nicedreamzapp
