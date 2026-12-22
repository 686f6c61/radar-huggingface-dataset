# harness-hub/Qwen4-35B-A3B-pi-adapted-GGUF

## Resumen

Qwen4-35B-A3B-pi-adapted-GGUF es la distribucion en formato GGUF del adaptador LoRA `Qwen4-35B-A3B-pi-adapted`, entrenado con aprendizaje por refuerzo dentro del harness pi sobre el modelo base Qwen4-35B-A3B. El adaptador se ha fusionado en los pesos BF16 del modelo base antes de la cuantizacion, de modo que un unico fichero funciona con los tres niveles de esfuerzo de razonamiento (`low`, `high` y `xhigh`). El modelo resuelve un problema concreto de los agentes de codigo: reducir el numero de tokens generados por intento resuelto sin degradar la precision en tareas de SWE-bench Pro y Terminal-Bench 2.1.

El repositorio incluye dos artefactos: un GGUF Q8_0 fusionado de 60 GB (de los cuales 22 GB corresponden a la tabla de embeddings n-gram por capa del modelo base) y un LoRA en F16 de 13,8 MB para aplicar sobre un GGUF base. La arquitectura es un transformer MoE con 35B parametros totales y 3B activos, con 10 capas de atencion completa adaptadas por el LoRA. La licencia es Apache 2.0.

Es relevante ahora porque demuestra que un adaptador entrenado con RL para un harness de agentes puede transferirse a llama.cpp y mantener el comportamiento multi-nivel de esfuerzo de razonamiento en un unico fichero, algo poco comun en adaptadores de este tipo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) con atencion completa en 10 capas y tabla de embeddings n-gram por capa |
| Parametros totales | 35B (segun el nombre del modelo; no verificado) |
| Parametros activos | 3B (segun el nombre del modelo; no verificado) |
| Longitud de contexto | 262.144 tokens (segun el comando de ejemplo de la model card) |
| Tipos de cuantizacion | Q8_0 (fichero fusionado); LoRA en F16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (Q8_0 fusionado y LoRA F16 para `--lora`) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de tipo mezcla de expertos (MoE) con 35B parametros totales y 3B activos. Incluye una tabla de embeddings n-gram por capa (22 GB del fichero Q8_0) y una cabeza de prediccion multi-token que llama.cpp omite al cargar. El adaptador LoRA tiene rango 32, alpha 64, y se aplica sobre las proyecciones q, k, v y o de las 10 capas de atencion completa (40 proyecciones en total).

El adaptador se entreno con aprendizaje por refuerzo dentro del harness pi sobre el modelo base, cubriendo simultaneamente los tres niveles de esfuerzo de razonamiento (`low`, `high`, `xhigh`). La fusion se realizo en float32 con la formula W + (alpha / r) · B·A sobre las 40 proyecciones adaptadas, y el checkpoint fusionado se convirtio directamente a Q8_0 con `convert_hf_to_gguf.py` de llama.cpp en el commit `8142a9c76663bf117b3583eea5c25f170f9e47f6`. El LoRA se convirtio con `convert_lora_to_gguf.py` en el mismo commit. Solo se incluye el modelo de texto: la torre de vision no esta incluida. El chat template embebido lee el parametro `reasoning_effort`.

## Capacidades

- Generacion de texto y razonamiento con tres niveles de esfuerzo configurables (`low`, `high`, `xhigh`) mediante `reasoning_effort` en el chat template.
- Resolucion de tareas de ingenieria de software y agentes de terminal (evaluado en SWE-bench Pro y Terminal-Bench 2.1).
- Soporte de tool calling y function calling a traves del harness pi y del chat template con `--jinja`.
- Razonamiento multi-paso y uso de agentes dentro del harness pi (`pi-llama`).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Capacidades de vision: el pipeline tag es `image-text-to-text`, pero la model card indica explicitamente que la torre de vision no esta incluida en este GGUF.
- Prediccion multi-token: la cabeza existe en el fichero pero llama.cpp la omite al cargar.

## Casos de uso

- Agentes de codigo en local con llama.cpp: el modelo puede servir como backend de un agente que resuelve issues de repositorio usando `reasoning_effort` para ajustar el coste de tokens segun la dificultad de la tarea, con hasta 262.144 tokens de contexto.
- Evaluacion de tareas de terminal automatizadas: adecuado para Terminal-Bench 2.1 y flujos de agente que ejecutan comandos en shell, con un 9-11% menos de tokens de salida que el modelo base a `high` y `xhigh`.
- Integracion en pipelines de CI/CD para revision de codigo: el soporte de tool calling y el chat template con `--jinja` permiten invocar el modelo desde scripts de servidor llama.cpp.
- Despliegue con LoRA sobre un GGUF base existente: el fichero LoRA de 13,8 MB permite aplicar el adaptador sobre `ggml-org/Qwen4-35B-A3B-GGUF` sin duplicar el modelo completo, util en entornos con almacenamiento limitado.
- Servidor de inferencia local multi-nivel: un unico fichero Q8_0 atiende peticiones con `low`, `high` y `xhigh`, lo que simplifica la gestion de un endpoint que debe adaptar el coste de razonamiento por peticion.
- Investigacion sobre adaptadores de harness: el repositorio sirve como referencia reproducible para entrenar y fusionar LoRA de RL en modelos MoE y convertirlos a GGUF.

