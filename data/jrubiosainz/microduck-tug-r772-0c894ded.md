# jrubiosainz/microduck-tug-r772-0c894ded

## Resumen

`jrubiosainz/microduck-tug-r772-0c894ded` es una política de control para robots simulados en MuJoCo, publicada como entrada para la competición Microduck Arena en la modalidad Tug of War (tirar de la cuerda). Lo desarrolla el usuario de Hugging Face jrubiosainz y se distribuye en formato ONNX dentro de la librería `microduck`, con pipeline declarado `robotics`. No es un modelo de lenguaje: no genera texto ni razona, sino que produce acciones de control a partir de observaciones del entorno simulado.

El modelo es una mezcla (merge) de 19 políticas previas de distintos autores (alinalabaz, DenRakEiw, rumezhak, alexhegit y el propio jrubiosainz). Sobre esa base, el autor aplica una búsqueda local que modifica unas pocas acciones cerca del final de cada combate y conserva el cambio solo si mejora la puntuación al reproducirlo con el código oficial de la Arena. El resultado son cinco combates de rating con una media de 169,326745 cm.

Su relevancia es acotada: sirve como referencia reproducible y trazable para quien experimente con políticas de robótica simulada en la Arena, con verificación por hash SHA-256 del fichero de política y una réplica determinista en dos procesos Linux x86_64 independientes. La model card advierte explícitamente de que es solo para simulación y no es un controlador para un robot real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (política de control para robótica simulada; no se describe la red) |
| Parametros totales | No disponible |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible (no es un modelo de lenguaje) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (no aplica; salida de acciones de control) |
| Licencia | No disponible (los trabajos de origen, salvo el de alexhegit, no declaran licencia; el autor no relicencia) |
| Formato de pesos | ONNX (fichero de política con SHA-256 `0c894dedcd41f8aa6798238ccac03f4dc33391aea44f5d2fb0b203d7146e5a79`) |

## Arquitectura y entrenamiento

La información disponible no describe la arquitectura interna de la red: no se especifican capas, número de parámetros, tipo de red ni técnicas de entrenamiento. El identificador `tug-r772` y la etiqueta `microduck-policy` indican que es una política de control para la tarea Tug of War de Microduck Arena, ejecutada en MuJoCo.

Lo que sí se documenta es el procedimiento de construcción: el modelo parte de una fusión de 19 políticas publicadas (con relación `merge` respecto a todas ellas) y, para cada uno de los cinco combates de rating, arranca de la mejor política publicada para esa semilla. A continuación una búsqueda local modifica unas pocas acciones cerca del final del combate; el cambio se reproduce con el código de la Arena y se mantiene solo si la puntuación mejora. Las primeras 26 acciones de cada combate no se modifican. Los combates de copa, en cambio, se juegan con la red de `microduck-tug-cup8-a66-g66-centre`, no con la política modificada.

## Capacidades

- Control de política para la tarea Tug of War en el simulador Microduck Arena (entorno MuJoCo).
- Ejecución reproducible y determinista: dos procesos Linux x86_64 separados produjeron los mismos cinco resultados y la misma traza.
- Evaluación mediante puntuación en centímetros y trazabilidad por combate en la arena de rating.
- No dispone de generación de texto, razonamiento, código, matemáticas, visión ni capacidades multilingües.
- No se documenta soporte de tool calling, function calling ni agentes.

## Casos de uso

