# Maxkuo/Qwen3-ASR-0.6B-zh-TW-eagle3

## Resumen

Qwen3-ASR-0.6B-zh-TW-eagle3 es un modelo borrador (draft model) de decodificacion especulativa basado en la arquitectura EAGLE-3, publicado por el usuario Maxkuo como material reproducible del informe tecnico EchoDraft. No es un modelo de reconocimiento automatico del habla por si mismo: su unica funcion es acelerar la inferencia de Maxkuo/Qwen3-ASR-0.6B-zh-TW generando candidatos de tokens que el modelo principal verifica en una sola pasada.

El modelo lee los estados ocultos de las capas 2, 14 y 25 de Qwen3-ASR-0.6B-zh-TW, los concatena y los proyecta al ancho del modelo; a partir de ahi una unica capa transformer con atencion causal y su propia cache key/value propone el siguiente token. Contiene 23,07 millones de parametros en float16, mas los 32.768 identificadores de token sobre los que puntua sus conjeturas, y ocupa 0,2 GB en el repositorio.

Su relevancia es acotada pero clara: sirve para reproducir la comparativa del informe EchoDraft y para entender el coste y el comportamiento de una linea base EAGLE-3 frente a la propuesta alternativa del autor (EchoDraft, sin atencion propia ni cache creciente). El propio autor desaconseja su uso en produccion frente a la version posterior -postnorm y el modelo draft de EchoDraft.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | EAGLE-3: proyeccion de estados ocultos de las capas 2, 14 y 25 del modelo base mas una capa decoder con self-attention causal |
| Parametros totales | 23,07 millones (float16) |
| Parametros activos | No es MoE; no aplica |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos publicados en float16; el checkpoint para vLLM ocupa 113.517.944 bytes) |
| Idiomas soportados | zh (chino, con variante tradicional zh-TW), en |
| Licencia | cc-by-sa-4.0 (el repositorio incluye tambien LICENSE-APACHE-2.0 del Qwen3-ASR original) |
| Formato de pesos | safetensors (pytorch); incluye checkpoint adaptado a vLLM en `vllm/` |

Parametros adicionales del repositorio:

| Dato | Valor |
|---|---|
| Modelo base | Maxkuo/Qwen3-ASR-0.6B-zh-TW |
| Tamano del repositorio | 0,2 GB |
| Vocabulario de conjetura | 32.768 tokens mas frecuentes de Qwen3-ASR (verificacion con vocabulario completo) |
| Pipeline tag | automatic-speech-recognition |
| Descargas / likes | 89 / 0 |
| Fecha de creacion | 2026-12-20 |
| Ultima actualizacion | 2026-12-28 |

## Arquitectura y entrenamiento

El modelo sigue la estructura de EAGLE-3 (referencia arXiv:2503.01840). En cada posicion tomados los estados ocultos de Qwen3-ASR-0.6B-zh-TW tras las capas 2, 14 y 25, se concatenan y se mapean de vuelta al ancho del modelo base. Sobre esa representacion actua una unica capa decoder con atencion causal y su propia cache key/value; la atencion cubre toda la secuencia, incluidas las posiciones de audio. Cada conjetura se puntua con los embeddings de token originales de Qwen, restringidos a los 32.768 tokens que el modelo base escribe con mayor frecuencia, mientras que la verificacion posterior emplea el vocabulario completo. Las conjeturas forman una cadena unica, sin arbol de borrador.

El entrenamiento empleo el mismo audio, transcripciones, vocabulario de borrador y ajustes de optimizador que el modelo draft de EchoDraft: transcripciones propias de Qwen sobre 98.245 segmentos (122,6 horas), AdamW con tasa 3e-4, 10 epocas e inicializacion aleatoria. El desenrollado se limita a 5 pasos con pesos 0,9^(j-1), usando la posicion t+j en el paso j; el articulo original de EAGLE-3 desenrolla mas pasos, pero aqui se igualo la 5 para dar el mismo presupuesto de entrenamiento a ambos borradores. El fichero publicado corresponde a la semilla 0 de las tres semillas evaluadas en el informe.

## Capacidades

