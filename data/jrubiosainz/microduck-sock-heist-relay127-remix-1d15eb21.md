# jrubiosainz/microduck-sock-heist-relay127-remix-1d15eb21

## Resumen

`sock-heist-relay127-remix` es una política de control para robots simulados (pipeline `robotics`, librería `microduck`) publicada por el usuario jrubiosainz como entrada para el evento "6 m Sock Heist" de Microduck Arena. El modelo no es un LLM ni un modelo multimodal: es una red neuronal pequeña que genera acciones de control para un robot cuadrúpedo dentro de un simulador (MuJoCo), exportada en formato ONNX.

La política se entrena con refuerzo (PPO) sobre una copia exacta del simulador de la Arena, partiendo de la red de dafrost22 en `rosscomp-sprint-get-your-own-policy` y afinando primero en velocidad y después en la tarea concreta de "sock heist" (carrera, parada en la luz roja, espera en el círculo y esprint final). El resultado es una red de dos capas ocultas de 256 neuronas que observa altura, velocidad y distancia, con tiempos por semilla entre 4,155 s y 4,600 s y una media de 4,271 s en las cinco salidas oficiales.

Es relevante como ejemplo de la infraestructura de "Arena" para políticas ligeras encadenadas por remix y fusión de modelos (merge), con trazabilidad de créditos y verificaciones deterministas (runner 5, ONNX Runtime 1.24.4). La model card deja claro que **solo funciona en simulación** y **no es un controlador para un robot real**.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal feed-forward de dos capas ocultas de 256 neuronas, entrenada con PPO; exportada a ONNX |
| Parametros totales | No disponible de forma explícita; la card indica "two hidden layers of 256" |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (política de control, no secuencia de texto) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (modelo de robótica, no de lenguaje) |
| Licencia | No disponible (la card señala que las fuentes no declaran licencia y no se relicencia nada) |
| Formato de pesos | ONNX (también se menciona un JSON de trazas de replay `x86-replay-receipt.json`) |

## Arquitectura y entrenamiento

La política es una red feed-forward mucho más pequeña que las redes de las que parte: **dos capas ocultas de 256 neuronas**. El espacio de observación incluye altura, velocidad y distancia, ampliando lo que veía la red de dafrost22. Se exporta como grafo ONNX y se ejecuta con **ONNX Runtime 1.24.4** sobre **MuJoCo 3.10.0** con **numpy 2.4.1** en el runner 5 de la Arena.

El entrenamiento se hizo con **PPO** dentro de una réplica exacta del simulador de la Arena, usando las **cinco salidas oficiales** (starts). El proceso es incremental: primero se aprende a caminar a partir de la red incluida en `dafrost22/microduck-rosscomp-sprint-get-your-own-policy` (que invita explícitamente a seguir entrenándola); después se afina en velocidad en la prueba plana de 2 m (Sprint); y finalmente se entrena la tarea completa de "sock heist": carrera hasta la luz roja, parada, espera en el círculo y esprint hasta la meta. Las semillas 3, 4 y 5 de la tabla de resultados provienen de esta política propia (registrada y luego acelerada con búsqueda), mientras que la semilla 1 viene del modelo anterior de jrubiosainz y la semilla 2 de la red de GinDuck.

La card menciona una idea de búsqueda por vecino más cercano en línea tipo tabla consultada, inspirada en `a1rb4Ck/microduck-heist`, que se usa para "hacer más rápida" la política ya entrenada. También especifica un SHA-256 de la política (`1d15eb211e89d52ea609ad900893dfa0fdced1d8f5d86b92c04894b01c5b1c24`) y remite a `NOTICE` para fijar las revisiones exactas de cada fuente y a `x86-replay-receipt.json` para el recibo de la medición repetida en Linux x86_64.

## Capacidades

