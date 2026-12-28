# jrubiosainz/microduck-tug-r815-60482dd6

## Resumen

`microduck-tug-r815-60482dd6` es una política de control para robótica simulada publicada por el usuario jrubiosainz dentro del ecosistema Microduck de Pollen Robotics. No es un modelo de lenguaje ni un sistema de propósito general: es un artefacto de inferencia exportado en ONNX que genera secuencias de acciones para el juego de simulación Tug of War de la Microduck Arena. El pipeline declarado es `robotics` y la librería asociada es `microduck`.

El repositorio tiene un tamaño de 0,0 GB, lo que sugiere un modelo de dimensiones muy reducidas o un paquete incompleto en el momento de la consulta. La model card describe el artefacto como una mezcla ("remix" en la terminología del autor) de decenas de políticas previas procedentes de distintos autores de la comunidad Microduck, con búsqueda local aplicada sobre las últimas acciones de cada episodio para mejorar la distancia obtenida en la arena.

Su relevancia es acotada y experimental: representa un ejemplo de trabajo colaborativo sobre políticas de control en simulación, con protocolos de verificación reproducibles (dos procesos Linux x86_64 con ONNX Runtime 1.24.4 y MuJoCo 3.10.0) y métricas por semilla. No debe confundirse con un controlador para un robot físico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política de control basada en red neuronal exportada a ONNX (detalles de capas no disponibles) |
| Parametros totales | no disponible |
| Parametros activos | no procede (no es MoE) |
| Longitud de contexto | no aplica (política de control, no modelo de lengua) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica |
| Licencia | no disponible (el autor no declara licencia propia; alexhegit contribuye bajo Apache-2.0) |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna de la red: se describe como una política de control ("microduck-policy") en formato ONNX, sin especificar número de capas, dimensiones de entrada/salida ni tipo de red. El modelo es el resultado de una fusión (`base_model_relation: merge`) de veinte modelos base publicados por autores como alinalabaz, DenRakEiw, rumezhak, jrubiosainz, alexhegit y GinDuck.

Según la model card, cada uno de los cinco episodios de rating parte de la mejor política publicada para esa semilla y aplica una búsqueda local que modifica "unas pocas acciones cerca del final de un episodio", reproduciendo el episodio con el propio código de la Arena y conservando el cambio solo si mejora la puntuación. Las primeras 26 acciones de cada episodio no se tocan. Los episodios de cup se juegan con la red de `microduck-tug-cup8-a66-g66-centre` (fine-tuning de alinalabaz sobre `tug-cup7-tug14-search-own` de rumezhak, construido a su vez sobre `songkran-duck-tug14` de DenRakEiw). No se documentan datos de entrenamiento, tokens, RLHF ni DPO, lo cual es esperable en una política de control.

## Capacidades

- Generación de secuencias de acciones para la tarea Tug of War en la Microduck Arena (entorno de simulación MuJoCo).
- Reproducibilidad verificada: dos procesos independientes en x86_64 produjeron los mismos cinco resultados y la misma traza.
- Suma de mejoras sobre políticas base mediante búsqueda local sobre las últimas acciones del episodio.
- No soporta tool calling, agentes, razonamiento multi-paso, multilingüismo ni vision/audio.
- No es un controlador para robot físico, según la propia model card.

## Casos de uso

- Evaluación de políticas en la Microduck Arena: el artefacto sirve para puntuar episodios de Tug of War en las cinco semillas de rating y comprobar la mejora frente a los modelos base.
- Investigación en robótica simulada con MuJoCo: permite estudiar cómo pequeñas modificaciones al final de un episodio afectan la métrica de distancia (cm) sin rediseñar la política completa.
- Reproducción experimental: dos procesos independientes en el runner de la Arena producen la misma traza, útil para validar pipelines de inferencia ONNX.
- Benchmark interno de la comunidad Microduck: recoge y mejora las cifras de autores como alinalabaz, DenRakEiw y rumezhak, ofreciendo una referencia consolidada para comparar nuevas políticas.
- Trabajo sobre técnicas de búsqueda local sobre políticas de control: el artículo describe un protocolo de búsqueda que ajusta un número reducido de acciones y solo acepta cambios que superan la puntuación de referencia.
- Educación y divulgación: el repositorio documenta con transparencia las fuentes, revisiones y licencias (con `NOTICE` por modelo fuente), lo que sirve de ejemplo de trazabilidad en mezclas de modelos de la comunidad.

