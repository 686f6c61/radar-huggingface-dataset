# jrubiosainz/microduck-tug-r1491-8348d215

## Resumen

`microduck-tug-r1491-8348d215` es una policy neuronal para robótica simulada, publicada por el usuario `jrubiosainz` en Hugging Face dentro del ecosistema Microduck (librería `microduck`, pipeline `robotics`). Concretamente, es una entrada para la competición Tug of War de la Microduck Arena, un entorno de MuJoCo en el que dos políticas compiten por arrastrar un objeto; el objetivo del modelo es maximizar la distancia de arrastre en centímetros.

El modelo es un *remix* de fusión (`base_model_relation: merge`) que combina hasta 19 políticas base de distintos autores (`alinalabaz`, `DenRakEiw`, `rumezhak`, `alexhegit` y el propio `jrubiosainz`). Sobre esa mezcla, el autor aplica una búsqueda propia que modifica unas pocas acciones al final de cada *bout* (combate) y conserva el cambio solo si mejora la puntuación al reproducirlo con el código oficial de la Arena. Las primeras 26 acciones de cada combate no se tocan.

La relevancia es acotada pero clara: se trata de un artefacto de investigación en políticas de control para simulación, empaquetado en ONNX, con evidencia de reproducibilidad (hash SHA-256 de la policy y verificación en dos procesos Linux x86_64 independientes). No es un modelo de lenguaje ni un controlador para un robot real, y el propio autor lo advierte explícitamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Policy neuronal en ONNX para control en simulación MuJoCo (detalles de capas no disponibles) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; policy de control por pasos) |
| Tipos de cuantizacion | no disponible (formato ONNX) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible (las fuentes declaran ausencia de licencia salvo `alexhegit`, Apache-2.0) |
| Formato de pesos | ONNX (con evidencias en JSON; tamaño del repo 0.0 GB) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna de la red (número de capas, dimensión de las activaciones ni tipo de red). Se sabe que la policy se ejecuta en un entorno MuJoCo (versión 3.10.0 en el runner de la Arena) mediante ONNX Runtime 1.24.4 y NumPy 2.4.1, y que produce acciones paso a paso para el escenario Tug of War. La policy resultante hereda el comportamiento de una cadena de ajustes y fusiones: el núcleo de los *cup bouts* proviene de `microduck-tug-cup8-a66-g66-centre`, que es un fine-tuning de `alinalabaz` sobre `rumezhak/microduck-tug-cup7-tug14-search-own`, a su vez construido sobre `DenRakEiw/microduck-songkran-duck-tug14`.

El entrenamiento o ajuste específico de esta versión combina dos mecanismos: por un lado, la fusión de múltiples políticas publicadas (incluidas variantes ROCm, cup8, rating v7–v206 y git-pull-force v16/v17); por otro, una búsqueda local que, partiendo del mejor *bout* publicado para cada semilla, altera unas pocas acciones cerca del final del combate y valida la mejora re-ejecutando el *bout* con el código de la Arena. No se han publicado datos sobre número de tokens, datasets, RLHF/DPO ni innovaciones de decodificación, que además no aplican a este tipo de modelo.

## Capacidades

- Generación de acciones de control en el entorno simulado Tug of War de Microduck Arena.
- Ejecución de políticas empaquetadas en ONNX con ONNX Runtime.
- Reproducibilidad determinista: la policy tiene SHA-256 `8348d215c6d946f347cd017811eb57f0ee0f9fddeec45c208e89ed7b441419c9`, verificado en dos procesos Linux x86_64 independientes con idénticos resultados y traza.
- Rendimiento medido en cinco *bouts* de rating con una media de 169.841136 cm de arrastre.
- Síntesis mediante fusión de múltiples policies base (merge de 19 modelos).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües (no aplica).

## Casos de uso

- Evaluación de políticas en la Microduck Arena: el modelo se inscribe en la competición Tug of War y compite contra otras policies bajo el runner oficial (MuJoCo + ONNX Runtime), permitiendo medir distancias de arrastre en centímetros.
- Investigación en fusión de modelos de control: sirve como ejemplo documentado de merge de 19 políticas con trazabilidad de fuentes y revisiones exactas en el archivo `NOTICE`.
- Experimentación con búsqueda local de acciones: el método de modificar unas pocas acciones finales de cada *bout* y validar la mejora es replicable en otros entornos de control simulado.
- Validación de reproducibilidad de pipelines de inferencia: el hash de la policy y el recibo `x86-replay-receipt.json` permiten comprobar que dos ejecuciones independientes dan los mismos resultados, útil para auditar cadenas de despliegue ONNX.
- Benchmarking interno de políticas de arrastre: la tabla de *bouts* por semilla (Seed 1 a Seed 5) y la media de 169.841136 cm sirven como referencia cuantitativa para comparar futuras variantes.
- Base para fine-tuning en escenarios similares: los *cup bouts* usan la red de `microduck-tug-cup8-a66-g66-centre`, lo que facilita reutilizar esa arquitectura para nuevas pruebas de la Arena.
- Estudio de licencias en modelos derivados: el modelo documenta explícitamente qué fuentes tienen licencia (Apache-2.0 de `alexhegit`) y cuáles no, útil como caso práctico de gestión de licencias en modelos fusionados.

