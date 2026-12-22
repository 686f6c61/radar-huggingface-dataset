# divinetribe/Huihui-Qwen3-8B-abliterated-v2-4bit-mlx

## Resumen

Huihui-Qwen3-8B-abliterated-v2-4bit-mlx es una conversion a 4 bits en formato MLX del modelo Huihui-Qwen3-8B-abliterated-v2, que a su vez deriva de Qwen/Qwen3-8B. El modelo original fue abliterado por huihui-ai (eliminacion ortogonal de la direccion de rechazo en los pesos), y divinetribe lo ha cuantizado y empaquetado para su ejecucion en Apple Silicon mediante la libreria mlx-lm. Resuelve el problema de ejecutar un LLM de 8B sin censura y sin conexion a la nube en Macs con 16 GB de RAM, ocupando 4,6 GB en disco.

La arquitectura subyacente es Qwen3, un transformer denso de 36 capas y 8B de parametros, con soporte de modo de razonamiento (etiquetas think) y generacion de texto conversacional. La cuantizacion es afín de 4 bits con group size 64, realizada con `mlx_lm.convert`. Es relevante para desarrolladores que despliegan agentes locales en macOS con requisitos de privacidad o que necesitan un modelo sin rechazos para tareas de investigacion y generacion de contenido.

La licencia es Apache 2.0, heredada del modelo base Qwen3-8B, y el modelo esta orientado a un publico de habla inglesa segun los metadatos del repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3), 36 capas |
| Parametros totales | 8B (modelo base Qwen3-8B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | 4-bit afín, group size 64 (MLX) |
| Idiomas soportados | Ingles (segun metadatos) |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (no GGUF, no llama.cpp) |

## Arquitectura y entrenamiento

El modelo es una conversion cuantizada del checkpoint abliterado de huihui-ai, que parte de Qwen3-8B. Qwen3 es un transformer denso de 36 capas con 8B de parametros, entrenado por Alibaba con datos multilingues y tecnicas de post-entrenamiento que incluyen RLHF y modos de razonamiento. La abliteracion aplicada por huihui-ai ortogonaliza la direccion de rechazo del espacio de pesos, de modo que el modelo responde a instrucciones que un modelo instruct estandar rechazaria, manteniendo coherencia en tareas ordinarias.

La conversion a MLX ha sido realizada por divinetribe con `mlx_lm.convert`, aplicando cuantizacion afín de 4 bits con group size 64. El resultado son pesos en formato MLX safetensors que se cargan directamente en Apple Silicon (M1 a M5) mediante mlx-lm, LM Studio u otras herramientas compatibles con MLX. No se dispone de informacion sobre el numero de tokens de entrenamiento, composicion del dataset ni detalles del proceso de RLHF/DPO en la informacion proporcionada.

## Capacidades

- Generacion de texto conversacional en ingles.
- Razonamiento multi-paso con modo de pensamiento (etiquetas think heredadas de Qwen3).
- Generacion de codigo y matematicas (capacidades heredadas del modelo base Qwen3-8B).
- Respuestas sin rechazo a instrucciones que un modelo instruct estandar declinaria (abliteracion).
- Ejecucion completamente local y sin conexion en Apple Silicon.
- Compatibilidad con mlx-lm, LM Studio y servidores compatibles con la API de Anthropic (via Claude Code Local).
- No se menciona soporte explicito de tool calling, function calling ni vision en la informacion disponible.

## Casos de uso

- Agentes locales en macOS: el modelo puede ejecutarse como backend de agentes de codigo (por ejemplo, Claude Code Local) en un Mac de 16 GB, sin API key ni conexion a la nube, gracias a su tamano de 4,6 GB y su integracion con mlx-lm.
- Investigacion sobre seguridad y alineacion: al estar abliterado, permite estudiar el comportamiento de modelos sin la direccion de rechazo, comparando respuestas con el Qwen3-8B original en tareas sensibles.
- Generacion de contenido creativo sin filtros: escritura de ficcion, guiones o dialogos donde el modelo estandar aplicaria rechazos, manteniendo coherencia en tareas ordinarias.
- Prototipado de aplicaciones de chat en local: desarrollo de asistentes conversacionales en Mac sin coste de API, usando la API de mlx-lm o LM Studio.
- Educacion y experimentacion: ejecucion de un LLM de 8B en portatiles Apple para aprender sobre inferencia local, cuantizacion y agentes, con un modelo que no requiere GPU dedicada.
- Evaluacion comparativa de cuantizacion: uso del modelo para medir el impacto de la cuantizacion 4-bit MLX frente al checkpoint original en tareas de razonamiento y codigo.
- Procesamiento de texto en entornos con requisitos de privacidad: al ejecutarse 100% on-device, es adecuado para tareas donde los datos no pueden salir del equipo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: 4,6 GB en disco; 16 GB de RAM en Mac es "comfortable" segun la model card.
- GPU recomendadas: Apple Silicon M1, M2, M3, M4 o M5 (ejecucion on-device via MLX).
- Cabe en consumer GPU: si, en Macs con 16 GB de RAM unificada; no requiere GPU dedicada NVIDIA.
- Opciones de despliegue: mlx-lm (`mlx_lm.generate`, `mlx_lm.load`), LM Studio y cualquier herramienta compatible con modelos MLX. No es compatible con llama.cpp, GGUF ni vLLM.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Huihui-Qwen3-8B-abliterated-v2-4bit-mlx (este) | 8B | No disponible | MLX safetensors 4-bit | Apache 2.0 | Hugging Face (2.471 descargas) |
| huihui-ai/Huihui-Qwen3-8B-abliterated-v2 | 8B | No disponible | Safetensors (sin cuantizar) | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-8B | 8B | No disponible | Safetensors | Apache 2.0 | Hugging Face |

La diferencia principal frente al checkpoint de huihui-ai es la cuantizacion 4-bit MLX, que reduce el tamano en disco a 4,6 GB y permite ejecucion en Apple Silicon; frente a Qwen3-8B original, la abliteracion elimina los rechazos. No se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo sin censura (abliterado): puede generar contenido que un modelo instruct estandar rechazaria; el usuario es responsable de su uso y del cumplimiento de la legislacion aplicable.
- Riesgo de alucinacion inherente a los LLM de 8B, potencialmente mayor tras la cuantizacion 4-bit.
- Idiomas: los metadatos indican solo ingles; el rendimiento en castellano no esta garantizado.
- Longitud de contexto: no disponible en la informacion proporcionada; conviene verificarla en el modelo base Qwen3-8B antes de usarlo en produccion.
- Formato exclusivo MLX: no es compatible con llama.cpp, GGUF, vLLM ni GPUs NVIDIA; solo Apple Silicon.
- La licencia Apache 2.0 permite uso comercial, pero la abliteracion puede implicar riesgos legales o de reputacion segun el caso de uso.
- La cuantizacion 4-bit puede degradar el rendimiento en tareas de razonamiento y codigo frente al checkpoint original.

## Enlaces

- Hugging Face: https://huggingface.co/divinetribe/Huihui-Qwen3-8B-abliterated-v2-4bit-mlx
- Modelo base abliterado: https://huggingface.co/huihui-ai/Huihui-Qwen3-8B-abliterated-v2
- Modelo base original: https://huggingface.co/Qwen/Qwen3-8B
- Coleccion de modelos abliterados MLX: https://huggingface.co/collections/divinetribe/text-abliterated-mlx-apple-silicon-6a7ecb045065b03333496ccd
- Repositorio Claude Code Local: https://github.com/nicedreamzapp/claude-code-local
- Leaderboard de agentes locales: https://nicedreamzapp.github.io/agent12/
- Perfil del autor en GitHub: https://github.com/nicedreamzapp
- Perfil del autor en Hugging Face: https://huggingface.co/divinetribe