- Generacion de conjeturas de tokens para decodificacion especulativa sobre Qwen3-ASR-0.6B-zh-TW; no transcribe audio por si solo.
- Lectura de estados ocultos internos de tres capas concretas del modelo base (2, 14 y 25).
- Atencion causal sobre la secuencia completa, incluidas las posiciones del encoder de audio, con cache key/value propia que crece durante la decodificacion.
- Puntuacion restringida a los 32.768 tokens mas frecuentes de Qwen3-ASR, con verificacion en vocabulario completo mediante el modelo principal.
- Integracion como draft EAGLE-3 en vLLM (`LlamaForCausalLMEagle3`) mediante el directorio `vllm/`, con campo `d2t` que mapea los tokens de conjetura al vocabulario de Qwen.
- Script `example.py` para transcribir un fichero con y sin el borrador y comparar tiempo, tokens por ronda, fragmentos identicos y texto.
- Cobertura limitada a los idiomas del modelo base citados en la model card: chino (zh, con orientacion zh-TW) e ingles.

## Casos de uso

- Reproduccion de la comparativa del informe EchoDraft: el fichero existe para reproducir la linea base EAGLE-3 del articulo bajo el mismo presupuesto de entrenamiento (5 pasos, 98.245 segmentos, semilla 0).
- Investigacion sobre decodificacion especulativa en ASR basado en LLM: permite medir tokens por ronda, fragmentos identicos y latencia frente al modelo draft sin atencion ni cache creciente de EchoDraft.
- Acelerar la transcripcion de segmentos en bucle con Qwen3-ASR-0.6B-zh-TW en un entorno controlado, usando `example.py` como referencia para trocear audio de mas de 30 segundos en piezas de habla.
- Servicio local con vLLM: el directorio `vllm/` permite arrancar `vllm serve` con `--speculative-config` en modo eagle3 y `num_speculative_tokens` igual a 5, tal como se describe en la model card.
- Validacion de fidelidad de salida: el autor documenta que en bfloat16 algunos fragmentos pueden diferir levemente del decodificado sin borrador por redondeos en la verificacion simultanea de varios tokens, y que en float32 las salidas son identicas; util para auditar tolerancia a cambios en contextos donde se tolera variacion minima.
- Analisis de cuellos de botella de memoria: con 23,07 millones de parametros en float16 y una cache que crece con la secuencia, el modelo sirve para cuantificar el coste adicional de un borrador con self-attention frente a alternativas sin cache.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible en el sentido de tablas MMLU, HumanEval o GSM8K, que no aplican a unn modelo de este tipo. El unico dato de rendimiento recogido en la model card es experimental y parcial: sobre una RTX 3060 Ti (8 GB) con Qwen en fp8, 5 conjeturas por ronda y 300 segmentos enviados de uno en uno (los 50 primeros de AISHELL-4, AliMeeting, AMI y Common Voice 19, y los 100 primeros de NTUML2021), con una clase draft que fusiona los embeddings de audio, el borrador escribio 3,79 tokens por ronda. El resto de esa medicion no aparece en la informacion proporcionada.

## Requisitos de hardware

- El borrador almacena 23,07 millones de parametros en float16 y el repositorio completo ocupa 0,2 GB; el checkpoint de vLLM ocupa 113.517.944 bytes. La VRAM adicional para la cache key/value del borrador no esta cuantificada en la informacion disponible.
- Entorno de referencia documentado por el autor: RTX 3060 Ti (8 GB) con Qwen3-ASR-0.6B-zh-TW en fp8, 5 conjeturas por ronda y 300 segmentos de prueba. Es el unico hardware con el que se describe una ejecucion.
- Cabe en GPU de consumo, al menos en tarjetas de 8 GB junto al modelo base cuantizado en fp8, segun la unica configuracion publicada.
- Opciones de despliegue: script en PyTorch con el paquete `qwen3-asr-draft` instalado desde git, y vLLM (probado en la nightly 0.35.0rc1.dev208, commit 9bf3920) mediante `--speculative-config '{"method": "eagle3", "model": "eagle3/vllm", "num_speculative_tokens": 5}'`.
- No es un `assistant_model` valido para transformers ni vLLM en configuracion estandar; en vLLM ademas existe una limitacion conocida: el borrador EAGLE-3 de vLLM no ve el audio, porque recibe el embedding del token de pad de audio en lugar de la salida del encoder, lo que empeora las conjeturas salvo que se implemente una subclase que fusione los embeddings multimodales.
- Latencia y throughput completos no disponibles; solo se conoce el dato de 3,79 tokens por ronda en la configuracion indicada.

