# jrubiosainz/microduck-tug-r1489-a8cb146b

## Resumen

`jrubiosainz/microduck-tug-r1489-a8cb146b` es una política de control (policy) para la tarea de "Tug of War" del entorno de simulación Microduck Arena, un espacio de competición publicado en Hugging Face Spaces por Pollen Robotics. Lo desarrolla el usuario `jrubiosainz` y pertenece a la categoría de modelos de robótica evaluados en arena: no es un modelo de lenguaje, sino una red neuronal exportada en ONNX que genera acciones de control para el simulador MuJoCo.

El modelo es una fusión (merge) y remezcla de 19 políticas previas publicadas por otros autores (alinalabaz, DenRakEiw, rumezhak, alexhegit y el propio jrubiosainz). Su valor principal es su rendimiento en la evaluación de ratings de la Arena: una media de 169,841107 cm entre cinco combates (seeds), con mejoras marginales sobre las políticas de origen mediante una búsqueda local de acciones al final de cada combate.

Es relevante para la comunidad de robótica simulada porque documenta de forma trazable (hash SHA-256 de la política, recibo de replay en `x86-replay-receipt.json`, verificación reproducible en dos procesos Linux x86_64 con numpy 2.4.1, MuJoCo 3.10.0 y ONNX Runtime 1.24.4) cómo se agregan mejoras incrementales sobre políticas existentes en una competición. La model card advierte explícitamente de que es solo para simulación y no un controlador para un robot real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible en detalle; política neuronal exportada en ONNX para el entorno Microduck (simulado en MuJoCo) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica; política de control por episodio de combate |
| Tipos de cuantizacion | No disponible (formato ONNX nativo) |
| Idiomas soportados | No aplica (modelo de robótica, no lingüístico) |
| Licencia | No disponible (los modelos base declaran no tener licencia salvo las contribuciones de alexhegit, que son Apache-2.0) |
| Formato de pesos | ONNX |

Otros datos técnicos: política SHA-256 `a8cb146b88d56ba06d3a6df91d2a891bcbc59b7f6e84fcf8cd778a162f068ac1`; tamano del repo 0,0 GB; pipeline `robotics`; librería `microduck`; creado y actualizado el 2026-12-29; 0 descargas y 0 likes en el momento de la consulta.

## Arquitectura y entrenamiento

La documentación disponible no detalla la arquitectura interna de la red (capas, anchura o tipo de red neuronal). Se sabe que la política se ejecuta como grafo ONNX mediante ONNX Runtime 1.24.4 dentro del entorno Microduck Arena, simulado con MuJoCo 3.10.0. Todo el comportamiento se ha verificado en procesos Linux x86_64 con numpy 2.4.1, lo que sugiere un pipeline de inferencia muy ligero y determinista.

El entrenamiento no es un entrenamiento desde cero, sino un merge y una búsqueda de acciones sobre políticas ya publicadas. Los combates de rating parten de los mejores resultados publicados para cada seed: seed 1 desde `alinalabaz/microduck-tug-rating-v206` (169,77596 cm), seed 2 desde `jrubiosainz/microduck-tug-r806-21fea38e` (169,23400 cm), seed 3 desde `alinalabaz/microduck-tug-rating-v205` (170,02033 cm), seed 4 desde `alinalabaz/microduck-tug-rating-v157` (170,31189 cm) y seed 5 desde `alinalabaz/microduck-tug-rating-v206` (169,41016 cm). El procedimiento de búsqueda modifica unas pocas acciones cerca del final de cada combate, las reproduce con el código de la Arena y conserva el cambio si mejora la puntuación. Las primeras 26 acciones de cada combate no se tocan. Las mejoras obtenidas son de 0,453192 cm en el seed 4 y 0,000006 cm en el seed 5; en el resto de seeds no se registra mejora.

