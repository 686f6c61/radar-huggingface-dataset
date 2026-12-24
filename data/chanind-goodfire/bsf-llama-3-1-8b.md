# chanind-goodfire/bsf-llama-3.1-8b

## Resumen

El repositorio `chanind-goodfire/bsf-llama-3.1-8b`, publicado por el usuario chanind-goodfire, no contiene un modelo de lenguaje generativo al uso, sino una coleccion de block-sparse featurizers (BSF, tambien descritos como sparse autoencoders con estructura en bloques) entrenados sobre el residual stream del modelo `meta-llama/Llama-3.1-8B`. Su proposito es la interpretabilidad mecanistica: descomponer las activaciones internas de Llama 3.1 8B en caracteristicas dispersas y legibles que permiten analizar que representaciones internas se activan ante un determinado texto.

Los featurizers se distribuyen como decenas de variantes entrenadas en cuatro capas del backbone (capas 2, 8, 16 y 23), con distintos tamanos de diccionario (16k, 32k y 65k bloques), tamanos de bloque (4, 8 y 12 latentes por bloque) y niveles de dispersion (L0 objetivo de 8 y 32 bloques). La libreria de carga es SAELens, y el repositorio ocupa 429,6 GB, lo que refleja el elevado numero de checkpoints incluidos.

Es relevante ahora porque la interpretabilidad de modelos abiertos de 8B parametros se ha convertido en una linea de trabajo activa, y este tipo de diccionarios de caracteristicas bloque-dispersas permiten estudiar representaciones internas con un coste computacional menor que los sparse autoencoders clasicos al agrupar latentes en bloques. El modelo base subyacente es Llama 3.1 8B, con 8.030 millones de parametros, arquitectura transformer densa y ventana de contexto de 128.000 tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Sparse autoencoder con estructura en bloques (block-sparse featurizer) entrenado sobre el residual stream de Llama 3.1 8B (transformer denso); activacion JumpReLU |
| Parametros totales | Hasta 393.216 latentes por checkpoint (depende de la variante: de 65.536 a 393.216 latentes); el modelo base sobre el que se entrena es Llama 3.1 8B con 8.030 millones de parametros |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica al featurizer; el modelo base Llama 3.1 8B soporta 128.000 tokens |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (heredados del modelo base Llama 3.1 8B, no declarados en la model card) |
| Licencia | No disponible |
| Formato de pesos | Pesos de SAELens (libreria `sae_lens`); no se especifica el formato de fichero concreto (safetensors/GGUF no indicado) |

Adicionalmente, la model card documenta por variante: capa (`layer`), punto de hook (`blocks.N.hook_resid_post`), numero de bloques, tamano de bloque, latentes totales, L0 de bloques, L0 de latentes, FVU, dCE en nats y numero de latentes muertos e inertes.

## Arquitectura y entrenamiento

Cada checkpoint es un block-sparse featurizer con activacion JumpReLU entrenado sobre el residual stream (`hook_resid_post`) de una capa concreta de Llama 3.1 8B. La estructura en bloques agrupa latentes en conjuntos de tamano 4, 8 o 12, y el parametro L0 controla cuantos bloques (y por tanto cuantos latentes) se activan por token: con L0 = 8 y tamano de bloque 4 se activan aproximadamente 31,9 latentes por token, mientras que con L0 = 32 y tamano 12 se alcanzan en torno a 383,4 latentes activos por token.

La model card reporta metricas de reconstruccion y calidad por variante. Los mejores valores de FVU aparecen en la capa 2 con diccionarios grandes: 0,101 (dCE 0,024 nats) para `layer_2/blocks_32k_size_12/l0_32` y 0,120 (dCE 0,028 nats) para `layer_2/blocks_16k_size_12/l0_32`. En la capa 16 las variantes de mayor tamano (`blocks_65k`) muestran un numero elevado de latentes muertos e inertes (hasta 13.846, con 12.524 muertos en `layer_16/blocks_65k_size_4/l0_8`), lo que indica que esas configuraciones no convergen satisfactoriamente con el presupuesto de datos o entrenamiento empleado. No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de regularizacion o ajuste adicionales.

## Capacidades

