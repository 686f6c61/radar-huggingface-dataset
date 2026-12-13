# mrwhoisthis/gpt-oss-20b-program-output-lora

## Resumen

El modelo `mrwhoisthis/gpt-oss-20b-program-output-lora` es un adaptador LoRA de rango 32 sobre `openai/gpt-oss-20b`, desarrollado por el usuario mrwhoisthis para la competicion White Circle Halo (pista `ft-gpt-oss`). Resuelve una tarea muy concreta: predecir la salida de programas a partir de su codigo, un problema de razonamiento sobre ejecucion simbolica que exige al modelo simular mentalmente el comportamiento de un fragmento de codigo. Se trata del adaptador de control del proyecto `mrwhoisthis/gpt-oss-20b-loop-program-output`, con los mismos datos, receta y semilla, pero sin el mecanismo de bucle (looped span) que caracteriza a la variante experimental.

El modelo base, `openai/gpt-oss-20b`, es un transformer denso de 20 mil millones de parametros publicado por OpenAI bajo licencia Apache 2.0, con ventana de contexto amplia y modo de razonamiento configurable por esfuerzo (low, medium, high). El adaptador anade una capa de especializacion ligera sobre las proyecciones de atencion de las 24 capas del modelo, sin modificar los pesos base. Su relevancia radica en que demuestra que un ajuste fino supervisado de una sola epoca sobre un dataset pequeno (590 pasos) puede mejorar de forma medible el rendimiento en tareas de prediccion de salida de programas, especialmente en el regimen de esfuerzo alto.

El repositorio tiene un tamano de 0.0 GB porque solo contiene los pesos del adaptador (ficheros safetensors de PEFT), no el modelo completo. Es un artefacto de investigacion orientado a la competicion y a la reproducibilidad, no un modelo listo para produccion general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer denso `openai/gpt-oss-20b` |
| Parametros totales | 20 mil millones (modelo base); adaptador LoRA de rango 32 sobre proyecciones de atencion de 24 capas |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada de `openai/gpt-oss-20b`) |
| Tipos de cuantizacion | no disponible (el adaptador se evalua con base en BF16; compatible con cuantizaciones del modelo base) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 32 aplicado a las proyecciones de atencion de las 24 capas del modelo base `openai/gpt-oss-20b`. Se entreno con la herramienta Halo (rama `ft-gpt-oss`, receta `examples/sft/gptoss/gptoss-20b-program-output-lora.yaml`) durante una sola epoca de SFT: 590 pasos con 16 secuencias por paso y tasa de aprendizaje 1e-4. El dataset es `mrwhoisthis/program-output`, orientado a la prediccion de la salida de programas. No se menciona uso de RLHF, DPO ni tecnicas de alineacion adicionales; es un ajuste supervisado puro sobre el modelo base.

La innovacion tecnica del proyecto no reside en este adaptador, sino en su contraparte `mrwhoisthis/gpt-oss-20b-loop-program-output`, que introduce un "looped span" (tramo de computo repetido) sobre el mismo modelo. Este adaptador de control sirve para aislar el efecto del bucle comparando ambas variantes con datos, receta y semilla identicos. La evaluacion se realiza con vLLM 0.32.0 en la imagen `public.ecr.aws/whitecircle/halo:vllm-0.32.0-1.3.0`, con un maximo de 16.384 tokens generados.

## Capacidades

- Generacion de texto y razonamiento sobre codigo: predice la salida de ejecucion de programas a partir de su codigo fuente.
- Razonamiento multi-paso con esfuerzo configurable: el modelo base expone modos low, medium y high de razonamiento, y el adaptador se evaluo en los tres.
- Capacidad de generar hasta 16.384 tokens por respuesta en la evaluacion, lo que permite cadenas de razonamiento largas.
- Compatibilidad con PEFT estandar: se carga con la libreria PEFT sobre `openai/gpt-oss-20b`.
- Compatibilidad con vLLM para inferencia de alto rendimiento con adaptadores.
- Soporte de tool calling y function calling: heredado del modelo base `openai/gpt-oss-20b`, no verificado especificamente en el adaptador.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Evaluacion de modelos de razonamiento sobre codigo: el adaptador sirve como referencia de control en experimentos que comparan arquitecturas con y sin mecanismos de bucle, permitiendo medir el efecto aislado del looped span.
- Prediccion de salida de programas en pipelines de ensenanza: dado un fragmento de codigo, el modelo estima su salida para generar ejercicios resueltos o material docente, aprovechando el modo de razonamiento alto que alcanza 84,47 % de acierto.
- Investigacion en ajuste fino eficiente: al ser un LoRA de rango 32 sobre 24 capas, es un caso de estudio reproducible de SFT de una epoca con 590 pasos, util para calibrar recetas de bajo coste.
- Benchmarking de infraestructura de inferencia: la receta de evaluacion con vLLM y adaptadores PEFT permite comparar throughput y latencia entre configuraciones de servido.
- Deteccion de errores en codigo mediante simulacion: el modelo puede usarse para contrastar la salida esperada de un programa frente a la real, como heuristica de depuracion en entornos controlados.
- Reproducibilidad de competiciones: el adaptador y su script de evaluacion permiten replicar los resultados de la pista `ft-gpt-oss` de la White Circle Halo Competition.

