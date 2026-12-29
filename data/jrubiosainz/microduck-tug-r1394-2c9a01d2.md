# jrubiosainz/microduck-tug-r1394-2c9a01d2

## Resumen

`jrubiosainz/microduck-tug-r1394-2c9a01d2` es una política neuronal de simulación para la competición Tug of War de la Microduck Arena, un entorno de robótica simulada del ecosistema Microduck (Pollen Robotics) distribuido en formato ONNX. El modelo no es un LLM ni un sistema de propósito general: es un controlador entrenado para jugar un juego de tracción en MuJoCo, evaluado en cinco «bouts» con semillas fijas (seed 1 a seed 5) con una media de 169,737567 cm. Lo publica el usuario `jrubiosainz` como *remix* de políticas anteriores.

Su relevancia reside en su metodología de construcción: parte de las mejores políticas publicadas para cada semilla y aplica una búsqueda local que modifica únicamente unas pocas acciones al final de cada bout, revalida en el código de la Arena y conserva el cambio solo si mejora la puntuación. Las 26 primeras acciones de cada bout quedan intactas, una restricción explícita de esta variante.

La ficha destaca un caso poco habitual en modelos open source: la fusión (merge) de veinte políticas base de seis autores distintos, con apenas 0,049436 cm de mejora propia en una de las cinco semillas y resultados idénticos a los originales en las otras cuatro, tal y como declara la propia model card.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Red neuronal de política (policy) exportada a ONNX; arquitectura interna no detallada en la model card |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (formato nativo ONNX) |
| Idiomas soportados | no disponibles (modelo de robótica, no lingüístico) |
| Licencia | no disponible (los componentes de terceros no declaran licencia; el componente de `alexhegit` es Apache-2.0) |
| Formato de pesos | ONNX (`policy.onnx`, SHA-256 `2c9a01d2ad8f25230547761c683285e5981bbc6ab0fc385f561d2e20cbf09808`) |

Datos adicionales verificables: librería `microduck`, pipeline `robotics`, tamaño del repositorio 0,0 GB, tipo de relación con los modelos base: `merge`.

## Arquitectura y entrenamiento

La model card no describe capas, número de parámetros ni hiperparámetros de la red. Lo que sí documenta es el proceso de construcción: se trata de un *merge* de veinte políticas base de seis autores (`alinalabaz`, `DenRakEiw`, `rumezhak`, `jrubiosainz`, `alexhegit` y una mención de agradecimiento a `GinDuck`), y la política resultante se evalúa en el runner 5 de la Microduck Arena con numpy 2.4.1, MuJoCo 3.10.0 y ONNX Runtime 1.24.4 sobre Linux x86_64.

El procedimiento de mejora es una búsqueda local: para cada una de las cinco semillas de rating se parte del mejor bout publicado (de `alinalabaz` o `jrubiosainz`), se modifican unas pocas acciones cerca del final del bout, se reproduce con el código propio de la Arena y se acepta el cambio solo si la puntuación aumenta. Las 26 primeras acciones de cada bout son inmutables. Los bouts de copa utilizan la red de `microduck-tug-cup8-a66-g66-centre`, que a su vez es un ajuste fino de `alinalabaz` sobre `rumezhak/tug-cup7-tug14-search-own`, construido sobre `songkran-duck-tug14` de `DenRakEiw`, con un ajuste menor propio.

## Capacidades

- Control de política en simulación para el juego Tug of War de la Microduck Arena.
- Ejecución de 5 bouts de rating con semillas 1 a 5 y resultados en centímetros: 169,76855; 169,23400; 170,02021; 170,34323 y 169,32185 cm.
- Bouts de copa mediante la red de `microduck-tug-cup8-a66-g66-centre`.
- Reproducibilidad verificada: dos procesos independientes en Linux x86_64 en el runner 5 produjeron los mismos cinco resultados y la misma traza (recibo en `x86-replay-receipt.json`).
- Exportación a ONNX para inferencia con ONNX Runtime.
- No soporta generación de texto, tool calling, agentes, visión ni capacidades multilingües: no es un modelo de lenguaje.

## Casos de uso

- Evaluación de políticas en la Microduck Arena: se carga el ONNX y se ejecuta en el entorno de simulación con las semillas 1 a 5 para reproducir exactamente los 169,737567 cm de media declarados.
- Reproducción de resultados en CI: usando el SHA-256 de la política y las versiones fijadas de numpy, MuJoCo y ONNX Runtime se puede automatizar una regresión que compare la traza con `x86-replay-receipt.json`.
- Investigación sobre búsqueda local en políticas de robótica: sirve como caso base para medir cuánto gana una búsqueda de unos pocos pasos finales frente a una política consolidada (en este caso, +0,049436 cm en una sola semilla).
- Punto de partida para *merges* posteriores: al combinar veinte políticas con `base_model_relation: merge`, es un artefacto útil para estudiar cómo se comporta la agregación de pesos entre autores en un entorno con métrica única.
- Comparación de robustez por semilla: la dispersión entre semillas (169,23400 a 170,34323 cm, unos 1,1 cm) permite caracterizar la varianza del controlador en el entorno.
- Banchmarking de rendimiento de ONNX Runtime: al ser un modelo de 0,0 GB de repo y con runtime especificado, permite medir latencia de inferencia en hardware modesto (detalle no cuantificado en la model card).

## Benchmarks y rendimiento

