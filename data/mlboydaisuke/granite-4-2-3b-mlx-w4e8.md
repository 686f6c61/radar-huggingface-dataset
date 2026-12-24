# mlboydaisuke/granite-4.2-3b-MLX-w4e8

## Resumen

`mlboydaisuke/granite-4.2-3b-MLX-w4e8` es una cuantización en formato MLX del modelo `ibm-granite/granite-4.2-3b` de IBM, preparada por el usuario mlboydaisuke para ejecutarse con `mlx-lm` en Mac con Apple Silicon. No es un modelo nuevo, sino una conversión con cuantización afín (affine quantization) de 4 bits para las capas lineales del cuerpo y de 8 bits para el embedding de tokens, con un tamaño de grupo de 32 y `bfloat16` en los tensores pequeños como las capas de normalización.

Su propósito explícito es servir de referencia reproducible en el benchmark `edge-llm-bench`, que compara runtimes solo cuando cada uno almacena cada grupo de pesos con el mismo número de bits. La cuantización coincide en anchura con la variante `int4` de LiteRT (`litert-community/granite-4.2-3b`) y con el GGUF `Q4_0-emb-Q8_0` de `mlboydaisuke/edge-llm-bench-files`, lo que permite comparar `mlx-lm`, LiteRT y llama.cpp sobre un mismo esquema de bits.

