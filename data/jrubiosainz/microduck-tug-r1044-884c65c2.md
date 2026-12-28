# jrubiosainz/microduck-tug-r1044-884c65c2

## Resumen

`microduck-tug-r1044-884c65c2` es una política de control para robótica simulada publicada por el usuario jrubiosainz en Hugging Face. Se trata de un modelo de la familia Microduck, pensado para la competición Tug of War de la Microduck Arena (un espacio de Hugging Face de Pollen Robotics), y no para controlar un robot físico. El modelo se distribuye en formato ONNX y se carga con la librería `microduck`, con pipeline declarado `robotics`.

Técnicamente es un modelo de tipo "merge": combina políticas publicadas previamente por varios autores (alinalabaz, DenRakEiw, rumezhak, alexhegit y el propio jrubiosainz) y añade una búsqueda propia que modifica únicamente las acciones finales de cada combate. La model card reporta cinco combates de rating (semillas 1 a 5) con desplazamientos entre 169,23 y 170,31 cm, y una media de 169,721494 cm. El resto de combates, incluidos los de copa, lo juega la red de `microduck-tug-cup8-a66-g66-centre`.

La relevancia de esta ficha es acotada: es un artefacto de competición, con 0 descargas y 0 likes en el momento de la consulta, repo de 0,0 GB y sin licencia declarada para la mayoría de sus fuentes. Sirve como ejemplo de iteración colaborativa sobre políticas de control y de trazabilidad mediante recibos de repetición (SHA-256 de la política y `x86-replay-receipt.json`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política de control entrenada para robótica simulada (familia Microduck); detalles de red no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos distribuidos en ONNX) |
| Idiomas soportados | no disponibles (modelo de control, no de lenguaje) |
| Licencia | no disponible (las fuentes declaran mayoritariamente sin licencia; alexhegit es Apache-2.0) |
| Formato de pesos | ONNX (ejecutado con ONNX Runtime 1.24.4 en el runner de la Arena) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna de la red (capas, dimensiones, función de activación ni tipo de política). Lo que sí documenta es el procedimiento de construcción: el modelo es un `merge` de veinte políticas base, entre ellas `alinalabaz/microduck-tug-rating-v123`, `alinalabaz/microduck-tug-rating-v150`, `alinalabaz/microduck-tug-rating-v157`, `alinalabaz/microduck-tug-rating-v159`, `jrubiosainz/microduck-tug-r806-21fea38e`, `DenRakEiw/microduck-git-pull-force-v16-169004` y `DenRakEiw/microduck-git-pull-force-v17-169005`. Cada combate de rating parte del mejor resultado publicado para esa semilla.

Sobre esa base se aplica una búsqueda propia que modifica un número reducido de acciones cerca del final del combate, reproduce la trayectoria con el código de la Arena y conserva el cambio solo si la puntuación mejora. Las primeras 26 acciones de cada combate permanecen intactas. El incremento declarado es pequeño: 0,000197 cm en la semilla 1 y 0,000769 cm en la semilla 4; en las semillas 2, 3 y 5 el resultado se mantiene sin cambios respecto a la fuente.

## Capacidades

- Control de políticas para el entorno simulado Tug of War de Microduck Arena.
- Ejecución determinista: dos procesos Linux x86_64 independientes en el runner 5 de la Arena (numpy 2.4.1, MuJoCo 3.10.0, ONNX Runtime 1.24.4) produjeron los mismos cinco resultados y la misma traza.
- Reproducibilidad verificable mediante el hash SHA-256 de la política (`884c65c2845e790032ee32ad68453ec37cd52be7bd3d48a4965fa9dc7d01960f`) y el recibo `x86-replay-receipt.json`.
- No es un modelo de lenguaje: no ofrece generación de texto, razonamiento, código, matemáticas, visión, tool calling, agentes ni capacidades multilingües.
- No dispone de modo de pensamiento ni de soporte multimodal.

## Casos de uso

- Evaluación de políticas en la Microduck Arena: el modelo se carga en el espacio de la Arena para disputar combates de Tug of War en simulación y comparar su desplazamiento en centímetros frente a otras entradas.
- Repetición determinista de experimentos: gracias al recibo `x86-replay-receipt.json` y al SHA-256 de la política, un investigador puede reproducir los cinco combates de rating en un entorno Linux x86_64 con las versiones exactas de numpy, MuJoCo y ONNX Runtime y verificar que la traza coincide.
- Estudio de métodos de fusión de modelos: sirve como caso práctico de `merge` de veinte políticas base con una búsqueda local que solo altera las acciones finales de cada combate, útil para analizar cuánto mejora se obtiene con cambios mínimos.
- Benchmark de búsqueda tardía (*late-bout search*): al documentar el incremento exacto por semilla (0,000197 cm y 0,000769 cm), permite medir el retorno marginal de optimizar únicamente el tramo final de una política.
- Trazabilidad de atribución en modelos derivados: la model card indica autor y resultado de partida de cada combate, lo que facilita auditar qué aporta cada autor en una cadena de fusiones como la de `songkran-duck-tug14` → `tug-cup7-tug14-search-own` → `tug-cup8-a66-g66-centre`.
- Integración en pipelines ONNX Runtime: el artefacto es un grafo ONNX que puede ejecutarse con ONNX Runtime 1.24.4 en entornos de simulación MuJoCo, sin necesidad de GPU.

