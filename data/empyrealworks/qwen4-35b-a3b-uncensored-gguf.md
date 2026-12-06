# empyrealworks/Qwen4-35B-A3B-Uncensored-GGUF

## Resumen

Qwen4-35B-A3B-Uncensored-GGUF es una redistribución en formato GGUF del modelo multimodal Qwen4-35B-A3B de Alibaba Qwen, publicada por el usuario empyrealworks. Se trata de una variante "uncensored" (sin el alineamiento de seguridad habitual) construida a partir de tres fuentes: el modelo base original, una cuantización sin censura de dealignai y una versión NVFP4 de RadixArk. El repositorio ofrece dos "trunks" GPU de 40 capas en un único fichero, con la tabla de embeddings por capa (PLE, 20,5B parámetros) almacenada externamente mediante el flag `--ple`.

El modelo conserva la arquitectura MoE del Qwen4-35B-A3B original: 35.037.668.480 parámetros totales con aproximadamente 3B activos por token (de ahí el sufijo A3B), lo que lo sitúa en la gama de modelos de gran capacidad pero coste de inferencia reducido. La pipeline declarada es image-text-to-text, por lo que mantiene capacidades de visión además de generación de texto.

La relevancia de esta ficha radica en su naturaleza de artefacto de cuantización para hardware Blackwell: combina Q6_K y NVFP4 para permitir el despliegue en GPUs consumer de nueva generación con un footprint de VRAM reducido, separando la tabla PLE del trunk para que varios perfiles compartan la misma tabla en disco sin ocupar VRAM ni GTT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) con embeddings por capa (PLE) y soporte multimodal image-text-to-text |
| Parametros totales | 35.037.668.480 |
| Parametros activos | Aproximadamente 3B por token (sufijo A3B del nombre); no se detalla el reparto exacto en la informacion disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q6_K (expertos MoE enrutados + trunk denso Q6_K/BF16) y NVFP4 (expertos MoE enrutados) con matrices Q8_0 densas |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (dos ficheros: Q6_K de 29.520.182.592 bytes y NVFP4 de 21.478.438.336 bytes) |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer con mezcla de expertos (MoE) de 35B parámetros totales y aproximadamente 3B activos por token, con una innovación estructural relevante: embeddings por capa (PLE, `per_layer_token_embd.weight`) que suman 20,5B parámetros y que en esta distribución se almacenan externamente mediante `--ple`. Esto permite que varios perfiles de Qwen4-35B-A3B compartan una única tabla PLE en disco con 0 GiB de footprint en VRAM/GTT. El trunk publicado consta de 40 capas.

El proceso de cuantización parte de tres fuentes: el Q6_K se extrae de `dealignai/Qwen4-35B-A3B-UNCENSORED-GGUF` con un imatrix post-edición de 1M tokens; el NVFP4 proviene de NVIDIA ModelOpt a través de `RadixArk/Qwen4-35B-A3B-NVFP4`, combinado con 45 matrices Q8_0 densas "residual-writer" (capas L10 a L34) editadas del modelo de dealignai. No se dispone de información sobre el dataset de entrenamiento original, el número de tokens ni si hubo RLHF o DPO en el modelo base; la información disponible solo cubre el proceso de cuantización y redistribución.

## Capacidades

- Generación de texto conversacional multi-turno (pipeline declarada como conversational).
- Procesamiento multimodal image-text-to-text: acepta imágenes y texto como entrada, según la pipeline_tag y el requisito de `mmproj-BF16.gguf`.
- Razonamiento y generación de código: capacidades heredadas del modelo base Qwen4-35B-A3B, aunque no se detallan en la información disponible.
- Soporte de decodificación especulativa mediante el fichero `dflash2-Qwen4-35B-A3B-Q8_0.gguf`, que debe emparejarse con el trunk.
- Variante "uncensored": se ha eliminado el alineamiento de seguridad del modelo original, por lo que responde sin las restricciones habituales de rechazo.
- Compatibilidad con endpoints (tag `endpoints_compatible`) para despliegue como servicio.
- No se detalla soporte explícito de tool calling, function calling ni agentes multi-paso en la información disponible.

## Casos de uso

