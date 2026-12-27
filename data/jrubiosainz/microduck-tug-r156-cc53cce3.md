# jrubiosainz/microduck-tug-r156-cc53cce3

## Resumen

`microduck-tug-r156-cc53cce3` es una política de control para robótica simulada, publicada por el usuario `jrubiosainz` dentro del ecosistema Microduck y, concretamente, como participante en la competición Tug of War de la Microduck Arena (un espacio de Hugging Face impulsado por Pollen Robotics). No es un modelo de lenguaje: el pipeline declarado es `robotics` y la librería asociada es `microduck`, con artefactos en formato ONNX.

El modelo es un remix construido mediante la fusión (`base_model_relation: merge`) de veinte políticas publicadas por distintos autores (alinalabaz, DenRakEiw, rumezhak, GinDuck, alexhegit y el propio jrubiosainz). La model card documenta que cada bout de rating arranca de la mejor versión publicada para esa semilla y que la búsqueda propia del autor introduce ajustes mínimos en unas pocas acciones cercanas al final del episodio, manteniendo intactas las 26 primeras acciones de cada bout. El resultado es una puntuación media de 169,007881 cm en los cinco bouts de rating evaluados.

Su relevancia es limitada y de nicho: se trata de una entrada de competición en simulación, no de un controlador utilizable en un robot real (la propia model card lo advierte de forma explícita). Resulta útil únicamente como referencia para quienes siguen el ranking de la Microduck Arena o investigan optimización de políticas mediante búsqueda local sobre trayectorias.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (política de control para simulación MuJoCo, con artefactos ONNX; no se detalla la topología de red) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; el horizonte de episodio no se especifica) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible (el autor indica que las fuentes de las que deriva no declaran licencia, salvo el trabajo de alexhegit, que es Apache-2.0) |
| Formato de pesos | ONNX (según las etiquetas del repositorio) |

## Arquitectura y entrenamiento

No se proporciona información sobre la arquitectura interna de la red: la model card no describe capas, número de parámetros ni mecanismo de atención. Lo que sí se documenta es el procedimiento de construcción: el modelo es una fusión de veinte políticas publicadas por la comunidad, con `base_model_relation: merge`. Cada uno de los cinco bouts de rating parte de la mejor versión publicada para su semilla (por ejemplo, el bout de la semilla 1 parte de la versión de `alinalabaz/microduck-tug-rating-v47` con 169,05892 cm) y la búsqueda del autor aplica ajustes sobre unas pocas acciones próximas al final del episodio, conservando el cambio solo si la puntuación mejora al reproducirlo con el código propio de la Arena.

El procedimiento de validación está documentado con detalle inusual: se ejecutaron dos procesos separados de Linux x86_64 en el runner 5 de la Arena (numpy 2.4.1, MuJoCo 3.10.0, ONNX Runtime 1.24.4) que produjeron los mismos cinco resultados y la misma traza, con recibo en `x86-replay-receipt.json` y un SHA-256 de política `cc53cce3df13e9db3ec796f4dc32c82d18737fbe3dd9c398fc653436992463bc`. No se mencionan datos de entrenamiento, número de tokens, ni técnicas de RLHF/DPO, que no aplicarían a este tipo de política.

## Capacidades

- Control de un agente en el entorno simulado Tug of War de la Microduck Arena (tarea de tracción en MuJoCo).
- Ejecución de políticas en formato ONNX mediante ONNX Runtime.
- Remezcla por fusión de políticas: el repositorio integra veinte políticas base de la comunidad.
- Búsqueda local sobre trayectorias: ajuste de un subconjunto reducido de acciones al final del episodio (28 valores de acción en el bout de la semilla 5), preservando las 26 primeras acciones de cada bout.
- Reproducibilidad verificable: dos ejecuciones independientes en el mismo entorno de software dan resultados idénticos.
- No soporta generación de texto, razonamiento, código, matemáticas, visión, tool calling, agentes de lenguaje ni capacidades multilingües: no es un modelo de lenguaje.

## Casos de uso

- Participación en el ranking de la Microduck Arena: el modelo está pensado para competir en la categoría Tug of War y mejorar la puntuación de arrastre (cm) respecto a las políticas base para cada semilla.
- Investigación en optimización de políticas por búsqueda local: sirve como ejemplo reproducible de cómo ajustar unas pocas acciones finales de una trayectoria y validar la mejora con el simulador oficial.
- Reproducción de resultados de simulación: el recibo `x86-replay-receipt.json` y el hash SHA-256 permiten verificar de forma determinista las puntuaciones publicadas en un entorno concreto (numpy 2.4.1, MuJoCo 3.10.0, ONNX Runtime 1.24.4).
- Estudio de fusiones de modelos (`merge`) en el contexto de políticas de control: el repositorio documenta la trazabilidad de cada fuente y qué aportó la búsqueda propia en cada bout.
- Benchmarking de políticas robóticas simuladas: los cinco resultados por semilla (168,55799 a 169,46930 cm) permiten comparar frente a otras entradas de la Arena.
- Referencia metodológica para trazabilidad y atribución: la model card detalla autoría por bout y créditos de las veinte fuentes, útil como plantilla de documentación para trabajos derivados.
- No es adecuado para control de robots reales, según la advertencia explícita del autor.

## Benchmarks y rendimiento

Resultados de los cinco bouts de rating documentados en la model card:

