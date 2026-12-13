# bitmask/gemma-3-4b-it-ua-math5-lora

## Resumen

`bitmask/gemma-3-4b-it-ua-math5-lora` es un adaptador LoRA sobre el modelo base `google/gemma-3-4b-it` disenado para resolver problemas verbales de matematicas de quinto grado del sistema educativo ucraniano. Lo desarrolla el usuario bitmask en el contexto del curso UCU AI 2026 (Homework 4, competicion de Kaggle). El adaptador no produce la respuesta directamente: genera un programa corto en Python que, al ejecutarse en un sandbox, calcula el valor final que se toma como prediccion.

El enfoque es relevante porque demuestra que un adaptador de bajo rango (r=16) entrenado en una unica GPU de consumo de 8 GB (RTX 3070) con QLoRA puede llevar a un modelo de 4 mil millones de parametros del 80,4% al 100,0% de exactitud en un conjunto de validacion fijo de 306 problemas, superando tecnicas como chain of thought, few-shot o majority vote sobre el modelo base sin ajuste.

La ficha describe un artefacto muy especializado: no es un modelo de proposito general, sino un adaptador de tarea unica para un dominio linguistico (ucraniano) y tematico (aritmetica, fracciones, decimales, unidades, redondeo, porcentajes, geometria simple y movimiento) muy concretos. Su valor esta en el metodo (tool use con Python verificado) mas que en la cobertura.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only Gemma-3 (modelo base `google/gemma-3-4b-it`) |
| Parametros totales | Adaptador LoRA de bajo rango (r=16); parametros totales del adaptador no disponibles; base de 4B parametros |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del modelo base, no especificada) |
| Tipos de cuantizacion | Base cargada en 4-bit NF4 (bitsandbytes) con computo en bf16; cuantizaciones del adaptador no disponibles |
| Idiomas soportados | Ucraniano (uk) |
| Licencia | gemma (Gemma Terms of Use) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `google/gemma-3-4b-it`, un transformer decoder-only de 4 mil millones de parametros. El entrenamiento usa QLoRA: el modelo base se carga en 4-bit NF4 con bitsandbytes y el computo se hace en bf16. Los modulos LoRA (r=16, alpha=16, dropout=0,05) se insertan en las proyecciones q/k/v/o del modelo de lenguaje. La perdida se calcula solo sobre los tokens de la solucion, con un ejemplo por paso, acumulacion de gradiente 8, optimizador AdamW, learning rate 1e-4 y gradient clipping 1.0. Todo el entrenamiento cabe en una GPU de portatil de 8 GB (RTX 3070).

Los datos de entrenamiento son soluciones cortas en Python cuyo resultado ejecutado se verifico contra una respuesta conocida. No se uso ningun modelo propietario para escribir, etiquetar ni comprobar datos. El proceso tuvo tres rondas: la ronda 1 genero 1055 soluciones con el propio Gemma-3-4B-it base sobre 1104 problemas de entrenamiento (con reintentos hasta 4 veces a temperatura 0,8 y filtro de codigo ejecutable, respuesta correcta y no hardcodeada); la ronda 2 limpio 14 soluciones de redondeo defectuosas y anadio 520 problemas sinteticos (1561 ejemplos en total); la ronda 3, que produce este adaptador, continuo desde la ronda 2 durante 1 epoca sobre 1981 ejemplos (los de la ronda 2 mas 420 sinteticos nuevos). Los problemas sinteticos se generaron con codigo Python propio para las habilidades donde el modelo base fallaba (redondeo, numeros mixtos, unidades de masa incluidos toneladas y centner, porcentajes, medias, lado de un cuadrado, potencias, orden de operaciones, reduccion de fracciones, volumen, movimiento y problemas de dos pasos); cada generador fija primero la respuesta y construye el enunciado alrededor, y toda solucion se ejecuta para verificar que reproduce esa respuesta.

## Capacidades

- Generacion de programas cortos en Python a partir de un enunciado de problema matematico en ucraniano, con la respuesta final asignada a la variable `answer`.
- Resolucion de aritmetica, fracciones (con `Fraction`), decimales, unidades de masa (t, c, kg), redondeo escolar (half up), porcentajes, medias, potencias, orden de operaciones, reduccion de fracciones, volumen, geometria simple (lado de un cuadrado) y problemas de movimiento y de dos pasos.
- Uso de herramientas (tool use): el modelo no calcula, delega el computo en el interprete de Python, lo que reduce errores aritmeticos.
- Formato de salida controlado: un unico bloque de codigo Python, con comentario inicial indicando que se busca y ultima linea `answer = ...`.
- Capacidades multilingues limitadas al ucraniano para esta tarea; no se documenta soporte de otros idiomas en el adaptador.
- No se documentan capacidades de vision, audio, agentes multi-paso ni modos de razonamiento extendido mas alla del flujo de generacion de codigo.

## Casos de uso

