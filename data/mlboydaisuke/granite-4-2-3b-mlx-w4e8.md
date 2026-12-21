# mlboydaisuke/granite-4.2-3b-MLX-w4e8

## Resumen

`mlboydaisuke/granite-4.2-3b-MLX-w4e8` es una version cuantizada en formato MLX del modelo `ibm-granite/granite-4.2-3b` de IBM, preparada para ejecutarse en Apple Silicon mediante la libreria `mlx-lm`. No es un modelo entrenado desde cero, sino una conversion de pesos con cuantizacion afin de 4 bits (grupo de 32) en las capas lineales del cuerpo y la cabeza de salida, y de 8 bits en el embedding de tokens, dejando los tensores pequenos (normas) en bfloat16.

Su proposito principal es servir de referencia reproducible en el banco de pruebas `edge-llm-bench`, donde se comparan distintos runtimes solo cuando cada uno almacena los grupos de pesos con el mismo numero de bits. Por eso la cuantizacion replica exactamente la de otras distribuciones del mismo modelo base (LiteRT y GGUF Q4_0 con embedding Q8_0), lo que permite comparar rendimiento sin sesgo por precision.

El repo ocupa 2,4 GB, se distribuye bajo licencia Apache 2.0 y esta pensado para inferencia local en Mac con chip de la serie M. Su relevancia es practica: ofrece una forma sencilla de ejecutar un modelo de 3 mil millones de parametros en hardware de consumo Apple con un comando de `mlx_lm.generate`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de `ibm-granite/granite-4.2-3b`; detalles de la arquitectura base no disponibles en la informacion proporcionada) |
| Parametros totales | No disponible (el recuento del repo no esta verificado; no se infiere del tamano de pesos) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Cuantizacion afin MLX: 4 bits en capas lineales del cuerpo y cabeza de salida, 8 bits en embedding de tokens, bfloat16 en tensores pequenos (normas); group size 32 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX, libreria `mlx-lm`) |

## Arquitectura y entrenamiento

La ficha corresponde a una conversion cuantizada, no a un entrenamiento nuevo. El modelo base es `ibm-granite/granite-4.2-3b`, de IBM, del que no se proporcionan en la informacion disponible detalles sobre numero de tokens de entrenamiento, composicion del dataset ni uso de RLHF o DPO. La arquitectura subyacente es la del modelo base Granite 4.2 de 3B, que no se describe en la model card de esta conversion.

La innovacion tecnica de esta distribucion es la receta de cuantizacion: se aplica cuantizacion afin de MLX con `group_size=32` y un predicado que asigna 8 bits al modulo `embed_tokens` y 4 bits al resto de modulos cuantizables, dejando sin cuantizar los tensores que no implementan `to_quantized` (normas y similares). Se genero con `mlx-lm 0.32.2` a partir de la revision `4e9c275e232f10211ec88644d106a1f6a1b60e06` del modelo base, y se probo en un Apple M4 Max con esa misma version de `mlx-lm`.

## Capacidades

- Generacion de texto conversacional (pipeline `text-generation`, tag `conversational`).
- Soporte de plantilla de chat con opcion de modo pensamiento: la model card muestra `--chat-template-config '{"enable_thinking": false}'`, lo que indica que el modelo base admite etiquetas think y modo de razonamiento desactivable.
- Ejecucion local en Apple Silicon mediante `mlx-lm`.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Tool calling, function calling, agentes, vision, audio o matematicas: no disponibles en la informacion proporcionada.

## Casos de uso

