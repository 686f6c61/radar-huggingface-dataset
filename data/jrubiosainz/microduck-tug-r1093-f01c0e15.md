# jrubiosainz/microduck-tug-r1093-f01c0e15

## Resumen

`microduck-tug-r1093-f01c0e15` es una política de control entrenada para la competición Tug of War de Microduck Arena, una simulación robótica de tracción con patos gestionada por Pollen Robotics. Lo publica el usuario de Hugging Face jrubiosainz y se distribuye en formato ONNX bajo la librería `microduck`, con pipeline declarado `robotics`. No es un modelo de lenguaje: no genera texto, no razona en lenguaje natural y no es un controlador válido para un robot físico, según advierte explícitamente su model card.

Técnicamente es un remix por fusión (`base_model_relation: merge`) que combina políticas de veinte repositorios base distintos, principalmente variantes `microduck-tug-rating-*`, `microduck-tug-cup7-*` y `microduck-git-pull-force-*` de autores como alinalabaz, DenRakEiw, rumezhak, alexhegit y el propio jrubiosainz. Cada combate de rating parte del mejor resultado publicado para esa semilla y aplica una búsqueda local que modifica unas pocas acciones cerca del final del episodio, conservando la primera versión solo si la puntuación mejora al reproducirla con el código de la Arena.

