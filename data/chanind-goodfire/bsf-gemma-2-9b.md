# chanind-goodfire/bsf-gemma-2-9b

## Resumen

`chanind-goodfire/bsf-gemma-2-9b` es un conjunto de block-sparse featurizers (BSF) —variantes de autoencoder disperso con activación JumpReLU y estructura por bloques— entrenados sobre el residual stream de `google/gemma-2-9b`. No es un modelo generativo: es un artefacto de interpretabilidad que descompone las activaciones internas de Gemma 2 9B en características dispersas y reconstruibles, pensado para analizar qué representaciones internas utiliza el modelo en cada capa.

Lo publica el usuario `chanind-goodfire` bajo la librería SAELens (requiere SAELens 6.61.0 o posterior) y expone decenas de configuraciones entrenadas en tres puntos de enganche del residual stream: `blocks.2.hook_resid_post`, `blocks.10.hook_resid_post` y `blocks.20.hook_resid_post`. Cada configuración varía el número de bloques (16K, 32K y 65K), el tamaño de bloque (4, 8 y 12) y la dispersión objetivo (L0 de 8, 16, 32 o 96 bloques activos), generando entre 65.536 y 393.216 latentes.

Su relevancia es práctica: el repositorio ocupa 432,3 GB y reúne, en un único punto de descarga con API de SAELens, una matriz sistemática de featurizers que permite comparar el compromiso entre dispersión, error de reconstrucción (FVU) y coste en nats (dCE) en distintas profundidades del modelo. Es material de referencia para equipos de interpretabilidad mecanicista que quieran estudiar representaciones de Gemma 2 9B sin entrenar sus propios SAEs desde cero.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Block-sparse featurizer (BSF) con activacion JumpReLU sobre el residual stream de Gemma 2 9B |
| Parametros totales | no disponible (depende de la configuracion: entre 65.536 y 393.216 latentes por variante) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (hereda la del modelo base, no se especifica en la model card) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | pesos compatibles con la libreria `saelens` (no se detalla el formato exacto en la model card) |

## Arquitectura y entrenamiento

El artefacto no es un transformer, sino un conjunto de diccionarios dispersos entrenados para reconstruir las activaciones del residual stream de `google/gemma-2-9b`. Cada BSF organiza sus latentes en bloques: se activan bloques completos, y dentro de cada bloque se seleccionan `block size` latentes. Por ejemplo, una variante `blocks_16k_size_8` tiene 16.384 bloques de 8 latentes, es decir, 131.072 latentes totales. La activación es JumpReLU y el repositorio incluye variantes con dispersión objetivo L0 de 8, 16, 32 y 96 bloques activos.

El entrenamiento se realizó en tres capas del residual stream de Gemma 2 9B: capa 2, capa 10 y capa 20 (`hook_resid_post`). Para cada configuración la model card reporta métricas de calidad: L0 efectivo en bloques y en latentes, FVU, dCE en nats y número de latentes muertos (`dead`) e inertes (`inert`). Por ejemplo, la configuración `layer_2/blocks_16k_size_4/l0_32` reporta FVU 0,092 y dCE 0,012 con 1 latente muerto y 9 inertes; la configuración `layer_10/blocks_16k_size_12/l0_32` concentra 455 latentes muertos y 472 inertes, mucha menos calidad. No se detallan en la ficha el número de tokens de entrenamiento, la composición del dataset ni si hubo ajustes de hiperparámetros más allá de los parámetros publicados.

## Capacidades

- Reconstruccion y descomposicion de activaciones internas de `google/gemma-2-9b` en caracteristicas dispersas y bloque-estructuradas.
- Analisis de interpretabilidad por capa: cubre tres puntos de gancho (`blocks.2`, `blocks.10` y `blocks.20`).
- Extraccion mediante API de SAELens: `SAE.from_pretrained("chanind-goodfire/bsf-gemma-2-9b", "<configuracion>")`, con seleccion de variante por carpeta.
- Comparacion sistematica de compromisos entre dispersion (L0), errores de reconstruccion (FVU) y cambio de perdida (dCE), con recuento de latentes muertos e inertes por configuracion.
- Conexion con benchmarks de monosemanticidad y curvas de escalado de latentes, al estilo de la investigacion de featurizers.
- No aporta generacion de texto, razonamiento, codigo, vision, tool calling ni capacidades multilingues: no es un modelo de lenguaje.

## Casos de uso

