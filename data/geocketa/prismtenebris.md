# geocketa/PrismTenebris

## Resumen

PrismTenebris es un modelo publicado en Hugging Face por el usuario geocketa bajo el identificador `geocketa/PrismTenebris`. La informacion publica disponible es muy limitada: la model card no expone arquitectura, numero de parametros, contexto, idiomas ni licencia, y el repositorio esta sujeto a acceso restringido (gated), por lo que es necesario aceptar condiciones en la plataforma antes de poder descargar los pesos. El tamano del repositorio es de 2,0 GB, dato que constituye practicamente la unica referencia cuantitativa fiable sobre el modelo.

El modelo no registra descargas en el momento de la consulta y cuenta con un unico "like", lo que sugiere que se trata de un lanzamiento muy reciente o de un experimento personal sin difusion. La fecha de creacion indicada (diciembre de 2026) y la de ultima actualizacion (un dia despues) apuntan a un artefacto de publicacion puntual, sin un ciclo de versiones documentado.

Por todo ello, esta ficha recoge exclusivamente los datos verificables y marca de forma explicita como "no disponible" cualquier especificacion que no pueda confirmarse. No se debe asumir ninguna capacidad, arquitectura o rendimiento que no este respaldado por la informacion publica; cualquier evaluacion practica requerira solicitar acceso al repositorio y revisar los ficheros de pesos y la configuracion incluidos en el.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | no disponible (repositorio de 2,0 GB; los formatos concretos no se detallan en la informacion publica) |

## Arquitectura y entrenamiento

No se ha publicado informacion sobre la arquitectura del modelo (transformer denso, mezcla de expertos, SSM o hibrida), ni sobre el numero de parametros, la longitud de contexto nativa o las innovaciones tecnicas empleadas. La model card accesible no incluye detalles de diseno.

Tampoco hay datos sobre el corpus de entrenamiento: numero de tokens, composicion del dataset, fases de ajuste supervisado, RLHF o DPO, ni tecnicas de alineacion aplicadas. El unico dato objetivo es el tamano del repositorio (2,0 GB), que es compatible con pesos en precision reducida de un modelo de escala pequena o mediana, pero ese tamano puede incluir tambien ficheros auxiliares, tokenizador, configuracion y posibles variantes cuantizadas, por lo que no permite inferir el numero de parametros con fiabilidad.

## Capacidades

- No se ha documentado ninguna capacidad especifica en la informacion disponible.
- No consta soporte de tool calling ni de function calling.
- No consta soporte de agentes ni de razonamiento multi-paso.
- No consta capacidad multilingue declarada.
- No consta modo de razonamiento extendido, vision, audio ni ninguna otra modalidad.
- Cualquier afirmacion sobre generacion de texto, codigo o matematicas requeriria verificacion directa tras obtener acceso al repositorio.

## Casos de uso

No es posible recomendar casos de uso concretos sin conocer las capacidades reales del modelo. Los siguientes escenarios son unicamente marcos de evaluacion que un desarrollador deberia validar tras solicitar acceso:

- Evaluacion exploratoria de calidad de generacion de texto: una vez descargados los pesos, ejecutar un conjunto de prompts de referencia para medir coherencia, fluidez y adherencia a instrucciones antes de considerar cualquier uso.
- Pruebas de razonamiento y matematicas: aplicar baterias tipo GSM8K o problemas aritmeticos simples para determinar si el modelo es apto para tareas de calculo, dado que no hay benchmarks publicados.
- Evaluacion de generacion de codigo: ejecutar pruebas tipo HumanEval o MBPP en un entorno aislado para comprobar si produce codigo funcional, sin asumir ningun nivel de rendimiento.
- Experimentacion en investigación: usar el modelo como objeto de estudio en comparativas de tecnicas de entrenamiento o cuantizacion, siempre que la licencia lo permita.
- Prototipado interno no productivo: integrarlo en un entorno de desarrollo cerrado para explorar su comportamiento conversacional, sin exponerlo a usuarios finales.
- Analisis de seguridad y sesgos: auditar las salidas del modelo en busca de sesgos y comportamientos indeseados antes de plantear cualquier despliegue, dado que no existe documentacion de alineacion.

En todos los casos, la idoneidad practica del modelo esta sin verificar y depende de los resultados que se obtengan en estas pruebas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible, al desconocerse el numero de parametros y el formato de pesos.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no determinable con los datos actuales; el tamano del repositorio (2,0 GB) sugiere que, si los pesos estuvieran en un formato compacto, podria caber en GPUs de consumo con 8-16 GB de VRAM, pero es una hipotesis sin confirmar.
- Opciones de despliegue: no disponible; no consta compatibilidad con vLLM, llama.cpp, Ollama, TGI ni otros motores.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. Al no conocerse la arquitectura, el tamano ni la tarea objetivo del modelo, no es posible identificar alternativas comparables de forma rigurosa.

## Limitaciones y advertencias

- Ausencia total de documentacion: no hay model card con especificaciones, lo que impide evaluar el modelo antes de descargarlo.
- Acceso restringido (gated): es necesario aceptar condiciones en Hugging Face y obtener aprobacion, lo que anade friccion y puede limitar la reproducibilidad.
- Licencia desconocida: no se puede confirmar si el uso comercial esta permitido; no debe usarse en produccion sin aclarar este punto.
- Riesgo de alucinacion: sin datos de alineacion ni evaluaciones, el riesgo es indeterminado y potencialmente alto.
- Sesgos: no documentados; se recomienda auditoria propia antes de cualquier uso con usuarios.
- Idiomas: no se declara cobertura linguistica, por lo que el rendimiento en castellano es desconocido.
- Contexto: se desconoce la ventana maxima, lo que impide planificar tareas de contexto largo.
- Popularidad practicamente nula (0 descargas, 1 like): no existe comunidad ni soporte, y la trazabilidad del origen de los pesos no esta garantizada.
- Fechas de publicacion inusuales (diciembre de 2026): conviene verificar la autenticidad y procedencia del repositorio antes de ejecutar los pesos en entornos reales.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/geocketa/PrismTenebris
- No se han encontrado papers, blogs, repositorios de codigo ni demos adicionales en la informacion disponible.
