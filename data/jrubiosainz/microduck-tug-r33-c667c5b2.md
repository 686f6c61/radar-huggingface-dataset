# jrubiosainz/microduck-tug-r33-c667c5b2

## Resumen

`jrubiosainz/microduck-tug-r33-c667c5b2` es una política de control entrenada para la prueba de "Tug of War" de la Microduck Arena, un espacio de simulación de robótica alojado en Hugging Face Spaces y gestionado por Pollen Robotics. No es un modelo de lenguaje: es un modelo de robótica para simulación (pipeline `robotics`) que produce acciones de control dentro de un entorno MuJoCo, empaquetado en formato ONNX y publicado con la librería `microduck`.

El modelo es un *remix* por fusión (`base_model_relation: merge`) de hasta 19 políticas publicadas por otros autores en el ecosistema Microduck (alinalabaz, DenRakEiw, rumezhak, alexhegit y el propio jrubiosainz). Cada una de las cinco "rating bouts" (semillas de evaluación) parte de la mejor puntuación publicada para esa semilla y aplica una búsqueda propia que ajusta un puñado de valores de acción al final de la trayectoria. La puntuación media declarada es de 169,006735 cm, con un máximo de 169,46824 cm en la semilla 4.

La relevancia de esta ficha es limitada y muy específica: es una entrada más de un ranking comunitario de simulación, con licencia sin declarar y sin datos de arquitectura, parámetros, contexto o idiomas. Su interés para desarrolladores e investigadores se reduce al ámbito concreto de la evaluación de políticas en la Microduck Arena, y el propio autor advierte explícitamente de que no sirve como controlador para un robot real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (política de control en formato ONNX; librería `microduck`) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; horizonte de episodio de la tarea Tug of War no especificado) |
| Tipos de cuantizacion | no disponible (pesos distribuidos en ONNX) |
| Idiomas soportados | no disponibles (modelo de robótica, sin interfaz de texto) |
| Licencia | no disponible (fuentes con Apache-2.0 y otras sin licencia declarada; el modelo no relicencia el trabajo de terceros) |
| Formato de pesos | ONNX |
| Librería | `microduck` |
| Pipeline | `robotics` |
| Tipo de fusión | merge de 19 políticas base |
| Puntuación media declarada (5 semillas) | 169,006735 cm |
| SHA-256 de la política | `c667c5b22dee76e617766a067022cd446d1e2403de93a388230ab995f78aee53` |
| Descargas / likes | 0 / 0 |
| Tamaño del repositorio | 0,0 GB |
| Fecha de creación | 2026-12-26T16:36:31Z |

## Arquitectura y entrenamiento

No se publica información sobre la arquitectura de red (número de capas, tipo de red, dimensión de observación o de acción). Lo que sí se documenta es el procedimiento de construcción: un *merge* de 19 modelos base, seguido de una búsqueda local sobre los valores de acción. El autor indica que cada bout de evaluación arranca de la mejor puntuación publicada para esa semilla y que su búsqueda modifica solo unas pocas acciones cerca del final del episodio; las primeras 26 acciones de cada bout quedan intactas. Los cambios se conservan únicamente si la repetición sobre el código propio de la Arena arroja una puntuación mayor.

El reparto declarado por semilla es el siguiente:

| Semilla | Puntuación (cm) | Origen y aportación de la búsqueda propia |
|---|---|---|
| 1 | 169,05715 | Parte de `alinalabaz/tug-rating-v31` (169,05715 cm); añade 0,000006 cm |
| 2 | 169,12675 | Parte de `DenRakEiw/git-pull-force-v17b-169006` (169,12675 cm); misma puntuación, 107 valores de acción ajustados |
| 3 | 168,82380 | Parte del bout de `alinalabaz/tug-rating-v23` (168,82331 cm), sobre `DenRakEiw/git-pull-force-v16-169004`; añade 0,000489 cm |
| 4 | 169,46824 | Parte de `DenRakEiw/git-pull-force-v17c-169006` (169,46791 cm); añade 0,000322 cm |
| 5 | 168,55773 | Parte de `alinalabaz/tug-rating-v31` (168,55773 cm); misma puntuación, 8 valores de acción ajustados |

Además, el autor indica que cualquier otro bout —y por tanto todos los bouts de copa— se juega con la red de `jrubiosainz/microduck-tug-cup8-a66-g66-centre`, un *fine-tuning* de alinalabaz sobre `rumezhak/tug-cup7-tug14-search-own`, que a su vez deriva de `DenRakEiw/songkran-duck-tug14`. No se indica que hubiera entrenamiento con refuerzo, RLHF ni DPO, ni datos de entrenamiento, ni número de tokens.