- Entrada reproductiva en Microduck Arena: sirve para participar en la modalidad Tug of War usando el runner oficial (numpy 2.4.1, MuJoCo 3.10.0, ONNX Runtime 1.24.4), con verificación del hash de la política y la réplica en `x86-replay-receipt.json`.
- Línea base para búsqueda local: otros investigadores pueden partir de estas puntuaciones por semilla (169,71 cm en la semilla 1 hasta 168,94 cm en la semilla 3) y aplicar sus propios métodos de optimización sobre las últimas acciones del combate.
- Análisis de fusiones de políticas: el repositorio documenta 19 fuentes con `base_model_relation: merge`, lo que permite estudiar cómo combinaciones de políticas anteriores afectan a la puntuación en cada semilla.
- Validación de pipelines deterministas de simulación: la doble ejecución con traza idéntica sirve de test de integración para entornos homogéneos de muJoCo y ONNX Runtime.
- Auditoría de procedencia y licencias: el fichero `NOTICE` lista cada fuente con su revisión exacta y se incluye el texto de la licencia Apache-2.0 de alexhegit, lo que facilita comprobar la cadena de autoría.
- Referencia en experimentos de control simulado: permite comparar la contribución marginal del ajuste propio frente a las políticas de origen (por ejemplo, +0,101483 cm en la semilla 2 y +0,709182 cm en la semilla 5).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. Los únicos resultados documentados son las puntuaciones de la Arena en los cinco combates de rating:

| Combate | Puntuación (cm) | Origen | Mejora aportada por la búsqueda |
|---|---|---|---|
| Semilla 1 | 169,71912 | `alinalabaz/microduck-tug-rating-v123` | Sin cambios |
| Semilla 2 | 169,23399 | `alinalabaz/microduck-tug-rating-v66` (169,13251 cm) | +0,101483 cm |
| Semilla 3 | 168,93792 | `jrubiosainz/microduck-tug-r613-89c70ab5` | Sin cambios |
| Semilla 4 | 169,47523 | `alinalabaz/microduck-tug-rating-v123` | Sin cambios |
| Semilla 5 | 169,26747 | `alinalabaz/microduck-tug-rating-v94` (168,55829 cm) | +0,709182 cm |
| Media | 169,326745 | — | — |

## Requisitos de hardware

- No se publican requisitos de VRAM ni de hardware para la inferencia.
- El tamaño del repositorio es de 0,0 GB, lo que sugiere un fichero de pesos muy pequeño; aun así, no se confirma el número de parámetros ni la memoria necesaria.
- El entorno de ejecución verificado es un runner Linux x86_64 con numpy 2.4.1, MuJoCo 3.10.0 y ONNX Runtime 1.24.4; no se especifica GPU.
- Al ser una política ONNX ejecutable con ONNX Runtime en dos procesos separados, es desplegable en CPU; no se documenta despliegue con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de una comparativa técnica completa (parámetros, contexto, licencia) de los modelos de origen, pero sí de sus puntuaciones en la Arena cuando aparecen citadas en la model card.

| Modelo | Categoría | Puntuación en la Arena | Relación con este modelo | Licencia |
|---|---|---|---|---|
| `jrubiosainz/microduck-tug-r772-0c894ded` | Política Tug of War | Media 169,326745 cm (5 combates) | Este modelo | No disponible |
| `alinalabaz/microduck-tug-rating-v123` | Política Tug of War | 169,71912 cm (semilla 1) y 169,47523 cm (semilla 4) | Fuente integrada en el merge | No declarada |
| `alinalabaz/microduck-tug-rating-v66` | Política Tug of War | 169,13251 cm (semilla 2) | Fuente integrada; la búsqueda la supera en 0,101483 cm | No declarada |
| `alinalabaz/microduck-tug-rating-v94` | Política Tug of War | 168,55829 cm (semilla 5) | Fuente integrada; la búsqueda la supera en 0,709182 cm | No declarada |
| `jrubiosainz/microduck-tug-r613-89c70ab5` | Política Tug of War | 168,93792 cm (semilla 3) | Fuente integrada sin cambios | No declarada |

## Limitaciones y advertencias

