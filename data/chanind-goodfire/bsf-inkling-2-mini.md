# chanind-goodfire/bsf-inkling-2-mini

## Resumen

`chanind-goodfire/bsf-inkling-2-mini` es un conjunto de block-sparse featurizers (BSF, una variante de autoencoder disperso por bloques) entrenados sobre las entradas de las capas MLP del modelo base `thinkingmachines/Inkling-2-Mini-Base`. Lo publica el usuario `chanind-goodfire` y se distribuye en formato compatible con la libreria SAELens (version 6.61.0 o superior), con un total de ocho variantes entrenadas en dos capas distintas (layer 1 y layer 10 en numeracion "desenrollada" del modelo).

No es un modelo generativo: es una herramienta de interpretabilidad mecanistica que descompone activaciones internas en un diccionario de 16.384 bloques, cada uno con 4, 8 o 12 latentes segun la variante, permitiendo auditar las representaciones internas del MLP de Inkling-2-Mini. Es relevante ahora porque Inkling-2-Mini usa una arquitectura con capas reutilizadas en bucle (24 capas de pesos, 48 pasadas efectivas por token), lo que aprueba un caso no trivial de extraccion de activaciones que este repositorio resuelve con convenciones de numeracion explicitas y ejemplos de captura funcionando con hooks de PyTorch.

El repo ocupa 19,3 GB y no presenta descargas ni likes en la informacion disponible, por lo que es material reciente y poco validado por la comunidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Block-sparse featurizer (autoencoder disperso por bloques) entrenado sobre MLP inputs de `thinkingmachines/Inkling-2-Mini-Base` |
| Parametros totales | No disponible (el tamaño de cada featurizer no se detalla en la model card) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible (depende del modelo base Inkling-2-Mini, no documentado en la ficha) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | Compatible con SAELens (`SAE.from_pretrained`), formato nativo de la libreria; detalles de serializacion (safetensors u otro) no disponibles |
| Hook de activacion | `blocks.N.mlp.hook_in` (input del modulo `mlp` tras `post_attention_layernorm`) |
| Variantes publicadas | 8 (layer 1 y layer 10; block size 4, 8 y 12; L0 8 y 32) |
| Numero de bloques | 16.384 por variante |
| Latentes por variante | 65.536 / 131.072 / 196.608 segun block size (4 / 8 / 12) |
| Libreria | saelens (>= 6.61.0) |
| Modelo base | `thinkingmachines/Inkling-2-Mini-Base` |

## Arquitectura y entrenamiento

Cada variante es un Block-Sparse Featurizer (JumpReLU con estructura por bloques) que descompone las activaciones del input MLP en bloques de tamaño fijo (4, 8 o 12 dimensiones). Se publican ocho configuraciones con dos niveles de activaciones activas por token (L0 = 8 y L0 = 32 bloques), entrenadas en dos capas del modelo base: la unrolled layer 1 (equivale a weights layer 1) y la unrolled layer 10 (primera pasada de weights layer 10).

La metrica de calidad se documenta con FVU (varianza residual sobre varianza total) y dCE (incremento de cross-entropy en nats/token al sustituir la activacion por su reconstruccion, sobre tokens de held-out). En layer 1 las metricas son: FVU 0,177 (size 8, L0 8), 0,122 (size 8, L0 32), 0,153 (size 12, L0 8), 0,097 (size 12, L0 32), con dCE en torno a 0,000 nats. En layer 10: FVU 0,454/0,353/0,399/0,297 respectivamente y dCE de 0,001 nats. Los valores bajos de dCE indican que la reconstruccion apenas perturba la prediccion del modelo.

El detalle tecnico clave es que Inkling-2-Mini-Base tiene 24 capas de pesos pero ejecuta las capas 6-17 tres veces, de modo que cada token atraviesa 48 capas efectivas. La ficha usa numeracion "unrolled" 0-47 siguiendo la convencion de Neuronpedia: layers 0-5 corresponden a weights 0-5, 6-17 a weights 6-17 en primera pasada, 18-29 a weights 6-17 en segunda pasada, 30-41 a weights 6-17 en tercera pasada y 42-47 a weights 18-23. Un hook en una capa en bucle se dispara tres veces por forward, por lo que el codigo de la model card muestra como seleccionar la pasada correcta con un contador y tambien menciona `LoopedHookedProxyLM` de SAEDashboard.

El entrenamiento de los featurizers se hace sobre tokens del corpus del modelo base sin BOS prepended (`prepend_bos: false` en la config de SAELens), y el escalado de la entrada esta plegado en los pesos, por lo que se deben pasar activaciones en bruto.

## Capacidades