- Control de locomoción en simulación para el robot cuadrúpedo de Microduck Arena.
- Ejecución de la tarea "6 m Sock Heist": carrera a luz roja, parada, espera en círculo y esprint final.
- Ejecución de un "Sprint" plano de 2 m (fase intermedia de entrenamiento).
- Observación de altura, velocidad y distancia (amplía la observación de la red de origen).
- Reproducción determinista de acciones en las cinco salidas oficiales mediante ONNX Runtime.
- Compatibilidad con el runner 5 de la Arena bajo ONNX Runtime 1.24.4, MuJoCo 3.10.0 y numpy 2.4.1.
- Búsqueda de mejora de trayectorias (vecino más cercano / siguiente fila más cercana, según `a1rb4Ck/microduck-heist`).
- No tiene tool calling, agentes, capacidades multilingües ni visión: no es un modelo de lenguaje.

## Casos de uso

- **Evaluación de políticas para la Arena de Microduck**: sirve como entrada reproducible en el evento "6 m Sock Heist" con tiempos por semilla y media de 4,271 s; es útil para comparar contra nuevas entradas usando el runner 5 y el mismo recibo JSON.
- **Punto de partida para nuevas políticas**: la propia card de dafrost22 invita a seguir entrenando su red; esta política hereda ese linaje y puede ser usada como inicialización para PPO en la misma tarea o en pruebas adyacentes.
- **Estudio de encadenamiento de remix y merge**: el modelo tiene cuatro referencias `base_model` (dos modelos simples y dos merges), lo que permite estudiar cómo se combinan pesos y resultados en flujos de integración continua de modelos ligeros.
- **Validación de pipelines ONNX en robótica simulada**: al exportarse a ONNX y verificarse con ONNX Runtime 1.24.4 sobre Linux x86_64, es un caso concreto para probar la compatibilidad de inferencia de redes de control en producción sim.
- **Análisis de determinismo y trazabilidad**: el recibo `x86-replay-receipt.json` y el SHA-256 documentado permiten auditar que dos ejecuciones en la misma plataforma producen exactamente los mismos tiempos y traza, útil como test de regresión.
- **Investigación en búsqueda de trayectorias**: la componente de mejora por vecino más cercano sirve para experimentar con aceleración de políticas ya entrenadas sin reentrenar desde cero.
- **Benchmarking interno de PPO en tareas de locomoción**: la media de 4,271 s y la desglose por semilla (4,135 / 4,600 / 4,155 / 4,205 / 4,260 s) ofrecen una referencia numérica para comparar hiperparámetros de PPO en el mismo entorno.

## Benchmarks y rendimiento

Los únicos resultados cuantitativos que aporta la model card son los tiempos de ejecución en las cinco salidas oficiales, medidos dos veces en Linux x86_64 con el runner 5:

| Semilla | Tiempo (s) | Origen |
|---|---:|---|
| 1 | 4,135 | `sock-heist-relay125-remix-4e239269` (entrada anterior de jrubiosainz, sin cambios) |
| 2 | 4,600 | `GinDuck/microduck-gin-sock-a01` (sin cambios) |
| 3 | 4,155 | Política propia entrenada con PPO y acelerada con búsqueda |
| 4 | 4,205 | Política propia entrenada con PPO y acelerada con búsqueda |
| 5 | 4,260 | Política propia entrenada con PPO y acelerada con búsqueda |
| **Media** | **4,271** | — |

No se han publicado resultados de benchmarks en la informacion disponible (MMLU, HumanEval, GSM8K u otros no aplican a este tipo de modelo).

## Requisitos de hardware

- **VRAM estimada**: no disponible en la información proporcionada. La red (dos capas ocultas de 256 neuronas) es muy pequeña, por lo que cabe previsiblemente en memoria de CPU y en cualquier GPU moderna, pero no hay datos oficiales.
- **GPU recomendadas**: no disponibles. Por el tamaño, una RTX 4090, A100 o H100 son sobredimensionadas para la red en sí; el cuello de botella real es el simulador MuJoCo.
- **Cabe en consumer GPU**: sí, por tamaño de red; el cómputo dominante es el simulador físico, no la red.
- **Opciones de despliegue**: **ONNX Runtime 1.24.4** (requisito documentado) integrado en el **runner 5** de Microduck Arena, con **MuJoCo 3.10.0** y **numpy 2.4.1** sobre **Linux x86_64**. No se documentan vLLM, llama.cpp, Ollama ni TGI porque el modelo no es de lenguaje.
- **Latencia y throughput**: no se publican valores de latencia; los tiempos por semilla (4,135 s–4,600 s) son tiempos de finalización de la tarea, no latencia por paso ni throughput.

