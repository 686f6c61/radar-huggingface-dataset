# mrwhoisthis/gpt-oss-20b-program-output-lora

## Resumen

`mrwhoisthis/gpt-oss-20b-program-output-lora` es un adaptador LoRA de rango 32 entrenado sobre el modelo base `openai/gpt-oss-20b` para la prediccion de salidas de programas (program-output prediction). Lo desarrolla el usuario mrwhoisthis como parte de la competicion White Circle Halo Competition, en la pista `ft-gpt-oss`, y sirve como control de otro adaptador del mismo autor con atencion en bucle (`gpt-oss-20b-loop-program-output`).

El adaptador se aplica sobre las proyecciones de atencion de las 24 capas del modelo base y se entrena con un epoch de SFT (590 pasos de 16 secuencias, tasa de aprendizaje 1e-4) sobre el dataset `mrwhoisthis/program-output`. Su relevancia radica en que muestra mejoras medibles de exactitud frente al modelo de referencia en una tarea de razonamiento sobre codigo, especialmente en niveles altos de esfuerzo de razonamiento.

Al ser un adaptador PEFT sobre un modelo de 20B, no requiere reentrenar el modelo completo y puede cargarse con PEFT estandar o con vLLM (imagen Halo 1.3.0) sobre el modelo base en BF16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer `openai/gpt-oss-20b` |
| Parametros totales | No disponible (el adaptador es LoRA de rango 32 sobre proyecciones de atencion de 24 capas; el base es de 20B) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el adaptador se evalua sobre el base en BF16) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 32 insertado en las proyecciones de atencion de las 24 capas del modelo base `openai/gpt-oss-20b`. Se entrena con la herramienta Halo (repositorio `hashd1ve/halo`, rama `ft-gpt-oss`) usando la receta `examples/sft/gptoss/gptoss-20b-program-output-lora.yaml`: un epoch de SFT, 590 pasos de 16 secuencias y tasa de aprendizaje 1e-4. Los datos provienen del dataset `mrwhoisthis/program-output`, orientado a predecir la salida de programas.

El adaptador es el control del adaptador `gpt-oss-20b-loop-program-output`, que emplea los mismos datos, receta y semilla pero con un tramo en bucle en la arquitectura. La evaluacion se realiza sobre el split de test del dataset (500 tareas, 3 semillas de muestreo, hasta 16.384 tokens generados) y se mide exactitud en porcentaje segun el nivel de esfuerzo de razonamiento (low, medium, high).

## Capacidades

- Generacion de texto y razonamiento sobre problemas de codigo.
- Prediccion de la salida de programas (program-output prediction), tarea principal del adaptador.
- Razonamiento con niveles de esfuerzo configurables (low, medium, high), heredados del modelo base.
- Carga como adaptador PEFT estandar sobre `openai/gpt-oss-20b` o mediante vLLM con la imagen Halo 1.3.0.
- No se documentan capacidades de tool calling, agentes, vision ni audio en la informacion disponible.

## Casos de uso

- Evaluacion comparativa de tecnicas de adaptacion: sirve como control frente al adaptador con atencion en bucle para aislar el efecto del tramo en bucle en la misma receta y datos.
- Prediccion de salidas de programas en entornos de evaluacion automatica: el adaptador mejora la exactitud del base en la tarea de program-output, util para validar soluciones de codigo sin ejecutarlas.
- Generacion de respuestas de razonamiento en pipelines de evaluacion de modelos: el nivel de esfuerzo alto reduce el porcentaje de respuestas que alcanzan el limite de tokens (el base lo alcanza en el 31% de sus respuestas a esfuerzo alto).
- Investigacion en adaptacion PEFT de bajo coste: al ser un LoRA de rango 32, permite reproducir el entrenamiento con recursos limitados sobre un modelo de 20B en BF16.
- Benchmarking de infraestructura de inferencia: se evalua con vLLM 0.32.0 y el script `scripts.inference.eval_program_output_vllm`, util para medir latencia y throughput en tareas de generacion larga (hasta 16.384 tokens).
- Base para adaptadores especializados en tareas de codigo: la receta de SFT de un epoch y 590 pasos puede reutilizarse como punto de partida para dominios similares.

