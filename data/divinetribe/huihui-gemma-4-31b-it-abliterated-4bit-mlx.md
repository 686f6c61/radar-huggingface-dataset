# divinetribe/Huihui-gemma-4-31B-it-abliterated-4bit-mlx

## Resumen

Huihui-gemma-4-31B-it-abliterated-4bit-mlx es una cuantizacion de 4 bits en formato MLX del modelo huihui-ai/Huihui-gemma-4-31B-it-abliterated, a su vez derivado de google/gemma-4-31b-it mediante tecnicas de abliteration: se ortogonaliza la direccion de rechazo fuera de los pesos para que el modelo responda a instrucciones que un modelo instruct estandar rechazaria, manteniendo coherencia en tareas convencionales. La conversion MLX la firma el usuario divinetribe y esta pensada para ejecucion local en Apple Silicon.

El modelo ocupa 17,3 GB en disco repartidos en cuatro shards y, segun la model card, requiere unos 32 GB de RAM unificada en Mac para funcionar con comodidad (24 GB para contextos cortos). Su interes practico ahora es que ofrece un modelo de 31B "uncensored" ejecutable sin nube ni clave de API en portatiles Apple con chip M-series, algo relevante para quien necesite inferencia privada y sin rechazos.

La ficha se centra en los datos disponibles en la model card y la metadata de Hugging Face; la informacion sobre arquitectura interna, contexto, entrenamiento y benchmarks no esta detallada en la fuente y se marca como no disponible cuando corresponde.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gemma 4 (familia transformer, segun tag gemma4); detalles internos no disponibles |
| Parametros totales | 31B (segun nombre del modelo; recuento no verificado) |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit affine, group size 64 (via mlx_lm.convert); no disponible el resto de variantes |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors MLX (no GGUF, no llama.cpp) |

## Arquitectura y entrenamiento

La model card indica unicamente que la arquitectura base es Gemma 4, en la variante instruct de 31B (google/gemma-4-31b-it). El modelo pasa por dos transformaciones sucesivas: primero la abliteration de huihui-ai sobre el modelo base, que elimina por ortogonalizacion la direccion de rechazo de los pesos, y despues la cuantizacion a 4 bits affine con group size 64 mediante `mlx_lm.convert`, que produce el formato MLX safetensors que carga mlx-lm.

No se proporcionan datos sobre numero de tokens de entrenamiento, composicion del dataset, uso de RLHF o DPO, ni innovaciones tecnicas concretas (atencion lineal, decodificacion especulativa, etc.). La unica innovacion destacable documentada es la propia abliteration descrita arriba.

## Capacidades

- Generacion de texto y conversacion multirrol con plantilla de chat (`apply_chat_template`).
- Respuestas a instrucciones que un modelo instruct estandar rechazaria (comportamiento "uncensored" por abliteration).
- Coherencia mantenida en tareas ordinarias segun la model card.
- Ejecucion completamente local en Apple Silicon mediante mlx-lm, LM Studio u otros clientes que lean modelos MLX.
- Capacidad de actuar como agente local en el entorno Claude Code Local (API Anthropic nativa sobre MLX), segun la model card.
- Capacidades multilingues: solo ingles declarado; no disponible el soporte real de otros idiomas.
- Tool calling / function calling: no disponible (no se menciona en la fuente).
- Vision, audio y modo razonamiento: no disponible.

## Casos de uso