## Comparativa con modelos similares

| Modelo | Tipo / tamano | Contexto | Rendimiento reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `jrubiosainz/microduck-sock-heist-relay127-remix-1d15eb21` (este) | Red FF de 2×256, PPO + búsqueda, ONNX | No aplica | Media 4,271 s en 5 salidas del 6 m Sock Heist | No disponible | Hugging Face (0 descargas, 0 likes) |
| `jrubiosainz/microduck-sock-heist-relay125-remix-4e239269` | Política anterior de la que se hereda (semilla 1 = 4,135 s) | No aplica | 4,135 s en semilla 1 | No disponible | Hugging Face |
| `GinDuck/microduck-gin-sock-a01` | Política de GinDuck (semilla 2 = 4,600 s) | No aplica | 4,600 s en semilla 2 | No disponible | Hugging Face |
| `dafrost22/microduck-rosscomp-sprint-get-your-own-policy` | Red base de dafrost22 (fuente del entrenamiento) | No aplica | No reportado aquí | No disponible | Hugging Face |

La comparativa es directa porque estas cuatro referencias forman el linaje de `base_model` y `merge` de este modelo. La card advierte que **no se usa ninguna carrera registrada de dafrost22** (su tarjeta prohíbe copiar, editar o empalmar sus registros), y que los modelos fuente **no declaran licencia**, por lo que no se relicencia nada aquí.

## Limitaciones y advertencias

- **Solo simulación**: la card indica explícitamente "Simulation only" y "Not a controller for a real robot". No debe usarse para controlar robots físicos.
- **No es un caminante general**: reproduce acciones registradas en las **cinco salidas oficiales**; no generaliza a otras condiciones iniciales o terrenos.
- **Dependencia de linaje**: su rendimiento depende de los pesos base de GinDuck, dafrost22 y la entrada anterior de jrubiosainz; cambios en estos modelos o sus revisiones pueden alterar el comportamiento. El archivo `NOTICE` fija las revisiones exactas.
- **Sin licencia declarada**: ni el modelo ni las fuentes declaran licencia. La card señala que no se relicencia nada y pide abrir discusión si algún autor se opone; no hay garantías de uso comercial.
- **Sesgos / alucinación**: no aplica el concepto de alucinación de LLM; el riesgo real es sobreajuste a las cinco salidas oficiales y degradación fuera de ese conjunto.
- **Idioma / contexto**: no aplica; el modelo no procesa texto.
- **Reproducibilidad de tiempos**: los tiempos se midieron dos veces en Linux x86_64 con runner 5 y ONNX Runtime 1.24.4; en otras plataformas, versiones de ONNX Runtime, MuJoCo o numpy los tiempos pueden variar.
- **Advertencia de créditos**: la card agradece a GinDuck y dafrost22 y advierte que no se pidió permiso previo a los autores de las fuentes; conviene revisar `CREDITS` y `NOTICE` antes de reutilizar.
- **Estado del repositorio**: 0 descargas y 0 likes en el momento de la ficha. Tamaño del repo: 0.0 GB (la tarjeta reportada no incluye pesos cuantificables de gran tamaño).

## Enlaces

- Hugging Face del modelo: https://huggingface.co/jrubiosainz/microduck-sock-heist-relay127-remix-1d15eb21
- Modelo base (merge anterior): https://huggingface.co/jrubiosainz/microduck-sock-heist-relay125-remix-4e239269
- Modelo base GinDuck: https://huggingface.co/GinDuck/microduck-gin-sock-a01
- Modelo base dafrost22: https://huggingface.co/dafrost22/microduck-rosscomp-sprint-get-your-own-policy
- Referencia de búsqueda por vecino más cercano: https://huggingface.co/a1rb4Ck/microduck-heist
- Recibo de replay (mencionado en la card, ruta relativa al repo): `x86-replay-receipt.json` — URL no disponible en la búsqueda.
- Archivo de créditos (mencionado en la card, ruta relativa): `CREDITS` — URL no disponible en la búsqueda.
- Archivo de avisos (mencionado en la card, ruta relativa): `NOTICE` — URL no disponible en la búsqueda.
