# mrwhoisthis/gpt-oss-20b-loop-program-output

## Resumen

`mrwhoisthis/gpt-oss-20b-loop-program-output` es un adaptador LoRA (PEFT) que convierte el modelo `openai/gpt-oss-20b` en un transformer con bucle ("looped transformer") mediante un mecanismo de repetición de capas con message gates. Lo desarrolla el usuario `mrwhoisthis` en el marco de la competición White Circle Halo (track `ft-gpt-oss`) y está entrenado con la librería Halo. El adaptador contiene pesos LoRA de rango 32 sobre las proyecciones de atención de las 24 capas, más 16 gates, y ocupa 0,1 GB en el repositorio.

La tarea objetivo es muy concreta: predicción de salida de programas Python. El modelo recibe una función generada y una llamada, y debe devolver el valor de retorno terminando la respuesta con el formato `ANSWER: <literal Python>`. Las trazas de entrenamiento provienen de `openai/gpt-oss-120b` (9.632 trazas, un epoch de SFT).

Es relevante como ejemplo de investigación aplicada sobre transformers con bucle en modelos de razonamiento: demuestra que repetir las capas 8 a 15 hasta tres veces por token mejora la precisión en la tarea de predicción de salida (hasta +18,8 puntos en esfuerzo alto frente al modelo base), a costa de un incremento de latencia de 1,33x a 1,76x por paso de decodificación. No es una mejora general del modelo base: en dominios fuera de la tarea (AIME 2025, GPQA-Diamond) no se observan ganancias significativas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con bucle (looped transformer) sobre `openai/gpt-oss-20b`; capas 8-15 repetidas hasta 3 veces por token con message gates |
| Parametros totales | 20B (modelo base); adaptador LoRA rank 32 + 16 gates (repo 0,1 GB) |
| Parametros activos | No disponible (el modelo base `gpt-oss-20b` es MoE, pero el desglose activo no se detalla en la información) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; el base se usa en BF16 en los ejemplos) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); requiere checkpoint base convertido a `gpt_oss_loop` |

## Arquitectura y entrenamiento

El adaptador transforma el decoder de `openai/gpt-oss-20b` en una arquitectura con bucle: las capas 8 a 15 se ejecutan hasta tres veces por token. Cada pasada posterior reinicia desde el estado oculto que entró en la capa 8 y lee la salida de la pasada anterior a través de pequeños message gates. Los gates se inicializan a cero, de modo que antes del entrenamiento el modelo con bucle reproduce exactamente el comportamiento del modelo original. El adaptador incluye LoRA de rango 32 sobre las proyecciones de atención de las 24 capas (alpha 64) y los 16 gates.

El entrenamiento se realizó con la librería Halo en una sola GPU H200: un epoch de SFT, 590 pasos de 16 secuencias, learning rate 1e-4, semilla 42. Cada forward de entrenamiento muestreó 1, 2 o 3 pasadas, por lo que el adaptador puede servir cualquiera de las tres configuraciones. Las 9.632 trazas de entrenamiento provienen de `openai/gpt-oss-120b` servido en Nebius Token Factory, renderizadas según el reasoning effort con el que fueron muestreadas. La arquitectura `gpt_oss_loop` no está en `transformers` estándar: hay que registrar el módulo desde el repositorio de código de Halo.

## Capacidades

- Predicción de salida de programas Python: dada una función y una llamada, devuelve el valor retornado con el formato `ANSWER: <literal Python>`.
- Razonamiento configurable por "reasoning effort" (low, medium, high), heredado del modelo base.
- Ejecución con 1, 2 o 3 pasadas del bucle por token, seleccionables en inferencia (`--passes`).
- Generación de texto en general (pipeline `text-generation`), aunque el adaptador está especializado en la tarea de programa-salida.
- No se documenta soporte de tool calling, agentes, visión ni audio en la información disponible.
- Capacidades multilingües: no disponibles.

## Casos de uso

- Evaluación de investigación sobre transformers con bucle: el adaptador sirve como banco de pruebas reproducible para medir el efecto de repetir capas en tareas de razonamiento, con scripts de evaluación vLLM incluidos en el repositorio de Halo.
- Benchmarking de predicción de salida de código: permite comparar el modelo base, un LoRA plano y el adaptador con bucle sobre el split de test de 500 tareas de `mrwhoisthis/program-output`.
- Análisis de compromiso precisión-latencia: con 1, 2 o 3 pasadas se puede estudiar el coste de decodificación (1,33x-1,38x a dos pasadas, 1,66x-1,76x a tres) frente a la ganancia de precisión.
- Verificación de código generado en pipelines internos: el modelo puede comprobar el valor de retorno esperado de funciones pequeñas antes de integrarlas, aunque solo dentro de la familia de tareas entrenada.
- Reproducción de resultados de la competición White Circle Halo: el comando de evaluación con vLLM y la imagen `public.ecr.aws/whitecircle/halo:vllm-0.32.0-1.3.0` permiten replicar la tabla de resultados.
- Estudio de message gates y loops en modelos MoE: los gates inicializados a cero y el registro de la arquitectura `gpt_oss_loop` facilitan experimentos sobre mecanismos de repetición en modelos de 20B.

