# jrubiosainz/microduck-tug-r356-1802c567

## Resumen

`jrubiosainz/microduck-tug-r356-1802c567` es una política de control para la competición Tug of War de Microduck Arena, un entorno de simulación de robótica. Lo publica el usuario jrubiosainz y se distribuye en formato ONNX con la librería `microduck`. No es un modelo de lenguaje: no genera texto ni razona en el sentido conversacional, sino que mapea observaciones de la simulación a acciones de control discretas en episodios de «tirar de la cuerda».

El modelo es un *remix* que parte de las mejores políticas publicadas por otros autores (alinalabaz, DenRakEiw, rumezhak, alexhegit, entre otros) y añade una búsqueda propia sobre los últimos pasos de cada episodio. La card reporta una puntuación media de 169,011563 cm en cinco semillas, con mejoras marginales sobre las políticas base de entre 0,000054 cm y 0,001204 cm. Las 26 primeras acciones de cada episodio se mantienen sin cambios.

Es relevante en el contexto del ecosistema Microduck Arena como ejemplo de optimización por búsqueda sobre políticas existentes, con trazabilidad explícita de fuentes y verificación reproducible mediante replay en dos procesos separados. El tamaño del repositorio es de 0,0 GB, por lo que no hay pesos ni datos de arquitectura publicados en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (política neuronal exportada a ONNX; arquitectura interna no documentada) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (política de control, no modelo de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible (los pesos base carecen de licencia declarada; el componente de alexhegit es Apache-2.0) |
| Formato de pesos | ONNX (SHA-256: `1802c567148ab11d33732b2cb25ca8c412262f3daef2ff6398d99f010b5b330b`) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna de la red ni el proceso de entrenamiento. El artefacto distribuido es un fichero ONNX ejecutable en ONNX Runtime 1.24.4 sobre MuJoCo 3.10.0 y NumPy 2.4.1, tal y como se documenta en el `x86-replay-receipt.json` generado en el *runner 5* de la arena.

El método de construcción combina la herencia de políticas de terceros con una búsqueda local propia. Cada *bout* de rating parte del mejor *bout* publicado para esa semilla; la búsqueda propia ajusta un número reducido de valores de acción cerca del final del episodio y conserva el cambio solo si mejora la puntuación al ser reproducido con el código de la arena. En la semilla 5 se ajustaron 25 valores de acción sin variar la puntuación. El resto de *bouts* (incluidos todos los de copa) los juega la red de `microduck-tug-cup8-a66-g66-centre`, un fine-tuning de alinalabaz sobre `rumezhak/tug-cup7-tug14-search-own`, a su vez derivado de `DenRakEiw/songkran-duck-tug14`.

## Capacidades

- Control de política en el entorno de simulación Tug of War de Microduck Arena.
- Mapeo de observaciones de la simulación a acciones discretas de tracción.
- Ejecución reproducible en formato ONNX sobre ONNX Runtime, MuJoCo y NumPy.
- Resultados verificados en cinco semillas de rating con traza idéntica en dos procesos Linux x86_64 independientes.
- No dispone de generación de texto, razonamiento simbólico, código, matemáticas, visión, tool calling, capacidades de agente ni multilingüismo.
- No es un controlador para un robot real; la card lo restringe explícitamente a simulación.

## Casos de uso

- Evaluación de políticas de control en Microduck Arena: se carga el ONNX y se ejecuta en el *runner* de la arena para obtener las puntuaciones de las cinco semillas de rating y las de copa.
- Benchmarking reproducible de políticas de terceros: sirve como línea base de comparación contra las políticas fuente, con métrica de distancia en centímetros y trazabilidad de revisiones en `NOTICE`.
- Investigación sobre búsqueda local en políticas de control: el mecanismo de ajuste de los últimos valores de acción es un caso de estudio concreto (mejoras de entre 0,000054 cm y 0,001204 cm documentadas).
- Verificación de pipelines de despliegue ONNX: el par de procesos de replay con resultado idéntico valida que un flujo de ejecución determinista en CPU es viable con estas dependencias.
- Docencia sobre fusiones y *remixes* de modelos: el repositorio documenta relaciones de `merge` con veinte modelos base y un aviso explícito sobre licencias y atribución.
- Experimentación con entornos MuJoCo: el entorno de la arena permite probar agentes de bajo coste computacional en CPU sin requerir GPU ni modelos de gran tamaño.

## Benchmarks y rendimiento

| Rating bout | Distancia (cm) | Fuente y mejora de la búsqueda propia |
|---|---|---|
| Seed 1 | 169,07264 | Base: DenRakEiw `git-pull-force-v17zs-169009` (169,07144 cm); mejora: +0,001204 cm |
| Seed 2 | 169,13322 | Base: alinalabaz `tug-rating-v66` (169,13251 cm); mejora: +0,000709 cm |
| Seed 3 | 168,82390 | Base: alinalabaz `tug-rating-v69` (168,82384 cm); mejora: +0,000054 cm |
| Seed 4 | 169,47002 | Base: DenRakEiw `git-pull-force-v17zm-169009` (169,46935 cm); mejora: +0,000668 cm |
| Seed 5 | 168,55804 | Base: DenRakEiw `git-pull-force-v17zt-169011` (168,55804 cm); sin mejora, 25 valores de acción ajustados |
| Media | 169,011563 | — |

No se han publicado resultados de benchmarks adicionales en la información disponible.

## Requisitos de hardware

- VRAM: no aplica; la ejecución documentada se realizó en CPU sobre Linux x86_64 con ONNX Runtime 1.24.4.
- GPU recomendadas: no disponible; no se requiere GPU según la evidencia publicada.
- Cabe en cualquier GPU de consumo (y en CPU) siempre que el fichero ONNX no supere su memoria, dato no disponible.
- Opciones de despliegue: ONNX Runtime 1.24.4 con MuJoCo 3.10.0 y NumPy 2.4.1, entorno exacto del *runner 5* de la arena.
- Latencia y throughput: no disponibles; la card no aporta tiempos por episodio ni por paso.

## Comparativa con modelos similares

| Modelo | Dominio | Puntuación media (cm) | Licencia | Disponibilidad |
|---|---|---|---|---|
| `jrubiosainz/microduck-tug-r356-1802c567` | Tug of War (Microduck Arena) | 169,011563 | No disponible (mixta, ver limitaciones) | Hugging Face |
| `DenRakEiw/microduck-git-pull-force-v17zs-169009` | Tug of War | 169,07144 (semilla 1) | No declarada | Hugging Face |
| `alinalabaz/microduck-tug-rating-v66` | Tug of War | 169,13251 (semilla 2) | No declarada | Hugging Face |
| `alinalabaz/microduck-tug-rating-v69` | Tug of War | 168,82384 (semilla 3) | No declarada | Hugging Face |
| `jrubiosainz/microduck-tug-cup8-a66-g66-centre` | Tug of War (copa) | No disponible | No disponible | Hugging Face |

Las comparaciones se limitan a las políticas base citadas por el propio autor, porque son las únicas con puntuación documentada en la información disponible.

## Limitaciones y advertencias

- Exclusivamente para simulación: la card indica expresamente que no es un controlador para un robot real.
- Licencias incompatibles o ausentes: los modelos base de alinalabaz, DenRakEiw, rumezhak y GinDuck no declaran licencia; solo el componente de alexhegit es Apache-2.0. El autor no re-licencia trabajo ajeno y no solicitó permiso a los autores, por lo que el uso comercial del conjunto queda en un estado jurídico incierto.
- Las mejoras aportadas frente a las políticas base son marginales (entre 0,000054 cm y 0,001204 cm; nula en la semilla 5) y dependen de la búsqueda local sobre pasos finales concretos.
- El modelo reutiliza la red de `microduck-tug-cup8-a66-g66-centre` para todos los *bouts* de copa, por lo que su comportamiento fuera de los cinco *bouts* de rating no está documentado de forma independiente.
- No hay parámetros, arquitectura ni hiperparámetros publicados, lo que impide auditar la política o reentrenarla.
- Riesgo de sobreajuste a las semillas y condiciones concretas del *runner 5* (MuJoCo 3.10.0, ONNX Runtime 1.24.4, NumPy 2.4.1); la reproducibilidad fuera de ese entorno no está garantizada.
- El repositorio tiene un tamaño de 0,0 GB, por lo que el fichero ONNX de pesos no parece estar incluido en los metadatos disponibles.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jrubiosainz/microduck-tug-r356-1802c567
- Microduck Arena (Space): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Políticas base citadas: `DenRakEiw/microduck-git-pull-force-v17zs-169009`, `alinalabaz/microduck-tug-rating-v66`, `alinalabaz/microduck-tug-rating-v69`, `DenRakEiw/microduck-git-pull-force-v17zm-169009`, `DenRakEiw/microduck-git-pull-force-v17zt-169011`, `jrubiosainz/microduck-tug-cup8-a66-g66-centre`, `rumezhak/microduck-tug-cup7-tug14-search-own`, `DenRakEiw/microduck-songkran-duck-tug14`, `alexhegit/microduck-tug-rocm`
- No se han encontrado papers, blogs ni repositorios adicionales en la información disponible.