## Benchmarks y rendimiento

Resultados sobre el split de test reservado de `mrwhoisthis/program-output`: 500 tareas, 3 semillas de muestreo, maximo 16.384 tokens generados. Precision en porcentaje.

| Esfuerzo de razonamiento | Release (base) | Este adaptador | Diferencia, intervalo 95 % |
|---|---|---|---|
| low | 56.53 | 62.33 | +5.8 [+3.3, +8.4] |
| medium | 82.33 | 84.13 | +1.8 [-0.3, +3.9] |
| high | 67.13 | 84.47 | +17.3 [+14.5, +20.1] |

En esfuerzo alto, el modelo base alcanza el limite de tokens en el 31 % de sus respuestas, por lo que buena parte de la diferencia se atribuye a un efecto de presupuesto de generacion.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el modelo base de 20 mil millones de parametros en BF16 requiere aproximadamente 40 GB de VRAM, y en cuantizacion de 8 bits unos 20 GB, y en 4 bits unos 10-12 GB (estimaciones estandar para modelos de este tamano, no confirmadas en la informacion proporcionada).
- GPU recomendadas: A100 40 GB o 80 GB, H100, y GPUs consumer de gama alta con suficiente VRAM para el modelo base cuantizado.
- Cabe en GPU consumer: probablemente en RTX 4090 (24 GB) con cuantizacion de 8 o 4 bits del modelo base; no confirmado en la informacion proporcionada.
- Opciones de despliegue: vLLM (imagen `public.ecr.aws/whitecircle/halo:vllm-0.32.0-1.3.0`), PEFT estandar; compatibilidad con llama.cpp u Ollama no confirmada para el adaptador.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (program-output, high) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este adaptador (`gpt-oss-20b-program-output-lora`) | 20B + LoRA r32 | no disponible | 84.47 % | Apache 2.0 | Hugging Face |
| `mrwhoisthis/gpt-oss-20b-loop-program-output` | 20B + LoRA con looped span | no disponible | no disponible en la informacion proporcionada | Apache 2.0 (presumible) | Hugging Face |
| `openai/gpt-oss-20b` (base) | 20B | no disponible | 67.13 % (high), 82.33 % (medium) | Apache 2.0 | Hugging Face |

La comparativa directa con otros adaptadores de la misma competicion no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Especializacion estrecha: el adaptador esta entrenado exclusivamente para prediccion de salida de programas; su rendimiento en tareas generales de texto no esta evaluado y puede degradarse respecto al modelo base.
- Sesgos: no se documentan sesgos especificos, pero al heredar el modelo base puede reproducir sesgos presentes en sus datos de entrenamiento.
- Riesgo de alucinacion: alto en tareas de simulacion de ejecucion, ya que el modelo predice salidas sin ejecutar realmente el codigo; los errores pueden ser sutiles y difíciles de detectar.
- Efecto de presupuesto: en esfuerzo alto, el modelo base agota el limite de 16.384 tokens en el 31 % de las respuestas, lo que infla la mejora aparente del adaptador; la comparacion debe interpretarse con cautela.
- Limitaciones de contexto e idioma: no documentadas; dependen del modelo base y no se han verificado para el adaptador.
- Licencia Apache 2.0: permite uso comercial, pero el adaptador se distribuye como artefacto de investigacion sin garantias de calidad en produccion.
- Sin descargas ni likes en el momento de la consulta: no hay evidencia de validacion por parte de la comunidad.
- Dependencia de la herramienta Halo y de una version concreta de vLLM para reproducir los resultados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mrwhoisthis/gpt-oss-20b-program-output-lora
- Modelo base: https://huggingface.co/openai/gpt-oss-20b
- Variante con looped span: https://huggingface.co/mrwhoisthis/gpt-oss-20b-loop-program-output
- Dataset: https://huggingface.co/datasets/mrwhoisthis/program-output
- Writeup del proyecto: https://huggingface.co/spaces/mrwhoisthis/looped-gpt-oss-20b
- Repositorio de Halo (rama `ft-gpt-oss`): https://github.com/hashd1ve/halo/tree/ft-gpt-oss
- Repositorio de Halo (organizacion White Circle): https://github.com/whitecircle/halo
