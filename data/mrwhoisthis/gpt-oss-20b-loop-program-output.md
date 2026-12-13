# mrwhoisthis/gpt-oss-20b-loop-program-output

## Resumen

Este repositorio contiene un adaptador LoRA (PEFT) sobre `openai/gpt-oss-20b` que convierte el modelo base en un transformer con bucle ("looped transformer") para la tarea especifica de prediccion de salida de programas Python. Lo desarrolla el usuario `mrwhoisthis` en el contexto de la competicion White Circle Halo (pista `ft-gpt-oss`), y se entrena con el framework Halo. No es un modelo nuevo: las capas decodificadoras 8 a 15 se ejecutan hasta tres veces por token, y el adaptador aporta pesos LoRA de rango 32 sobre las proyecciones de atencion de las 24 capas, mas 16 puertas de mensaje que canalizan el estado oculto entre pasadas.

El problema que aborda es acotado pero concreto: dado el codigo de una funcion Python y una llamada, el modelo debe inferir el valor devuelto y terminar la respuesta con `ANSWER: <literal Python>`. El entrenamiento usa 9.632 trazas generadas por `openai/gpt-oss-120b`, lo que lo convierte en un ejemplo de destilacion con supervision sobre una tarea de razonamiento ejecutable. Los resultados publicados muestran mejoras de accuracy frente al modelo base y frente a un LoRA plano equivalente, aunque el autor advierte que fuera de dominio no hay ganancia significativa.

La relevancia es doble: por un lado demuestra una tecnica de bucle con puertas de mensaje aplicada a un MoE de 20B, y por otro ofrece un punto de referencia reproducible (vLLM 0.32.0, H200) para evaluar si el computo recurrente extra compensa en tareas de ejecucion simbolica. El adaptador ocupa 0,1 GB y se distribuye bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (base `openai/gpt-oss-20b`) con span recurrente: capas 8-15 ejecutadas hasta 3 veces por token, mas puertas de mensaje (16) y adaptador LoRA |
| Parametros totales | No disponible (el adaptador LoRA ocupa 0,1 GB; los parametros del base no se detallan en la model card) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (el entrenamiento y evaluacion usan un tope de 16.384 tokens generados, no de contexto) |
| Tipos de cuantizacion | No disponible (el adaptador se evalua sobre `unsloth/gpt-oss-20b-BF16` en bf16) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT/LoRA); requiere el checkpoint base `gpt_oss_loop` generado con el script del repo de codigo |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `openai/gpt-oss-20b`, un modelo MoE de la familia gpt-oss. La modificacion estructural es un span recurrente: las capas decodificadoras 8 a 15 se ejecutan hasta tres veces por token. En cada pasada posterior, el modelo reinicia desde el estado oculto que entro en la capa 8 y lee la salida de la pasada anterior a traves de pequenas puertas de mensaje. Estas puertas arrancan en cero, de modo que antes del entrenamiento el modelo con bucle reproduce exactamente el comportamiento del release. El adaptador incluye LoRA de rango 32 (alpha 64) sobre las proyecciones de atencion de las 24 capas y las 16 puertas.

El entrenamiento consistio en una epoca de SFT en Halo sobre una H200: 590 pasos de 16 secuencias, learning rate 1e-4, semilla 42. El dataset son 9.632 trazas de `openai/gpt-oss-120b` generadas en Nebius Token Factory, cada una renderizada con el nivel de esfuerzo de razonamiento con el que fue muestreada. Durante el entrenamiento se sortea aleatoriamente entre 1, 2 o 3 pasadas por forward, por lo que el adaptador resultante sirve para cualquiera de los tres regimenes; con una sola pasada equivale a un LoRA plano entrenado sobre los mismos datos.

## Capacidades

- Prediccion de salida de programas Python: dado el codigo de una funcion y una llamada, devuelve el valor retornado con el formato `ANSWER: <literal Python>`.
- Razonamiento multi-paso con esfuerzo configurable (low, medium, high), heredado del modelo base.
- Ejecucion con 1, 2 o 3 pasadas del span recurrente, seleccionable en inferencia.
- Generacion de texto general (pipeline `text-generation`), aunque el adaptador esta especializado en la tarea de program-output.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni capacidades multilingues especificas en la informacion disponible.

## Casos de uso

- Evaluacion de tecnicas de computo recurrente: sirve como referencia reproducible para medir si un bucle con puertas de mensaje mejora tareas de razonamiento sobre un MoE de 20B, con comandos de evaluacion incluidos en la model card.
- Investigacion en destilacion de razonamiento: el dataset de 9.632 trazas de `gpt-oss-120b` permite estudiar como se transfiere la capacidad de ejecucion simbolica de un modelo mayor a uno menor con adaptadores.
- Verificacion de ejecucion de codigo en pipelines de CI: el modelo puede usarse como comprobador heuristico de que una funcion devuelve el valor esperado en casos de prueba, complementando (no sustituyendo) a un interprete real.
- Generacion de tests unitarios asistida: dado un fragmento de codigo, inferir la salida esperada para proponer aserciones que luego se validan con pytest.
- Benchmark interno de adaptadores LoRA: comparar LoRA plano frente a LoRA con bucle sobre el mismo dataset para decidir arquitecturas de ajuste fino en produccion.
- Docencia y demostracion de looped transformers: el repositorio incluye scripts para construir el checkpoint `gpt_oss_loop` y cargarlo con `transformers` y `peft`, lo que facilita reproducir el montaje en un entorno controlado.
- Analisis de coste/beneficio en inferencia: los datos de latencia (1,33-1,38x a dos pasadas, 1,66-1,76x a tres) permiten decidir si el bucle compensa en un despliegue con vLLM.