## Benchmarks y rendimiento

Los resultados publicados en la model card corresponden al modelo fusionado servido en BF16 con vLLM bajo el harness pi (temperatura 1.0, contexto de 256k, 64k tokens de salida por llamada al modelo). El fichero GGUF no ha sido reevaluado a traves de llama.cpp y la cuantizacion Q8_0 puede alterar ligeramente los resultados.

| Benchmark | Metrica | Base `low` | Base `high` | Base `xhigh` | Adaptador `low` | Adaptador `high` | Adaptador `xhigh` |
|---|---|---|---|---|---|---|---|
| SWE-bench Pro (hard 51) | Diferencia vs base (puntos) | — | — | — | −1,0 | 0,0 | 0,0 |
| SWE-bench Pro (hard 51) | Tokens de salida por intento resuelto | — | — | — | −19% a −33% | −19% a −33% | −19% a −33% |
| Terminal-Bench 2.1 | Diferencia vs base (puntos) | — | — | — | −4,5 | +1,4 | +1,6 |
| Terminal-Bench 2.1 | Tokens de salida | — | — | — | −9% a −11% | −9% a −11% | −9% a −11% |

Dato adicional de la model card: a esfuerzo `high` en SWE-bench Pro, el adaptador usa un 21% menos de tokens de salida que el modelo base a `low` y empata con el modelo base a `high` (69,3%).

## Requisitos de hardware

- VRAM estimada para inferencia: el fichero Q8_0 ocupa 60 GB en disco (22 GB son la tabla de embeddings n-gram por capa), por lo que la inferencia en Q8_0 requiere al menos ~60 GB de VRAM o memoria unificada; el LoRA F16 de 13,8 MB se suma a los requisitos del GGUF base sobre el que se aplique.
- GPU recomendadas: no disponibles en la informacion proporcionada; por tamano del fichero Q8_0, se necesitarian GPUs con 80 GB o configuraciones multi-GPU.
- Cabe en consumer GPU: no en Q8_0 con el fichero completo; el LoRA solo (13,8 MB) cabe en cualquier GPU, pero requiere un GGUF base compatible.
- Opciones de despliegue: llama.cpp (`llama serve` con `-hf`, `-c 262144`, `--jinja` y `--chat-template-kwargs '{"reasoning_effort": "high"}'`), y aplicacion del LoRA con `--lora` sobre un GGUF base como `ggml-org/Qwen4-35B-A3B-GGUF:Q8_0`.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-pi-adapted-GGUF | 35B totales / 3B activos (segun nombre) | 262.144 tokens | SWE-bench Pro: −1,0/0,0/0,0 puntos vs base a `low`/`high`/`xhigh`; Terminal-Bench 2.1: −4,5/+1,4/+1,6 | Apache 2.0 | GGUF Q8_0 y LoRA F16 en Hugging Face |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / 3B activos (segun nombre) | no disponible en esta ficha | Referencia de comparacion: 69,3% en SWE-bench Pro a `high` | no disponible en esta ficha | Hugging Face |
| ggml-org/Qwen4-35B-A3B-GGUF | 35B totales / 3B activos (segun nombre) | no disponible en esta ficha | No disponible | no disponible en esta ficha | GGUF base para aplicar el LoRA |

No se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Los resultados de benchmarks se obtuvieron con el modelo fusionado en BF16 servido con vLLM; el fichero GGUF no ha sido reevaluado en llama.cpp y la cuantizacion Q8_0 puede mover ligeramente los resultados.
- El adaptador no se ha evaluado sobre bases cuantizadas.
- La torre de vision no esta incluida en este GGUF, pese a que el pipeline tag es `image-text-to-text`.
- La cabeza de prediccion multi-token esta en el fichero pero llama.cpp la omite al cargar.
- El LoRA no debe aplicarse sobre el fichero Q8_0 fusionado, que ya lo contiene.
- El contexto de 262.144 tokens requiere configuracion explicita (`-c 262144`) y puede no caber en GPUs de consumo.
- Riesgo de alucinacion y sesgos conocidos: no disponibles en la informacion proporcionada.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero no se detallan condiciones adicionales en la informacion proporcionada.
- El alcance del recuento de parametros no esta verificado; no se debe inferir tamano de pesos ni VRAM a partir de el.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/harness-hub/Qwen4-35B-A3B-pi-adapted-GGUF
- Modelo base del adaptador: https://huggingface.co/harness-hub/Qwen4-35B-A3B-pi-adapted
- Modelo base Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- GGUF base para aplicar el LoRA: https://huggingface.co/ggml-org/Qwen4-35B-A3B-GGUF
- Blog post (anunciado, proximamente): https://huggingface.co/blog/qwen4-harness-adapters
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp
- Cliente pi para llama.cpp: git:github.com/huggingface/pi-llama
