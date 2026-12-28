# jrubiosainz/microduck-tug-r914-3ee3586d

## Resumen

`jrubiosainz/microduck-tug-r914-3ee3586d`, titulado "tug-r914 search remix", es una política neuronal para el juego Tug of War de Microduck Arena, una competición de simulación gestionada por Pollen Robotics. El autor, jrubiosainz, publica una entrada construida por fusión de veinte modelos base (principalmente de alinalabaz, DenRakEiw, rumezhak, alexhegit y jrubiosainz) y refinada con una búsqueda local de acciones sobre los mejores bouts publicados de cada semilla.

El modelo es un artefacto específico de competición: no es un modelo de lenguaje ni un controlador de robot real, sino una política para un entorno simulado con MuJoCo. Su relevancia es acotada a la comunidad de Microduck Arena, y sirve como ejemplo de práctica de fusión iterativa de políticas y búsqueda de acciones guiada por recompensa dentro de una competición abierta.

El repositorio ocupa 0,0 GB y está etiquetado como `microduck`, `onnx`, `microduck-policy`, `microduck-arena` y `robotics`. La información disponible es la propia model card y los metadatos de Hugging Face; no se han publicado especificaciones arquitectónicas ni benchmarks comparativos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (política neuronal ONNX; no se documenta la topología) |
| Parametros totales | no disponible |
| Parametros activos | no procede (no es MoE) |
| Longitud de contexto | no disponible (entradas de observación por paso de simulación; horizonte no documentado) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no procede (modelo de robótica; no procesa lenguaje natural) |
| Licencia | no disponible (las fuentes declaran licencias heterogéneas; alexhegit Apache-2.0) |
| Formato de pesos | ONNX (library_name: microduck; pipeline: robotics) |

## Arquitectura y entrenamiento

No se documenta la arquitectura de la red (número de capas, dimensiones, función de activación o tipo de red). Lo que sí describe la model card es el procedimiento de construcción: el modelo parte de veinte políticas publicadas por distintos autores (alinalabaz, DenRakEiw, rumezhak, GinDuck, alexhegit y el propio jrubiosainz) combinadas mediante merge, y sobre ese resultado aplica una búsqueda de acciones. Concretamente, cada bout de rating comienza desde el mejor bout publicado para esa semilla; la búsqueda modifica unas pocas acciones cerca del final del bout, lo reejecuta con el código de la Arena y conserva el cambio si la puntuación mejora. Las primeras 26 acciones de cada bout no se tocan.

Los cinco bouts de rating reportados son: seed 1 con 169,71931 cm (parte de `tug-rating-v123` de alinalabaz, 169,71912 cm), seed 2 con 169,23400 cm (parte de `tug-rating-v66`, 169,13251 cm), seed 3 con 169,62749 cm (parte de `tug-rating-v139`, 169,62747 cm), seed 4 con 170,30473 cm (idéntico a `tug-rating-v141`) y seed 5 con 169,32173 cm (idéntico a `tug-rating-v136`, con 95 valores de acción ajustados). La media es 169,641452 cm. Todos los demás bouts, incluidos los de copa, los juega la red de `microduck-tug-cup8-a66-g66-centre`, fine-tuning de alinalabaz sobre `tug-cup7-tug14-search-own` de rumezhak, construido a su vez sobre `songkran-duck-tug14` de DenRakEiw, con un pequeño ajuste de jrubiosainz.

La evidencia de reproducibilidad incluida es el SHA-256 de la política (`3ee3586d187949928296c15054f8c39b23349967576d5402f4ec340f5a4a7405`) y dos procesos Linux x86_64 independientes sobre el runner 5 de la Arena (numpy 2.4.1, MuJoCo 3.10.0, ONNX Runtime 1.24.4) que produjeron los mismos cinco resultados y la misma traza, consultable en `x86-replay-receipt.json`.

## Capacidades

- Ejecución de bouts de Tug of War en Microduck Arena, un entorno simulado con MuJoCo.
- Política de control en espacio de acciones (se mencionan explícitamente ajustes de valores de acción en la búsqueda).
- Fusión de políticas procedentes de múltiples autores mediante merge.
- Reproducibilidad verificada en x86_64 con versiones concretas de numpy, MuJoCo y ONNX Runtime.
- Ejecución sobre ONNX Runtime.
- No ofrece generación de texto, razonamiento lingüístico, código, matemáticas, visión, tool calling, agentes ni capacidades multilingües; es un modelo específico de robótica simulada.
- No es un controlador para un robot real, como advierte explícitamente la model card.

## Casos de uso

- Competición en Microduck Arena: el artefacto está pensado para inscribirse en los bouts de Tug of War de la arena de Pollen Robotics y competir en el ranking por distancia (cm) en cada semilla.
- Reproducción de resultados: el SHA-256 de la política y el `x86-replay-receipt.json` permiten a terceros verificar los cinco resultados con las versiones documentadas de numpy, MuJoCo y ONNX Runtime.
- Punto de partida para búsqueda de acciones: la model card describe el método de ajuste de acciones al final de cada bout; la política resultante sirve como base para nuevas rondas de búsqueda local sobre las primeras 26 acciones intactas.
- Fusión de políticas como experimento metodológico: ofrece un caso concreto de merge de veinte políticas de distintos autores con trazabilidad de contribuciones por bout.
- Referencia para pipelines de evaluación en simulación robótica: el flujo (replay con el código de la Arena, comparación de puntuación, aceptación condicional del cambio) es replicable en otros entornos MuJoCo con evaluación basada en recompensa.
- Estudio de procedencia y licencias en modelos derivados: la model card documenta cada fuente con su revisión en `NOTICE`, lo que permite analizar cómo se combinan artefactos con licencias heterogéneas.

