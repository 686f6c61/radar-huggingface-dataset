# jrubiosainz/microduck-tug-r170-e25b6d82

## Resumen

`jrubiosainz/microduck-tug-r170-e25b6d82` es una política de control entrenada por el usuario de Hugging Face jrubiosainz, publicada en formato ONNX y orientada exclusivamente a la simulación dentro de la competición Microduck Arena, en concreto en la modalidad Tug of War. No es un modelo de lenguaje: se trata de una política de robótica que genera acciones de control a partir de observaciones del entorno simulado, con etiqueta de pipeline `robotics` y librería `microduck`.

Su relevancia reside en el resultado obtenido en la arena: una media de 169,009583 cm en las cinco rondas de rating (seeds 1 a 5), partiendo de los mejores bouts publicados por otros autores (alinalabaz, DenRakEiw, rumezhak, GinDuck y alexhegit) y aplicando una búsqueda propia que ajusta únicamente unas pocas acciones cerca del final de cada ronda. Todas las demás rondas, incluidas las de copa, las juega la red de `microduck-tug-cup8-a66-g66-centre`.

El modelo es un remix declarado de 20 modelos base combinados mediante fusión (`base_model_relation: merge`), con evidencia de reproducibilidad: el hash SHA-256 de la política `e25b6d82d80ff2652064f28531590ca633c5ca4bae32996647fd320e43ee338d` produjo los mismos cinco resultados y la misma traza en dos procesos Linux x86_64 independientes sobre el runner 5 de la arena.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (política de control en ONNX para entorno simulado; no se documenta la topología de red) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no se documenta como MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de robótica, sin entrada de texto) |
| Licencia | no disponible (el autor declara que las fuentes distintas de la de alexhegit no declaran licencia; la de alexhegit es Apache-2.0 y se incluye su texto) |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

La información disponible no describe la arquitectura interna de la red (tipo de capas, tamaño, función de activación ni número de parámetros). Lo que sí se documenta es el procedimiento de construcción: el modelo es una fusión (`merge`) de 20 modelos base publicados por distintos autores, entre ellos `DenRakEiw/microduck-git-pull-force-*`, `alinalabaz/microduck-tug-rating-*`, `rumezhak/microduck-tug-cup7-tug14-search-own`, `jrubiosainz/microduck-tug-cup7-rocm-*` y `alexhegit/microduck-tug-rocm`.

El entrenamiento no sigue un esquema de preentrenamiento con RLHF o DPO al uso, sino una búsqueda sobre las acciones de cada ronda: se parte del mejor bout publicado para cada seed, se modifican unas pocas acciones cercanas al final de la ronda, se reproduce con el código propio de la Arena y se conserva el cambio solo si la puntuación mejora. Las primeras 26 acciones de cada ronda quedan intactas.

## Capacidades

- Generación de acciones de control para la tarea Tug of War del Microduck Arena en simulación.
- Política de rating utilizada en las cinco rondas semilla (seeds 1 a 5), con puntuaciones de 169,07; 169,13; 168,82; 169,47 y 168,56 cm respectivamente.
- Política de copa delegada en la red de `microduck-tug-cup8-a66-g66-centre` para todas las demás rondas.
- Reproducibilidad verificada en dos procesos Linux x86_64 independientes con numpy 2.4.1, MuJoCo 3.10.0 y ONNX Runtime 1.24.4.
- No dispone de generación de texto, razonamiento, código, matemáticas, visión, tool calling, soporte de agentes ni capacidades multilingües.
- No es un controlador para un robot real.

## Casos de uso

- Evaluación de políticas en el Microduck Arena: la política puede cargarse en el espacio de la arena para reproducir las rondas de rating y comparar su puntuación media de 169,009583 cm con otras entradas.
- Búsqueda de mejora de bout en bout: el procedimiento de ajuste de acciones tardías es replicable para refinar políticas existentes sin reentrenar la red completa.
- Estudio de metodologías de fusión de políticas ligeras: el modelo sirve como caso práctico de combinación de 20 fuentes con verificación de traza.
- Reproducibilidad de experimentos: el hash SHA-256 y el recibo `x86-replay-receipt.json` permiten auditar que una misma política produce las mismas puntuaciones en entornos controlados.
- Investigación sobre atribución de autoría en fusión de modelos: el campo `NOTICE` documenta cada fuente con su revisión exacta y su régimen de licencia.
- Análisis de sensibilidad en tareas de arrastre simulado: la variación entre seeds (de 168,55801 a 169,46933 cm) ofrece un rango de referencia para medir la robustez de una política.

## Benchmarks y rendimiento

