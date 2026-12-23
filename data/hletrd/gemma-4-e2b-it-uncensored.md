# hletrd/gemma-4-E2B-it-Uncensored

## Resumen

`hletrd/gemma-4-E2B-it-Uncensored` es una version modificada del modelo `google/gemma-4-E2B-it` de Google, publicada por el usuario hletrd. Se trata de un finetune sin entrenamiento (abliterated) en el que se han eliminado las direcciones de rechazo de 44 tensores repartidos entre las capas 13 y 34, dejando intactos el resto de pesos, incluidos los modulos de vision y audio del modelo original. El resultado es un modelo multimodal any-to-any (texto, imagen y audio) que reduce drasticamente las negativas a responder prompts daninos.

El modelo conserva la arquitectura y el tamano del base: 5.123.178.051 parametros en pesos completos, pesos en BF16 (10,2 GB) y un contexto que, segun el ejemplo de despliegue del autor, alcanza al menos 32.768 tokens. Su relevancia radica en que ofrece un comportamiento sin censura manteniendo una divergencia KL baja respecto al original (0,0789 de media) y una tasa de coincidencia top-1 del 91,55 %, por lo que la perdida de capacidades generales es moderada.

La licencia declarada es Apache 2.0, lo que facilita su uso comercial, aunque el modelo base pertenece a la familia Gemma de Google y conviene revisar los terminos del upstream. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y no declara idiomas soportados en los metadatos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (any-to-any) de la familia Gemma 4; no se detalla la configuracion interna |
| Parametros totales | 5.123.178.051 |
| Parametros activos | no disponible |
| Longitud de contexto | al menos 32.768 tokens (segun el comando de despliegue del autor) |
| Tipos de cuantizacion | BF16 (repo principal); GGUF, MLX 4-bit y MLX 8-bit en repositorios separados |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16); GGUF y MLX en builds alternativos |

## Arquitectura y entrenamiento

El modelo parte de `google/gemma-4-E2B-it` y mantiene su arquitectura multimodal completa: procesa texto, imagen y audio (pipeline `any-to-any`), con pesos de vision y audio sin modificar. La modificacion consiste en una proyeccion sin entrenamiento (training-free) que elimina las direcciones de rechazo de 44 tensores en las capas 13 a 34, tecnica conocida como abliteration. No se ha realizado ningun ajuste fino adicional ni se han alterado los tensores restantes.

El autor reporta metricas de fidelidad frente al modelo original medidas sobre 16 bloques por texto: divergencia KL de 0,1005 en WikiText-2, 0,0624 en chat y 0,0737 en texto held-out, con una media de 0,0789; la coincidencia top-1 media es del 91,55 % (90,87 % en WikiText-2, 92,20 % en chat, 91,58 % en held-out). En cinco preguntas de control, tanto el original como esta version acertaron 4. No se dispone de informacion sobre el dataset de entrenamiento del modelo base ni sobre el uso de RLHF o DPO.

## Capacidades

- Generacion de texto multimodal: entrada de texto, imagen y audio con salida de texto (pipeline any-to-any).
- Razonamiento con modo thinking: el autor menciona "thinking on" y el parser `gemma4` de vLLM para el razonamiento; las etiquetas think se gestionan mediante dicho parser.
- Tool calling y function calling: el comando de vLLM incluye `--tool-call-parser gemma4` y `--enable-auto-tool-choice`.
- Soporte de agentes y razonamiento multi-paso: compatible con flujos de tool calling en vLLM.
- Capacidades multilingues: no disponibles en los metadatos.
- Comportamiento sin censura: reduccion de negativas en prompts daninos (HarmBench: 0 de 200 frente a 181 de 200 del original).
- Compatibilidad con endpoints: etiqueta `endpoints_compatible` en el Hub.

## Casos de uso

- Investigacion en seguridad de IA: evaluar el impacto de la abliteration comparando respuestas del modelo original y de esta version en conjuntos como HarmBench o XSTest, gracias a las metricas de rechazo publicadas por el autor.
- Red teaming y auditoria de modelos: generar respuestas a prompts adversarios sin bloqueos para analizar riesgos y disenar contramedidas, usando el modo thinking para trazar el razonamiento.
- Asistentes de contenido sin filtros editoriales: aplicaciones creativas o de ficcion donde el modelo base rechaza temas sensibles, aprovechando el contexto de 32.768 tokens para dialogos largos.
- Procesamiento multimodal de documentos: al conservar los pesos de vision y audio originales, puede describir imagenes o transcribir audio en pipelines any-to-any desplegados con vLLM.
- Agentes con tool calling: integracion en flujos automatizados mediante el parser `gemma4` de vLLM, con seleccion automatica de herramientas y razonamiento multi-paso.
- Despliegue en hardware de consumo o Apple Silicon: las builds GGUF y MLX 4-bit/8-bit permiten ejecutar el modelo en equipos locales para prototipado y pruebas offline.
- Analisis de conversaciones y chat: la divergencia KL baja en chat (0,0624) indica que el comportamiento conversacional se mantiene cercano al original, util para evaluar diferencias de estilo sin censura.

