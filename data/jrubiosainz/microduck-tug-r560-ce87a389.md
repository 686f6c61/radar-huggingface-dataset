# jrubiosainz/microduck-tug-r560-ce87a389

## Resumen

`jrubiosainz/microduck-tug-r560-ce87a389` es una política neuronal publicada en Hugging Face para la competición Microduck Arena, concretamente para la prueba de Tug of War (tirar de una cuerda) simulada en MuJoCo. El autor, jrubiosainz, no entrena un modelo desde cero: construye un "search remix" que parte de las mejores políticas publicadas por otros participantes (alinalabaz, DenRakEiw, rumezhak, alexhegit, GinDuck) y aplica una búsqueda local sobre las últimas acciones de cada combate.

El modelo se distribuye en formato ONNX y se carga con la librería `microduck`, con `pipeline_tag: robotics`. Es relevante en el contexto de la Microduck Arena porque ilustra una práctica habitual en estas ligeras competiciones: la agregación y fusión de políticas de terceros (world models minúsculos para robótica simulada) para mejorar marcas sin reentrenar, con trazabilidad explícita de revisiones y hashes SHA-256.

El repositorio tiene un tamaño de 0.0 GB, lo que sugiere una política muy pequeña (parámetros no publicados). La model card es explícita: "Simulation only", no es un controlador para un robot real. La licencia no está declarada en los metadatos del repositorio, y el autor aclara que las fuentes heredadas tampoco declaran licencia salvo las de alexhegit (Apache-2.0).

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de política (formato ONNX); arquitectura interna no disponible |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible (no aplica; política por paso en simulación) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible (no aplica) |
| Licencia | no disponible en el repositorio; fuentes heredadas sin licencia declarada excepto alexhegit (Apache-2.0) |
| Formato de pesos | ONNX (política SHA-256 `ce87a389561aec4160e0ed040d89b9065c720376e4c765ccca90b1e67162cc34`) |

Otros metadatos: `library_name: microduck`, `pipeline_tag: robotics`, tags `microduck-policy`, `microduck-arena`, `onnx`. Repositorio de 0.0 GB, 0 descargas y 0 likes en el momento de la consulta.

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna de la red: se documenta únicamente que es una política en ONNX evaluada con ONNX Runtime 1.24.4 sobre MuJoCo 3.10.0 y numpy 2.4.1 en el runner 5 de la Microduck Arena. El modelo se presenta como un `merge` de 19 modelos base, entre ellos `jrubiosainz/microduck-tug-cup8-a66-g66-centre`, `alinalabaz/microduck-tug-rating-v88` / `v66` / `v90` / `v22` / `v21` / `v20` / `v19` / `v7`, `DenRakEiw/microduck-git-pull-force-v17zm-169009` y variantes, `DenRakEiw/microduck-songkran-duck-tug14`, `rumezhak/microduck-tug-cup7-tug14-search-own`, `alexhegit/microduck-tug-rocm` y dos variantes ROCm de jrubiosainz.

Metodológicamente, cada "rating bout" parte de la mejor marca publicada para esa semilla y aplica una búsqueda local que modifica unas pocas acciones cerca del final del combate, reejecutándolas en el código de la Arena y conservando el cambio solo si mejora la puntuación. Las primeras 26 acciones de cada combate no se tocan. Los combates "cup" son ejecutados por la red de `microduck-tug-cup8-a66-g66-centre` (fine-tune de alinalabaz sobre `rumezhak/tug-cup7-tug14-search-own`, a su vez basado en `DenRakEiw/songkran-duck-tug14`). No se informa de número de tokens, composición de dataset ni uso de RLHF/DPO, lo que es coherente con una política de robótica simulada y no con un LLM.

## Capacidades

