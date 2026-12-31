# chanind-goodfire/bsf-llama-3.1-8b

## Resumen

`chanind-goodfire/bsf-llama-3.1-8b` no es un modelo generativo, sino una colección de block-sparse featurizers (BSF) entrenados sobre el flujo residual de `meta-llama/Llama-3.1-8B`. Se trata de un artefacto de interpretabilidad mecanicista: sustituye a los sparse autoencoders (SAE) clásicos para descomponer las activaciones internas de Llama 3.1 8B en un conjunto de bloques dispersos que actúan como características interpretables. Lo publica el usuario `chanind-goodfire` y se distribuye como repositorio de SAELens, con más de 40 configuraciones distintas.

Cada configuración fija tres hiperparámetros: capa del transformer (2, 8 o 16), número de bloques (16.384, 32.768 o 65.536) y tamaño de bloque (4, 8 o 12 latentes), y el número de bloques activos por token (L0 de 8, 16, 32 o 96). El modelo objetivo es un Llama 3.1 de 8.000 millones de parámetros con 128.000 tokens de contexto, pero la ficha describe los featurizers, no el modelo base.

Su relevancia es práctica: ofrece anchuras efectivas de hasta 393.216 latentes por capa, con métricas de reconstrucción publicadas (FVU y delta cross-entropy), lo que permite elegir el punto de equilibrio entre dispersión y fidelidad para experimentos de interpretabilidad. Requiere SAELens 6.61.0 o posterior.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Block-sparse featurizer (BSF) sobre el residual stream de Llama 3.1 8B; hook points `blocks.{2,8,16}.hook_resid_post` |
| Parametros totales | No disponible en la model card (el repo ocupa 506,9 GB); depende de cada variante |
| Parametros activos | No disponible en la model card; L0 de bloques por token entre 7,98 y 95,97 según variante |
| Longitud de contexto | No disponible (artefacto de analisis; hereda la ventana de 128.000 tokens del modelo base Llama 3.1 8B, no confirmada en la ficha) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles (depende del modelo base subyacente) |
| Licencia | No disponible |
| Formato de pesos | Pesos cargables con `sae_lens.SAE.from_pretrained` (SAELens 6.61.0 o posterior); formato concreto no disponible |

## Arquitectura y entrenamiento

El artefacto son block-sparse featurizers entrenados sobre el residual stream post-bloque de Llama 3.1 8B, en tres capas distintas: capa 2 (`blocks.2.hook_resid_post`), capa 8 (`blocks.8.hook_resid_post`) y capa 16 (`blocks.16.hook_resid_post`). En lugar de aprender latentes individuales independientes, el featurizer agrupa los latentes en bloques de 4, 8 o 12 y activa o desactiva bloques enteros, lo que impone una estructura de dispersión por grupos que resulta más interpretable que un SAE estándar y reduce las combinaciones patológicas de latentes.

La colección barre el espacio de diseño de manera sistemática: hasta 65.536 bloques con tamaños de bloque de 4, 8 o 12, lo que da anchuras entre 65.536 y 393.216 latentes. Las métricas publicadas por el autor incluyen FVU (fracción de varianza no explicada), delta cross-entropy en nats, número de latentes muertos y latentes inertes. A modo de ejemplo, en capa 2 la variante `layer_2/blocks_32k_size_12/l0_32` consigue FVU 0,101 y dCE 0,024 nats con 31,96 bloques activos y 383,5 latentes activos por token; la variante `layer_2/blocks_16k_size_4/l0_8` se queda en FVU 0,212 y dCE 0,089 nats con 7,98 bloques y 31,9 latentes activos. La tendencia general es que más anchura y más bloques activos mejoran FVU y dCE a costa de dispersión y de latentes muertos derivados del tamaño del diccionario.

No se documentan en la información disponible el número de tokens de entrenamiento, la composición del corpus ni si se aplicó alguna forma de refuerzo o preferencia; esta omisión es habitual en artefactos de interpretabilidad, donde el dataset suele ser el propio corpus de activación del modelo base.

