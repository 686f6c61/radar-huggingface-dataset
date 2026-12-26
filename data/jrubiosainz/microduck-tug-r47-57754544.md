# jrubiosainz/microduck-tug-r47-57754544

## Resumen

`jrubiosainz/microduck-tug-r47-57754544` es una política (policy) neuronal entrenada y evaluada exclusivamente en simulación, publicada por el usuario jrubiosainz como entrada para la competición Microduck Arena de "tug of war", una tarea de robótica donde un robot Microduck debe arrastrar un objeto lo más lejos posible. El modelo no es un controlador válido para un robot físico: la model card indica de forma explícita "Simulation only" y "Not a controller for a real robot".

Se trata de un remix construido por fusión (`base_model_relation: merge`) a partir de 20 modelos publicados por terceros (DenRakEiw, alinalabaz, rumezhak, alexhegit, jrubiosainz), combinados con una búsqueda local del autor que ajusta un pequeño número de acciones al final de cada episodio de evaluación (rating bout). El artefacto se distribuye en formato ONNX dentro de un repositorio de 0,0 GB, con biblioteca `microduck`, pipeline `robotics` y etiquetas asociadas a `microduck-policy`, `microduck-arena` y `onnx`.

La relevancia actual es limitada al ámbito de la competición: el modelo reporta una media de 169,006976 cm sobre cinco episodios semilla de rating, lo que supone pequeñas mejoras sobre los resultados de los que parte (desde 0,000036 cm hasta 0,000489 cm en los casos documentados) y una reproducción verificada en dos procesos Linux x86_64 independientes con numpy 2.4.1, MuJoCo 3.10.0 y ONNX Runtime 1.24.4. No hay datos sobre arquitectura, parámetros, contexto ni idiomas, porque no es un modelo de lenguaje.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (política neuronal en formato ONNX para `microduck`) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no aplica: política robótica, no modelo de lenguaje) |
| Licencia | no disponible en la model card; los fuentes declaran no licencia salvo alexhegit (Apache-2.0) |
| Formato de pesos | ONNX |
| Modelo base | 20 modelos (fusión / merge), entre ellos `jrubiosainz/microduck-tug-cup8-a66-g66-centre`, `alinalabaz/microduck-tug-rating-v41`, `DenRakEiw/microduck-git-pull-force-v17b-169006`, `alinalabaz/microduck-tug-rating-v23`, `rumezhak/microduck-tug-cup7-tug14-search-own`, `alexhegit/microduck-tug-rocm` |
| SHA-256 de la política | `57754544b49385bf2f6add2739586643b859bc698fa3723765d3c86d5ecdf1b1` |
| Tamano del repo | 0,0 GB |
| Tarea | Tug of War (Microduck Arena) |
| Descargas / likes | 0 / 0 |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura de la red más allá de que se exporta a ONNX y se ejecuta con ONNX Runtime 1.24.4 en un entorno MuJoCo 3.10.0. Por los modelos base implicados (políticas para la misma competición) cabe suponer una red pequeña de control, pero no hay datos públicos en la model card sobre número de capas, dimensiones o parámetros.

El proceso de construcción combina dos mecanismos. En primer lugar, una fusión de pesos a partir de los 20 modelos base listados. En segundo lugar, una búsqueda local del autor que modifica un número reducido de valores de acción cerca del final de cada episodio, reejecuta el episodio con el código propio de la Arena y conserva el cambio solo si la puntuación mejora. Las primeras 26 acciones de cada episodio no se tocan. En Seed 2 se ajustaron 146 valores de acción sin modificar la puntuación final.