Todos los demás combates, incluidos los de copa, los ejecuta la red de `jrubiosainz/microduck-tug-cup8-a66-g66-centre`, un ajuste fino de alinalabaz sobre `rumezhak/microduck-tug-cup7-tug14-search-own`, construido a su vez sobre `DenRakEiw/microduck-songkran-duck-tug14`, con un pequeno ajuste propio.

## Capacidades

- Generación de acciones de control (policy) para la tarea de Tug of War dentro del simulador Microduck Arena.
- Ejecución reproducible mediante ONNX Runtime; los resultados se han verificado en dos procesos independientes con idénticas salidas y traza.
- Combinación de políticas (model merge) de 19 modelos base, con trazabilidad de la contribución de cada uno en el archivo `NOTICE`.
- Búsqueda local de acciones en los tramos finales de un combate para mejorar la puntuación en centímetros.
- Uso de red específica para combates de copa (`microduck-tug-cup8-a66-g66-centre`).
- No soporta tool calling, agentes, razonamiento multietapa, visión, audio ni capacidades multilingües: no es un modelo de lenguaje.
- No es apto como controlador de un robot real; solo para simulación.

## Casos de uso

- Evaluación comparativa de políticas en Microduck Arena: sirve como participante de referencia para medir políticas nuevas contra una puntuación media conocida de 169,841107 cm en los cinco seeds de rating.
- Replay y auditoría de resultados de competición: gracias al recibo `x86-replay-receipt.json` y al hash SHA-256 de la política, un juez o investigador puede verificar que las puntuaciones publicadas se reproducen exactamente en el entorno estándar.
- Investigación sobre merging de políticas de control: el modelo documenta qué fuentes aporta cada tramo del resultado, lo que permite estudiar el efecto de combinar políticas con distintos seeds y autores.
- Búsqueda local de acciones como técnica de refinamiento: el método descrito (modificar pocas acciones cerca del final, reproducir y conservar solo si mejora) es replicable para optimizar cualquier política existente en el simulador.
- Benchmark de control en robótica simulada: encaja en pipelines de evaluación con MuJoCo 3.10.0 y ONNX Runtime 1.24.4 sobre x86_64 Linux, con requisitos muy bajos de cómputo y sin GPU.
- Punto de partida para nuevas remezclas: cualquier autor puede partir de esta política (o de sus modelos base documentados) para intentar superar los 169,84 cm de media, con la advertencia de que las licencias de las fuentes no están claras.

## Benchmarks y rendimiento

| Rating bout | Resultado (cm) | Modelo de origen | Fuente del resultado |
|---|---|---|---|
| Seed 1 | 169,77596 | alinalabaz/microduck-tug-rating-v206 | Sin cambios en esta remezcla |
| Seed 2 | 169,23400 | jrubiosainz/microduck-tug-r806-21fea38e | Sin cambios en esta remezcla |
| Seed 3 | 170,02033 | alinalabaz/microduck-tug-rating-v205 | Sin cambios en esta remezcla |
| Seed 4 | 170,76508 | alinalabaz/microduck-tug-rating-v157 (170,31189) | Mejora de 0,453192 cm por búsqueda propia |
| Seed 5 | 169,41016 | alinalabaz/microduck-tug-rating-v206 | Mejora de 0,000006 cm por búsqueda propia |
| Media | 169,841107 | — | — |

No se han publicado resultados de benchmarks en la información disponible más allá de las puntuaciones de rating de la Arena.

## Requisitos de hardware

- Inferencia en CPU: el pipeline de la Arena se ha ejecutado en Linux x86_64 con numpy 2.4.1, MuJoCo 3.10.0 y ONNX Runtime 1.24.4, sin mención de GPU.
- No hay datos publicados sobre VRAM ni de si la política requiere aceleración gráfica; dado que se ejecuta en ONNX Runtime dentro de un simulador MuJoCo, es esperable un consumo mínimo, pero el dato no está disponible.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU consumer (RTX 4090, etc.): no disponible.
- Opciones de despliegue: ONNX Runtime (versión verificada 1.24.4) junto con el entorno Microduck Arena y MuJoCo 3.10.0; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de política.
- Latencia y throughput: no disponibles en la documentación.

