# jrubiosainz/microduck-tug-r56-c24e33d8

## Resumen

`jrubiosainz/microduck-tug-r56-c24e33d8` es una política neuronal entrenada para la prueba de Tug of War (tirar de la cuerda) de la Microduck Arena, un entorno de simulación física (MuJoCo) orientado a robots de bajo coste. Lo publica el usuario `jrubiosainz` como entrada de competición: no es un controlador destinado a un robot real, sino una política evaluada exclusivamente en simulación sobre el código del organizador de la Arena.

El modelo es un derivado por fusión (`base_model_relation: merge`) de hasta veinte políticas publicadas por distintos autores de la comunidad de la Arena. La ficha del autor indica que cada combate de rating parte del mejor combate publicado para esa semilla y que, sobre esa base, se aplica una búsqueda propia que modifica únicamente unas pocas acciones cerca del final del combate, conservando el cambio solo si mejora la puntuación al reproducirlo.

La relevancia es acotada pero concreta: se trata de un artefacto de competición en ONNX, con semilla y trazas reproducibles, útil para estudiar optimización de políticas por búsqueda local sobre un benchmark físico reproducible. El rendimiento declarado es de 169,007 cm de media en las cinco semillas de rating.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de política para control robótico; arquitectura concreta no disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (no aplica: política de control, no modelo de lenguaje) |
| Tipos de cuantizacion | no disponible (pesos exportados en ONNX) |
| Idiomas soportados | no disponible (no aplica) |
| Licencia | no disponible; el autor declara que las fuentes no declaran licencia, salvo el trabajo de alexhegit en Apache-2.0 |
| Formato de pesos | ONNX (ejecutado con ONNX Runtime 1.24.4) |

## Arquitectura y entrenamiento

El autor no describe la arquitectura interna de la política. Lo que sí documenta es el proceso de construcción: un *remix* por fusión de veinte políticas de la comunidad (`base_model_relation: merge`), entre ellas las de DenRakEiw (`git-pull-force-v16`, `v17`, `v17b`, `v17i`, `v17m`, `v17n`, `rating-v2`), alinalabaz (`tug-rating-v7` a `v23`, `tug-cup8`), rumezhak (`tug-cup7-tug14-search-own`), alexhegit (`tug-rocm`) y las propias del autor (`tug-cup7-rocm`).

El procedimiento de optimización es una búsqueda local verificada sobre el simulador: cada combate de rating arranca del mejor combate publicado para esa semilla y la búsqueda modifica un pequeño número de valores de acción cerca del final del episodio. El cambio se conserva solo si, al reproducirlo con el código de la Arena, la puntuación mejora. Las primeras 26 acciones de cada combate quedan intactas. Los combates de copa (cup) usan la red de `microduck-tug-cup8-a66-g66-centre`.

## Capacidades

- Control de política en simulación para la tarea de Tug of War de la Microduck Arena.
- Inferencia en formato ONNX, ejecutable con ONNX Runtime 1.24.4 sobre numpy 2.4.1 y MuJoCo 3.10.0.
- Reproducibilidad verificada: dos procesos Linux x86_64 independientes en el runner 5 de la Arena produjeron los mismos cinco resultados y la misma traza, según `x86-replay-receipt.json`.
- Integridad comprobable mediante hash SHA-256 de la política: `c24e33d812e1bc63a3e111089138d926712ee82abe334cadeab398b4b5386680`.
- No hay capacidades de generación de texto, visión, tool calling, agentes ni multilingüismo: no es un modelo de lenguaje.

## Casos de uso

- Reproducción de combates en la Microduck Arena: cargar la política ONNX y ejecutar los cinco seeds de rating con el código del organizador para comprobar la puntuación declarada (169,007 cm de media).
- Investigación en optimización de políticas por búsqueda local: el método de ajustar solo las últimas acciones de un episodio y aceptar el cambio si mejora es un experimento controlado y reproducible sobre una función de recompensa física concreta.
- Comparación de procesos de fusión de modelos: permite contrastar en igualdad de condiciones una política fusionada de veinte fuentes frente a cada fuente individual, usando las mismas semillas.
- Auditoría reproducible de resultados de competición: la combinación de hash SHA-256, traza y fichero `x86-replay-receipt.json` permite verificar que un resultado publicado corresponde exactamente a los pesos publicados.
- Punto de partida para búsquedas posteriores: al documentar qué combate original hereda cada semilla y cuánto añade la búsqueda propia (por ejemplo, +0,000006 cm en el seed 1 o +0,000489 cm en el seed 3), otro participante puede reutilizarlo como base de una iteración posterior.
- Estudios de trazabilidad de datos y atribución: la ficha y el fichero `NOTICE` listan cada fuente con su revisión exacta, lo que sirve como caso de ejemplo de cómo documentar una fusión multi-autor en un modelo derivado.

## Benchmarks y rendimiento

Resultados declarados por el autor para la disciplina Tug of War (distancia en centímetros):

| Semilla | Resultado (cm) | Combate de partida | Aportación de la búsqueda propia |
|---|---|---|---|
| Seed 1 | 169,05825 | `DenRakEiw/git-pull-force-v17m-169006` (169,05825) | +0,000006 cm |
| Seed 2 | 169,12675 | `DenRakEiw/git-pull-force-v17b-169006` (169,12675) | mismas métricas; 146 valores de acción ajustados |
| Seed 3 | 168,82380 | `alinalabaz/tug-rating-v23` (168,82331), búsqueda de alinalabaz sobre `git-pull-force-v16-169004` | +0,000489 cm |
| Seed 4 | 169,46833 | `DenRakEiw/git-pull-force-v17i-169006` (169,46826) | +0,000066 cm |
| Seed 5 | 168,55786 | `DenRakEiw/git-pull-force-v17n-169006` (168,55786) | sin cambios |
| Media | 169,007000 | — | — |

