# hubaak/Qwen3.8-Pruned-23B-NVFP4

## Resumen

Qwen3.8-Pruned-23B-NVFP4 es una versión experimental del modelo Qwen3.8-27B de Qwen, podada estructuralmente y cuantizada por el usuario hubaak. Mantiene las 64 capas del decodificador del modelo original, pero reduce el número de parámetros de texto a 22,62 mil millones (etiquetados comercialmente como 23B) y combina pesos NVFP4 en las MLP y en la cabeza de salida con pesos FP8 en las proyecciones principales de atención. El resultado ocupa 19,51 GB repartidos en tres shards de safetensors.

El modelo está pensado para generación de texto y ha sido probado con Transformers y con vLLM para servir chat en local. Su interés radica en que reduce el peso del checkpoint original (27B) manteniendo la profundidad de la red, lo que permite ejecutarlo en GPUs con menos memoria a costa de un aumento medido de la perplejidad (entre +3,24 % y +9,43 % según el conjunto de evaluación).

La ficha se basa en la información publicada por el autor; no hay resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) ni datos sobre el proceso de poda o de entrenamiento posterior.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con anchos de capa variables (modelo podado); 64 capas de decodificador |
| Parametros totales | 22,62 mil millones de parámetros de texto (incluye la cabeza de salida); excluye el codificador de visión y los pesos auxiliares de predicción, que sí se incluyen en la descarga |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la documentación; el servidor vLLM de ejemplo limita a 8.192 tokens (prompt + respuesta) por defecto |
| Tipos de cuantizacion | NVFP4 (MLP y cabeza de salida) y FP8 (proyecciones principales de atención) |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (3 shards, 19,51 GB / 18,17 GiB) |

## Arquitectura y entrenamiento

El modelo es una poda estructural del Qwen3.8-27B original. Conserva las 64 capas del decodificador, pero cada capa tiene un ancho distinto, por lo que no puede cargarse con un loader estándar que asuma una única dimensión: Transformers utiliza el cargador personalizado incluido en `modeling_pruned.py`. La cuantización combina NVFP4 para los bloques MLP y la cabeza de salida con FP8 para las proyecciones de atención principales, lo que reduce el tamaño del checkpoint a 19,51 GB.

No se han publicado detalles sobre el proceso de poda (criterio de selección de canales o neuronas, datos de calibración), sobre el número de tokens de entrenamiento ni sobre si hubo un paso de recuperación o fine-tuning tras la poda. Tampoco se documenta el uso de RLHF, DPO u otras técnicas de alineación. El modelo incluye un codificador de visión y pesos auxiliares de predicción en la descarga, pero el autor indica que solo se ha probado la inferencia de texto.

## Capacidades

- Generación de texto conversacional en formato chat (con plantilla de chat aplicada mediante `apply_chat_template`).
- Modo de razonamiento controlable: la plantilla de chat admite el parámetro `enable_thinking` (etiquetas think internas), aunque los ejemplos del autor usan decodificación greedy con el razonamiento desactivado.
- Generación de código y animaciones HTML: el autor muestra un ejemplo de generación de una animación HTML en un prompt en chino, con resultado calificado por el propio autor como "abstracto pero visible".
- Capacidad de imagen a texto declarada en los tags del repositorio (`image-text-to-text`, `qwen3_5`), aunque no se ha probado ni documentado su funcionamiento.
- Soporte de tool calling / function calling: no documentado.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingües: no documentadas; el autor usa prompts en chino e inglés.

## Casos de uso

- Inferencia de texto en local con Transformers: el checkpoint puede cargarse desde disco con `trust_remote_code=True` y ejecutarse en una GPU CUDA sin recastear los pesos empaquetados; adecuado para experimentación y pruebas de generación con prompts cortos.
- Servicio de chat local con vLLM: el repositorio incluye `serve.sh` y una extensión de worker (`qwen38_widths.py`) que lee el ancho de cada capa desde `config.json` y expone una API compatible con OpenAI en `127.0.0.1:8000`; útil para prototipos de asistentes conversacionales en una sola GPU.
- Investigación sobre poda estructural: al conservar las 64 capas con anchos variables, sirve como caso de estudio para evaluar el impacto de la poda en perplejidad frente al modelo base (incrementos de +3,24 % a +9,43 % en los conjuntos medidos).
- Evaluación de cuantización NVFP4/FP8: el checkpoint permite comparar el rendimiento de una mezcla NVFP4 + FP8 frente al Qwen3.8-27B-NVFP4 original de NVIDIA usando el mismo decodificador de referencia.
- Generación de código creativo y prototipos HTML: el ejemplo del autor (animación de bicicleta y pelícano) muestra que el modelo puede producir código funcional para demos visuales, aunque con calidad irregular.
- Despliegue en entornos con memoria limitada: con 19,51 GB de pesos, el modelo cabe en GPUs de 24 GB o más si se ajusta la fracción de memoria de vLLM (el script usa 50 % por defecto y admite valores como 0,80).

