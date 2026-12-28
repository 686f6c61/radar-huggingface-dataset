# jrubiosainz/microduck-tug-r790-5947e9f7

## Resumen

`microduck-tug-r790-5947e9f7` es una política neuronal para robótica simulada publicada por el usuario jrubiosainz dentro del ecosistema Microduck de Pollen Robotics. Se presenta como una entrada para el Microduck Arena, en concreto para la prueba Tug of War, y está pensada exclusivamente para simulación: la propia model card advierte de que no es un controlador para un robot real.

El modelo es un remix construido por fusión de pesos (`base_model_relation: merge`) a partir de veinte políticas publicadas por distintos autores de la comunidad (alinalabaz, DenRakEiw, rumezhak, alexhegit y el propio jrubiosainz). Cada combate de rating parte de la mejor puntuación publicada para su semilla y el autor aplica una búsqueda propia que modifica unas pocas acciones al final del combate, conservando el cambio solo si la puntuación en el simulador del Arena mejora.

Su relevancia es acotada pero ilustrativa: muestra un flujo de trabajo de mejora iterativa de políticas en un entorno de competición abierto, con evidencia reproducible (hash de la política y re-ejecución en dos procesos Linux x86_64 con MuJoCo y ONNX Runtime) y una media declarada de 169,328986 cm en los cinco combates de rating.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No disponible (política neuronal exportada en ONNX; no se documenta la topología) |
| Parámetros totales | No disponible |
| Parámetros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible (política de control en tiempo real, no modelo de lenguaje) |
| Tipos de cuantización | No disponible (los pesos se distribuyen en ONNX) |
| Idiomas soportados | No disponible (no aplica; modelo de robótica) |
| Licencia | No disponible; el autor indica que las fuentes externas no declaran licencia salvo el trabajo de alexhegit, bajo Apache-2.0 |
| Formato de pesos | ONNX |
| Librería | `microduck` |
| Pipeline | `robotics` |
| Tamaño del repositorio | 0,0 GB (según metadatos de Hugging Face) |
| Relación con modelos base | `merge` sobre 20 modelos base |

## Arquitectura y entrenamiento

No se ha documentado la arquitectura interna de la red (capas, número de parámetros ni tipo de módulo). Lo que sí se detalla es el procedimiento de construcción: el modelo es una fusión de políticas preexistentes y una búsqueda local sobre acciones terminales de cada combate. Para cada una de las cinco semillas de rating se parte del mejor resultado publicado por otro autor y se aplican modificaciones puntuales, que se validan reproduciendo el combate con el código del Arena.

De los cinco combates, tres quedan iguales respecto a su fuente (semillas 3, 4 y 5) y dos mejoran (semilla 1: +0,000089 cm sobre `tug-rating-v123`; semilla 2: +0,101483 cm sobre `tug-rating-v66`). El autor indica que las primeras 26 acciones de cada combate nunca se tocan. Los combates de copa (cup) se juegan con la red de `microduck-tug-cup8-a66-g66-centre`, un ajuste fino de alinalabaz sobre `rumezhak/microduck-tug-cup7-tug14-search-own`, a su vez construido sobre `DenRakEiw/microduck-songkran-duck-tug14`. No se documentan datos de entrenamiento, número de tokens, ni uso de RLHF o DPO.

## Capacidades

- Control de política en un entorno robótico simulado de MuJoCo para la prueba de Tug of War del Microduck Arena.
- Inferencia vía ONNX Runtime (la evidencia reproducible se generó con ONNX Runtime 1.24.4 y MuJoCo 3.10.0).
- Reproducibilidad determinista: dos procesos Linux x86_64 separados en el runner 5 del Arena produjeron los mismos cinco resultados y la misma traza.
- Participación en combates de rating (semillas 1 a 5) y en combates de copa mediante la red de `microduck-tug-cup8-a66-g66-centre`.
- No dispone de generación de texto, razonamiento lingüístico, código, matemáticas, visión, audio, tool calling ni capacidades multilingües.

## Casos de uso

- Competición en el Microduck Arena: inscripción directa como política en la prueba Tug of War, con puntuación media declarada de 169,328986 cm en los cinco combates de rating.
- Evaluación de técnicas de fusión de pesos en robótica simulada: el repositorio sirve como referencia de un `merge` de 20 políticas con registro de autoría por semilla.
- Búsqueda local sobre trayectorias de política: el método descrito (modificar acciones finales y validar con el simulador) es replicable para experimentos de optimización de control.
- Reproducción de resultados: útil para verificar pipelines de MuJoCo + ONNX Runtime sobre Linux x86_64, comparando trazas y hashes de política.
- Docencia o divulgación sobre control aprendido en simulación: ejemplo de ciclo iterativo comunidad-competición-mejora con evidencia trazable.
- Auditoría de procedencia de pesos: el archivo `NOTICE` documenta cada fuente con su revisión exacta, lo que facilita estudios de linaje de modelos.
- No es apto para control de robots reales ni para tareas fuera de la simulación del Arena.

## Benchmarks y rendimiento

