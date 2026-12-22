# frenchtoasters/paw-granite-compiler-350m

## Resumen

`paw-granite-compiler-350m` es un compilador del proyecto Program-as-Weights (PAW) publicado por el usuario `frenchtoasters`. No es un modelo de lenguaje generativo al uso, sino un conjunto de artefactos que traduce una especificación de tarea en lenguaje natural a un "bundle" `.paw`: un adaptador LoRA de rango 64 para `ibm-granite/granite-4.0-350m` más un pseudo-programa que describe la tarea. El objetivo es obtener un adaptador específico de tarea en una sola pasada, sin fine-tuning por tarea, y ejecutarlo localmente con llama.cpp.

El repositorio contiene tres piezas: un LoRA PEFT (rango 16, alpha 32) sobre `ibm-granite/granite-4.0-micro` que redacta el pseudo-programa a partir de la especificación; un mapper de 93.366.272 parámetros (`mapper.pt`) que lee la codificación de la especificación y el pseudo-programa en Granite 4.0 Micro y emite el LoRA de rango 64 para las 28 capas de Granite 4.0 350M; y `eval.json` con las puntuaciones de validación. La licencia es Apache-2.0, heredada de la familia Granite 4.0 de IBM.

Su relevancia es metodológica: demuestra que un modelo base pequeño (350M) puede especializarse por tarea mediante adaptadores generados por otro modelo, con un coste de entrenamiento muy bajo (una única RTX 3090) y ejecución en CPU de portátil. Los resultados publicados por el autor muestran un salto de 24,4% a 83,1% de acierto exacto al aplicar el adaptador generado en 100 tareas reservadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Compilador PAW: LoRA PEFT sobre Granite 4.0 Micro (escritor de pseudo-programas) + mapper de 93.366.272 parametros que emite un LoRA de rango 64 para Granite 4.0 350M |
| Parametros totales | No disponible como cifra unica; el mapper tiene 93.366.272 parametros y el escritor se apoya en Granite 4.0 Micro (3.4B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | El modelo objetivo se ejecuta con `granite-4.0-350m-Q6_K.gguf` (293 MB); el compilador en si no documenta cuantizaciones |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (LoRA PEFT en `pseudo_lora/`), `mapper.pt` (PyTorch, cargable con `weights_only=True`), JSON de evaluacion (`eval.json`) |

## Arquitectura y entrenamiento

El sistema tiene dos etapas. La primera es un LoRA PEFT de rango 16 y alpha 32 montado sobre `ibm-granite/granite-4.0-micro`, entrenado para escribir el pseudo-programa de una tarea a partir de su especificación en inglés. La segunda es un mapper de 93.366.272 parámetros que toma la codificación interna de Granite 4.0 Micro de la especificación y el pseudo-programa y produce un LoRA de rango 64 y alpha 16 dirigido a `q_proj`, `k_proj`, `v_proj`, `o_proj`, `input_linear` y `output_linear` en las 28 capas de Granite 4.0 350M. El adaptador resultante se ejecuta con llama.cpp mediante `programasweights`.

El entrenamiento se hizo con 2.943 tareas generadas sintéticamente por `gpt-4.1-mini`; cada tarea incluye especificación, pseudo-programa y 16 pares de entrada y salida. De ellas, 2.818 se usaron para entrenar el compilador y 100 quedaron reservadas. El escritor de pseudo-programas se entrenó 1.500 pasos con batch 8 y tasa de aprendizaje 2e-4. El mapper se entrenó 6.000 pasos, con 8 tareas por paso y 4 ejemplos por tarea; la pérdida es el error del intérprete sobre los ejemplos del profesor cuando ejecuta con el LoRA generado. Todo el entrenamiento se realizó en una única RTX 3090.

## Capacidades

- Compilación de especificaciones en lenguaje natural a bundles `.paw` ejecutables (adaptador LoRA más pseudo-programa).
- Generación de adaptadores LoRA específicos de tarea en una sola pasada, sin fine-tuning por tarea.
- Ejecución local del adaptador generado sobre Granite 4.0 350M mediante llama.cpp.
- Interfaz Python a través de `programasweights` (`paw.function("my-task.paw")`).
- No dispone de tool calling, modo thinking, visión, audio ni capacidades de agente multi-paso documentadas.
- Capacidades multilingües: no disponibles.

## Casos de uso

- Especialización rápida de un modelo pequeño para una tarea concreta: a partir de una especificación en texto plano, el compilador produce un LoRA que mejora el acierto del intérprete sobre esa tarea sin necesidad de recopilar un dataset grande ni de ejecutar fine-tuning.
- Prototipado en local sin GPU: el bundle resultante se ejecuta con `granite-4.0-350m-Q6_K.gguf` (293 MB) en CPU de portátil, lo que permite validar ideas de tareas personalizadas sin infraestructura de entrenamiento.
- Investigación sobre Program-as-Weights: el repositorio sirve como referencia reproducible para estudiar la generación de adaptadores por parte de otro modelo y comparar el rendimiento frente a adaptadores entrenados directamente.
- Automatización de tareas de transformación de texto estructurado: para tareas con entradas y salidas bien delimitadas (por ejemplo, normalización o extracción de campos), el pseudo-programa actúa como contrato y el LoRA ajusta el comportamiento del modelo base.
- Educación y demostraciones: el flujo completo (especificación, compilación, ejecución) es compacto y se puede mostrar en un taller o tutorial con hardware modesto.
- Evaluación de pipelines de compilación de modelos: útil para medir cuánto se acerca un adaptador generado automáticamente a uno entrenado a mano en una tarea concreta, tal como hace el propio autor en su evaluación.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre 100 tareas reservadas (800 ejemplos), usando el pseudo-programa del profesor como entrada:

| Ejecucion del interprete | Aciertos |
|---|---|
| Solo prompt, sin adaptador | 195 (24,4%) |
| Con el adaptador generado | 665 (83,1%) |

Evaluación extremo a extremo sobre 20 tareas reservadas (320 ejemplos), con el compilador generando el pseudo-programa y el bundle ejecutándose en `programasweights` sobre CPU de portátil: 254 aciertos (79,4%).

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Compilación: carga Granite 4.0 Micro (3.4B parámetros); en CPU requiere aproximadamente 14 GB de memoria.
- Ejecución del bundle generado: `granite-4.0-350m-Q6_K.gguf` ocupa 293 MB y se ejecuta en CPU de portátil.
- Entrenamiento: una única RTX 3090 según el autor.
- GPU recomendadas: no disponibles; el flujo documentado es CPU para compilación y ejecución, y RTX 3090 para entrenamiento.
- Cabe en GPU de consumo: el modelo objetivo de 350M en Q6_K sí; el compilador con Granite 4.0 Micro requiere una GPU con memoria suficiente para 3.4B parámetros, no especificada.
- Opciones de despliegue: llama.cpp (vía `programasweights`) para el modelo objetivo; PyTorch para el compilador y el mapper.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada modelos comparables de la misma categoría (compiladores de adaptadores LoRA a partir de especificaciones).

## Limitaciones y advertencias

- Los datos de entrenamiento, las tareas reservadas y sus respuestas fueron generados por `gpt-4.1-mini` y nadie los verificó manualmente.
- Las tareas reservadas provienen del mismo generador que las de entrenamiento, por lo que la evaluación puede sobreestimar la generalización a tareas reales.
- El propio autor advierte de que un adaptador generado puntuará por debajo de un adaptador fine-tuned específicamente para una tarea.
- La evaluación se limita a acierto exacto en tareas sintéticas; no hay datos de robustez, sesgos ni comportamiento fuera de distribución.
- El flujo depende de scripts externos (`compiler.py` y `cbt_offline.py` de `paw-simple-workshop/setup` en el repositorio `ivv-cap-scan`) y de la librería `programasweights`, lo que añade dependencias no incluidas en el repositorio.
- La licencia Apache-2.0 permite uso comercial, pero la calidad y la procedencia sintética de los datos de entrenamiento deben tenerse en cuenta antes de desplegar en producción.
- No hay información sobre idiomas soportados ni longitud de contexto.

## Enlaces

- Hugging Face: https://huggingface.co/frenchtoasters/paw-granite-compiler-350m
- Proyecto Program-as-Weights: https://paw.dev
- Modelo base: https://huggingface.co/ibm-granite/granite-4.0-micro
- Modelo objetivo (GGUF): https://huggingface.co/ibm-granite/granite-4.0-350m-GGUF
