# mlboydaisuke/NVIDIA-Nemotron-Nano-9B-v2-MLX-w8

## Resumen

NVIDIA-Nemotron-Nano-9B-v2-MLX-w8 es una version cuantizada a 8 bits en formato MLX del modelo nvidia/NVIDIA-Nemotron-Nano-9B-v2, publicada por el usuario mlboydaisuke. La ficha corresponde a un repositorio derivado: no es un modelo entrenado desde cero, sino una conversion del modelo base de NVIDIA (revision 6533e8de) realizada con mlx-lm 0.32.2 para su ejecucion en Apple Silicon y en CPU x86_64 mediante la libreria MLX.

El proposito declarado es servir como referencia reproducible en el proyecto edge-llm-bench, que compara runtimes sobre el mismo modelo solo cuando cada runtime almacena el cuerpo, el token embedding y la cabeza de salida con la misma anchura de cuantizacion. Con ese criterio, esta version iguala las anchuras de litert-community/NVIDIA-Nemotron-Nano-9B-v2_int8.litertlm y de bartowski/nvidia_NVIDIA-Nemotron-Nano-9B-v2-GGUF (Q8_0).

Por su tamano (repo de 10,0 GB), su licencia NVIDIA Open Model License y su soporte de generacion de texto en formato conversacional, es relevante para desarrolladores que quieran evaluar el modelo base de NVIDIA en entornos locales Mac y comparar su rendimiento frente a otras cuantizaciones de 8 bits.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Nemotron-H (texto, transformer hibrido segun el config del modelo base; tipo declarado `nemotron_h`) |
| Parametros totales | 9B (segun el nombre y el modelo base NVIDIA-Nemotron-Nano-9B-v2; el recuento de parametros del repo no esta verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (no figura en la informacion proporcionada) |
| Tipos de cuantizacion | 8 bits (group_size 32) en toda capa linear del cuerpo, token embedding y output head; tensores pequenos como las normas (219) en bfloat16 |
| Idiomas soportados | no disponible |
| Licencia | NVIDIA Open Model License (last modified 24 de octubre de 2025) |
| Formato de pesos | safetensors en formato MLX (`mlx`, `custom_code`) |
| Libreria de inferencia | mlx-lm 0.32.2 |
| Tamano del repositorio | 10,0 GB |
| Modelo base | nvidia/NVIDIA-Nemotron-Nano-9B-v2 (revision 6533e8de2c68e4536bf7c411d7a3ce5734111476) |
| Pipeline | text-generation |
| Descargas / likes | 162 / 0 (a fecha de actualizacion 2026-12-23) |

## Arquitectura y entrenamiento

El modelo es una cuantizacion post-entrenamiento del checkpoint nvidia/NVIDIA-Nemotron-Nano-9B-v2, no un entrenamiento nuevo. El tipo declarado en los tags es `nemotron_h`, con `custom_code`, lo que implica que la clase de arquitectura debe cargarse desde el codigo del repositorio o del propio mlx-lm. No se dispone en la informacion proporcionada de detalles sobre la arquitectura interna (atencion, modulos hibridos, atencion lineal, decodificacion especulativa, etc.), ni sobre el dataset de entrenamiento, numero de tokens, composicion ni tecnicas de alineamiento como RLHF o DPO.

La innovacion tecnica de esta ficha es exclusivamente la conversion a MLX. Se genera con `mlx_lm.convert` aplicando cuantizacion afin de 8 bits con `group_size=32` a traves de un predicado (`quant_predicate`) que cuantiza todas las capas con `to_quantized`, incluyendo explicitamente `backbone.embeddings` y `lm_head`. Los tensores pequenos, como las 219 normas, se mantienen en bfloat16. El autor verifica la equivalencia de anchuras de bits con las cuantizaciones int8 de LiteRT y GGUF Q8_0 publicadas por terceros.

## Capacidades

- Generacion de texto en formato conversacional (pipeline `text-generation`, tag `conversational`).
- Ejecucion local en Apple Silicon mediante MLX y en CPU Linux x86_64 con mlx-lm 0.32.2 (el autor reporta una comprobacion funcional con cuatro preguntas cortas respondidas correctamente en CPU).
- Compatibilidad con la CLI de mlx-lm (`mlx_lm.generate`) para prompting y generacion con `max-tokens` configurable.
- Cuantizacion uniforme de 8 bits en cuerpo, embedding y output head, pensada para benchmarks reproducibles entre runtimes.
- No se dispone de informacion sobre soporte de tool calling, function calling, agentes, razonamiento multi-paso, capacidades multilingues, modo thinking, vision o audio en la informacion proporcionada.

## Casos de uso

- Evaluacion de runtimes en Apple Silicon: usar el modelo como punto de comparacion en edge-llm-bench frente a LiteRT int8 y GGUF Q8_0, gracias a que todas las cuantizaciones comparten anchura de 8 bits en cuerpo, embedding y head.
- Tipificacion de rendimiento en Mac portatiles: ejecutar `mlx_lm.generate` sobre chips Apple Silicon para medir consumo de memoria, latencia y throughput en tareas cortas de texto.
- Prototipado de asistentes conversacionales locales: integrar el modelo via mlx-lm en aplicaciones de escritorio macOS que requieran generacion de texto sin conexion.
- Validacion funcional en CPU: emplear el modelo como prueba rapida de pipelines en Linux x86_64 (el autor verifico cuatro respuestas correctas) antes de pasar a GPU.
- Pruebas de cuantizacion: medir el impacto de 8 bits frente a otros formatos (GGUF, LiteRT) sobre el mismo modelo base para decidir el formato de despliegue.
- Documentacion y reproducibilidad de experimentos: servir como referencia publica con receta de conversion reproducible (snapshot, revision y comando de `convert` incluidos en la model card).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. (El tag `benchmark` del repo se refiere al uso en edge-llm-bench; no hay tablas de MMLU, HumanEval, GSM8K ni similares.) La unica referencia cuantitativa es que el modelo respondio correctamente a cuatro preguntas cortas en una comprobacion funcional en CPU Linux x86_64 con mlx-lm 0.32.2.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 10,0 GB, con lo que la inferencia en memoria ronda ese orden de magnitud en funcion del overhead de runtime; el recuento de parametros no esta verificado y no se deben inferir tamanos.
- GPU recomendadas: no hay recomendaciones explicitas; el destino principal es Apple Silicon (MLX). El modelo puede ejecutarse en CPU Linux x86_64 segun la model card.
- Compatibilidad con consumer GPU: no se indica soporte para GPU NVIDIA/AMD en esta cuantizacion (formato MLX); para ese caso existen las versiones LiteRT int8 y GGUF Q8_0 enlazadas.
- Despliegue: mlx-lm 0.32.2 (comando `mlx_lm.generate`). No se describen opciones como vLLM, TGI, llama.cpp u Ollama para este repo MLX.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Formato / cuantizacion | Tamano | Licencia | Disponibilidad |
|---|---|---|---|---|
| mlboydaisuke/NVIDIA-Nemotron-Nano-9B-v2-MLX-w8 | MLX, 8 bits (group_size 32) | 10,0 GB en repo | NVIDIA Open Model License | Hugging Face, 162 descargas |
| litert-community/NVIDIA-Nemotron-Nano-9B-v2 (`*_int8.litertlm`) | LiteRT, int8 (mismas anchuras de bits) | no disponible | no disponible en la informacion | Hugging Face |
| bartowski/nvidia_NVIDIA-Nemotron-Nano-9B-v2-GGUF (`Q8_0.gguf`) | GGUF, Q8_0 | no disponible | no disponible en la informacion | Hugging Face |
| nvidia/NVIDIA-Nemotron-Nano-9B-v2 | safetensors (original) | no disponible en la informacion | NVIDIA Open Model License | Hugging Face |

Los tres derivados cuantizados comparten anchura de 8 bits en cuerpo, embedding y output head, lo que permite comparar runtimes sobre el mismo modelo. No hay datos de rendimiento publicados para establecer diferencias de calidad entre ellos.

## Limitaciones y advertencias

- Modelo derivado: cualquier comportamiento, sesgo o alucinacion proviene del modelo base nvidia/NVIDIA-Nemotron-Nano-9B-v2; esta ficha no documenta evaluaciones de seguridad ni de sesgo.
- Licencia restrictiva: NVIDIA Open Model License exige copia de NOTICE y del acuerdo a los redistribuidores; el incumplimiento de guardrails de seguridad o la elusion de controles tecnicos termina automaticamente los derechos de uso. Uso sujeto a los terminos Trustworthy AI de NVIDIA. Revisar antes de uso comercial.
- Restriccion de formato: al ser MLX, no es directamente desplegable en stacks CUDA/TensorRT sin conversion previa; para GPU NVIDIA se recomiendan las versiones LiteRT int8 o GGUF Q8_0.
- Contexto desconocido: no se documenta longitud de contexto en la informacion disponible; no asumir ventanas largas sin consultar la model card original.
- Idiomas: no disponibles; no se debe asumir soporte multilingue.
- Capacidades no verificadas: no hay informacion sobre tool calling, agentes, reasoning ni multimodalidad.
- Estado del repositorio: 162 descargas y 0 likes; sin evaluaciones de la comunidad ni resultados de benchmarks publicos.
- La columna "Parametros totales" proviene del nombre del modelo y de su relacion con el modelo base; el recuento del repo no esta verificado.

## Enlaces

- Hugging Face: https://huggingface.co/mlboydaisuke/NVIDIA-Nemotron-Nano-9B-v2-MLX-w8
- Licencia del repo: https://huggingface.co/mlboydaisuke/NVIDIA-Nemotron-Nano-9B-v2-MLX-w8/blob/main/LICENSE
- NOTICE: https://huggingface.co/mlboydaisuke/NVIDIA-Nemotron-Nano-9B-v2-MLX-w8/blob/main/NOTICE
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-Nano-9B-v2
- Model card del modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-Nano-9B-v2/blob/6533e8de2c68e4536bf7c411d7a3ce5734111476/README.md
- Proyecto edge-llm-bench: https://github.com/john-rocky/edge-llm-bench
- Cuantizacion LiteRT: https://huggingface.co/litert-community/NVIDIA-Nemotron-Nano-9B-v2
- Cuantizacion GGUF: https://huggingface.co/bartowski/nvidia_NVIDIA-Nemotron-Nano-9B-v2-GGUF
- Terminos Trustworthy AI de NVIDIA: https://www.nvidia.com/en-us/agreements/trustworthy-ai/terms/