## Comparativa con modelos similares

| Modelo | Funcion | Parametros | Contexto | Licencia | Estado |
|---|---|---|---|---|---|
| Maxkuo/Qwen3-ASR-0.6B-zh-TW-eagle3 | Borrador EAGLE-3 con self-attention y cache creciente | 23,07 M (float16) | No disponible | cc-by-sa-4.0 | Publicado; sustituido por la version -postnorm |
| Maxkuo/Qwen3-ASR-0.6B-zh-TW-eagle3-postnorm | Borrador EAGLE-3, version mas reciente | No disponible | No disponible | No disponible | Recomendada por el autor frente a esta |
| Maxkuo/Qwen3-ASR-0.6B-zh-TW-draft (EchoDraft) | Borrador de EchoDraft, sin self-attention ni cache creciente | No disponible | No disponible | No disponible | Recomendada por el autor para uso real |
| Maxkuo/Qwen3-ASR-0.6B-zh-TW | Modelo ASR principal, sobre el que trabaja el borrador | No disponible | No disponible | Apache-2.0 (LICENSE-APACHE-2.0 incluida) | Publicado |

Los tres borradores se entrenaron sobre el mismo audio y transcripciones (98.245 segmentos, 122,6 horas) y con el mismo presupuesto de 10 epocas y 5 pasos de desenrollado; la diferencia estructural clave es que este modelo EAGLE-3 mantiene self-attention y cache durante la decodificacion, mientras el draft de EchoDraft no.

## Limitaciones y advertencias

- No es un modelo de reconocimiento del habla: no transcribe audio por si solo y solo funciona con Qwen3-ASR-0.6B-zh-TW.
- No es un `assistant_model` intercambiable en transformers ni en vLLM estandar; requiere una integracion concreta o una subclase de `Eagle3LlamaForCausalLM` que implemente `SupportsMultiModalEmbeddings`.
- En vLLM, el borrador EAGLE-3 no recibe los embeddings de audio reales, sino los del token de pad de audio, por lo que sus conjeturas empeoran salvo que se aplique la correccion descrita por el autor; vLLM aun no incluye esa clase.
- En bfloat16, la verificacion de varios tokens a la vez introduce redondeos que pueden intercambiar elecciones casi empatadas (una muletilla, una coma) respecto al decodificado sin borrador; en float32 las salidas son identicas.
- La puntuacion de conjeturas se limita a 32.768 tokens; la verificacion usa el vocabulario completo, por lo que la cobertura de apuestas fuera de ese subconjunto depende del modelo base.
- La licencia cc-by-sa-4.0 es compartir-igual: impone obligaciones de atribucion y de licenciar derivadas bajo la misma licencia, relevante para uso comercial; el repositorio incluye ademas el LICENSE-APACHE-2.0 del Qwen3-ASR original, cuya aplicacion exacta a este fichero no se detalla.
- Las conjeturas forman una cadena unica sin arbol, lo que limita el paralelismo potencial de la especulacion.
- El entrenamiento se desenrolla 5 pasos en lugar de los mas pasos del articulo EAGLE-3, lo que condiciona la comparacion directa con implementaciones estandar.
- La version actual es sustituida por Qwen3-ASR-0.6B-zh-TW-eagle3-postnorm segun el propio autor, y no se recomienda su uso practico frente a la alternativa EchoDraft.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Maxkuo/Qwen3-ASR-0.6B-zh-TW-eagle3
- Modelo base: https://huggingface.co/Maxkuo/Qwen3-ASR-0.6B-zh-TW
- Version posterior recomendada: https://huggingface.co/Maxkuo/Qwen3-ASR-0.6B-zh-TW-eagle3-postnorm
- Borrador EchoDraft: https://huggingface.co/Maxkuo/Qwen3-ASR-0.6B-zh-TW-draft
- Informe tecnico EchoDraft (PDF): https://huggingface.co/Maxkuo/Qwen3-ASR-0.6B-zh-TW-EchoDraft/blob/75bdec634202390f96c6d9bc7000b57767b6eda4/EchoDraft-report.pdf
- Articulo EAGLE-3: https://arxiv.org/abs/2503.01840
- Codigo del paquete de borradores: https://github.com/maxkuo-gc/qwen3-asr-draft