## Capacidades

Este artefacto no genera texto ni ejecuta tareas de inferencia por sí mismo. Sus capacidades son analíticas:

- Extracción de características dispersas del residual stream de Llama 3.1 8B en las capas 2, 8 y 16.
- Interpretación mecanicista de activaciones mediante bloques de latentes agrupados, con anchuras de hasta 393.216 latentes por variante.
- Selección configurable del compromiso entre dispersión (L0 de bloques entre 8 y 96) y fidelidad de reconstrucción (FVU y dCE publicados para cada variante).
- Análisis de atribución de características (feature attribution) sobre tokens concretos del modelo base.
- Monitorización de redes neuronales: seguimiento de activaciones de características a lo largo de una secuencia de 128.000 tokens (ventana del modelo base).
- No soporta tool calling, function calling, visión ni audio: es un objeto de análisis, no un modelo de lenguaje.

## Casos de uso

- Interpretabilidad de mecanismos en un transformer: cargar una variante concreta (por ejemplo `layer_16/blocks_16k_size_8/l0_16`, FVU 0,252) y estudiar qué bloques de latentes se activan ante un conjunto de prompts, para identificar circuitos o características responsables de un comportamiento.
- Selección de modelo de interpretabilidad con datos cuantitativos: comparar las 40 y más variantes usando FVU, dCE y latentes muertos/inertes ya publicados, sin necesidad de reentrenar, para elegir la configuración que mejor equilibra anchura y dispersión en un presupuesto de análisis dado.
- Auditoría de seguridad de Llama 3.1 8B: aislar características relacionadas con conceptos sensibles y medir su magnitud en prompts adversarios antes de desplegar el modelo base en producción.
- Detección de características muertas y saneamiento del diccionario: identificar variantes con alto número de latentes muertos (por ejemplo `layer_16/blocks_16k_size_12/l0_8`, con 785 muertos y 845 inertes) y descartarlas o podarlas antes de integrarlas en un estudio.
- Análisis de representaciones multilingües: comparar activaciones de los mismos conceptos en distintos idiomas en las capas 8 y 16 del residual stream de Llama 3.1 8B, gracias a las variantes de mayor anchura (hasta 393.216 latentes).
- Investigación reproducible en interpetabilidad: usar las variantes de capa 2 (FUV tan bajo como 0,101) como referencia pública y estable para reproducir experimentos de atribución de características y comparar resultados entre investigadores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible en el sentido habitual (MMLU, HumanEval, GSM8K, etc.). En su lugar el autor publica métricas de reconstrucción y fidelidad de las propias variantes. Se recogen a continuación las métricas citadas parcialmente en la información disponible:

| Variante | Capa | Bloques | Tamano de bloque | Latentes | L0 bloques | L0 latentes | FVU | dCE (nats) | Muertos | Inertes |
|---|---|---|---|---|---|---|---|---|---|---|
| `layer_2/blocks_16k_size_4/l0_8` | 2 | 16.384 | 4 | 65.536 | 7,98 | 31,9 | 0,212 | 0,089 | 13 | 28 |
| `layer_2/blocks_16k_size_4/l0_32` | 2 | 16.384 | 4 | 65.536 | 32,04 | 128,1 | 0,174 | 0,048 | 32 | 41 |
| `layer_2/blocks_32k_size_12/l0_32` | 2 | 32.768 | 12 | 393.216 | 31,96 | 383,5 | 0,101 | 0,024 | 65 | 102 |
| `layer_8/blocks_16k_size_8/l0_32` | 8 | 16.384 | 8 | 131.072 | 31,98 | 255,8 | 0,258 | 0,056 | 13 | 14 |
| `layer_16/blocks_16k_size_8/l0_16` | 16 | 16.384 | 8 | 131.072 | 15,98 | 127,9 | 0,252 | 0,149 | 26 | 42 |
| `layer_16/blocks_32k_size_8/l0_8` | 16 | 32.768 | 8 | 262.144 | 8,02 | 64,1 | 0,295 | 0,248 | 724 | 899 |

