# aseker/Aseker-Bilge-9B-base-AWQ-W4A16

## Resumen

Aseker-Bilge-9B-base-AWQ-W4A16 es una version cuantizada del modelo base Bilge-9B-base, desarrollado por TÜBİTAK BİLGEM (el centro de investigacion en informatica y matematicas aplicadas del consejo cientifico y tecnologico de Turquia). Esta variante concreta la publica el usuario aseker en Hugging Face y aplica cuantizacion AWQ de 4 bits con activaciones en 16 bits (W4A16) mediante la herramienta llm-compressor del ecosistema vLLM. El objetivo es reducir el peso del modelo de 18 GB en BF16 a aproximadamente 6 GB manteniendo una calidad muy cercana al original.

El modelo subyacente es un transformer denso de unos 9.030 millones de parametros (9.031.693.312 exactamente), con arquitectura de la familia Qwen3 segun los tags del repositorio, y esta entrenado para turco e ingles. Se distribuye como modelo base, sin plantilla de chat, por lo que su uso natural es la generacion de texto y la continuacion de secuencias, no el dialogo conversacional directo.

Su relevancia practica radica en que permite desplegar un modelo de 9B en GPUs de gama media o incluso consumer con vLLM, gracias al formato compressed-tensors que vLLM carga de forma nativa. La model card reporta un incremento de perplexity de solo el 1,8 % respecto al BF16 sobre articulos de Wikipedia en turco no usados en la calibracion, lo que lo convierte en una opcion razonable cuando el presupuesto de VRAM es limitado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Qwen3, segun tags del repo) |
| Parametros totales | 9.031.693.312 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el ejemplo de despliegue usa `--max-model-len 4096`) |
| Tipos de cuantizacion | AWQ W4A16 asimetrica, grupo de tamano 128; formato compressed-tensors |
| Idiomas soportados | Turco (tr) e ingles (en) |
| Licencia | Bilge Community License 1.0 (license_name: bilge-community-1.0) |
| Formato de pesos | safetensors (compressed-tensors), compatible con transformers y vLLM |

## Arquitectura y entrenamiento

El modelo base Bilge-9B-base es un transformer denso de aproximadamente 9B parametros. Los tags del repositorio lo etiquetan como qwen3, lo que sugiere que la arquitectura sigue el diseno de la familia Qwen3 (atencion con RoPE, capas pre-norm, etc.), aunque la informacion proporcionada no detalla la configuracion exacta de capas, cabezas de atencion ni dimensiones ocultas. Tampoco se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron fases de RLHF o DPO; todo ello debe considerarse no disponible.

La innovacion tecnica de esta ficha concreta es la cuantizacion. Se aplico AWQ (Activation-aware Weight Quantization) en modo W4A16 asimetrico con grupos de 128 pesos, usando llm-compressor. La calibracion se realizo con 256 muestras de 1024 tokens, compuestas en un 70 % por Wikipedia en turco y un 30 % por Wikipedia en ingles. El resultado se empaqueta en el formato compressed-tensors, que vLLM reconoce directamente sin necesidad de conversion adicional. La model card advierte que, al ser un modelo base, no incluye plantilla de chat y esta pensado para completar texto plano.

## Capacidades

- Generacion de texto y continuacion de secuencias en turco e ingles.
- Razonamiento y conocimiento general heredados del modelo base de 9B parametros.
- Generacion de codigo (la model card incluye una advertencia especifica sobre el uso de `repetition_penalty` en este contexto).
- Capacidad multilingue limitada a turco e ingles segun los metadatos declarados.
- No dispone de plantilla de chat ni de modo conversacional integrado (es un modelo base).
- No se documenta soporte de tool calling, function calling ni capacidades de agente.
- No se documentan capacidades de vision, audio ni modo de razonamiento explicito (thinking mode).
- Despliegue nativo en vLLM gracias al formato compressed-tensors.

## Casos de uso

- Generacion de texto en turco a gran escala: el modelo puede completar articulos, resumenes o descripciones en turco con un coste de VRAM reducido (unos 6 GB de pesos), adecuado para servicios con muchas instancias concurrentes en GPUs modestas.
- Fine-tuning sobre tareas especificas en turco: al ser un modelo base cuantizado, sirve como punto de partida para evaluar el comportamiento antes de invertir en el modelo completo en BF16, o para adaptaciones ligeras con LoRA sobre la version sin cuantizar.
- Prototipado rapido con vLLM: el comando de despliegue incluido en la model card permite levantar un servidor compatible con la API de OpenAI en minutos, util para validar prompts y flujos antes de pasar a produccion.
- Completado de codigo en entornos con recursos limitados: la model card menciona explicitamente el uso para generacion de codigo, con la precaucion de no aplicar `repetition_penalty` mayor que 1.0.
- Investigacion sobre cuantizacion: sirve como referencia para comparar el impacto de AWQ W4A16 frente al BF16 original (perplexity 12,244 frente a 12,026 en Wikipedia turca), util en estudios de compresion de modelos.
- Despliegue en GPUs de gama media para inferencia por lotes: con aproximadamente 45 tokens/s en una NVIDIA L4 segun la model card, es viable para tareas de procesamiento por lotes no interactivas.
- Evaluacion comparativa de modelos turcos: permite medir la calidad de la familia Bilge en tareas de generacion en turco sin necesidad de hardware de gama alta.

