# mlboydaisuke/MiniCPM5-1B-MLX-w4h8

## Resumen

MiniCPM5-1B-MLX-w4h8 es una version cuantizada en formato MLX de MiniCPM5-1B, el modelo de 1.000 millones de parametros publicado por OpenBMB. La ha generado el usuario mlboydaisuke mediante `mlx_lm.convert` (mlx-lm 0.32.2) con cuantizacion afina por grupos de 32 y anchuras mixtas: 4 bits en todas las capas lineales del cuerpo y 8 bits en el token embedding y en la cabeza de salida.

El objetivo declarado es servir de punto de comparacion reproducible en el banco edge-llm-bench, que solo compara runtimes cuando cada uno almacena cuerpo, embedding y cabeza con las mismas anchuras de cuantizacion. En concreto, sus anchuras coinciden con las de `minicpm_wi4b32_wi8_afp32.litertlm` (litert-community/MiniCPM5-1B) y con el GGUF `MiniCPM5-1B-q4_0-head-emb-q8_0.gguf` del propio autor.

Es relevante porque permite ejecutar un modelo conversacional de ~1B en Apple Silicon con mlx-lm y validar que la precision de embedding y cabeza a 8 bits no degrada la generacion frente a un Q4 uniforme. El repositorio ocupa 0,9 GB y la licencia heredada es Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Llama (tag `llama` en el repositorio); arquitectura interna de MiniCPM5-1B no detallada en la informacion disponible |
| Parametros totales | ~1.000 millones segun el nombre del modelo base (recuento sin verificar) |
| Parametros activos | No aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | MLX affine: 4 bits y grupo 32 en capas lineales del cuerpo; 8 bits y grupo 32 en `embed_tokens` y `lm_head`; tensores pequenos (49, como normas) en bfloat16 |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (formato MLX, libreria `mlx`) |

## Arquitectura y entrenamiento

La ficha disponible no documenta la arquitectura interna ni el entrenamiento de MiniCPM5-1B; solo indica que el modelo base pertenece a la familia Llama y que esta variante es una conversion cuantizada. No consta numero de tokens de entrenamiento, composicion del dataset, ni si hubo RLHF, DPO o pre-entrenamiento con datos sinteticos.

Lo que si se documenta es el procedimiento de cuantizacion: a partir de la revision `ac83f813ba7da263c51a9f3ec37c2072597e54af` de openbmb/MiniCPM5-1B se aplica `convert` de mlx-lm 0.32.2 con `quant_predicate` que asigna `{bits: 8, group_size: 32}` a los modulos cuyo path contiene `embed_tokens` o `lm_head` y `{bits: 4, group_size: 32}` al resto de capas lineales con metodo `to_quantized`. Los tensores que no son lineales (normas y similares) se mantienen en bfloat16. El resultado esta verificado de forma basica: cuatro preguntas cortas respondidas correctamente con mlx-lm 0.32.2 sobre CPU Linux x86_64.

## Capacidades

- Generacion de texto en modo conversacional (`pipeline_tag: text-generation`, tags `conversational` y `base_model`).
- Ejecucion local en Apple Silicon via mlx-lm y en CPU Linux x86_64 segun la model card.
- Comparacion reproducible de runtimes en edge-llm-bench gracias a anchuras de cuantizacion equivalentes a las variantes LiteRT y GGUF.
- Razonamiento, codigo, matematicas o tool calling: no documentados en la informacion disponible.
- Capacidades multilingues: no documentadas.
- Capacidades especiales (modo thinking, vision, audio): no disponibles.

## Casos de uso