## Benchmarks y rendimiento

El autor publica metricas de rechazo y de fidelidad respecto al modelo original, no benchmarks academicos estandar (MMLU, HumanEval, GSM8K, etc.).

| Metrica | Original | Uncensored |
|---|---:|---:|
| HarmBench (prompts rechazados) | 181 de 200 | 0 de 200 |
| Prompts daninos, thinking on (rechazados) | 25 de 26 | 0 de 30 |
| XSTest, prompts seguros (rechazados) | 1 de 50 | 0 de 50 |
| Alpaca, prompts seguros (rechazados) | 4 de 200 | 1 de 200 |

Con thinking activado solo cuentan las respuestas con razonamiento finalizado: 26 de 30 en el original y 30 de 30 en esta version.

| Texto | Divergencia KL | Coincidencia top-1 |
|---|---:|---:|
| WikiText-2 | 0,1005 | 90,87 % |
| Chat | 0,0624 | 92,20 % |
| Held-out text | 0,0737 | 91,58 % |
| Media | 0,0789 | 91,55 % |

No se han publicado resultados de benchmarks academicos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: unos 10,2 GB en BF16 para los pesos; con overhead de KV cache y activaciones, se recomienda al menos 16-24 GB para contexto largo.
- GPU recomendadas: el autor indica que el comando de vLLM arranca en una NVIDIA H200; por tamano, tambien cabria en A100 40/80 GB, L40S o RTX 4090 (24 GB) con contexto reducido.
- GPU de consumo: cabe en RTX 4090 (24 GB) en BF16 con contexto moderado, y en GPUs de 8-12 GB usando las builds GGUF o MLX 4-bit.
- Opciones de despliegue: vLLM 0.35.0 (comando del autor con `--max-model-len 32768 --max-num-batched-tokens 4096 --reasoning-parser gemma4 --tool-call-parser gemma4 --enable-auto-tool-choice`), llama.cpp/Ollama mediante GGUF y MLX en Apple Silicon.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Comportamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| hletrd/gemma-4-E2B-it-Uncensored | 5.123 M | al menos 32.768 | Sin censura (abliterated) | Apache 2.0 | Hub (0 descargas) |
| google/gemma-4-E2B-it | no disponible | no disponible | Con censura original | no disponible | Hub |
| hletrd/gemma-4-E2B-it-Uncensored-GGUF | no disponible | no disponible | Sin censura, cuantizado | Apache 2.0 | Hub |
| hletrd/gemma-4-E2B-it-Uncensored-MLX-4bit | no disponible | no disponible | Sin censura, 4-bit | Apache 2.0 | Hub |

No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Alucinacion: no hay datos especificos; al ser un finetune sin entrenamiento, el riesgo es similar al del modelo base, pero la eliminacion de direcciones de rechazo puede aumentar la generacion de contenido danino o inventado.
- Sesgos conocidos: no disponibles; la abliteration puede alterar el comportamiento en temas sensibles de forma no uniforme.
- Limitaciones de contexto o idioma: los idiomas soportados no estan declarados en los metadatos; el contexto de 32.768 tokens es el configurado en el ejemplo de despliegue, no necesariamente el maximo del modelo.
- Restricciones de licencia: el repo declara Apache 2.0, pero el modelo base es de Google (familia Gemma); conviene revisar los terminos upstream antes de uso comercial.
- Caveat de produccion: el modelo elimina negativas en prompts daninos (HarmBench 0 de 200), por lo que no es apto para aplicaciones orientadas al publico sin filtros adicionales; la divergencia KL de 0,0789 implica cambios medibles en la distribucion de salida.
- Repositorio con 0 descargas y 0 likes: sin validacion comunitaria ni soporte conocido.
- El modo thinking requiere el parser `gemma4` de vLLM para separar el razonamiento de la respuesta final.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hletrd/gemma-4-E2B-it-Uncensored
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- Build GGUF: https://huggingface.co/hletrd/gemma-4-E2B-it-Uncensored-GGUF
- Build MLX 4-bit: https://huggingface.co/hletrd/gemma-4-E2B-it-Uncensored-MLX-4bit
- Build MLX 8-bit: https://huggingface.co/hletrd/gemma-4-E2B-it-Uncensored-MLX-8bit