- Solo para simulación: la model card indica explícitamente que no es un controlador para un robot real.
- Licencia no disponible: salvo alexhegit (Apache-2.0), el resto de fuentes no declara licencia; el autor no relicencia nada y no pidió permiso previo a los autores. Esto bloquea el uso comercial seguro y debe revisarse antes de cualquier explotación en producción.
- Procedencia múltiple con 19 modelos base en relación `merge`: si algún autor muestra objeciones, la model card indica que se abra una discusión en el repositorio.
- Mejoras muy pequeñas: en tres de los cinco combates no hay cambio respecto a la fuente y en los otros dos la ganancia es de 0,101483 cm y 0,709182 cm; la ventaja sobre `tug-rating-v123` (169,71912 cm en la semilla 1) depende de la semilla.
- La búsqueda solo modifica acciones cerca del final del combate; las primeras 26 acciones de cada combate permanecen intactas, por lo que no hay mejora en la estrategia inicial.
- Los combates de copa no usan esta política, sino la red de `microduck-tug-cup8-a66-g66-centre`, de modo que los resultados de rating no garantizan el comportamiento en copa.
- El tamaño del repositorio se reporta como 0,0 GB y las descargas y "likes" son 0 en el momento de la consulta, lo que no permite evaluar adopción.
- No se documentan sesgos, riesgo de alucinación ni límites de idioma, porque el modelo no procesa lenguaje natural.

## Enlaces

- [Repositorio en Hugging Face](https://huggingface.co/jrubiosainz/microduck-tug-r772-0c894ded)
- [Microduck Arena (Space)](https://huggingface.co/spaces/pollen-robotics/microduck-arena)
- [alinalabaz/microduck-tug-rating-v123](https://huggingface.co/alinalabaz/microduck-tug-rating-v123)
- [alinalabaz/microduck-tug-rating-v66](https://huggingface.co/alinalabaz/microduck-tug-rating-v66)
- [alinalabaz/microduck-tug-rating-v94](https://huggingface.co/alinalabaz/microduck-tug-rating-v94)
- [jrubiosainz/microduck-tug-r613-89c70ab5](https://huggingface.co/jrubiosainz/microduck-tug-r613-89c70ab5)
- [jrubiosainz/microduck-tug-cup8-a66-g66-centre](https://huggingface.co/jrubiosainz/microduck-tug-cup8-a66-g66-centre)
- [alinalabaz/microduck-tug-cup8](https://huggingface.co/alinalabaz/microduck-tug-cup8)
- [rumezhak/microduck-tug-cup7-tug14-search-own](https://huggingface.co/rumezhak/microduck-tug-cup7-tug14-search-own)
- [DenRakEiw/microduck-songkran-duck-tug14](https://huggingface.co/DenRakEiw/microduck-songkran-duck-tug14)
- [DenRakEiw/microduck-git-pull-force-v17-169005](https://huggingface.co/DenRakEiw/microduck-git-pull-force-v17-169005)
- [DenRakEiw/microduck-git-pull-force-v16-169004](https://huggingface.co/DenRakEiw/microduck-git-pull-force-v16-169004)
- [DenRakEiw/microduck-git-pull-force-rating-v2-169002](https://huggingface.co/DenRakEiw/microduck-git-pull-force-rating-v2-169002)
- [alexhegit/microduck-tug-rocm](https://huggingface.co/alexhegit/microduck-tug-rocm)
- [jrubiosainz/microduck-tug-cup7-rocm-2c9884b2](https://huggingface.co/jrubiosainz/microduck-tug-cup7-rocm-2c9884b2)
- [jrubiosainz/microduck-tug-cup7-rocm-acf0caaa](https://huggingface.co/jrubiosainz/microduck-tug-cup7-rocm-acf0caaa)
- [alinalabaz/microduck-tug-rating-v7](https://huggingface.co/alinalabaz/microduck-tug-rating-v7)
- [alinalabaz/microduck-tug-rating-v19](https://huggingface.co/alinalabaz/microduck-tug-rating-v19)
- [alinalabaz/microduck-tug-rating-v20](https://huggingface.co/alinalabaz/microduck-tug-rating-v20)
- [alinalabaz/microduck-tug-rating-v21](https://huggingface.co/alinalabaz/microduck-tug-rating-v21)
- [alinalabaz/microduck-tug-rating-v22](https://huggingface.co/alinalabaz/microduck-tug-rating-v22)