La model card no publica benchmarks estándar (MMLU, HumanEval, GSM8K ni similares). Los únicos resultados cuantitativos son las puntuaciones de las rondas de rating en el Microduck Arena:

| Ronda | Puntuacion (cm) | Punto de partida | Mejora de la busqueda propia |
|---|---|---|---|
| Seed 1 | 169,06990 | alinalabaz `tug-rating-v51` | sin cambios |
| Seed 2 | 169,12687 | DenRakEiw `git-pull-force-v17v-169007` (169,12681) | +0,000060 cm |
| Seed 3 | 168,82381 | alinalabaz `tug-rating-v23` sobre DenRakEiw `git-pull-force-v16-169004` (168,82331) | +0,000495 cm |
| Seed 4 | 169,46933 | DenRakEiw `git-pull-force-v17zh-169009` | sin cambios |
| Seed 5 | 168,55801 | alinalabaz `tug-rating-v49` | 7 valores de acción ajustados, misma puntuación |
| Media | 169,009583 | — | — |

## Requisitos de hardware

- VRAM estimada: no disponible. El tamaño del repositorio se informa como 0.0 GB y no se publica el número de parámetros.
- GPU recomendadas: no disponible.
- Ejecución en GPU de consumo: no disponible.
- Opciones de despliegue: inferencia mediante ONNX Runtime 1.24.4; el entorno de referencia de la arena usa Linux x86_64 con numpy 2.4.1 y MuJoCo 3.10.0.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parameteros | Contexto | Rendimiento (rating Tug of War) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `jrubiosainz/microduck-tug-r170-e25b6d82` | no disponible | no disponible | Media de 169,009583 cm en seeds 1-5 | no disponible | Hugging Face |
| `alinalabaz/microduck-tug-rating-v51` | no disponible | no disponible | Origen de la ronda seed 1 (169,06990 cm) | no disponible | Hugging Face |
| `DenRakEiw/microduck-git-pull-force-v17v-169007` | no disponible | no disponible | Origen de la ronda seed 2 (169,12681 cm) | no disponible | Hugging Face |
| `denraku` `microduck-git-pull-force-v17zh-169009` | no disponible | no disponible | Origen de la ronda seed 4 (169,46933 cm) | no disponible | Hugging Face |

La comparación se limita a las puntuaciones publicadas de las fuentes de cada ronda, ya que no se dispone de tablas comparativas más amplias ni de especificaciones de arquitectura de los modelos implicados.

## Limitaciones y advertencias

- Es un modelo exclusivamente de simulación: no debe usarse como controlador de un robot físico.
- El repositorio tiene un tamaño de 0.0 GB y no se documentan parámetros ni arquitectura, lo que impide estimar costes de inferencia.
- Licencias de terceros sin declarar: solo la obra de alexhegit es Apache-2.0; las demás fuentes no declaran licencia y no se han relicenciado. El autor no contactó con los autores originales antes de publicar; si alguno presenta objeción, pide que se abra una discusión en el repositorio.
- Posibles sesgos: el modelo hereda el comportamiento de las políticas de las que parte, sin análisis independiente de sesgos ni de generalización fuera de los cinco seeds de rating.
- Riesgo de alucinación: no aplica en sentido clásico, pero la política ha sido ajustada con búsqueda sobre un número reducido de acciones y su comportamiento fuera de los escenarios de la arena no está garantizado.
- Limitación de contexto e idioma: no aplica por tipo de modelo; no procesa texto.
- La mejora sobre los bouts originales es marginal en varios casos (0,000060 cm y 0,000495 cm), y en la seed 1 y 4 no hay cambio de puntuación.

## Enlaces

- Repositorio del modelo: https://huggingface.co/jrubiosainz/microduck-tug-r170-e25b6d82
- Microduck Arena: https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Modelo base principal (copa): https://huggingface.co/jrubiosainz/microduck-tug-cup8-a66-g66-centre
- Fuente de la seed 1: https://huggingface.co/alinalabaz/microduck-tug-rating-v51
- Fuente de la seed 2: https://huggingface.co/DenRakEiw/microduck-git-pull-force-v17v-169007
- Fuente de la seed 3: https://huggingface.co/alinalabaz/microduck-tug-rating-v23
- Fuente de la seed 4: https://huggingface.co/DenRakEiw/microduck-git-pull-force-v17zh-169009
- Fuente de la seed 5: https://huggingface.co/alinalabaz/microduck-tug-rating-v49
- Fuente de la copa: https://huggingface.co/rumezhak/microduck-tug-cup7-tug14-search-own
- Fuente de la copa: https://huggingface.co/DenRakEiw/microduck-songkran-duck-tug14
- Fuente con licencia Apache-2.0: https://huggingface.co/alexhegit/microduck-tug-rocm
