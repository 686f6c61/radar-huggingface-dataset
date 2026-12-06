# nassimjp/LFM2.5-2.6B-Pashto-Zi

## Resumen

LFM2.5-2.6B-Pashto-Zi es una variante experimental del modelo LiquidAI/LFM2.5-2.6B publicada por el usuario nassimjp en Hugging Face. No se trata de un modelo reentrenado, sino de una intervencion sobre el tokenizer y la matriz de embeddings del modelo base: se anaden 22 tokens nuevos para caracteres del pastun (پښتو) y otros caracteres de escritura arabe que el tokenizer original fragmentaba en varios IDs. El vocabulario pasa de 125.017 a 125.039 entradas y la matriz de embeddings se redimensiona de (128.000, 2048) a (125.039, 2048).

El modelo conserva la arquitectura y los pesos del LFM2.5-2.6B original, con 2.691.134.464 parametros totales (aproximadamente 2,6 mil millones) y una dimension de embedding de 2048. La relevancia de esta publicacion es metodologica: documenta de forma forense el proceso de cirugia de tokenizer, verifica que cada token nuevo tiene una fila de embedding independiente y comprueba que no hay filas duplicadas ni corrupcion de indices. Es, por tanto, una base preparada para un posterior preentrenamiento continuado en pastun, no un modelo que ya hable pastun.

Es importante subrayar que los 22 embeddings nuevos se inicializan aleatoriamente (rango 0,02) y no han sido entrenados. El propio autor lo advierte: la cirugia de tokenizer no confiere conocimiento linguistico. Sin un preentrenamiento continuado sobre corpus en pastun, esos tokens carecen de representaciones semanticas utiles. El modelo se distribuye con licencia Apache 2.0, igual que el modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (LFM2.5 de LiquidAI), pesos del modelo base sin modificar salvo embeddings |
| Parametros totales | 2.691.134.464 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (repo en safetensors bfloat16; no se publican GGUF) |
| Idiomas soportados | no disponible oficialmente; orientado a pastun, urdu y persa por extension de vocabulario |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers) |

Datos adicionales del tokenizer: vocabulario original 125.017, vocabulario extendido 125.039, 22 tokens nuevos, dimension de embedding 2048, dtype de la cirugia torch.bfloat16, tamano del repositorio 5,4 GB.

## Arquitectura y entrenamiento

La arquitectura subyacente es la del LiquidAI/LFM2.5-2.6B, un transformer causal de aproximadamente 2,6 mil millones de parametros con embeddings de 2048 dimensiones. Esta publicacion no modifica capas de atencion, feed-forward ni normalizacion: solo extiende el vocabulario y redimensiona la matriz de embeddings de entrada y salida, que comparten almacenamiento. No hay informacion en la model card sobre el numero de tokens de entrenamiento del modelo base, la composicion del dataset ni si hubo RLHF o DPO; esos datos corresponden a la model card original de LiquidAI, no a este repositorio.

El trabajo tecnico consiste en una auditoria de 81 atomos del tokenizer, de los cuales 59 ya existian como token unico y 22 requerian entrada nueva. Los tokens anadidos incluyen caracteres pastunes como ښ, څ, ځ, ڼ, ږ, ډ, ټ, ړ, ۍ, ې, ګ y ۀ, ademas de ە, ۃ, ۂ, ٱ y los numerales arabes orientales ۴ a ۹. Cada token recibe un ID consecutivo desde 125017 hasta 125038 y una fila de embedding independiente inicializada con rango 0,02. La verificacion forense reporta ausencia de filas duplicadas exactas, similitud coseno maxima de 0,0665 entre embeddings nuevos (par ٱ y ۴) y recarga correcta del modelo desde el Hub con vocab size 125039 y forma torch.Size([125039, 2048]).

## Capacidades

- Generacion de texto autoregresiva heredada del modelo base LFM2.5-2.6B.
- Tokenizacion explicita de 22 caracteres de escritura arabe antes fragmentados, lo que reduce el numero de tokens por caracter en textos en pastun.
- Base preparada para preentrenamiento continuado (continued pretraining) en pastun.
- Soporte de instrucciones y conversacion en la medida en que lo tenga el modelo base; no se documenta ningun ajuste adicional en este repositorio.
- Capacidades multilingues: el modelo base conserva su vocabulario original de 125.017 entradas; la extension anade cobertura para pastun, urdu y persa a nivel de tokenizer.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito en la informacion disponible.

## Casos de uso