- Despliegue en GPUs Blackwell con VRAM limitada: el fichero NVFP4 de 21,4 GB permite cargar el trunk en tarjetas consumer de nueva generación, compartiendo la tabla PLE desde disco sin coste de VRAM, lo que hace viable un modelo de 35B en hardware de gama alta consumer.
- Investigación sobre alineamiento y seguridad: al ser una variante uncensored, sirve para estudiar el comportamiento del modelo sin rechazos, comparar respuestas frente al Qwen4 original y analizar qué filtros se han eliminado.
- Servicio conversacional multimodal: la pipeline image-text-to-text permite construir asistentes que reciben imágenes y texto, con el trunk Q6_K para mayor fidelidad o NVFP4 para menor footprint.
- Inferencia con decodificación especulativa: emparejando el trunk con `dflash2-Qwen4-35B-A3B-Q8_0.gguf` se puede acelerar la generación en entornos llama.cpp, útil en pipelines de baja latencia.
- Compartición de la tabla PLE en multi-perfil: un mismo servidor puede alojar varios perfiles de Qwen4-35B-A3B (Q6_K y NVFP4) apuntando a la misma tabla PLE en disco, reduciendo el almacenamiento y la VRAM agregada.
- Evaluación comparativa de cuantizaciones: el repositorio ofrece dos niveles de cuantización del mismo modelo base, lo que permite medir la degradación de calidad entre Q6_K y NVFP4 en tareas concretas.
- Fine-tuning o experimentación sobre el modelo base: al estar bajo licencia Apache 2.0, se puede usar como punto de partida para ajustes posteriores, siempre que se respeten las condiciones de la licencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el trunk Q6_K ocupa 29,5 GB en disco; el NVFP4 ocupa 21,4 GB. A esto hay que sumar el espacio de trabajo de contexto y la tabla PLE, que se carga desde disco con 0 GiB de VRAM/GTT según el autor.
- GPU recomendadas: el tag `blackwell` indica soporte para GPUs NVIDIA de arquitectura Blackwell (serie RTX 50 y datacenter Blackwell). El NVFP4 está pensado específicamente para este hardware.
- ¿Cabe en consumer GPU? El NVFP4 de 21,4 GB podría caber en GPUs consumer de 24 GB o más (por ejemplo, RTX 4090 o modelos Blackwell de gama alta), siempre que se gestione la tabla PLE externamente. El Q6_K de 29,5 GB requiere GPUs de 32 GB o más.
- Opciones de despliegue: llama.cpp con soporte del flag `--ple` y del formato NVFP4; el autor menciona compatibilidad con endpoints. No se confirma soporte en vLLM, TGI u Ollama en la información disponible.
- Latencia y throughput: no disponibles. La decodificación especulativa mediante `dflash2` puede mejorar el throughput, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-GGUF (este) | 35B totales, ~3B activos | no disponible | Q6_K, NVFP4 | Apache 2.0 | Hugging Face, 0 descargas |
| Qwen/Qwen4-35B-A3B (base) | 35B totales, ~3B activos | no disponible | safetensors y otras | Apache 2.0 | Hugging Face (oficial) |
| dealignai/Qwen4-35B-A3B-UNCENSORED-GGUF | 35B totales, ~3B activos | no disponible | GGUF uncensored | no disponible en la informacion | Hugging Face |
| RadixArk/Qwen4-35B-A3B-NVFP4 | 35B totales, ~3B activos | no disponible | NVFP4 | no disponible en la informacion | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Variante uncensored: se ha eliminado el alineamiento de seguridad, por lo que puede generar contenido que el modelo base rechazaría. No es adecuada para producción orientada al público sin filtros adicionales.
- Riesgo de alucinación: inherente a los modelos de lenguaje; no se han publicado evaluaciones específicas para esta cuantización.
- La tabla PLE se almacena externamente: el despliegue requiere emparejar el trunk con los ficheros `UD-Q5_K_M` o `Q8_0` de Unsloth y el `mmproj-BF16.gguf`; un uso incorrecto del flag `--ple` impide la carga.
- El NVFP4 está orientado a hardware Blackwell; en GPUs anteriores puede no ser compatible o rendir peor.
- No se dispone de información sobre idiomas soportados ni longitud de contexto, lo que limita la planificación de despliegues multilingües o de contexto largo.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantías y la responsabilidad sobre el contenido generado recae en el usuario.
- Repositorio sin descargas ni likes: no hay evidencia de validación por parte de la comunidad.
- El tag `endpoints_compatible` sugiere despliegue como servicio, pero no se documentan los requisitos exactos de configuración.

## Enlaces

- Hugging Face: https://huggingface.co/empyrealworks/Qwen4-35B-A3B-Uncensored-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Fuente uncensored GGUF: https://huggingface.co/dealignai/Qwen4-35B-A3B-UNCENSORED-GGUF
- Fuente NVFP4: https://huggingface.co/RadixArk/Qwen4-35B-A3B-NVFP4
- GGUF de Unsloth (para emparejar PLE): https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
