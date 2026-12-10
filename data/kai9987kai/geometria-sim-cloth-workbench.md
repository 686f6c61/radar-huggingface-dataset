# Kai9987kai/GEOMETRIA-SIM-Cloth-Workbench

## Resumen

GEOMETRIA SIM Cloth Workbench (FORGE v0.1.0) es un banco de trabajo experimental de simulacion de tela para Windows publicado por el usuario Kai9987kai. No es un modelo de lenguaje: se trata de un solver aprendido de muy pequeno tamano (una MLP de 65 parametros) que propone un escalado acotado por vertice dentro de un paso de integracion implicito, y que se combina con un solver convencional XPBD adaptativo que actua como opcion interactiva por defecto.

El artefacto resuelve un problema muy concreto: acelerar o estabilizar pasos de simulacion de tela mediante una propuesta aprendida que luego se valida con descenso determinista y comprobaciones de contacto barridas. Si la actualizacion aprendida no supera esas comprobaciones, el sistema recurre a una actualizacion convencional. El modelo se entreno con una perdida basada solo en energia sobre escenas de tela procedurales con semilla.

Es relevante ahora unicamente como pieza de investigacion reproducible: el repositorio incluye los pesos en float, INT8 e INT4 (260, 81 y 49 bytes respectivamente), un manifiesto con el layout binario y las escalas del cuantizador, y resultados de holdout con comparaciones frente a solvers convencionales. Los propios resultados reportan que las variantes cuantizadas no alcanzaron sus umbrales de calidad y que no se cumplio el objetivo de rendimiento nativo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MLP 6→8→1 con activacion ReLU (solver aprendido auxiliar) |
| Parametros totales | 65 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (no es un modelo de lenguaje) |
| Tipos de cuantizacion | float (260 bytes), INT8 (81 bytes), INT4 (49 bytes) |
| Idiomas soportados | no disponible (no aplica) |
| Licencia | no disponible |
| Formato de pesos | binario propietario (`step.float`, `step.int8`, `step.int4`) descrito en `models/manifest.json` |

## Arquitectura y entrenamiento

La red es una MLP compartida de 6 entradas, 8 unidades ocultas con ReLU y 1 salida, lo que suma 65 parametros. Su funcion es proponer un factor de escala acotado por vertice para un paso de solver implicito. La propuesta no se aplica de forma incondicional: un descenso determinista y comprobaciones de contacto barridas deciden si se acepta la actualizacion aprendida o si se intenta una actualizacion convencional. El solver XPBD adaptativo es el modo interactivo por defecto del banco de trabajo.

El entrenamiento uso una perdida basada unicamente en energia sobre escenas de tela procedurales con semilla. No se documentan en la informacion disponible el numero de tokens (no aplica), la composicion del dataset ni si hubo RLHF o DPO (tampoco aplica). Como innovacion tecnica destacable, el sistema combina un modelo aprendido minusculo con un solver fisico clasico y validacion determinista, lo que permite mantener garantias de contacto y estabilidad mientras se evalua la propuesta neuronal.

## Capacidades

- Simulacion de tela offline en Windows mediante un banco de trabajo local servido en `http://127.0.0.1:8840/`.
- Propuesta de escalado por vertice dentro de un paso de solver implicito, con aceptacion o rechazo determinista.
- Ejemplos incluidos de panel, bandera (flag), capa (cape) y reproduccion en Unity.
- Exportacion a Unity con validacion de ida y vuelta en Python (la reproduccion en el editor de Unity queda sin verificar).
- Soporte opcional de WebGPU y compilacion nativa segun las instrucciones del repositorio de GitHub.
- No soporta generacion de texto, codigo, matematicas, vision, tool calling ni razonamiento multi-paso: no es un modelo de lenguaje.

## Casos de uso

- Investigacion en solvers aprendidos para simulacion fisica: el modelo sirve como banco de pruebas reproducible para evaluar si una propuesta neuronal de 65 parametros mejora o no un solver XPBD adaptativo, con resultados de holdout incluidos.
- Prototipado de simulacion de tela en Windows: el banco de trabajo incluye ejemplos de panel, bandera y capa que permiten validar rapidamente el comportamiento del solver en escenas controladas.
- Comparacion de estrategias de cuantizacion en modelos minusculos: los artefactos float, INT8 e INT4 permiten estudiar el impacto de la cuantizacion en la calidad de rollout, dado que ambos formatos cuantizados fallaron sus umbrales.
- Integracion en pipelines de videojuegos con Unity: la exportacion validada en Python facilita incorporar el solver a un proyecto Unity, aunque la reproduccion en el editor queda pendiente de verificacion.
- Docencia y divulgacion sobre fisica de tejidos: la simplicidad del modelo y la disponibilidad del codigo fuente permiten explicar el ciclo propuesta-aprendida/validacion-convencional en un entorno local sin dependencias de red.
- Evaluacion de portabilidad y rendimiento: los resultados de holdout comparan el solver especializado en float frente a C99 portable en una Surface Pro, util para decidir que backend usar en hardware modesto.