- Inferencia privada en portatil Apple: ejecutar un modelo de 31B en un Mac con 32 GB de RAM sin salida a la nube, usando `mlx_lm.generate` o LM Studio, para conversaciones sensibles donde no se quiere enviar datos a terceros.
- Agente local de programacion: integrarlo en Claude Code Local (repositorio nicedreamzapp/claude-code-local), que expone una API compatible con Anthropic sobre MLX y permite tareas de codigo completamente en dispositivo.
- Prototipado de aplicaciones que requieren respuestas sin rechazo: pruebas de estres o evaluacion de robustez de sistemas conversacionales donde los modelos estandar filtran peticiones.
- Asistencia conversacional en escritorio: chat multirrol con plantilla de chat para uso personal en Mac, sin dependencia de API ni claves.
- Evaluacion de alineacion y abliteration: este modelo sirve como referencia para estudios comparativos entre un instruct estandar y su version abliterada sobre las mismas tareas (existe el leaderboard Agent-12 con tareas reales de agente).
- Despliegue en hardware Apple para tareas de generacion de texto en lote con prompts de hasta 400 tokens, tal como muestra el ejemplo de la model card.
- Comparacion de cuantizaciones 4-bit sobre Gemma 4 31B en Apple Silicon: el mismo repo base existe en huihui-ai y en google, lo que permite medir el impacto de la abliteration y de la cuantizacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- RAM unificada estimada: 32 GB recomendados en Mac para uso general; 24 GB para contextos cortos, segun la model card. Tamano en disco: 17,3 GB en cuatro shards.
- GPU recomendadas: no aplica; modelo disenado para Apple Silicon (M1, M2, M3, M4, M5) con memoria unificada. No funciona en GPU NVIDIA/AMD con este formato (hace falta GGUF u otra conversion).
- Consumidores: cabe en MacBook con chip M-series y 32 GB de RAM; no en equipos con 16 GB.
- Opciones de despliegue: mlx-lm (`mlx_lm.generate` y API Python `load`/`generate`), LM Studio y clientes que lean modelos MLX. No es compatible con vLLM, llama.cpp, Ollama ni TGI (formato MLX, no GGUF).
- Latencia y throughput: no disponibles en la fuente.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| divinetribe/Huihui-gemma-4-31B-it-abliterated-4bit-mlx | 31B (no verificado) | no disponible | MLX 4-bit safetensors | Apache 2.0 | HF, 2.029 descargas |
| huihui-ai/Huihui-gemma-4-31B-it-abliterated | 31B | no disponible | pesos base (no MLX) | no disponible | HF |
| google/gemma-4-31b-it | 31B | no disponible | pesos base | no disponible | HF |
| Otros modelos abliterated MLX de divinetribe (Llama 3.3 70B, Qwen3, Qwen3-VL, Hermes 4, Muse Glimmer) | 31B-70B | no disponible | MLX | variable (no disponible) | coleccion divinetribe |

La principal diferencia frente a sus dos antecesores es el formato y la cuantizacion: el modelo de huihui-ai y el de Google no son MLX 4-bit, por lo que no cargan directamente en mlx-lm ni en portatiles Apple sin conversion. No hay datos de rendimiento en la fuente para comparar calidad.

## Limitaciones y advertencias

- Modelo abliterated y "uncensored": puede producir contenido que modelos alineados rechazan; el usuario es responsable del uso y del cumplimiento de la licencia y la legislacion aplicable.
- Riesgo de alucinacion no cuantificado; sin benchmarks publicados en la fuente.
- Idiomas: solo ingles declarado; no se garantiza calidad en castellano ni en otros idiomas.
- Formato exclusivo MLX: no usable en GPU NVIDIA, llama.cpp, Ollama, vLLM ni TGI sin conversion adicional.
- Requiere Apple Silicon con al menos 24 GB de RAM unificada (32 GB recomendado); no funciona en equipos con 16 GB.
- Licencia Apache 2.0 declarada en este repo, pero la licencia de google/gemma-4-31b-it no figura en la fuente; conviene verificar las condiciones del modelo base antes de uso comercial.
- Recuento de parametros sin verificar; no se debe inferir VRAM ni tamano de pesos a partir del campo de parametros.
- La model card incluye bloques de autopromocion y estadisticas en vivo (stars, descargas, repositorio del autor); no deben tomarse como afirmaciones tecnicas sobre el modelo.
- Al ser una cuantizacion 4-bit group size 64, cabe esperar cierta perdida de calidad frente a los pesos originales, aunque no esta medida en la fuente.

## Enlaces

- Hugging Face: https://huggingface.co/divinetribe/Huihui-gemma-4-31B-it-abliterated-4bit-mlx
- Modelo base abliterated: https://huggingface.co/huihui-ai/Huihui-gemma-4-31B-it-abliterated
- Modelo base original: https://huggingface.co/google/gemma-4-31b-it
- Coleccion de modelos abliterated MLX: https://huggingface.co/collections/divinetribe/text-abliterated-mlx-apple-silicon-6a7ecb045065b03333496ccd
- Repositorio Claude Code Local: https://github.com/nicedreamzapp/claude-code-local
- Perfil de GitHub del autor: https://github.com/nicedreamzapp
- Leaderboard Agent-12: https://nicedreamzapp.github.io/agent12/
- Patrocinio del autor: https://github.com/sponsors/nicedreamzapp
- Perfil de Hugging Face del autor: https://huggingface.co/divinetribe
