# jrubiosainz/microduck-sprint-d28-5b9a2122

## Resumen

`jrubiosainz/microduck-sprint-d28-5b9a2122` es una política de control para robots simulados publicada en Hugging Face bajo el pipeline `robotics` y la librería `microduck`. Se trata de una entrada para la prueba de sprint de 2 metros de la Microduck Arena, no de un controlador para un robot físico. El modelo ejecuta un estilo de carrera concreto (zancada amplia) y está optimizado para las cinco salidas oficiales de esa competición.

Es un remix: combina pesos de `DenRakEiw/microduck-quacktum-leap-v4-0785` y `alinalabaz/microduck-sprint-tape-v5` (ambos derivados a su vez de `dafrost22/rosscomp-shuffle-v1`) con búsqueda propia que mejora en 5 ms uno de los cinco arranques. El resultado es un tiempo medio de 0,784 s en la prueba de 2 m, medido dos veces en Linux x86_64 con el runner oficial (MuJoCo 3.10.0, ONNX Runtime 1.24.4, numpy 2.4.1).

Su relevancia es acotada pero clara: documenta con detalle la trazabilidad de un remix en el ecosistema Microduck (créditos por revisión, recibo de replay reproducible, hash de la política) y muestra el estado del arte de la arena en 2026. No tiene descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política de control para simulación robótica (sin detalles de red publicados); formato ONNX |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica a una política de control) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no aplica) |
| Licencia | no disponible (las fuentes declaran no tener licencia; no se relicencia) |
| Formato de pesos | ONNX |
| Pipeline | robotics |
| Libreria | microduck |
| Modelos base | DenRakEiw/microduck-quacktum-leap-v4-0785, alinalabaz/microduck-sprint-tape-v5 (relación: merge) |
| Tamaño del repo | 0.0 GB (repo vacío o sin pesos visibles) |
| SHA-256 de la política | `5b9a2122dcd27195c93f37255123519d2d197a562176b0e55b1334be5d8377e5` |
| Fecha de creación | 2026-12-26 |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna de la política (tipo de red, capas, dimensión de entrada/salida ni mecanismo de acción). El único detalle técnico mencionado es que la búsqueda más cercana por filas se inspira en `a1rb4Ck/microduck-heist`, lo que sugiere un método de recuperación de acciones por vecino más próximo sobre trazas registradas. El aviso del autor es explícito: «no es un caminante general», sino que «reproduce acciones registradas» en las cinco salidas oficiales.

El entrenamiento consistió en tomar pesos ya publicados (`quacktum-leap-v4-0785`, derivado de `roscomp-shuffle-v1` a través de `sprint-tape-v5`) y aplicar una búsqueda propia sobre el arranque 2, que pasa de 0,790 s a 0,785 s. Los arranques 1, 3, 4 y 5 se dejan sin cambios. No se reportan datos sobre tokens, dataset, RLHF ni DPO, por no tratarse de un modelo de lenguaje. La reproducibilidad se apoya en un recibo `x86-replay-receipt.json` que documenta que dos ejecuciones producen los mismos tiempos y traza.

## Capacidades

- Control de locomoción simulada: ejecuta una política de carrera con zancada amplia en MuJoCo.
- Replay determinista: reproduce acciones registradas sobre las cinco salidas oficiales de la prueba de 2 m.
- Resultados por arranque: 0,785 s / 0,785 s / 0,780 s / 0,790 s / 0,780 s (media 0,784 s).
- Ejecución vía ONNX Runtime 1.24.4 y numpy 2.4.1 sobre Linux x86_64 con el runner 5 de la Microduck Arena.
- Integración en el ecosistema Microduck Arena (pipeline `robotics`, librería `microduck`).
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües o de visión.
- No es un controlador válido para robot real (indicado explícitamente por el autor).

## Casos de uso

