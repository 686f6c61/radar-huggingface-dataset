# jrubiosainz/microduck-sock-heist-relay6-47e36eb0

## Resumen

`microduck-sock-heist-relay6-47e36eb0` es una política de control para robótica simulada publicada por el usuario jrubiosainz en Hugging Face, distribuida como modelo ONNX bajo la librería `microduck` y etiquetada con el pipeline `robotics`. No es un modelo de lenguaje ni un controlador de robot real: es una entrada para la competición Microduck Arena 6 m Sock Heist, que reproduce acciones grabadas sobre los cinco arranques oficiales de la prueba. Su propia model card insiste en que no es un caminante general.

Técnicamente se trata de un *remix* por fusión (`base_model_relation: merge`) de dos políticas previas: `alinalabaz/microduck-sock-heist-tape-v15` y `DenRakEiw/microduck-sockrates-v12-4599`. El único trabajo propio declarado del autor es una mejora de 5 ms en el arranque 2 (de 4,910 s a 4,905 s) obtenida mediante búsqueda propia; el resto de los tiempos procede sin cambios de los modelos base.

El resultado es un tiempo medio de 4,593 s sobre los cinco arranques, medido dos veces en Linux x86_64 con el runner 5 de la Arena (numpy 2.4.1, MuJoCo 3.10.0, ONNX Runtime 1.24.4), con trazas idénticas entre ejecuciones. Es relevante como ejemplo de política de *lookup* por fila más cercana aplicada a una tarea de locomoción simulada y como caso de estudio de linaje de créditos y licencias en modelos derivados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política ONNX de control para robótica simulada (Microduck); arquitectura de red no disponible |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (no es un modelo de lenguaje) |
| Licencia | No disponible (los modelos fuente no declaran licencia; el autor indica que no relicencia su trabajo) |
| Formato de pesos | ONNX |
| Libreria | microduck |
| Pipeline | robotics |
| Tamano del repositorio | 0.0 GB |
| SHA-256 de la politica | 47e36eb0d58581155d389e89d0926db7363fc7fa8e3dadda79bf4994a3b42260 |
| Modelos base | alinalabaz/microduck-sock-heist-tape-v15, DenRakEiw/microduck-sockrates-v12-4599 |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna de la red: solo indica que el artefacto es un modelo ONNX consumido por la librería `microduck` y evaluado con MuJoCo 3.10.0 y ONNX Runtime 1.24.4. La idea de búsqueda de la fila más cercana (*nearest-row lookup*) procede de `a1rb4Ck/microduck-heist`, lo que sugiere una política de tipo *replay* con recuperación por vecino más próximo sobre acciones registradas, en lugar de un controlador entrenado por refuerzo desde cero.

No se dispone de datos sobre número de tokens, composición del dataset, ni uso de RLHF o DPO, que no aplican a este tipo de artefacto. El proceso declarado es una fusión de dos políticas y una búsqueda propia que reduce en 5 ms el tiempo del arranque 2. El resto de arranques se hereda sin cambios: el 1, 4 y 5 de `sock-heist-tape-v15` y el 3 de `sockrates-v12-4599`. El fichero `NOTICE` fija cada fuente a su revisión exacta y `CREDITS` recoge la atribución completa.

## Capacidades

- Reproducción de acciones grabadas sobre los cinco arranques oficiales de la prueba Microduck Arena 6 m Sock Heist.
- Ejecución determinista: dos medidas en Linux x86_64 con el runner 5 producen los mismos tiempos y la misma traza.
- Consumo mediante ONNX Runtime 1.24.4 en simulación MuJoCo 3.10.0 con numpy 2.4.1.
- No soporta generación de texto, razonamiento, código, matemáticas, visión ni audio.
- No soporta *tool calling*, *function calling* ni razonamiento multi-paso.
- No es multilingüe ni tiene capacidades lingüísticas.
- No es un caminante general ni un controlador válido para un robot físico.

## Casos de uso

- Evaluación comparativa en la Arena: sirve como entrada de referencia con tiempo medio de 4,593 s sobre los cinco arranques, reproducible bit a bit gracias al SHA-256 de la política y a `x86-replay-receipt.json`.
- Reproducción de resultados: el recibo adjunto permite verificar en Linux x86_64 con el runner 5 que los tiempos y la traza coinciden, útil para auditar entradas de la competición.
- Estudio de linaje de modelos derivados: el repositorio documenta en `NOTICE` y `CREDITS` la revisión exacta de cada fuente, lo que facilita analizar cadenas de fusión entre políticas.
- Banco de pruebas de *nearest-row lookup*: la política ejemplifica el enfoque de `a1rb4Ck/microduck-heist` aplicado a una tarea de locomoción simulada, útil para experimentar con variantes de recuperación por vecino más próximo.
- Línea base para búsqueda de hiperparámetros: la mejora de 5 ms en el arranque 2 muestra cómo una búsqueda local sobre una política heredada puede medirse de forma aislada frente al modelo base.
- Docencia sobre licencias en modelos derivados: el caso ilustra el problema de fusionar artefactos cuyos autores no declaran licencia y sin solicitar permiso previo, con la cláusula de "Your Content" de los Términos de Servicio de Hugging Face como única referencia.

