# FloMiner/eps-da4336f7f4

## Resumen

`FloMiner/eps-da4336f7f4` es un grupo de expertos entrenado de forma independiente para la tarea de prediccion de resultados empresariales (earnings forecast) denominada Connito, segun indica su model card. El autor, FloMiner, publica unicamente el router residual y los tensores del experto correspondiente al grupo 10, no un modelo completo y autonomo. El repositorio ocupa 0,3 GB.

El modelo se apoya en la arquitectura del modelo base Qwen3.6-35B-A3B del equipo Qwen, cuyos pesos no se incluyen en este repositorio y cuya licencia Apache 2.0 si se referencia e incluye. Para cargar este shard es necesario disponer del modelo base exacto y de la configuracion de la tarea asociada, tal como advierte el autor.

Se trata de un modelo de competicion de caracter experimental: el propio autor advierte que puede producir forecast inexactos. Es relevante ahora unicamente como ejemplo de distribucion modular de checkpoints MoE por grupos de expertos, no como un modelo utilizable de forma directa en produccion sin el checkpoint completo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE residual sobre modelo base Qwen3.6-35B-A3B (no se aporta configuracion detallada) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (el modelo base Qwen3.6-35B-A3B indica 35B totales y 3B activos, segun su nombre) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible para el shard; el modelo base se distribuye bajo Apache License 2.0 |
| Formato de pesos | no disponible (el repositorio contiene tensores del router residual y del grupo de expertos 10, tamano de 0,3 GB) |

## Arquitectura y entrenamiento

El shard corresponde a un grupo de expertos (grupo 10) entrenado de forma independiente para la tarea de prediccion de beneficios Connito, junto con el router residual asociado. Segun la model card, el entrenamiento utilizo comunicaciones financieras publicas de empresas (public company filings). Los pesos residuales se entrenaron por separado para pronosticos de resultados.

La arquitectura subyacente es la del modelo Qwen3.6-35B-A3B del equipo Qwen, referenciado en el repositorio con un commit concreto (`995ad96eacd98c81ed38be0c5b274b04031597b0`). No se proporciona informacion sobre numero de tokens de entrenamiento, composicion del dataset, uso de RLHF o DPO, ni sobre innovaciones tecnicas adicionales del shard.

## Capacidades

- Generacion de predicciones de resultados empresariales (earnings forecast) como parte de la tarea Connito, condicionada a la carga conjunta con el modelo base y la configuracion de la tarea.
- No se declaran capacidades de generacion de texto general, vision, audio, tool calling, encadenamiento de agentes ni soporte multilingue en la informacion disponible.
- No se documenta modo de razonamiento ni etiquetas think en la model card.
- El shard, por si solo, no es ejecutable ni funcional: requiere el checkpoint base completo y los demas grupos de expertos.

## Casos de uso

- Experimentacion con checkpoints MoE modulares: el shard sirve para estudiar como se distribuyen y cargan grupos de expertos independientes y routers residuales sobre un modelo base. Es adecuado porque documenta el vinculo con un commit concreto del modelo base.
- Comparacion de tecnicas de enrutamiento residual: permite analizar el comportamento de un router residual entrenado por separado frente al router del modelo base en la tarea de forecast. Adecuado por su naturaleza experimental y su tamano reducido (0,3 GB).
- Reproduccion de resultados de competicion: puede utilizarse como pieza dentro del pipeline completo de la tarea Connito para validar pronosticos sobre comunicaciones financieras publicas. Solo es valido si se dispone del resto de grupos de expertos y de la configuracion de la tarea.
- Investigacion sobre entrenamiento de expertos independientes: el repositorio describe un esquema de entrenamiento separado por experto con datos de filings publicos, util para disenar experimentos similares en otros dominios.
- Estudio de licenciamiento y trazabilidad de modelos derivados: el repositorio incluye la licencia Apache 2.0 del modelo base, por lo que sirve como ejemplo de como arrastrar las obligaciones de licencia del modelo original en publicaciones de shards parciales.
- Proyectos de analisis financiero asistido por IA que integren el pipeline completo de Connito: el modelo puede aportar senales de forecast a partir de documentos de empresas publicas, siempre que se cargue junto al base y se valide su salida por la advertencia de inexactitud del autor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible para el shard aislado; para ejecutar el pipeline completo dependeria del modelo base Qwen3.6-35B-A3B, cuyos requisitos no se detallan en la informacion proporcionada.
- GPU recomendadas: no disponible.
- Cabe en consumer GPU: no disponible; un modelo base de 35B parametros en precision de 16 bits requiere aproximadamente 70 GB de VRAM solo para pesos, por lo que en cuantizaciones de 4 bits podria situarse en torno a 20 GB, cifra estimada y no confirmada por el autor.
- Opciones de despliegue: no disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FloMiner/eps-da4336f7f4 | Shard de expertos MoE (grupo 10) + router residual | no disponible (base Qwen3.6-35B-A3B de 35B/3B) | no disponible | no disponible (base: Apache 2.0) | Hugging Face, 0 descargas |
| Qwen3.6-35B-A3B (modelo base) | MoE generico | 35B totales, 3B activos segun denominacion | no disponible | Apache 2.0 | Hugging Face |
| Otros shards de expertos de la tarea Connito | no disponible | no disponible | no disponible | no disponible | no disponible en la informacion proporcionada |

## Limitaciones y advertencias

- El autor advierte explicitamente que es un modelo de competicion experimental y que puede producir pronosticos inexactos.
- El shard no es autonomo: sin el modelo base exacto (commit `995ad96eacd98c81ed38be0c5b274b04031597b0`) y la configuracion de la tarea, no puede cargarse ni ejecutarse.
- Solo incluye el router residual y los tensores del grupo 10; faltan el resto de grupos de expertos, los pesos base y cualquier componente necesario para una inferencia completa.
- No se especifica licencia del shard; las obligaciones de atribucion y aviso de Apache 2.0 del modelo base siguen aplicando a los trabajos derivados.
- No existe documentacion sobre sesgos, idiomas, comportamiento en contexto largo, seguridad, ni evaluaciones de calidad; la ausencia de benchmark impide estimar su rendimiento frente a alternativas.
- Repositorio sin descargas ni likes en el momento de la consulta, lo que reduce la evidencia publica sobre su uso o validacion por terceros.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/FloMiner/eps-da4336f7f4
- Modelo base Qwen3.6-35B-A3B (commit referenciado): https://huggingface.co/Qwen/Qwen3.6-35B-A3B/tree/995ad96eacd98c81ed38be0c5b274b04031597b0
- Licencia del modelo base incluida en el repositorio: BASE-LICENSE.txt (ruta relativa dentro del repositorio)