- Política de control para el entorno Tug of War de la Microduck Arena (MuJoCo).
- Inferencia en ONNX Runtime, reproducible en Linux x86_64 con numpy 2.4.1, MuJoCo 3.10.0 y ONNX Runtime 1.24.4.
- Ejecución determinista: dos procesos separados produjeron cinco resultados idénticos y el mismo trace (evidencia en `x86-replay-receipt.json`).
- Mejora puntual sobre políticas previas mediante búsqueda local de acciones (incrementos por debajo de 0.09 cm en los bouts documentados).
- Sin capacidades de generación de texto, visión, tool calling, razonamiento o multilingüismo: no es un LLM.
- Uso restringido a simulación; la model card indica explícitamente "Not a controller for a real robot".

## Casos de uso

- Evaluación de políticas en la Microduck Arena: sirve como entrada lista para el space `pollen-robotics/microduck-arena` para medir distancia tirada en Tug of War.
- Investigación sobre búsqueda local en políticas de robótica simulada: el esquema de "26 acciones intactas + ajuste en cola + replay" es reutilizable como plantilla para estudiar hasta dónde mejora el score sin reentrenar.
- Estudios de reproducibilidad: el SHA-256 y el `x86-replay-receipt.json` permiten verificar que una misma política rinde igual en runner 5 con versiones concretas de numpy, MuJoCo y ONNX Runtime.
- Análisis de fusiones de modelos (`base_model_relation: merge`): el repositorio documenta 19 fuentes con revisión exacta en `NOTICE`, útil para trazar linajes de políticas en la comunidad Microduck.
- Benchmarking comunitario de políticas: la tabla de cinco bouts (semillas 1-5) con marcas en cm (168.56 a 169.47 cm, media 169.09 cm) permite comparar contra `v88`, `v66`, `v90`, `v17zm` y otras entradas.
- Pruebas de integración de librería `microduck` y ONNX Runtime en pipelines de CI: el repo es un caso ligero (0.0 GB según el tamaño declarado) para validar carga y ejecución de políticas en entornos Linux.

## Benchmarks y rendimiento

Resultados de la propia model card (bouts de rating en la Microduck Arena, distancia en cm):

| Rating bout | Semilla | Distancia (cm) | Fuente base | Mejora añadida (cm) |
|---|---|---|---|---|
| Seed 1 | 1 | 169.27347 | alinalabaz `tug-rating-v88` (169.19082) | +0.082648 |
| Seed 2 | 2 | 169.21842 | alinalabaz `tug-rating-v66` (169.13251) | +0.085908 |
| Seed 3 | 3 | 168.93783 | alinalabaz `tug-rating-v88` (168.93774) | +0.000089 |
| Seed 4 | 4 | 169.47047 | DenRakEiw `git-pull-force-v17zm-169009` (169.46935) | +0.001121 |
| Seed 5 | 5 | 168.55823 | alinalabaz `tug-rating-v90` (168.55823) | mismo score; 8 valores de acción ajustados |

Media: 169.091684 cm. No se han publicado otras métricas de benchmarks (MMLU, HumanEval, GSM8K, etc.) porque no aplican a este tipo de política.

## Requisitos de hardware

