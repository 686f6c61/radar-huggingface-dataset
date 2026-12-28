# jrubiosainz/microduck-tug-r721-82a4a025

## Resumen

`microduck-tug-r721-82a4a025` es una política neuronal de simulación para la prueba de Tug of War (tirar de la cuerda) de la Microduck Arena, un espacio de competición de robótica simulado en MuJoCo publicado en Hugging Face Spaces por Pollen Robotics. Lo desarrolla el usuario `jrubiosainz` y se distribuye en formato ONNX dentro de la librería `microduck`, con etiquetas de `microduck-policy`, `microduck-arena` y `robotics`. No es un modelo de lenguaje ni un controlador para un robot físico: la model card indica explícitamente "Simulation only. Not a controller for a real robot."

El modelo es un remix por fusión (`base_model_relation: merge`) construido a partir de 19 políticas publicadas por otros autores de la arena: alinalabaz, DenRakEiw, rumezhak, alexhegit y jrubiosainz. Su valor diferencial es un bucle de búsqueda local sobre los últimos pasos de cada episodio: parte de la mejor puntuación publicada para cada seed, modifica unas pocas acciones al final del combate y conserva el cambio solo si la repetición con el código de la Arena obtiene una distancia mayor.

El resultado declarado es una media de 169,195795 cm en los cinco combates de rating, con una huella de repositorio de 0,0 GB (los pesos ONNX son muy pequeños) y un hash de política SHA-256 incluido para trazabilidad. Es relevante en el contexto de la Microduck Arena porque documenta de forma verificable el linaje de cada episodio, los incrementos obtenidos respecto a las políticas originales y una réplica reproducible en dos procesos Linux x86_64 independientes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de política (policy network) serializada en ONNX; detalles internos no disponibles |
| Parametros totales | no disponible (repositorio de 0.0 GB, pesos ONNX compactos) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (distribución en ONNX) |
| Idiomas soportados | no disponible (no es un modelo de texto) |
| Licencia | no disponible; el card indica que las fuentes de alinalabaz, DenRakEiw, rumezhak y GinDuck no declaran licencia y alexhegit es Apache-2.0, sin relicenciar |
| Formato de pesos | ONNX |
| Libreria | microduck |
| Pipeline | robotics |
| Relacion con modelos base | merge (fusion de 19 politicas) |
| Hash de politica (SHA-256) | 82a4a0256fa9339a531236a73141dcc8dc8b9d8d2e04105415f65efe62ae3146 |

## Arquitectura y entrenamiento

La información disponible no describe la arquitectura interna de la red (capas, número de parámetros, tamaño de entrada o salida). Se sabe que la política se exporta y ejecuta en **ONNX** y que la arena la carga con **ONNX Runtime 1.24.4** sobre **MuJoCo 3.10.0** con **numpy 2.4.1** en Linux x86_64. Los cinco episodios de rating se generan con el mismo modelo; el resto de combates (incluidos los de copa) se juegan con la red de `microduck-tug-cup8-a66-g66-centre`.

El procedimiento de construcción es una fusión (`merge`) de 19 modelos base más un búsqueda local posterior. Cada combate de rating arranca de la mejor puntuación publicada para ese seed y la búsqueda modifica únicamente unas pocas acciones cerca del final del episodio. Las primeras 26 acciones de cada combate no se tocan. La validación declara que dos procesos Linux x86_64 separados en el runner 5 de la Arena obtuvieron los mismos cinco resultados y la misma traza, con recibo en `x86-replay-receipt.json`.

| Combate | cm | Punto de partida | Incremento de la busqueda |
|---|---|---|---|
| Seed 1 | 169.71891 | alinalabaz `tug-rating-v88` (169.19082 cm) | +0.528085 cm |
| Seed 2 | 169.23262 | alinalabaz `tug-rating-v66` (169.13251 cm) | +0.100112 cm |
| Seed 3 | 168.93792 | alinalabaz `tug-rating-v88` (168.93774 cm) | +0.000179 cm |
| Seed 4 | 169.47407 | DenRakEiw `git-pull-force-v17zm-169009` (169.46935 cm) | +0.004715 cm |
| Seed 5 | 168.61546 | alinalabaz `tug-rating-v94` (168.55829 cm) | +0.057173 cm |
| Media | 169.195795 | - | - |

## Capacidades

- Política de control para la simulación de Tug of War de la Microduck Arena.
- Toma de acciones motoras en un entorno MuJoCo; no genera texto ni razonamiento simbólico.
- Inferencia vía ONNX Runtime sobre CPU x86_64 (según la evidencia de reproducción).
- Ejecución determinista y verificable: mismo resultado y misma traza en procesos independientes.
- No incluye tool calling, agentes, capacidades multilingües, visión ni audio (no aplica).
- Linaje y créditos completamente trazados: cada episodio de rating cita su política fuente y el incremento obtenido.
- No apta como controlador de robot real según la propia model card.

## Casos de uso

