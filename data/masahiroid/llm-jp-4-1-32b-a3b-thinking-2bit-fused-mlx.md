# masahiroid/llm-jp-4.1-32b-a3b-thinking-2bit-fused-mlx

## Resumen

`masahiroid/llm-jp-4.1-32b-a3b-thinking-2bit-fused-mlx` es una cuantizacion en 2 bits para MLX del modelo MoE `llm-jp/llm-jp-4.1-32b-a3b-thinking` (32.000 millones de parametros totales, 3.000 millones activos), desarrollado por el proyecto LLM-jp y adaptado por el usuario masahiroid. El objetivo es hacer viable la inferencia de un MoE de 32B en equipos Apple Silicon con 16 GB de memoria unificada, algo impracticable con los pesos en BF16.

La innovacion principal es el proceso de cuantizacion: los expertos del MoE se reducen a 2 bits con grupo de 64, mientras que el resto de capas lineales, embeddings y cabeza de salida se mantienen en 4 bits, y el router (`mlp.gate`) queda sin cuantizar. Para compensar la perdida de precision, se entrena un LoRA de destilacion de conocimiento (KL top-32 frente al profesor BF16 durante 400 pasos) que se fusiona en los pesos antes de la cuantizacion final, de modo que no anade coste en inferencia.

El resultado ocupa 9,9 GB y alcanza 34 tok/s con un pico de 10,96 GB en un Mac de 16 GB, reduciendo la KL frente al profesor de 0,690 a 0,231 y la perplejidad de 5,23 a 4,09 (BF16: 3,82). Esta pensado para experimentacion local en japones e ingles, no para despliegue en servidor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE basada en transformer (tipo `qwen3_moe`) |
| Parametros totales | 32B (heredados del modelo base) |
| Parametros activos | 3B (heredados del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 2 bits grupo 64 en expertos (`switch_mlp`); 4 bits grupo 64 en lineales, embeddings y cabeza; router sin cuantizar |
| Idiomas soportados | japones (ja), ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors para MLX (repo de 10,6 GB; pesos cuantizados de 9,9 GB) |

## Arquitectura y entrenamiento

El modelo base es un transformer con mezcla de expertos (MoE) de 32B totales y 3B activos por token, con modo de razonamiento ("thinking"). La adaptacion de masahiroid no modifica la arquitectura: aplica cuantizacion afin de MLX con precision mixta, reservando los 2 bits para los expertos (que concentran la mayor parte de los parametros) y los 4 bits para el resto de matrices.

El entrenamiento de compensacion reproduce en tiempo de entrenamiento la cuantizacion afin exacta de MLX (los expertos se almacenan realmente en 2 bits) y entrena un LoRA con rango 16 en atencion y rango 4 por experto, usando como profesor el modelo BF16 con perdida KL top-32 sobre 400 pasos en una A100 de 40 GB. Los datos son conversaciones de `llm-jp-4.1-thinking-sft-data`. El LoRA se fusiona en los pesos BF16 y despues se cuantiza, por lo que la inferencia no incurre en coste adicional. La destilacion reduce la divergencia respecto al profesor en la distribucion de chat: KL 0,690 (2 bits sin destilar) a 0,231, y PPL 5,23 a 4,09.

## Capacidades

- Generacion de texto conversacional en japones e ingles.
- Modo de razonamiento ("thinking") heredado del modelo base, con etiquetas think en la salida.
- Razonamiento multi-paso y tareas de conocimiento general evaluadas con ELYZA-tasks-100.
- Soporte de conversaciones multi-turno (pipeline `text-generation`, tag `conversational`).
- Capacidad multilingue limitada a japones e ingles.
- No se documentan capacidades de tool calling, agentes, vision ni audio en la informacion disponible.

## Casos de uso

- Prototipado local en Mac: ejecutar un MoE de 32B con 3B activos en un equipo Apple Silicon de 16 GB para validar prompts y flujos conversacionales antes de pasar a un servidor con el modelo BF16.
- Evaluacion de tecnicas de cuantizacion: el repo documenta el metodo completo (cuantizacion afin exacta, LoRA de destilacion, fusion) y sirve como referencia reproducible para investigar cuantizacion de MoE en 2 bits.
- Asistente conversacional en japones de uso personal: con 34 tok/s y 10,96 GB de pico, es viable para sesiones interactivas en un portatil sin GPU dedicada.
- Generacion de borradores y resumenes de texto en japones: el modo thinking permite tareas de sintesis y organizacion de argumentos (el ejemplo de la model card es un analisis de la baja natalidad en Japon).
- Docencia y demostraciones: permite mostrar en un aula o charla la inferencia de un MoE de 32B en hardware de consumo, con cifras de memoria y velocidad medidas.
- Investigacion sobre destilacion de conocimiento aplicada a cuantizacion: la comparativa KL/PPL frente al 2-bit sin destilar (0,690 frente a 0,231) proporciona una linea base para nuevos experimentos.
- No es adecuado para despliegue en produccion con alto throughput: el formato MLX solo corre en Apple Silicon y la calidad en ELYZA (3,79) queda por debajo de un 8B thinking en 4 bits (3,88).

## Benchmarks y rendimiento

Evaluacion en ELYZA-tasks-100 con juez Qwen3.8-27B-FP8 (escala 1-5), decodificacion greedy, `reasoning_effort=medium`, maximo 4096 tokens, en un Mac Apple Silicon de 16 GB con mlx-lm 0.31:

| Modelo | Puntuacion ELYZA | Velocidad | Memoria pico | Respuesta final |
|---|---|---|---|---|
| MLX 2 bits sin destilar (RTN, misma mezcla) | 3,69 | 30,9 tok/s | 10,96 GB | 99/100 |
| Este modelo (2 bits + LoRA destilado) | 3,79 | 34,0 tok/s | 10,96 GB | 98/100 |
| Referencia: 8B thinking MLX 4 bits | 3,88 | 37,6 tok/s | 5,31 GB | 100/100 |

Metricas de fidelidad frente al profesor BF16 en la distribucion de chat:

| Metrica | BF16 | 2 bits sin destilar | Este modelo |
|---|---|---|---|
| Perplejidad (PPL) | 3,82 | 5,23 | 4,09 |
| KL top-32 | 0 (referencia) | 0,690 | 0,231 |

La comparacion pareada frente al 2-bit sin destilar (98 preguntas) da 21 victorias, 16 derrotas y 61 empates, con una diferencia de +0,11 ± 0,11, dentro del margen de error. La mejora es clara en KL y PPL, pero no significativa en la puntuacion ELYZA.

## Requisitos de hardware

- Memoria: pico medido de 10,96 GB en inferencia con mlx-lm 0.31; los pesos cuantizados ocupan 9,9 GB (repo de 10,6 GB).
- Equipo recomendado: Mac Apple Silicon con 16 GB de memoria unificada; el autor advierte que queda al limite y recomienda cerrar otras aplicaciones.
- No cabe en GPUs de consumo con menos de 12 GB de VRAM en su formato actual; el formato MLX esta disenado para Apple Silicon, no para CUDA.
- Despliegue: exclusivamente con `mlx-lm` (comando `mlx_lm.generate`). No hay pesos GGUF, ni soporte documentado para vLLM, llama.cpp, Ollama o TGI.
- Rendimiento medido: 34,0 tok/s de generacion en un Mac de 16 GB con `reasoning_effort=medium` y hasta 4096 tokens de salida.
- El repo incluye archivos auxiliares del tokenizador (`llmjp4_*.py`) necesarios para cargar el modelo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento ELYZA | Memoria pico | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Este modelo (2 bits + KD-LoRA, MLX) | 32B MoE / 3B activos | no disponible | 3,79 | 10,96 GB | Apache-2.0 | Hugging Face, solo MLX |
| `llm-jp/llm-jp-4.1-32b-a3b-thinking` (BF16) | 32B MoE / 3B activos | no disponible | no disponible (PPL 3,82) | no disponible (requiere ~64 GB en BF16) | Apache-2.0 | Hugging Face |
| MLX 2 bits sin destilar (misma mezcla) | 32B MoE / 3B activos | no disponible | 3,69 | 10,96 GB | Apache-2.0 | no disponible como repo publicado |
| 8B thinking MLX 4 bits (referencia de la model card) | 8B | no disponible | 3,88 | 5,31 GB | no disponible | no disponible |

Frente al BF16, este modelo reduce el requisito de memoria de forma drastica (de decenas de GB a 9,9 GB) a cambio de una perdida de fidelidad medida en PPL 4,09 frente a 3,82. Frente a un 8B en 4 bits, ocupa el doble de memoria y obtiene una puntuacion ligeramente inferior en ELYZA, por lo que su ventaja principal es conservar la arquitectura MoE de 32B en hardware de 16 GB.

## Limitaciones y advertencias

- En 2 de las 100 preguntas de ELYZA el razonamiento agoto el limite de 4096 tokens y no llego a la respuesta final.
- La mejora de calidad sobre el 2-bit sin destilar en ELYZA es de +0,11 ± 0,11, dentro del ruido estadistico; la mejora real se observa en KL y PPL.
- La cuantizacion a 2 bits en los expertos implica perdida de precision frente al BF16 (PPL 4,09 frente a 3,82); no es equivalente al modelo original.
- Solo soporta japones e ingles; no hay datos sobre otros idiomas.
- El formato MLX limita el despliegue a Apple Silicon; no hay pesos para CUDA ni GGUF.
- El autor no publica datos de sesgos, alucinacion ni evaluaciones de seguridad; se heredan las limitaciones del modelo base `llm-jp/llm-jp-4.1-32b-a3b-thinking`.
- La licencia Apache-2.0 permite uso comercial, pero el modelo base y los datos de destilacion (`llm-jp-4.1-thinking-sft-data`) deben verificarse por separado antes de un uso en produccion.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta; no hay validacion independiente de las cifras publicadas.
- El recuento de parametros del repo no esta verificado y no debe usarse para inferir el tamano real de los pesos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/masahiroid/llm-jp-4.1-32b-a3b-thinking-2bit-fused-mlx
- Modelo base: https://huggingface.co/llm-jp/llm-jp-4.1-32b-a3b-thinking
- Libreria de inferencia: https://github.com/ml-explore/mlx-lm
- No se han encontrado otros enlaces (paper, blog o demo) en la informacion disponible.