- Extraccion de caracteristicas dispersas sobre el residual stream de Llama 3.1 8B en las capas 2, 8, 16 y 23.
- Reconstruccion y descomposicion de activaciones: el featurizer mapea activaciones del modelo a una representacion en bloques y las reconstruye, con metricas de FVU y dCE reportadas por variante.
- Control fino de la dispersion: variantes con L0 de 8 y 32 bloques para ajustar el equilibrio entre interpretabilidad y fidelidad de reconstruccion.
- Escalado del diccionario: opciones de 16k, 32k y 65k bloques, y de 4, 8 y 12 latentes por bloque (de 65.536 a 393.216 latentes totales).
- Analisis de latentes muertos e inertes, util para diagnosticar variantes problematicas (por ejemplo, las de la capa 16 con blocks_65k).
- Integracion con SAELens mediante `SAE.from_pretrained`, requiriendo la version con soporte de block-sparse featurizer (PR abierto en el repositorio de SAELens).
- No ofrece generacion de texto, tool calling, capacidades de agente, vision ni audio: es un artefacto de interpretabilidad, no un modelo generativo.

## Casos de uso

- Investigacion de interpretabilidad mecanistica en Llama 3.1 8B: entrenar y analizar diccionarios de caracteristicas bloque-dispersas sobre cuatro capas para localizar representaciones asociadas a conceptos, sintaxis o hechos concretos.
- Analisis de circuitos y atribucion: usar las features activas por token para estudiar como fluye la informacion entre las capas 2, 8, 16 y 23 durante la generacion.
- Deteccion de caracteristicas asociadas a seguridad y sesgo: identificar latentes que se activan con contenido sensible o toxico y supervisar su comportamiento en prompts concretos.
- Comparativa de arquitecturas de diccionarios: las distintas combinaciones de bloques, tamano de bloque y L0 permiten evaluar empiricamente la relacion entre dispersion, FVU y dCE (por ejemplo, el mejor FVU de 0,101 en la capa 2 frente a 0,413 en la capa 8 con la misma configuracion).
- Diagnostico de salud de diccionarios: el recuento de latentes muertos e inertes documentado por variante permite seleccionar configuraciones utilizables en produccion de analisis (por ejemplo, descartar las configuraciones `blocks_65k` de la capa 16 con miles de latentes muertos).
- Educacion y docencia: servir como ejemplo practico de carga y uso de sparse autoencoders con SAELens para explicar tecnicas de interpretabilidad a estudiantes de machine learning.
- Auditoria de modelos base antes de su despliegue: analizar que representaciones internas del modelo base podrian responder a prompts maliciosos o a dominios concretos, informando decisiones de filtrado y mitigacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card informa de metricas de reconstruccion propias (FVU, dCE, latentes muertos e inertes) por el repositorio, de las que se incluye una muestra representativa:

| Variante | Capa | Bloques | Tamano de bloque | Latentes | L0 bloques | L0 latentes | FVU | dCE (nats) | Muertos | Inertes |
|---|---|---|---|---|---|---|---|---|---|---|
| `layer_2/blocks_16k_size_4/l0_8` | 2 | 16.384 | 4 | 65.536 | 7,98 | 31,9 | 0,212 | 0,089 | 13 | 28 |
| `layer_2/blocks_16k_size_12/l0_32` | 2 | 16.384 | 12 | 196.608 | 31,95 | 383,4 | 0,120 | 0,028 | 11 | 19 |
| `layer_2/blocks_32k_size_12/l0_32` | 2 | 32.768 | 12 | 393.216 | 31,96 | 383,5 | 0,101 | 0,024 | 65 | 102 |
| `layer_8/blocks_16k_size_4/l0_8` | 8 | 16.384 | 4 | 65.536 | 7,98 | 31,9 | 0,413 | 0,372 | 3 | 5 |
| `layer_16/blocks_16k_size_4/l0_8` | 16 | 16.384 | 4 | 65.536 | 8,00 | 32,0 | 0,361 | 0,391 | 65 | 72 |
| `layer_16/blocks_65k_size_4/l0_8` | 16 | 65.536 | 4 | 262.144 | 8,02 | 32,1 | 0,328 | 0,312 | 12.524 | 13.846 |
| `layer_23/blocks_16k_size_4/l0_32` | 23 | 16.384 | 4 | 65.536 | 32,02 | 128,1 | 0,222 | 0,221 | 40 | 82 |