## Benchmarks y rendimiento

| Rating bout | cm | Fuente base |
|---|---|---|
| Seed 1 | 169,71930 | alinalabaz `tug-rating-v123` (169,71912) + 0,000185 cm |
| Seed 2 | 169,23400 | alinalabaz `tug-rating-v66` (169,13251) + 0,101489 cm |
| Seed 3 | 169,62489 | alinalabaz `tug-rating-v88` (168,93774) + 0,687152 cm |
| Seed 4 | 169,47539 | alinalabaz `tug-rating-v126` (169,47539), sin cambios |
| Seed 5 | 169,32144 | alinalabaz `tug-rating-v128` (169,32144), 82 valores de acción ajustados |
| Media | 169,475005 | — |

No se publican otros benchmarks (MMLU, HumanEval, GSM8K, etc.) por no tratarse de un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada: no disponible; el repositorio ocupa 0,0 GB, compatible con ejecución en CPU.
- GPU recomendadas: no disponible; la model card no menciona aceleradores concretos.
- Compatibilidad con GPU de consumo: no especificada; el entorno de referencia usa CPU (ONNX Runtime 1.24.4 con numpy 2.4.1 y MuJoCo 3.10.0).
- Despliegue: inferencia vía ONNX Runtime; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI (no aplicables a una política de control).
- Latencia y throughput: no disponibles; solo se indica tiempo de reproducción en el runner de la Arena.

## Comparativa con modelos similares

| Modelo | Tipo | Métrica de rating | Licencia | Disponibilidad |
|---|---|---|---|---|
| `microduck-tug-r815-60482dd6` (este) | Política ONNX | Media 169,475005 cm | no disponible | Hugging Face |
| `alinalabaz/microduck-tug-rating-v123` | Política | 169,71912 cm (seed 1) | no disponible | Hugging Face |
| `alinalabaz/microduck-tug-rating-v66` | Política | 169,13251 cm (seed 2) | no disponible | Hugging Face |
| `alinalabaz/microduck-tug-rating-v88` | Política | 168,93774 cm (seed 3) | no disponible | Hugging Face |
| `DenRakEiw/microduck-songkran-duck-tug14` | Política | no disponible | no disponible | Hugging Face |
| `rumezhak/microduck-tug-cup7-tug14-search-own` | Política | no disponible | no disponible | Hugging Face |

No se dispone de datos comparativos de desempeño fuera de las métricas por semilla aportadas por la propia model card.

## Limitaciones y advertencias

- Solo simulación: la model card señala explícitamente que no es un controlador para robot real.
- Ámbito muy estrecho: la tarea es únicamente Tug of War en la Microduck Arena; no hay capacidades generales de razonamiento, lenguaje, visión ni código.
- Licencias ambiguas: la mayoría de los modelos fuente no declara licencia; el autor indica que no se relicencia nada y que no se pidió permiso previo, por lo que el uso comercial queda sin claridad y está sujeto a las condiciones de los términos de servicio de Hugging Face.
- Riesgo de dependencia de código del entorno: la reproducibilidad depende de versiones concretas (ONNX Runtime 1.24.4, MuJoCo 3.10.0, numpy 2.4.1) y del runner de la Arena.
- Repositorio de tamaño 0,0 GB con 0 descargas y 0 likes en la fecha de consulta; conviene verificar la integridad de los pesos antes de reutilizarlo.
- La mejora sobre las políticas base es muy pequeña en algunas semillas (0,000185 cm en seed 1), por lo que la ganancia práctica frente a los modelos originales puede ser marginal.
- Los idiomas y la cuantización no aplican o no están disponibles; no debe usarse como modelo de lenguaje.

## Enlaces

- Repositorio: https://huggingface.co/jrubiosainz/microduck-tug-r815-60482dd6
- Microduck Arena: https://huggingface.co/spaces/pollen-robotics/microduck-arena