## Benchmarks y rendimiento

Resultados en el split de test retenido: 500 tareas, 3 semillas de muestreo, temperatura 1, maximo 16.384 tokens generados, vLLM 0.32.0 sobre una H200. Accuracy en porcentaje; diferencias emparejadas por tarea con intervalos bootstrap al 95%.

| Esfuerzo de razonamiento | Release (base) | LoRA plano | Este adaptador, 3 pasadas | 3 pasadas menos release |
|---|---|---|---|---|
| low | 56,53 | 62,33 | 64,80 | +8,3 [+5,8, +10,8] |
| medium | 82,33 | 84,13 | 85,73 | +3,4 [+1,3, +5,5] |
| high | 67,13 | 84,47 | 85,93 | +18,8 [+15,9, +21,8] |

Notas del autor: la fila de high effort debe leerse con cautela porque el release agota el tope de tokens en el 31% de las respuestas, de modo que buena parte de la diferencia es un efecto de presupuesto. A medium effort el modelo con bucle escribe un 14% menos de tokens por respuesta que el release. La ventaja del bucle sobre el LoRA plano incluye el cero a medium effort (+1,6 [-0,4, +3,6]) y crece con la longitud del programa. El profesor `openai/gpt-oss-120b`, muestreado en un endpoint alojado con el mismo tope, obtiene 77,0, 93,6 y 87,7 en low, medium y high respectivamente.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el adaptador pesa 0,1 GB y se evalua sobre un base en bf16. El modelo base `gpt-oss-20b` en bf16 requiere del orden de 40 GB, aunque la model card no lo confirma.
- GPU recomendadas: la evaluacion oficial se ejecuta en una NVIDIA H200. El entorno de carga con `transformers` usa la imagen `public.ecr.aws/whitecircle/halo:hopper-1.3.0`.
- GPU de consumo: no se documenta compatibilidad con RTX 4090 u otras GPU consumer; el checkpoint base en bf16 probablemente no cabe en 24 GB sin cuantizacion, y no se ofrecen pesos cuantizados del adaptador.
- Opciones de despliegue: vLLM 0.32.0 (imagen `public.ecr.aws/whitecircle/halo:vllm-0.32.0-1.3.0`) con el script `scripts.inference.eval_program_output_vllm`; carga en `transformers` + `peft` requiere registrar la arquitectura `gpt_oss_loop` desde el repo de codigo. No se mencionan llama.cpp, Ollama ni TGI.
- Latencia: un paso de decodificacion cuesta 1,33-1,38 veces el del release a dos pasadas y 1,66-1,76 veces a tres pasadas. Throughput absoluto no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la tarea (medium) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este adaptador (3 pasadas) | Base MoE 20B + LoRA | No disponible | 85,73% | Apache 2.0 | Hugging Face (PEFT) |
| `mrwhoisthis/gpt-oss-20b-program-output-lora` (LoRA plano) | Base MoE 20B + LoRA | No disponible | 84,13% | No disponible | Hugging Face |
| `openai/gpt-oss-20b` (release) | MoE 20B | No disponible | 82,33% | Apache 2.0 | Hugging Face |
| `openai/gpt-oss-120b` (profesor) | MoE 120B | No disponible | 93,6% | No disponible | Endpoint alojado |

La comparativa se limita a variantes del mismo modelo base y a su profesor, ya que la model card no ofrece comparaciones con otras familias (Llama, Qwen, etc.) en esta tarea.

## Limitaciones y advertencias

- Una sola familia de tareas: prediccion de salida de programas Python. Fuera de dominio (AIME 2025, GPQA-Diamond) el bucle no muestra ganancia significativa, y los chequeos de regresion en MMLU-Pro y AIME 2025 tienen intervalos amplios que incluyen el cero. No es una mejora general de `gpt-oss-20b`.
- La mejora sobre el LoRA plano no es concluyente a medium effort (+1,6 con intervalo que incluye cero).
- La comparacion a high effort esta contaminada por el tope de tokens del release (31% de respuestas truncadas).
- El modelo con bucle es mas lento: hasta 1,76x el coste por paso de decodificacion a tres pasadas.
- Riesgo de alucinacion en la salida inferida: el modelo predice el valor devuelto sin ejecutar el codigo, por lo que puede producir literales plausibles pero incorrectos.
- La arquitectura `gpt_oss_loop` no esta en `transformers` estandar; requiere el repo de codigo y un script de construccion de checkpoint, lo que anade friccion de despliegue.
- No se documentan sesgos, idiomas soportados ni comportamiento multilingue.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias y el adaptador depende del modelo base y del codigo de Halo, cuyas condiciones deben revisarse por separado.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay validacion independiente de los resultados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mrwhoisthis/gpt-oss-20b-loop-program-output
- Modelo base: https://huggingface.co/openai/gpt-oss-20b
- LoRA plano de referencia: https://huggingface.co/mrwhoisthis/gpt-oss-20b-program-output-lora
- Dataset de entrenamiento: https://huggingface.co/datasets/mrwhoisthis/program-output
- Writeup: https://huggingface.co/spaces/mrwhoisthis/looped-gpt-oss-20b
- Repositorio de codigo Halo (rama `ft-gpt-oss`): https://github.com/hashd1ve/halo/tree/ft-gpt-oss
- Repositorio Halo (organizacion): https://github.com/whitecircle/halo
- Mirror bf16 del base: https://huggingface.co/unsloth/gpt-oss-20b-BF16