## Benchmarks y rendimiento

La unica metrica publicada en la informacion disponible es la perplexity sobre 40 articulos de Wikipedia en turco no usados en la calibracion (primeros 1024 tokens de cada articulo):

| Modelo | Tamano | Perplexity |
|---|---|---|
| BF16 (original) | 18 GB | 12,026 |
| AWQ W4A16 (este modelo) | 6 GB | 12,244 (+1,8 %) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 6 GB solo para los pesos; con cache KV y overhead de vLLM conviene reservar 10-12 GB para contexto moderado.
- GPU recomendadas: NVIDIA L4 (la model card reporta unos 45 tokens/s por peticion), A100, H100 para mayor throughput; tambien cabe en GPUs consumer con 12 GB o mas de VRAM (RTX 3060 12 GB, RTX 4070, RTX 4090).
- Cabe en GPU consumer: si, en tarjetas con al menos 12 GB de VRAM para contexto corto; con 8 GB el margen es muy ajustado.
- Opciones de despliegue: vLLM es la via recomendada y documentada (`vllm serve aseker/Aseker-Bilge-9B-base-AWQ-W4A16 --max-model-len 4096`). El formato compressed-tensors esta pensado para vLLM; para llama.cpp u Ollama seria necesario reconvertir a GGUF, lo que no se documenta.
- Latencia y throughput: aproximadamente 45 tokens/s en una sola peticion sobre NVIDIA L4 con vLLM, segun la model card. No se dispone de datos de throughput agregado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Aseker-Bilge-9B-base-AWQ-W4A16 | 9,03B | no disponible | AWQ W4A16 (4 bits) | Bilge Community 1.0 | Hugging Face |
| BILGEM-AI/Bilge-9B-base (BF16) | 9,03B | no disponible | ninguna (BF16) | Bilge Community 1.0 | Hugging Face |
| Qwen3-8B (referencia de arquitectura) | ~8B | no disponible en esta ficha | multiples | Apache 2.0 (tipicamente) | Hugging Face |

La comparacion con Qwen3-8B se incluye solo como referencia de familia arquitectonica, ya que los tags del repositorio indican qwen3; no se dispone de datos de rendimiento comparativo entre ambos en la informacion proporcionada. Frente al modelo base en BF16, la ventaja de esta variante es el menor consumo de VRAM (6 GB frente a 18 GB) con una perdida de calidad medida del 1,8 % en perplexity.

## Limitaciones y advertencias

- Es un modelo base: no tiene plantilla de chat ni esta alineado para conversacion; usarlo como asistente requiere ingenieria de prompts o fine-tuning.
- Idiomas limitados a turco e ingles; el rendimiento en castellano no esta documentado y probablemente sea pobre.
- La licencia Bilge Community 1.0 no es una licencia open source estandar; es imprescindible revisar sus terminos antes de cualquier uso comercial. La model card indica ademas que el uso esta sujeto a la politica de marca del modelo original.
- Esta version no es una publicacion oficial de TÜBİTAK BİLGEM y no esta aprobada por dicha entidad, segun la propia model card.
- Riesgo de alucinacion inherente a los modelos de lenguaje de 9B, especialmente en tareas factuales sin recuperacion aumentada.
- La calibracion de la cuantizacion se hizo con Wikipedia en turco e ingles; el comportamiento en otros dominios (codigo, textos tecnicos) puede degradarse mas que la perplexity reportada.
- La model card advierte que usar `repetition_penalty` distinto de 1.0 degrada la generacion de codigo.
- No hay datos publicados sobre sesgos, toxicidad ni evaluaciones de seguridad.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta, por lo que no hay validacion de la comunidad sobre su calidad en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/aseker/Aseker-Bilge-9B-base-AWQ-W4A16
- Modelo base: https://huggingface.co/BILGEM-AI/Bilge-9B-base
- Licencia Bilge: https://bilge.gov.tr/license
- llm-compressor (herramienta de cuantizacion): https://github.com/vllm-project/llm-compressor
