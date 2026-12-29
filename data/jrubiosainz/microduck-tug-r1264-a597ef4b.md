# jrubiosainz/microduck-tug-r1264-a597ef4b

## Resumen

microduck-tug-r1264-a597ef4b es una política de control para robótica simulada, publicada por el usuario jrubiosainz en Hugging Face y diseñada específicamente como entrada para la competición Tug of War de la Microduck Arena (Pollen Robotics). Se trata de un modelo de tipo "remix" construido a partir de la fusión y el ajuste de hasta veinte políticas base procedentes de distintos autores de la comunidad, orientado a maximizar la distancia de arrastre (en centímetros) del microduck en un entorno MuJoCo.

El modelo resuelve un problema muy acotado: la generación de una secuencia de acciones de control que, simulada con el motor físico MuJoCo y la lógica de la Arena, alcance la mayor distancia posible en cada uno de los cinco "rating bouts" definidos por las semillas oficiales. No se trata de un modelo de lenguaje, sino de una política de robótica exportada en formato ONNX que consume observaciones del simulador y produce acciones, con una biblioteca propia llamada `microduck`.

Su relevancia radica en la metodología: el autor parte del mejor resultado publicado para cada semilla y aplica una búsqueda local sobre las acciones finales de cada combate, manteniendo las dos réplicas deterministas verificadas en dos procesos Linux distintos (numpy 2.4.1, MuJoCo 3.10.0, ONNX Runtime 1.24.4). El resultado es una media de 169,726887 cm entre las cinco semillas, con mejoras marginales pero verificables frente a las políticas de origen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política de control para robótica simulada, exportada en ONNX; arquitectura interna no detallada en la información disponible |
| Parametros totales | No disponible (el repositorio ocupa 0.0 GB en la interfaz de Hugging Face) |
| Parametros activos | No disponible |
| Longitud de contexto | No aplica (política de control, no modelo de secuencia de texto) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (no es un modelo lingüístico) |
| Licencia | No disponible; el trabajo de alexhegit incluido es Apache-2.0, el resto de fuentes no declara licencia |
| Formato de pesos | ONNX |
| Pipeline | robotics |
| Libreria | microduck |
| SHA-256 de la politica | a597ef4ba524903e23abb425580bc1e2fcf395ec922ae8ebb759d097144595ea |

## Arquitectura y entrenamiento

La model card no documenta la arquitectura neuronial concreta (número de capas, dimensiones, mecanismo de atención o tipo de red). Lo que sí se detalla es el procedimiento de construcción: la política se obtiene como remix de veinte modelos base, entre ellos `alinalabaz/microduck-tug-rating-v123`, `alinalabaz/microduck-tug-rating-v176`, `jrubiosainz/microduck-tug-r806-21fea38e`, `alinalabaz/microduck-tug-rating-v157` y `alinalabaz/microduck-tug-rating-v187`, que a su vez derivan de cadenas de fusiones previas (por ejemplo, `microduck-tug-cup8-a66-g66-centre` procede del ajuste de `rumezhak/microduck-tug-cup7-tug14-search-own`, construido sobre `DenRakEiw/microduck-songkran-duck-tug14`).

El entrenamiento combina modelos preexistentes con una búsqueda local sobre las acciones finales de cada "bout". El procedimiento es explícito: se parte del mejor resultado publicado para cada semilla, se modifican algunas acciones cerca del final del combate, se reproducen con el propio código de la Arena y se conserva el cambio solo si la puntuación en centímetros aumenta. Las primeras 26 acciones de cada combate permanecen intactas. Los incrementos conseguidos frente a la fuente son pequeños: +0,000197 cm en la semilla 1 y +0,027317 cm en la semilla 4; en las semillas 2, 3 y 5 el resultado no cambia respecto a la fuente.

## Capacidades

- Generación de acciones de control para el microduck en el simulador MuJoCo dentro de la Tug of War de la Microduck Arena.
- Ejecución determinista: los mismos pesos producen las mismas acciones ante las mismas observaciones.
- Reproducción verificada en dos procesos Linux x86_64 independientes con idénticos resultados y trazas.
- Política de inferencia mediante ONNX Runtime.
- No es un modelo de texto: no genera lenguaje, ni código, ni razonamiento simbólico.
- No soporta tool calling, function calling, agentes ni razonamiento multiturno.
- No tiene capacidades multilingües, de visión ni de audio.

## Casos de uso

- Competición en la Microduck Arena: la política se registra como entrada en la categoría Tug of War y compite en los cinco bouts de rating definidos por las semillas oficiales. Es su uso principal y único documentado.
- Investigación sobre búsqueda local en políticas de robótica: sirve como caso de estudio de una metodología de mejora post-hoc (modificar acciones finales y validar con el simulador oficial).
- Reproducción y auditoría de resultados: el SHA-256 y el recibo `x86-replay-receipt.json` permiten verificar en dos máquinas independientes la reproducibilidad exacta de cada puntuación.
- Entrenamiento de políticas por fusión de modelos: el historial de `base_model` documenta una cadena de veinte políticas que ilustra cómo combinar checkpoints de distintos autores.
- Evaluación comparativa de controladores en simulación: su puntuación media (169,726887 cm) puede emplearse como referencia frente a nuevas políticas de tug.
- Docencia y divulgación sobre simulación robótica: el modelo y su model card muestran el ciclo completo de evaluación (observación, acción, replay, validación) en MuJoCo.

