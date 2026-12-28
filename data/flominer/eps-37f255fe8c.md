# FloMiner/eps-37f255fe8c

## Resumen

`eps-37f255fe8c` es un shard experimental publicado por el usuario FloMiner en Hugging Face, descrito por su autor como un "expert group" independientemente entrenado para la tarea de prevision de resultados empresariales (earnings forecast) del denominado Connito task. No es un modelo completo, sino un conjunto parcial de tensores: segun la model card, solo se incluyen el router residual y los tensores de los expertos del grupo 10, y cargarlo requiere el modelo base correspondiente y la configuracion de la tarea.

El modelo base declarado es Qwen3.6-35B-A3B, de la familia Qwen (licencia Apache 2.0, cuyo texto se incluye en el repositorio). El entrenamiento se realizo con documentos publicos de empresas (public company filings), lo que situa la especialidad del shard en el analisis financiero estructurado y la generacion de previsiones economicas.

Su relevancia actual es muy limitada desde el punto de vista practico: el repositorio acumula 0 descargas y 0 likes, ocupa solo 0,3 GB (coherente con un shard parcial, no con un modelo de 35B parametros) y carece de pipeline declarado, licencia propia, idiomas o documentacion tecnica detallada. Debe considerarse un artefacto de investigacion o competicion, no un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (shard de router residual y expertos de un grupo, sobre un modelo base tipo MoE Qwen3.6-35B-A3B) |
| Parametros totales | No disponible (el modelo base declarado es de 35B; el shard ocupa 0,3 GB) |
| Parametros activos | No disponible (el nombre del base sugiere 3B activos, no confirmado en la ficha) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles |
| Licencia | No disponible para el shard; el modelo base Qwen3.6-35B-A3B se distribuye bajo Apache License 2.0 (texto incluido en el repo) |
| Formato de pesos | No disponible (tensores del router residual y de expertos; tamano del repo 0,3 GB) |

## Arquitectura y entrenamiento

La informacion disponible indica que se trata de un grupo de expertos entrenado de forma independiente para la tarea de prevision de resultados del Connito earnings forecast task. La model card menciona explicitamente un "residual router" y "expert tensors for group 10", lo que sugiere una arquitectura de mezcla de expertos (MoE) con enrutamiento residual, construida sobre el modelo base Qwen3.6-35B-A3B del equipo Qwen. No se detalla el numero de capas, dimensiones, numero de expertos por grupo ni el mecanismo exacto de enrutamiento.

Los datos de entrenamiento proceden de documentos publicos de empresas (public company filings), es decir, informes regulatorios y financieros. No se especifica el volumen de tokens, la composicion exacta del dataset, la presencia de tecnicas de alineacion como RLHF o DPO, ni el proceso de entrenamiento del router residual. Tampoco se documenta ninguna innovacion tecnica adicional mas alla de la separacion del entrenamiento por grupos de expertos.

## Capacidades

- Generacion de texto y analisis en el dominio financiero, orientado especificamente a previsiones de resultados empresariales.
- Procesamiento de documentos de empresas publicas (public company filings) como fuente de contexto.
- Comportamiento de mezcla de expertos: el shard aporta el router residual y los expertos del grupo 10, por lo que su funcionamiento depende del modelo base y de la configuracion de la tarea.
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles.
- Capacidades especiales (modo thinking, vision, audio): no disponibles.

## Casos de uso

- Investigacion academica sobre prevision financiera: el shard puede servir como componente experimental en estudios comparativos de tecnicas de enrutamiento de expertos aplicadas a earnings forecasts, siempre que se disponga del modelo base Qwen3.6-35B-A3B y de la configuracion del Connito task.
- Reproduccion de experimentos de competicion: al tratarse de un modelo experimental de competicion, encaja en entornos donde se evalua el rendimiento de grupos de expertos entrenados por separado frente a baselines no especializados.
- Analisis de documentos regulatorios: el entrenamiento con filings publicos lo hace apto para tareas de extraccion y sintesis de informacion financiera en fase de prototipo.
- Estudio de arquitecturas MoE con router residual: el artefacto permite inspeccionar como se distribuyen los tensores de un grupo de expertos concreto y analizar el papel del router residual.
- Pruebas de integracion con el modelo base: como paso previo a cualquier uso, permite validar el procedimiento de carga combinada de shard mas base y detectar dependencias de configuracion.
- Docencia y formacion tecnica: util como ejemplo didactico de publicacion de pesos parciales y de gestion de licencias derivadas (se incluye el texto Apache 2.0 del modelo base).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El shard ocupa 0,3 GB, pero la inferencia requiere cargar tambien el modelo base Qwen3.6-35B-A3B, cuyo consumo real no se detalla en la informacion proporcionada.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible (depende del modelo base completo, no solo del shard).
- Opciones de despliegue: no disponible; la model card solo indica que la carga requiere el modelo base coincidente y la configuracion de la tarea del Connito earnings forecast.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| eps-37f255fe8c (este shard) | No disponible (base de 35B) | No disponible | No disponible | No disponible (base Apache 2.0) | 0 descargas, 0 likes |
| Qwen3.6-35B-A3B (modelo base) | 35B (3B activos segun nomenclatura) | No disponible | No disponible | Apache License 2.0 | Publico en Hugging Face |
| Otros modelos de prevision financiera | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos sobre modelos alternativos comparables especificos de esta tarea en la informacion proporcionada.

## Limitaciones y advertencias

- El propio autor advierte de que es un modelo experimental de competicion que puede producir previsiones inexactas.
- Es un shard parcial: no funciona de forma autonoma y requiere el modelo base Qwen3.6-35B-A3B y la configuracion de la tarea para cargarse.
- La licencia del shard no esta declarada; solo se incluye el texto Apache 2.0 del modelo base, por lo que el regimen de uso comercial de los pesos residuales es incierto.
- No hay informacion sobre sesgos, idiomas, contexto maximo ni resultados de evaluacion.
- Riesgo de alucinacion no evaluado en previsiones financieras, un dominio especialmente sensible a errores numericos.
- Cero traccion en la comunidad (0 descargas, 0 likes) y documentacion minima, lo que dificulta la validacion independiente.
- No apto para produccion ni para decisiones de inversion sin evaluacion propia exhaustiva.

## Enlaces

- Hugging Face: https://huggingface.co/FloMiner/eps-37f255fe8c
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B/tree/995ad96eacd98c81ed38be0c5b274b04031597b0
- Licencia Apache 2.0 del modelo base (incluida en el repo): BASE-LICENSE.txt (en el propio repositorio de Hugging Face)
