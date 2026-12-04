# lcbob/looped-lens-lcb0b

## Resumen

`lcbob/looped-lens-lcb0b` no es un modelo de lenguaje, sino un conjunto de pesos auxiliares de interpretabilidad: mapas de lente ("lens maps") entrenados sobre el modelo `thinkingmachines/Inkling-2-Mini` para la entrada del equipo lcb0b en el Looped Lens Challenge organizado por NDIF. Cada fichero contiene tensores que transforman el estado oculto en una visita concreta a una capa, de modo que las capas restantes del modelo generan una lectura ("readout") interpretable en la misma posición de token.

El artefacto es relevante para investigadores que trabajan en interpretabilidad mecanicista de modelos con capas recurrentes o reutilizadas ("looped"), porque permite sondear qué nombres puede producir el modelo si se le guía en una visita intermedia. Los ficheros varían en rango (rank 32 o 128) y en las visitas de capa cubiertas (de 5 a 8 visitas sobre un total de 48, numeradas de 0 a 47).

El repositorio tiene un tamaño de 0.0 GB, sin descargas ni likes, y se publicó el 1 de diciembre de 2026 con una última actualización el 3 de diciembre de 2026. La licencia es MIT. No se trata de pesos para inferencia generativa: el modelo subyacente está congelado y estos tensores solo sirven como instrumento de análisis.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mapas de lente lineales de bajo rango sobre estados ocultos de `thinkingmachines/Inkling-2-Mini` (modelo base con capas visitadas de forma recurrente) |
| Parametros totales | No disponible (depende del rango y del numero de visitas; los tensores son `X` [visitas, 2304, rank], `Y` [visitas, rank, 2304] y `z` [visitas, 2304]) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible; los pesos se publican en float16 |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (`rs18.safetensors`, `rs10.safetensors`, `rs6.safetensors`, `rs2.safetensors`, `rs1.safetensors`, `pilot.safetensors`) |

## Arquitectura y entrenamiento

Cada mapa opera sobre el estado `h` que entra en una visita de capa en la posición de lectura (el último signo de interrogación del prompt o, en su defecto, el último token). La transformación es `x = h / rms(h)` y `h' = rms(h) * (x + (x @ X[k]) @ Y[k] + z[k])`, donde `k` indexa la visita. El estado modificado `h'` sustituye a `h` en esa posición y las capas restantes del modelo, junto con su norm final y su unembedding, producen la lectura. Todas las lecturas de un prompt se toman en la misma posición de token y no se construyen, filtran ni reordenan a partir del texto ni de los ids de token del prompt.

Los ficheros difieren en cobertura y rango. `rs18.safetensors` cubre las visitas 34, 36, 38, 39 y 40 con rango 128 y lo usa la entrada del 3 de diciembre de 2026. `rs10.safetensors` cubre las mismas visitas con rango 32 y lo usan las entradas del 2 de diciembre. `rs6.safetensors` cubre ocho visitas (28, 34, 36, 37, 38, 39, 40 y 42) con rango 32 y lo usa la entrada de la tarde del 1 de diciembre. `rs2.safetensors` cubre cinco visitas con rango 32 y lo usan las primeras entradas del 1 de diciembre. `rs1.safetensors` y `pilot.safetensors` son ficheros anteriores conservados por registro.

El modelo base permanece congelado y cada mapa se entrenó por retropropagación a través de las capas restantes del modelo. La model card no describe los datos ni el procedimiento de entrenamiento: hasta el 3 de diciembre de 2026 incluía una descripción más extensa a la que el código de las entradas hace referencia, y el equipo conserva esa descripción y un registro completo de los entrenamientos, que facilitará a los organizadores del reto si se solicitan. Hay una diferencia relevante en las entradas anteriores al 2 de diciembre: las que usan `rs2.safetensors` escribían `h'` en el tensor de entrada de la capa in situ, lo que en la visita 36 (capa 12, que inicia un bloque y cuya entrada el modelo conserva para capas posteriores) alteraba también la copia conservada y hacía que sus lecturas difirieran de lo que el mapa fue entrenado para producir. La entrada que usa `rs6.safetensors` informa además del logit lens simple (norm final y unembedding del propio modelo, sin pesos entrenados) en las visitas 43 y 45, en la misma posición de token.

## Capacidades