## Benchmarks y rendimiento

| Arranque | Tiempo (s) | Origen |
|---|---:|---|
| 1 | 4,460 | alinalabaz `sock-heist-tape-v15`, sin cambios |
| 2 | 4,905 | alinalabaz `sock-heist-tape-v15` (4,910 s) con búsqueda propia (−5 ms) |
| 3 | 4,485 | DenRakEiw `sockrates-v12-4599`, sin cambios |
| 4 | 4,490 | alinalabaz `sock-heist-tape-v15`, sin cambios |
| 5 | 4,625 | alinalabaz `sock-heist-tape-v15`, sin cambios |
| Media | 4,593 | Medida dos veces en Linux x86_64, runner 5 |

Condiciones de medida: Linux x86_64, runner 5 de la Arena, numpy 2.4.1, MuJoCo 3.10.0, ONNX Runtime 1.24.4. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio ocupa 0.0 GB y el artefacto es un ONNX de política, no un modelo de lenguaje.
- GPU recomendadas: no disponibles; la evaluación declarada se realizó en CPU sobre Linux x86_64 con ONNX Runtime 1.24.4.
- Compatibilidad con GPU de consumo: no confirmada en la información disponible.
- Opciones de despliegue: ONNX Runtime 1.24.4 con MuJoCo 3.10.0 y numpy 2.4.1, a través del runner 5 de Microduck Arena. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de artefacto.
- Latencia y rendimiento: tiempos de episodio de 4,460 s a 4,905 s según arranque, con media de 4,593 s; no se proporcionan medidas de *throughput* ni de latencia por paso.

## Comparativa con modelos similares

| Modelo | Rol | Tiempo medio (s) | Licencia | Disponibilidad |
|---|---|---:|---|---|
| jrubiosainz/microduck-sock-heist-relay6-47e36eb0 | Remix por fusión | 4,593 | No disponible | Hugging Face |
| alinalabaz/microduck-sock-heist-tape-v15 | Política base | No disponible (arranque 2: 4,910 s) | No disponible | Hugging Face |
| DenRakEiw/microduck-sockrates-v12-4599 | Política base | No disponible (arranque 3: 4,485 s) | No disponible | Hugging Face |
| a1rb4Ck/microduck-heist | Fuente de la idea de nearest-row lookup | No disponible | No disponible | Hugging Face |

No se dispone de datos de parámetros, contexto ni rendimiento agregado de los modelos comparados en la información proporcionada.

## Limitaciones y advertencias

- Solo simulación: no es un controlador para un robot real y no debe desplegarse en hardware físico.
- No es un caminante general: reproduce acciones grabadas sobre los cinco arranques oficiales y no generaliza fuera de ellos.
- Sesgos conocidos: no disponibles; al ser una política de *replay*, su comportamiento queda limitado a las trayectorias registradas en los modelos fuente.
- Riesgo de alucinación: no aplica como modelo de lenguaje, pero sí existe riesgo de fallo fuera de distribución si se cambian los arranques o el entorno de simulación.
- Limitaciones de contexto e idioma: no aplicables; el modelo no procesa texto.
- Licencias: los modelos fuente no declaran licencia y el autor indica explícitamente que no relicencia su trabajo, amparándose en la cláusula "Your Content" de los Términos de Servicio de Hugging Face. No se solicitó permiso a los autores antes de publicar la entrada; el autor pide que cualquier autor que se oponga abra una discusión en el repositorio.
- Restricciones para uso comercial: no determinables, al no existir licencia declarada.
- Dependencia estricta de versiones: los resultados solo están verificados con runner 5, numpy 2.4.1, MuJoCo 3.10.0 y ONNX Runtime 1.24.4 en Linux x86_64; otras combinaciones no están validadas.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta, creado y actualizado el 26 de diciembre de 2026, lo que indica ausencia de validación por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/jrubiosainz/microduck-sock-heist-relay6-47e36eb0
- Modelo base: https://huggingface.co/alinalabaz/microduck-sock-heist-tape-v15
- Modelo base: https://huggingface.co/DenRakEiw/microduck-sockrates-v12-4599
- Fuente de la idea de nearest-row lookup: https://huggingface.co/a1rb4Ck/microduck-heist
- Ficheros citados en el repositorio: `x86-replay-receipt.json`, `NOTICE`, `CREDITS`