## Benchmarks y rendimiento

Resultados en el split de test de `mrwhoisthis/program-output` (500 tareas, 3 semillas de muestreo, hasta 16.384 tokens generados). Exactitud en %.

| Esfuerzo de razonamiento | Release (base) | Este adaptador | Diferencia, intervalo 95% |
|---|---|---|---|
| low | 56.53 | 62.33 | +5.8 [+3.3, +8.4] |
| medium | 82.33 | 84.13 | +1.8 [-0.3, +3.9] |
| high | 67.13 | 84.47 | +17.3 [+14.5, +20.1] |

A esfuerzo alto, el modelo base alcanza el limite de tokens en el 31% de sus respuestas, por lo que la diferencia de +17.3 puntos mezcla exactitud con ajuste al presupuesto de tokens.

## Requisitos de hardware

- El adaptador LoRA es pequeno (repositorio de 0.0 GB en la informacion disponible) y se aplica sobre el modelo base `openai/gpt-oss-20b` en BF16.
- VRAM estimada para inferencia: no disponible en la informacion proporcionada; depende del modelo base en BF16 y de la longitud de contexto.
- GPU recomendadas: no disponibles en la informacion proporcionada.
- Opciones de despliegue documentadas: vLLM (imagen `public.ecr.aws/whitecircle/halo:vllm-0.32.0-1.3.0`) y PEFT estandar sobre `openai/gpt-oss-20b`.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento en program-output | Licencia |
|---|---|---|---|---|---|
| `mrwhoisthis/gpt-oss-20b-program-output-lora` | LoRA sobre gpt-oss-20b | No disponible (base 20B) | No disponible | 62.33 / 84.13 / 84.47 (low/medium/high) | Apache 2.0 |
| `mrwhoisthis/gpt-oss-20b-loop-program-output` | LoRA con atencion en bucle sobre gpt-oss-20b | No disponible (base 20B) | No disponible | No disponible en la informacion proporcionada | No disponible |
| `openai/gpt-oss-20b` (release) | Modelo base | 20B | No disponible | 56.53 / 82.33 / 67.13 (low/medium/high) | No disponible en la informacion proporcionada |

## Limitaciones y advertencias

- La tarea evaluada es especifica (program-output prediction); el adaptador no esta documentado para otras tareas.
- El modelo base alcanza el limite de tokens en el 31% de las respuestas a esfuerzo alto, lo que afecta a la comparacion de rendimiento.
- No se dispone de informacion sobre sesgos, idiomas soportados ni riesgo de alucinacion especifico del adaptador.
- La licencia del adaptador es Apache 2.0, pero la licencia del modelo base `openai/gpt-oss-20b` no se detalla en la informacion proporcionada; conviene verificarla antes de uso comercial.
- El adaptador se ha entrenado con un unico epoch y un dataset pequeno de 500 tareas de test; puede no generalizar a dominios de codigo distintos.
- No se documentan capacidades de tool calling, agentes ni multimodalidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mrwhoisthis/gpt-oss-20b-program-output-lora
- Adaptador con atencion en bucle (control): https://huggingface.co/mrwhoisthis/gpt-oss-20b-loop-program-output
- Writeup de la competicion: https://huggingface.co/spaces/mrwhoisthis/looped-gpt-oss-20b
- Dataset: https://huggingface.co/datasets/mrwhoisthis/program-output
- Repositorio Halo (rama ft-gpt-oss): https://github.com/hashd1ve/halo/tree/ft-gpt-oss
- Repositorio Halo (whitecircle): https://github.com/whitecircle/halo
- Modelo base: https://huggingface.co/openai/gpt-oss-20b
