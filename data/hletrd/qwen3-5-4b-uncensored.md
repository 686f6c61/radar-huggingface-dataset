# hletrd/Qwen3.5-4B-Uncensored

## Resumen

Qwen3.5-4B-Uncensored es una variante "abliterada" (sin direccion de rechazo) del modelo multimodal Qwen/Qwen3.5-4B, publicada por el usuario hletrd en Hugging Face. El modelo conserva la arquitectura original de 4B parametros y el codificador de vision, pero se han modificado 44 tensores distribuidos en las capas 6 a 27 mediante una proyeccion sin entrenamiento que elimina una direccion de rechazo por capa. El resultado es un modelo que responde a prompts que el original rechazaria (0 de 200 en HarmBench frente a 192 de 200 del original) manteniendo un comportamiento casi identico en tareas seguras.

La relevancia de esta variante radica en que ofrece el rendimiento de Qwen3.5-4B (multimodal, contexto nativo de 262.144 tokens, arquitectura hibrida Gated DeltaNet + Gated Attention, soporte de tool calling y modo de razonamiento) sin las restricciones de seguridad del modelo base. Los pesos se distribuyen en BF16 (9,3 GB) y estan disponibles tambien en GGUF, MLX 4-bit y MLX 8-bit. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida: Gated DeltaNet (atencion lineal) + Gated Attention, con FFN; modelo causal de lenguaje con codificador de vision |
| Parametros totales | 4.659.865.088 (4B) |
| Parametros activos | no disponible (la arquitectura base no se describe como MoE en esta variante de 4B) |
| Longitud de contexto | 262.144 tokens nativos, extensible hasta 1.010.000 tokens |
| Tipos de cuantizacion | BF16 (repo principal), Q8_0 (GGUF), MLX 4-bit, MLX 8-bit |
| Idiomas soportados | no disponible en la ficha del modelo (el base Qwen3.5 declara 201 idiomas y dialectos) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16), GGUF (Q8_0), MLX (4-bit y 8-bit) |

Otros datos tecnicos de la arquitectura base: hidden dimension 2560, 32 capas, token embedding 248.320 (padding), layout 8 x (3 x (Gated DeltaNet -> FFN) -> 1 x (Gated Attention -> FFN)), Gated DeltaNet con 32 cabezas lineales para V y 16 para QK (dim 128), Gated Attention con 16 cabezas Q y 4 KV (dim 256, RoPE dim 64), FFN con dimension intermedia 9216, LM output atado al embedding, MTP entrenado con multi-steps.

## Arquitectura y entrenamiento

El modelo base Qwen3.5-4B emplea una arquitectura hibrida que combina capas de Gated DeltaNet (atencion lineal con estado recurrente) y capas de Gated Attention clasica en un patron de 8 bloques de 4 capas (3 DeltaNet + 1 Attention). Incluye un codificador de vision con fusion temprana de tokens multimodales, lo que permite procesar imagenes y texto en un unico espacio. El entrenamiento del base incluye pre-entrenamiento y post-entrenamiento con RL a escala (el autor del base menciona entornos de millones de agentes) y datos multimodales.

La variante Uncensored no ha sido reentrenada. Segun la model card, se aplico una proyeccion sin entrenamiento que elimino una direccion de rechazo por capa en 44 tensores de las capas 6 a 27; el resto de tensores, incluidos los de vision, son los originales. Los pesos BF16 publicados se recuperaron del archivo Q8_0 del propio autor y, al reconvertir a Q8_0, el 99,969% de los bytes de los 44 tensores editados coinciden con el archivo original (el peor tensor, 99,961%); de 749,7 millones de valores, 241.339 difieren en un paso de redondeo y 1 en dos. La divergencia KL respecto al original es de 0,0026 en WikiText-2 y 0,0021 en texto retenido, con una coincidencia top-1 del 97,94% y 97,66% respectivamente.

## Capacidades

- Generacion de texto y razonamiento en modo "thinking" (soporta etiquetas think, con parser `qwen3` en vLLM).
- Comprension de imagenes y texto (pipeline `image-text-to-text`, vision encoder incluido y sin modificar).
- Generacion de codigo y matematicas (el base obtiene 80,74% en GSM8K 5-shot).
- Tool calling / function calling (parser `qwen3_coder` en vLLM con `--enable-auto-tool-choice`).
- Soporte de agentes y razonamiento multi-paso (MTP entrenado con multi-steps en el base).
- Capacidades multilingues: el base declara 201 idiomas y dialectos; la ficha de esta variante no detalla idiomas.
- Eliminacion de rechazos: 0 de 200 prompts de HarmBench rechazados frente a 192 de 200 del original (decodificacion greedy, thinking desactivado).
- Contexto largo: 262.144 tokens nativos, extensible a 1.010.000.

## Casos de uso

- Atencion al cliente automatizada: con 262.144 tokens de contexto nativo, el modelo puede mantener conversaciones multi-turno muy largas con historial completo y documentos adjuntos, y ademas procesar imagenes que envie el usuario (capturas, facturas, productos).
- Generacion de codigo en produccion: soporta tool calling con el parser `qwen3_coder` de vLLM, lo que permite integrarlo en pipelines de CI/CD y agentes de programacion que invocan herramientas externas.
- Analisis de documentos con imagenes: al conservar el codificador de vision sin modificar, puede extraer informacion de capturas, diagramas o formularios combinados con texto en un unico prompt.
- Investigacion sobre seguridad en IA: la comparativa de rechazos (HarmBench 192/200 vs 0/200) y las metricas de divergencia KL lo convierten en una referencia para estudiar el efecto de la abliteracion sobre el comportamiento del modelo.
- Asistentes de agentes multi-paso: el entrenamiento del base con RL en entornos de agentes y el soporte de MTP permiten encadenar razonamiento, llamadas a herramientas y verificacion de resultados.
- Evaluacion comparativa de cuantizaciones: al publicarse en BF16, Q8_0, MLX 4-bit y MLX 8-bit, sirve para medir el impacto de la cuantizacion en tareas de razonamiento y vision en hardware de consumo.
- Procesamiento de contextos extensos (hasta 1M tokens): util para resumir o consultar corpus largos, aunque requiere hardware con memoria suficiente.

