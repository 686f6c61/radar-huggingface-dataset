# chanind-goodfire/bsf-gemma-3-4b-pt

## Resumen

`chanind-goodfire/bsf-gemma-3-4b-pt` es una coleccion de block-sparse featurizers (BSF) entrenados sobre el modelo base `google/gemma-3-4b-pt`, publicada por el usuario `chanind-goodfire`. No es un modelo generativo: es un conjunto de herramientas de interpretabilidad mecanicista (sparse dictionary learning) que descomponen las activaciones del residual stream de Gemma 3 4B en caracteristicas dispersas y agrupadas en bloques.

El recurso resuelve un problema concreto de la investigacion en interpretabilidad: los sparse autoencoders (SAE) clasicos tratan cada latente de forma independiente, mientras que los BSF imponen una estructura de bloques de tamano fijo, lo que permite analizar unidades funcionales conjuntas y reducir el coste computacional de la codificacion dispersa mediante operaciones block-sparse.

El repositorio ocupa 32,2 GB e incluye diez variantes de featurizer entrenadas en dos capas (capa 2 y capa 8) del residual stream de Gemma 3 4B, con configuraciones de 16k, 32k y 65k bloques, tamanos de bloque de 4 y 8, y dos niveles de dispersión (L0 de 8 y 32 bloques). Su relevancia actual radica en que proporciona artefactos listos para usar con SAELens en un modelo reciente de Google, algo poco comun en la literatura de interpretabilidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Block-sparse featurizer (BSF) con activacion JumpReLU, entrenado sobre el residual stream de `google/gemma-3-4b-pt` |
| Parametros totales | No disponible (depende de la variante: hasta 262.144 latentes) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (artefacto de interpretabilidad, no modelo de lenguaje) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | Pesos para la libreria `saelens` (formato no especificado en la model card) |

## Arquitectura y entrenamiento

Cada variante es un featurizer block-sparse con activacion JumpReLU entrenado sobre la salida post-residual de una capa concreta de Gemma 3 4B: el hook point `blocks.2.hook_resid_post` para las variantes de capa 2 y `blocks.8.hook_resid_post` para la de capa 8. El diccionario se organiza en un numero fijo de bloques (16.384, 32.768 o 65.536) de tamano 4 u 8, lo que da lugar a 65.536, 131.072 o 262.144 latentes totales. La restriccion block-sparse implica que la activacion se produce a nivel de bloque completo, no de latente individual, lo que reduce el coste de inferencia y agrupa caracteristicas correlacionadas.

La model card reporta metricas de reconstruccion sobre tokens no-BOS de un conjunto held-out: FVU (varianza residual sobre varianza total) y dCE (incremento de entropia cruzada del siguiente token en nats por token al empalmar la reconstruccion). Las variantes de capa 2 alcanzan FVU entre 0,079 y 0,168 y dCE entre 0,011 y 0,045 nats; las de capa 8 son notablemente peores (FVU de 0,242 y 0,338; dCE de 0,068 y 0,243 nats), lo que sugiere que el residual stream de capas mas profundas es mas dificil de reconstruir con esta configuracion. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, ni si se uso algun tipo de regularizacion adicional aparte de la propia dispersion L0.

## Capacidades

- Descomposicion de activaciones del residual stream de Gemma 3 4B en caracteristicas interpretables agrupadas en bloques.
- Reconstruccion del residual stream con error medido (FVU y dCE) para evaluar fidelidad de la representacion.
- Analisis de caracteristicas por capa: variantes especificas para capa 2 y capa 8.
- Control de la dispersion mediante el parametro L0 (8 o 32 bloques activos por token).
- Integracion con la libreria SAELens mediante `SAE.from_pretrained`, con soporte de BSF disponible en el pull request abierto del repositorio.
- No soporta generacion de texto, tool calling, agentes, vision ni capacidades multilingues: es un artefacto de analisis, no un modelo de lenguaje.

## Casos de uso

- Analisis de mecanismos internos de Gemma 3 4B: cargar una variante de capa 2 con L0 bajo para inspeccionar que caracteristicas se activan en tokens concretos y correlacionarlas con comportamientos observados del modelo.
- Deteccion de caracteristicas asociadas a dominios especificos (codigo, multilingue, toxicidad) comparando activaciones entre prompts y midiendo la diferencia en latentes activos.
- Interpretabilidad comparada entre capas: usar las variantes de capa 2 y capa 8 del mismo tamano de bloque para estudiar como evoluciona la representacion a lo largo de la red.
- Investigacion de circuitos: combinar el featurizer con tecnicas de ablation o patching para identificar que bloques de caracteristicas contribuyen a una prediccion concreta.
- Evaluacion de metodos de diccionario disperso: usar las metricas FVU y dCE publicadas como linea base para comparar nuevos entrenamientos de BSF o SAE sobre el mismo modelo.
- Monitorizacion de seguridad en investigacion: identificar bloques que se activan de forma consistente ante contenido sensible y usarlos como sondas en estudios de alineacion.
- Docencia y divulgacion: explicar el concepto de diccionario disperso estructurado en bloques con un artefacto real y metricas reproducibles sobre un modelo de 4B parametros.

## Benchmarks y rendimiento

La model card proporciona metricas de reconstruccion por variante sobre tokens no-BOS de un conjunto held-out. No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) porque el artefacto no es un modelo generativo.