El resultado declarado es una media de 169,723108 cm en los cinco combates de rating, con mejoras de entre 0,000197 cm y 0,008637 cm en dos de las semillas respecto a sus fuentes. Su relevancia es acotada: interesa a quienes investigan optimización evolutiva o búsqueda local sobre políticas pequeñas en entornos simulados, y a participantes de Microduck Arena, no a desarrolladores que busquen modelos de propósito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (política de red neuronal exportada a ONNX; arquitectura interna no detallada en la model card) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no aplica (política de control robótico, no modelo de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (sin capacidad lingüística) |
| Licencia | no disponible (los fuentes declaran ausencia de licencia salvo el trabajo de alexhegit, Apache-2.0) |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna de la red, el número de parámetros ni el proceso de entrenamiento original de las políticas base. Lo que sí documenta es el método de construcción de este remix: es una fusión de veinte modelos base con relación `merge`, y cada uno de los cinco combates de rating arranca del mejor resultado publicado para su semilla (por ejemplo, `tug-rating-v123` con 169,71912 cm en la semilla 1, o `tug-rating-v163` con 170,01994 cm en la semilla 3). Sobre esa base se ejecuta una búsqueda que altera unas pocas acciones cerca del final del combate, se reproduce con el código propio de la Arena y se acepta únicamente si la métrica sube. Las primeras 26 acciones de cada combate quedan intactas.

Para el resto de combates (todos los de copa) se emplea la red de `microduck-tug-cup8-a66-g66-centre`, un ajuste fino de alinalabaz sobre `tug-cup7-tug14-search-own` de rumezhak, que a su vez parte de `songkran-duck-tug14` de DenRakEiw, con un pequeño ajuste añadido por el autor.

La evidencia de reproducibilidad se limita a dos procesos separados en Linux x86_64 sobre el runner 5 de la Arena, con numpy 2.4.1, MuJoCo 3.10.0 y ONNX Runtime 1.24.4, que produjeron los mismos cinco resultados y la misma traza, documentados en `x86-replay-receipt.json`. El hash SHA-256 de la política es `f01c0e15ee9c40c3ed3c4ef5489dbab38ae38949a30384fe870433c0eadb25ca`. No hay datos sobre tokens de entrenamiento, composición de datos, RLHF, DPO ni innovaciones como decodificación especulativa.

## Capacidades

- Control de políticas en simulación de Tug of War dentro de Microduck Arena (entorno MuJoCo).
- Ejecución de acciones de tracción en combates de rating con semillas 1 a 5 y en combates de copa.
- Reproducción determinista verificada entre procesos independientes en x86_64.
- Exportación a ONNX para inferencia con ONNX Runtime.
- Mejora local de políticas mediante búsqueda sobre acciones finales del episodio.
- No dispone de generación de texto, razonamiento, código, matemáticas, visión, audio, tool calling, agentes, capacidades multilingües ni modo de pensamiento.

## Casos de uso

- Participación en Microduck Arena: la política puede subirse como entrada en el espacio de la Arena para competir en la modalidad Tug of War, ya que está construida específicamente contra su código y sus cinco semillas de rating.
- Investigación en optimización evolutiva de políticas: sirve como caso de estudio reproducible de búsqueda local sobre acciones finales, con mejoras documentadas de 0,000197 cm y 0,008637 cm frente a las fuentes.
- Evaluación de pipelines ONNX en robótica simulada: el modelo permite probar inferencia con ONNX Runtime 1.24.4 y MuJoCo 3.10.0 en Linux x86_64 con resultados verificables mediante el recibo de reproducción.
- Comparación de estrategias de fusión de modelos: al declarar veinte modelos base y una relación `merge`, es útil para estudiar cómo se combinan políticas de distintos autores en un mismo entorno.
- Reproducción de experimentos de terceros: los combates de rating citan la fuente exacta de cada semilla, lo que facilita auditar la cadena de autoría (`tug-rating-v123`, `tug-r806-21fea38e`, `tug-rating-v163`, `tug-rating-v157`, `tug-rating-v150`).
- Docencia sobre control en simulación: puede emplearse como ejemplo de política entrenada para una tarea acotada de tracción, con métrica clara (media de 169,723108 cm) y advertencia explícita de que no vale para robots reales.

## Benchmarks y rendimiento

| Combate de rating | Resultado (cm) | Fuente de partida | Mejora de la búsqueda |
|---|---|---|---|
| Seed 1 | 169,71931 | alinalabaz/`tug-rating-v123` (169,71912 cm) | +0,000197 cm |
| Seed 2 | 169,23400 | jrubiosainz/`tug-r806-21fea38e` (169,23400 cm) | sin cambios |
| Seed 3 | 170,01994 | alinalabaz/`tug-rating-v163` (170,01994 cm) | sin cambios |
| Seed 4 | 170,32053 | alinalabaz/`tug-rating-v157` (170,31189 cm) | +0,008637 cm |
| Seed 5 | 169,32176 | alinalabaz/`tug-rating-v150` (169,32176 cm) | sin cambios |
| Media | 169,723108 | — | — |

No se han publicado resultados de benchmarks en la informacion disponible (no hay MMLU, HumanEval, GSM8K ni equivalentes, al no ser un modelo de lenguaje).

## Requisitos de hardware

- VRAM estimada: no disponible; el repositorio ocupa 0,0 GB, lo que sugiere un artefacto ONNX muy pequeño, pero la card no da cifras de memoria ni de parámetros.
- GPU recomendadas: no disponibles; no se especifica hardware objetivo.
- Compatibilidad con GPU de consumo: no confirmada, aunque por el tamaño del repositorio es razonable esperar que quepa en cualquier GPU de consumo o incluso en CPU, sin datos oficiales que lo respalden.
- Opciones de despliegue: ONNX Runtime 1.24.4, con numpy 2.4.1 y MuJoCo 3.10.0; entorno de referencia Linux x86_64. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, que no aplican a una política de control.
- Latencia y throughput: no disponibles.
- Nota: el autor indica que la política se probó en ROCm en los modelos base (`microduck-tug-rocm`, `microduck-tug-cup7-rocm-*`), aunque este remix solo documenta ejecución en x86_64.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Resultado en Tug of War | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `jrubiosainz/microduck-tug-r1093-f01c0e15` | no disponible | no aplica | media 169,723108 cm en rating | no disponible | ONNX, repo de 0,0 GB |
| `alinalabaz/microduck-tug-rating-v163` | no disponible | no aplica | 170,01994 cm en seed 3 | no disponible | fuente de este remix |
| `jrubiosainz/microduck-tug-cup8-a66-g66-centre` | no disponible | no aplica | usado para todos los combates de copa de este modelo | no disponible | fuente de este remix |
| `DenRakEiw/microduck-songkran-duck-tug14` | no disponible | no aplica | no disponible | no disponible | fuente indirecta vía rumezhak |

La comparación se limita a las referencias citadas en la propia model card, porque no hay datos públicos adicionales sobre estos modelos en la información disponible. No se dispone de cifras de parámetros, contexto ni licencia para ninguno de ellos.

## Limitaciones y advertencias

- La propia model card advierte que el modelo es solo para simulación y no es un controlador válido para un robot real.
- Sesgos conocidos: no disponibles, aunque la política está especializada en una única tarea (Tug of War) y en el entorno concreto de Microduck Arena.
- Riesgo de alucinación: no aplica como modelo generativo; el riesgo principal es sobreajuste a las condiciones de simulación del runner de la Arena.
- Las mejoras declaradas frente a las fuentes son muy pequeñas (0,000197 cm y 0,008637 cm), por lo que la ventaja práctica frente a las políticas originales es marginal.
- Licencias: el autor declara que solo el trabajo de alexhegit es Apache-2.0 y que las demás fuentes no declaran licencia. No se relicencia el trabajo de terceros y no se pidió permiso a los autores antes de publicar; si algún autor objeta, se pide abrir una discusión en el repositorio. Esto supone un riesgo legal para uso comercial o redistribución.
- El repositorio tiene 0 descargas y 0 likes, y el tamaño de repo figura como 0,0 GB, por lo que conviene verificar que los pesos están realmente subidos.
- No se documentan idiomas, cuantizaciones ni parámetros, lo que dificulta la integración en pipelines con requisitos de hardware definidos.
- La reproducibilidad se ha verificado solo en Linux x86_64 con versiones concretas (numpy 2.4.1, MuJoCo 3.10.0, ONNX Runtime 1.24.4); no hay garantía en otras plataformas.
- En la documentación del autor aparecen referencias a etiquetas think en otras fichas del ecosistema, pero este modelo no incorpora modo de razonamiento.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/jrubiosainz/microduck-tug-r1093-f01c0e15
- Microduck Arena (Space): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Política base `jrubiosainz/microduck-tug-cup8-a66-g66-centre`: https://huggingface.co/jrubiosainz/microduck-tug-cup8-a66-g66-centre
- Política base `jrubiosainz/microduck-tug-r806-21fea38e`: https://huggingface.co/jrubiosainz/microduck-tug-r806-21fea38e
- Política base `alinalabaz/microduck-tug-rating-v123`: https://huggingface.co/alinalabaz/microduck-tug-rating-v123
- Política base `alinalabaz/microduck-tug-rating-v163`: https://huggingface.co/alinalabaz/microduck-tug-rating-v163
- Política base `alinalabaz/microduck-tug-rating-v157`: https://huggingface.co/alinalabaz/microduck-tug-rating-v157
- Política base `alinalabaz/microduck-tug-rating-v150`: https://huggingface.co/alinalabaz/microduck-tug-rating-v150
- Política base `rumezhak/microduck-tug-cup7-tug14-search-own`: https://huggingface.co/rumezhak/microduck-tug-cup7-tug14-search-own
- Política base `DenRakEiw/microduck-songkran-duck-tug14`: https://huggingface.co/DenRakEiw/microduck-songkran-duck-tug14
- Política base `alexhegit/microduck-tug-rocm`: https://huggingface.co/alexhegit/microduck-tug-rocm
