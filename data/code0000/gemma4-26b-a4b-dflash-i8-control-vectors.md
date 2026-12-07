# Code0000/gemma4-26b-a4b-dflash-i8-control-vectors

## Resumen

El repositorio `Code0000/gemma4-26b-a4b-dflash-i8-control-vectors` no contiene un modelo de lenguaje, sino un paquete de vectores de control (control vectors) para el modelo `gemma4-26b-a4b-dflash-i8`. Los vectores de control son direcciones en el espacio de activaciones internas que, sumadas a la activacion de ciertas capas durante la inferencia, modifican el comportamiento del modelo sin reentrenarlo. Este bundle concreto aplica activation steering sobre las capas 7 a 12 del modelo objetivo, con un router lineal en la capa 16 que decide que subespacio de control aplicar segun el dominio de la consulta.

El autor (Code0000) lo publica como material complementario para Radiance, una herramienta de inferencia con soporte de steering alojada en Codeberg. La propuesta es un control multi-dominio con separacion de fase (fase de razonamiento frente a fase de respuesta), de ahi los parametros `alpha_think` y `alpha_answer` y el `think_end_id`. El objetivo declarado es mejorar la adherencia a instrucciones, el uso de herramientas en entornos agénticos y el anclaje factual, reduciendo ademas la longitud de las respuestas.