Resultados declarados en la model card para los cinco bouts de rating:

| Bout | Resultado (cm) | Origen | Aporte de la búsqueda |
|---|---|---|---|
| Seed 1 | 169,76855 | `alinalabaz/tug-rating-v123` (169,71912 cm) | +0,049436 cm |
| Seed 2 | 169,23400 | `jrubiosainz/tug-r806-21fea38e` (169,23400 cm) | sin cambios |
| Seed 3 | 170,02021 | `alinalabaz/tug-rating-v192` (170,02021 cm) | sin cambios |
| Seed 4 | 170,34323 | `jrubiosainz/tug-r1282-178cc43f` (170,34323 cm) | sin cambios |
| Seed 5 | 169,32185 | `alinalabaz/tug-rating-v187` (169,32185 cm) | sin cambios |
| Media | 169,737567 | — | — |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni de otros benchmarks estándar de modelos de lenguaje en la información disponible; el único benchmark es la puntuación en centímetros de la Microduck Arena.

## Requisitos de hardware

- VRAM estimada: no disponible. El repositorio ocupa 0,0 GB, por lo que el artefacto de pesos es muy pequeño, pero la model card no publica el tamaño real de `policy.onnx`.
- GPU recomendadas: no disponibles. El entorno de validación es CPU sobre Linux x86_64 con numpy 2.4.1, MuJoCo 3.10.0 y ONNX Runtime 1.24.4.
- Encaje en GPU de consumo: no documentado; dado el tamaño del repositorio, la inferencia se ha validado sin GPU, pero no hay medición oficial de latencia ni de VRAM.
- Despliegue: ONNX Runtime (versión de referencia 1.24.4) con el código de simulación MuJoCo de la Microduck Arena. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje.
- Latencia y throughput: no disponibles. Existe evidencia de determinismo (dos procesos, mismos resultados y misma traza), no de rendimiento temporal.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Resultado de referencia | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `jrubiosainz/microduck-tug-r1394-2c9a01d2` | no disponible | no disponible | media 169,737567 cm (seeds 1-5) | no disponible | HF, ONNX, 0 descargas y 0 likes |
| `alinalabaz/microduck-tug-rating-v123` | no disponible | no disponible | 169,71912 cm (seed 1) | no disponible | HF |
| `jrubiosainz/microduck-tug-r806-21fea38e` | no disponible | no disponible | 169,23400 cm (seed 2) | no disponible | HF |
| `alinalabaz/microduck-tug-rating-v192` | no disponible | no disponible | 170,02021 cm (seed 3) | no disponible | HF |
| `jrubiosainz/microduck-tug-r1282-178cc43f` | no disponible | no disponible | 170,34323 cm (seed 4) | no disponible | HF |
| `alinalabaz/microduck-tug-rating-v187` | no disponible | no disponible | 169,32185 cm (seed 5) | no disponible | HF |

La comparación relevante es directa: frente a cada política base, esta variante solo supera a la de `alinalabaz/tug-rating-v123` en la seed 1 (+0,049436 cm) y reproduce sin cambios las otras cuatro. Los parámetros y el contexto no son magnitudes aplicables al tipo de artefacto.

## Limitaciones y advertencias

- Uso exclusivamente en simulación: la model card advierte explícitamente de que no es un controlador para un robot real.
- Mejora marginal: solo una de las cinco semillas se beneficia de la búsqueda (+0,049436 cm), y las 26 primeras acciones de cada bout no se modifican por diseño.
- Licencias sin aclarar: los componentes de terceros no declaran licencia, por lo que no se puede asumir permiso de uso comercial; solo el trabajo de `alexhegit` declara Apache-2.0. La model card señala que no se pidió permiso a los autores y remite a discusiones en el repositorio para objeciones.
- Revisión comunitaria nula en el momento de escribir esta ficha: 0 descargas, 0 likes, creado y actualizado el 29 de diciembre de 2026.
- Reproducibilidad dependiente del entorno: los resultados se validaron con numpy 2.4.1, MuJoCo 3.10.0 y ONNX Runtime 1.24.4 en Linux x86_64; otras versiones pueden variar la traza.
- Ausencia de información técnica: no hay datos de arquitectura, parámetros, cuantización, licencia propia ni latencia, lo que impide estimar requisitos de hardware con precisión.
- Efecto de medición por trayectoria: la política se evalúa en una métrica única (centímetros) y con semillas fijas; no hay evidencia publicada de generalización a semillas no vistas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jrubiosainz/microduck-tug-r1394-2c9a01d2
- Microduck Arena (Space de evaluación): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Políticas base citadas, entre otras:
  - https://huggingface.co/alinalabaz/microduck-tug-rating-v123
  - https://huggingface.co/alinalabaz/microduck-tug-rating-v192
  - https://huggingface.co/alinalabaz/microduck-tug-rating-v187
  - https://huggingface.co/jrubiosainz/microduck-tug-r806-21fea38e
  - https://huggingface.co/jrubiosainz/microduck-tug-r1282-178cc43f
  - https://huggingface.co/jrubiosainz/microduck-tug-cup8-a66-g66-centre
  - https://huggingface.co/rumezhak/microduck-tug-cup7-tug14-search-own
  - https://huggingface.co/DenRakEiw/microduck-songkran-duck-tug14
- Evidencia de reproducción: `x86-replay-receipt.json` y fichero `NOTICE` en el propio repositorio, con las revisiones exactas de cada fuente.
