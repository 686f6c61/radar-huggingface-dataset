# jvieuna/tank-game-models

## Resumen

`jvieuna/tank-game-models` es un repositorio de artefactos de aprendizaje por refuerzo publicado por el usuario jvieuna, no un modelo de lenguaje generativo. Contiene una coleccion de 140 modelos en formato ONNX (86,9 MB en total, repositorio de 0,1 GB) entrenados para el juego de tanques de los proyectos `tank-game` y `tank-game-refactored`. Los modelos estan organizados por categorias funcionales: adversarios de entrenamiento por destilacion (`opponent-sparring`), destilacion por clonacion de conducta (`bc-distill`), anclas de reglas (`rule-anchor`), series de curriculum L7 (`t_l7-series`), fusion residual (`residual-fusion`), sondas de arquitectura (`architecture-probe`), destilacion de busqueda PUCT (`search-distill`) y lineas historicas V5/V8/V9.

El interes del repositorio es de ingenieria de entrenamiento mas que de inferencia general: documenta un ecosistema completo de oponentes para un *opponent pool* en un entorno de juego concreto, con convenciones de nomenclatura que incrustan el hash SHA-12 en el nombre del fichero (`<nombre>__<sha12>.onnx`) para evitar colisiones entre modelos homonimos de directorios distintos. Incluye un manifiesto (`models_manifest.json`) con SHA-256 por fichero para verificar integridad.

No hay informacion sobre arquitectura interna, numero de parametros, contexto, idiomas ni licencia concreta mas alla de la etiqueta `other`. El pipeline declarado en Hugging Face es `reinforcement-learning`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (se mencionan sondas conformer, CNN y gMLP en la categoria `architecture-probe`, sin detalle por modelo) |
| Parametros totales | no disponible (140 modelos ONNX en 86,9 MB, ~0,6 MB por modelo de media) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (no aplica: modelos de politica para un entorno de juego) |
| Tipos de cuantizacion | no disponible (los pesos ya se distribuyen en ONNX; no se documentan variantes cuantizadas) |
| Idiomas soportados | no disponible |
| Licencia | other (sin texto de licencia especificado en la informacion disponible) |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura de cada modelo. La model card clasifica los artefactos por linea de entrenamiento y menciona explicitamente tres familias de sondas arquitectonicas: conformer, CNN y gMLP, lo que indica que el proyecto ha explorado al menos esas tres topologias de red neuronal para la politica del agente. Tambien aparece una categoria `residual-fusion`, descrita como la unica linea que historicamente supero el umbral de mejora de puntuacion dentro de su mismo tramo.

En cuanto al entrenamiento, se identifican varias tecnicas: aprendizaje por refuerzo con *opponent pool* (etiqueta `opponent-pool`), destilacion por clonacion de conducta (`bc-distill`), destilacion de busqueda con PUCT (`search-distill`), curriculum de aprendizaje en la serie L7 (`t_l7-series`) y fusion residual. No se proporcionan numeros de episodios, tokens, tamano de los datasets ni detalles de hiperparametros.

## Capacidades

- Politica de control para un agente en el juego de tanques de los proyectos `tank-game` / `tank-game-refactored`.
- Generacion de oponentes de entrenamiento por destilacion (`opponent-sparring`, descrito como el activo mas util actualmente).
- Clonacion de conducta a partir de trayectorias (`bc-distill`).
- Destilacion de busqueda con PUCT (`search-distill`).
- Actuacion como ancla de reglas para comparacion de lineas de entrenamiento (`rule-anchor`), explicitamente excluida del ranking.
- Fusion residual de politicas (`residual-fusion`).
- No se documentan capacidades de generacion de texto, codigo, matematicas, vision, tool calling, agentes multi-paso ni multilingues; no aplican a este tipo de artefacto.

## Casos de uso