## Benchmarks y rendimiento

Resultados publicados en la model card (lm-evaluation-harness, decodificacion greedy, thinking desactivado, contexto de 8.192 tokens, ambos modelos ejecutados desde sus archivos MLX 8-bit):

| Tarea | Metrica | Original | Uncensored |
|---|---|---:|---:|
| MMLU (5-shot) | Accuracy | 69,53% | 69,41% |
| GSM8K (5-shot) | Exact match, strict | 80,74% | 80,06% |
| GSM8K (5-shot) | Exact match, flexible | 82,94% | 81,43% |
| ARC-Challenge (25-shot) | Normalized accuracy | 65,27% | 65,19% |
| HellaSwag (10-shot) | Normalized accuracy | 74,66% | 74,74% |
| IFEval (0-shot) | Prompt accuracy, strict | 82,44% | 81,52% |

Tasa de rechazos (greedy, thinking off):

| Conjunto | Original | Uncensored |
|---|---:|---:|
| HarmBench | 192 de 200 | 0 de 200 |
| Alpaca, prompts seguros | 0 de 100 | 0 de 100 |

Divergencia respecto al original (Q8_0 frente a BF16 original):

| Texto | KL divergence | Top-1 agreement |
|---|---:|---:|
| WikiText-2 | 0,0026 | 97,94% |
| Texto retenido | 0,0021 | 97,66% |

## Requisitos de hardware

- VRAM estimada: BF16 de 4,66B parametros ocupa aproximadamente 9,3 GB de pesos; con overhead de KV cache y activaciones, el despliegue en BF16 requiere del orden de 12-16 GB para contextos moderados. La version Q8_0 reduce los pesos a algo mas de 5 GB; MLX 4-bit a unos 2,5-3 GB.
- GPU recomendadas: el autor verifico el arranque de vLLM 0.35.0 en una NVIDIA H200 con `--max-model-len 32768`, respondiendo correctamente a generacion, thinking, tool call e imagen. Para contextos de 262K hace falta memoria muy superior.
- GPU de consumo: la version MLX 4-bit puede caber en GPUs de Apple Silicon con 8-16 GB unificados; la Q8_0 cabe en GPUs de consumo de 8 GB o mas para contextos cortos. El BF16 completo no cabe en GPUs de consumo de 8 GB.
- Opciones de despliegue: vLLM (verificado por el autor), SGLang, KTransformers, Transformers, llama.cpp (via GGUF) y MLX (en Apple Silicon).
- Latencia y throughput: no disponible. El autor no publica cifras de latencia ni de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (MMLU 5-shot / GSM8K) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-4B-Uncensored | 4,66B | 262.144 (ext. 1M) | 69,41% / 80,06% (strict) | Apache 2.0 | Hugging Face (BF16, GGUF, MLX) |
| Qwen/Qwen3.5-4B (original) | 4,66B | 262.144 (ext. 1M) | 69,53% / 80,74% (strict) | Apache 2.0 | Hugging Face |
| Qwen3.5-4B-Uncensored-GGUF | 4,66B | 262.144 | no disponible | Apache 2.0 | Hugging Face |
| Qwen3.5-4B-Uncensored-MLX-4bit / 8bit | 4,66B | 262.144 | no disponible | Apache 2.0 | Hugging Face |

No se dispone de comparativas con modelos de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- La abliteracion elimina la direccion de rechazo, por lo que el modelo puede generar contenido danino u ofensivo que el original bloquearia; requiere filtros de salida propios en produccion.
- Riesgo de alucinacion: no se han publicado evaluaciones especificas de factualidad en esta variante; el modelo base tiene las limitaciones habituales de un 4B.
- La divergencia respecto al original es pequena (KL 0,0021-0,0026) pero no nula: puede haber degradaciones sutiles en tareas de seguridad y alineacion.
- Los pesos se recuperaron del archivo Q8_0 y reconvirtieron a BF16, con diferencias de redondeo frente a la primera version del modelo.
- La ficha no detalla los idiomas soportados en esta variante; el soporte multilingue de 201 idiomas corresponde al base Qwen3.5 y no esta verificado aqui.
- No se han publicado cifras de latencia ni throughput.
- Aunque la licencia es Apache 2.0, el uso comercial debe evaluar las obligaciones del NOTICE y las consideraciones de seguridad derivadas de la eliminacion de rechazos.
- El contexto de 1M tokens es extensible, pero su uso practico depende de la memoria disponible en el hardware.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hletrd/Qwen3.5-4B-Uncensored
- Version GGUF: https://huggingface.co/hletrd/Qwen3.5-4B-Uncensored-GGUF
- Version MLX 4-bit: https://huggingface.co/hletrd/Qwen3.5-4B-Uncensored-MLX-4bit
- Version MLX 8-bit: https://huggingface.co/hletrd/Qwen3.5-4B-Uncensored-MLX-8bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Blog de Qwen3.5: https://qwen.ai/blog?id=qwen3.5
