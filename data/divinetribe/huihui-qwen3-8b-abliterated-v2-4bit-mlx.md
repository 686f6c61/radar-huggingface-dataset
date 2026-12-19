# divinetribe/Huihui-Qwen3-8B-abliterated-v2-4bit-mlx

## Resumen

Huihui-Qwen3-8B-abliterated-v2-4bit-mlx es una conversión cuantizada a 4 bits en formato MLX del modelo abliterado `huihui-ai/Huihui-Qwen3-8B-abliterated-v2`, a su vez derivado de `Qwen/Qwen3-8B`. La publica el usuario `divinetribe` y está pensada para ejecutarse íntegramente en local sobre Apple Silicon (M1 a M5), sin GPU dedicada ni claves de API. El resultado ocupa 4,6 GB en disco y se carga cómodamente en equipos Mac con 16 GB de RAM unificada.

La "abliteración" consiste en ortogonalizar la dirección de rechazo de los pesos del modelo instruct original, de modo que responda a instrucciones que un modelo alineado rechazaría, manteniendo coherencia en tareas ordinarias. Es un modelo sin censura, con licencia Apache 2.0 heredada del base, y su relevancia radica en ofrecer inferencia privada y sin filtros en hardware de consumo Apple con una sola dependencia (`mlx-lm`).

Arquitectura Qwen3 de 36 capas, cuantización afín de 4 bits con grupo de 64, pesos en safetensors MLX y soporte de generación de texto conversacional en inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3 (transformer denso, 36 capas) |
| Parametros totales | 8B (según nombre del modelo base; recuento sin verificar) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit afín, group size 64 (MLX) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors MLX (no GGUF, no llama.cpp) |

## Arquitectura y entrenamiento

Se trata de un transformer denso de la familia Qwen3 con 36 capas, según indica la model card. El modelo original fue entrenado por Qwen; posteriormente `huihui-ai` aplicó la técnica de abliteración (ortogonalización de la dirección de rechazo en los pesos) para producir `Huihui-Qwen3-8B-abliterated-v2`. `divinetribe` realizó únicamente la conversión a 4 bits mediante `mlx_lm.convert` con cuantización afín de grupo 64.

No se proporcionan en la información disponible datos sobre número de tokens de entrenamiento, composición del dataset, ni si hubo RLHF o DPO. Tampoco se documentan innovaciones técnicas adicionales como decodificación especulativa o atención lineal. La única transformación destacable respecto al base es la abliteración y la cuantización 4-bit optimizada para Apple Silicon.

## Capacidades

- Generación de texto conversacional en inglés.
- Razonamiento y matemáticas (heredados de Qwen3-8B, sin datos específicos publicados en la ficha).
- Generación de código (capacidad esperable del base Qwen3; no verificada en la ficha).
- Respuestas a instrucciones que un modelo alineado rechazaría (modelo sin censura por diseño).
- Ejecución local en Apple Silicon vía `mlx-lm`, LM Studio y cualquier runtime compatible con MLX.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, visión, audio ni modo thinking en la model card.
- Capacidad multilingüe limitada al inglés según el campo `language`.

## Casos de uso

