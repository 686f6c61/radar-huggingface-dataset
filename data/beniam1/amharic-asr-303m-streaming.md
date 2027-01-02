# beniam1/amharic-asr-303m-streaming

## Resumen
`beniam1/amharic-asr-303m-streaming` es un modelo de reconocimiento automatico del habla (ASR) para amharico, desarrollado por el usuario beniam1 y publicado en Hugging Face. Se trata de un ajuste fino del modelo base `beniam1/amharic-asr-303m` con capacidad de decodificacion en streaming, orientado a la inferencia en dispositivo (on-device) mediante la libreria MLX de Apple. El modelo tiene 303 millones de parametros y emplea una arquitectura W2V-BERT con cabeza CTC, lo que lo situa en la categoria de modelos de convolucion/transformer auto-supervisados para voz.

Su relevancia actual radica en que combina tres factores poco habituales en el ecosistema ASR: un idioma de bajos recursos como el amharico, un modo de streaming pensado para entornos de baja latencia y un formato de cuantizacion optimizado para ejecucion local en hardware Apple. La licencia CC-BY-SA-4.0 y el acceso restringido (gated) condicionan su uso comercial y su redistribucion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | W2V-BERT con cabeza CTC (transformer auto-supervisado para voz) |
| Parametros totales | 303 millones |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el repo declara la etiqueta `quantization`) |
| Idiomas soportados | am (amharico) |
| Licencia | cc-by-sa-4.0 |
| Formato de pesos | MLX (libreria mlx); otros formatos no disponibles |
| Tamano del repositorio | 3,6 GB |
| Modo de inferencia | streaming (etiqueta `streaming`) |
| Acceso | restringido (gated), requiere aceptar condiciones |

## Arquitectura y entrenamiento
El modelo sigue la arquitectura W2V-BERT, un enfoque auto-supervisado que combina capas convolucionales para extraer caracteristicas acusticas con un transformer que modela dependencias temporales, y que en este caso se remata con una cabeza CTC (Connectionist Temporal Classification) para la transcripcion secuencia a secuencia sin alineamiento previo. La variante publicada es un ajuste fino (`base_model:beniam1/amharic-asr-303m`, con la etiqueta `base_model:finetune`) orientada a streaming, de modo que el modelo puede procesar audio en fragmentos incrementales y emitir transcripciones parciales con baja latencia.

No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de audio de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO (poco habituales en ASR). La unica referencia al corpus de datos es la etiqueta `dataset:google/WaxalNLP`, lo que sugiere que el ajuste se realizo sobre ese conjunto multilingue de lenguas africanas. Tampoco se documentan innovaciones tecnicas adicionales como atencion lineal o decodificacion especulativa.

## Capacidades
- Reconocimiento automatico del habla en amharico con salida textual.
- Decodificacion en modo streaming: procesamiento incremental del audio y emision de transcripciones parciales.
- Ejecucion en dispositivo mediante MLX, orientada a hardware Apple (chips de la serie M).
- Cabeza CTC que permite transcripcion sin necesidad de alineamientos forzados ni modelo de lenguaje externo obligatorio.
- Cuantizacion declarada en las etiquetas del repositorio, aunque los tipos concretos no estan disponibles.
- No se documentan capacidades de traduccion, vision, audio-vision, tool calling, function calling ni razonamiento multi-paso.

## Casos de uso
- Transcripcion local en dispositivos Apple: el modelo puede ejecutarse con MLX en un Mac o iPad para transcribir reuniones o notas de voz sin enviar audio a la nube, gracias a su tamano de 303 millones de parametros y su modo streaming.
- Subtitulado en directo de contenido en amharico: la decodificacion incremental permite generar subtitulos con latencia reducida en transmisiones o grabaciones, emitiendo fragmentos parciales conforme llega el audio.
- Asistentes de voz para comunidades amharoparlantes: integracion en interfaces conversacionales donde se requiere reconocimiento continuo de comandos o dictado en un idioma de bajos recursos.
- Archivado y busqueda de audio historico: transcripcion por lotes de grabaciones en amharico para habilitar indexacion y busqueda textual sobre archivos de audio.
- Accesibilidad: generacion de subtitulos para personas con discapacidad auditiva en contenido audiovisual en amharico, ejecutandose en local para preservar la privacidad.
- Investigacion en ASR de bajos recursos: punto de partida para experimentos de ajuste fino, comparacion de arquitecturas W2V-BERT/CTC o evaluacion de tecnicas de streaming en lenguas africanas.
- Prototipado de pipelines de voz en edge: validacion de latencia y consumo en hardware Apple antes de escalar a despliegues mayores.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible de forma explicita; con 303 millones de parametros en precision completa (FP32) el modelo ocupa aproximadamente 1,2 GB de pesos, y en cuantizaciones de 8 o 4 bits el requisito se reduce por debajo de 1 GB, si bien los tipos de cuantizacion concretos no estan documentados.
- GPU recomendadas: el modelo esta empaquetado para MLX, por lo que el hardware objetivo son los chips de Apple (series M1, M2, M3, M4). No se documenta soporte para GPU NVIDIA.
- Cabe en GPU de consumo: si, en equipos Apple con memoria unificada; no se confirma compatibilidad con GPUs de consumo NVIDIA (RTX 4090, etc.) al no haber pesos en formatos como GGUF o safetensors estandar.
- Opciones de despliegue: libreria MLX (indicada en el repositorio). No se documentan opciones como vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares
No se dispone de datos de rendimiento ni de especificaciones detalladas de modelos comparables en la informacion proporcionada, por lo que no es posible establecer una comparativa cuantitativa fiable.

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| beniam1/amharic-asr-303m-streaming | 303 M | no disponible | am | cc-by-sa-4.0 | MLX |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias
- Sesgos conocidos: no documentados en la informacion disponible; al tratarse de un modelo entrenado sobre un corpus especifico (WaxalNLP), es previsible un sesgo hacia el dominio y la variedad dialectal representados en ese conjunto.
- Riesgo de alucinacion: inherente a los modelos ASR con cabeza CTC; en segmentos de silencio o ruido puede generar transcripciones espurias. No hay evaluaciones publicadas de tasa de error.
- Limitaciones de contexto o idioma: el modelo solo declara soporte para amharico (`am`); no se documenta multilingue. La longitud de contexto de audio no esta disponible.
- Restricciones de licencia: CC-BY-SA-4.0 exige atribucion y compartir bajo la misma licencia las obras derivadas, lo que puede condicionar el uso comercial y la redistribucion de productos que incorporen el modelo.
- Acceso restringido (gated): es necesario aceptar las condiciones en Hugging Face antes de descargar los pesos, lo que limita la automatizacion de pipelines de despliegue.
- Dependencia de MLX: el formato de pesos esta orientado a la libreria MLX de Apple, lo que restringe el despliegue a hardware Apple y complica el uso en servidores con GPU NVIDIA.
- Uso en produccion: no hay resultados de benchmarks, latencias ni tasas de error publicadas, por lo que cualquier despliegue productivo requiere una evaluacion propia previa.

## Enlaces
- Hugging Face: https://huggingface.co/beniam1/amharic-asr-303m-streaming
- Modelo base: https://huggingface.co/beniam1/amharic-asr-303m
- Dataset referenciado: https://huggingface.co/datasets/google/WaxalNLP
- Libreria MLX: https://github.com/ml-explore/mlx