El único dato de rendimiento publicado es la puntuación media (distancia en centímetros) por semilla:

| Semilla | Resultado (cm) | Fuente del punto de partida | Cambio aportado por este remix |
|---|---|---|---|
| Seed 1 | 169,71921 | alinalabaz `tug-rating-v123` (169,71912 cm) | +0,000089 cm |
| Seed 2 | 169,23399 | alinalabaz `tug-rating-v66` (169,13251 cm) | +0,101483 cm |
| Seed 3 | 168,93792 | jrubiosainz `tug-r613-89c70ab5` | sin cambio |
| Seed 4 | 169,47538 | alinalabaz `tug-rating-v125` | sin cambio |
| Seed 5 | 169,27844 | jrubiosainz `tug-r771-5e8b0edd` | sin cambio |
| **Media** | **169,328986** | — | — |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que el modelo no es un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada: no disponible. El repositorio figura con tamaño 0,0 GB, por lo que la política es muy ligera, pero no se publican cifras de memoria.
- GPU recomendadas: no disponible. La evidencia de ejecución se obtuvo en CPU Linux x86_64 (numpy 2.4.1, MuJoCo 3.10.0, ONNX Runtime 1.24.4).
- Ejecución en GPU de consumo: no disponible como dato explícito; por el formato ONNX y el tamaño reportado, la inferencia en CPU es viable, aunque no se especifica latencia.
- Opciones de despliegue: ONNX Runtime para la inferencia de la política y MuJoCo para la simulación del entorno.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Contexto | Rendimiento declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `jrubiosainz/microduck-tug-r790-5947e9f7` | Política ONNX para Microduck Arena (merge) | No disponible | Media 169,328986 cm en 5 semillas | No disponible (fuentes sin licencia salvo Apache-2.0 de alexhegit) | Hugging Face, repo de 0,0 GB |
| `alinalabaz/microduck-tug-rating-v123` | Política de rating (fuente de Seed 1) | No disponible | 169,71912 cm en Seed 1 | No declarada | Hugging Face |
| `alinalabaz/microduck-tug-rating-v66` | Política de rating (fuente de Seed 2) | No disponible | 169,13251 cm en Seed 2 | No declarada | Hugging Face |
| `jrubiosainz/microduck-tug-cup8-a66-g66-centre` | Política para combates de copa | No disponible | No disponible | No declarada | Hugging Face |

No se dispone de datos de parámetros, contexto ni benchmarks comparables para el resto de políticas de la familia. La comparación se limita a las puntuaciones de rating publicadas por los autores de origen.

## Limitaciones y advertencias

- Solo simulación: la model card advierte explícitamente de que no es un controlador para un robot real.
- Licencias: las fuentes externas no declaran licencia (excepto el trabajo de alexhegit, Apache-2.0). El autor indica que no se ha relicenciado ningún trabajo ajeno y que no se pidió permiso previo a los autores; recomienda abrir una discusión si alguna persona autora se opone.
- Mejora marginal: de las cinco semillas, tres no cambian y la mejora máxima es de 0,101483 cm, por lo que la ganancia frente a las políticas de origen es muy pequeña.
- Alcance reducido: la política está especializada en la prueba Tug of War del Microduck Arena; no se documenta generalización a otras tareas o entornos.
- Procedencia compleja: el linaje incluye 20 modelos base de cinco autores distintos, con fusiones encadenadas que dificultan la atribución y la reproducción completa.
- Sin datos de arquitectura: no se conocen el número de parámetros, la topología ni los requisitos de cómputo, lo que limita la planificación de despliegues.
- No disponible información sobre sesgos, alucinación o comportamiento fuera de distribución, dado que no es un modelo generativo de lenguaje.
- Reproducibilidad dependiente de versiones: la evidencia se generó con versiones concretas (numpy 2.4.1, MuJoCo 3.10.0, ONNX Runtime 1.24.4) y un runner específico; otras versiones podrían alterar los resultados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jrubiosainz/microduck-tug-r790-5947e9f7
- Microduck Arena (Space): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Modelo base principal: https://huggingface.co/jrubiosainz/microduck-tug-cup8-a66-g66-centre
- Fuente de Seed 1: https://huggingface.co/alinalabaz/microduck-tug-rating-v123
- Fuente de Seed 2: https://huggingface.co/alinalabaz/microduck-tug-rating-v66
- Fuente de Seed 3: https://huggingface.co/jrubiosainz/microduck-tug-r613-89c70ab5
- Fuente de Seed 4: https://huggingface.co/alinalabaz/microduck-tug-rating-v125
- Fuente de Seed 5: https://huggingface.co/jrubiosainz/microduck-tug-r771-5e8b0edd
- Linaje de la red de copa: https://huggingface.co/rumezhak/microduck-tug-cup7-tug14-search-own y https://huggingface.co/DenRakEiw/microduck-songkran-duck-tug14
- Fuente con licencia Apache-2.0: https://huggingface.co/alexhegit/microduck-tug-rocm
- Archivos de evidencia mencionados en la model card: `x86-replay-receipt.json` y `NOTICE` (en el propio repositorio)
