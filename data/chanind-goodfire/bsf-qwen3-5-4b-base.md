# chanind-goodfire/bsf-qwen3.5-4b-base

## Resumen

`chanind-goodfire/bsf-qwen3.5-4b-base` no es un modelo de lenguaje, sino un conjunto de block-sparse featurizers (BSF) entrenados sobre la corriente residual del modelo base `Qwen/Qwen3.5-4B-Base`. Los BSF son una variante de autoencoder disperso (SAE) en la que las unidades latentes se agrupan en bloques y la esparsidad se impone a nivel de bloque, lo que favorece representaciones mas estructuradas y facilita el analisis de activaciones internas del modelo subyacente.

El repositorio lo publica el usuario `chanind-goodfire` bajo la libreria `saelens`, con 5.182 descargas y un tamano de 268,5 GB, coherente con la gran cantidad de variantes incluidas: distintas capas (2, 8, 16, 23), tamanos de bloque (4, 8, 12), numero de bloques (16k, 32k, 65k) y niveles de esparsidad (L0 de 8 y 32 bloques). Cada variante se identifica por una ruta como `layer_2/blocks_16k_size_4/l0_8`.

Su relevancia actual radica en el auge de la interpretabilidad mecanicista: los BSF permiten descomponer las activaciones de un LLM de 4B en caracteristicas interpretables con metricas objetivas de reconstruccion (FVU, dCE) y de salud del diccionario (latentes muertos e inertes), lo que resulta util para auditar, depurar y comprender el comportamiento interno de modelos Qwen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Block-sparse featurizer (SAE con agrupacion en bloques, activacion JumpReLU) sobre la corriente residual de `Qwen/Qwen3.5-4B-Base` |
| Parametros totales | No disponible (depende de la variante; el diccionario varia entre 65.536 y 393.216 latentes) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No aplica (es un modulo de interpretabilidad, no un modelo generativo) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (heredados del modelo base sobre el que se entrena) |
| Licencia | No disponible |
| Formato de pesos | Pesos para la libreria `saelens` (formato no detallado en la model card) |

## Arquitectura y entrenamiento

Cada featurizer es un autoencoder disperso de tipo block-sparse entrenado sobre la salida del hook `blocks.N.hook_resid_post` del modelo `Qwen/Qwen3.5-4B-Base`, es decir, sobre la corriente residual tras el bloque N del transformer. La innovacion principal frente a un SAE clasico es la organizacion en bloques: el diccionario se divide en un numero fijo de bloques (`blocks`) de tamano `block size`, y la esparsidad se controla limitando cuantos bloques se activan por token (`L0 blocks`), lo que a su vez determina el numero de latentes activos (`L0 latents`).

El repositorio cubre cuatro capas (2, 8, 16 y 23), tres configuraciones de diccionario (16.384, 32.768 y 65.536 bloques), tres tamanos de bloque (4, 8 y 12) y dos niveles de esparsidad (L0 de 8 y 32 bloques). La model card reporta metricas por variante: FVU (fraccion de varianza no explicada), dCE en nats (cambio en la perdida de entropia cruzada al sustituir la activacion por su reconstruccion), y recuentos de latentes muertos (`dead`) e inertes (`inert`). Los mejores valores de reconstruccion se observan en capas intermedias y con diccionarios grandes: por ejemplo, `layer_2/blocks_32k_size_12/l0_32` alcanza FVU 0,067 y dCE 0,004, mientras que las variantes de 65k bloques en capa 16 muestran un numero elevado de latentes muertos (hasta 4.357) e inertes (hasta 6.609).

No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de regularizacion adicionales mas alla de la esparsidad por bloques.

## Capacidades

- Extraccion de caracteristicas interpretables de las activaciones internas de `Qwen/Qwen3.5-4B-Base` en las capas 2, 8, 16 y 23.
- Reconstruccion de la corriente residual con metricas cuantitativas de fidelidad (FVU y dCE).
- Analisis de esparsidad controlada a nivel de bloque y de latente (L0 de 8 o 32 bloques; 32 a 384 latentes activos segun variante).
- Diagnostico de salud del diccionario mediante conteo de latentes muertos e inertes.
- Integracion con la libreria `saelens` mediante `SAE.from_pretrained`, requiriendo la rama del PR 844 para soporte de block-sparse featurizer.
- No es un modelo generativo: no realiza generacion de texto, razonamiento, codigo, tool calling ni agentes.

## Casos de uso