- Lectura interpretativa de estados intermedios: dado un prompt, produce una distribución de tokens en la posición de lectura para cada visita de capa cubierta por el fichero.
- Intervención dirigida sobre un estado oculto: aplica una modificación de bajo rango entrenada por retropropagación, no una simple proyección al vocabulario.
- Cobertura configurable por fichero: entre 5 y 8 visitas de capa sobre las 48 del modelo base, con rangos de 32 o 128.
- Compatibilidad con el logit lens simple en la entrada de `rs6.safetensors` (visitas 43 y 45).
- Reproducibilidad por versión: cada entrada del reto queda atada a un fichero concreto que no se modifica una vez usado.
- No soporta generación de texto, tool calling, razonamiento multi-step, visión, audio ni capacidades multilingües por sí mismo: su función es analítica y depende por completo del modelo base.

## Casos de uso

- Investigación en interpretabilidad mecanicista: aplicar los mapas sobre `Inkling-2-Mini` para observar qué tokens puede llegar a nombrar el modelo si se le guía en una visita intermedia, comparando lecturas entre visitas 34, 36, 38, 39 y 40.
- Análisis de modelos con capas recurrentes o reutilizadas: el esquema de visitas numeradas de 0 a 47 permite estudiar cómo evoluciona la representación a lo largo de las reutilizaciones de capa, un caso poco cubierto por las herramientas de lens estándar.
- Reproducción de resultados del Looped Lens Challenge: cargar el fichero exacto asociado a una entrada (por ejemplo, `rs18.safetensors` para la del 3 de diciembre de 2026) y verificar sus lecturas sobre los mismos prompts.
- Estudios de sensibilidad al rango: comparar `rs10.safetensors` (rango 32) con `rs18.safetensors` (rango 128) sobre las mismas visitas para medir cuánta información aporta la capacidad adicional del mapa.
- Diagnóstico de artefactos de intervención: usar la diferencia documentada entre `rs2.safetensors` y los ficheros posteriores en la visita 36 para estudiar cómo una escritura in situ en la entrada de una capa que inicia bloque contamina las lecturas posteriores.
- Docencia y divulgación: ilustrar con un caso real la distinción entre "el estado contiene un concepto" y "las capas restantes pueden ser guiadas para nombrarlo", que la propia model card subraya explícitamente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. Los ficheros son pequeños (el repositorio ocupa 0.0 GB), pero su uso requiere cargar el modelo base `thinkingmachines/Inkling-2-Mini`, cuyos requisitos no se detallan en la información proporcionada.
- GPU recomendadas: no disponibles. El cálculo de las lecturas exige ejecutar las capas restantes del modelo base desde cada visita, por lo que el coste depende de dicho modelo.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: el código de la entrada obtiene un fichero en NDIF al inicio de cada petición, lo que sugiere ejecución remota a través de esa infraestructura; no se documentan opciones locales como vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `lcbob/looped-lens-lcb0b` | Mapas de lente de bajo rango sobre Inkling-2-Mini | No disponible (tensores [visitas, 2304, rank]) | No disponible | MIT | Hugging Face, 0 descargas |
| Logit lens simple | Proyeccion directa con norm final y unembedding del modelo | Ninguno (sin pesos entrenados) | No aplica | Depende del modelo base | Implementado en la entrada de `rs6.safetensors` |
| Otras entradas del Looped Lens Challenge | Mapas de lente entrenados por otros equipos | No disponible | No disponible | No disponible | No disponible en la informacion proporcionada |

## Limitaciones y advertencias

- Una lectura no demuestra que el estado en esa visita contenga el token leído: las capas restantes siguen leyendo las demás posiciones del prompt, de modo que la lectura refleja lo que el modelo puede ser llevado a nombrar, no lo que el estado alberga.
- Los datos y el procedimiento de entrenamiento no están descritos en la model card; la descripción extensa se retiró el 3 de diciembre de 2026 y solo se facilitará a los organizadores del reto si la solicitan.
- El fichero `rs2.safetensors` produce lecturas distorsionadas en la visita 36 por la escritura in situ en el tensor de entrada; no debe usarse para comparaciones finas en esa visita.
- La cobertura es parcial: como máximo 8 de las 48 visitas de capa, según el fichero.
- El artefacto no es utilizable como modelo generativo autónomo y depende de la disponibilidad del modelo base y, en la práctica, de la infraestructura NDIF.
- No hay información sobre sesgos, riesgo de alucinación, idiomas soportados ni comportamiento en producción del modelo base.
- La licencia MIT cubre estos pesos auxiliares, pero el uso comercial queda condicionado por la licencia del modelo subyacente `thinkingmachines/Inkling-2-Mini`, que no se detalla en la información disponible.
- El repositorio no registra descargas ni likes, por lo que no hay evidencia de validación externa de los resultados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/lcbob/looped-lens-lcb0b
- Looped Lens Challenge (NDIF): https://ndif.us/looped-lens-challenge/
- Modelo base: `thinkingmachines/Inkling-2-Mini` (referenciado en la model card; no se proporciona URL directa)
