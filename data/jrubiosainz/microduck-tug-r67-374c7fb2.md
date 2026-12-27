# jrubiosainz/microduck-tug-r67-374c7fb2

## Resumen

`jrubiosainz/microduck-tug-r67-374c7fb2` es una politica de control para robótica simulada, publicada en formato ONNX y orientada a la competición de tirar de la cuerda (Tug of War) de la Microduck Arena de Pollen Robotics. La desarrolla el usuario de Hugging Face `jrubiosainz` como entry para dicha arena, y su pipeline declarado es `robotics`. El autor advierte explícitamente de que es una entrada de simulación y no un controlador para un robot real.

El modelo es un remix derivado de veinte politicas base publicadas por otros autores de la arena (alinalabaz, DenRakEiw, rumezhak, alexhegit y trabajos propios), con una estrategia de búsqueda local que modifica únicamente unas pocas acciones al final de cada combate y conserva el cambio solo si mejora el resultado al reproducirlo con el código propio de la arena. Los primeros 26 pasos de cada bout permanecen intactos.

Su relevancia es acotada pero concreta: documenta una metodología reproducible de búsqueda sobre politicas existentes y aporta mejoras marginales medibles (del orden de 10^-5 a 10^-4 cm por bout) sobre los mejores resultados publicados para cada semilla, con una media de 169,007033 cm en las cinco semillas de rating. El tamaño del repositorio es de 0,0 GB y no se publican parametros, contexto ni datos de entrenamiento.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (politica de control exportada a ONNX; libreria `microduck`) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (politica de control, no modelo de lenguaje) |
| Tipos de cuantizacion | no disponible (distribucion en ONNX) |
| Idiomas soportados | no disponible |
| Licencia | no disponible (el autor declara que las fuentes no declaran licencia; solo alexhegit es Apache-2.0) |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

La ficha no proporciona detalles de arquitectura, numero de capas, dimensiones ni datos de entrenamiento. Se trata de una politica de control entrenada y exportada a ONNX que se ejecuta con MuJoCo y ONNX Runtime en el runner de la arena. El autor reporta haber verificado la reproduccion en dos procesos Linux x86_64 independientes del runner 5 de la arena, con numpy 2.4.1, MuJoCo 3.10.0 y ONNX Runtime 1.24.4, obteniendo los mismos cinco resultados y la misma traza (registrada en `x86-replay-receipt.json`).

El entrenamiento no sigue un flujo desde cero: el modelo es un merge (`base_model_relation: merge`) de veinte politicas. Para cada uno de los cinco bouts de rating, el punto de partida es el mejor bout publicado para esa semilla, y la búsqueda propia del autor aplica cambios menores en acciones cercanas al final del combate, reintroduce el resultado en el código de la arena y lo acepta solo si la puntuacion mejora. Todos los demás bouts, incluidos los de copa, los juega la red de `jrubiosainz/microduck-tug-cup8-a66-g66-centre`, que es un fine-tuning de alinalabaz sobre `rumezhak/microduck-tug-cup7-tug14-search-own`, a su vez construido sobre `DenRakEiw/microduck-songkran-duck-tug14`, con un pequeño ajuste propio.

## Capacidades

- Control de politicas para el entorno de simulación Tug of War de Microduck Arena.
- Generación de acciones de control por paso temporal, evaluadas en MuJoCo.
- Reproducibilidad determinista: la misma traza y los mismos resultados en dos procesos x86_64 independientes.
- Ejecución mediante ONNX Runtime sobre CPU Linux x86_64.
- Mejora selectiva via búsqueda local sobre bouts ya publicados, conservando solo los cambios que aumentan la puntuación.
- No es un controlador para robot real.
- No dispone de capacidades de lenguaje, visión, tool calling ni agentes.

## Casos de uso

- Evaluación de metodologías de búsqueda local sobre politicas ya entrenadas: el repositorio permite comparar, bout a bout, el resultado base con la mejora obtenida (por ejemplo, +0,000083 cm en la semilla 1 y +0,000489 cm en la semilla 3), sirviendo como referencia para estudiar qué magnitud de mejora cabe esperar de ajustes al final de una trayectoria.
- Reproducción de experimentos en la Microduck Arena: la policy SHA-256 `374c7fb22cba7ede61ff6322b35d3202f950fbd30258e75f8f53cdbf519e7464` y el `x86-replay-receipt.json` permiten verificar de forma independiente que los resultados son deterministas bajo el stack declarado (numpy 2.4.1, MuJoCo 3.10.0, ONNX Runtime 1.24.4).
- Comparación de politicas heredadas: el listado de 20 modelos base permite rastrear la cadena de fine-tuning (songkran-duck-tug14 → tug-cup7-tug14-search-own → tug-cup8-a66-g66-centre) y evaluar qué aporta cada eslabón.
- Benchmarking interno de entradas de arena: los resultados por semilla (entre 168,55795 cm y 169,46833 cm) permiten situar esta entrada frente a otras en el ranking de la competición, con una media de 169,007033 cm.
- Integración en pipelines de simulación con ONNX Runtime en CPU: al no requerir GPU ni framework de aprendizaje profundo, la politica se puede cargar en entornos Linux x86_64 sin dependencias pesadas.
- Investigación sobre trayectorias tardías: dado que los primeros 26 pasos de cada bout no se modifican, el modelo sirve para analizar si la puntuación final es más sensible a decisiones tardías que a la política inicial.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único rendimiento reportado es el de los cinco bouts de rating de la arena, expresados en centímetros:

| Bout | Resultado (cm) | Punto de partida | Mejora añadida |
|---|---|---|---|
| Seed 1 | 169,05833 | `DenRakEiw/microduck-git-pull-force-v17m-169006` (169,05825) | +0,000083 cm |
| Seed 2 | 169,12675 | `DenRakEiw/microduck-git-pull-force-v17b-169006` (169,12675) | sin cambios |
| Seed 3 | 168,82380 | `alinalabaz/microduck-tug-rating-v23` (168,82331) | +0,000489 cm |
| Seed 4 | 169,46833 | `DenRakEiw/microduck-git-pull-force-v17i-169006` (169,46826) | +0,000066 cm |
| Seed 5 | 168,55795 | `alinalabaz/microduck-tug-rating-v43` (168,55795) | sin cambios |
| Media | 169,007033 | — | — |

## Requisitos de hardware

- VRAM estimada: no disponible; el autor no publica tamaño de parametros ni memoria de ejecución.
- GPU recomendadas: no se requiere GPU; las verificaciones se realizaron en CPU Linux x86_64 con ONNX Runtime 1.24.4.
- Compatibilidad con GPU de consumo: no disponible (la ficha no documenta backend CUDA; el uso es CPU).
- Entorno de ejecución validado: Linux x86_64, numpy 2.4.1, MuJoCo 3.10.0 y ONNX Runtime 1.24.4 (runner 5 de la Microduck Arena).
- Opciones de despliegue: ONNX Runtime como backend declarado; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a una politica de control.
- Latencia y throughput: no disponibles. El autor indica que el modelo se reejecuta en el runner de la arena y que la traza coincide en tiempo real, pero no cuantifica tiempos por paso.

## Comparativa con modelos similares

| Politica | Tipo | Resultado reportado | Licencia | Disponibilidad |
|---|---|---|---|---|
| `jrubiosainz/microduck-tug-r67-374c7fb2` | Entry de arena, ONNX | Media 169,007033 cm en 5 seeds | no disponible | Hugging Face (0 descargas) |
| `DenRakEiw/microduck-git-pull-force-v17m-169006` | Base para Seed 1 | 169,05825 cm | no disponible | Hugging Face |
| `alinalabaz/microduck-tug-rating-v23` | Base para Seed 3 | 168,82331 cm | no disponible | Hugging Face |
| `alinalabaz/microduck-tug-rating-v43` | Base para Seed 5 | 168,55795 cm | no disponible | Hugging Face |

Las políticas comparadas pertenecen al mismo ecosistema y no son modelos de lenguaje; no se dispone de datos de parametros, contexto ni benchmarks independientes para establecer una comparativa técnicamente rigurosa.

## Limitaciones y advertencias

- Es una entrada de simulación para la Microduck Arena y no un controlador válido para un robot físico, según aviso explícito del autor.
- La mejora propia es marginal en la mayoría de las semillas (≤ 0,000489 cm) y nula en dos de ellas; el resultado depende casi por completo de trabajos previos.
- Las políticas fuente no declaran licencia, excepto la de `alexhegit`, que es Apache-2.0. El autor no rellena con nueva licencia el trabajo ajeno y reconoce que no pidió permiso a los autores antes de publicar; la licencia del propio repositorio queda sin definir.
- Riesgo legal si algún autor de las fuentes solicita la retirada o el cumplimiento de términos de uso de Hugging Face.
- Dependencia de versiones exactas de numpy, MuJoCo y ONNX Runtime para reproducir resultados; no se documentan análisis de sensibilidad frente a cambios de versión.
- Los resultados se limitan a cinco semillas de rating; no hay evidencia de generalización a otros entornos, cambios de física o escenarios de copa que no use la red de `microduck-tug-cup8-a66-g66-centre`.
- No se documentan sesgos, idiomas, capacidades multilingües ni contextos, por tratarse de una política de control y no de un modelo de lenguaje.

## Enlaces

- [Modelo en Hugging Face](https://huggingface.co/jrubiosainz/microduck-tug-r67-374c7fb2)
- [Microduck Arena (Space de Pollen Robotics)](https://huggingface.co/spaces/pollen-robotics/microduck-arena)
- [Base: jrubiosainz/microduck-tug-cup8-a66-g66-centre](https://huggingface.co/jrubiosainz/microduck-tug-cup8-a66-g66-centre)
- [Base: DenRakEiw/microduck-git-pull-force-v17m-169006](https://huggingface.co/DenRakEiw/microduck-git-pull-force-v17m-169006)
- [Base: DenRakEiw/microduck-git-pull-force-v17b-169006](https://huggingface.co/DenRakEiw/microduck-git-pull-force-v17b-169006)
- [Base: DenRakEiw/microduck-git-pull-force-v17i-169006](https://huggingface.co/DenRakEiw/microduck-git-pull-force-v17i-169006)
- [Base: alinalabaz/microduck-tug-rating-v23](https://huggingface.co/alinalabaz/microduck-tug-rating-v23)
- [Base: alinalabaz/microduck-tug-rating-v43](https://huggingface.co/alinalabaz/microduck-tug-rating-v43)
- [Base: rumezhak/microduck-tug-cup7-tug14-search-own](https://huggingface.co/rumezhak/microduck-tug-cup7-tug14-search-own)
- [Base: DenRakEiw/microduck-songkran-duck-tug14](https://huggingface.co/DenRakEiw/microduck-songkran-duck-tug14)
- [No se han encontrado papers, blogs ni repositorios adicionales en la información disponible.]
