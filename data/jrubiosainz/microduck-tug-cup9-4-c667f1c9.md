# jrubiosainz/microduck-tug-cup9-4-c667f1c9

## Resumen

`jrubiosainz/microduck-tug-cup9-4-c667f1c9` es una política neuronal en formato ONNX publicada por el usuario jrubiosainz para el entorno de simulación Microduck Arena, concretamente para la prueba de Tug of War (tirar de la cuerda). No es un modelo de lenguaje: es una policy de control entrenada y fusionada (merge) a partir de trece modelos base de otros autores del mismo ecosistema (alinalabaz, DenRakEiw, rumezhak y el propio jrubiosainz), orientada a generar secuencias de acciones en un simulador físico MuJoCo.

Su relevancia es acotada pero interesante como caso de estudio: documenta un proceso de búsqueda evolutiva sobre bouts de competición que mejora marginalmente los resultados de los modelos base (hasta +0,4592 cm en uno de los seeds) y verifica la reproducibilidad bit a bit con dos procesos independientes en Linux x86_64. La model card advierte explícitamente de que el modelo es solo para simulación y no sirve como controlador de un robot real.

El modelo ocupa 0,0 GB en el repositorio (pesos muy pequeños), no declara licencia, no declara idiomas y no publica parámetros, contexto ni arquitectura más allá del formato ONNX y la librería `microduck`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de política (policy) en ONNX; arquitectura interna no disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; opera sobre observaciones del simulador) |
| Tipos de cuantizacion | no disponible (se distribuye en ONNX, sin variantes cuantizadas documentadas) |
| Idiomas soportados | no disponible (modelo de robótica, sin capacidades lingüísticas) |
| Licencia | no disponible (las fuentes declaran no tener licencia; este repositorio tampoco la relicencia) |
| Formato de pesos | ONNX (librería `microduck`) |
| Pipeline | robotics |
| Tamaño del repositorio | 0,0 GB |
| Relación con modelos base | merge de 13 modelos base |
| SHA-256 de la política | `c667f1c9844ebde98bb10c10a50848d86f6a3ec0d73df19e3d91dc6847e5ff45` |

## Arquitectura y entrenamiento

La arquitectura concreta (número de capas, dimensiones, función de activación o tipo de red) no está descrita en la información disponible; se sabe que el artefacto es una policy exportada a ONNX y consumida mediante la librería `microduck`, evaluada sobre el entorno Microduck Arena con MuJoCo 3.10.0, numpy 2.4.1 y ONNX Runtime 1.24.4.

El método de obtención es un merge de trece políticas base más una búsqueda local propia. Según la model card, cada bout de rating parte del mejor bout publicado para ese seed y la búsqueda de jrubiosainz modifica unas pocas acciones cerca del final del episodio (las primeras 26 acciones no se tocan), se revalida con el código propio de la Arena y se conserva sólo si mejora la puntuación. El resultado en los cinco seeds de rating es: 169,77598 cm (seed 1, sin cambios), 169,23400 cm (seed 2, sin cambios), 170,02033 cm (seed 3, sin cambios), 170,77109 cm (seed 4, +0,459200 cm) y 169,41121 cm (seed 5, +0,001049 cm), con una media de 169,842521 cm.

Todos los demás bouts -incluidos los de la copa- se juegan con la red de `alinalabaz/microduck-tug-rating-v213` sin modificar. La repetibilidad se comprobó ejecutando dos procesos Linux x86_64 separados en el runner 5 de la Arena, con resultados y traza idénticos, documentados en `x86-replay-receipt.json`.

## Capacidades

- Control de política en simulación física (MuJoCo) para la tarea Tug of War de Microduck Arena.
- Generación de secuencias de acciones en pasos discretos; las primeras 26 acciones de cada bout quedan fijadas.
- Ejecución determinista verificada entre procesos independientes (misma traza y mismos cinco resultados).
- Integración con ONNX Runtime 1.24.4 y la librería `microduck`.
- No dispone de generación de texto, razonamiento, código, matemáticas, visión, audio ni capacidades multilingües.
- No se documenta soporte de tool calling, function calling ni comportamiento de agente multi-paso.

## Casos de uso

- Competición en Microduck Arena (Tug of War): la policy se carga como participante en el espacio `pollen-robotics/microduck-arena` y genera acciones step a step dentro del simulador.
- Estudio de búsqueda evolutiva sobre políticas existentes: el repositorio demuestra un método reproducible de mejora local sobre acciones finales de un bout, útil como plantilla para experimentos de optimización ligera sobre policies de terceros.
- Reproducción de benchmarks de simulación: la policy sirve para reproducir resultados de rating en MuJoCo 3.10.0 y ONNX Runtime 1.24.4 sobre Linux x86_64, con traza y hash de referencia documentados.
- Verificación de determinismo y trazabilidad: integrarla en pipelines de CI de simulación permite comparar trazas de inferencia entre entornos y detectar regresiones.

