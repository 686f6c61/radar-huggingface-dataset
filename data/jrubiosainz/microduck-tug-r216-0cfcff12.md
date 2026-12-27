# jrubiosainz/microduck-tug-r216-0cfcff12

## Resumen

`jrubiosainz/microduck-tug-r216-0cfcff12` es una política neuronal para el escenario Tug of War de Microduck Arena, un entorno de simulación de robótica publicado por Pollen Robotics en Hugging Face Spaces. El modelo no controla un robot físico: es una política de control entrenada y evaluada en simulación, pensada para competir en la liga de rating de la arena. Lo publica el usuario `jrubiosainz` como un *remix* que fusiona y ajusta políticas de otros autores de la comunidad (alinalabaz, DenRakEiw, rumezhak, alexhegit), y su particularidad es que cada combate de rating parte del mejor resultado publicado para esa semilla y añade una búsqueda propia que modifica únicamente las acciones cercanas al final del episodio.

El dato más destacable es su puntuación media en los cinco combates de rating: 169,009925 cm, con resultados individuales que van de 168,55801 cm (semilla 5) a 169,46942 cm (semilla 4). El autor documenta que la mejora aportada por su búsqueda respecto a las políticas de partida es muy pequeña, en el orden de milésimas de centímetro, y que las primeras 26 acciones de cada combate no se modifican. Se distribuye como artefacto ONNX de la librería `microduck`, con pesos referenciados por hash SHA-256 y un recibo de repetición en dos procesos Linux x86_64 independientes.

Para desarrolladores e investigadores, el interés de esta ficha es doble: por un lado, muestra un patrón de trabajo colaborativo basado en *merges* encadenados de políticas de robótica en simulación; por otro, expone con claridad las limitaciones de licencia (la mayoría de fuentes no declara licencia) y la ausencia de datos sobre el tamaño y la arquitectura de la red.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política neuronal para control robótico en simulación; detalles de arquitectura no disponibles |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no consta que sea MoE) |
| Longitud de contexto | No aplica (política de control por episodio, no modelo de lenguaje) |
| Tipos de cuantizacion | No disponibles; el artefacto se publica en formato ONNX |
| Idiomas soportados | No disponibles (no es un modelo de lenguaje) |
| Licencia | No disponible; el autor indica que las fuentes heredadas declaran falta de licencia (salvo alexhegit, Apache-2.0) |
| Formato de pesos | ONNX (librería `microduck`), SHA-256 `0cfcff1242bef2a7be27fc7bf91ed7fdc5362b9723f7d8a0a35afd25bc4444c2` |

Datos adicionales relevantes: pipeline `robotics`, tamaño del repositorio 0,0 GB (no se ha publicado el archivo de pesos o no se contabiliza), creado y actualizado el 27 de diciembre de 2026, 0 descargas y 0 likes en el momento de la consulta.

## Arquitectura y entrenamiento

No se publica información sobre la arquitectura interna de la red (capas, número de parámetros, tipo de red o función de pérdida). Lo que sí documenta el autor es el proceso de construcción de la política: es un *merge* (`base_model_relation: merge`) sobre veinte modelos base de la comunidad Microduck, entre ellos `microduck-tug-cup8-a66-g66-centre` (de jrubiosainz), `microduck-git-pull-force-v17zn-169009`, `microduck-git-pull-force-v17zp-169009`, `microduck-git-pull-force-v17zm-169009`, `microduck-git-pull-force-v16-169004`, `microduck-git-pull-force-v17-169005`, `microduck-git-pull-force-rating-v2-169002`, `microduck-tug-rating-v23`, `microduck-tug-rating-v49`, `microduck-tug-rating-v22`, `microduck-tug-rating-v21`, `microduck-tug-rating-v20`, `microduck-tug-rating-v19`, `microduck-tug-rating-v7`, `microduck-tug-cup8`, `microduck-tug-cup7-rocm-2c9884b2`, `microduck-tug-cup7-rocm-acf0caaa`, `microduck-tug-cup7-tug14-search-own`, `microduck-songkran-duck-tug14` y `microduck-tug-rocm`.