## Benchmarks y rendimiento

Los únicos resultados disponibles son las distancias en centímetros de los cinco bouts de rating, frente a la fuente de la que parte cada uno:

| Semilla | Resultado (cm) | Fuente | Mejora de la búsqueda propia |
|---|---|---|---|
| 1 | 169,71931 | alinalabaz `tug-rating-v123` (169,71912 cm) | +0,000197 cm |
| 2 | 169,23400 | jrubiosainz `tug-r806-21fea38e` (169,23400 cm) | sin cambio |
| 3 | 170,02007 | alinalabaz `tug-rating-v176` (170,02007 cm) | sin cambio |
| 4 | 170,33921 | alinalabaz `tug-rating-v157` (170,31189 cm) | +0,027317 cm |
| 5 | 169,32185 | alinalabaz `tug-rating-v187` (169,32185 cm) | sin cambio |
| Media | 169,726887 | — | — |

No se han publicado resultados de benchmarks de propósito general (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; el tamaño del repositorio es 0.0 GB, lo que sugiere pesos de pequeño tamaño, pero no se especifica el uso de memoria.
- GPU recomendadas: no disponible. La política se ejecuta con ONNX Runtime, por lo que cabe esperar ejecución en CPU y en GPUs genéricas, sin que el autor indique modelos concretos.
- Cabe en GPU de consumo: probable por el tamaño de los ficheros, pero el autor no lo documenta.
- Opciones de despliegue: ONNX Runtime 1.24.4, con numpy 2.4.1 y MuJoCo 3.10.0, exactamente el entorno del runner empleado en la verificación (Linux x86_64).
- Latencia y throughput: no disponibles.
- Requisito adicional: se necesita el simulador MuJoCo y el código de la Microduck Arena para ejecutar los bouts; no está diseñada para un robot físico.

## Comparativa con modelos similares

| Modelo | Tipo | Puntuación o referencia | Licencia | Disponibilidad |
|---|---|---|---|---|
| microduck-tug-r1264-a597ef4b | Remix / búsqueda local | 169,726887 cm (media de 5 semillas) | No disponible (algunas fuentes Apache-2.0) | Pública en HF |
| alinalabaz `microduck-tug-rating-v123` | Política base | 169,71912 cm en semilla 1 | No disponible | Pública en HF |
| jrubiosainz `microduck-tug-r806-21fea38e` | Política base | 169,23400 cm en semilla 2 | No disponible | Pública en HF |
| alinalabaz `microduck-tug-rating-v176` | Política base | 170,02007 cm en semilla 3 | No disponible | Pública en HF |
| alinalabaz `microduck-tug-rating-v157` | Política base | 170,31189 cm en semilla 4 | No disponible | Pública en HF |
| alinalabaz `microduck-tug-rating-v187` | Política base | 169,32185 cm en semilla 5 | No disponible | Pública en HF |

La comparativa se limita a las políticas de origen porque no se han encontrado otros modelos comparables fuera de esta cadena en la información disponible.

## Limitaciones y advertencias

- La propia model card advierte de forma explícita: "Simulation only" y "Not a controller for a real robot". No debe usarse en hardware físico.
- El entrenamiento y la evaluación se realizan contra el código concreto de la Arena y del simulador (MuJoCo 3.10.0, numpy 2.4.1, ONNX Runtime 1.24.4); cambios de versión pueden alterar los resultados.
- Las mejoras frente a las políticas de origen son marginales: en tres de las cinco semillas no se produce ningún cambio y en las dos restantes las ganancias son inferiores a 0,03 cm.
- La licencia de la mayoría de las fuentes no se declara. El autor indica que no relicencia el trabajo ajeno y que no pidió permiso previo a los autores; el uso comercial o la redistribución sin permiso no están garantizados.
- Si algún autor de los modelos base objetase, el autor solicita que se abra una discusión en el repositorio, lo que implica una posible retirada del modelo.
- No se han publicado datos sobre sesgos, alucinación, cobertura lingüística o rendimiento fuera del Tug of War; dichas categorías no son aplicables a una política de control, pero el modelo no está validado frente a tareas distintas.
- El repositorio figura con 0 descargas y 0 me gusta en el momento de la información, y su tamaño mostrado es 0.0 GB, lo que complica evaluar su integridad sin descargar los ficheros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jrubiosainz/microduck-tug-r1264-a597ef4b
- Microduck Arena (Space): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Política base principal: https://huggingface.co/jrubiosainz/microduck-tug-cup8-a66-g66-centre
- Política base (fuente semilla 1): https://huggingface.co/alinalabaz/microduck-tug-rating-v123
- Política base (fuente semilla 2): https://huggingface.co/jrubiosainz/microduck-tug-r806-21fea38e
- Política base (fuente semilla 3): https://huggingface.co/alinalabaz/microduck-tug-rating-v176
- Política base (fuente semilla 4): https://huggingface.co/alinalabaz/microduck-tug-rating-v157
- Política base (fuente semilla 5): https://huggingface.co/alinalabaz/microduck-tug-rating-v187
- Origen de la cadena de cup: https://huggingface.co/rumezhak/microduck-tug-cup7-tug14-search-own
- Origen anterior de la cadena: https://huggingface.co/DenRakEiw/microduck-songkran-duck-tug14
- Fuente con licencia Apache-2.0: https://huggingface.co/alexhegit/microduck-tug-rocm
