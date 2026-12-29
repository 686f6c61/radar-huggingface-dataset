# jrubiosainz/microduck-tug-r1523-b5d148de

## Resumen

`jrubiosainz/microduck-tug-r1523-b5d148de` es una política de control entrenada para la prueba de Tug of War de la Microduck Arena, un entorno de simulación gestionado por Pollen Robotics en el que redes neuronales compiten por arrastrar un objeto el mayor número de centímetros posible. El modelo pertenece a la librería `microduck`, se distribuye en formato ONNX y está etiquetado con el pipeline `robotics`. No es un controlador para un robot físico: el propio autor lo restringe explicitamente a simulación.

Se trata de un remix construido por agregación de políticas previas. Las cinco rondas de rating que utiliza el modelo parten de las mejores rondas publicadas por otros autores —entre ellas `alinalabaz/microduck-tug-rating-v213`, `jrubiosainz/microduck-tug-r806-21fea38e` y `alinalabaz/microduck-tug-rating-v157`— y sobre ellas el autor aplica una búsqueda propia que modifica únicamente las últimas acciones de cada ronda, dejando intactas las 26 primeras. El resultado medio de las cinco rondas es de 169,841305 cm.

Su relevancia es acotada pero concreta: sirve como referencia reproducible de cómo se combinan, mediante fusión de pesos y búsqueda de acciones, políticas publicadas de forma independiente en un mismo entorno, con verificación en dos procesos separados sobre el runner de la Arena. La ficha técnica está incompleta en muchos apartados porque el autor no publica parámetros, contexto, licencia ni benchmark adicionales.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No disponible en la model card. Se distribuye como política ONNX para la librería `microduck` |
| Parámetros totales | No disponible |
| Parámetros activos | No aplica / no disponible |
| Longitud de contexto | No aplica (política de control robótico, no un modelo de lengua) |
| Tipos de cuantización | No disponible. El artefacto publicado es ONNX; no se documentan otras cuantizaciones |
| Idiomas soportados | No aplica / no disponible. El flujo de datos no es texto libre |
| Licencia | No declarada en la model card. Las fuentes que no la declaran no se relicensionan; `alexhegit` es Apache-2.0 y su texto se incluye |
| Formato de pesos | ONNX (política en ejecución para el runner de Microduck Arena) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna de la red. Lo que sí detalla es el procedimiento de construcción: este modelo es un merge (tag `base_model_relation: merge`) sobre veinte políticas como fuente, entre ellas variantes de `alinalabaz/microduck-tug-rating-*`, `DenRakEiw/microduck-git-pull-force-*` y `jrubiosainz/microduck-tug-cup7-rocm-*`. Para las cinco rondas de rating, el autor parte de la mejor ronda publicada por cada semilla, la reproduce con el código de la Arena y lanza una búsqueda local que altera algunas acciones al final del episodio; mantiene el cambio solo si la puntuación resultante es mayor. Las 26 primeras acciones de cada ronda no se modifican. Las rondas de copa, por su parte, se juegan con la red de `microduck-tug-cup8-a66-g66-centre`, un ajuste fino de `alinalabaz` sobre `rumezhak/tug-cup7-tug14-search-own` que a su vez desciende de `DenRakEiw/songkran-duck-tug14`.

No se describe en la slice de información recibida el corpus de entrenamiento original, el número de tokens, ni si hubo RLHF o DPO. Tampoco hay datos sobre mecanismos como decodificación especulativa, atención lineal o arquitecturas híbridas. La única trazabilidad técnica explícita es la firma del artefacto: SHA-256 de la política `b5d148deae2625b35ed13250f0f1e863bb72d4a412476e63fc74e7f713692bcb`.

## Capacidades

- Control de un agente en el simulador Tug of War de la Microduck Arena, en cinco semillas o rondas de rating.
- Ejecución determinista en el runner de la Arena: dos procesos separados en Linux x86_64 (numpy 2.4.1, MuJoCo 3.10.0, ONNX Runtime 1.24.4) dieron los mismos cinco resultados y la misma traza, según `x86-replay-receipt.json`.
- Inferencia mediante ONNX Runtime, lo que permite cargar el artefacto fuera de la librería original si se reproducen las entradas esperadas del entorno.
- Específico para el entorno publicado; no hay evidencias de capacidades fuera de ese juego.
- No se mencionan capacidades de generación de texto, visión, tool calling, multi-step reasoning, thinking mode ni audio en la información proporcionada.