Los resultados de rating reportados por el autor son: Seed 1 con 169,05822 cm (partiendo de `alinalabaz/tug-rating-v41`, sin cambios), Seed 2 con 169,12675 cm (partiendo de `DenRakEiw/git-pull-force-v17b-169006`, misma puntuación), Seed 3 con 168,82380 cm (+0,000489 cm sobre `alinalabaz/tug-rating-v23`), Seed 4 con 169,46830 cm (+0,000036 cm sobre `DenRakEiw/git-pull-force-v17i-169006`) y Seed 5 con 168,55781 cm (+0,000048 cm sobre `alinalabaz/tug-rating-v38`), para una media de 169,006976 cm. El resto de episodios de competición (cup) los juega la red de `jrubiosainz/microduck-tug-cup8-a66-g66-centre`.

## Capacidades

- Control de una política en simulación para la tarea Microduck Arena Tug of War (arrastre de un objeto).
- Encajan los cambios de acción de los últimos pasos de episodio para maximizar la distancia de arrastre (centímetros).
- Ejecución reproducible en ONNX Runtime sobre Linux x86_64.
- Reproducción verificada en dos procesos independientes con resultados y traza idénticos.
- No tiene generación de texto, razonamiento, código, matemáticas, visión ni capacidades multilingües.
- No tiene soporte de tool calling, function calling ni agentes multi-paso.
- No es un controlador para robots físicos.

## Casos de uso

- Participación en Microduck Arena Tug of War (rating): usar los artefactos ONNX tal cual para competir en los cinco episodios semilla con media de 169,006976 cm.
- Reproducción de resultados de política: ejecutar la política contra MuJoCo 3.10.0 y ONNX Runtime 1.24.4 y comparar con el SHA-256 `57754544...` para verificar integridad de las trazas.
- Estudio de fusión de políticas (model merging): analizar cómo la combinación de 20 políticas y el ajuste local de acciones mejora ligeramente la puntuación de cada base.
- Investigación en búsqueda local de acciones: usar el proceso de ajuste de acciones cercanas al final de episodio como referencia metodológica para optimización de políticas pequeñas.
- Benchmarking de políticas de control en simulación: incluir esta entrada como referencia frente a las políticas base (`tug-rating-v41`, `git-pull-force-v17b`, etc.).
- Análisis de reproductibilidad: comparar recibos de ejecución (`x86-replay-receipt.json`) y verificar consistencia entre entornos.

## Benchmarks y rendimiento

| Episodio | cm | Fuente de partida |
|---|---|---|
| Seed 1 | 169,05822 | alinalabaz `tug-rating-v41` (169,05822 cm) |
| Seed 2 | 169,12675 | DenRakEiw `git-pull-force-v17b-169006` (169,12675 cm) |
| Seed 3 | 168,82380 | alinalabaz `tug-rating-v23` (168,82331 cm) |
| Seed 4 | 169,46830 | DenRakEiw `git-pull-force-v17i-169006` (169,46826 cm) |
| Seed 5 | 168,55781 | alinalabaz `tug-rating-v38` (168,55776 cm) |
| Media | 169,006976 | — |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (tamaño del repo 0,0 GB y modelo ONNX de política pequeña; cabe previsiblemente en CPU, sin cifras oficiales).
- GPU recomendadas: no disponible; la verificación reportada se hizo en Linux x86_64 con numpy 2.4.1, MuJoCo 3.10.0 y ONNX Runtime 1.24.4.
- Cabe en consumer GPU: sí, previsiblemente por tamaño del artefacto, aunque no hay dato oficial de VRAM.
- Opciones de despliegue: ONNX Runtime 1.24.4 sobre MuJoCo 3.10.0; la model card cita ejecución en el runner 5 de la Arena.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Relación | Parámetros | Contexto | Rendimiento (media rating, cm) | Licencia |
|---|---|---|---|---|---|
| `jrubiosainz/microduck-tug-r47-57754544` | Fusión de 20 modelos + búsqueda local | no disponible | no aplica | 169,006976 | no disponible |
| `alinalabaz/microduck-tug-rating-v41` | Fuente de Seed 1 | no disponible | no aplica | 169,05822 (Seed 1) | no disponible |
| `DenRakEiw/microduck-git-pull-force-v17b-169006` | Fuente de Seed 2 | no disponible | no aplica | 169,12675 (Seed 2) | no disponible |
| `DenRakEiw/microduck-git-pull-force-v17i-169006` | Fuente de Seed 4 | no disponible | no aplica | 169,46826 (Seed 4) | no disponible |
| `alinalabaz/microduck-tug-rating-v38` | Fuente de Seed 5 | no disponible | no aplica | 168,55776 (Seed 5) | no disponible |

