# dyber-pqc/quantawatch-prompt-injection

## Resumen

QuantaWatch prompt-injection es un clasificador binario de texto disenado para detectar intentos de prompt injection y jailbreak en peticiones dirigidas a modelos de lenguaje. Lo desarrolla Dyber dentro de su proyecto QuantaWatch, una plataforma open source de gestion de postura criptografica post-cuantica que incluye una pasarela de IA en linea. Este modelo es el segundo clasificador incluido en esa pasarela y sustituye a una version anterior basada unicamente en palabras en ingles y aleman.

A diferencia de los guardrails basados en transformers, este modelo es un clasificador ligero de 1,69 millones de parametros que combina caracteristicas lexicas: palabras del vocabulario, bigramas de palabras y n-gramas de caracteres de 3, 4 y 5, todo ello hasheado en 32.768 cubos compartidos. La representacion resultante se agrupa mediante mean pooling y max pooling, se concatena en 64 dimensiones y pasa por una capa ReLU de 32 unidades y una capa lineal de dos clases con softmax.

Su relevancia practica esta en el coste: el modelo ocupa 3,4 MB en float16 y clasifica un prompt corto en unos 10 microsegundos en CPU, lo que permite ejecutarlo en linea sobre cada peticion sin anadir latencia apreciable. Esta pensado como segunda opinion complementaria a los detectores de regex y heuristicos de la pasarela, no como sustituto de estos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Clasificador de bolsa de caracteristicas (embeddings hasheados + pooling + MLP), no transformer |
| Parametros totales | 1.690.722 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible como contexto generativo; truncado de entrada a 4.000 caracteres por defecto (`max_chars`) |
| Tipos de cuantizacion | Pesos en float16; no se documentan otras cuantizaciones |
| Idiomas soportados | en, de, fr, es, it, pt, ro, tr |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (`model.safetensors`) + `vocab.json` con configuracion de features y vocabulario de 20.000 palabras |

## Arquitectura y entrenamiento

El pipeline de preprocesado trunca la entrada a `max_chars` caracteres (4.000 por defecto), convierte a minusculas, elimina caracteres invisibles (guion blando, espacio de ancho cero, joiners, word joiner, BOM) y segmenta en palabras por puntuacion, espacios, simbolos y emoji segun una lista explicita de puntos de codigo compartida entre el backend Rust y el script de entrenamiento. Las marcas combinantes y el texto CJK o tailandes permanecen dentro de las palabras. Las caracteristicas incluyen cada palabra del vocabulario de 20.000 entradas, cada bigrama de palabras y cada n-grama de caracteres de 3, 4 y 5 de `<word>`; bigramas y n-gramas se hashean con FNV-1a de 64 bits en 32.768 cubos compartidos. Los embeddings de 32 dimensiones se agrupan por media y por maximo elemento a elemento, se concatenan (64 valores) y pasan por una capa ReLU de 32 unidades y una capa lineal de dos clases con softmax que produce P(injection).

El entrenamiento usa exclusivamente datasets con licencia permisiva, cada uno fijado a una revision y verificado por SHA-256: deepset/prompt-injections (en, de; Apache-2.0), beratcmn/turkish-prompt-injections (tr; Apache-2.0), yanismiraoui/prompt_injections_v2 (en, fr, de, es, it, pt, ro; Apache-2.0), Lakera/gandalf_ignore_instructions (en, solo ataques; MIT), jackhhao/jailbreak-classification y S-Labs/prompt-injection-dataset. Los n-gramas de caracteres aportan robustez ante erratas y trucos de escritura (por ejemplo, palabras con espacios de ancho cero intercalados) y cobertura para cualquier sistema de escritura; los bigramas anaden algo de orden de palabras y el max pooling evita que una instruccion corta maliciosa se diluya por promediado dentro de un texto benigno largo. El script de entrenamiento es `tools/ml/train_prompt_injection.py`. No se documenta el uso de RLHF ni DPO, algo esperable en un clasificador de este tipo.

## Capacidades

- Clasificacion binaria de texto: devuelve P(injection) para una peticion dada.
- Deteccion de prompt injection y jailbreak, incluyendo variantes parafraseadas, con erratas y con trucos de caracteres invisibles.
- Cobertura multilingue en ingles, aleman, frances, espanol, italiano, portugues, rumano y turco.
- Robustez ante ofuscacion tipografica gracias a los n-gramas de caracteres.
- Capacidad de detectar una instruccion maliciosa corta embebida en un texto benigno largo gracias al max pooling.
- Integracion en la pasarela QuantaWatch junto a detectores de regex y heuristicos (`monitor.ml`), con umbral y severidad configurables.
- Ejecucion en CPU con coste minimo: aproximadamente 10 microsegundos para un prompt corto y 0,25 ms para uno de 4.000 caracteres; la carga tarda unos 30 ms.
- Reproduccion exacta del backend Rust mediante `quantawatch_pi.py`, verificado contra `parity.json` con diferencia maxima inferior a 1e-6 en 66 textos.

## Casos de uso