- Entrenamiento por *self-play* con pool de oponentes: los modelos de `opponent-sparring` se cargan como adversarios congelados durante el entrenamiento de una politica nueva, evitando el colapso por sobreajuste a un unico rival y diversificando el nivel de dificultad.
- Evaluacion comparativa de politicas: la categoria `rule-anchor` sirve como linea base fija contra la que medir si una nueva linea de entrenamiento mejora, tal como indica la model card al describirla como "对照基线" (linea base de comparacion).
- Destilacion de una politica de busqueda a una red ligera: los modelos `search-distill` permiten sustituir una busqueda PUCT costosa en inferencia por una red ONNX de ~0,6 MB, reduciendo la latencia por decision.
- Clonacion de conducta desde grabaciones: los modelos `bc-distill` se usan para inicializar una politica a partir de trayectorias existentes antes de aplicar refuerzo, acelerando la convergencia.
- Seleccion de arquitectura: los modelos `architecture-probe` permiten comparar conformer, CNN y gMLP sobre la misma tarea antes de comprometerse con una topologia para el entrenamiento principal.
- Despliegue de agentes en produccion o demostraciones: al estar en ONNX, cualquier modelo del repositorio puede ejecutarse con ONNX Runtime en CPU o GPU sin dependencias de frameworks de entrenamiento.
- Verificacion de integridad en pipelines de MLOps: el manifiesto `models_manifest.json` con SHA-256 por fichero permite validar que el modelo cargado en un entorno de evaluacion es exactamente el esperado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona cualitativamente que la linea `residual-fusion` fue "historicamente la unica que supero la linea de mejora de puntuacion en el mismo tramo", pero no aporta cifras, metricas ni comparaciones numericas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Con 140 modelos en 86,9 MB, el tamano medio por modelo es de aproximadamente 0,6 MB, lo que sugiere que cada politica cabe holgadamente en cualquier GPU consumer e incluso en CPU.
- GPU recomendadas: no se especifican. Por el tamano de los artefactos, no se requiere GPU de datacenter (A100, H100); cualquier GPU consumer o incluso ejecucion en CPU es viable.
- Cabe en GPU consumer: si, previsiblemente en cualquier modelo, dado el tamano de los ficheros ONNX.
- Opciones de despliegue: ONNX Runtime (CPU o GPU) es la opcion natural por el formato de pesos. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. No se han identificado en la informacion proporcionada modelos comparables de la misma categoria (politicas ONNX para un juego de tanques concreto). Como referencia generica de la categoria, cabria comparar con bibliotecas de agentes para entornos tipo Gym o PettingZoo, pero no se dispone de datos de rendimiento de este repositorio para establecer una comparacion fundamentada.

## Limitaciones y advertencias

- Especificidad del dominio: los modelos estan entrenados exclusivamente para el juego de tanques de `tank-game` / `tank-game-refactored`; no son reutilizables fuera de ese entorno sin reentrenamiento.
- Ausencia de documentacion tecnica: no se publican arquitectura por modelo, numero de parametros, datos de entrenamiento ni hiperparametros, lo que dificulta la reproducibilidad.
- Sin benchmarks: no hay metricas de rendimiento publicadas, por lo que no es posible evaluar la calidad de las politicas a priori.
- Licencia ambigua: la licencia figura como `other` sin texto asociado en la informacion disponible; antes de cualquier uso comercial o redistribucion es necesario consultar el repositorio de GitHub del proyecto para conocer los terminos exactos.
- Nomenclatura con alias: la model card advierte de que existen ficheros con el mismo SHA bajo nombres distintos de forma intencionada; un proceso de deduplicacion automatica eliminaria informacion de rol y debe evitarse.
- Riesgo de colision de nombres si se aplana la estructura de directorios: la propia model card senala que `t_L7_ctrl/u040.onnx` y `t_L7_teacher/u040.onnx` son modelos distintos, de ahi el sufijo SHA-12 obligatorio.
- Sin informacion sobre sesgos, alucinacion o limitaciones de contexto: no aplican en el sentido habitual de un modelo de lenguaje, pero tampoco se documenta el comportamiento de las politicas fuera de distribucion.
- Fecha de creacion del repositorio: 2026-12-22, segun los metadatos de Hugging Face; conviene verificar la vigencia y el estado de mantenimiento del proyecto.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/jvieuna/tank-game-models
- Proyecto en GitHub (contexto y conclusiones): https://github.com/jvieuna/tank-game-refactored