## Benchmarks y rendimiento

Los resultados publicados en `evidence/RESULTS.md` y `evidence/benchmark.json` son cualitativos y de comparacion directa, no cifras de benchmarks estandar de IA. Se resumen a continuacion sin inventar valores numericos adicionales:

| Prueba | Resultado reportado |
|---|---|
| Paridad exacta float | Superada |
| Comparacion con solvers convencionales | Incluida en holdout |
| Fallos de modelo empaquetado | Reportados |
| Objetivo de rendimiento nativo | No alcanzado |
| p95 del solver float especializado frente a C99 portable (Surface Pro) | 7,0 % superior |
| Umbral de calidad de rollout en variantes cuantizadas | No alcanzado (ambas) |
| Ejecuciones de referencia de alto presupuesto | Varias detenidas antes de tiempo; calidad emparejada completa sin resolver |
| Validacion de ida y vuelta de exportacion a Unity en Python | Superada |
| Reproduccion en el editor de Unity | Sin verificar |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible, y no aplican a este artefacto.

## Requisitos de hardware

- VRAM estimada para inferencia: practicamente nula; los pesos ocupan entre 49 y 260 bytes y el cuello de botella es la simulacion de tela, no el modelo.
- GPU recomendadas: no se especifican; el banco de trabajo esta pensado para ejecucion en CPU y admite WebGPU opcional.
- Cabe en cualquier GPU de consumo e incluso en CPU sin GPU dedicada; los resultados de holdout se midieron en una Surface Pro.
- Opciones de despliegue: servidor Python local (`python -m forge.server`) con Python 3.12, compilacion nativa y backend WebGPU opcional segun el repositorio de GitHub.
- Latencia y throughput: no disponibles de forma agregada; el unico dato concreto es el p95 del solver float especializado, un 7,0 % superior al C99 portable en la Surface Pro medida.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GEOMETRIA SIM Cloth Workbench (FORGE v0.1.0) | 65 | no aplica | Paridad float; cuantizados por debajo de umbral; objetivo nativo no alcanzado | no disponible | Hugging Face y GitHub |
| Solvers XPBD convencionales (referencia interna del propio banco) | no aplica | no aplica | Usados como linea base en el holdout | variable | Implementacion incluida en el proyecto |
| C99 portable (referencia interna del propio banco) | no aplica | no aplica | p95 un 7,0 % inferior al float especializado en Surface Pro | no disponible | Incluido en el proyecto |

No se identifican en la informacion disponible otros modelos aprendidos de simulacion de tela comparables con parametros y contexto equiparables; se indica "no disponible" para esa comparacion externa.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, codigo ni respuestas; cualquier uso en ese sentido es inadecuado.
- Las dos variantes cuantizadas (INT8 e INT4) no alcanzaron sus umbrales de calidad de rollout, por lo que no son aptas para produccion sin validacion adicional.
- El objetivo de rendimiento nativo no se cumplio y el solver float especializado fue un 7,0 % mas lento en p95 que el C99 portable en la Surface Pro medida.
- Varias ejecuciones de referencia de alto presupuesto se detuvieron antes de tiempo, dejando la calidad emparejada completa sin resolver.
- La reproduccion en el editor de Unity no esta verificada; solo la validacion de ida y vuelta en Python esta confirmada.
- La licencia no esta disponible, lo que impide confirmar si el uso comercial esta permitido.
- El repositorio tiene 0 descargas y 0 likes, y un tamano de 0,0 GB; se trata de un artefacto experimental sin adopcion documentada.
- El modelo depende de comprobaciones deterministas y de contacto para aceptar sus propuestas; sin ese filtro, la actualizacion aprendida no debe aplicarse de forma aislada.

## Enlaces

- Hugging Face: https://huggingface.co/Kai9987kai/GEOMETRIA-SIM-Cloth-Workbench
- GitHub (fuente fijada): https://github.com/kai9987kai/GEOMETRIA-SIM-Cloth-Workbench/tree/45c48968b978ad971a603765e568aca412836c39
- Resultados de holdout: `evidence/RESULTS.md` (dentro del repositorio)
- Benchmark crudo: `evidence/benchmark.json` (dentro del repositorio)
- Manifiesto del modelo: `models/manifest.json` (dentro del repositorio)
- Checksums de release: `release-manifest.json` (dentro del repositorio)
- Archivo fuente: `forge-source-v0.1.0.zip` (dentro del repositorio)
