# auRose94/Qwen2.5-1.5B-Instruct-waeq-gptq-pchip-5bit

## Resumen

Qwen2.5-1.5B-Instruct-waeq-gptq-pchip-5bit es una version cuantizada del modelo Qwen2.5-1.5B-Instruct de Alibaba Qwen, publicada por el desarrollador independiente auRose94. No se trata de una cuantizacion convencional: el archivo de pesos no almacena matrices de numeros, sino que cada pagina de 512 pesos se codifica como una pequena curva monotona PCHIP (interpolacion cubica de Hermite por tramos) mas coordenadas empaquetadas en 5 bits, acompanada de una trayectoria continua de profundidad por grupo de capas. El resultado se carga de vuelta como un modelo causal estilo HuggingFace que genera tokens.

La innovacion clave respecto a una cuantizacion por redondeo al vecino mas cercano es el uso de compensacion de error de estilo GPTQ durante la asignacion de niveles: cada peso se elige teniendo en cuenta las estadisticas de entrada de su capa (retroalimentacion de error por columnas, calibrada sobre WikiText-103), en lugar de redondearse de forma independiente. Segun la model card, esto reduce la perplejidad de 3.9808 (redondeo 5 bits) a 3.8647 frente a los 3.7470 del modelo FP16 original.

El modelo es relevante como demostracion tecnica de un codec de pesos basado en ecuaciones (weights-as-equations) que alcanza 5,25 bits por parametro y un archivo de 0,96 GiB, un 3,05x mas pequeno que la fuente FP16. Es un trabajo de investigacion sobre compresion de modelos, no un modelo nuevo: conserva intactas las capacidades del Qwen2.5-1.5B-Instruct subyacente, con la degradacion medida que se detalla mas abajo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen2.5-1.5B-Instruct), pesos codificados con codec spline_quantile |
| Parametros totales | 1,54B |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base, no confirmada en la model card) |
| Tipos de cuantizacion | 5,25 bits por parametro (5 bits de coordenadas + metadatos de curva); codec PCHIP de 8 nudos por pagina de 512 pesos; GPTQ con blocksize 128, damping 0,01 |
| Idiomas soportados | no disponible (la model card no los declara; heredados del modelo base) |
| Licencia | Apache 2.0 (obra derivada de Qwen2.5-1.5B-Instruct); el codigo waeq es MIT |
| Formato de pesos | `.waeq` (archivo `gptq_hybrid_pchip_5b.waeq`, 0,96 GiB), requiere la libreria waeq v0.4.0 |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer decoder-only denso de 1,54B parametros, el Qwen2.5-1.5B-Instruct. La intervencion de auRose94 no modifica la arquitectura ni reentrena: recodifica los pesos. Cada pagina de 512 pesos se representa mediante una curva de cuantiles PCHIP monotona de 8 nudos y coordenadas de 5 bits; el archivo contiene 7 grupos de trayectoria (con una trayectoria continua de profundidad por grupo) y 142 tensores independientes. La trayectoria de spline es identidad, es decir, se conserva cada pagina real.

La asignacion de niveles usa compensacion de error GPTQ sobre las 196 matrices del modelo, con blocksize 128, damping 0,01 y sin ordenacion por activaciones. La calibracion emplea 32 bloques de 1.024 tokens del split de validacion de WikiText-103. No hay entrenamiento adicional, RLHF ni DPO en esta ficha: es puramente un proceso de compresion con compensacion. El codec se denomina `spline_quantile` y la libreria de soporte es waeq v0.4.0 (MIT).

## Capacidades

- Generacion de texto autoregresiva, heredada del Qwen2.5-1.5B-Instruct.
- Razonamiento basico y respuesta a instrucciones (modelo Instruct del base).
- Generacion de codigo y matematicas a nivel del modelo base de 1,5B (no verificado en esta ficha).
- Soporte de tool calling / function calling: no confirmado en la informacion proporcionada (depende del base).
- Capacidades de agente y razonamiento multi-paso: no confirmadas.
- Capacidades multilingues: no declaradas en la model card.
- No dispone de vision ni audio.
- Generacion greedy reproducible mediante el comando `waeq generate ... --greedy`.

## Casos de uso