## Casos de uso

- Reproducción fiel de una ronda de la Arena: cargar el ONNX y ejecutar el runner de MuJoCo con la semilla correspondiente para verificar que la puntuación llega a 169,8 cm, usando el `.json` de replay como referencia de traza.
- Investigación de métodos de fusión: comparar esta política contra las fuentes con las que se construye (`alinalabaz/tug-rating-v213`, `jrubiosainz/tug-r806-21fea38e`, `alinalabaz/tug-rating-v205`, `alinalabaz/tug-rating-v157`, `alinalabaz/tug-rating-v206`) y aislar la contribución de la búsqueda local al final del episodio.
- Línea base para búsqueda de acciones: los autores pueden reutilizar el procedimiento de "mejor ronda publicada por semilla + búsqueda local de las últimas acciones" como plantilla para mejorar sus propias políticas.
- Estudio de robustez entre semillas: las cinco rondas documentadas tienen puntuaciones entre 169,23400 y 170,76606 cm, lo que permite analizar la varianza del controlador frente a cambios de semilla.
- Integración en un sistema de competición: el formato ONNX permite incorporar el modelo como participante en torneos ejecutados con ONNX Runtime sin depender de la librería Python `microduck`.
- Análisis de herencia de políticas: se puede rastrear el linaje completo desde `DenRakEiw/songkran-duck-tug14` hasta este modelo y comprobar si las mejoras son aditivas o se diluyen al mezclar veinte fuentes.
- Documentación para un ejercicio de reproducibilidad: la publicación incluye el hash SHA-256, el fichero `NOTICE` con las revisiones exactas de todas las fuentes y el recibo de replay, lo que permite armar una auditoría reproducible en pocos minutos.

## Benchmarks y rendimiento

No hay benchmarks tradicionales (MMLU, HumanEval, GSM8K) en la información disponible. La única métrica documentada es la distancia media recorrida en el Tug of War de la Microduck Arena.

| Ronda (semilla) | Fuente de partida | Puntuación de partida (cm) | Puntuación final (cm) | Delta (cm) |
|---|---:|---:|---:|---:|
| Seed 1 | `alinalabaz/tug-rating-v213` | 169.77598 | 169.77598 | 0 |
| Seed 2 | `jrubiosainz/tug-r806-21fea38e` | 169.23400 | 169.23400 | 0 |
| Seed 3 | `alinalabaz/tug-rating-v205` | 170.02033 | 170.02033 | 0 |
| Seed 4 | `alinalabaz/tug-rating-v157` | 170.31189 | 170.76606 | +0.454164 |
| Seed 5 | `alinalabaz/tug-rating-v206` | 169.41016 | 169.41016 | +0.000006 |
| Media | — | — | 169.841305 | — |

Los datos provienen del propio autor del repositorio. No hay cifras comparativas independientes en la información proporcionada.

## Requisitos de hardware

- VRAM estimada: no disponible. El tamaño del repositorio es de 0,0 GB y no se publican recuentos de parámetros; la inferencia mostrada se ejecutó en Linux x86_64 con numpy, MuJoCo y ONNX Runtime, sin GPU documentada.
- GPU recomendadas: no disponible. Dado el tamaño del artefacto y que la política se ejecutó en un runner de CPU (Arena runner 5), cabe esperar la ejecución en CPU sin requisitos relevantes, pero esto es una inferencia y no está confirmado en la model card.
- Compatibilidad con GPU de consumo: no confirmada. No hay datos de que la política consuma más de lo que cabe en cualquier GPU de consumo actual.
- Despliegue: ONNX Runtime 1.24.4 es la configuración observada; el resto de opciones de despliegue (vLLM, llama.cpp, Ollama, TGI) no aplican a este tipo de política y no están documentadas.
- Latencia y throughput: no disponibles. La publicación menciona la existencia de un recibo de replay, pero no se incluyen tiempos aquí.

## Comparativa con modelos similares

No se han publicado métricas comparativas independientes en la información disponible. Los antecesores directos que sí aparecen en la model card son las fuentes de las que parte esta política, y sirven como referencia de puntuación:

| Modelo | Tipo | Ronda de rating medida | Contexto | Licencia |
|---|---|---:|---|---|
| `jrubiosainz/microduck-tug-r1523-b5d148de` | Remix ONNX, 5 rondas de rating + copa | 169.841305 cm (media) | No aplica | No declarada |
| `alinalabaz/microduck-tug-rating-v213` | Política ONNX (fuente de la seed 1) | 169.77598 cm | No aplica | No declarada |
| `jrubiosainz/microduck-tug-r806-21fea38e` | Política ONNX (fuente de la seed 2) | 169.23400 cm | No aplica | No declarada |
| `alinalabaz/microduck-tug-rating-v205` | Política ONNX (fuente de la seed 3) | 170.02033 cm | No aplica | No declarada |
| `alinalabaz/microduck-tug-rating-v157` | Política ONNX (fuente de la seed 4) | 170.31189 cm | No aplica | No declarada |
| `alinalabaz/microduck-tug-rating-v206` | Política ONNX (fuente de la seed 5) | 169.41016 cm | No aplica | No declarada |

No hay disponibilidad pública de otros competidores con puntuación comparable fuera de la categoría Microduck Arena.

## Limitaciones y advertencias

- Restringido a simulación: el autor indica de forma explícita que el modelo no es un controlador para un robot físico; emplearlo en hardware real no está soportado y no ofrece garantías de seguridad.
- Licencia ambigua: la model card no declara licencia para el artefacto derivado, y las fuentes distintas de `alexhegit` (Apache-2.0) no declaran licencia propia. No hay re-licenciación. Cualquier uso comercial debe verificarse con cada autor original, caso a caso.
- Construcción por agregación de 20 modelos: la trazabilidad de la contribución de cada fuente al comportamiento final no está aislada. Es difícil atribuir el rendimiento a una política concreta.
- Mejoras muy pequeñas en algunas semillas: en cuatro de las cinco semillas la búsqueda del autor no mejora la puntuación, y en la seed 5 el delta es de 0,000006 cm, es decir, estadísticamente irrelevante.
- Sin información de arquitectura ni de datos: no se puede analizar el sesgo, el régimen de alucinación ni la generalización fuera del entorno de entrenamiento.
- Riesgo de sobreajuste al runner: el replay se verificó en dos procesos de la Arena runner 5 con versiones concretas (numpy 2.4.1, MuJoCo 3.10.0, ONNX Runtime 1.24.4). Cambios en esas versiones pueden alterar resultados; no se documenta la tolerancia a variaciones.
- Cero descargas y cero likes en el momento de la consulta: no hay validación comunitaria independiente del artefacto.
- No debe interpretarse como un modelo de propósito general: no genera texto ni resuelve tareas fuera del Tug of War.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jrubiosainz/microduck-tug-r1523-b5d148de
- Microduck Arena (entorno de competición): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Repositorios de políticas fuente citados en la model card: `alinalabaz/microduck-tug-rating-v213`, `alinalabaz/microduck-tug-rating-v205`, `alinalabaz/microduck-tug-rating-v206`, `alinalabaz/microduck-tug-rating-v157`, `alinalabaz/microduck-tug-rating-v22`, `alinalabaz/microduck-tug-rating-v21`, `alinalabaz/microduck-tug-rating-v20`, `alinalabaz/microduck-tug-rating-v19`, `alinalabaz/microduck-tug-rating-v7`, `alinalabaz/microduck-tug-cup8`, `DenRakEiw/microduck-git-pull-force-rating-v2-169002`, `DenRakEiw/microduck-git-pull-force-v16-169004`, `DenRakEiw/microduck-git-pull-force-v17-169005`, `DenRakEiw/microduck-songkran-duck-tug14`, `jrubiosainz/microduck-tug-cup7-rocm-2c9884b2`, `jrubiosainz/microduck-tug-cup7-rocm-acf0caaa`, `jrubiosainz/microduck-tug-cup8-a66-g66-centre`, `jrubiosainz/microduck-tug-r806-21fea38e`, `rumezhak/microduck-tug-cup7-tug14-search-own`, `alexhegit/microduck-tug-rocm`
- Artefactos de evidencia mencionados en el repositorio (no enlazados en la información recibida): `x86-replay-receipt.json`, `NOTICE`
- No se han encontrado en la búsqueda web papers, blogs ni demos adicionales específicos de este modelo.