## Benchmarks y rendimiento

Resultados de los *bouts* de rating publicados en la model card:

| Bout (seed) | Distancia (cm) | Origen y aportación propia |
|---|---|---|
| Seed 1 | 169.77596 | `alinalabaz/microduck-tug-rating-v206` (sin cambios) |
| Seed 2 | 169.23400 | `jrubiosainz/microduck-tug-r806-21fea38e` (sin cambios) |
| Seed 3 | 170.02033 | `alinalabaz/microduck-tug-rating-v205` (sin cambios) |
| Seed 4 | 170.76523 | `alinalabaz/microduck-tug-rating-v157` (170.31189 cm) + 0.453335 cm |
| Seed 5 | 169.41016 | `alinalabaz/microduck-tug-rating-v206` + 0.000006 cm |
| Media | 169.841136 | — |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el tamaño del repositorio es 0.0 GB y la policy se ejecuta en ONNX Runtime, por lo que se espera un consumo bajo, aunque no se publican cifras.
- GPU recomendadas: no disponibles. El entorno de referencia es CPU Linux x86_64 en el runner 5 de la Arena (numpy 2.4.1, MuJoCo 3.10.0, ONNX Runtime 1.24.4).
- Cabida en GPU consumer: no disponible; la ejecución de referencia es en CPU.
- Opciones de despliegue: ONNX Runtime (versión validada 1.24.4) sobre MuJoCo 3.10.0. Otras herramientas (vLLM, llama.cpp, Ollama, TGI) no aplican a este tipo de policy.
- Latencia y throughput estimados: no disponibles. Se conoce que las primeras 26 acciones de cada *bout* quedan intactas y que la búsqueda modifica únicamente unas pocas acciones finales.

## Comparativa con modelos similares

| Modelo | Tipo | Resultado publicado | Fuente | Licencia |
|---|---|---|---|---|
| `microduck-tug-r1491-8348d215` (este) | Merge + búsqueda local | Media 169.841136 cm (5 bouts) | Mezcla de 19 policies | No disponible (fuentes sin licencia declarada; `alexhegit` Apache-2.0) |
| `alinalabaz/microduck-tug-rating-v206` | Policy base | 169.77596 cm (Seed 1), 169.41016 cm (Seed 5) | Publicado por `alinalabaz` | No disponible |
| `alinalabaz/microduck-tug-rating-v205` | Policy base | 170.02033 cm (Seed 3) | Publicado por `alinalabaz` | No disponible |
| `jrubiosainz/microduck-tug-r806-21fea38e` | Policy base | 169.23400 cm (Seed 2) | Publicado por `jrubiosainz` | No disponible |

Los cuatro modelos comparten el mismo objetivo y formato (ONNX para la Arena). Este modelo reporta mejoras marginales sobre sus fuentes en los *bouts* modificados (hasta +0.453335 cm en Seed 4).

## Limitaciones y advertencias

- Diseñado exclusivamente para simulación: el autor indica literalmente "Not a controller for a real robot"; no debe trasladarse a hardware físico.
- Licencias heterogéneas y en gran parte inexistentes: solo `alexhegit` declara Apache-2.0; el resto de fuentes no declara licencia y el autor aclara que no las solicita ni re-licencia, lo que puede impedir un uso comercial o derivado sin permisos explícitos.
- Riesgo de que otros autores objeten contra la redistribución: el autor pide abrir una discusión en el repositorio en ese caso.
- Overfitting al entorno y a los *bouts* concretos: la búsqueda se valida solo en el replay oficial de la Arena y sobre cinco semillas, lo que limita la generalización.
- Riesgo de alucinación: no aplica (no es un modelo de lenguaje).
- Restricciones de contexto e idioma: no aplican al no manejar texto.
- Cambios acotados: las primeras 26 acciones por *bout* no se tocan, y las modificaciones en Seeds 1, 2, 3 y 5 tienen efecto nulo o nulo salvo en seed 4.
- Tamaño del repositorio de 0.0 GB y sin descargas ni *likes*: la disponibilidad de los artefactos puede variar y no hay códigos de ejecución publicados aparte del *runner* de la Arena.

## Enlaces

- Hugging Face: https://huggingface.co/jrubiosainz/microduck-tug-r1491-8348d215
- Microduck Arena (Space referenciado): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Políticas base mencionadas, entre otras:
  - https://huggingface.co/DenRakEiw/microduck-songkran-duck-tug14
  - https://huggingface.co/rumezhak/microduck-tug-cup7-tug14-search-own
  - https://huggingface.co/alinalabaz/microduck-tug-cup8
  - https://huggingface.co/alexhegit/microduck-tug-rocm
- No se han encontrado papers, blogs ni repositorios adicionales en la información proporcionada.