No se han publicado resultados de benchmarks en la información disponible para métricas estándar (MMLU, HumanEval, GSM8K u otras). Todos los datos son ejecuciones en simulación.

## Requisitos de hardware

- El tamaño del repositorio es 0,0 GB (por debajo del umbral de redondeo), lo que indica una política de muy pequeño tamaño; no se declara el número de parámetros ni la VRAM necesaria.
- Las pruebas del autor se ejecutaron en una máquina Linux x86_64, en CPU, con numpy 2.4.1, MuJoCo 3.10.0 y ONNX Runtime 1.24.4; no se documenta el uso de GPU.
- Ejecución mediante ONNX Runtime, incluida la variante CPU; el tag `onnx` está presente en la ficha.
- Opciones de despliegue: carga directa del modelo ONNX con el código de la Microduck Arena; no se documentan vLLM, llama.cpp, Ollama, TGI ni otros servidores de inferencia, que no aplican a esta tarea.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Relación con esta entrada | Licencia | Disponibilidad |
|---|---|---|---|---|
| `alinalabaz/microduck-tug-rating-v23` | Política de la Microduck Arena | Fuente directa del seed 3 (168,82331 cm) | No declarada | Hugging Face |
| `DenRakEiw/microduck-git-pull-force-v17i-169006` | Política de la Microduck Arena | Fuente directa del seed 4 (169,46826 cm) | No declarada | Hugging Face |
| `jrubiosainz/microduck-tug-cup8-a66-g66-centre` | Política de la Microduck Arena | Red usada por esta entrada para los combates de copa | No declarada | Hugging Face |
| `alexhegit/microduck-tug-rocm` | Política de la Microduck Arena | Fuente de la fusión | Apache-2.0 | Hugging Face |
| `rumezhak/microduck-tug-cup7-tug14-search-own` | Política de la Microduck Arena | Ancestro en la cadena de fusión de copa | No declarada | Hugging Face |

No hay en la información disponible modelos de referencia fuera de esta familia de políticas para comparar arquitectura, parámetros o rendimiento.

## Limitaciones y advertencias

- El propio autor advierte: "Simulation only. Not a controller for a real robot." La política no ha sido validada en hardware físico y no debe usarse como controlador real.
- La puntuación es específica de la disciplina Tug of War de la Microduck Arena; no implica comportamiento correcto en otras tareas del entorno ni en otros simuladores.
- Las ganancias obtenidas respecto a las fuentes son marginales (del orden de 10⁻⁶ a 10⁻⁴ cm, o nulas en el seed 5), por lo que la mayor parte del rendimiento procede del trabajo de terceros.
- Licencias: salvo el trabajo de alexhegit (Apache-2.0, con texto incluido), las fuentes no declaran licencia y el autor indica explícitamente que no vuelve a licenciarlas y que no pidió permiso a los autores antes de publicar; para uso comercial de la política debe aclararse primero la situación con cada fuente.
- Riesgo de atribución incompleta si otras fuentes cambian de revisión: el fichero `NOTICE` fija revisiones concretas, pero no se detalla en la información disponible.
- Sin datos de sesgos, alucinación o cobertura idiomática porque no es un modelo de lenguaje.
- El repositorio aparece con 0 descargas y 0 likes, y con 0,0 GB de tamaño declarado; conviene verificar los ficheros reales antes de integrarlo en cualquier flujo automatizado.
- La reproducibilidad declarada se limita a dos procesos x86_64 Linux con versiones concretas del stack (numpy 2.4.1, MuJoCo 3.10.0, ONNX Runtime 1.24.4); no se informa de pruebas en otras arquitecturas ni versiones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jrubiosainz/microduck-tug-r56-c24e33d8
- Microduck Arena (Space de la organización del entorno): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Fuentes citadas en la ficha: https://huggingface.co/DenRakEiw/microduck-git-pull-force-v17m-169006, https://huggingface.co/DenRakEiw/microduck-git-pull-force-v17b-169006, https://huggingface.co/DenRakEiw/microduck-git-pull-force-v16-169004, https://huggingface.co/DenRakEiw/microduck-git-pull-force-v17i-169006, https://huggingface.co/DenRakEiw/microduck-git-pull-force-v17-169005, https://huggingface.co/DenRakEiw/microduck-git-pull-force-v17n-169006, https://huggingface.co/DenRakEiw/microduck-git-pull-force-rating-v2-169002, https://huggingface.co/DenRakEiw/microduck-songkran-duck-tug14
- Fuentes citadas en la ficha (continuación): https://huggingface.co/alinalabaz/microduck-tug-rating-v23, https://huggingface.co/alinalabaz/microduck-tug-rating-v22, https://huggingface.co/alinalabaz/microduck-tug-rating-v21, https://huggingface.co/alinalabaz/microduck-tug-rating-v20, https://huggingface.co/alinalabaz/microduck-tug-rating-v19, https://huggingface.co/alinalabaz/microduck-tug-rating-v7, https://huggingface.co/alinalabaz/microduck-tug-cup8
- Fuentes citadas en la ficha (continuación): https://huggingface.co/rumezhak/microduck-tug-cup7-tug14-search-own, https://huggingface.co/alexhegit/microduck-tug-rocm, https://huggingface.co/jrubiosainz/microduck-tug-cup8-a66-g66-centre, https://huggingface.co/jrubiosainz/microduck-tug-cup7-rocm-2c9884b2, https://huggingface.co/jrubiosainz/microduck-tug-cup7-rocm-acf0caaa
- Ficheros mencionados en la ficha del modelo: `x86-replay-receipt.json`, `NOTICE` (disponibles en el repositorio del modelo)