- Evaluacion academica automatizada de problemas de matematicas de quinto grado en ucraniano: el adaptador genera el codigo, se ejecuta en sandbox y el valor de `answer` se compara con la solucion de referencia, lo que permite corregir lotes de ejercicios sin intervencion humana.
- Tutoria educativa con verificacion: en una plataforma de aprendizaje, el sistema puede mostrar al alumno el programa Python generado y su ejecucion como explicacion paso a paso del resultado, apropiado porque el modelo produce codigo legible y ejecutable en lugar de una respuesta opaca.
- Generacion de datasets sinteticos de matematicas: los generadores descritos en la model card (que fijan la respuesta y construyen el enunciado) pueden reutilizarse para ampliar corpus de entrenamiento o de evaluacion en ucraniano.
- Pipeline de Kaggle o competiciones de NLP: el adaptador sirve como componente de un sistema de respuesta automatica con ejecucion de codigo, adecuado por su exactitud del 100,0% en la particion de validacion fija de 306 problemas.
- Prototipado de asistentes de deberes para familias ucranianas: con un entorno de ejecucion aislado, el modelo puede resolver ejercicios escolares y devolver la respuesta en el formato canonico de la competicion.
- Investigacion sobre tool use y verificacion de codigo: el adaptador es un caso de estudio reproducible de como el uso de Python ejecutado supera a chain of thought (80,4%) y few-shot (88,6%) en el mismo modelo base, util para experimentos de ablacion.
- Despliegue en hardware modesto: al ser un adaptador sobre una base de 4B cuantizable a 4-bit, puede ejecutarse en una unica GPU de consumo de 8 GB, lo que lo hace viable para demos locales o entornos sin infraestructura dedicada.

## Benchmarks y rendimiento

Resultados de exactitud (exact-match) en el formato canonico de respuesta de la competicion, sobre una particion de validacion fija de 306 problemas (20% de `train.csv`, estratificada por habilidad, semilla 42, nunca usada en entrenamiento):

| Modelo | Exactitud en validacion |
|---|---|
| Gemma-3-4B-it, chain of thought | 80,4% |
| Gemma-3-4B-it, few-shot | 88,6% |
| Gemma-3-4B-it, uso de Python (mismo prompt) | 94,8% |
| Gemma-3-4B-it, majority vote de 4 prompts | 97,4% |
| LoRA ronda 1 | 97,4% |
| LoRA ronda 2 | 99,7% |
| LoRA ronda 3 (este adaptador) | 100,0% |

Comprobaciones adicionales, tambien fuera de entrenamiento:
- Conjunto `hard`: 63 problemas de entrenamiento excluidos, en su mayoria no resueltos por el Gemma base; la ronda 2 y este adaptador acertaron los 63.
- Conjunto `new`: 140 problemas generados de nuevo; la ronda 2 fallo 4 y este adaptador 0. El autor advierte que estos problemas provienen de los mismos generadores que parte de los datos de la ronda 3, por lo que la prueba es mas facil de lo que parece.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 3-4 GB con la base en 4-bit NF4 y computo en bf16, segun la configuracion de la model card; el adaptador anade una sobrecarga minima.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para la configuracion documentada; el autor entreno en una RTX 3070 de portatil. Para mayor throughput, A100 o H100 con la base en bf16 completa.
- Cabe en GPU de consumo: si, en RTX 3070, RTX 4060 Ti, RTX 4070 y superiores con 8 GB o mas; en GPUs de 6 GB puede requerir cuantizacion adicional no documentada.
- Opciones de despliegue: `transformers` + `peft` + `bitsandbytes` (configuracion oficial de la model card); vLLM, llama.cpp, Ollama y TGI no estan documentados para este adaptador en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de comparativas publicadas con otros adaptadores o modelos de la misma categoria en la informacion proporcionada. La comparacion mas cercana disponible es interna, frente al propio modelo base sin ajuste con distintas estrategias de prompting (ver seccion de benchmarks): el adaptador supera al base con chain of thought (80,4%), few-shot (88,6%), uso de Python (94,8%) y majority vote (97,4%) en la misma particion de validacion.

| Modelo | Parametros | Contexto | Exactitud en validacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este adaptador (LoRA ronda 3) | 4B (base) + LoRA r=16 | No disponible | 100,0% | gemma | Hugging Face |
| Gemma-3-4B-it con Python tool use | 4B | No disponible | 94,8% | gemma | Hugging Face |
| Gemma-3-4B-it con majority vote | 4B | No disponible | 97,4% | gemma | Hugging Face |

## Limitaciones y advertencias

- Dominio muy restringido: solo problemas de matematicas de quinto grado en ucraniano; no es un modelo de proposito general ni debe usarse fuera de esa tarea.
- Dependencia de ejecucion de codigo: la respuesta solo es valida si el programa Python se ejecuta en un sandbox; el modelo no produce la respuesta directamente.
- El autor advierte que la comprobacion en el conjunto `new` es mas facil de lo que parece porque esos problemas comparten generadores con parte de los datos de entrenamiento; la exactitud del 100,0% debe interpretarse con cautela.
- Riesgo de sobreajuste al formato de la competicion y a la particion de validacion fija (306 problemas, semilla 42); no hay evaluacion en un test independiente de dominio abierto.
- Riesgo de alucinacion en el codigo generado: puede producir programas que no compilan, que hardcodean la respuesta o que usan redondeo incorrecto; el propio autor limpio 14 soluciones con `n // 100 * 100` en la ronda 2.
- El redondeo escolar (half up) no es el de Python por defecto; el pipeline del autor sustituye `round` por redondeo escolar, por lo que el codigo generado puede dar resultados distintos si se ejecuta con Python estandar.
- Licencia `gemma`: el uso comercial esta sujeto a los Gemma Terms of Use, que imponen restricciones y obligaciones de atribucion; revisar antes de desplegar en produccion.
- Idiomas: solo ucraniano; no se documenta comportamiento en castellano ni en otros idiomas.
- Sin datos de benchmarks estandar (MMLU, HumanEval, GSM8K) ni de latencia o throughput; la evaluacion se limita a la tarea de la competicion.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de validacion por terceros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bitmask/gemma-3-4b-it-ua-math5-lora
- Modelo base: https://huggingface.co/google/gemma-3-4b-it
- Codigo del proyecto (notebook `hw4.ipynb`): https://github.com/nnstrr/ai-hw4
