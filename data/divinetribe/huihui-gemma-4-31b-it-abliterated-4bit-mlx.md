# divinetribe/Huihui-gemma-4-31B-it-abliterated-4bit-mlx

## Resumen

Huihui-gemma-4-31B-it-abliterated-4bit-mlx es una conversión cuantizada a 4 bits en formato MLX del modelo Huihui-gemma-4-31B-it-abliterated, que a su vez deriva de google/gemma-4-31b-it. El modelo original fue modificado mediante la técnica de "abliteration", que ortogonaliza la dirección de rechazo en los pesos para eliminar las negativas del modelo Instruct de base, manteniendo la coherencia en tareas ordinarias. La conversión a MLX la firma divinetribe, mientras que la abliteración es obra de huihui-ai.

El resultado es un modelo de 31B parámetros cuantizado a 4 bits (afín, grupo de 64) que ocupa 17,3 GB en disco en cuatro shards, diseñado para ejecutarse íntegramente en Apple Silicon (M1 a M5) sin GPU dedicada ni conexión a la nube. Es relevante porque permite ejecutar un modelo de 31B sin censura en un Mac con 32 GB de RAM unificada, con una ventana de contexto no especificada en la ficha, y con licencia Apache 2.0, lo que facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gemma 4 (transformer, según la model card) |
| Parametros totales | 31B (según el nombre del modelo; recuento sin verificar) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit afín, group size 64 (vía mlx_lm.convert) |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | MLX safetensors (4 shards, 17,3 GB en disco) |

## Arquitectura y entrenamiento

La arquitectura de base es Gemma 4, un transformer de 31B parámetros. No se proporcionan detalles sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicó RLHF, DPO u otra técnica de alineación en el modelo original de Google. La model card tampoco documenta innovaciones técnicas concretas del modelo base.

La modificación clave es la abliteración realizada por huihui-ai: se elimina la dirección de rechazo ortogonalizándola respecto a los pesos, de modo que el modelo responde a instrucciones que un modelo Instruct estándar rechazaría. La conversión posterior a MLX 4-bit afín con group size 64 se realizó con la herramienta mlx_lm.convert, generando pesos safetensors compatibles con mlx-lm. No hay datos sobre entrenamiento adicional tras la abliteración.

## Capacidades

- Generación de texto conversacional en inglés, con plantilla de chat aplicable mediante apply_chat_template.
- Razonamiento y tareas generales de instrucción heredadas del modelo Instruct de base (Gemma 4 31B Instruct).
- Comportamiento "uncensored": responde a instrucciones que el modelo original rechazaría, manteniendo coherencia en tareas ordinarias según la model card.
- Ejecución local en Apple Silicon (M1, M2, M3, M4, M5) mediante mlx-lm, LM Studio y cualquier runtime que lea modelos MLX.
- No se documentan capacidades de tool calling, function calling, agentes, visión, audio ni modo thinking en la información disponible.

## Casos de uso

- Asistente conversacional local en macOS: el modelo se ejecuta con mlx-lm o LM Studio en un Mac con 32 GB de RAM unificada, sin API key ni conexión a la nube, adecuado para entornos con requisitos de privacidad.
- Generación de texto en inglés para prototipado de agentes locales: la model card lo integra en el proyecto Claude Code Local, que expone una API compatible con Anthropic sobre MLX, por lo que puede usarse como backend de un agente de código en local.
- Investigación sobre alineación y seguridad: el modelo sirve como caso de estudio de abliteración, permitiendo comparar respuestas frente al Gemma 4 31B Instruct original en tareas sensibles.
- Evaluación de cuantización 4-bit en Apple Silicon: al ser una conversión MLX 4-bit afín con group size 64, es útil para medir la pérdida de calidad frente a los pesos originales en tareas de razonamiento y generación.
- Despliegue en entornos aislados (air-gapped): al no requerir red ni GPU dedicada, encaja en estaciones de trabajo Mac sin acceso a internet para tareas de generación de texto en inglés.
- Benchmarking de agentes locales: la model card lo incluye en el leaderboard Agent-12, por lo que puede usarse para reproducir tareas de agente evaluadas por el sistema de ficheros en hardware Apple Silicon.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada: 17,3 GB en disco; la model card recomienda 32 GB de RAM unificada en Mac, con 24 GB para contextos cortos.
- GPU recomendadas: Apple Silicon M1, M2, M3, M4 y M5 (memoria unificada); no requiere GPU dedicada NVIDIA.
- Cabe en consumer GPU: no aplica, el formato MLX está orientado a Apple Silicon; no hay versión GGUF ni llama.cpp en este repositorio.
- Opciones de despliegue: mlx-lm (CLI y Python), LM Studio y cualquier runtime compatible con MLX; también como backend del servidor Anthropic-API de Claude Code Local.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Huihui-gemma-4-31B-it-abliterated-4bit-mlx | 31B (sin verificar) | no disponible | MLX safetensors 4-bit | apache-2.0 | Hugging Face, 2064 descargas |
| huihui-ai/Huihui-gemma-4-31B-it-abliterated | 31B (sin verificar) | no disponible | safetensors (pesos completos) | no disponible en la ficha | Hugging Face |
| google/gemma-4-31b-it | 31B (sin verificar) | no disponible | safetensors | no disponible en la ficha | Hugging Face |

La diferencia principal frente a los dos modelos base es el formato: esta versión está cuantizada a 4 bits en MLX para Apple Silicon, mientras que los originales son pesos completos. No se dispone de datos de rendimiento comparativo.

## Limitaciones y advertencias

- Modelo "uncensored": al eliminar la dirección de rechazo, puede generar contenido que el modelo Instruct original declinaría; la responsabilidad de uso recae en el usuario.
- Riesgo de alucinación no cuantificado en la información disponible; la cuantización 4-bit puede degradar la calidad frente a los pesos completos.
- Soporte de idiomas limitado a inglés según la model card.
- Longitud de contexto no documentada; la model card solo indica que 24 GB de RAM sirven para contextos cortos.
- Restricciones de licencia: Apache 2.0 en este repositorio, pero la model card remite a la licencia del modelo base de Google, que debe verificarse para uso comercial.
- El recuento de parámetros (31B) no está verificado y no debe inferirse el tamaño de pesos ni la VRAM a partir de él.
- Solo funciona en Apple Silicon con MLX; no hay soporte GGUF, llama.cpp ni GPU NVIDIA en este repositorio.
- La abliteración es de huihui-ai, no de divinetribe; la conversión MLX es de divinetribe.

## Enlaces

- Hugging Face: https://huggingface.co/divinetribe/Huihui-gemma-4-31B-it-abliterated-4bit-mlx
- Modelo base abliterado: https://huggingface.co/huihui-ai/Huihui-gemma-4-31B-it-abliterated
- Colección Abliterated MLX for Apple Silicon: https://huggingface.co/collections/divinetribe/text-abliterated-mlx-apple-silicon-6a7ecb045065b03333496ccd
- Repositorio Claude Code Local: https://github.com/nicedreamzapp/claude-code-local
- Leaderboard Agent-12: https://nicedreamzapp.github.io/agent12/
- Perfil del autor en GitHub: https://github.com/nicedreamzapp
- Perfil del autor en Hugging Face: https://huggingface.co/divinetribe