- Auditoria de representaciones internas: cargar una variante concreta (por ejemplo `layer_8/blocks_16k_size_8/l0_32`, FVU 0,162) y examinar que caracteristicas se activan ante prompts especificos para detectar sesgos o comportamientos no deseados en el modelo base.
- Investigacion en interpretabilidad mecanicista: comparar la fidelidad de reconstruccion entre capas (capa 2 frente a capa 16) para estudiar como se transforma la informacion a lo largo de la red.
- Deteccion de caracteristicas raras o de dominio: usar diccionarios grandes (32k o 65k bloques) para aislar latentes que respondan a conceptos poco frecuentes, vigilando el numero de latentes muertos reportado.
- Analisis de robustez y seguridad: monitorizar activaciones de bloques concretos ante entradas adversariales para identificar circuitos asociados a respuestas inseguras.
- Estudio de esparsidad y eficiencia: comparar variantes L0=8 frente a L0=32 para evaluar el compromiso entre interpretabilidad (menos latentes activos) y fidelidad (menor FVU y dCE).
- Docencia y divulgacion: emplear variantes pequenas (16k bloques, tamano 4, L0=8) como ejemplo didactico de descomposicion dispersa de activaciones en un LLM de 4B.
- Base para entrenar clasificadores o sondas: reutilizar los latentes del BSF como features para tareas posteriores de analisis o deteccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente reporta metricas de reconstruccion y salud del diccionario por variante, resumidas a continuacion para las configuraciones mas destacadas:

| Variante | Capa | Bloques | Tamano bloque | Latentes | L0 bloques | L0 latentes | FVU | dCE (nats) | Dead | Inert |
|---|---|---|---|---|---|---|---|---|---|---|
| `layer_2/blocks_16k_size_4/l0_8` | 2 | 16.384 | 4 | 65.536 | 7,99 | 32,0 | 0,163 | 0,033 | 50 | 116 |
| `layer_2/blocks_32k_size_12/l0_32` | 2 | 32.768 | 12 | 393.216 | 31,76 | 381,1 | 0,067 | 0,004 | 60 | 229 |
| `layer_8/blocks_16k_size_8/l0_32` | 8 | 16.384 | 8 | 131.072 | 31,93 | 255,5 | 0,162 | 0,022 | 6 | 9 |
| `layer_16/blocks_16k_size_8/l0_32` | 16 | 16.384 | 8 | 131.072 | 31,98 | 255,9 | 0,201 | 0,047 | 1 | 4 |
| `layer_16/blocks_65k_size_4/l0_8` | 16 | 65.536 | 4 | 262.144 | 8,00 | 32,0 | 0,315 | 0,200 | 4.357 | 6.609 |
| `layer_23/blocks_16k_size_4/l0_8` | 23 | 16.384 | 4 | 65.536 | 8,00 | 32,0 | 0,272 | 0,376 | 9 | 14 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. El repositorio completo ocupa 268,5 GB, pero cada variante individual es mucho menor; el tamano de un diccionario con 393.216 latentes y tamano de bloque 12, mas el decodificador, puede situarse en el orden de varios GB, aunque no se confirma en la informacion proporcionada.
- GPU recomendadas: no disponible. Al tratarse de un modulo de interpretabilidad que se ejecuta junto al modelo base `Qwen/Qwen3.5-4B-Base`, la VRAM necesaria sera la del modelo base mas la del featurizer.
- Compatibilidad con GPU de consumo: no disponible; depende del modelo base y de la variante seleccionada.
- Opciones de despliegue: la unica via documentada es la libreria `saelens` con soporte de block-sparse featurizer (PR 844), mediante `SAE.from_pretrained`. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modulo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Capa/objetivo | Diccionario | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `chanind-goodfire/bsf-qwen3.5-4b-base` | Block-sparse featurizer (JumpReLU) | Capas 2, 8, 16, 23 de Qwen3.5-4B-Base | 16k, 32k, 65k bloques; tamano 4, 8, 12 | No disponible | Hugging Face, via `saelens` (PR 844) |
| SAE clasico de `saelens` | Sparse autoencoder estandar | Distintas capas de modelos abiertos | Variable | Variable segun autor | Hugging Face |
| No disponible | - | - | - | - | - |

No se dispone en la informacion proporcionada de comparativas numericas con otros featurizers o SAE sobre el mismo modelo base.

## Limitaciones y advertencias

- No es un modelo generativo: no debe usarse para generacion de texto, codigo, razonamiento ni tareas de agente.
- Requiere la rama del PR 844 de `saelens` para cargar los pesos; hasta su publicacion, la integracion depende de codigo no fusionado.
- La licencia no esta indicada en la informacion disponible, por lo que no se puede confirmar el uso comercial.
- Los idiomas soportados no estan indicados; dependen del modelo base sobre el que se entrena.
- Algunas variantes presentan un numero elevado de latentes muertos e inertes (por ejemplo, `layer_16/blocks_65k_size_4/l0_8` con 4.357 muertos y 6.609 inertes), lo que reduce la cobertura efectiva del diccionario.
- Las metricas FVU y dCE empeoran en capas mas profundas (capa 23 con FVU 0,272 y dCE 0,376 en la variante 16k/tamano 4/L0 8), por lo que la fidelidad de reconstruccion no es uniforme entre capas.
- El repositorio completo ocupa 268,5 GB, lo que exige planificar el almacenamiento si se desea descargar todas las variantes.
- No se documentan sesgos conocidos ni riesgos de alucinacion, ya que el artefacto no genera contenido; cualquier sesgo relevante seria el del modelo base subyacente.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/chanind-goodfire/bsf-qwen3.5-4b-base
- PR de soporte de block-sparse featurizer en SAELens: https://github.com/decoderesearch/SAELens/pull/844
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B-Base
