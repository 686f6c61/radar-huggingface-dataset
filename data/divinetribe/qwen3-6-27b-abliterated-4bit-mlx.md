# divinetribe/Qwen3.6-27B-abliterated-4bit-mlx

## Resumen
Qwen3.6-27B-abliterated-4bit-mlx es una conversión a 4 bits en formato MLX del modelo abliterado Huihui-Qwen3.6-27B-abliterated, publicado por el usuario divinetribe. Se trata de una versión sin dirección de rechazo (abliteration) del Qwen3.6 de 27.000 millones de parámetros, empaquetada específicamente para ejecutarse en Apple Silicon mediante mlx-lm. El repositorio ocupa 15,2 GB, un tamaño pensado para correr con holgura en un Mac de 32 GB de memoria unificada.

El modelo resuelve el problema de ejecutar un LLM de 27B en local en equipos Apple sin dependencia de la nube ni de claves de API, eliminando además los rechazos integrados del modelo original. Es relevante para desarrolladores que trabajan con agentes locales (por ejemplo, el stack claude-code-local del mismo autor) y necesitan un modelo de razonamiento en el dispositivo con una huella de memoria controlada.

La arquitectura base es Qwen3.6 (etiquetada como `qwen3_5` en los tags), cuantizada a 4 bits con group size 64. La información pública no detalla parámetros activos, longitud de contexto ni datos de entrenamiento propios de esta conversión.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3.6 (`qwen3_5`), transformer, conversión MLX |
| Parametros totales | 27B (según la denominación del modelo base; no verificado en la ficha) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit, group size 64 (MLX) |
| Idiomas soportados | inglés (según el campo `language`) |
| Licencia | apache-2.0 (heredada del modelo base) |
| Formato de pesos | safetensors (formato MLX) |

## Arquitectura y entrenamiento
El modelo base es Qwen3.6 en su variante de 27B, transformada por huihui-ai mediante una técnica de abliteration que suprime la dirección de rechazo en el espacio de activaciones. Esta conversión concreta, realizada por divinetribe con mlx-lm, aplica cuantización a 4 bits con grupo de 64, lo que reduce la huella a aproximadamente 15 GB de pesos en formato safetensors compatible con MLX.

No se dispone en la información proporcionada de datos sobre el número de tokens de entrenamiento, la composición del dataset, procesos de RLHF o DPO, ni innovaciones técnicas específicas del modelo base más allá de la abliteration. Tampoco se indica si el modelo emplea mezcla de expertos (MoE) o es denso.

## Capacidades
- Generación de texto conversacional en inglés.
- Razonamiento de múltiples pasos y seguimiento de instrucciones propias de la familia Qwen3.
- Ejecución local en Apple Silicon mediante MLX, sin acceso a red ni claves de API.
- Comportamiento sin rechazos ante peticiones límite gracias a la abliteration.
- Integración como backend en el servidor MLX con API de Anthropic del proyecto claude-code-local.
- No se documenta en la ficha soporte explícito de visión, audio, tool calling ni modo de razonamiento con etiquetas think.

## Casos de uso
- Agentes de código locales en Mac: el modelo actúa como cerebro detrás de claude-code-local, gestionando tareas de edición y ejecución de ficheros sin salir del equipo gracias a sus ~15 GB de huella.
- Asistente personal sin conexión: se ejecuta mediante mlx-lm en un MacBook de 32 GB como chatbot local para trabajo con datos sensibles que no deben salir del dispositivo.
- Investigación en seguridad de LLMs: el comportamiento abliterado permite estudiar cómo se manifiestan y suprimen los mecanismos de rechazo en modelos de 27B.
- Generación de texto creativo sin filtros: útil para escritura de ficción o guiones donde los modelos alineados suelen rechazar contenido delicado.
- Prototipado de pipelines de texto en entornos sin GPU NVIDIA: MLX aprovecha la GPU integrada de Apple y permite probar prompts e ideas de agente localmente.
- Evaluación comparativa en el leaderboard Agent-12: el modelo compite frente a otros modelos locales en tareas reales de agente juzgadas por el sistema de ficheros.
- Despliegue en flujos internos con contrato de datos estricto: al no requerir API externa, es adecuado para entornos donde el tráfico no puede abandonar la máquina.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- Huella de pesos de ~15,2 GB en 4 bits; reservar al menos 20-24 GB de memoria unificada para KV cache y contexto.
- Encaja con comodidad en Mac de 32 GB de memoria unificada; posible en 24 GB con contexto moderado.
- Requiere Apple Silicon con soporte MLX (serie M); no está diseñado para GPU NVIDIA ni x86.
- Despliegue: biblioteca mlx y mlx-lm (`python -m mlx_lm.generate`); no se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Formato |
|---|---|---|---|---|---|
| divinetribe/Qwen3.6-27B-abliterated-4bit-mlx | 27B | no disponible | no disponible | apache-2.0 | MLX safetensors 4-bit |
| huihui-ai/Huihui-Qwen3.6-27B-abliterated | 27B | no disponible | no disponible | apache-2.0 | safetensors sin cuantizar |
| Qwen3.6-27B original | 27B | no disponible | no disponible | apache-2.0 | safetensors |

## Limitaciones y advertencias
- La abliteration no mejora la capacidad del modelo y puede degradar la calidad en tareas normales.
- Al suprimir la dirección de rechazo, el modelo puede generar contenido que los modelos alineados bloquearían; el uso responsable recae en el usuario.
- Riesgo de alucinación estándar en modelos de 27B; no hay evaluaciones publicadas para esta conversión.
- Idioma soportado: inglés únicamente según el campo `language`; no se garantiza rendimiento en castellano.
- Licencia apache-2.0 heredada del modelo base; conviene revisar los términos del Qwen3.6 original antes de uso comercial.
- Uso limitado a Apple Silicon; no hay pesos GGUF ni versiones para otras plataformas en este repositorio.
- Longitud de contexto no documentada en la ficha, lo que dificulta planificar cargas con conversaciones extensas.
- El recuento de parámetros no está verificado por la plataforma.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/divinetribe/Qwen3.6-27B-abliterated-4bit-mlx
- Modelo base: https://huggingface.co/huihui-ai/Huihui-Qwen3.6-27B-abliterated
- Autor huihui-ai: https://huggingface.co/huihui-ai
- Perfil divinetribe: https://huggingface.co/divinetribe
- Colección MLX abliterated: https://huggingface.co/collections/divinetribe/text-abliterated-mlx-apple-silicon-6a7ecb045065b03333496ccd
- Proyecto claude-code-local: https://github.com/nicedreamzapp/claude-code-local
- Leaderboard Agent-12: https://nicedreamzapp.github.io/agent12/
- MLX: https://github.com/ml-explore/mlx
- Patrocinio GitHub: https://github.com/sponsors/nicedreamzapp
- Software del autor: https://nicedreamzwholesale.com/software/