- Investigacion en tokenizers de lenguas de bajos recursos: sirve como referencia reproducible de como auditar atomos y extender un vocabulario sin corromper IDs existentes, util para equipos que trabajen con pastun, urdu o persa.
- Punto de partida para preentrenamiento continuado en pastun: el modelo ya tiene los IDs y embeddings reservados, de modo que un equipo puede lanzar un entrenamiento causal sobre corpus pastun sin repetir la cirugia de tokenizer.
- Evaluacion de eficiencia de tokenizacion: permite medir cuantos tokens por palabra se ahorran en corpus pastunes frente al tokenizer original, con los 22 caracteres ya como atomos unicos.
- Fine-tuning supervisado (SFT) en pastun tras el preentrenamiento: la estructura de vocabulario esta lista para instruction tuning una vez que los embeddings nuevos hayan sido entrenados.
- Experimentos academicos de comparacion de estrategias de extension de vocabulario: el repositorio documenta inicializacion, distribucion de embeddings y verificaciones, lo que facilita replicar o contrastar metodos.
- Base para herramientas de normalizacion y analisis morfologico de texto pastun: al disponer de tokens de caracter unico, se simplifica el preprocesado a nivel de caracter en pipelines de NLP.
- Desarrollo de asistentes conversacionales en pastun a medio plazo: solo viable despues de un ciclo completo de preentrenamiento y ajuste; hoy no es apto para produccion en ese idioma.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de MMLU, HumanEval, GSM8K ni evaluaciones en pastun. Tampoco se reportan mediciones de perplejidad antes y despues de la extension de vocabulario.

## Requisitos de hardware

- VRAM estimada en bfloat16: aproximadamente 5,4 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica, entre 7 y 10 GB para inferencia con contexto moderado.
- VRAM estimada en cuantizacion de 8 bits: alrededor de 3 GB de pesos; en 4 bits, alrededor de 1,5 a 2 GB.
- GPU recomendadas: A100 o H100 para entrenamiento y preentrenamiento continuado; RTX 4090, RTX 3090 o L40S para inferencia y fine-tuning ligero.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas en bfloat16 y en tarjetas con 4 a 6 GB si se cuantiza, siempre que se genere el formato cuantizado a partir de los safetensors.
- Opciones de despliegue: transformers de forma nativa; vLLM y TGI tras convertir o cargar los pesos; llama.cpp u Ollama requieren conversion previa a GGUF, no incluida en el repositorio.
- Latencia y throughput: no disponibles; no se publican mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| nassimjp/LFM2.5-2.6B-Pashto-Zi | 2,69 B | no disponible | Apache 2.0 | Extension de tokenizer para pastun; embeddings nuevos sin entrenar |
| LiquidAI/LFM2.5-2.6B | 2,69 B | no disponible | Apache 2.0 | Modelo base original, sin tokens pastunes dedicados |
| Modelos multilingues de ~2-3 B (familia no especificada) | no disponible | no disponible | variable | No se dispone de datos verificables en la informacion proporcionada |

La comparacion relevante es con el modelo base: misma arquitectura y mismos pesos, con 22 tokens adicionales y una matriz de embeddings redimensionada. Frente a otros modelos de tamano similar, no hay datos de rendimiento publicados que permitan una comparacion rigurosa.

## Limitaciones y advertencias

- Los 22 embeddings nuevos estan inicializados aleatoriamente y no han sido entrenados; el modelo no adquiere conocimiento del pastun por esta cirugia.
- El modelo puede generar texto en pastun con calidad deficiente o incoherente hasta que se complete un preentrenamiento continuado.
- No se documentan sesgos especificos, pero al heredar los pesos del modelo base arrastra los sesgos de sus datos de entrenamiento originales, no descritos en este repositorio.
- Riesgo de alucinacion propio de un modelo de 2,6 B sin ajuste especifico; no se han publicado evaluaciones de fidelidad.
- La longitud de contexto no se especifica en la informacion disponible; conviene consultar la model card de LiquidAI/LFM2.5-2.6B antes de usarlo con contextos largos.
- La licencia Apache 2.0 permite uso comercial, pero el estado experimental del modelo y la falta de entrenamiento en pastun desaconsejan su uso en produccion para ese idioma.
- No se incluyen pesos cuantizados ni formato GGUF; quien quiera desplegarlo en llama.cpp u Ollama debe realizar la conversion y verificar que el vocabulario extendido se preserva correctamente.
- El repositorio tiene un volumen de descargas muy bajo (79) y una sola valoracion positiva, lo que limita la validacion por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nassimjp/LFM2.5-2.6B-Pashto-Zi
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-2.6B
- Organizacion LiquidAI en Hugging Face: https://huggingface.co/LiquidAI