Sobre reproducibilidad: dos procesos independientes de Linux x86_64 en el *runner* 5 de la Arena (numpy 2.4.1, MuJoCo 3.10.0, ONNX Runtime 1.24.4) obtuvieron los mismos cinco resultados y la misma traza, con recibo en `x86-replay-receipt.json`.

## Capacidades

- Control de política para la tarea Tug of War (tirar de la cuerda) en el simulador de la Microduck Arena.
- Generación de trayectorias de acción en formato ONNX, ejecutables con ONNX Runtime.
- Despliegue en entornos Linux x86_64 con numpy y MuJoCo, tal como se ha verificado.
- Participación en las competiciones por semillas y por copa de la Arena.
- Reproducibilidad determinista verificada en dos procesos separados.
- No dispone de generación de texto, razonamiento, código, matemáticas, visión ni capacidades multilingües.
- No dispone de soporte de *tool calling*, agentes ni razonamiento multi-paso; no es un modelo de lenguaje.
- No dispone de modo de razonamiento ni de etiquetas think.

## Casos de uso

- Evaluación de políticas en la Microduck Arena: ejecutar la política sobre el código de la Arena con las cinco semillas de rating para obtener la puntuación media (169,006735 cm) y compararla con otras entradas del ranking.
- Reproducción de resultados: cualquiera de los cinco bouts puede repetirse con el SHA-256 de la política y el recibo `x86-replay-receipt.json` para validar que la puntuación es reproducible en un entorno concreto (numpy 2.4.1, MuJoCo 3.10.0, ONNX Runtime 1.24.4).
- Punto de partida para búsqueda local: las primeras 26 acciones de cada bout son invariantes, por lo que un desarrollador puede centrar el ajuste en la cola del episodio, como ha hecho el autor, y medir la mejora con el evaluador de la Arena.
- Banca de referencia (*baseline*) en competiciones de la modalidad de copa: dado que el autor indica que todos los bouts de copa se juegan con `microduck-tug-cup8-a66-g66-centre`, esta entrada puede servir de referencia comparativa al margen de los bouts de copa.
- Auditoría de linaje de modelos: los 19 modelos base están declarados con `base_model_relation: merge`, lo que permite trazar la ascendencia del modelo (por ejemplo, la cadena `songkran-duck-tug14` → `tug-cup7-tug14-search-own` → `tug-cup8-a66-g66-centre`).
- Estudio de rejugabilidad en simulación: útil para analizar cuánta variación de puntuación puede obtenerse ajustando solo unos pocos valores de acción (en la semilla 2, 107 valores sin mejora de puntuación; en la semilla 1, 0,000006 cm).

## Benchmarks y rendimiento

Los únicos resultados publicados son las puntuaciones de la tarea (en centímetros) sobre las cinco semillas de rating:

| Semilla | Puntuación (cm) | Fuente del bout | Mejora propia (cm) |
|---|---|---|---|
| 1 | 169,05715 | `alinalabaz/tug-rating-v31` | 0,000006 |
| 2 | 169,12675 | `DenRakEiw/git-pull-force-v17b-169006` | 0 (107 acciones ajustadas) |
| 3 | 168,82380 | bout de `alinalabaz/tug-rating-v23` sobre `DenRakEiw/git-pull-force-v16-169004` | 0,000489 |
| 4 | 169,46824 | `DenRakEiw/git-pull-force-v17c-169006` | 0,000322 |
| 5 | 168,55773 | `alinalabaz/tug-rating-v31` | 0 (8 acciones ajustadas) |
| Media | 169,006735 | — | — |

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) porque el modelo no es de lenguaje. Tampoco se han publicado resultados detallados por *runner* en la información disponible.

## Requisitos de hardware

- El tamaño del repositorio es de 0,0 GB y la política es un archivo ONNX, por lo que la inferencia no requiere aceleración GPU; no se publican requisitos de VRAM ni de memoria.
- No se indican GPU recomendadas (A100, H100, RTX 4090, etc.); no disponible.
- No se indica si cabe en GPU de consumo; no disponible, aunque por formato y tamaño del repositorio no se espera dependencia de GPU.
- Despliegue verificado: ONNX Runtime 1.24.4 sobre Linux x86_64, con numpy 2.4.1 y MuJoCo 3.10.0, en el *runner* 5 de la Arena. No se documentan vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a este tipo de modelo.
- Latencia y throughput: no disponibles. El cómputo declarado es la simulación completa de cinco bouts en el *runner* 5, sin tiempos por episodio.

