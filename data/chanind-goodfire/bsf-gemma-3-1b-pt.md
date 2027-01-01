# chanind-goodfire/bsf-gemma-3-1b-pt

## Resumen

BSF-gemma-3-1b-pt es un conjunto de block-sparse featurizers (BSF), una variante de autoencoder disperso (SAE) con activacion JumpReLU, entrenados sobre el modelo de lenguaje google/gemma-3-1b-pt. Lo publica el usuario de Hugging Face chanind-goodfire y su proposito no es generar texto, sino descomponer las activaciones internas del modelo base en caracteristicas interpretables y dispersas en bloques. Es una herramienta de interpretabilidad mecanistica orientada a investigadores que quieren analizar que representa el modelo en capas concretas.

El repositorio cubre tres puntos de enganche del residual stream (capas 1, 6 y 12, hooks blocks.1.hook_resid_post, blocks.6.hook_resid_post y blocks.12.hook_resid_post) y multiple variedad de configuraciones: entre 16.384 y 65.536 bloques, tamanos de bloque de 4, 8 y 12, y niveles de activacion dispersa L0 de 8, 16, 32 y 96 bloques. El numero de latentes resultante va de 65.536 hasta 393.216. Su relevancia actual radica en que el formato block-sparse y la libreria SAELens permiten analizar modelos pequenos de la familia Gemma 3 en GPUs de consumo, con metricas de reconstruccion (FVU y dCE en nats) publicadas para cada configuracion.

El tamano del repositorio es de 125,7 GB, lo que refleja que contiene decenas de featurizers entrenados de forma independiente. La licencia y los idiomas no estan declarados en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Autoencoder disperso en bloques (block-sparse featurizer) con activacion JumpReLU, entrenado sobre el residual stream de google/gemma-3-1b-pt |
| Parametros totales | No disponible (depende de la configuracion: entre 65.536 y 393.216 latentes) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (el modelo base es multilingue, pero este repo no declara idiomas) |
| Licencia | No disponible |
| Formato de pesos | Pesos compatibles con la libreria saelens (formato exacto de fichero no disponible) |

## Arquitectura y entrenamiento

Cada featurizer es un autoencoder disperso que proyecta las activaciones del residual stream del modelo base (gemma-3-1b-pt, 1.000 millones de parametros aproximados) a un espacio de latentes organizados en bloques. La activacion es JumpReLU, lo que permite encender o apagar bloques completos y controlar de forma explicita el nivel de dispersion L0 (numero de bloques activos por token). La salida se reconstruye al espacio original del residual stream, de modo que el featurizer se usa para interpretar las representaciones internas, no para generar texto.

El repositorio incluye configuraciones para tres capas (1, 6 y 12) y tres tamanos de bloque (4, 8 y 12), con 16k, 32k o 65k bloques totales. Cada configuracion reporta FVU (fraccion de varianza no explicada), dCE en nats (cambio en la perdida de entropia cruzada al sustituir las activaciones por la reconstruccion) y el numero de latentes muertos (dead) e inertes (inert). Los datos de entrenamiento (corpus, numero de tokens, si hubo ajuste con RLHF) no estan disponibles en la informacion proporcionada. El modelo base google/gemma-3-1b-pt es un transformer de la familia Gemma 3; los detalles de su entrenamiento no se recogen en esta ficha porque corresponden a otra publicacion.

## Capacidades

- Extraccion de caracteristicas interpretables del residual stream en las capas 1, 6 y 12 de gemma-3-1b-pt.
- Control explicito de dispersion mediante bloques activos (L0 de 8, 16, 32 o 96 bloques por token).
- Reconstruccion de activaciones con metricas publicadas de fidelidad: FVU entre 0,009 y 0,061 en las configuraciones listadas, y dCE entre 0,005 y 0,302 nats.
- Analisis comparativo entre capas y granularidades de bloque para estudiar como cambia la representacion a lo largo de la red.
- Pieza compatible con el ecosistema SAELens (requiere SAELens 6.61.0 o posterior) para cargar featurizers con SAE.from_pretrained.
- No incluye generacion de texto, vision, audio ni tool calling; es una herramienta de analisis de representaciones.
- No dispone de modo de razonamiento (thinking) ni de soporte de agentes.

## Casos de uso

- Investigacion de interpretabilidad mecanistica: cargar una configuracion (por ejemplo, layer_1/blocks_16k_size_4/l0_8) y estudiar que bloques se activan ante un corpus concreto para identificar caracteristicas asociadas a conceptos o dominios.
- Analisis de diferencias entre capas: comparar FVU y dCE entre capa 1, capa 6 y capa 12 para localizar donde se concentra la informacion semantica frente a la sintactica en gemma-3-1b-pt.
- Deteccion de caracteristicas muertas o inertes: emplear las columnas dead e inert de cada configuracion para seleccionar featurizers con menor perdida de latentes, o para diagnosticar problemas de entrenamiento en experimentos propios.
- Auditoria de sesgos o comportamientos del modelo base: localizar direcciones o bloques correlacionados con tokens sensibles y cuantificar su efecto con dCE.
- Seleccion de configuracion para entrenamiento de nuevos SAE: usar las metricas publicadas (FVU, dCE, L0 efectivo) como linea base para elegir el tamano de bloque y el nivel de dispersion mas adecuados.
- Reproduccion de experimentos con SAELens: validar el pipeline de carga de featurizers y la integracion en scripts de interpretabilidad existentes con la misma API.
- Docencia y formacion: disponer de un caso real de SAE block-sparse entrenado sobre un modelo abierto de 1.000 millones de parametros para ilustrar conceptos de accion esparsificada y latentes polisemanticos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tarea (MMLU, HumanEval, GSM8K y similares) en la informacion disponible. Como metrica interna de reconstruccion, el autor publica las siguientes cifras para una seleccion representativa de configuraciones:

| Configuracion | Capa | Bloques | Tamano de bloque | Latentes | L0 bloques | L0 latentes | FVU | dCE (nats) | Dead | Inert |
|---|---|---|---|---|---|---|---|---|---|---|
| layer_1/blocks_16k_size_4/l0_8 | 1 | 16.384 | 4 | 65.536 | 8,00 | 32,0 | 0,038 | 0,054 | 3 | 5 |
| layer_1/blocks_16k_size_4/l0_96 | 1 | 16.384 | 4 | 65.536 | 95,97 | 383,9 | 0,018 | 0,010 | 30 | 32 |
| layer_1/blocks_32k_size_12/l0_32 | 1 | 32.768 | 12 | 393.216 | 31,98 | 383,7 | 0,009 | 0,005 | 33 | 44 |
| layer_6/blocks_16k_size_4/l0_8 | 6 | 16.384 | 4 | 65.536 | 7,99 | 32,0 | 0,049 | 0,146 | 1 | 4 |
| layer_6/blocks_65k_size_4/l0_96 | 6 | 65.536 | 4 | 262.144 | 95,84 | 383,4 | 0,017 | 0,022 | 26 | 40 |
| layer_12/blocks_16k_size_4/l0_8 | 12 | 16.384 | 4 | 65.536 | 7,98 | 31,9 | 0,061 | 0,302 | 0 | 0 |
| layer_12/blocks_32k_size_8/l0_32 | 12 | 32.768 | 8 | 262.144 | 31,96 | 255,7 | 0,022 | 0,062 | no disponible | no disponible |

No se dispone de comparacion con otros SAE o block-sparse featurizers del mismo modelo base en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada: no disponible. El repositorio completo ocupa 125,7 GB, pero cada featurizer se carga de forma independiente.
- El featurizer con menos latentes (65.536 latentes) es el mas ligero; los de 393.216 latentes son los mas pesados en memoria. Dado que la capa 1 y la capa 12 tienen dimensiones de residual stream del orden de 1.000 elementos, el susto de pesos de un encoder y decoder puede estar en el rango de cientos de megabytes por configuracion, pero no se ha confirmado en la informacion.
- GPU recomendadas: no disponibles. Un featurizer de este tamano deberia ejecutarse en GPU de gama media o incluso en CPU para extraccion de caracteristicas offline, pero no hay datos oficiales.
- Encaje en consumer GPU: probable para las configuraciones de 16k bloques, no confirmado para las de 65k bloques y 393.216 latentes.
- Opciones de despliegue: SAELens (SAE.from_pretrained), con PyTorch como backend subyacente. No aplican vLLM, llama.cpp u Ollama, ya que no se trata de un modelo generativo.
- Latencia y throughput: no disponibles.
- Requisito adicional: SAELens 6.61.0 o superior.

## Comparativa con modelos similares

| Modelo | Tipo | Latentes | Capas cubiertas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| chanind-goodfire/bsf-gemma-3-1b-pt | Block-sparse featurizer (JumpReLU) sobre gemma-3-1b-pt | 65.536 a 393.216 | 1, 6, 12 | No disponible | Hugging Face, 8.802 descargas |
| SAE clasico sobre gemma-3-1b-pt | Sparse autoencoder estandar | No disponible en esta ficha | No disponible | No disponible | No disponible |
| SAELens para otros modelos (p. ej. gemma-2) | SAE o BSF en otros modelos base | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de otros block-sparse featurizers comparables en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo generativo: no debe usarse para generar texto ni responder preguntas. Su unica funcion es descomponer las activaciones internas de gemma-3-1b-pt.
- Solo es aplicable a google/gemma-3-1b-pt. Cargarlo con otro modelo da resultados sin sentido porque la dimension del residual stream y las representaciones no coinciden.
- La licencia no esta declarada en el repositorio; no se puede asumir uso comercial sin consultar al autor ni la licencia del modelo base.
- Requiere SAELens 6.61.0 o posterior; versiones anteriores no cargaran los featurizers.
- La mayor parte de las configuraciones se centran en las capas 1, 6 y 12; no se cubren todas las capas de gemma-3-1b-pt.
- Las metricas dead e inert muestran una variabilidad considerable entre configuraciones (por ejemplo, 555 latentes muertos en layer_6/blocks_32k_size_12/l0_32 frente a 0 en layer_12/blocks_16k_size_4/l0_8), lo que indica que algunas configuraciones tienen sustancialmente mas latentes inutilizados.
- Riesgo de alucinacion no aplica en el sentido de generacion, pero si de interpretacion: un BSF no garantiza que los bloques correspondan a conceptos humanos comprensibles; cualquier conclusion debe validarse con experimentos de intervencion.
- Sesgos: no se declaran sesgos del featurizer; hereda las representaciones del modelo base, que pueden contener sesgos sociales, de genero o culturales, no documentados en esta ficha.
- No se dispone de informacion sobre corpus de entrenamiento de los featurizers, numero de tokens vistos ni metodo de ajuste (solo se describe JumpReLU y el hook point de entrenamiento).

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/chanind-goodfire/bsf-gemma-3-1b-pt
- Carga en Python: from sae_lens import SAE; SAE.from_pretrained("chanind-goodfire/bsf-gemma-3-1b-pt", "layer_1/blocks_16k_size_4/l0_8")
- Documentacion de SAELens: https://github.com/safety-research/SAELens
- Modelo base: https://huggingface.co/google/gemma-3-1b-pt
- No se han encontrado papers, blogs ni demos adicionales en la informacion proporcionada.