## Requisitos de hardware

- Los featurizers son matrices de pesos cuyo tamano depende de la variante; el repositorio completo ocupa 429,6 GB, pero un checkpoint individual es sustancialmente menor. No se proporcionan cifras exactas de VRAM por checkpoint en la informacion disponible.
- VRAM estimada: no disponible de forma explicita. Como orientacion, un diccionario de 393.216 latentes almacenado en float32 o float16 supone gigabytes por checkpoint; se recomienda cargar una unica variante y consultar el tamano del subdirectorio concreto en Hugging Face.
- GPU recomendadas: no disponibles. Para el analisis de activaciones sera necesario ejecutar el modelo base Llama 3.1 8B (alrededor de 16 GB en fp16), por lo que se requiere como minimo una GPU de 24 GB (RTX 4090, RTX A5000) o superior (A100, H100) si se procesan lotes grandes de texto.
- Cabe en GPU de consumo (por ejemplo, RTX 4090 de 24 GB) para el modelo base en fp16, siempre que se utilice una unica variante del featurizer y se gestione la memoria de activaciones.
- Opciones de despliegue: carga mediante SAELens (`SAE.from_pretrained`) con la rama que incluye el soporte de block-sparse featurizers (PR 844 de SAELens). No se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de artefacto.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de datos sobre otros repositorios de block-sparse featurizers para Llama 3.1 8B ni sobre sparse autoencoders comparables. A continuacion se ofrece una comparativa estructural con los sparse autoencoders clasicos, que es la categoria de artefactos mas cercana, indicando donde hay informacion y donde no.

| Aspecto | Este repositorio (BSF, Llama 3.1 8B) | Sparse autoencoders clasicos (referencia generica) |
|---|---|---|
| Capas cubiertas | 2, 8, 16 y 23 | Variable segun repositorio; no disponible |
| Estructura | Bloques de 4, 8 o 12 latentes con JumpReLU | Latentes individuales, tipicamente ReLU o JumpReLU |
| Tamano de diccionario | 65.536 a 393.216 latentes | Variable; no disponible |
| Metricas reportadas | FVU, dCE, latentes muertos e inertes | Habitualmente FVU y L0; no disponible de forma comparativa |
| Licencia | No disponible | Variable; no disponible |
| Libreria | SAELens (con soporte en PR) | SAELens u otras; no disponible |

## Limitaciones y advertencias

- Artefacto de interpretabilidad, no un modelo generativo: no debe usarse para generacion de texto, codigo ni atencion al cliente; su funcion es el analisis de activaciones internas.
- Dependencia de una rama no publicada de SAELens: la carga requiere el PR 844 abierto en SAELens, lo que introduce riesgo de cambios de API y de incompatibilidad hasta que se publique.
- Variantes con degradacion clara: las configuraciones `layer_16/blocks_65k` presentan miles de latentes muertos e inertes (hasta 13.846 en `layer_16/blocks_65k_size_4/l0_8`), lo que las hace poco fiables para analisis.
- Calidad variable por capa: el FVU oscila entre 0,101 (capa 2, 32k bloque 12, L0 32) y 0,413 (capa 8, 16k bloque 4, L0 8); usar metricas de reconstruccion sin tener en cuenta la capa y la configuracion puede llevar a conclusiones erroneas.
- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido; ademas, el modelo base Llama 3.1 8B tiene su propia licencia de Meta, que debe respetarse.
- Sesgos: no se documentan analisis de sesgo del featurizer ni de las representaciones que captura; los sesgos del modelo base pueden quedar reflejados en las caracteristicas extraidas.
- Riesgo de alucinacion: no aplica a la generacion, pero si a la interpretacion; atribuir significado a latentes sin validacion empirica puede producir explicaciones erroneas.
- Idiomas: no declarados; aunque el modelo base es multilingue, no hay informacion sobre la cobertura del featurizer por idioma.
- Tamano del repositorio: 429,6 GB requiere planificacion de almacenamiento y descarga selectiva de las variantes relevantes.

## Enlaces

- Hugging Face: https://huggingface.co/chanind-goodfire/bsf-llama-3.1-8b
- Pull request de soporte en SAELens: https://github.com/decoderesearch/SAELens/pull/844
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B
