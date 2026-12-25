# deosaurabh/finextract-qwen25-1p5b-r16-lora

## Resumen

finextract-qwen25-1p5b-r16-lora es un adaptador LoRA subido por deosaurabh, ajustado sobre el modelo base unsloth/Qwen2.5-1.5B-Instruct-unsloth-bnb-4bit, una version cuantizada en 4 bits del Qwen2.5-1.5B-Instruct de Alibaba. El modelo pertenece a la familia Qwen2 de transformers y se distribuye como un repositorio de aproximadamente 0,1 GB con pesos en safetensors y licencia Apache 2.0. El nombre del repositorio indica el rango del adaptador (r16) y el propietario original de la familia Qwen2.5, mientras que el prefijo "finextract" sugiere un proposito de extraccion de informacion financiera, aunque la model card no detalla la tarea exacta.

El ajuste se realizo con Unsloth y TRL, y las etiquetas del repositorio incluyen text-generation-inference, transformers y unsloth. El autor declara unicamente el idioma ingles en la metadata. El repositorio no incluye informacion sobre datos de entrenamiento, hiperparametros, benchmarks ni detalles del conjunto de evaluacion. Actualmente registra 0 descargas y 0 likes, por lo que se trata de un adaptador reciente y poco validado. Su relevancia practica esta acotada: sirve como ejemplo de fine-tuning ligero sobre Qwen2.5-1.5B en entornos con pocos recursos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen2), adaptador LoRA sobre base Qwen2.5-1.5B-Instruct |
| Parametros totales | 1.500 millones en el modelo base; tamano del adaptador no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card (Qwen2.5-1.5B-Instruct soporta 32.768 tokens segun documentacion del modelo base) |
| Tipos de cuantizacion | el modelo base referenciado usa cuantizacion de 4 bits (bnb-4bit); cuantizaciones adicionales del adaptador no disponibles |
| Idiomas soportados | ingles (segun metadata del autor) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Libreria | transformers |
| Inferencia compatible | text-generation-inference |
| Tamano del repositorio | 0,1 GB |
| Modelo base | unsloth/Qwen2.5-1.5B-Instruct-unsloth-bnb-4bit |

## Arquitectura y entrenamiento

El modelo base es Qwen2.5-1.5B-Instruct, un transformer decoder-only de 1.500 millones de parametros desarrollado por Qwen (Alibaba). Sobre este modelo se aplico un ajuste supervisado (metodo TRL) mediante LoRA con rango 16 (segun el identificador del repositorio), utilizando Unsloth para acelerar el entrenamiento. El modelo base de partida estaba cuantizado en 4 bits, lo que reduce el consumo de VRAM durante el ajuste.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, si se aplico RLHF o DPO, ni sobre innovaciones especificas del adaptador. La model card unicamente indica que se entreno con Unsloth, aproximadamente el doble de rapido que un ajuste estandar segun el autor, y que el resultado se subio como modelo de fine-tuning. No se documenta el rango de aprendizaje, la perdida, la duracion ni la semilla.

## Capacidades

- Generacion de texto en ingles, heredada del modelo base Qwen2.5-1.5B-Instruct.
- Razonamiento y comprension contextual limitada al tamano de 1.500 millones de parametros.
- Generacion de codigo y resolucion de tareas sencillas de programacion en ingles.
- Matematicas basicas y de nivel moderado.
- Conversacion multi-turno como modelo Instruct.
- Tool calling / function calling: heredado del modelo base, no verificado en el adaptador.
- Soporte de agentes y razonamiento multi-paso: limitado por el tamano del modelo base; no verificado.
- Capacidades multilingues: el autor declara solo ingles; Qwen2.5 base soporta mas idiomas pero no esta validado en este adaptador.
- Capacidad especial de extraccion de informacion: sugerida por el prefijo "finextract" del nombre, sin documentacion ni ejemplos.
- Modo thinking: no disponible en la familia Qwen2.5-1.5B-Instruct.

## Casos de uso