El procedimiento de entrenamiento descrito no es un entrenamiento convencional, sino una búsqueda *on-policy* de ajuste fino: cada combate de rating parte del mejor resultado publicado para su semilla, se modifica un pequeño conjunto de acciones cercanas al final del episodio, se reproduce en el código propio de la arena y se conserva la variante si mejora la puntuación. Las primeras 26 acciones de cada combate se mantienen intactas. Las mejoras son del orden de 0,000006 a 0,000495 cm por combate según la tabla del propio autor. No se menciona uso de RLHF, DPO ni ninguna técnica de entrenamiento adicional para el componente que juega el resto de combates (la red de `microduck-tug-cup8-a66-g66-centre`).

## Capacidades

- Control de una política de arrastre (tug of war) en el entorno simulado Microduck Arena.
- Ejecución determinista y reproducible: el autor reporta resultados idénticos en dos procesos Linux x86_64 independientes con numpy 2.4.1, MuJoCo 3.10.0 y ONNX Runtime 1.24.4.
- Uso específico en el escenario de rating de la arena (cinco semillas: 1 a 5).
- Uso en los demás combates a través de la red de `microduck-tug-cup8-a66-g66-centre`, descrita como ajuste fino de alinalabaz sobre rumezhak, construido sobre DenRakEiw.
- No soporta generación de texto, razonamiento, código, matemáticas, visión, tool calling, function calling, agentes, capacidades multilingües, modo *thinking* ni audio.
- No está diseñado como controlador para robot real.

## Casos de uso

- Clasificación y seguimiento en la Microduck Arena: la política puede reproducirse en el runner de la arena (ONNX Runtime más MuJoCo) para verificar la puntuación de 169,009925 cm de media en los cinco combates de rating, con el hash SHA-256 como prueba de integridad.
- Estudio de metodologías de *merge* de políticas: sirve como ejemplo documentado de cómo fusionar veinte checkpoints de autores distintos mediante la relación `merge` y registrar el linaje completo de cada uno.
- Investigación en búsqueda local sobre políticas de control: el autor describe una estrategia de búsqueda que modifica acciones cercanas al final del episodio; puede replicarse y compararse con búsquedas exhaustivas o de gradiente.
- Análisis de reproducibilidad en robótica simulada: el recibo `x86-replay-receipt.json` y el protocolo de dos procesos permiten auditar la estabilidad numérica de la política bajo versiones concretas de numpy, MuJoCo y ONNX Runtime.
- Punto de partida para nuevas entradas en la liga: las semillas 1 a 5 del rating heredan directamente este modelo, de modo que otros autores pueden usarlo como base para su propia búsqueda.
- Auditoría de licencias en modelos derivados de la comunidad: el archivo `NOTICE` del repositorio documenta la revisión exacta de cada fuente y la única licencia declarada (Apache-2.0, de alexhegit), útil como ejemplo de trazabilidad y de riesgos de redistribución.

## Benchmarks y rendimiento

La model card no publica benchmarks comparables con modelos estándar (MMLU, HumanEval, GSM8K, etc.). En su lugar, documenta las puntuaciones del escenario Tug of War de la Arena:

| Combate de rating | Puntuacion (cm) | Fuente base | Aporte de la busqueda propia (cm) |
|---|---|---|---|
| Semilla 1 | 169,07143 | `DenRakEiw/git-pull-force-v17zn-169009` (169,07105 cm) | 0,000381 |
| Semilla 2 | 169,12695 | `DenRakEiw/git-pull-force-v17zp-169009` (169,12695 cm) | Sin cambios |
| Semilla 3 | 168,82381 | `alinalabaz/tug-rating-v23` (168,82331 cm), sobre `DenRakEiw/git-pull-force-v16-169004` | 0,000495 |
| Semilla 4 | 169,46942 | `DenRakEiw/git-pull-force-v17zm-169009` (169,46935 cm) | 0,000072 |
| Semilla 5 | 168,55801 | `alinalabaz/tug-rating-v49` (168,55801 cm) | 0,000006 |
| **Media** | **169,009925** | — | — |