## Comparativa con modelos similares

| Modelo | Tipo | Resultado de rating | Licencia | Disponibilidad |
|---|---|---|---|---|
| jrubiosainz/microduck-tug-r1489-a8cb146b | Política ONNX (remix) | Media 169,841107 cm en 5 seeds | No disponible | Repo HF (0 descargas, 0 likes) |
| alinalabaz/microduck-tug-rating-v206 | Política base | 169,77596 cm (seed 1) y 169,41016 cm (seed 5) | No disponible | Repo HF |
| alinalabaz/microduck-tug-rating-v205 | Política base | 170,02033 cm (seed 3) | No disponible | Repo HF |
| alinalabaz/microduck-tug-rating-v157 | Política base | 170,31189 cm (seed 4), superado por esta remezcla | No disponible | Repo HF |
| rumezhak/microduck-tug-cup7-tug14-search-own | Política base (linaje de copa) | No disponible | No disponible | Repo HF |
| alexhegit/microduck-tug-rocm | Política base | No disponible | Apache-2.0 | Repo HF |

Los datos de parametros, contexto y rendimiento de estas alternativas no están disponibles en la documentación consultada; la comparación se limita a las puntuaciones de rating publicadas.

## Limitaciones y advertencias

- Solo para simulación: la model card declara explícitamente que no es un controlador para un robot real.
- Las mejoras sobre las políticas de origen son muy pequenas (0,453192 cm en un seed y 0,000006 cm en otro); en tres de los cinco seeds no hay mejora alguna.
- La búsqueda de acciones solo afecta al tramo final del combate; las primeras 26 acciones de cada combate son las del modelo de origen, por lo que la política no es completamente nueva.
- Los combates de copa no usan esta red de rating, sino la red de `microduck-tug-cup8-a66-g66-centre`, por lo que el alcance efectivo de esta política se limita a los ratings.
- Licencias: ninguna de las fuentes salvo alexhegit declara licencia; el autor indica que no ha relicenciado el trabajo de terceros y que no pidió permiso antes de publicar, ofreciendo abrir una discusión si algún autor objeta. Para uso comercial, no hay garantías ni claridad legal.
- Sesgos y alucinación no aplican en el sentido convencional al no ser un modelo de lenguaje, pero la evaluación se limita a cinco seeds y una única tarea (Tug of War).
- La verificación de reproducibilidad es concreta (numpy 2.4.1, MuJoCo 3.10.0, ONNX Runtime 1.24.4, x86_64 Linux); otros entornos no están cubiertos por el recibo.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica una adopción nula y ausencia de revisión independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jrubiosainz/microduck-tug-r1489-a8cb146b
- Microduck Arena (Space): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Modelo base de copa: https://huggingface.co/jrubiosainz/microduck-tug-cup8-a66-g66-centre
- Modelos base de rating: https://huggingface.co/alinalabaz/microduck-tug-rating-v206, https://huggingface.co/alinalabaz/microduck-tug-rating-v205, https://huggingface.co/alinalabaz/microduck-tug-rating-v157
- Modelo base de rating propio: https://huggingface.co/jrubiosainz/microduck-tug-r806-21fea38e
- Linaje de copa: https://huggingface.co/rumezhak/microduck-tug-cup7-tug14-search-own, https://huggingface.co/DenRakEiw/microduck-songkran-duck-tug14
- Política con licencia Apache-2.0: https://huggingface.co/alexhegit/microduck-tug-rocm
- Archivos de evidencia y créditos mencionados: `x86-replay-receipt.json` y `NOTICE` en el repositorio del modelo.
- No se han encontrado papers, blogs ni demos adicionales en la información proporcionada.