Las cifras comparadas corresponden a los episodios concretos de cada fuente; no hay una media declarada para las demás políticas en la información disponible.

## Limitaciones y advertencias

- Simulación exclusivamente: no es válido como controlador para un robot físico.
- Sesgos: no disponible (no es un modelo de lenguaje; no hay evaluación de sesgos).
- Riesgo de alucinación: no aplica como tal, pero las puntuaciones dependen de la versión de MuJoCo y ONNX Runtime; cambios de versión pueden alterar resultados.
- Limitación de contexto e idioma: no aplica (no procesa texto ni lenguaje).
- Licencia: la model card indica que los modelos fuente salvo alexhegit (Apache-2.0) no declaran licencia y que su trabajo no se relicencia aquí; el autor no pidió permiso antes de publicar la entrada. Uso comercial sujeto a los términos de cada fuente.
- Requiere los Términos de Servicio de Hugging Face para el contenido subido.
- Integridad: el SHA-256 de la política está publicado (`57754544...`); verificar antes de usar en competición.
- Dependencia de código externo: la evaluación se hizo con el código propio de la Arena; el comportamiento fuera de ese entorno no está garantizado.
- Proceso de búsqueda: los ajustes de acción se aplican solo al final de episodio y no alteran las primeras 26 acciones; las mejoras reportadas son del orden de 0,0005 cm o menos, dentro del ruido numérico.
- Posibles objeciones de los autores fuente: la model card invita a abrir una discusión si algún autor lo solicita.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jrubiosainz/microduck-tug-r47-57754544
- Microduck Arena (Space): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Modelo base destacado: https://huggingface.co/jrubiosainz/microduck-tug-cup8-a66-g66-centre
- Modelos base adicionales: https://huggingface.co/alinalabaz/microduck-tug-rating-v41, https://huggingface.co/DenRakEiw/microduck-git-pull-force-v17b-169006, https://huggingface.co/alinalabaz/microduck-tug-rating-v23, https://huggingface.co/DenRakEiw/microduck-git-pull-force-v16-169004, https://huggingface.co/DenRakEiw/microduck-git-pull-force-v17i-169006, https://huggingface.co/alinalabaz/microduck-tug-rating-v38, https://huggingface.co/alinalabaz/microduck-tug-rating-v22, https://huggingface.co/alinalabaz/microduck-tug-rating-v21, https://huggingface.co/alinalabaz/microduck-tug-rating-v20, https://huggingface.co/DenRakEiw/microduck-git-pull-force-v17-169005, https://huggingface.co/alinalabaz/microduck-tug-cup8, https://huggingface.co/DenRakEiw/microduck-git-pull-force-rating-v2-169002, https://huggingface.co/jrubiosainz/microduck-tug-cup7-rocm-2c9884b2, https://huggingface.co/alinalabaz/microduck-tug-rating-v19, https://huggingface.co/alinalabaz/microduck-tug-rating-v7, https://huggingface.co/rumezhak/microduck-tug-cup7-tug14-search-own, https://huggingface.co/DenRakEiw/microduck-songkran-duck-tug14, https://huggingface.co/jrubiosainz/microduck-tug-cup7-rocm-acf0caaa, https://huggingface.co/alexhegit/microduck-tug-rocm
- Recibo de reproducción: `x86-replay-receipt.json` (en el repositorio del modelo)
- Créditos y licencias: `NOTICE` (en el repositorio del modelo)
