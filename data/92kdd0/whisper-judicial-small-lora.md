# 92kdd0/whisper-judicial-small-lora

## Resumen

whisper-judicial-small-lora es un adaptador LoRA (Low-Rank Adaptation) entrenado sobre el modelo de reconocimiento automatico del habla openai/whisper-small. Lo publica el usuario 92kdd0 en Hugging Face bajo licencia Apache 2.0. El objetivo declarado, a partir del nombre y de las metricas de la model card (WER, CER, MER, WIL, KER), es la transcripcion de audio en el dominio judicial en castellano, si bien la model card no documenta explicitamente el dataset de entrenamiento ni los idiomas cubiertos.

El modelo base whisper-small es un transformer encoder-decoder de tipo seq2seq con aproximadamente 244 millones de parametros, disenado originalmente por OpenAI para transcripcion y traduccion de voz multilingue. Este adaptador no modifica la arquitectura: anade pesos LoRA entrenables sobre las capas del modelo base, lo que reduce drasticamente el coste de ajuste fino y el tamano de los artefactos distribuidos (0,8 GB en el repositorio, incluyendo pesos del adaptador y posibles checkpoints del trainer).

La relevancia de esta ficha es limitada pero instructiva: se trata de un ajuste fino de nicho, con muy pocas descargas (6) y sin likes, cuya model card esta generada automaticamente por el Trainer y contiene secciones sin completar ("More information needed"). Aun asi, los registros de entrenamiento permiten trazar la evolucion del WER y otras metricas a lo largo de 1000 pasos, lo que resulta util para evaluar la estabilidad del ajuste fino en un dominio especializado como el judicial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder seq2seq (Whisper) con adaptadores LoRA sobre el modelo base openai/whisper-small |
| Parametros totales | No disponible (el adaptador LoRA es un subconjunto; el modelo base whisper-small tiene ~244 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (whisper-small usa ventanas de audio de 30 s) |
| Tipos de cuantizacion | No disponible (el repositorio contiene safetensors del adaptador; no se documentan variantes GGUF/INT8) |
| Idiomas soportados | No disponible (la model card no especifica; el nombre sugiere castellano en dominio judicial) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se entrena sobre openai/whisper-small mediante PEFT 0.21.2 con Transformers 5.22.2 y PyTorch 2.11.0+cu130. Los hiperparametros declarados son: learning rate 3e-4, batch de entrenamiento efectivo de 64 (batch 8 con 8 pasos de acumulacion de gradiente), optimizador AdamW con betas (0.9, 0.999) y epsilon 1e-8, scheduler lineal con 100 pasos de warmup, 1000 pasos totales y precision mixta nativa (AMP). La semilla es 42. No se documenta el rango LoRA, el numero de capas adaptadas ni el dataset de entrenamiento, que la model card describe como "unknown dataset".

El registro de entrenamiento muestra una perdida de entrenamiento que cae de 0,69 a 0,0032 y una perdida de validacion que toca minimo en el paso 100 (0,4409) y luego asciende hasta 0,7221 en el paso 1000, senal clasica de sobreajuste. El WER de validacion oscila entre 22,5 % y 39,5 % segun el checkpoint; el mejor valor puntual aparece en el paso 300 (22,507 %), mientras que el checkpoint final (paso 1000) presenta un WER de 25,147 % y un WER normalizado de 12,958 %. No se documenta ninguna innovacion tecnica adicional (decodificacion especulativa, atencion lineal, etc.).

## Capacidades

- Reconocimiento automatico del habla (ASR) en el dominio judicial, presumiblemente en castellano, aunque el idioma no se declara explicitamente.
- Transcripcion de audio con normalizacion de texto (se reportan metricas WER norm y CER norm).
- Ajuste fino ligero sobre un modelo base ya multilingue, por lo que hereda parcialmente las capacidades de whisper-small.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documentan capacidades de vision ni audio mas alla de la transcripcion.
- No se documenta modo thinking ni capacidades especiales adicionales.

## Casos de uso

- Transcripcion de vistas orales y juicios: el adaptador se aplicaria sobre grabaciones de sala para generar actas textuales, aprovechando el ajuste al vocabulario y las formulas del dominio judicial.
- Generacion de actas y diligencias: a partir del audio de una comparecencia, el modelo produciria un borrador de transcripcion que un funcionario revisaria, reduciendo el tiempo de mecanografiado.
- Indexacion y busqueda de archivos judiciales: las transcripciones generadas permitirian construir indices de texto completo sobre grabaciones historicas de juzgados.
- Analisis de declaraciones de testigos: transcripcion sistematica de interrogatorios para su posterior analisis por parte de equipos juridicos, con revision humana obligatoria dada la tasa de error.
- Accesibilidad de vistas: generacion de subtitulos en directo o diferidos para personas con discapacidad auditiva en procedimientos orales.
- Prototipado de pipelines ASR especializados: el adaptador sirve como punto de partida para experimentar con ajuste fino LoRA sobre Whisper en dominios verticales, dado su bajo coste de entrenamiento y despliegue.
- Investigacion en ASR juridico: comparacion de metricas (WER, CER, MER, WIL, KER) frente al modelo base para cuantificar la ganancia del ajuste fino en un dominio concreto.

## Benchmarks y rendimiento

Los resultados declarados por el autor en la model card son los siguientes (checkpoint final, paso 1000, sobre el conjunto de evaluacion no documentado):

| Metrica | Valor |
|---|---|
| Loss (validacion) | 0,7221 |
| WER | 25,147 |
| WER normalizado | 12,958 |
| CER normalizado | 4,961 |
| MER normalizado | 12,67 |
| WIL normalizado | 20,409 |
| KER | 17,241 |

Evolucion del WER y la perdida de validacion a lo largo del entrenamiento:

| Paso | Epoch | Loss entrenamiento | Loss validacion | WER |
|---|---|---|---|---|
| 100 | 33,35 | 0,6937 | 0,4409 | 23,754 |
| 200 | 66,70 | 0,0807 | 0,5678 | 23,021 |
| 300 | 100,00 | 0,0200 | 0,6639 | 22,507 |
| 400 | 133,35 | 0,0207 | 0,6603 | 39,516 |
| 500 | 166,70 | 0,0081 | 0,7001 | 23,827 |
| 600 | 200,00 | 0,0096 | 0,7029 | 24,487 |
| 700 | 233,35 | 0,0071 | 0,7424 | 25,880 |
| 800 | 266,70 | 0,0044 | 0,7391 | 26,100 |
| 900 | 300,00 | 0,0037 | 0,7230 | 25,587 |
| 1000 | 333,35 | 0,0032 | 0,7221 | 25,147 |

No se han publicado comparaciones con otros modelos en la informacion disponible. El model-index del repositorio esta vacio (results: []), por lo que no hay resultados de benchmark estandarizados (p. ej. LibriSpeech) declarados.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador LoRA en si ocupa muy poco (0,8 GB de repositorio, incluyendo checkpoints); el modelo base whisper-small en fp32 requiere aproximadamente 1 GB de VRAM, y en fp16 alrededor de 0,5 GB. La VRAM total depende del framework y del tamano de lote de audio.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es suficiente para inferencia de whisper-small; para entrenamiento del adaptador, una RTX 3090 o superior acelera el proceso, aunque el ajuste fino LoRA es viable en GPUs de 8-12 GB.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con al menos 4 GB de VRAM para inferencia en fp16.
- Opciones de despliegue: transformers con PEFT (cargando el adaptador sobre el modelo base), y potencialmente exportacion a otros runtimes si se fusionan los pesos LoRA en el modelo base. No se documenta soporte directo en vLLM, llama.cpp, Ollama o TGI para este adaptador concreto.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| whisper-judicial-small-lora (este) | Adaptador LoRA sobre ~244 M (base) | No disponible | Apache 2.0 | Hugging Face, 6 descargas | Ajuste de nicho judicial, sin dataset documentado |
| openai/whisper-small (base) | ~244 M | Ventanas de audio de 30 s | Apache 2.0 | Hugging Face, ampliamente usado | Modelo base multilingue; referencia para medir la ganancia del ajuste |
| openai/whisper-medium | ~769 M | Ventanas de audio de 30 s | Apache 2.0 | Hugging Face | Mayor capacidad y precision general, mayor coste computacional |
| openai/whisper-large-v3 | ~1550 M | Ventanas de audio de 30 s | Apache 2.0 | Hugging Face | Estado del arte en la familia Whisper, requiere mas VRAM |

No se dispone de datos de rendimiento comparativo entre este adaptador y las alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- La model card esta generada automaticamente y contiene secciones sin completar ("More information needed"), incluida la descripcion del dataset de entrenamiento y los usos previstos.
- No se especifica el idioma ni la composicion del corpus de entrenamiento, por lo que no es posible garantizar su comportamiento fuera del dominio judicial supuesto.
- El WER final del 25,147 % es alto para produccion; incluso el mejor checkpoint (paso 300, WER 22,507 %) deja un margen de error considerable para transcripciones legales.
- El registro de entrenamiento muestra sobreajuste claro: la perdida de validacion sube desde el paso 100 y el WER empeora en varios checkpoints intermedios (p. ej. 39,516 % en el paso 400).
- Riesgo de alucinacion en pasajes de audio con ruido, solapamiento de hablantes o vocabulario tecnico no visto durante el ajuste.
- Sesgos conocidos: no documentados, pero el modelo base whisper-small presenta sesgos de genero, acento y dialecto que el ajuste fino no corrige necesariamente.
- Licencia Apache 2.0 permite uso comercial, pero al derivar de openai/whisper-small conviene revisar los terminos del modelo base y las condiciones de uso de datos judiciales (proteccion de datos, secreto de las actuaciones).
- No se debe usar en produccion sin una evaluacion propia sobre el corpus objetivo y sin revision humana de las transcripciones.
- El repositorio tiene muy poca traccion (6 descargas, 0 likes), lo que reduce la probabilidad de validacion externa o mantenimiento.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/92kdd0/whisper-judicial-small-lora
- Modelo base: https://huggingface.co/openai/whisper-small
- Repositorio de PEFT: https://github.com/huggingface/peft
- Repositorio de Transformers: https://github.com/huggingface/transformers
- Paper de Whisper (Radford et al., 2022): https://arxiv.org/abs/2212.04356
- Paper de LoRA (Hu et al., 2021): https://arxiv.org/abs/2106.09685