- Extraccion de informacion estructurada en documentos financieros en ingles: el prefijo "finextract" del repositorio sugiere que el adaptador se entreno para extraer entidades o campos de informes financieros, tarea para la que un modelo de 1.500 millones de parametros con ajuste especifico suele ser suficiente y mucho mas barato en inferencia que modelos de 7B o superiores.
- Clasificacion y etiquetado de textos economicos: el modelo puede procesar clausulas, noticias o resumenes y asignarles categorias, integrandose en pipelines de ingestion documental donde la latencia y el coste importan mas que la maxima precision.
- Prototipado rapido de asistentes de extraccion de datos en desarrollo: con safetensors y soporte TGI, se puede servir con transformers o vLLM en una unica GPU de gama media para validar producto antes de escalar a un modelo mayor.
- Fine-tuning iterativo sobre tareas financieras: el adaptador LoRA r16 puede cargarse con PEFT sobre el modelo base y seguir entrenandose con nuevos datos etiquetados, sirviendo como punto de partida para equipos con presupuesto de GPU reducido.
- Generacion asistida de resumenes de informes en ingles: el modelo base tiene capacidad conversacional Instruct, y el adaptador puede anadir un estilo o formato especifico, util para sistemas de resumenes internos.
- Evaluacion comparativa de tecnicas LoRA en entornos de investigacion: con 0,1 GB de repositorio, este adaptador es un caso de estudio adecuado para replicar experimentos de Unsloth + TRL con cuantizacion 4-bit y medir el impacto del ajuste.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; para un modelo base de 1.500 millones de parametros en fp16 se estiman aproximadamente 3-4 GB de VRAM, y en cuantizacion 4-bit (segun el modelo base referenciado) alrededor de 1-2 GB, a los que hay que sumar la memoria del adaptador LoRA y los estados activos de KV cache.
- GPU recomendadas: RTX 3060 12 GB, RTX 4070, RTX 4090 para entornos de desarrollo; A10G, L4, A100 o H100 si se despliega con vLLM o TGI en produccion.
- Cabe en GPU consumer: si, con el modelo base cuantizado en 4 bits cabe en GPUs de 8 GB o incluso en algunas de 6 GB con contexto reducido; con el modelo base en fp16 se recomienda al menos 8 GB.
- Opciones de despliegue: transformers, text-generation-inference, vLLM, llama.cpp con conversion a GGUF (no se proporcionan pesos GGUF en el repositorio); Unsloth para reentrenamiento.
- Latencia y throughput estimados: no disponibles; el repositorio no incluye mediciones ni condiciones de prueba.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| finextract-qwen25-1p5b-r16-lora | 1.500M (base) + LoRA | No disponible en la ficha (base: 32.768 segun documentacion de Qwen) | Sin benchmarks publicados | Apache 2.0 | Hugging Face |
| Qwen2.5-1.5B-Instruct | 1.500M | 32.768 | Benchmarks publicados por Qwen | Apache 2.0 | Hugging Face |
| SmolLM2-1.7B-Instruct | 1.700M | 8.192 | Benchmarks publicados | Apache 2.0 | Hugging Face |
| Gemma 2 2B IT | 2.600M | 8.192 | Benchmarks publicados | Gemma Terms | Hugging Face |

No se dispone de resultados de evaluacion en esta ficha que permitan comparar el rendimiento del adaptador frente a modelos comparables. La comparativa se limita a parametros, contexto declarado y licencia.

## Limitaciones y advertencias

- El repositorio no incluye benchmarks, evaluaciones ni ejemplos de uso; no hay evidencia publicada del rendimiento del adaptador ni de que cumpla la tarea de extraccion financiera sugerida por el nombre.
- Tamano reducido (1.500 millones de parametros): riesgo alto de alucinacion, razonamiento limitado en tareas multi-paso y baja fiabilidad en generacion de codigo complejo.
- Solo se declara soporte de ingles; no se garantiza un comportamiento correcto en otros idiomas.
- Contexto maximo del adaptador no documentado; se recomienda verificar el comportamiento con secuencias largas antes de usarlo en produccion.
- La licencia Apache 2.0 permite uso comercial, pero el adaptador hereda las obligaciones del modelo base Qwen2.5-1.5B-Instruct, tambien Apache 2.0, y de las librerias empleadas.
- El modelo base de partida esta cuantizado en 4 bits (bnb-4bit), lo que puede afectar a la calidad frente a un ajuste sobre pesos en precision completa y complica la conversio a formatos alternativos.
- Repositorio con 0 descargas y 0 likes, creado y actualizado el mismo dia (25 de diciembre de 2026): sin validacion por la comunidad, no apto para uso en produccion sin evaluacion propia.
- No se documentan sesgos, datos de entrenamiento ni procedencia del dataset, por lo que no es posible evaluar riesgos de sesgo de forma cuantitativa.

## Enlaces

- Hugging Face: https://huggingface.co/deosaurabh/finextract-qwen25-1p5b-r16-lora
- Modelo base: https://huggingface.co/unsloth/Qwen2.5-1.5B-Instruct-unsloth-bnb-4bit
- Modelo original Qwen2.5-1.5B-Instruct: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Unsloth: https://github.com/unslothai/unsloth
- TRL: https://github.com/huggingface/trl
- Text Generation Inference: https://github.com/huggingface/text-generation-inference
