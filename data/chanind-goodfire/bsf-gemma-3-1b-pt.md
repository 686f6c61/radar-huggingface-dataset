# chanind-goodfire/bsf-gemma-3-1b-pt

## Resumen

`chanind-goodfire/bsf-gemma-3-1b-pt` es un repositorio de block-sparse featurizers (BSF) entrenados sobre el flujo residual (residual stream) del modelo `google/gemma-3-1b-pt`. Los BSF son una variante de autoencoder disperso (sparse autoencoder) que agrupa los latentes en bloques y activa bloques completos en lugar de latentes individuales, lo que permite extraer representaciones interpretables del modelo base con un coste computacional más controlado. El modelo base subyacente es Gemma 3 1B de Google.

El repositorio lo mantiene el usuario `chanind-goodfire` y se distribuye con la librería `saelens`, lo que facilita su carga e integración en pipelines de interpretabilidad mecánica. La relevancia actual reside en que ofrece, para un modelo pequeño y abierto como Gemma 3 1B, un conjunto amplio de variantes configuradas por capa (1, 6, 12 y 19), número de bloques (16k, 32k y 65k), tamaño de bloque (4, 8 y 12) y nivel de dispersión (L0 de 8 o 32 bloques), cubriendo 65.536 a 393.216 latentes según la configuración. Es un recurso técnico para investigadores que analizan circuitos, direcciones y características del modelo base.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Block-sparse featurizer (autoencoder disperso con bloques, activación JumpReLU) sobre el residual stream de `google/gemma-3-1b-pt` |
| Parametros totales | No disponible de forma agregada; por variante, los latentes van de 65.536 a 393.216, con 16.384 a 65.536 bloques de tamaño 4, 8 o 12 |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | Pesos compatibles con `saelens` (requiere SAELens 6.61.0 o posterior); formato de fichero concreto no disponible |

## Arquitectura y entrenamiento

Cada featurizer es un autoencoder disperso de tipo JumpReLU con estructura de bloques, entrenado sobre el residual stream del modelo Gemma 3 1B en puntos de hook concretos: `blocks.1.hook_resid_post`, `blocks.6.hook_resid_post`, `blocks.12.hook_resid_post` y `blocks.19.hook_resid_post`. La salida se organiza en bloques de tamaño 4, 8 o 12, y el nivel de dispersión se controla mediante L0 medido en bloques (8 o 32 bloques activos por token), lo que determina también el número de latentes activos (32, 64, 96, 128, 256 o ~384 según configuración). Se han entrenado variantes con 16.384, 32.768 y 65.536 bloques.

La model card reporta métricas de reconstrucción por variante: FVU (fracción de varianza no explicada), dCE en nats y número de latentes muertos (dead) e inertes (inert). Por ejemplo, en la capa 1 con `blocks_16k_size_12` y L0 32 se alcanza FVU 0,012 y dCE 0,006, mientras que en la capa 19 con `blocks_16k_size_4` y L0 8 el FVU sube a 0,150 y dCE 0,385. No se especifican en la información disponible los datos de entrenamiento (corpus, número de tokens), el régimen de optimización ni detalles de RLHF o DPO; al tratarse de un featurizer sobre un modelo ya entrenado, esas fases no aplican directamente.

## Capacidades

- Extracción de características interpretables del residual stream de Gemma 3 1B en las capas 1, 6, 12 y 19.
- Activación a nivel de bloque (block-sparse), con dispersión controlada mediante L0 de 8 o 32 bloques.
- Gran abanico de configuraciones para ajustar el equilibrio entre capacidad, reconstrucción (FVU y dCE) y número de latentes.
- Integración directa con `saelens` 6.61.0 o posterior mediante `SAE.from_pretrained`.
- Capacidad de análisis de latentes: seguimiento de latentes muertos e inertes por variante.
- No se trata de un modelo generativo: no ofrece generación de texto, tool calling, agentes ni capacidades multilingües propias.

## Casos de uso