Es relevante para desarrolladores que quieran evaluar modelos de 3.000 millones de parámetros en portátiles Apple con memoria unificada, y para quienes trabajen en mediciones de rendimiento entre runtimes. El repositorio ocupa 2,4 GB y declara licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base `ibm-granite/granite-4.2-3b`); detalles internos del base no disponibles en la informacion proporcionada |
| Parametros totales | No disponible de forma verificada; el recuento de parametros del repo no esta verificado y no se debe inferir de el |
| Parametros activos | No disponible (no consta que el modelo base sea MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | MLX affine quantization: 4 bits en todas las capas lineales del cuerpo, 8 bits en `embed_tokens`, 4 bits en el output head, `bfloat16` en 81 tensores pequenos como las normas; `group_size` de 32 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX (`safetensors`), libreria `mlx`; repo de 2,4 GB |

## Arquitectura y entrenamiento

La informacion disponible describe la cuantizacion, no la arquitectura interna ni el proceso de entrenamiento del modelo base. Se sabe que parte de `ibm-granite/granite-4.2-3b` en la revision `4e9c275e232f10211ec88644d106a1f6a1b60e06` y que la conversion se hizo con `mlx-lm` 0.32.2 aplicando `mlx_lm.convert` con `q_bits=4`, `q_group_size=32` y un predicado de cuantizacion personalizado (`quant_predicate`) que devuelve `False` para los modulos sin metodo `to_quantized`, `{"bits": 8, "group_size": 32}` para rutas que contienen `embed_tokens` y `{"bits": 4, "group_size": 32}` para el resto. Los tensores pequenos, como las 81 normas, quedan en `bfloat16` sin cuantizar.

No hay datos disponibles sobre numero de tokens de entrenamiento, composicion del dataset ni uso de RLHF o DPO. Tampoco se han proporcionado innovaciones tecnicas del modelo base; la unica particularidad de este repositorio es la cuantizacion uniformada en anchos de bit para permitir comparaciones entre runtimes.

## Capacidades

- Generacion de texto conversacional (`pipeline_tag: text-generation`, tags `conversational` y `text-generation`).
- Soporte de plantilla de chat configurable: el ejemplo de la model card usa `--chat-template-config '{"enable_thinking": false}'`, lo que indica que la plantilla admite alternar un modo de razonamiento mediante etiquetas think.
- Ejecucion en Apple Silicon mediante `mlx-lm` (probado con la version 0.32.2 en un Apple M4 Max).
- Razonamiento, codigo, matematicas, tool calling, agentes, vision o audio: no disponible, no se han descrito en la informacion proporcionada.
- Capacidades multilingues: no disponible.

## Casos de uso

- Prototipado local en Mac con Apple Silicon: cargar el modelo con `mlx_lm.generate` o integrarlo con el API de Python de `mlx-lm` para probar prompts y plantillas de chat sin GPU dedicada.
- Benchmarking entre runtimes: ejecutar el mismo modelo y el mismo esquema de bits (4 en cuerpo, 8 en embedding) en `mlx-lm`, LiteRT (`granite-4.2-3b_int4.litertlm`) y llama.cpp (`Q4_0-emb-Q8_0.gguf`) para comparar latencia y throughput con condiciones equivalentes, tal como propone `edge-llm-bench`.
- Generacion de texto en aplicaciones de escritorio para macOS: integrar el modelo como motor de respuestas offline en utilidades locales, aprovechando el formato MLX y la memoria unificada del SoC.
- Evaluacion de cuantizacion: usar este checkpoint junto a la version sin cuantizar de `ibm-granite/granite-4.2-3b` para medir la degradacion introducida por 4 bits en cuerpo y 8 bits en embedding.
- Pruebas de plantillas con modo de razonamiento: activar o desactivar `enable_thinking` en la plantilla de chat para comparar el comportamiento con y sin bloque de razonamiento en tareas de generacion.
- Reproducibilidad de conversiones: reutilizar el script de `mlx_lm.convert` documentado en la model card como plantilla para cuantizar otros modelos de 3B con el mismo esquema (4 bits cuerpo, 8 bits embedding, `group_size` 32).
- Formacion y experimentacion academica: disponer de una variante ligera y de licencia Apache 2.0 para ejercicios de ajuste fino o analisis de comportamiento en entornos sin acceso a servidores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM o memoria unificada estimada: no se indica en la informacion proporcionada. El repositorio de pesos ocupa 2,4 GB, pero el recuento de parametros no esta verificado, por lo que no se debe derivar de ese dato una cifra de VRAM.
- Hardware de referencia: la model card indica que se probo con `mlx-lm` 0.32.2 en un Apple M4 Max.
- Compatibilidad: el formato MLX esta pensado para Apple Silicon (Mac con chip M); no se documenta soporte para GPU NVIDIA ni AMD.
- Cabe en GPU de consumo: no disponible para GPUs dedicadas; en Mac con Apple Silicon es el entorno objetivo declarado.
- Opciones de despliegue: `mlx-lm` (comando `mlx_lm.generate` y API de Python). No se documentan vLLM, llama.cpp, Ollama ni TGI para este repositorio concreto; la version GGUF existe por separado en `mlboydaisuke/edge-llm-bench-files`.
- Latencia y throughput: no disponible; la model card no publica cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `mlboydaisuke/granite-4.2-3b-MLX-w4e8` | No disponible (base de ~3B) | No disponible | MLX 4 bits cuerpo, 8 bits embedding, `group_size` 32 | Apache 2.0 | Hugging Face, libreria `mlx` |
| `mlboydaisuke/granite-4.2-3b-Q4_0-emb-Q8_0.gguf` | No disponible (mismo base) | No disponible | GGUF Q4_0 con embedding Q8_0 | Apache 2.0 (heredada del base) | Hugging Face, runtime llama.cpp |
| `litert-community/granite-4.2-3b` (`granite-4.2-3b_int4.litertlm`) | No disponible (mismo base) | No disponible | LiteRT int4 con los mismos anchos de bit | Apache 2.0 (heredada del base) | Hugging Face, runtime LiteRT |
| `ibm-granite/granite-4.2-3b` (modelo base) | No disponible en la informacion proporcionada | No disponible | Sin cuantizar | Apache 2.0 | Hugging Face, safetensors |

Los tres checkpoints cuantizados comparten anchos de bit por grupo, lo que permite comparar runtimes en igualdad de condiciones. No se dispone de datos de rendimiento ni de contexto para realizar una comparativa numerica.

## Limitaciones y advertencias

- Es una cuantizacion de 4 bits, con posible perdida de calidad frente al modelo base; no se publican evaluaciones que cuantifiquen esa degradacion.
- No se documentan sesgos ni riesgos de alucinacion especificos en la informacion proporcionada; al ser un modelo de generacion de texto de 3B, conviene validar sus salidas en produccion.
- La longitud de contexto y los idiomas soportados no estan disponibles, por lo que no se puede garantizar su comportamiento en conversaciones largas ni en castellano.
- La licencia declarada es Apache 2.0, pero la propia model card senala que el repositorio de origen no tiene archivo de licencia y que la afirmacion de Apache 2.0 proviene de su README; conviene verificar la procedencia legal antes de uso comercial.
- El modelo solo esta pensado para ejecutarse en Apple Silicon con `mlx-lm`; no es directamente desplegable en servidores con GPU NVIDIA.
- No hay resultados de benchmarks publicados para este checkpoint.
- La informacion sobre el recuento de parametros no esta verificada en la ficha de Hugging Face y no debe usarse para derivar requisitos de memoria.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/mlboydaisuke/granite-4.2-3b-MLX-w4e8
- Modelo base: https://huggingface.co/ibm-granite/granite-4.2-3b
- Repositorio del benchmark: https://github.com/john-rocky/edge-llm-bench
- Variante LiteRT: https://huggingface.co/litert-community/granite-4.2-3b
- Variante GGUF para comparacion: https://huggingface.co/mlboydaisuke/edge-llm-bench-files
- Licencia en el repo: https://huggingface.co/mlboydaisuke/granite-4.2-3b-MLX-w4e8/blob/main/LICENSE