## Benchmarks y rendimiento

El autor publica únicamente una comparativa de perplejidad (PPL) frente al Qwen3.8-27B-NVFP4 original de NVIDIA, usando el mismo decodificador de referencia y las mismas posiciones de tokens reservadas. Menor PPL es mejor; el cambio es relativo al modelo 27B original.

| Conjunto de evaluacion | Texto puntuado | Tokens | PPL 27B original | PPL 23B podado | Cambio |
|---|---|---:|---:|---:|---:|
| Drafter | Texto completo | 221.065 | 2,00373 | 2,19275 | +9,43 % |
| WikiText-2 | Texto completo | 21.300 | 5,90951 | 6,37645 | +7,90 % |
| SmolTalk2 | Texto completo | 22.282 | 3,13414 | 3,23557 | +3,24 % |
| WebDev | Texto completo | 21.250 | 63,794 | no disponible en el extracto | no disponible |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos ocupan 19,51 GB (18,17 GiB); hay que sumar la caché KV y el runtime. El script de vLLM usa por defecto el 50 % de la memoria de GPU y permite ajustarlo (por ejemplo, `--gpu-memory-utilization 0.80`).
- GPU recomendadas: no especificadas por el autor. Por tamaño de pesos, encajan GPUs de 24 GB o más (RTX 4090, L40S, A100 40/80 GB, H100) siempre que se ajuste la fracción de memoria; en GPUs de 24 GB el margen es reducido.
- Cabe en consumer GPU: sí, en principio en RTX 4090 (24 GB) con ajuste de memoria, aunque no está verificado por el autor.
- Opciones de despliegue: Transformers 5.25.1 con `trust_remote_code=True` y FlashInfer (`flashinfer-python[cu13]==0.7.6.post1`); vLLM 0.35.0 con la extensión de worker incluida. No se documenta soporte para llama.cpp, Ollama ni TGI.
- Entorno probado: Linux, Python 3.12, PyTorch `2.14.0+cu130` y driver compatible con CUDA 13. La primera ejecución puede tardar más por la compilación de kernels.
- Latencia y throughput: no disponibles. El servidor vLLM de ejemplo procesa una secuencia cada vez.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-Pruned-23B-NVFP4 (este) | 22,62B de texto | No disponible (servidor de ejemplo: 8.192 tokens) | PPL WikiText-2 6,37645; Drafter 2,19275 | Apache 2.0 | Hugging Face, 49 descargas |
| Qwen3.8-27B-NVFP4 (NVIDIA) | 27B (modelo base cuantizado) | No disponible | PPL WikiText-2 5,90951; Drafter 2,00373 | No disponible en la información | Hugging Face (nvidia/Qwen3.8-27B-NVFP4) |
| Qwen3.8-27B (Qwen) | 27B | No disponible | Modelo base de referencia | No disponible en la información | Hugging Face (Qwen/Qwen3.8-27B) |

El modelo podado sacrifica entre un 3,24 % y un 9,43 % de perplejidad frente al 27B-NVFP4 a cambio de un checkpoint más pequeño (19,51 GB frente al tamaño del original, no especificado en la información). No hay datos de benchmarks de tareas para comparar con otras alternativas de la misma categoría.

## Limitaciones y advertencias

- Modelo experimental: el propio autor lo etiqueta como tal y advierte de que no lo ha probado mucho en tareas distintas del ejemplo mostrado; la calidad del código generado puede ser irregular.
- Incremento de perplejidad medido de hasta +9,43 % (Drafter) y +7,90 % (WikiText-2) respecto al 27B original.
- Los anchos de capa variables exigen el cargador personalizado `modeling_pruned.py`; un loader estándar puede fallar por desajuste de formas de tensor.
- La extensión de vLLM depende de internals de la versión 0.35.0; otras versiones pueden requerir cambios.
- El código Python incluido en el repositorio debe revisarse antes de ejecutarlo (`trust_remote_code=True`).
- Solo se ha probado la inferencia de texto; el codificador de visión y los pesos auxiliares incluidos en la descarga no están verificados.
- Idiomas soportados no documentados; no hay garantía de calidad multilingüe.
- Sesgos conocidos: no documentados.
- Riesgo de alucinación: no cuantificado; el autor no publica evaluaciones de fidelidad.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base y los pesos derivados deben cumplir también las condiciones del Qwen3.8-27B original (no detalladas en la información disponible).
- Contexto máximo real no documentado; el límite de 8.192 tokens del servidor de ejemplo es una configuración del script, no necesariamente el máximo del modelo.

## Enlaces

- Hugging Face: https://huggingface.co/hubaak/Qwen3.8-Pruned-23B-NVFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Referencia de comparación (NVIDIA): https://huggingface.co/nvidia/Qwen3.8-27B-NVFP4
- Guía de descarga de Hugging Face CLI: https://huggingface.co/docs/huggingface_hub/guides/download