- Investigación de interpretabilidad mecánica sobre Gemma 3 1B: cargar una variante concreta y analizar qué bloques se activan ante entradas dadas para identificar características del residual stream en la capa deseada.
- Análisis de circuitos y direcciones: comparar activaciones entre capas (1, 6, 12 y 19) para estudiar cómo evolucionan las representaciones a lo largo del modelo.
- Control de calidad en estudios de sparse autoencoders: usar las métricas FVU, dCE y número de latentes muertos/inertes para seleccionar la configuración adecuada en cada experimento.
- Evaluación de sae_lens y JumpReLU: utilizar varias variantes como referencia para comparar implementaciones o reproducir experimentos con factor de bloque variable (4, 8, 12).
- Auditoría de sesgos y comportamientos: inspeccionar latentes asociados a conceptos concretos sobre el modelo base para estudiar asociaciones aprendidas antes de pasar a modelos mayores.
- Docencia y formación: servir de material didáctico concreto para explicar sparse autoencoders y estructura de bloques sobre un modelo pequeño y abierto.
- Experimentación con análisis de atribución: usar las configuraciones de menor FVU y dCE (por ejemplo, capa 1 con 32k bloques y L0 32) como base para atribución de características.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card incluye únicamente métricas de reconstrucción intrínsecas al featurizer. A modo de resumen de las principales variantes:

| Variante | Capa | Bloques | Tam. bloque | Latentes | L0 bloques | L0 latentes | FVU | dCE (nats) | Dead | Inert |
|---|---|---|---|---|---|---|---|---|---|---|
| `layer_1/blocks_16k_size_4/l0_8` | 1 | 16.384 | 4 | 65.536 | 8,00 | 32,0 | 0,038 | 0,054 | 3 | 5 |
| `layer_1/blocks_16k_size_12/l0_32` | 1 | 16.384 | 12 | 196.608 | 31,99 | 383,8 | 0,012 | 0,006 | 17 | 24 |
| `layer_1/blocks_32k_size_12/l0_32` | 1 | 32.768 | 12 | 393.216 | 31,98 | 383,7 | 0,009 | 0,005 | 33 | 44 |
| `layer_6/blocks_16k_size_8/l0_32` | 6 | 16.384 | 8 | 131.072 | 31,98 | 255,9 | 0,022 | 0,034 | 1 | 5 |
| `layer_12/blocks_16k_size_8/l0_32` | 12 | 16.384 | 8 | 131.072 | 31,92 | 255,4 | 0,024 | 0,072 | 1 | 1 |
| `layer_19/blocks_16k_size_8/l0_32` | 19 | 16.384 | 8 | 131.072 | 31,97 | 255,8 | 0,074 | 0,102 | 1 | 1 |

## Requisitos de hardware

- No hay datos de requisitos de hardware en la información disponible.
- El repositorio ocupa 99,1 GB en disco, por lo que el almacenamiento necesario para descargar todas las variantes es alto.
- La memoria de VRAM depende de la variante cargada: el número de latentes varía entre 65.536 y 393.216 por featurizer, y puede reducirse con cuantización (formato no especificado en la información disponible).
- El modelo base sobre el que se aplican los featurizers es Gemma 3 1B, por lo que la inferencia de representaciones requiere cargar ese modelo además del featurizer.
- Opciones de despliegue: integración con `saelens` 6.61.0 o posterior; no se dan detalles de otras herramientas de servido.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible: la información proporcionada no incluye otros featurizers ni sparse autoencoders comparables para Gemma 3 1B.

## Limitaciones y advertencias

- Licencia no disponible: no se especifica si el uso comercial está permitido, por lo que debe consultarse la página del repositorio antes de adoptarlo.
- No es un modelo generativo: no debe usarse para tareas de generación de texto, agente ni razonamiento.
- El featurizer depende del modelo base `google/gemma-3-1b-pt`; su utilidad está ligada a las condiciones de uso y licencia de dicho modelo.
- Requiere `saelens` 6.61.0 o posterior; versiones anteriores pueden no cargar las variantes.
- Algunas variantes presentan una fracción apreciable de latentes muertos o inertes (por ejemplo, la capa 6 con `blocks_32k_size_12` tiene 477 muertos y 1.444 inertes en L0 8; la capa 12 con `blocks_65k_size_4/l0_8` tiene 244 muertos y 2.645 inertes), lo que limita la interpretabilidad en esas configuraciones.
- El FVU y el dCE empeoran en capas más profundas (capa 19), lo que reduce la fidelidad de la reconstrucción.
- No hay información sobre sesgos, alucinaciones ni cobertura idiomática; cualquier análisis de sesgo del modelo base debe apoyarse en las capacidades de interpretabilidad del featurizer, no en el featurizer en sí.
- El volumen del repositorio (99,1 GB) implica un coste considerable de descarga y almacenamiento si se quieren evaluar muchas variantes.

## Enlaces

- Hugging Face: https://huggingface.co/chanind-goodfire/bsf-gemma-3-1b-pt
- Modelo base: `google/gemma-3-1b-pt` (referenciado en la model card; enlace al repositorio de Google no incluido en la información disponible)
- Librería `saelens`: no se proporciona enlace en la información disponible; requiere versión 6.61.0 o posterior.