## Comparativa con modelos similares

| Modelo | Tipo | Puntuación media / referencia | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `jrubiosainz/microduck-tug-r33-c667c5b2` | Política ONNX (Tug of War) | 169,006735 cm (5 semillas) | no disponible | no disponible | HF, 0 descargas |
| `alinalabaz/microduck-tug-rating-v31` | Política ONNX | 169,05715 cm (semilla 1) y 168,55773 cm (semilla 5) | no disponible | no disponible | HF |
| `DenRakEiw/microduck-git-pull-force-v17b-169006` | Política ONNX | 169,12675 cm (semilla 2) | no disponible | no disponible | HF |
| `DenRakEiw/microduck-git-pull-force-v17c-169006` | Política ONNX | 169,46791 cm (semilla 4) | no disponible | no disponible | HF |
| `jrubiosainz/microduck-tug-cup8-a66-g66-centre` | Política ONNX (copa) | no se publica puntuación en la información disponible | no disponible | no disponible | HF |
| `alexhegit/microduck-tug-rocm` | Política ONNX | no se publica puntuación en la información disponible | no disponible | Apache-2.0 | HF |

La comparativa se limita a los modelos del mismo ecosistema Microduck citados en la información; no se dispone de modelos equivalentes de otras familias ni de datos de arquitectura o de parámetros que permitan comparación cuantitativa.

## Limitaciones y advertencias

- El autor indica explícitamente: "Simulation only" y "Not a controller for a real robot". No debe utilizarse en hardware físico.
- No hay licencia declarada para el modelo. Varias fuentes no tienen licencia; la única con licencia explícita es la de alexhegit (Apache-2.0, texto incluido). El autor señala que no relicencia el trabajo de terceros y que no pidió permiso antes de publicar, ofreciendo abrir una discusión si algún autor presenta objeción. Riesgo legal en uso comercial o redistribución.
- El modelo puede considerarse un sobreajuste al procedimiento de evaluación: en la semilla 2 se ajustan 107 valores de acción sin mejora de puntuación, y las mejoras propias en las demás semillas son del orden de 10⁻⁶ a 10⁻⁴ cm. El modelo no aporta una política nueva, sino pequeñas modificaciones sobre bouts de terceros.
- Las primeras 26 acciones de cada bout no son obra del autor; la política depende del trabajo de los modelos base y de su disponibilidad.
- No hay información sobre sesgos, alucinación, idiomas ni contexto: no son atributos aplicables a un modelo de estas características, pero tampoco se describe su comportamiento fuera del entorno de la Arena.
- La reproducibilidad verificada se limita a Linux x86_64 con versiones concretas de numpy (2.4.1), MuJoCo (3.10.0) y ONNX Runtime (1.24.4); no se documenta comportamiento en otras plataformas, ni en Windows, macOS o ARM.
- El repositorio tiene 0 descargas y 0 likes; no hay cohorte de uso que respalde las puntuaciones declaradas.

## Enlaces

- Ficha en Hugging Face: https://huggingface.co/jrubiosainz/microduck-tug-r33-c667c5b2
- Entorno de evaluación (Microduck Arena, Pollen Robotics): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Modelo base principal usado para los bouts de copa: https://huggingface.co/jrubiosainz/microduck-tug-cup8-a66-g66-centre
- Modelos base citados en los bouts de rating:
  - https://huggingface.co/alinalabaz/microduck-tug-rating-v31
  - https://huggingface.co/alinalabaz/microduck-tug-rating-v23
  - https://huggingface.co/DenRakEiw/microduck-git-pull-force-v17b-169006
  - https://huggingface.co/DenRakEiw/microduck-git-pull-force-v17c-169006
  - https://huggingface.co/DenRakEiw/microduck-git-pull-force-v16-169004
- Otros modelos base del merge: https://huggingface.co/alexhegit/microduck-tug-rocm, https://huggingface.co/rumezhak/microduck-tug-cup7-tug14-search-own, https://huggingface.co/DenRakEiw/microduck-songkran-duck-tug14, https://huggingface.co/alinalabaz/microduck-tug-cup8
- Recibo de reproducción mencionado en la model card: `x86-replay-receipt.json` (en el repositorio del modelo)
- Lista de créditos y licencias de las fuentes: `NOTICE` (en el repositorio del modelo)
- No se han encontrado papers, blogs ni demos adicionales en la información disponible.