- VRAM estimada: no disponible; el tamaño del repo se declara en 0.0 GB, por lo que la política es minúscula y debe caber holgadamente en cualquier GPU consumer o incluso ejecutarse en CPU.
- GPU recomendadas: no disponible en la documentación. El author ha publicado variantes ROCm (`microduck-tug-cup7-rocm-2c9884b2`, `microduck-tug-cup7-rocm-acf0caaa`), lo que sugiere ejecuciones habituales en hardware AMD, aunque este repo concreto no declara requisitos.
- Cabe en GPU consumer: presumiblemente sí (el tamaño del repo es 0.0 GB), pero no hay mediciones publicadas de VRAM.
- Opciones de despliegue: ONNX Runtime 1.24.4 sobre Linux x86_64 (validado en el runner 5 de la Arena). Otras integraciones (vLLM, llama.cpp, Ollama, TGI) no están indicadas y no son aplicables a una política ONNX de robótica.
- Latencia y throughput: no disponibles. El determinismo sí está verificado (mismos resultados en dos procesos separados).

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Rendimiento Tug (cm) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| jrubiosainz/microduck-tug-r560-ce87a389 (este) | Política ONNX (merge) | no disponible | no aplica | 169.09 media (5 seeds) | no declarada | HF, 0 descargas |
| alinalabaz/microduck-tug-rating-v88 | Política ONNX | no disponible | no aplica | 169.19 (Seed 1), 168.94 (Seed 3) según este repo | no declarada | HF |
| alinalabaz/microduck-tug-rating-v90 | Política ONNX | no disponible | no aplica | 168.56 (Seed 5) según este repo | no declarada | HF |
| DenRakEiw/microduck-git-pull-force-v17zm-169009 | Política ONNX | no disponible | no aplica | 169.47 (Seed 4) según este repo | no declarada | HF |
| alexhegit/microduck-tug-rocm | Política ONNX (ROCm) | no disponible | no aplica | no disponible en esta ficha | Apache-2.0 | HF |

Los tres primeros comparten categoría (Microduck Arena, Tug of War) y el presente modelo se define explícitamente como un remix de los otros; las diferencias de rendimiento entre ellos están en el rango de centésimas de centímetro para las semillas compartidas.

## Limitaciones y advertencias

- Uso exclusivamente simulado: la model card advierte "Not a controller for a real robot". No debe transferirse sin validación a hardware físico.
- Licencias: el repositorio no declara licencia y la mayoría de fuentes base tampoco. El autor indica que solo el trabajo de alexhegit tiene Apache-2.0 (incluido en `NOTICE`) y que no re-licencia el resto, amparándose en "Your Content" de los Términos de Servicio de Hugging Face. Para uso comercial o redistribución, la situación es ambigua y conviene contactar con los autores originales.
- Se pide explícitamente abrir una discusión si algún autor de las fuentes se opone al uso.
- Reproducibilidad dependiente del entorno: las marcas documentadas se obtuvieron en Linux x86_64 con numpy 2.4.1, MuJoCo 3.10.0 y ONNX Runtime 1.24.4; otras versiones pueden cambiar los resultados.
- Sin información sobre sesgos (no aplica a política robótica) ni sobre alucinación (no es un modelo de lenguaje).
- El autor señala que las primeras 26 acciones de cada bout no se tocan, por lo que la mejora se concentra en el final del combate; no se documenta capacidad de generalización a otras tareas.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de adopción más allá del propio runner.
- El tamaño del repo se declara en 0.0 GB, lo que impide corroborar por metadatos la composición real de los artefactos subidos.

## Enlaces

- Repositorio de Hugging Face: https://huggingface.co/jrubiosainz/microduck-tug-r560-ce87a389
- Microduck Arena (space de evaluación): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Modelo base principal (`cup8-a66-g66-centre`): https://huggingface.co/jrubiosainz/microduck-tug-cup8-a66-g66-centre
- Fuentes destacadas citadas: https://huggingface.co/alinalabaz/microduck-tug-rating-v88 · https://huggingface.co/alinalabaz/microduck-tug-rating-v66 · https://huggingface.co/alinalabaz/microduck-tug-rating-v90 · https://huggingface.co/DenRakEiw/microduck-git-pull-force-v17zm-169009 · https://huggingface.co/rumezhak/microduck-tug-cup7-tug14-search-own · https://huggingface.co/alexhegit/microduck-tug-rocm
- Fichero de evidencia mencionado en la card: `x86-replay-receipt.json` (en el propio repositorio)
- Aviso legal de créditos y licencias: `NOTICE` (en el propio repositorio)
- Policy SHA-256: `ce87a389561aec4160e0ed040d89b9065c720376e4c765ccca90b1e67162cc34`