## Benchmarks y rendimiento

La model card no publica benchmarks en el sentido habitual (MMLU, HumanEval, GSM8K, etc.). Reporta resultados de cinco bouts de rating en Microduck Arena, que se reproducen a continuación tal y como aparecen en la fuente:

| Bout de rating | Resultado (cm) | Origen | Añadido por la búsqueda |
|---|---|---|---|
| Seed 1 | 169,71931 | `alinalabaz/microduck-tug-rating-v123` (169,71912 cm) | 0,000197 cm |
| Seed 2 | 169,23400 | `alinalabaz/microduck-tug-rating-v66` (169,13251 cm) | 0,101489 cm |
| Seed 3 | 169,62749 | `alinalabaz/microduck-tug-rating-v139` (169,62747 cm) | 0,000018 cm |
| Seed 4 | 170,30473 | `alinalabaz/microduck-tug-rating-v141` (170,30473 cm) | sin cambios |
| Seed 5 | 169,32173 | `alinalabaz/microduck-tug-rating-v136` (169,32173 cm) | 95 valores de acción ajustados, misma puntuación |
| Media | 169,641452 | — | — |

No se han publicado en la información disponible resultados comparativos frente a otras políticas de la arena distintas de las dos usadas como origen.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio ocupa 0,0 GB, por lo que el modelo es de pequeño tamaño, pero no se documenta el peso real ni la memoria necesaria.
- GPU recomendadas: no disponibles; la evidencia de ejecución se refiere a procesos Linux x86_64 en el runner 5 de la Arena, sin especificar hardware.
- Compatibilidad con GPU de consumo: no disponible; el tamaño del artefacto sugiere que podría ejecutarse en CPU/GPU modesta, pero no hay datos que lo confirmen.
- Opciones de despliegue: ONNX Runtime 1.24.4 junto con numpy 2.4.1 y MuJoCo 3.10.0, tal como se usó en la verificación; no se documentan otras (vLLM, llama.cpp, Ollama, TGI no aplican a este tipo de artefacto).
- Latencia y throughput: no disponibles; la model card no reporta tiempos de inferencia ni de replay.

## Comparativa con modelos similares

| Modelo | Tipo | Resultado de referencia | Licencia | Disponibilidad |
|---|---|---|---|---|
| `jrubiosainz/microduck-tug-r914-3ee3586d` | Política Microduck Arena (ONNX) | Media de 169,641452 cm en 5 bouts de rating | No disponible (fuentes heterogéneas) | Hugging Face, 0 descargas, 0 likes |
| `alinalabaz/microduck-tug-rating-v123` | Política Microduck Arena | Seed 1: 169,71912 cm según la ficha | No disponible | Hugging Face |
| `jrubiosainz/microduck-tug-cup8-a66-g66-centre` | Política Microduck Arena (red de bouts de copa) | No disponible | No disponible | Hugging Face |
| `rumezhak/microduck-tug-cup7-tug14-search-own` | Política Microduck Arena (base de cup8) | No disponible | No disponible | Hugging Face |

La comparación se limita a los modelos citados en la propia model card; no hay datos de rendimiento de la mayoría de ellos ni alternativas fuera de Microduck Arena.

## Limitaciones y advertencias

- El modelo es solo de simulación: la model card advierte explícitamente que no es un controlador para un robot real.
- La búsqueda de acciones solo modifica unas pocas acciones cerca del final de cada bout; las primeras 26 acciones no se modifican.
- El modelo, en general, está compuesto por artefactos de terceros; varias fuentes no declaran licencia y no se relicensan, por lo que el uso comercial queda sin aclarar.
- La model card indica que no se solicitó permiso a los autores antes de publicar la entrada; se ofrece abrir una discusión en el repositorio si alguien objeta.
- No se documenta la arquitectura ni el tamaño, lo que impide estimar coste de inferencia o comportamiento fuera de las condiciones de la Arena.
- La reproducibilidad se verificó con versiones concretas (numpy 2.4.1, MuJoCo 3.10.0, ONNX Runtime 1.24.4) y en el runner 5; diferencias de versión o de hardware podrían alterar los resultados.
- No hay idiomas soportados porque el modelo no procesa lenguaje; cualquier expectativa de capacidades conversacionales o de tool calling no aplica.
- El repositorio tiene 0 descargas y 0 likes y un tamaño declarado de 0,0 GB, lo que sugiere que el artefacto pesa muy poco; conviene comprobar que los pesos están efectivamente subidos antes de reutilizarlo.
- La puntuación reportada (169,641452 cm de media) depende del procedimiento de la Arena y de las semillas concretas; no es una métrica generalizable a otros entornos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jrubiosainz/microduck-tug-r914-3ee3586d
- Microduck Arena (Space): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Modelo base principal: https://huggingface.co/jrubiosainz/microduck-tug-cup8-a66-g66-centre
- Fuente de seed 1: https://huggingface.co/alinalabaz/microduck-tug-rating-v123
- Fuente de seed 2: https://huggingface.co/alinalabaz/microduck-tug-rating-v66
- Fuente de seed 3: https://huggingface.co/alinalabaz/microduck-tug-rating-v139
- Fuente de seed 4: https://huggingface.co/alinalabaz/microduck-tug-rating-v141
- Fuente de seed 5: https://huggingface.co/alinalabaz/microduck-tug-rating-v136
- Base de cup8: https://huggingface.co/rumezhak/microduck-tug-cup7-tug14-search-own
- Base de cup7: https://huggingface.co/DenRakEiw/microduck-songkran-duck-tug14
- Recibo de replay (x86): `x86-replay-receipt.json` (citado en la model card, sin URL directa)
- Avisos de licencias: `NOTICE` (citado en la model card, sin URL directa)