| Bout (semilla) | Puntuación (cm) | Origen del bout | Aporte de la búsqueda propia |
|---|---|---|---|
| Seed 1 | 169,06149 | `alinalabaz/tug-rating-v47` (169,05892 cm) | +0,002575 cm |
| Seed 2 | 169,12681 | `DenRakEiw/git-pull-force-v17v-169007` (169,12681 cm) | sin cambios |
| Seed 3 | 168,82381 | `alinalabaz/tug-rating-v23` (168,82331 cm), sobre `DenRakEiw/git-pull-force-v16-169004` | +0,000495 cm |
| Seed 4 | 169,46930 | `DenRakEiw/git-pull-force-v17i-169006` (169,46826 cm) | +0,001037 cm |
| Seed 5 | 168,55799 | `alinalabaz/tug-rating-v45` (168,55799 cm) | misma puntuación, 28 valores de acción ajustados |
| Media | 169,007881 | — | — |

No se han publicado resultados de benchmarks en la información disponible más allá de las puntuaciones de la Microduck Arena indicadas arriba.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el tamaño del repositorio es de 0,0 GB según Hugging Face y la política es un artefacto ONNX de tamaño reducido, ejecutable en CPU.
- GPU recomendadas: no se especifica ninguna; el autor ha publicado variantes con la etiqueta `rocm` (por ejemplo `jrubiosainz/microduck-tug-cup7-rocm-2c9884b2` y `alexhegit/microduck-tug-rocm`), lo que sugiere ejecución en GPUs AMD ROCm además de CPU.
- Cabe en GPU de consumo: sí, por el tamaño del artefacto; no se documentan modelos concretos.
- Opciones de despliegue: ONNX Runtime 1.24.4 sobre Linux x86_64, junto con numpy 2.4.1 y MuJoCo 3.10.0, según el entorno de validación del runner 5 de la Arena. No consta soporte de vLLM, llama.cpp, Ollama ni TGI (no aplican).
- Latencia y throughput: no disponibles. La model card solo indica que dos procesos independientes obtuvieron los mismos resultados y la misma traza, sin tiempos.

## Comparativa con modelos similares

| Modelo | Tipo | Puntuación en Tug of War | Licencia | Disponibilidad |
|---|---|---|---|---|
| `jrubiosainz/microduck-tug-r156-cc53cce3` | Política Microduck (fusión, ONNX) | Media 169,007881 cm en 5 semillas | No declarada | Hugging Face |
| `alinalabaz/microduck-tug-rating-v47` | Política Microduck (fuente del bout de semilla 1) | 169,05892 cm en semilla 1 | No declarada | Hugging Face |
| `DenRakEiw/microduck-git-pull-force-v17v-169007` | Política Microduck (fuente del bout de semilla 2) | 169,12681 cm en semilla 2 | No declarada | Hugging Face |
| `rumezhak/microduck-tug-cup7-tug14-search-own` | Política Microduck (fuente de la red de cup bouts) | No disponible | No declarada | Hugging Face |

No hay parámetros, contexto ni benchmarks de lenguaje comparables, puesto que todos los modelos de la categoría son políticas de control para simulación MuJoCo, no modelos de lenguaje.

## Limitaciones y advertencias

- Uso exclusivamente en simulación: la model card advierte de forma explícita de que no es un controlador para un robot real.
- Licencia no disponible: las fuentes de las que deriva no declaran licencia y sus trabajos no se relicencian; solo el trabajo de `alexhegit` es Apache-2.0 y su texto de licencia se incluye. Esto restringe el uso comercial y la redistribución sin contactar a los autores originales.
- Atribución: el autor reconoce que no pidió permiso a los autores de las políticas reutilizadas y ofrece abrir una discusión si alguno muestra objeción.
- Alcance muy reducido: la política está especializada en una única tarea (Tug of War) y no generaliza a otras tareas de robótica ni de control.
- Dependencia de versión de software: los resultados verificados corresponden a numpy 2.4.1, MuJoCo 3.10.0 y ONNX Runtime 1.24.4 sobre Linux x86_64; cambios de versión pueden alterar los resultados.
- Repositorio sin peso aparente: Hugging Face reporta un tamaño de repo de 0,0 GB, por lo que conviene verificar la presencia real de los artefactos ONNX y del recibo `x86-replay-receipt.json` antes de usar el modelo.
- Sin información sobre sesgos, alucinación, idiomas o contexto: no aplican al tipo de artefacto, pero tampoco se documenta nada al respecto.
- Cero descargas y cero likes en el momento de la ficha, sin evidencia externa de uso independiente.

## Enlaces

- Hugging Face: https://huggingface.co/jrubiosainz/microduck-tug-r156-cc53cce3
- Microduck Arena (espacio de competición): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Política base citada en el bout de semilla 1: https://huggingface.co/alinalabaz/microduck-tug-rating-v47
- Política base citada en el bout de semilla 2: https://huggingface.co/DenRakEiw/microduck-git-pull-force-v17v-169007
- Política base de la red usada en cup bouts: https://huggingface.co/jrubiosainz/microduck-tug-cup8-a66-g66-centre
- Política base original de la cadena de cup bouts: https://huggingface.co/rumezhak/microduck-tug-cup7-tug14-search-own
- Repositorio con licencia Apache-2.0 referenciado: https://huggingface.co/alexhegit/microduck-tug-rocm
