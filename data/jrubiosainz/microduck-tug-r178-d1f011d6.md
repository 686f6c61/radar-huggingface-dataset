# jrubiosainz/microduck-tug-r178-d1f011d6

## Resumen

`jrubiosainz/microduck-tug-r178-d1f011d6` es una política neuronal entrenada para la prueba de "Tug of War" de la Microduck Arena, un entorno de simulación de robótica basado en MuJoCo y distribuido por Pollen Robotics en Hugging Face Spaces. El modelo no controla un robot real: es una entrada de competición, empaquetada en formato ONNX, diseñada para maximizar la distancia recorrida por un agente en cada episodio simulado.

Lo relevante de esta ficha es que se trata de un *remix* o fusión de modelos: cada uno de los cinco episodios de evaluación ("rating bouts") parte de la mejor política publicada para esa semilla por otros autores (DenRakEiw, alinalabaz y rumezhak) y añade una búsqueda propia que ajusta únicamente unas pocas acciones al final del episodio, conservando las 26 primeras acciones sin cambios. El resultado es una media de 169,009712 cm, con una mejora marginal pero verificable frente a las fuentes.

La arquitectura no se documenta en detalle más allá de su formato ONNX y su librería (`microduck`); el tamaño del repositorio es de 0,0 GB según los metadatos de Hugging Face, coherente con una red de control de inferencia embebida. Licencia no declarada y autoría compartida con atribución a las políticas base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de política para control (no detallada; empaquetada como ONNX) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (política de control por episodio, sin ventana de contexto lingüístico) |
| Tipos de cuantizacion | no disponible (formato ONNX; cuantización no documentada) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible (el autor declara que las fuentes no relicencian; una fuente, de alexhegit, es Apache-2.0) |
| Formato de pesos | ONNX |
| Libreria | microduck |
| Pipeline | robotics |
| SHA-256 de la política | d1f011d6a0787a88806522338f477878fdc614b131743ecd3d25d8297c4e72d1 |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna (capas, dimensiones, tipo de red) de la política. Los metadatos indican que se distribuye como modelo ONNX con la librería `microduck` y que su pipeline es `robotics`. El modelo es una fusión (`base_model_relation: merge`) de 20 modelos base y sus correspondientes variantes merge, entre ellos `DenRakEiw/microduck-git-pull-force-*`, `alinalabaz/microduck-tug-rating-v19..v50`, `rumezhak/microduck-tug-cup7-tug14-search-own`, `alexhegit/microduck-tug-rocm` y `jrubiosainz/microduck-tug-cup7-rocm-*`.

El procedimiento de generación descrito es una búsqueda sobre las acciones: cada episodio parte de la mejor puntuación publicada para esa semilla y el autor ajusta unos pocos valores de acción cerca del final, reproduce el episodio con el código de la Arena y conserva el cambio si mejora la puntuación. Las 26 primeras acciones de cada episodio no se tocan. No se documenta entrenamiento con RLHF, DPO ni refinamiento supervisado; tampoco el número de tokens o episodios de entrenamiento.

## Capacidades

- Control de política en simulación para la prueba "Tug of War" de la Microduck Arena.
- Generación de secuencias de acción por episodio con ajuste fino en el tramo final.
- Reproducibilidad verificada: dos procesos Linux x86_64 independientes (numpy 2.4.1, MuJoCo 3.10.0, ONNX Runtime 1.24.4, runner 5 de la Arena) producen los mismos cinco resultados y la misma traza.
- Salida reproducible frente a la fuente original en las semillas 1, 2, 3, 4 y 5 con mejoras de hasta 0,000495 cm.
- No ofrece generación de texto, razonamiento simbólico, código, matemáticas ni visión: no es un modelo de lenguaje.

## Casos de uso

- Competición en la Microduck Arena: se carga como entrada en el espacio de Hugging Face y compite en la prueba Tug of War contra otras políticas publicadas.
- Evaluación comparativa de políticas: sirve como referencia de puntuación (media 169,009712 cm) frente a modelos base de la misma categoría.
- Reproducción de experimentos de búsqueda: el `x86-replay-receipt.json` permite auditar que los resultados son estables en el runner de la Arena.
- Estudio de estrategias de merge de políticas: la ficha documenta explícitamente qué episodio viene de qué autor y cuánto añade la búsqueda propia.
- Benchmark interno de simuladores: útil para comparar el comportamiento de MuJoCo + ONNX Runtime en distintos entornos.
- Punto de partida para nuevas iteraciones: permite a otros autores partir de los episodios ya mejorados (por ejemplo, el episodio 5 con 168,55801 cm) sin rehacer la búsqueda desde cero.
- Análisis de robustez: comparar la estabilidad de la política al ajustar 12 valores de acción en un episodio concreto.