- **Competición en Microduck Arena (Tug of War):** la política está pensada para enviarse a los combates de rating del espacio de la Arena, donde se mide la distancia alcanzada en centímetros por seed.
- **Reproducción verificable de resultados:** el hash SHA-256 de política y el recibo `x86-replay-receipt.json` permiten reconstruir los cinco episodios y comparar trazas en una granja de CPU; útil para auditar entradas de la Arena.
- **Punto de partida para búsqueda local:** los incrementos por seed (desde +0.000179 cm hasta +0.528085 cm) sirven como referencia para evaluar nuevas técnicas de refinamiento de los últimos pasos de un episodio.
- **Banco de pruebas de entornos MuJoCo para robótica:** sirve para validar instalaciones de MuJoCo 3.10.0 + ONNX Runtime 1.24.4 + numpy 2.4.1 y pipelines de inferencia deterministas.
- **Investigación en fusión de modelos de política:** el merge de 19 políticas base es un caso de estudio concreto para estudiar cómo se combinan checkpoints de refuerzo/evolución en dominios de simulación.
- **Gestión de licencias en proyectos de ML:** el caso ilustra el manejo de fuentes sin licencia declarada, avisos (`NOTICE`) con revisión exacta y créditos explícitos, aplicable a la gobernanza de modelos derivados.

## Benchmarks y rendimiento

No se publican benchmarks estándar de ML (MMLU, HumanEval, GSM8K, etc.). El único indicador es la distancia media en los cinco episodios de rating de la Arena, que se documenta en la sección de arquitectura y entrenamiento: **169,195795 cm** de media, con un máximo de 169,71891 cm (seed 1) y un mínimo de 168,61546 cm (seed 5).

## Requisitos de hardware

- **VRAM estimada:** no disponible. Los pesos se distribuyen en ONNX con un repositorio de 0.0 GB, por lo que se asume ejecución en CPU sin GPU dedicada.
- **GPU recomendadas:** no disponible; no se requiere GPU en el flujo documentado.
- **Ejecución en consumer:** viable en CPU x86_64 (la evidencia se generó en el runner 5 de la Arena en CPU). No se documenta requisito de GPU.
- **Opciones de despliegue:** ONNX Runtime 1.24.4 con MuJoCo 3.10.0 y numpy 2.4.1 en Linux x86_64; integración a través de la librería `microduck` y del espacio Microduck Arena de Pollen Robotics.
- **Latencia y throughput:** no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento en rating | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `jrubiosainz/microduck-tug-r721-82a4a025` | Política ONNX (merge) | no disponible | no aplica | Media 169.195795 cm (5 seeds) | No disponible | Hugging Face |
| `alinalabaz/microduck-tug-rating-v88` | Política de la Arena | no disponible | no aplica | Fuente del seed 1 (169.19082 cm) y del seed 3 (168.93774 cm) | No declara | Hugging Face |
| `DenRakEiw/microduck-git-pull-force-v17zm-169009` | Política de la Arena | no disponible | no aplica | Fuente del seed 4 (169.46935 cm) | No declara | Hugging Face |
| `jrubiosainz/microduck-tug-cup8-a66-g66-centre` | Política de la Arena (tug-cup8) | no disponible | no aplica | No documentado en este card; ejecuta todos los combates de copa | No disponible | Hugging Face |

## Limitaciones y advertencias

- **Simulación exclusivamente:** no es válida como controlador de robot real; la model card lo indica de forma explícita.
- **Licencias no resueltas:** las fuentes de alinalabaz, DenRakEiw, rumezhak y GinDuck no declaran licencia; solo el trabajo de alexhegit es Apache-2.0. Los autores no fueron consultados antes de la publicación, y el card pide abrir una discusión si algún autor objeta. Riesgo relevante para uso comercial o redistribución.
- **Mejoras concentradas en fin de episodio:** las primeras 26 acciones no se modifican y la búsqueda solo afecta a acciones próximas al final; no se ha entrenado la política desde cero.
- **Dependencia del entorno concreto:** los resultados se han obtenido con MuJoCo 3.10.0, ONNX Runtime 1.24.4 y numpy 2.4.1; cambios de versión pueden alterar la traza y la distancia.
- **Sin datos de generalización:** solo hay evidencia de 5 seeds de rating; no se documentan resultados en otros escenarios de la Arena.
- **Sin benchmark estándar de ML:** al no ser un modelo de lenguaje, no tiene métricas como MMLU o HumanEval; la comparación con otras familias de modelos no es aplicable.
- **Riesgo de alucinación y sesgos:** no aplica en el sentido habitual de LLM; no obstante, al ser una fusión de políticas de otros, su comportamiento hereda los sesgos de las fuentes.

## Enlaces

- Hugging Face: https://huggingface.co/jrubiosainz/microduck-tug-r721-82a4a025
- Microduck Arena (Pollen Robotics): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Modelo base principal: https://huggingface.co/jrubiosainz/microduck-tug-cup8-a66-g66-centre
- Modelo base de seed 1 y 3: https://huggingface.co/alinalabaz/microduck-tug-rating-v88
- Modelo base de seed 2: https://huggingface.co/alinalabaz/microduck-tug-rating-v66
- Modelo base de seed 4: https://huggingface.co/DenRakEiw/microduck-git-pull-force-v17zm-169009
- Modelo base de seed 5: https://huggingface.co/alinalabaz/microduck-tug-rating-v94
- Fuente de la política `tug-cup7-search-own`: https://huggingface.co/rumezhak/microduck-tug-cup7-tug14-search-own
- Fuente de la política `songkran-duck-tug14`: https://huggingface.co/DenRakEiw/microduck-songkran-duck-tug14
- Repositorio con licencia Apache-2.0 de la fuente: https://huggingface.co/alexhegit/microduck-tug-rocm
