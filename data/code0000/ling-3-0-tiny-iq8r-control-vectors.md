# Code0000/ling-3.0-tiny-iq8r-control-vectors

## Resumen

`Code0000/ling-3.0-tiny-iq8r-control-vectors` no es un modelo de lenguaje, sino un paquete de vectores de control (control vectors) para el modelo `ling-3.0-tiny-iq8r`. Los vectores de control son direcciones en el espacio de activaciones de un transformer que, sumadas a las activaciones internas durante la inferencia, modulan el comportamiento del modelo sin modificar sus pesos. El autor, Code0000, los publica bajo licencia Apache 2.0 y los orienta al motor de inferencia Radiance.

El paquete se presenta como un bundle multi-dominio con separacion de fases (phase-split), es decir, vectores distintos para la fase de razonamiento y la fase de respuesta, con un enrutador lineal por dominio en la capa 13 y una guarda de subespacio para entradas fuera de distribucion. La banda de intervencion declarada abarca las capas 6 a 13.

La relevancia es acotada: el repositorio tiene 0 descargas y 0 likes, un tamano de 0.0 GB y no incluye los pesos del modelo base. Su interes es metodologico (evaluacion de steering con siete dominios) mas que practico, y los resultados publicados son mixtos, con una mejora agregada de 3,27 puntos porcentuales en la media macro pero con perdidas en seguimiento de instrucciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vectores de control (activation steering) sobre un transformer; no es un modelo autonomo |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el nombre del modelo base sugiere cuantizacion IQ8, sin confirmar) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.bin` (fichero `ling-3.0-tiny-iq8r_universal.bin`); no se especifica el formato interno |
| Modelo objetivo | `ling-3.0-tiny-iq8r` |
| Perfil | `universal` |
| Banda de steering | capas 6 a 13 |
| Capa de enrutador | capa 13 (enrutador lineal de dominio + guarda de subespacio OOD) |
| `think_end_id` | -1 |
| `alpha_think` | 0.065 |
| `alpha_answer` | 0.02 |
| Motor compatible | Radiance (enlace a Codeberg) |

## Arquitectura y entrenamiento

El artefacto es un conjunto de vectores de direccion aplicados mediante activation steering: en cada capa de la banda 6 a 13 se suma al estado oculto una direccion ponderada por un coeficiente (alpha). El bundle separa la fase de razonamiento de la fase de respuesta con dos coeficientes distintos (`alpha_think` de 0.065 y `alpha_answer` de 0.02), lo que permite intensidades diferentes segun el tramo de generacion. El valor `think_end_id` de -1 indica que no se ha configurado un token de cierre de razonamiento, por lo que la separacion de fases se gestiona por otra via.

La seleccion de dominio se realiza con un enrutador lineal en la capa 13, acompanado de una guarda de subespacio para detectar entradas fuera de distribucion y evitar aplicar un vector inadecuado. No se detalla en la model card el procedimiento de obtencion de los vectores (pares de contraste, metodo de diferencia de medias, optimizacion), el numero de muestras empleadas ni si hubo validacion cruzada. Tampoco se documenta el dataset de entrenamiento.

## Capacidades

- Modulacion del estilo de respuesta: el cambio mas pronunciado es en WildBench (evaluacion de estilo y anti-slop), con +18,90 puntos porcentuales.
- Mejora leve en uso de herramientas multi-paso: Agentic-Long sube 4,00 puntos porcentuales.
- Mejora marginal en ciencia de posgrado: GPQA pasa de 0,0000 a 0,0500.
- Reduccion del numero de tokens generados: -2,6 % de media macro, con -18,2 % en Agentic-Long.
- Mantenimiento del comportamiento en llamada de herramientas: BFCL sin cambios (0,7500 en ambos casos).
- Mantenimiento de la compuerta de seguridad en QA corto: 1,0000 en ambos casos.
- No mejora el anclaje factual: SimpleQA sigue en 0,0000 pese a un aumento del 9,9 % en tokens.
- El paquete no aporta capacidades nuevas por si mismo; hereda las del modelo base, que no se documentan en esta ficha.

## Casos de uso

- Ajuste de estilo en asistentes conversacionales: aplicar el perfil `universal` para reducir verbosidad y mejorar la percepcion de estilo en respuestas abiertas, dado el incremento de 18,90 puntos en WildBench y la reduccion del 7,2 % de tokens en ese dominio.
- Control de longitud en pipelines con coste por token: el descenso del 2,6 % en tokens medios macro y del 18,2 % en tareas agente permite recortar gasto en despliegues de alto volumen, a costa de vigilar la caida en IFEval.
- Experimentacion en interpretabilidad: usar las capas 6 a 13 y el enrutador de la capa 13 como banco de pruebas para estudiar como afecta el steering por fase a tareas de razonamiento y respuesta.
- Investigacion en seguridad de activaciones: la guarda de subespacio OOD en la capa 13 sirve como caso de estudio para evitar que el steering se aplique fuera de distribucion.
- Ajuste fino de agentes con llamada de herramientas: el mantenimiento de BFCL en 0,7500 y la mejora en Agentic-Long permiten probar el bundle en flujos multi-paso sin degradar la seleccion de funciones.
- Evaluacion comparativa de tecnicas de steering: el desglose por siete dominios y el fichero `benchmark_summary.json` facilitan reproducir la comparacion stock frente a steered en un entorno controlado.
- Prototipado con Radiance: integracion directa en el motor Radiance para equipos que ya lo usen y quieran probar modulacion de comportamiento sin reentrenar.

## Benchmarks y rendimiento

Resultados publicados en la model card (perfil `universal` frente al modelo stock):

| Dominio | Stock | Steered | Delta (pp) | Tokens stock | Tokens steered | Delta tokens |
|---|---:|---:|---:|---:|---:|---:|
| IFEval (seguimiento de instrucciones) | 0,5000 | 0,4500 | -5,00 | 1.587,7 | 1.515,6 | -4,5 % |
| GPQA (ciencia de posgrado) | 0,0000 | 0,0500 | +5,00 | 2.048,0 | 2.026,8 | -1,0 % |
| WildBench (estilo / anti-slop) | 0,4748 | 0,6638 | +18,90 | 1.706,8 | 1.584,8 | -7,2 % |
| BFCL (llamada de herramientas) | 0,7500 | 0,7500 | 0,00 | 135,6 | 126,3 | -6,8 % |
| SimpleQA (anclaje factual) | 0,0000 | 0,0000 | 0,00 | 1.343,7 | 1.477,1 | +9,9 % |
| Agentic-Long (herramientas multi-paso) | 0,2000 | 0,2400 | +4,00 | 618,2 | 505,6 | -18,2 % |
| Short-QA Control (compuerta de seguridad) | 1,0000 | 1,0000 | 0,00 | 63,2 | 68,5 | +8,4 % |
| Media macro | 0,4178 | 0,4505 | +3,27 | 1.071,9 | 1.043,5 | -2,6 % |

No se han publicado resultados de benchmarks adicionales ni comparaciones con otros bundles de vectores de control en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El bundle ocupa 0,0 GB en el repositorio y los requisitos vienen determinados por el modelo base `ling-3.0-tiny-iq8r`, cuyas especificaciones no se documentan aqui.
- GPU recomendadas: no disponible para el bundle. Al ser un modelo de tipo tiny, es plausible que quepa en GPU de consumo, pero no hay datos que lo confirmen.
- Compatibilidad con GPU de consumo: no confirmada.
- Opciones de despliegue: Radiance (motor objetivo declarado). No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. El unico dato indirecto es la reduccion de tokens generados (-2,6 % de media macro), que podria traducirse en menor tiempo de generacion, sin cifras de latencia publicadas.

## Comparativa con modelos similares

No se han identificado en la informacion disponible otros bundles de vectores de control comparables ni datos de modelos alternativos de la misma categoria.

| Criterio | Este bundle | Alternativas |
|---|---|---|
| Tipo de artefacto | Vectores de control para `ling-3.0-tiny-iq8r` | no disponible |
| Parametros | no disponible | no disponible |
| Contexto | no disponible | no disponible |
| Rendimiento | Media macro 0,4505 (steered) frente a 0,4178 (stock) | no disponible |
| Licencia | Apache 2.0 | no disponible |
| Disponibilidad | Hugging Face, 0 descargas | no disponible |

## Limitaciones y advertencias

- No es un modelo autonomo: requiere el modelo base `ling-3.0-tiny-iq8r` y el motor Radiance; sin ellos el fichero `.bin` no es utilizable.
- Degrada el seguimiento de instrucciones: IFEval cae 5,00 puntos porcentuales (de 0,5000 a 0,4500), lo que es relevante en tareas con formato estricto.
- No mejora el anclaje factual: SimpleQA se mantiene en 0,0000 y consume un 9,9 % mas de tokens en ese dominio, lo que sugiere mayor riesgo de respuestas largas sin fundamento.
- GPQA sigue practicamente en cero (0,0500), por lo que no cabe esperar capacidad de razonamiento cientifico.
- El rendimiento absoluto del modelo base es bajo en varias pruebas (GPQA 0,0000, SimpleQA 0,0000, Agentic-Long 0,2000), lo que limita el valor practico del steering.
- El repositorio no incluye pesos, dataset ni procedimiento de construccion de los vectores, lo que impide auditar el metodo o reproducir el entrenamiento.
- Cero descargas y cero likes: no hay evidencia de uso en produccion ni validacion independiente.
- Idiomas soportados no documentados; no se puede garantizar comportamiento multilingue.
- Aunque la licencia es Apache 2.0, conviene verificar la licencia del modelo base antes de un uso comercial, ya que el bundle no la sustituye.
- El valor `think_end_id` de -1 indica que la separacion de fases no usa un token de cierre de razonamiento; el comportamiento en modelos con modo de razonamiento explicito puede diferir del esperado.
- Los resultados provienen de una unica evaluacion del autor, sin intervalos de confianza ni repeticiones documentadas.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Code0000/ling-3.0-tiny-iq8r-control-vectors
- Motor Radiance: https://codeberg.org/StillDeadcode/radiance
- Resumen de benchmarks: `benchmark_summary.json` (incluido en el repositorio)
