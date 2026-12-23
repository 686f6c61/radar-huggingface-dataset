# ExemplumLab/granite-4.1-3b-specialist-translation-v1

## Resumen

`ExemplumLab/granite-4.1-3b-specialist-translation-v1` es un adaptador LoRA de PEFT publicado por ExemplumLab sobre el modelo base `ibm-granite/granite-4.1-3b` de IBM. No es un modelo completo, sino un ajuste especifico de tarea orientado a traduccion de texto especializado (medico, legal y tecnico) con restricciones de glosario, marcadores de posicion y formatos regionales. El adaptador se entrena mediante SFT + LoRA sobre 450 ejemplos de entrenamiento y 150 de validacion, con una receta reproducible (`specialist-translation-sft-lora-v1`) y hashes SHA-256 verificables.

El interes practico esta en que ExemplumLab empaqueta el adaptador junto con evidencias de evaluacion reproducibles y un manifiesto de integridad, algo poco comun en adaptadores publicados en Hugging Face. El modelo base declarado tiene 3.000 millones de parametros y el adaptador se distribuye en `bf16` con licencia Apache 2.0.

La relevancia de la ficha es limitada pero clara: se trata de un adaptador muy acotado (30/30 en un pack de desarrollo de 30 casos), con cero descargas y cero likes en el momento de la consulta, y sin resultados publicados en benchmarks generales. Debe tratarse como una pieza de evaluacion tecnica, no como un modelo de proposito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base `ibm-granite/granite-4.1-3b`) con adaptador LoRA de PEFT |
| Parametros totales | 3,0 B (modelo base); parametros del adaptador no disponibles |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bf16 declarado en la model card; no se incluyen GGUF ni MLX |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador LoRA de PEFT); no se incluyen pesos fusionados |
| Libreria | peft |
| Metodo de ajuste | sft_lora |
| Revision base fijada | `c0650403e44e78ec0262dab1c90914c65b196c4e` |
| Tamano del repositorio | 0,1 GB |

## Arquitectura y entrenamiento

El adaptador se monta sobre `ibm-granite/granite-4.1-3b` mediante PEFT y se carga con `PeftModel.from_pretrained` sobre el modelo base fijado a una revision concreta. La receta de entrenamiento declarada es `specialist-translation-sft-lora-v1` (ruta `tuning/optimization/specialist-translation-sft-lora-v1/recipe.yaml`), con 60 pasos y una tasa de aprendizaje de 0,0001. El conjunto de entrenamiento es el pack `specialist-translation-basics`, con 450 ejemplos de entrenamiento y 150 de validacion, identificados por SHA-256 (`b7084806...` para el dataset y `264d62e2...` para la validacion).

No se detalla en la informacion disponible la composicion interna del dataset (proporcion de texto medico, legal y tecnico, idiomas de origen y destino, ni si hubo RLHF o DPO). Tampoco se especifica si el adaptador modula todas las capas o solo un subconjunto, ni el rango LoRA. La model card indica que el adaptador esta pensado para usarse con glosario, formatos regionales y estructura de salida incluidos en el prompt, lo que sugiere que el entrenamiento condiciona la salida a instrucciones explicitas de terminologia y formato.

## Capacidades

- Traduccion de texto especializado medico, legal y tecnico con restricciones de terminologia.
- Respeto de glosarios incluidos en el prompt (terminos obligados y prohibidos).
- Manejo de marcadores de posicion (placeholders) que deben preservarse en la traduccion.
- Aplicacion de formatos regionales (locale) indicados en la instruccion.
- Generacion de texto con estructura de salida definida por el usuario.
- Capacidad de seguir instrucciones largas con multiples restricciones simultaneas.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, vision, audio ni modo de pensamiento.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Traduccion de informes clinicos con terminologia controlada: el adaptador permite fijar un glosario de terminos medicos obligatorios y prohibidos en el prompt, de modo que la salida mantenga la nomenclatura exigida por el protocolo del centro sanitario. Es adecuado porque el entrenamiento se ha hecho especificamente sobre pares con restricciones de glosario.
- Traduccion de contratos y clausulas legales con formatos regionales: se puede indicar el locale de destino (formato de fecha, moneda, numeracion de clausulas) y el adaptador debe respetarlo, reduciendo la necesidad de post-procesado.
- Localizacion de documentacion tecnica con placeholders: en cadenas con variables (`{user}`, `%s`, etc.) el adaptador esta entrenado para preservar los marcadores, lo que evita roturas en plantillas y ficheros de recursos.
- Traduccion de fichas de producto y etiquetado regulado: util cuando la terminologia esta normalizada y no se admite variacion, por ejemplo en prospectos o fichas tecnicas de seguridad.
- Pre-traduccion asistida para revisores humanos: el adaptador genera una primera version con terminologia consistente que el traductor profesional revisa, reduciendo el tiempo de correccion terminologica.
- Evaluacion de pipelines de traduccion especializada: al incluir evidencias de evaluacion y hashes verificables, el adaptador sirve como referencia reproducible para comparar configuraciones de prompt, glosarios y formatos de salida en un entorno de I+D.
- Traduccion de documentacion interna con estructura fija: si la salida debe seguir un esquema (secciones, campos, orden), el adaptador puede condicionarse a esa estructura mediante la instruccion, siempre que se valide en el dominio concreto.