| Variante | Capa | Bloques | Tamano bloque | Latentes | L0 bloques | L0 latentes | FVU | dCE (nats) | Muertos | Inertes |
|---|---|---|---|---|---|---|---|---|---|---|
| `layer_2/blocks_16k_size_4/l0_8` | 2 | 16.384 | 4 | 65.536 | 8,00 | 32,0 | 0,168 | 0,045 | 7 | 30 |
| `layer_2/blocks_16k_size_4/l0_32` | 2 | 16.384 | 4 | 65.536 | 32,02 | 128,1 | 0,130 | 0,023 | 8 | 29 |
| `layer_2/blocks_16k_size_8/l0_8` | 2 | 16.384 | 8 | 131.072 | 8,01 | 64,1 | 0,129 | 0,027 | 4 | 25 |
| `layer_2/blocks_16k_size_8/l0_32` | 2 | 16.384 | 8 | 131.072 | 31,98 | 255,9 | 0,096 | 0,014 | 5 | 21 |
| `layer_2/blocks_32k_size_8/l0_8` | 2 | 32.768 | 8 | 262.144 | 8,00 | 64,0 | 0,106 | 0,020 | 23 | 110 |
| `layer_2/blocks_32k_size_8/l0_32` | 2 | 32.768 | 8 | 262.144 | 31,95 | 255,6 | 0,079 | 0,011 | 21 | 49 |
| `layer_2/blocks_65k_size_4/l0_8` | 2 | 65.536 | 4 | 262.144 | 7,99 | 32,0 | 0,117 | 0,023 | 54 | 330 |
| `layer_2/blocks_65k_size_4/l0_32` | 2 | 65.536 | 4 | 262.144 | 32,03 | 128,1 | 0,088 | 0,012 | 92 | 173 |
| `layer_8/blocks_16k_size_4/l0_8` | 8 | 16.384 | 4 | 65.536 | 7,98 | 31,9 | 0,338 | 0,243 | 4 | 18 |
| `layer_8/blocks_16k_size_4/l0_32` | 8 | 16.384 | 4 | 65.536 | 31,92 | 127,7 | 0,242 | 0,068 | 18 | 36 |

FVU = varianza residual / varianza total; dCE = incremento de entropia cruzada del siguiente token (nats/token) al empalmar la reconstruccion; muertos = bloques que nunca se activan en el conjunto held-out; inertes = bloques que se activan en menos de 1e-5 de los tokens (incluye los muertos).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita en la informacion proporcionada. El repositorio completo ocupa 32,2 GB, pero el uso tipico requiere cargar una sola variante, no las diez.
- GPU recomendadas: no disponibles. Por el tamano de las variantes (hasta 262.144 latentes con bloques de 4 u 8), se espera que las variantes grandes requieran GPU con al menos 16-24 GB de VRAM, pero no hay datos confirmados.
- Compatibilidad con GPU de consumo: no confirmada en la informacion disponible.
- Opciones de despliegue: la unica via documentada es la libreria `saelens` mediante `SAE.from_pretrained`, con soporte de BSF en el pull request abierto de SAELens. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de artefacto.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se han publicado comparativas con otros featurizers en la informacion disponible. Como referencia estructural, los BSF se diferencian de los SAE clasicos (por ejemplo, los publicados por Anthropic o los disponibles en SAELens para otros modelos) en que agrupan latentes en bloques de tamano fijo y aplican dispersión a nivel de bloque, lo que cambia el equilibrio entre fidelidad de reconstruccion y coste computacional. No hay datos comparativos numericos en la informacion proporcionada para establecer una comparativa cuantitativa con alternativas concretas.

## Limitaciones y advertencias

- El artefacto no es un modelo generativo: no puede usarse para generacion de texto, codigo, razonamiento ni ninguna tarea de inferencia estandar.
- La licencia no esta declarada en la informacion disponible, lo que impide confirmar si su uso comercial esta permitido.
- Las variantes de capa 8 muestran una fidelidad de reconstruccion notablemente inferior (FVU de 0,242 y 0,338) frente a las de capa 2 (FVU de 0,079 a 0,168), por lo que su uso en analisis de capas profundas debe hacerse con cautela.
- Las variantes con 65.536 bloques presentan un numero elevado de bloques muertos (54 y 92) e inertes (330 y 173), lo que indica que parte del diccionario no se aprovecha en el conjunto held-out.
- El soporte de BSF en SAELens depende de un pull request abierto (no fusionado en el momento de la publicacion), por lo que la carga puede fallar en versiones estables de la libreria.
- El numero de descargas (10) y likes (0) es muy bajo, lo que sugiere poca validacion comunitaria del artefacto.
- La model card no documenta el dataset de entrenamiento ni el numero de tokens, lo que limita la reproducibilidad.
- No hay informacion sobre sesgos, alucinacion ni comportamiento multilingue porque el artefacto no genera texto.

## Enlaces

- Hugging Face: https://huggingface.co/chanind-goodfire/bsf-gemma-3-4b-pt
- Pull request de SAELens con soporte de BSF: https://github.com/decoderesearch/SAELens/pull/844
- Modelo base sobre el que se entrena: https://huggingface.co/google/gemma-3-4b-pt