El patrón observado es consistente: en la misma capa, aumentar el tamaño de bloque o el número de bloques activos reduce el FVU y el dCE, mientras que Pasar a capas más profundas (de 2 a 16) encarece la reconstrucción (FVU sube) y multiplica los latentes muertos e inertes, lo que sugiere que la estructura de características es más difícil de capturar en capas tardías.

## Requisitos de hardware

- No aplica en los términos habituales: este es un artefacto de análisis que se ejecuta junto a inferencia del modelo base Llama 3.1 8B, no un modelo servible.
- Huella del repositorio: 506,9 GB, por lo que descargar el repositorio completo requiere un disco de al menos 1 TB para tener margen; conviene bajar únicamente la variante concreta que se vaya a usar.
- VRAM: las variantes más pequeñas (65.536 latentes, por ejemplo `layer_2/blocks_16k_size_4/l0_8`) caben en tarjetas de consumo como una RTX 3090 o RTX 4090, al sumar la huella del modelo base en cuantización de 16 bits (del orden de 16 GB) y el featurizer. Las variantes de 393.216 latentes requieren GPUs de datacenter como A100 80 GB o H100.
- Para ejecutar el modelo base subyacente se puede usar `llama.cpp`, `vLLM`, `TGI` u Ollama; los featurizers se cargan con la librería SAELens 6.61.0 o posterior y suelen requerir acceso a los hook points internos, lo que encaja mejor con un entorno Python (`transformers` + `sae_lens`) que con servidores de inferencia cerrados.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo / artefacto | Modelo base | Tipo | Anchura (latentes) | Capas | Metricas publicadas | Licencia |
|---|---|---|---|---|---|---|
| bsF-llama-3.1-8b (este) | Llama 3.1 8B | Block-sparse featurizer | 65.536 a 393.216 | 2, 8, 16 | FVU, dCE, muertos, inertes | No disponible |
| SAE clasicos para Llama 3.1 8B | Llama 3.1 8B | Sparse autoencoder | No disponible en esta ficha | Variable | FVU, L0 | No disponible |
| Featurizers para otros Llama | Llama 3 / Llama 2 | SAE / BSF | No disponible en esta ficha | Variable | No disponible | No disponible |

No se dispone en la información proporcionada de datos cuantitativos de terceros para construir una comparativa más fina; la diferencia principal de los BSF frente a los SAE estándar es la agrupación en bloques, que reduce la combinatoria de latentes activos y, según el autor, facilita la interpretabilidad.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no acepta prompts y no debe evaluarse con benchmarks de generación.
- Solo cubre las capas 2, 8 y 16 del residual stream de Llama 3.1 8B; cualquier análisis de capas intermedias (por ejemplo 4, 12 o 24) queda fuera del alcance.
- Depende estrictamente de SAELens 6.61.0 o posterior; versiones anteriores pueden no cargar las configuraciones.
- Las variantes de capa 16 y de mayor anchura muestran cifras elevadas de latentes muertos e inertes (hasta 785 muertos y 845 inertes en `layer_16/blocks_16k_size_12/l0_8`), lo que degrada la utilidad práctica de esas variantes si se usan sin poda.
- La licencia no está declarada en la información disponible; antes de un uso comercial o de redistribución hay que verificar las condiciones con el autor y la licencia del modelo base Llama 3.1.
- Los datos de idiomas y de cuantización no están documentados en la model card; cualquier afirmación sobre multilingüismo o despliegue en cuantización sería inferencia sobre el modelo base, no sobre el artefacto.
- El tamaño del repositorio (506,9 GB) y la proliferación de variantes suponen un coste de almacenamiento y de mantenimiento considerable; conviene fijar una única variante por experimento.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/chanind-goodfire/bsf-llama-3.1-8b
- Documentación de SAELens (requisito 6.61.0 o posterior): https://github.com/sae-forge/sae-lens
- Modelo base: `meta-llama/Llama-3.1-8B` en Hugging Face
- No se han encontrado en la información disponible otros enlaces a papers, blogs o demos.