- Investigacion en compresion de modelos: servir como referencia reproducible de un codec de pesos basado en ecuaciones, comparando GPTQ frente a redondeo al vecino con el mismo tamano de archivo.
- Despliegue con huella de almacenamiento reducida: el archivo de 0,96 GiB frente a los ~3 GiB en FP16 permite distribuir el modelo en entornos con disco o ancho de banda limitados, aunque la memoria por token no se reduce.
- Evaluacion de degradacion por cuantizacion: usar los datos de perplejidad y acuerdo top-1 (89,5%) para estudiar el impacto de 5 bits en tareas concretas antes de adoptar el formato.
- Prototipado en CPU: la validacion de la model card es CPU en fp32, por lo que sirve para entornos sin GPU donde se prioriza el almacenamiento.
- Pruebas de pipelines de carga: validar la integracion de la libreria waeq en flujos de HuggingFace-style causal LM antes de escalar a modelos mayores.
- Docencia sobre cuantizacion: ilustrar la diferencia entre redondeo independiente y compensacion de error con numeros medidos y reproducibles.

## Benchmarks y rendimiento

Los unicos datos publicados son evaluaciones de perplejidad teacher-forced sobre 8 pasajes fijos (1.006 tokens), en CPU y fp32, comparadas con la fuente FP16:

| Archivo | Bits/param | Tamano | PPL fuente | PPL archivo | Ratio PPL | dNLL vs fuente | Coseno de logits | Acuerdo top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| 5-bit PCHIP + GPTQ (este) | 5,25 | 0,96 GiB | 3,7470 | 3,8647 | 1,031x | +0,031 +/- 0,009 | 0,9855 | 89,5% |
| 5-bit PCHIP, redondeo | 5,25 | 0,96 GiB | 3,7470 | 3,9808 | 1,062x | +0,061 +/- 0,015 | 0,9793 | 88,2% |
| 6-bit PCHIP, redondeo | 6,25 | 1,14 GiB | 3,7470 | 3,7863 | 1,010x | +0,010 +/- 0,008 | 0,9934 | 93,0% |

Diferencias pareadas: GPTQ 5 bits frente a redondeo 5 bits, -0,030 +/- 0,015 nats; GPTQ 5 bits frente a redondeo 6 bits, +0,020 +/- 0,012 nats. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el modelo tiene 1,54B parametros; en el formato waeq ocupa 0,96 GiB en disco, pero los pesos se materializan por capa en tiempo de ejecucion, por lo que la memoria de trabajo se aproxima a la de un modelo de 1,5B en precision de computo (varios GiB en fp16/fp32).
- GPU recomendadas: cualquier GPU con al menos ~4-8 GB de VRAM para un modelo de 1,5B; no hay cifras medidas en GPU en la informacion proporcionada.
- Cabe en GPU de consumo (RTX 3060, 4060, 4090, etc.), aunque la model card no aporta cifras de VRAM medidas.
- Opciones de despliegue: libreria waeq v0.4.0 (`waeq generate`), instalable desde GitHub; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. La validacion es CPU-only y la ruta de sintesis en GPU tiene test unitario pero sin benchmarks.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | PPL (evaluacion propia) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este (5-bit PCHIP + GPTQ) | 1,54B | no disponible | 3,8647 | Apache 2.0 | HuggingFace (waeq) |
| Qwen2.5-1.5B-Instruct FP16 | 1,54B | no disponible | 3,7470 (fuente) | Apache 2.0 | HuggingFace |
| 6-bit PCHIP redondeo (mismo autor) | 1,54B | no disponible | 3,7863 | Apache 2.0 | HuggingFace |

No se dispone de comparacion con otras tecnicas de cuantizacion (AWQ, GPTQ estandar, GGUF Q5) en la informacion proporcionada.

## Limitaciones y advertencias

- La calibracion se hizo solo con WikiText-103; la calidad en otros dominios o tareas no se ha medido.
- "Sin diferencia medida" no equivale a "igual": la diferencia pareada frente al archivo de 6 bits es +0,020 +/- 0,012, ligeramente a favor del de 6 bits.
- La validacion es solo en CPU; la ruta de sintesis en GPU no tiene benchmarks.
- Los pesos se materializan por capa en ejecucion: se ahorra almacenamiento y huella de carga, no ancho de banda de memoria por token.
- El conjunto de evaluacion es pequeno y fijo (8 pasajes); no sustituye a una suite de benchmarks.
- Riesgo de alucinacion y sesgos: no evaluados en esta ficha; heredados del modelo base.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el codigo waeq es MIT y el formato requiere esa libreria.
- Requiere instalar waeq desde el repositorio GitHub, no desde PyPI; dependencia de una version concreta (v0.4.0).

## Enlaces

- HuggingFace: https://huggingface.co/auRose94/Qwen2.5-1.5B-Instruct-waeq-gptq-pchip-5bit
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Repositorio waeq: https://github.com/auRose94/waeq