## Benchmarks y rendimiento

Los unicos datos publicados corresponden al pack de desarrollo `specialist-translation` version `2027-04`, con 30 casos:

| Pack | Version | Base | Adaptador | p50 base | p50 adaptador |
|---|---|---:|---:|---:|---:|
| specialist-translation | 2027-04 | 0/30 | 30/30 | 1461 ms | 1322 ms |

| Pack | Version | Superados | Total | Tasa | Estado |
|---|---|---:|---:|---:|---|
| specialist-translation | 2027-04 | 30 | 30 | 100,0 % | verified |

La model card advierte explicitamente de que se trata de mediciones deterministas sobre un pack de desarrollo y no de afirmaciones de capacidad general. La evidencia sellada (sealed evidence) es solo de recuento y no se incluye en la publicacion. No hay resultados de MMLU, HumanEval, GSM8K ni de otros benchmarks generales en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Como referencia orientativa del modelo base de 3 B en bf16, el peso ronda los 6 GB, pero el dato no esta confirmado en la model card.
- GPU recomendadas: no disponibles en la informacion proporcionada.
- Cabe en GPU de consumo: no confirmado; depende del modelo base y de la cuantizacion aplicada al base, no del adaptador.
- Opciones de despliegue: la model card solo documenta carga via PEFT (`PeftModel.from_pretrained`) sobre `transformers`. No se incluyen GGUF ni MLX, por lo que llama.cpp, Ollama y formatos derivados no estan soportados de serie en esta version.
- Latencia y throughput: la unica medida publicada es la mediana de latencia del pack de desarrollo, 1322 ms con adaptador frente a 1461 ms con el base, sobre entradas del pack `specialist-translation` version `2027-04`. No se especifica hardware ni lote.
- El repositorio ocupa 0,1 GB, lo que corresponde al adaptador y las evidencias, no al modelo base.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada. La naturaleza de adaptador LoRA especifico de tarea hace que la comparacion natural sea con el propio modelo base y con otros adaptadores de traduccion especializada, pero no se han encontrado datos publicados de alternativas en la informacion disponible.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| granite-4.1-3b-specialist-translation-v1 (adaptador) | 3,0 B base + LoRA | no disponible | 30/30 en pack dev `specialist-translation` | Apache 2.0 | Hugging Face, solo adaptador |
| ibm-granite/granite-4.1-3b (base) | 3,0 B | no disponible | 0/30 en el mismo pack dev | Apache 2.0 | Hugging Face |
| Alternativas de traduccion especializada | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Es un adaptador de tarea, no un modelo de proposito general: la model card lo declara explicitamente y recomienda validarlo con los propios prompts, esquemas y entorno antes de desplegarlo.
- Los resultados de evaluacion (30/30) provienen de un pack de desarrollo de 30 casos; no son una medida de capacidad general y la evidencia sellada no se publica.
- No se incluyen pesos fusionados, GGUF ni MLX: el despliegue exige cargar el adaptador sobre el modelo base fijado a la revision `c0650403...`.
- No se documentan idiomas soportados; la ausencia de esta informacion impide asumir cobertura multilingue amplia.
- No se documenta la longitud de contexto del modelo base en esta ficha; debe consultarse la model card de `ibm-granite/granite-4.1-3b`.
- Riesgo de alucinacion: no evaluado en la informacion disponible. En traduccion especializada conviene revisar terminos criticos y marcadores de posicion en la salida.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Licencia Apache 2.0: permite uso comercial, pero debe verificarse tambien la licencia y las condiciones del modelo base `ibm-granite/granite-4.1-3b`.
- El adaptador se ha entrenado con 450 ejemplos, una cantidad reducida; la generalizacion a dominios o idiomas fuera del pack `specialist-translation-basics` no esta garantizada.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en produccion por parte de terceros.
- La model card menciona etiquetas think en la documentacion de plantillas de chat; no se ha verificado su comportamiento en esta ficha.

## Enlaces

- Hugging Face: https://huggingface.co/ExemplumLab/granite-4.1-3b-specialist-translation-v1
- Modelo base: https://huggingface.co/ibm-granite/granite-4.1-3b
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la informacion disponible.