- Analisis de representaciones en investigacion: cargar un BSF de la capa 10 con `l0_32` para estudiar que caracteristicas se activan en un prompt concreto y correlacionarlas con el comportamiento del modelo base.
- Auditoria de conceptos peligrosos: usar featurizers de capas medias para localizar direcciones dispersas asociadas a temas especificos y monitorizar su activacion en produccion.
- Control y edicion de activaciones: aprovechar la estructura por bloques para intervenir sobre bloques especificos del residual stream (ablacion o amplificacion) en estudios de interpretabilidad causal.
- Comparacion de configuraciones de SAE: evaluar FVU, dCE y latentes muertos entre variantes `size_4`, `size_8` y `size_12` de un mismo numero de bloques para disenar pipelines propios de entrenamiento.
- Deteccion de caracteristicas muertas: analizar el campo `dead` e `inert` de la model card para descartar configuraciones poco utiles (por ejemplo, `layer_10/blocks_16k_size_12` con mas de 450 latentes muertos) antes de invertir recursos.
- Ensenanza de mecanistica: ilustrar la diferencia entre autoencoder disperso y featurizer por bloques con material ya entrenado sobre un modelo de 9.000 millones de parametros.
- Integracion en herramientas SAELens: cargar las variantes como objetos SAE y conectarlas a librerias de circuitos o visualizacion de activaciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card si incluye, para cada variante, metricas de reconstruccion propias del SAE:

| Configuracion | Bloques | Tamanos de bloque | Latentes | L0 bloques | L0 latentes | FVU | dCE (nats) | Dead | Inert |
|---|---|---|---|---|---|---|---|---|---|
| `layer_2/blocks_16k_size_4/l0_32` | 16,384 | 4 | 65,536 | 31,89 | 127,6 | 0,092 | 0,012 | 1 | 9 |
| `layer_2/blocks_32k_size_12/l0_32` | 32,768 | 12 | 393,216 | 31,90 | 382,8 | 0,043 | 0,004 | 7 | 16 |
| `layer_10/blocks_16k_size_8/l0_32` | 16,384 | 8 | 131,072 | 31,88 | 255,0 | 0,137 | 0,016 | 4 | 25 |
| `layer_20/blocks_16k_size_4/l0_32` | 16,384 | 4 | 65,536 | 31,90 | 127,6 | 0,231 | 0,089 | 2 | 7 |

## Requisitos de hardware

- La carpeta completa del repositorio ocupa 432,3 GB, pero cada variante individual pesa una fraccion: las de 65.536 latentes rondan los pesos de un SAE pequeno; las de 393.216 latentes son las mas pesadas. No se proporciona el tamano por carpeta.
- GPU recomendada: no disponible. Para cargar y evaluar un SAE de 65K a 393K latentes sobre Gemma 2 9B se necesita tambien el modelo base, que en fp16 requiere aproximadamente 18 GB de VRAM; con cuantizacion de 8 bits, alrededor de 10 GB.
- Cabe en GPU consumer (RTX 4090 de 24 GB) si se cuantiza Gemma 2 9B; con fp16 puede requerir A100 40 GB o H100.
- Opciones de despliegue: la libreria `saelens` (requiere 6.61.0 o posterior) con `SAE.from_pretrained`. No se mencionan vLLM, llama.cpp ni TGI para estos pesos, que no son un modelo generativo.
- Latencia y throughput no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Capa / objetivo | Latentes | Dispersion | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `chanind-goodfire/bsf-gemma-2-9b` | Block-sparse featurizers sobre Gemma 2 9B | residual stream capas 2, 10 y 20 | 65.536 a 393.216 | L0 de 8 a 96 bloques | no disponible | Hugging Face, via SAELens |
| Gemma Scope (DeepMind) | SAE sobre Gemma 2 | residual stream, multiples capas | multiples tamanos | multiple | no disponible | Hugging Face |
| `google/gemma-2-9b` | Modelo base | transformer de 9B | no aplica | no aplica | Gemma License (no verificada aqui) | Hugging Face |
| SAEs de entrenamiento propio | SAE generico | residual stream | configurable | configurable | propia del autor | requiere entrenamiento |

No se dispone de comparaciones numericas entre BSF y SAEs clasicos en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo base `google/gemma-2-9b` debe cumplir su propia licencia; la del BSF no se indica en la ficha.
- Hereda sesgos, alucinaciones y limitaciones de idioma del modelo base en la medida en que el featurizer solo reconstruye sus activaciones.
- No es un sistema generativo: solo descompone activaciones internas.
- La model card indica que el codigo de uso es incompleto: fa
  lta por publicar.
- Algunas variantes tienen cientos o miles de latentes muertos e inertes (por ejemplo, `layer_10/blocks_16k_size_12/l0_32` con 455 muertos y 472 inertes), por lo que no todas las configuraciones son igual de utiles.
- El repositorio ocupa 432,3 GB: la descarga y el almacenamiento requieren planificacion.
- No se detallan datos de entrenamiento, dataset, numero de tokens ni evaluacion independiente de interpretabilidad.
- El requisito de SAELens 6.61.0 o posterior limita la compatibilidad con versiones antiguas.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/chanind-goodfire/bsf-gemma-2-9b
- Modelo base de Gemma 2 9B: no disponible en la informacion proporcionada
- Paper del metodo BSF: no disponible en la informacion proporcionada
- Documentacion de SAELens: no disponible en la informacion proporcionada
- Repositorio de codigo: no disponible en la informacion proporcionada