## Benchmarks y rendimiento

| Semilla | Distancia (cm) | Fuente base | Mejora de la búsqueda propia |
|---|---|---|---|
| 1 | 169,07048 | DenRakEiw `git-pull-force-v17zk-169009` | sin cambios |
| 2 | 169,12692 | DenRakEiw `git-pull-force-v17zj-169009` | +0,000006 cm |
| 3 | 168,82381 | alinalabaz `tug-rating-v23` / DenRakEiw `git-pull-force-v16-169004` | +0,000495 cm |
| 4 | 169,46934 | alinalabaz `tug-rating-v50` | +0,000006 cm |
| 5 | 168,55801 | alinalabaz `tug-rating-v49` | mismo valor; 12 acciones ajustadas |
| Media | 169,009712 | — | — |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K) en la información disponible; no aplican a un modelo de control robótico.

## Requisitos de hardware

- VRAM estimada: no disponible; el tamaño del repositorio es 0,0 GB y se trata de una política ONNX de control.
- GPU recomendadas: no disponible; el autor valida en Linux x86_64 con numpy 2.4.1, MuJoCo 3.10.0 y ONNX Runtime 1.24.4 (runner 5 de la Arena).
- Cabe en GPU consumer: presumiblemente sí, según el tamaño nulo del repositorio, pero no se documenta.
- Opciones de despliegue: ONNX Runtime (1.24.4 verificado), con MuJoCo 3.10.0 como entorno de simulación.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Puntuación Tug of War (cm) | Fuente | Disponibilidad |
|---|---|---|---|
| `jrubiosainz/microduck-tug-r178-d1f011d6` | 169,009712 (media) | DenRakEiw, alinalabaz, rumezhak | Publicado en HF |
| `alinalabaz/microduck-tug-rating-v50` | 169,46933 (episodio 4) | alinalabaz | Publicado en HF |
| `alinalabaz/microduck-tug-rating-v49` | 168,55801 (episodio 5) | alinalabaz | Publicado en HF |
| `DenRakEiw/microduck-git-pull-force-v17zk-169009` | 169,07048 (episodio 1) | DenRakEiw | Publicado en HF |
| `rumezhak/microduck-tug-cup7-tug14-search-own` | no disponible | rumezhak | Publicado en HF |

La comparativa se limita a las políticas participantes en la misma arena; no se dispone de datos sobre otros simuladores de control robótico.

## Limitaciones y advertencias

- El propio autor advierte: "Simulation only" y "Not a controller for a real robot".
- Licencia no declarada: las fuentes de DenRakEiw, alinalabaz y otros autores no declaran licencia; solo la de alexhegit es Apache-2.0. El autor indica que no se relicencia el trabajo ajeno y que no pidió permiso previo a los autores base.
- La mejora sobre las fuentes es marginal (del orden de 10^-6 a 10^-4 cm), por lo que cualquier reclamación de superioridad debe interpretarse con cautela.
- El modelo es una fusión de 20 modelos base; no hay documentación de la arquitectura ni del proceso de entrenamiento detrás.
- Alucinación no aplica directamente, pero sí la falta de trazabilidad de los episodios fuente: el rendimiento depende de la búsqueda previa de otros autores.
- Sin datos sobre sesgos, multilingüismo ni robustez fuera de la Arena.
- En caso de objeción de algún autor base, el autor ofrece el hilo de discusión del repositorio para retirar la entrada.

## Enlaces

- Hugging Face: https://huggingface.co/jrubiosainz/microduck-tug-r178-d1f011d6
- Microduck Arena: https://huggingface.co/spaces/pollen-robotics/microduck-arena
- `jrubiosainz/microduck-tug-cup8-a66-g66-centre`: https://huggingface.co/jrubiosainz/microduck-tug-cup8-a66-g66-centre
- `DenRakEiw/microduck-git-pull-force-v17zk-169009`: https://huggingface.co/DenRakEiw/microduck-git-pull-force-v17zk-169009
- `alinalabaz/microduck-tug-rating-v50`: https://huggingface.co/alinalabaz/microduck-tug-rating-v50
- `alinalabaz/microduck-tug-rating-v49`: https://huggingface.co/alinalabaz/microduck-tug-rating-v49
- `alinalabaz/microduck-tug-rating-v23`: https://huggingface.co/alinalabaz/microduck-tug-rating-v23
- `rumezhak/microduck-tug-cup7-tug14-search-own`: https://huggingface.co/rumezhak/microduck-tug-cup7-tug14-search-own
- `DenRakEiw/microduck-songkran-duck-tug14`: https://huggingface.co/DenRakEiw/microduck-songkran-duck-tug14
- `alexhegit/microduck-tug-rocm`: https://huggingface.co/alexhegit/microduck-tug-rocm