- Extraccion de caracteristicas dispersas sobre activaciones internas de la capa MLP de Inkling-2-Mini-Base.
- Analisis de interpretabilidad mecanistica: inspeccion de representaciones por capa y por pasada del bucle.
- Deteccion y categorizacion de bloques muertos (`dead` = bloques que nunca se activan en held-out) e inertes (`inert` = activan en menos de 1e-5 de tokens). Por variante: entre 0 y 20 bloques muertos y entre 0 y 133 inertes.
- Integracion con SAELens 6.61.0+ y con SAEDashboard mediante la convencion de hooks `blocks.N.mlp.hook_in`.
- Compatibilidad con el modelo tambien en `transformers` via `AutoModelForImageTextToText`, lo que permite cargarlo en `bfloat16` sobre CUDA.
- No es un modelo de generacion de texto, codigo, razonamiento, vision ni tool calling por si mismo; su proposito es analizar un modelo base.
- Capacidades multilingues: no disponibles, depende del modelo base sobre el que se entrenaron.

## Casos de uso

- Auditoria de interpretabilidad de Inkling-2-Mini-Base: dado un prompt y una capa (por ejemplo layer 10), ejecutar el featurizer y obtener la lista de bloques activos para caracterizar que features estan disparandose en el MLP.
- Investigacion de representaciones en arquitecturas con capas en bucle: comparar las representaciones activadas por el mismo weights layer (por ejemplo layer 10) en primera, segunda y tercera pasada, usando layer_10, layer_22 y layer_34 respectivamente.
- Evaluacion de seguridad neuronal: aprovechar la metrica de dead/inert blocks para detectar features subutilizadas y cuantificar la cobertura real del diccionario antes de usar los featurizers en pipeline de monitorizacion.
- Estudio de efectos de ablacion: la propia ficha documenta `mean_ablation_dce_nats`, lo que permite cuantificar la contribucion de una capa MLP concreta al siguiente token, aunque el autor advierte que el efecto del MLP input es pequeno.
- Benchmarking de variantes: seleccionar entre las ocho configuraciones publicadas (block size 4/8/12 y L0 8/32) segun el trade-off FVU vs. capacidad del diccionario, para ajustar la fidelidad de reconstruccion a la tasa de activacion.
- Construccion de pipelines reproducibles con SAEDashboard: usar SAE.from_pretrained con la libreria y la convencion de layers unrolled para integrar los featurizers en dashboards de analisis de modelos.
- Formacion de equipos de research: servir como ejemplo de referencia de captura de activaciones en modelos con reutilizacion de capas, incluyendo la funcion `locate()` y la gestion de hooks en ficheros de ejemplo de la model card.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la informacion disponible: los numeros publicados son solo metricas de calidad del autoencoder. Se reproducen a continuacion:

| Variante | Layer unrolled | Weights layer | Blocks | Block size | Latentes | L0 blocks | L0 latents | FVU | dCE (nats) | Dead | Inert |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `layer_1/blocks_16k_size_8/l0_8` | 1 | 1 | 16.384 | 8 | 131.072 | 7,98 | 63,9 | 0,177 | 0,000 | 3 | 63 |
| `layer_1/blocks_16k_size_8/l0_32` | 1 | 1 | 16.384 | 8 | 131.072 | 31,93 | 255,4 | 0,122 | -0,000 | 7 | 25 |
| `layer_1/blocks_16k_size_12/l0_8` | 1 | 1 | 16.384 | 12 | 196.608 | 7,98 | 95,8 | 0,153 | -0,000 | 20 | 133 |
| `layer_1/blocks_16k_size_12/l0_32` | 1 | 1 | 16.384 | 12 | 196.608 | 31,97 | 383,6 | 0,097 | 0,000 | 15 | 32 |
| `layer_10/blocks_16k_size_4/l0_8` | 10 | 10 | 16.384 | 4 | 65.536 | 8,00 | 32,0 | 0,454 | 0,001 | 0 | 0 |
| `layer_10/blocks_16k_size_4/l0_32` | 10 | 10 | 16.384 | 4 | 65.536 | 31,92 | 127,7 | 0,353 | 0,001 | 0 | 0 |
| `layer_10/blocks_16k_size_8/l0_8` | 10 | 10 | 16.384 | 8 | 131.072 | 8,00 | 64,0 | 0,399 | 0,001 | 0 | 0 |
| `layer_10/blocks_16k_size_8/l0_32` | 10 | 10 | 16.384 | 8 | 131.072 | 31,93 | 255,4 | 0,297 | 0,001 | 0 | 0 |

`FVU` = residuo / varianza total; `dCE` = incremento de cross-entropy del siguiente token (nats/token) al insertar la reconstruccion solo en esa llamada; ambos sobre tokens de held-out. `Dead` = bloques que nunca se activan; `Inert` = bloques que se activan en menos de 1e-5 de documentos de held-out (incluye los muertos).

## Requisitos de hardware