## Benchmarks y rendimiento

| Bout (seed) | Resultado (cm) | Origen | Mejora aportada |
|---|---|---|---|
| Seed 1 | 169,77598 | `alinalabaz/microduck-tug-rating-v213` | 0 |
| Seed 2 | 169,23400 | `jrubiosainz/microduck-tug-r806-21fea38e` | 0 |
| Seed 3 | 170,02033 | `alinalabaz/microduck-tug-rating-v205` | 0 |
| Seed 4 | 170,77109 | `alinalabaz/microduck-tug-rating-v157` (170,31189) | +0,459200 cm |
| Seed 5 | 169,41121 | `alinalabaz/microduck-tug-rating-v206` (169,41016) | +0,001049 cm |
| Media | 169,842521 | — | — |

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que el modelo no es de lenguaje.

## Requisitos de hardware

- VRAM estimada: no disponible con cifras; el repositorio ocupa 0,0 GB y las policies de este tipo son ligeras, pero no se aporta tamaño de pesos ni memoria de inferencia.
- GPU recomendadas: no disponible; la evidencia publicada corresponde a CPU sobre Linux x86_64 (runner 5) con numpy 2.4.1, MuJoCo 3.10.0 y ONNX Runtime 1.24.4.
- Cabe en GPU consumer: previsiblemente sí por tamaño, pero no hay datos confirmados de VRAM.
- Opciones de despliegue: ONNX Runtime 1.24.4 junto con el entorno MuJoCo 3.10.0 y la librería `microduck`; no se documentan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este artefacto.
- Latencia y throughput: no disponibles; se documenta sólo la reproducibilidad de resultados y traza, no tiempos de ejecución.

## Comparativa con modelos similares

| Modelo | Tipo | Licencia | Mejor resultado de rating documentado | Relación con este modelo |
|---|---|---|---|---|
| `alinalabaz/microduck-tug-rating-v213` | Policy ONNX, tug of war | no disponible | 169,77598 cm en seed 1 (según esta card) | Base principal; juega todos los bouts no de rating |
| `jrubiosainz/microduck-tug-r806-21fea38e` | Policy ONNX, tug of war | no disponible | 169,23400 cm en seed 2 (según esta card) | Base del seed 2 |
| `alinalabaz/microduck-tug-cup8` | Policy ONNX, tug of war | no disponible | no disponible | Base incluida en el merge |
| `alinalabaz/microduck-tug-rating-v157` / `v205` / `v206` | Policies ONNX, tug of war | no disponible | 170,31189 / 170,02033 / 169,41016 cm respectivamente | Bases de los seeds 4, 3 y 5 |

Todos los comparables comparten categoría (políticas de Tug of War en Microduck Arena) y ninguno declara licencia; no se dispone de datos de parámetros ni de contexto para ninguno de ellos.

## Limitaciones y advertencias

- Uso exclusivamente en simulación: la model card indica expresamente que no es un controlador para un robot real.
- Licencia no disponible: las fuentes no declaran licencia y este repositorio no relicencia el trabajo de terceros; el uso comercial queda sin cobertura legal clara y existen dudas sobre la redistribución de los pesos base.
- Riesgo de alucinación: no aplica en sentido lingüístico, pero sí existe riesgo de fallo de política fuera de la distribución del simulador o de los seeds evaluados.
- Contexto e idioma: no aplica; el modelo no procesa lenguaje.
- Atribución incompleta: el merge procede de trece políticas de alinalabaz, DenRakEiw, rumezhak y jrubiosainz, y la card reconoce que no se pidió permiso previo a los autores; si alguno objeta, el repositorio deberá retirarse.
- Mejora marginal: de los cinco seeds, tres no presentan cambio y uno mejora sólo 0,001049 cm, por lo que el hecho diferencial del modelo es muy pequeño.
- La mayor parte de la competición (todos los bouts de copa) no utiliza esta red, sino la de `alinalabaz/microduck-tug-rating-v213`, lo que limita el alcance real del modelo.
- Reproducibilidad acotada al stack documentado (Linux x86_64, numpy 2.4.1, MuJoCo 3.10.0, ONNX Runtime 1.24.4); no se garantiza comportamiento idéntico en otras versiones.
- Repositorio sin descargas ni likes en el momento de la consulta, lo que implica ausencia de validación externa independiente.

## Enlaces

- Hugging Face: https://huggingface.co/jrubiosainz/microduck-tug-cup9-4-c667f1c9
- Microduck Arena (space): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Modelo base principal (alinalabaz/microduck-tug-rating-v213): https://huggingface.co/alinalabaz/microduck-tug-rating-v213
- Modelo base (jrubiosainz/microduck-tug-r806-21fea38e): https://huggingface.co/jrubiosainz/microduck-tug-r806-21fea38e