## Benchmarks y rendimiento

Split de test reservado, 500 tareas, 3 semillas de muestreo, temperatura 1, máximo 16.384 tokens generados, vLLM 0.32.0 en una H200. Precisión en %, diferencias emparejadas por tarea con intervalos bootstrap al 95%.

| Reasoning effort | Release | Plain LoRA | Este adaptador, 3 pasadas | 3 pasadas menos release |
|---|---|---|---|---|
| low | 56,53 | 62,33 | 64,80 | +8,3 [+5,8, +10,8] |
| medium | 82,33 | 84,13 | 85,73 | +3,4 [+1,3, +5,5] |
| high | 67,13 | 84,47 | 85,93 | +18,8 [+15,9, +21,8] |

Notas del autor: en esfuerzo alto el modelo base agota el límite de tokens en el 31% de las respuestas, por lo que esa diferencia mezcla precisión con ajuste al presupuesto. En esfuerzo medio el modelo con bucle escribe un 14% menos de tokens por respuesta que el base (el LoRA plano, un 12% menos). El LoRA plano frente al base en esfuerzo medio es +1,8 [-0,3, +3,9] y el bucle frente al LoRA plano +1,6 [-0,4, +3,6], sin separación estadística; en esfuerzo alto el margen del bucle excluye el cero a partir de 200 líneas ejecutadas. Como referencia, el profesor `openai/gpt-oss-120b` obtiene 77,0, 93,6 y 87,7 en low, medium y high respectivamente.

## Requisitos de hardware

- El adaptador (0,1 GB) se aplica sobre el modelo base `openai/gpt-oss-20b` en BF16; la VRAM necesaria es la del modelo base de 20B en BF16, no disponible en la información proporcionada.
- Los experimentos del autor se ejecutaron en una GPU H200 con vLLM 0.32.0 y con la imagen `public.ecr.aws/whitecircle/halo:hopper-1.3.0` para transformers.
- No se documenta si cabe en GPU de consumo (RTX 4090, etc.) ni opciones de cuantización para el adaptador.
- Despliegue: vLLM (imagen Halo 1.3.0 con soporte de adaptador y bucle) y transformers con PEFT más el registro de `gpt_oss_loop`; no se mencionan llama.cpp, Ollama ni TGI.
- Latencia: un paso de decodificación cuesta 1,33x-1,38x el del modelo base a dos pasadas y 1,66x-1,76x a tres pasadas. Por tarea resuelta, el modelo con bucle es más lento que el LoRA plano en todas las configuraciones medidas. Throughput no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (test, medium) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `openai/gpt-oss-20b` (release) | 20B | No disponible | 82,33 | Apache 2.0 | Hugging Face |
| `mrwhoisthis/gpt-oss-20b-program-output-lora` (LoRA plano) | 20B + LoRA | No disponible | 84,13 | Apache 2.0 | Hugging Face |
| `mrwhoisthis/gpt-oss-20b-loop-program-output` (este) | 20B + LoRA + bucle | No disponible | 85,73 | Apache 2.0 | Hugging Face |
| `openai/gpt-oss-120b` (profesor) | 120B | No disponible | 93,6 | No disponible en la información | Referencia del autor |

## Limitaciones y advertencias

- Una sola familia de tareas: fuera de dominio (AIME 2025, GPQA-Diamond) el bucle no muestra ganancia significativa y los intervalos de regresión en MMLU-Pro y AIME 2025 incluyen el cero. No es una mejora general de `gpt-oss-20b`.
- En esfuerzo medio, ni el LoRA plano ni el bucle se separan estadísticamente del modelo base; la ganancia clara aparece en esfuerzo alto, donde el base agota el límite de tokens en el 31% de las respuestas.
- El modelo con bucle es más lento por tarea resuelta que el LoRA plano en todas las configuraciones medidas (1,33x-1,76x por paso de decodificación).
- Requiere la arquitectura `gpt_oss_loop` del repositorio de Halo: `transformers` estándar no puede cargar el adaptador por sí solo.
- Sesgos conocidos, riesgo de alucinación e idiomas soportados: no disponibles en la información proporcionada.
- Licencia Apache 2.0 permite uso comercial, pero el adaptador está especializado en una tarea de benchmark y no se recomienda como sustituto general del modelo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mrwhoisthis/gpt-oss-20b-loop-program-output
- Modelo base: https://huggingface.co/openai/gpt-oss-20b
- LoRA plano de comparación: https://huggingface.co/mrwhoisthis/gpt-oss-20b-program-output-lora
- Dataset de entrenamiento: https://huggingface.co/datasets/mrwhoisthis/program-output
- Writeup: https://huggingface.co/spaces/mrwhoisthis/looped-gpt-oss-20b
- Código (rama `ft-gpt-oss`): https://github.com/hashd1ve/halo/tree/ft-gpt-oss
- Librería Halo: https://github.com/whitecircle/halo
- Mirror BF16 del base: https://huggingface.co/unsloth/gpt-oss-20b-BF16