- Evaluación comparativa en la Microduck Arena: usar la política como línea base para el sprint de 2 m con el runner 5 y comparar contra futuras entradas usando el recibo de replay.
- Reproducción de resultados de competición: el recibo SHA-256 por revisión y el `x86-replay-receipt.json` permiten verificar la traza desde la política `5b9a2122`.
- Estudio de árboles de derivación en remixes: la tabla de semillas documenta la cadena `rosscomp-shuffle-v1` → `sprint-tape-v5` → `quacktum-leap-v4-0785` → `sprint-d28`, útil para trazar atribución en investigaciones de competiciones de control.
- Benchmark de búsqueda local sobre arranques concretos: replicar la mejora de 5 ms en el arranque 2 sobre la base y comparar con el resto de arranques no modificados.
- Análisis de determinismo de simuladores: ejecutar dos veces con MuJoCo 3.10.0 y ONNX Runtime 1.24.4 para validar igualdad de tiempos y trazas.
- Test de infraestructura de inferencia ONNX: la política sirve como carga ligera para comprobar runner 5 en CI con dependencias fijadas (Python, numpy, MuJoCo, ORT).
- Referencia metodológica sobre licencias en remixes: la sección de créditos ilustra cómo documentar orígenes sin relicenciar cuando las fuentes no declaran licencia.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Arranque 1 | 0,785 s |
| Arranque 2 | 0,785 s (mejorado 5 ms frente a la base de 0,790 s) |
| Arranque 3 | 0,780 s |
| Arranque 4 | 0,790 s |
| Arranque 5 | 0,780 s |
| Media | 0,784 s |
| Prueba | Sprint de 2 m en Microduck Arena, runner 5 |
| Entorno de medida | Linux x86_64, numpy 2.4.1, MuJoCo 3.10.0, ONNX Runtime 1.24.4 |
| Repeticiones | 2 ejecuciones con idénticos tiempos y traza |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; el repo ocupa 0.0 GB, lo que sugiere un artefacto muy pequeño, pero no se publica tamaño de la política.
- GPU recomendadas: no disponible; al ejecutarse con ONNX Runtime sobre MuJoCo, el cuello de botella es la simulación física más que la inferencia.
- GPU de consumo: no confirmado; por tamaño de repo podría caber en cualquier GPU de consumo, incluso ejecutar en CPU, pero no hay mediciones publicadas.
- Opciones de despliegue: ONNX Runtime 1.24.4 con el runner 5 de Microduck Arena y MuJoCo 3.10.0; no se citan vLLM, llama.cpp, Ollama ni TGI (no aplican).
- Latencia y throughput: no disponibles. Solo se reporta la duración de la tarea (0,784 s de media), no latencia por paso ni FPS.

## Comparativa con modelos similares

| Modelo | Relación | Tiempo medio / arranques | Licencia | Disponibilidad |
|---|---|---|---|---|
| jrubiosainz/microduck-sprint-d28-5b9a2122 | Este modelo (remix) | 0,784 s (0,785 / 0,785 / 0,780 / 0,790 / 0,780) | no disponible | HF, 0 descargas |
| DenRakEiw/microduck-quacktum-leap-v4-0785 | Base directa | 0,785 s en arranque 2 de referencia; base de todos los arranques | no disponible | HF |
| alinalabaz/microduck-sprint-tape-v5 | Base transitiva | 0,790 s en arranque 2 | no disponible | HF |
| dafrost22/rosscomp-shuffle-v1 | Origen del estilo y la zancada | 20 ms más rápido que lo publicado antes de él (sin número absoluto en la card) | no disponible | HF |
| a1rb4Ck/microduck-heist | Inspiración metodológica (lookup por vecino más cercano) | no disponible | no disponible | HF |

## Limitaciones y advertencias

- Simulación únicamente: el autor indica explícitamente que no es un controlador para robot real.
- No es un caminante general: reproduce acciones registradas y solo es válido en las cinco salidas oficiales.
- Licencias: todas las fuentes declaran no tener licencia y no se relicencian; el remix no aclara derechos de uso comercial. El autor advierte que no pidió permiso previo a los autores originales.
- Atribución parcial: la mejora propia afecta solo al arranque 2 (5 ms); el resto del rendimiento pertenece a terceros.
- Repo vacío: tamaño de 0.0 GB, sin pesos visibles en la ficha; la política solo es verificable por hash SHA-256 y recibo de replay.
- Sin datos de arquitectura, parámetros ni cuantización: no es posible evaluar coste computacional a partir de la información pública.
- Dependencia estricta del entorno: los resultados solo son válidos con runner 5, MuJoCo 3.10.0, ONNX Runtime 1.24.4 y numpy 2.4.1 en Linux x86_64.
- Sin descargas ni likes en el momento de la ficha: ecosistema de uso muy reducido, sin validación comunitaria.
- Sesgos en el sentido clásico (idioma, género, etc.) no disponibles: el modelo no procesa texto.

## Enlaces

- Hugging Face: https://huggingface.co/jrubiosainz/microduck-sprint-d28-5b9a2122
- Base directa: https://huggingface.co/DenRakEiw/microduck-quacktum-leap-v4-0785
- Base transitiva: https://huggingface.co/alinalabaz/microduck-sprint-tape-v5
- Origen del estilo citado: `dafrost22/rosscomp-shuffle-v1` (referencia nominal; URL no incluida en la información proporcionada)
- Inspiración metodológica: https://huggingface.co/a1rb4Ck/microduck-heist
- Recibo de replay mencionado: `x86-replay-receipt.json` (incluido en el repositorio)