- Inferencia local en Mac para prototipado: ejecutar el modelo con `mlx_lm.generate` en un Apple M4 Max para probar prompts y plantillas de chat sin depender de la nube, aprovechando la cuantizacion de 4 bits para reducir el uso de memoria.
- Benchmarking comparativo de runtimes: usar esta distribucion como referencia en `edge-llm-bench`, ya que su esquema de bits por grupo coincide con las versiones LiteRT y GGUF del mismo modelo y permite comparar latencia y throughput en igualdad de precision.
- Evaluacion de calidad tras cuantizacion: comparar las respuestas del modelo base en bfloat16 frente a esta version w4e8 para medir la degradacion introducida por la cuantizacion de 4 bits en el cuerpo y de 8 bits en el embedding.
- Asistente conversacional offline en estaciones de trabajo Apple: desplegar un chatbot de texto con `mlx-lm` en un Mac de sobremesa o portatil con chip M, con el modo pensamiento desactivado para respuestas mas rapidas.
- Integracion en pipelines de investigacion sobre modelos pequenos: servir el modelo como endpoint local para experimentos de evaluacion de prompts, plantillas de chat y tecnicas de razonamiento en un modelo de 3B.
- Pruebas de regresion de cuantizacion en CI: verificar que la conversion reproduce el esquema de bits esperado (4/8/bfloat16) y que la generacion funciona con la version fijada de `mlx-lm` (0.32.2).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona que el modelo se usa en `edge-llm-bench`, pero no incluye cifras de MMLU, HumanEval, GSM8K ni de latencia o throughput.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el repo ocupa 2,4 GB en disco; no se proporciona una estimacion de memoria en inferencia y no se infiere a partir del recuento de parametros.
- GPU recomendadas: Apple Silicon; la model card indica que se probo en un Apple M4 Max.
- Compatibilidad con GPU consumer: orientado a Mac con chip de la serie M mediante MLX; no se indica soporte para GPU NVIDIA en esta distribucion.
- Opciones de despliegue: `mlx-lm` (version probada 0.32.2) con el comando `mlx_lm.generate --model mlboydaisuke/granite-4.2-3b-MLX-w4e8 --prompt "Hello" --max-tokens 256 --chat-template-config '{"enable_thinking": false}'`.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `mlboydaisuke/granite-4.2-3b-MLX-w4e8` | No disponible (base 3B) | No disponible | MLX 4 bits cuerpo/cabeza, 8 bits embedding | Apache 2.0 | Hugging Face, libreria `mlx-lm` |
| `ibm-granite/granite-4.2-3b` | 3B (segun nombre) | No disponible | Pesos originales (precision no indicada) | Apache 2.0 (segun README del repo fuente) | Hugging Face |
| `litert-community/granite-4.2-3b` (`granite-4.2-3b_int4.litertlm`) | 3B (segun nombre) | No disponible | Mismo esquema de bits por grupo que esta version | No disponible en la informacion | Hugging Face |
| `mlboydaisuke/edge-llm-bench-files` (`granite-4.2-3b-Q4_0-emb-Q8_0.gguf`) | 3B (segun nombre) | No disponible | GGUF Q4_0 con embedding Q8_0 | No disponible en la informacion | Hugging Face |

## Limitaciones y advertencias

- Es una conversion cuantizada de terceros, no un modelo oficial de IBM; la calidad puede diferir de la del modelo base en bfloat16.
- La cuantizacion de 4 bits en capas lineales puede degradar tareas sensibles a precision (matematicas, codigo, razonamiento largo); no hay benchmarks en la informacion disponible que cuantifiquen esa perdida.
- El recuento de parametros del repo no esta verificado y no debe inferirse del tamano de pesos.
- La model card senala que el repositorio fuente no tenia archivo de licencia y que su README declara uso comercial y de investigacion bajo Apache 2.0; el autor incluye el texto estandar de Apache 2.0. Conviene verificar la licencia del modelo base antes de uso comercial.
- Dependencia de una version concreta de `mlx-lm` (0.32.2) y de hardware Apple Silicon; no se garantiza funcionamiento en otros runtimes o GPUs.
- No hay informacion sobre idiomas soportados, sesgos, riesgo de alucinacion ni longitud de contexto; deben evaluarse antes de usar en produccion.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion comunitaria del artefacto.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mlboydaisuke/granite-4.2-3b-MLX-w4e8
- Modelo base: https://huggingface.co/ibm-granite/granite-4.2-3b
- Version LiteRT comparable: https://huggingface.co/litert-community/granite-4.2-3b
- Archivos GGUF de comparacion: https://huggingface.co/mlboydaisuke/edge-llm-bench-files
- Banco de pruebas edge-llm-bench: https://github.com/john-rocky/edge-llm-bench