No se han publicado resultados de benchmarks en la informacion disponible mas alla de los datos del escenario anterior.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio indica un tamaño de 0,0 GB y no se detallan los bytes reales de los pesos ONNX. Por el tipo de tarea (política de control para Tug of War) es esperable que la memoria requerida sea muy reducida y que el modelo funcione en CPU.
- GPU recomendadas: no se especifican. El autor ha verificado la ejecución en Linux x86_64 con ONNX Runtime 1.24.4, sin indicar si usó GPU.
- Compatibilidad con GPU de consumo: no disponible; no se documentan pruebas en tarjetas concretas.
- Opciones de despliegue: ONNX Runtime (versión probada 1.24.4) sobre MuJoCo (versión probada 3.10.0) y numpy 2.4.1, dentro del runner de la Microduck Arena. No se documentan vLLM, llama.cpp, Ollama ni TGI, y estos no son aplicables a una política de control.
- Latencia y throughput: no disponibles. Se menciona la ejecución de cinco combates y la generación de un recibo de repetición, pero no se publican tiempos de inferencia ni de episodio.

## Comparativa con modelos similares

No hay datos comparativos publicados más allá de las referencias que aparecen en la propia model card. La tabla siguiente resume los modelos que el autor cita como origen o bases relevantes:

| Modelo | Tipo | Documentación relevante | Licencia | Disponibilidad |
|---|---|---|---|---|
| `jrubiosainz/microduck-tug-r216-0cfcff12` | Política ONNX, merge de 20 bases | Media 169,009925 cm en 5 semillas; SHA-256 y recibo de repetición | No disponible | Pública en Hugging Face (0 descargas) |
| `jrubiosainz/microduck-tug-cup8-a66-g66-centre` | Política base | Ajuste de alinalabaz sobre rumezhak sobre DenRakEiw; juega todos los demás combates | No disponible | Pública |
| `alinalabaz/microduck-tug-rating-v23` | Política base (semilla 3) | 168,82331 cm en la semilla 3 | No disponible | Pública |
| `alinalabaz/microduck-tug-rating-v49` | Política base (semilla 5) | 168,55801 cm en la semilla 5 | No disponible | Pública |
| `alexhegit/microduck-tug-rocm` | Política base | Incluida como fuente; Apache-2.0 | Apache-2.0 | Pública |

No se dispone de comparativas frente a modelos de otras familias, ni de métricas estandarizadas que permitan una comparación rigurosa más allá de los centímetros de arrastre en las cinco semillas documentadas.

## Limitaciones y advertencias

- Solo simulación: la model card avisa explícitamente de que no es un controlador para un robot real.
- Licencias sin definir: salvo alexhegit (Apache-2.0), las fuentes declaradas no tienen licencia y el autor indica que no se han relicenciado ni se ha pedido permiso a los autores; el uso comercial y la redistribución están sujetos a la política de contenido de Hugging Face y al criterio de los autores originales. Cualquier autor puede abrir una discusión en el repositorio para solicitar cambios.
- Trazabilidad: el merge combina 20 modelos base; el `NOTICE` documento las revisiones exactas, pero la arquitectura y los pesos no se describen en detalle.
- Mejora marginal: el aporte de la búsqueda propia es de entre 0,000006 y 0,000495 cm sobre las puntuaciones de partida, por lo que la mayor parte del rendimiento proviene de las políticas heredadas.
- Reproducibilidad dependiente del entorno: los resultados se han verificado con versiones concretas de numpy (2.4.1), MuJoCo (3.10.0) y ONNX Runtime (1.24.4); otras versiones pueden alterar la puntuación.
- Sin datos de parámetros ni de cuantización publicados; no se recomienda asumir un tamaño concreto.
- Ausencia de benchmarks comparables fuera del escenario Tug of War; no se puede evaluar el rendimiento en otras tareas.
- Riesgo de alucinación no aplicable (no es un modelo de lenguaje), pero sí de deriva numérica en la búsqueda y de diferencias de ejecución entre plataformas.
- Cero descargas y cero likes en el momento de la consulta: no hay evidencia comunitaria independiente de uso.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jrubiosainz/microduck-tug-r216-0cfcff12
- Microduck Arena (Space de Pollen Robotics): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Política jugadora del resto de combates: https://huggingface.co/jrubiosainz/microduck-tug-cup8-a66-g66-centre
- Política base de la semilla 3: https://huggingface.co/alinalabaz/microduck-tug-rating-v23
- Política base de la semilla 5: https://huggingface.co/alinalabaz/microduck-tug-rating-v49
- Política base con licencia Apache-2.0: https://huggingface.co/alexhegit/microduck-tug-rocm