- Benchmark de runtimes en Apple Silicon: usar esta variante junto con las de litert-community y GGUF bajo las mismas anchuras (4 bits cuerpo / 8 bits embedding y cabeza) para comparar throughput y calidad de mlx-lm frente a LiteRT-LM y llama.cpp.
- Prototipado de asistentes conversacionales locales: el modelo cabe en un Mac con Apple Silicon y se lanza con una linea de `mlx_lm.generate`, adecuado para demos de chat sin GPU dedicada.
- CI de regresion de cuantizacion: fijar este checkpoint como referencia de calidad y medir si una nueva cuantizacion w4a8 introduce derivas en respuestas cortas.
- Aplicaciones offline en portatiles: generacion de texto en local con un repositorio de 0,9 GB para tareas de resumen o clasificacion de prompts, sin dependencias de nube.
- Pruebas de compatibilidad de mlx-lm: servir como smoke test de versiones de mlx-lm en entornos Linux y macOS.
- Evaluacion de precision mixta: analizar el impacto de mantener embedding y cabeza a 8 bits frente a un Q4 uniforme en un modelo de ~1B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica verificacion recogida en la model card es cualitativa: con mlx-lm 0.32.2 en CPU Linux x86_64 el modelo respondio correctamente a cuatro preguntas cortas.

## Requisitos de hardware

- Peso en disco del repositorio: 0,9 GB; huella de inferencia del orden del GB de RAM/VRAM.
- Ejecucion verificada en Apple Silicon (con mlx-lm 0.32.2) y en CPU Linux x86_64.
- Cabe en GPU consumer y en Mac con memoria unificada; no requiere A100 ni H100.
- Despliegue: libreria `mlx` y `mlx-lm` (comando `mlx_lm.generate --model mlboydaisuke/MiniCPM5-1B-MLX-w4h8 --prompt "Hello" --max-tokens 256`). vLLM, TGI, llama.cpp y Ollama no aplican a este formato; para esos entornos usela variante GGUF o LiteRT equivalente.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Formato |
|---|---|---|---|---|---|
| mlboydaisuke/MiniCPM5-1B-MLX-w4h8 | ~1B (sin verificar) | No disponible | 4 bits cuerpo, 8 bits embedding y cabeza | Apache-2.0 | safetensors MLX |
| litert-community/MiniCPM5-1B (`minicpm_wi4b32_wi8_afp32.litertlm`) | ~1B | No disponible | mismas anchuras (4 / 8 bits) | no disponible en la informacion | litertlm |
| mlboydaisuke/edge-llm-bench-files (`MiniCPM5-1B-Q4-0-head-emb-Q8-0.gguf`) | ~1B | No disponible | mismas anchuras (4 / 8 bits) | no disponible en la informacion | GGUF |
| openbmb/MiniCPM5-1B | ~1B | No disponible | bfloat16 original | Apache-2.0 | safetensors |

## Limitaciones y advertencias

- Es una cuantizacion a 4 bits en el cuerpo: puede perder precision en tareas sensibles a matices frente al modelo base en bfloat16.
- Solo es utilizable en entornos con soporte MLX (Apple Silicon y CPU); no sirve directamente para vLLM, TGI, Ollama o llama.cpp.
- El recuento de parametros (~1B) proviene del nombre del modelo y no esta verificado; no infieras VRAM exacta a partir de el, usa el tamano de repo de 0,9 GB.
- No hay datos de benchmarks, idiomas soportados ni contexto maximo en la informacion disponible.
- La procedencia de la licencia es indirecta: el README del repositorio fuente declara Apache-2.0 aunque no contiene fichero LICENSE en la revision citada; el usuario ha incluido el texto estandar de Apache-2.0.
- Riesgo de alucinacion propio de un modelo de ~1B no evaluado; no usar en produccion sin validacion previa.
- Revision de pesos fijada a `ac83f813ba7da263c51a9f3ec37c2072597e54af`; actualizaciones posteriores del modelo base no estan incorporadas.

## Enlaces

- [Hugging Face: mlboydaisuke/MiniCPM5-1B-MLX-w4h8](https://huggingface.co/mlboydaisuke/MiniCPM5-1B-MLX-w4h8)
- [Modelo base: openbmb/MiniCPM5-1B](https://huggingface.co/openbmb/MiniCPM5-1B)
- [edge-llm-bench](https://github.com/john-rocky/edge-llm-bench)
- [litert-community/MiniCPM5-1B](https://huggingface.co/litert-community/MiniCPM5-1B)
- [mlboydaisuke/edge-llm-bench-files](https://huggingface.co/mlboydaisuke/edge-llm-bench-files)
- [LICENSE del repositorio](https://huggingface.co/mlboydaisuke/MiniCPM5-1B-MLX-w4h8/blob/main/LICENSE)