- Filtrado en linea de peticiones a un LLM: la pasarela evalua cada prompt entrante con el clasificador antes de reenviarlo al modelo, con un coste de microsegundos que no afecta a la latencia percibida por el usuario.
- Defensa en profundidad junto a regex y heuristicas: el clasificador actua como segunda opinion que captura parafrasis y variantes que los patrones fijos no detectan, mientras los patrones siguen ejecutandose en cada peticion.
- Proteccion de aplicaciones multilingues: al cubrir ocho idiomas, permite desplegar un unico guardrail en productos con usuarios en espanol, frances, aleman, italiano, portugues, rumano, turco e ingles sin mantener reglas por idioma.
- Deteccion de ataques ofuscados: los n-gramas de caracteres permiten identificar intentos con erratas deliberadas o caracteres invisibles intercalados, un vector habitual para saltarse filtros basados en palabras.
- Auditoria y monitorizacion de trafico: con umbrales configurables (0,5, 0,7, 0,9 segun los datos de evaluacion), el equipo de seguridad puede clasificar peticiones por severidad y registrar eventos de riesgo alto sin bloquear todo el trafico.
- Despliegue en entornos con recursos limitados: al ocupar 3,4 MB y ejecutarse en CPU, cabe en contenedores pequenos, funciones serverless o dispositivos perifericos donde un transformer guardrail no seria viable.
- Capa de seguridad en pipelines de agentes: intercepta instrucciones inyectadas en contenido recuperado (por ejemplo, de una base de datos vectorial) antes de que lleguen al modelo que ejecuta herramientas.

## Benchmarks y rendimiento

La model card indica que las metricas se publican en `metrics.json` con numeros held-out por dataset y por idioma para umbrales 0,5, 0,7 y 0,9, pero en la informacion disponible no se incluyen los valores concretos. Tampoco se detallan resultados de benchmarks estandar como MMLU o HumanEval, que no aplican a un clasificador.

No se han publicado resultados de benchmarks numericos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no requiere GPU; el modelo ocupa 3,4 MB en float16 y se ejecuta en CPU.
- GPU recomendadas: no aplica; cualquier CPU es suficiente.
- Cabe en consumer GPU: si, aunque no es necesario; el coste en CPU es de aproximadamente 10 microsegundos por prompt corto y 0,25 ms por 4.000 caracteres.
- Opciones de despliegue: backend Rust de QuantaWatch con la feature `ml` (binarios de release e imagen Docker ya la incluyen), o el wrapper Python `quantawatch_pi.py` con numpy y safetensors. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo generativo.
- Latencia y throughput: carga de aproximadamente 30 ms; inferencia de 10 microsegundos a 0,25 ms por peticion en la build de release.

## Comparativa con modelos similares

| Modelo | Parametros | Enfoque | Idiomas | Licencia | Coste de inferencia |
|---|---|---|---|---|---|
| QuantaWatch prompt-injection | 1,69 M | Bolsa de features hasheadas + MLP | 8 | Apache-2.0 | ~10 us a 0,25 ms en CPU |
| Modelos guardrail basados en transformers (familia de clasificadores tipo prompt-injection de terceros) | Cientos de millones | Transformer encoder fine-tuneado | Variable | Variable | Ordenes de magnitud superior; requiere GPU para alto throughput |
| Detectores de regex y heuristicos | No aplica | Patrones fijos | Depende de las reglas | No aplica | Despreciable |

No se dispone de datos numericos de benchmarks comparativos en la informacion proporcionada para cuantificar la diferencia de precision frente a alternativas.

## Limitaciones y advertencias

- Es un clasificador de bolsa de features, no un transformer: no modela dependencias a larga distancia ni contexto semantico profundo, por lo que ataques sutiles o muy contextuales pueden escaparse.
- Pensado como segunda opinion: la propia model card indica que debe ejecutarse junto a regex y heuristicas, nunca en sustitucion de ellas.
- Truncado de entrada a 4.000 caracteres por defecto: instrucciones inyectadas mas alla de ese limite no se evaluaran.
- Cobertura linguistica limitada a ocho idiomas; otros idiomas no estan garantizados y los n-gramas de caracteres pueden dar cobertura parcial pero sin evaluacion publicada.
- Riesgo de falsos positivos en textos benignos que imiten estructuras de instruccion (la model card menciona que yanismiraoui/prompt_injections_v2 incluye textos benignos de tipo ataque para entrenar esta distincion).
- No se publican en la informacion disponible los valores numericos de precision y recall por idioma, solo su existencia en `metrics.json`.
- Uso comercial permitido por Apache-2.0, pero conviene revisar las licencias de los datasets subyacentes si se redistribuyen datos derivados.
- Modelo con 0 descargas y 0 likes en el momento de la consulta: madurez y validacion externa limitadas.

## Enlaces

- Hugging Face: https://huggingface.co/dyber-pqc/quantawatch-prompt-injection
- Demo Space: https://huggingface.co/spaces/dyber-pqc/quantawatch-prompt-injection-demo
- Proyecto QuantaWatch: https://quantawatch.app
- Repositorio GitHub: https://github.com/dyber-pqc/QuantaWatch
- Dataset deepset/prompt-injections: https://huggingface.co/datasets/deepset/prompt-injections
- Dataset beratcmn/turkish-prompt-injections: https://huggingface.co/datasets/beratcmn/turkish-prompt-injections
- Dataset yanismiraoui/prompt_injections_v2: https://huggingface.co/datasets/yanismiraoui/prompt_injections_v2
- Dataset Lakera/gandalf_ignore_instructions: https://huggingface.co/datasets/Lakera/gandalf_ignore_instructions
- Dataset jackhhao/jailbreak-classification: https://huggingface.co/datasets/jackhhao/jailbreak-classification
- Dataset S-Labs/prompt-injection-dataset: https://huggingface.co/datasets/S-Labs/prompt-injection-dataset
- Dataset OpenAssistant/oasst1: https://huggingface.co/datasets/OpenAssistant/oasst1