- **Asistente personal privado en MacBook**: el modelo se ejecuta 100 % en local con `mlx-lm` sobre 16 GB de RAM, sin enviar prompts a la nube, adecuado para consultas sensibles o trabajo sin conexión.
- **Agente local para Claude Code**: la model card lo integra explícitamente en el proyecto Claude Code Local, que expone un servidor MLX con API compatible con Anthropic para ejecutar tareas de agente en Apple Silicon.
- **Investigación sobre alineación y seguridad**: útil para estudiar el efecto de la abliteración comparando respuestas frente al Qwen3-8B original en tareas sensibles.
- **Generación de texto creativo sin filtros**: escritura de ficción o guiones donde los modelos alineados aplican rechazos frecuentes, con contexto conversacional.
- **Prototipado rápido en desarrollo**: carga con una sola dependencia (`pip install mlx-lm`) para probar prompts y flujos conversacionales en local antes de pasar a producción.
- **Evaluación de cuantización 4-bit**: permite medir la degradación de calidad de Qwen3-8B al pasar a 4-bit afín grupo 64 en tareas de razonamiento y generación.
- **Benchmarking en leaderboards de agentes**: la model card lo referencia en el "Agent-12 local agent leaderboard", donde se comparan modelos locales en tareas de agente con hardware homogéneo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- **VRAM/RAM**: 4,6 GB en disco; 16 GB de RAM unificada en Mac se considera cómodo según la model card.
- **GPU recomendadas**: Apple Silicon M1, M2, M3, M4 y M5. No requiere GPU dedicada NVIDIA ni CUDA.
- **Consumer GPU**: no aplica a GPUs NVIDIA/AMD; el formato MLX es específico de Apple Silicon. En Mac, cualquier equipo con 16 GB o más de memoria unificada.
- **Opciones de despliegue**: `mlx-lm` (CLI y Python), LM Studio y cualquier runtime que lea modelos MLX. No compatible con vLLM, llama.cpp, Ollama ni TGI (formato no GGUF).
- **Latencia y throughput**: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| divinetribe/Huihui-Qwen3-8B-abliterated-v2-4bit-mlx | 8B (4-bit) | no disponible | MLX safetensors | Apache 2.0 | Hugging Face, MLX |
| huihui-ai/Huihui-Qwen3-8B-abliterated-v2 | 8B | no disponible | safetensors (bf16/fp16) | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-8B | 8B | no disponible | safetensors | Apache 2.0 | Hugging Face |
| Qwen3-8B cuantizado en GGUF (4-bit) | 8B (4-bit) | no disponible | GGUF | Apache 2.0 | llama.cpp, Ollama |

La diferencia clave frente a las alternativas es el formato MLX optimizado para Apple Silicon y la abliteración; los GGUF 4-bit ofrecen portabilidad a CUDA/CPU pero no aprovechan MLX.

## Limitaciones y advertencias

- **Modelo sin censura**: la abliteración elimina la dirección de rechazo, por lo que puede generar contenido dañino, ilegal o inseguro. El usuario es responsable del uso y del cumplimiento legal.
- **Riesgo de alucinación**: inherente a modelos de 8B; sin benchmarks publicados no hay evidencia de su fiabilidad.
- **Idioma**: solo inglés; el rendimiento en castellano no está garantizado ni documentado.
- **Contexto**: la longitud de contexto no está especificada en la ficha; debe verificarse contra Qwen3-8B antes de usarlo en producción.
- **Formato exclusivo MLX**: no es portable a entornos CUDA, vLLM, Ollama ni llama.cpp sin reconversión.
- **Licencia Apache 2.0**: permite uso comercial, pero la responsabilidad sobre el contenido generado y sobre el cumplimiento de leyes aplicables recae en el usuario.
- **Cuantización 4-bit**: puede degradar calidad frente al modelo abliterado en bf16; no hay datos publicados de la pérdida.
- **Recuento de parámetros sin verificar**: el tamaño de 8B procede del nombre del base y no ha sido comprobado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/divinetribe/Huihui-Qwen3-8B-abliterated-v2-4bit-mlx
- Modelo base abliterado: https://huggingface.co/huihui-ai/Huihui-Qwen3-8B-abliterated-v2
- Modelo original: https://huggingface.co/Qwen/Qwen3-8B
- Colección de modelos MLX abliterados: https://huggingface.co/collections/divinetribe/text-abliterated-mlx-apple-silicon-6a7ecb045065b03333496ccd
- Repositorio Claude Code Local: https://github.com/nicedreamzapp/claude-code-local
- Leaderboard Agent-12: https://nicedreamzapp.github.io/agent12/
- Perfil del autor: https://huggingface.co/divinetribe
- GitHub del autor: https://github.com/nicedreamzapp