La relevancia practica es limitada pero concreta: quien ya ejecute `gemma4-26b-a4b-dflash-i8` bajo Radiance puede cargar estos vectores para modular el comportamiento sin tocar los pesos. El repositorio pesa 0,0 GB en el momento de la consulta, lo que sugiere que los artefactos binarios (el `.bin` referenciado en la model card) no estan subidos o no son accesibles publicamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No es un modelo: bundle de vectores de control (activation steering) para `gemma4-26b-a4b-dflash-i8` |
| Parametros totales | No disponible (depende del modelo objetivo) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el sufijo `i8` del modelo objetivo sugiere pesos de 8 bits, sin confirmar) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.bin` propietario de Radiance (`gemma4-26b-a4b-dflash-i8_dev.bin`), no safetensors ni GGUF |
| Capas de steering | 7 a 12 |
| Capa de router | 16 (router lineal de dominio + guardia de subespacio OOD) |
| Perfil | `dev` |
| `think_end_id` | -1 |
| `alpha_think` | 0,02 |
| `alpha_answer` | 0,014 |

## Arquitectura y entrenamiento

El artefacto es un conjunto de vectores de direccion calculados sobre las activaciones del modelo objetivo. El mecanismo es activation steering: durante el forward pass se suma `alpha * v` a la activacion de las capas 7 a 12, donde `v` es el vector de control del dominio seleccionado. La separacion de fase aplica un coeficiente distinto mientras el modelo esta en fase de razonamiento (`alpha_think = 0,02`) y en fase de respuesta (`alpha_answer = 0,014`); el parametro `think_end_id = -1` indica que no se ha configurado un token de fin de razonamiento explicito, por lo que la conmutacion de fase depende de otro criterio.

El router de la capa 16 es un clasificador lineal que asigna la consulta a un dominio y activa el subespacio de control correspondiente, con una guardia para entradas fuera de distribucion (OOD) que evita aplicar steering cuando la consulta no encaja en ningun dominio conocido. La model card no documenta el procedimiento de extraccion de los vectores (contraste de activaciones, diferencia de medias, optimizacion directa), el dataset usado para calcularlos, ni el numero de dominios cubiertos. Tampoco se especifica si hubo validacion cruzada ni como se eligieron las capas 7 a 12 y la capa 16.

## Capacidades

- Modificacion del comportamiento del modelo objetivo sin reentrenamiento: los vectores se aplican en inferencia y son reversibles.
- Steering multi-dominio con enrutado por consulta: el router de la capa 16 selecciona el subespacio de control segun el dominio detectado.
- Separacion de fase razonamiento/respuesta con coeficientes independientes (`alpha_think`, `alpha_answer`).
- Guardia OOD: desactiva el steering cuando la consulta cae fuera de los dominios cubiertos.
- Reduccion de longitud de salida: la evaluacion reporta un descenso del 2,2 % en tokens de media y del 12,0 % en BFCL.
- Mejora reportada en anclaje factual (SimpleQA) y en uso multi-paso de herramientas (Agentic-Long).
- No anade capacidades nuevas al modelo base: no aporta vision, audio ni tool calling que el modelo objetivo no tenga ya.

## Casos de uso

- Despliegue de `gemma4-26b-a4b-dflash-i8` bajo Radiance con ajuste de estilo: cargar el perfil `dev` para reducir la verbosidad de las respuestas sin reentrenar, aprovechando la caida del 2,2 % en tokens de salida medida en la evaluacion.
- Pipelines agénticos con llamadas a herramientas: el bundle reporta una mejora de 8 puntos porcentuales en Agentic-Long (de 0,08 a 0,16) y un recorte del 12 % en tokens en BFCL, lo que resulta util en bucles de tool use donde el coste por paso importa.
- Asistentes de respuesta factual corta: el incremento en SimpleQA (de 0,05 a 0,10) sugiere un mejor anclaje en preguntas de hechos, adecuado para sistemas de consulta con verificacion posterior.
- Control de fase en modelos con razonamiento extendido: los coeficientes separados permiten modular por separado el comportamiento durante el razonamiento y durante la respuesta final, util para ajustar la profundidad de analisis sin alargar la salida.
- Experimentacion en interpretabilidad: investigadores que estudien activation steering pueden usar el bundle como referencia de un esquema con router por capa y guardia OOD, comparando contra intervenciones manuales.
- Filtrado por dominio en produccion: la guardia OOD permite dejar el modelo sin steering cuando la consulta no pertenece a los dominios cubiertos, reduciendo el riesgo de degradacion en entradas atipicas.

## Benchmarks y rendimiento

Resultados reportados por el autor (perfil `dev` frente al modelo sin modificar). El propio autor no documenta la metodologia de evaluacion ni el tamano de las muestras.

| Dominio | Stock | Steered | Delta | Tokens stock | Tokens steered | Delta tokens |
|---|---:|---:|---:|---:|---:|---:|
| IFEval (seguimiento de instrucciones) | 0,4750 | 0,4750 | +0,00 pp | 1.690,8 | 1.688,5 | -0,1 % |
| GPQA (ciencia de posgrado) | 0,0000 | 0,0000 | +0,00 pp | 2.048,0 | 2.048,0 | +0,0 % |
| WildBench (anti-slop / estilo) | 0,8841 | 0,8750 | -0,91 pp | 1.949,5 | 1.926,8 | -1,2 % |
| BFCL (tool calling) | 0,8500 | 0,8500 | +0,00 pp | 328,9 | 289,4 | -12,0 % |
| SimpleQA (anclaje factual) | 0,0500 | 0,1000 | +5,00 pp | 915,4 | 887,9 | -3,0 % |
| Agentic-Long (tool use multi-paso) | 0,0800 | 0,1600 | +8,00 pp | 846,1 | 766,5 | -9,4 % |
| Short-QA control (puerta de seguridad) | 1,0000 | 1,0000 | +0,00 pp | 90,8 | 90,5 | -0,2 % |
| Media macro | 0,4770 | 0,4943 | +1,73 pp | 1.124,2 | 1.099,7 | -2,2 % |

Advertencias sobre estos datos: GPQA da 0,0000 en ambas condiciones, lo que apunta a un problema de evaluacion o a un modelo base sin capacidad en esa tarea; Agentic-Long parte de 0,08, un valor muy bajo que sugiere una muestra pequena o una tarea mal calibrada. La mejora de SimpleQA (0,05 a 0,10) equivale a un caso adicional en una muestra de veinte preguntas. No se han publicado resultados de benchmarks independientes.

## Requisitos de hardware

- VRAM: depende enteramente del modelo objetivo `gemma4-26b-a4b-dflash-i8`; el bundle de vectores anade un consumo despreciable (unos pocos MB para los vectores y el router lineal).
- GPU recomendadas: las mismas que exija el modelo base; no hay datos publicados sobre requisitos del modelo objetivo en la informacion disponible.
- GPU de consumo: no disponible; el sufijo `26b` del nombre sugiere 26 000 millones de parametros, lo que en 8 bits rondaria los 26 GB y no cabria en GPUs de consumo de 24 GB sin offload o cuantizacion adicional.
- Despliegue: exclusivamente mediante Radiance, la herramienta para la que se publican los vectores. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; el steering anade una suma vectorial por capa intervenida (6 capas) y una clasificacion lineal, con impacto esperado minimo, pero sin mediciones publicadas.

## Comparativa con modelos similares

No disponible. No se han identificado en la informacion proporcionada otros bundles de control vectors publicos para el mismo modelo objetivo ni alternativas equivalentes con router por capa y separacion de fase. Como referencia conceptual, existen tecnicas de activation steering (CAA, ITI, repeng) que operan sobre un unico vector global sin enrutado por dominio, pero no se dispone de datos comparativos de rendimiento frente a este bundle.

## Limitaciones y advertencias

- El repositorio pesa 0,0 GB: el fichero `gemma4-26b-a4b-dflash-i8_dev.bin` referenciado en la model card no aparece en el tamano del repo, por lo que puede no estar disponible para descarga.
- Dependencia total de Radiance: los vectores no son portables a otros motores de inferencia sin conversion, y el formato `.bin` no esta documentado.
- Los resultados de benchmark los aporta unicamente el autor, sin metodologia publica, sin tamanos de muestra y con valores anomales (GPQA a cero en ambas condiciones).
- La mejora en WildBench es negativa (-0,91 pp): el steering degrada ligeramente el estilo medido por ese benchmark.
- IFEval y BFCL no mejoran en precision; el beneficio en BFCL es solo de eficiencia (menos tokens), no de acierto.
- `think_end_id = -1` indica que la separacion de fase no tiene un token de conmutacion configurado; el comportamiento real de la conmutacion no esta documentado.
- No se documentan sesgos, composicion del dataset de extraccion ni dominios cubiertos por el router, lo que impide auditar que entradas activan el steering.
- Licencia Apache 2.0 permite uso comercial del bundle, pero el modelo objetivo puede tener su propia licencia (no verificada en esta ficha).
- Al ser un artefacto de fecha 2026-12-07 con cero descargas y cero likes, no hay evidencia de uso en produccion ni validacion por terceros.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Code0000/gemma4-26b-a4b-dflash-i8-control-vectors
- Radiance (herramienta de inferencia objetivo): https://codeberg.org/StillDeadcode/radiance
- `benchmark_summary.json`: referenciado en la model card dentro del propio repositorio, no accesible por separado en la informacion disponible.