- VRAM estimada para los featurizers: no disponible explicitamente; el repo completo ocupa 19,3 GB y contiene las ocho variantes, por lo que un featurizer individual debe cargarse de forma selectiva con `SAE.from_pretrained(..., "<variante>")` para no reservar todos los pesos.
- El codigo de ejemplo de la model card usa `device="cuda"` tanto para el modelo base (en `bfloat16`) como para el SAE; no se especifica un minimo de VRAM. Un modelo base de 24 capas de pesos en bfloat16 requiere espacio adicional para los pesos y las activaciones del forward, fuera del alcance de esta ficha.
- GPU recomendadas por modelo: no disponibles en la informacion proporcionada. Se asume una GPU CUDA con VRAM suficiente para Inkling-2-Mini-Base en `bfloat16` mas el featurizer seleccionado; no se detalla si cabe en consumer (RTX 4090, etc.).
- Opciones de despliegue: SAELens >= 6.61.0 (via `SAE.from_pretrained`), y carga del base con `transformers` (`AutoModelForImageTextToText`) en `bfloat16`. La model card tambien menciona SAEDashboard con `LoopedHookedProxyLM` para la gestion de capas en bucle. No se documentan soportes para llama.cpp, Ollama, vLLM ni TGI (no aplican a un featurizer de interpretabilidad).
- Latencia y throughput: no disponibles. La captura requiere un forward completo del modelo base mas una pasada de `sae.encode`; al menos es un solo forward sin cache (`use_cache=False`).

## Comparativa con modelos similares

| Modelo | Tipo | Capas cubiertas | Bloques / latentes | Metricas | Licencia |
|---|---|---|---|---|---|
| `chanind-goodfire/bsf-inkling-2-mini` | Block-sparse featurizer (JumpReLU por bloques) | unrolled layers 1 y 10 de Inkling-2-Mini-Base | 16.384 bloques; 65.536-196.608 latentes segun variante | FVU 0,097-0,454; dCE 0,000-0,001 nats | no disponible |
| SAEs de Neuronpedia para Inkling 2 Mini (`neuronpedia/inkling-2-mini-saes`, referenciado en la ficha) | SAEs por capa | Mismo modelo base, convencion de 48 capas unrolled | no disponible en la informacion proporcionada | no disponible | no disponible |
| SAEs clasicos de SAELens (por ejemplo sobre otros modelos base) | Sparse autoencoders (no block-sparse) | segun modelo base | habitualmente miles a millones de latentes | no disponible comparativo | variable segun autor |

La comparativa detallada frente a los SAEs de Neuronpedia no es posible con los datos disponibles; la ficha solo menciona que comparten convencion de numeracion de las 48 capas unrolled.

## Limitaciones y advertencias

- Es un featurizer de interpretabilidad, no un modelo de lenguaje: no genera texto, codigo ni respuestas. Usarlo como si fuera un LLM es incorrecto.
- Cobertura parcial del modelo: solo se entrenan variantes para dos capas (unrolled layer 1 y 10). No hay cobertura documentada del resto de capas (incluidas las pasadas segunda y tercera de las capas en bucle).
- Advertencia sobre el hook en modelos con bucle: un hook sobre una capa en bucle se dispara tres veces por forward; si no se selecciona la pasada correcta con logica como la funcion `locate()` de la model card, se leen activaciones equivocadas.
- Tokenizacion: hay que evitar anteponer `<|begin_of_text|>`. La config de SAELens usa `prepend_bos: false`; el modelo base no vio BOS al inicio de las secuencias y la perdida empeora con el.
- Escalado de activaciones: el input scaling esta plegado en los pesos del SAE, por lo que se deben pasar activaciones sin normalizar (raw).
- Bloques muertos e inertes: en layer 1 hay variantes con hasta 133 bloques inertes (de los cuales hasta 20 muertos), lo que reduce la cobertura efectiva del diccionario. En layer 10 todas las variantes publicadas tienen cero muertos e inertes, pero los FVU son mas altos (hasta 0,454).
- Riesgo de alucinacion del LLM subyacente: las representaciones extraidas reflejan el comportamiento del modelo base Inkling-2-Mini-Base; los sesgos y artefactos del base se propagan a cualquier analisis que se haga con estos featurizers.
- Licencia no disponible: no se especifican terminos de uso comercial ni condiciones de redistribucion. Es un riesgo legal relevante antes de integrar los pesos en productos o publicaciones; conviene verificar la licencia del modelo base `thinkingmachines/Inkling-2-Mini-Base` de forma independiente.
- Idiomas soportados: no disponibles en la informacion proporcionada; dependen del corpus con el que se entrenaron y del modelo base.
- Tamano del repo (19,3 GB) y falta de descargas/likes: material muy reciente y sin validacion de la comunidad.
- No se publica informacion sobre cuantizacion, optimizacion de inferencia ni requisitos de hardware concretos para produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/chanind-goodfire/bsf-inkling-2-mini
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini-Base
- SAEs de Neuronpedia para Inkling 2 Mini (referenciados en la ficha): https://huggingface.co/neuronpedia/inkling-2-mini-saes
- Libreria SAELens: https://github.com/safety-research/sae-lens
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion disponible.