## Benchmarks y rendimiento

La model card no publica benchmarks estándar (MMLU, HumanEval, GSM8K, etc.). Los únicos resultados disponibles son los desplazamientos de los cinco combates de rating en la Microduck Arena:

| Combate de rating | Desplazamiento (cm) | Punto de partida |
|---|---|---|
| Seed 1 | 169,71931 | `alinalabaz/microduck-tug-rating-v123` (169,71912 cm); la búsqueda añade 0,000197 cm |
| Seed 2 | 169,23400 | `jrubiosainz/microduck-tug-r806-21fea38e` (169,23400 cm); sin cambios |
| Seed 3 | 170,01973 | `alinalabaz/microduck-tug-rating-v159` (170,01973 cm); sin cambios |
| Seed 4 | 170,31266 | `alinalabaz/microduck-tug-rating-v157` (170,31189 cm); la búsqueda añade 0,000769 cm |
| Seed 5 | 169,32176 | `alinalabaz/microduck-tug-rating-v150` (169,32176 cm); sin cambios |
| Media | 169,721494 | — |

No se han publicado resultados de benchmarks en la informacion disponible más allá de la tabla anterior.

## Requisitos de hardware

- VRAM estimada: no disponible; el repo ocupa 0,0 GB y el artefacto se ejecuta en CPU con ONNX Runtime.
- GPU recomendadas: no disponible; la evidencia publicada corresponde a ejecución en CPU sobre Linux x86_64 (runner 5 de la Arena) con numpy 2.4.1, MuJoCo 3.10.0 y ONNX Runtime 1.24.4.
- GPU de consumo: no disponible; no se documenta requisito de GPU ni de VRAM.
- Opciones de despliegue: ONNX Runtime (versión de referencia 1.24.4) dentro del código de simulación de la Microduck Arena, con MuJoCo 3.10.0 como simulador. No se documentan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de política.
- Latencia y throughput: no disponibles; no se publican tiempos por acción ni por combate.

## Comparativa con modelos similares

| Modelo | Tipo | Resultado en rating (cm) | Licencia | Disponibilidad |
|---|---|---|---|---|
| `jrubiosainz/microduck-tug-r1044-884c65c2` | Merge de políticas + búsqueda propia | Media 169,721494 | no disponible | Hugging Face, ONNX |
| `alinalabaz/microduck-tug-rating-v159` | Política de rating | 170,01973 (seed 3) | no disponible | Hugging Face |
| `alinalabaz/microduck-tug-rating-v157` | Política de rating | 170,31189 (seed 4) antes de la búsqueda | no disponible | Hugging Face |
| `DenRakEiw/microduck-git-pull-force-v17-169005` | Política base | no disponible | no disponible | Hugging Face |

Los valores por semilla no son directamente comparables entre modelos, porque cada entrada de la Arena puede apoyarse en políticas distintas; la media de 169,721494 cm de este modelo se compone, de hecho, de resultados de semillas pertenecientes a políticas de otros autores.

## Limitaciones y advertencias

- Es un modelo solo para simulación: la model card advierte explícitamente de que no es un controlador para un robot real.
- Validez limitada al entorno de la Microduck Arena: los resultados en centímetros solo son interpretables con el código y las versiones exactas del runner (numpy 2.4.1, MuJoCo 3.10.0, ONNX Runtime 1.24.4).
- Licencias incompletas: alexhegit declara Apache-2.0, pero el resto de fuentes (alinalabaz, DenRakEiw, rumezhak) no declara licencia; la model card indica que ninguno de esos trabajos se relicencia aquí y que no se pidió permiso a los autores. Esto impide asumir derechos de uso comercial.
- La búsqueda propia afecta como máximo a unos pocos cambios en las acciones finales de cada combate; las primeras 26 acciones nunca se modifican, por lo que la mejora sobre las políticas base es marginal (del orden de 10⁻⁴ cm en dos de las cinco semillas).
- No hay descargas ni likes registrados (0 y 0) y no se documentan datos de arquitectura, parámetros ni cuantización, lo que limita su caracterización técnica.
- Cualquier autor de las políticas fuente puede solicitar cambios abriendo una discusión en el repositorio, según la propia model card.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jrubiosainz/microduck-tug-r1044-884c65c2
- Microduck Arena (espacio de Pollen Robotics): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Política base principal: https://huggingface.co/jrubiosainz/microduck-tug-cup8-a66-g66-centre
- Política base de rating (semilla 1): https://huggingface.co/alinalabaz/microduck-tug-rating-v123
- Política base de rating (semilla 2): https://huggingface.co/jrubiosainz/microduck-tug-r806-21fea38e
- Política base de rating (semilla 3): https://huggingface.co/alinalabaz/microduck-tug-rating-v159
- Política base de rating (semilla 4): https://huggingface.co/alinalabaz/microduck-tug-rating-v157
- Política base de rating (semilla 5): https://huggingface.co/alinalabaz/microduck-tug-rating-v150
- Archivo de evidencia citado en la model card: `x86-replay-receipt.json` (en el repositorio del modelo)
