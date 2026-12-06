# electroglyph/Qwen4-35B-A3B-uncensored-AutoRound-W4A16-G128

## Resumen

Qwen4-35B-A3B-uncensored-AutoRound-W4A16-G128 es una cuantizacion de 4 bits del modelo electroglyph/Qwen4-35B-A3B-uncensored, un derivado sin censura de la familia Qwen4 de Alibaba. La cuantizacion la firma electroglyph usando Intel AutoRound con esquema W4A16 (pesos de 4 bits, activaciones de 16 bits), grupo de 128 y cuantizacion simetrica. El resultado es un checkpoint pensado para servir en GPUs de consumo como la RTX 3090, reduciendo el peso de los pesos lineales a la cuarta parte frente al BF16 original.

El modelo es un transformer de tipo MoE (mixture of experts) con 26.939.158.675 parametros totales segun los safetensors del repo, aunque el nombre comercial habla de "35B-A3B" (aproximadamente 3 mil millones de parametros activos por token). Incluye torre de vision, ya que el pipeline declarado es image-text-to-text, y una tabla de "engrams" que el autor mantiene en BF16 por su sensibilidad a la cuantizacion. Es relevante para quien quiera desplegar un modelo multimodal con capacidad de razonamiento y codigo en hardware modesto sin renunciar a la arquitectura MoE original.

La ficha se basa unicamente en la informacion del repositorio de Hugging Face y la model card; no hay benchmarks publicados ni datos de licencia o idiomas en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe) con torre de vision y tabla de engrams |
| Parametros totales | 26.939.158.675 (segun safetensors del repo) |
| Parametros activos | aproximadamente 3B (denominacion "A3B" del nombre) |
| Longitud de contexto | no disponible (la config de vLLM usa `max-model-len auto`) |
| Tipos de cuantizacion | W4A16, group_size=128, simetrica; vision y engrams en precision original |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (formato auto_round), compatible con transformers y vLLM |
| Tamano del repo | 62,8 GB |
| Cuantizador | Intel AutoRound (SignRound, no RTN) |
| Calibracion | ultrachat_200k (96) + OpenCodeInstruct (32), nsamples=128, seqlen=1024, iters=1000 |

## Arquitectura y entrenamiento

El modelo base es un transformer con mezcla de expertos (MoE) de la familia Qwen4, con aproximadamente 27B parametros totales y unos 3B activos por token, lo que reduce el coste de inferencia frente a un denso equivalente. Incorpora una torre de vision para entrada de imagen, coherente con el pipeline image-text-to-text, y una estructura de "engrams" (tabla de memoria asociativa) que el autor mantiene en BF16 porque es especialmente sensible a la cuantizacion. La model card indica que la cuantizacion se hizo con Intel AutoRound en modo SignRound real sobre datos de calibracion (no round-to-nearest), con 1000 iteraciones, batch 4, acumulacion de gradiente 4, semilla 42 y `device_map=auto`.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo base. La model card solo documenta el proceso de cuantizacion. La innovacion tecnica destacable es el esquema W4A16 con grupo 128 simetrico, que permite cargar los pesos lineales en 4 bits manteniendo activaciones en 16 bits, ademas del soporte de offload de engrams a CPU o disco en vLLM para ajustar el consumo de memoria.

## Capacidades

- Generacion de texto y razonamiento multi-turno en el modelo base.
- Procesamiento de imagen y texto (image-text-to-text): acepta entradas visuales junto con prompts de texto.
- Generacion de codigo, reforzada por la calibracion con OpenCodeInstruct.
- Conversacion general, calibrada sobre ultrachat_200k.
- Variante "uncensored": el modelo base elimina los filtros de rechazo habituales, lo que amplia el rango de respuestas pero aumenta el riesgo de contenido inapropiado.
- Soporte de tool calling y function calling: no confirmado en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no confirmado en la informacion disponible.
- Capacidades multilingues: no disponible.
- Modo thinking explicito: no disponible; la model card no menciona etiquetas think.

## Casos de uso

- Despliegue en GPU de consumo: la cuantizacion W4A16 permite servir el modelo en una RTX 3090 con offload de engrams a disco o CPU, segun los ejemplos de vLLM de la model card. Adecuado para prototipos y demos locales.
- Asistente multimodal de escritorio: al aceptar image-text-to-text, se puede usar para describir capturas, extraer texto de imagenes o responder preguntas sobre documentos escaneados en un entorno local.
- Generacion de codigo en pipelines internos: la calibracion con OpenCodeInstruct sugiere buen comportamiento en tareas de programacion; util para autocompletado o generacion de tests en CI/CD.
- Chatbot de investigacion sin restricciones: la variante uncensored resulta apropiada para estudiar comportamientos del modelo en dominios donde los filtros estandar interfieren (red teaming, analisis de sesgos).
- Servicio con vLLM en produccion ligera: la model card documenta un comando `vllm serve` con `--max-num-seqs 1`, pensado para un unico flujo concurrente; encaja en backends de baja concurrencia.
- Experimentacion con arquitecturas MoE: util para investigadores que quieran estudiar el comportamiento de un MoE multimodal cuantizado sin disponer de un cluster de GPUs.
- Fine-tuning ligero o evaluacion comparativa: al estar en formato transformers con auto-round, se puede cargar con `AutoModelForMultimodalLM` para evaluaciones reproducibles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye MMLU, HumanEval, GSM8K ni comparaciones cuantitativas con el modelo base o con otras cuantizaciones.

## Requisitos de hardware

- VRAM estimada: el repo ocupa 62,8 GB, pero los pesos lineales en 4 bits reducen el peso efectivo; la model card sugiere que cabe en una RTX 3090 (24 GB) con offload de engrams.
- Offload de engrams: la tabla completa en BF16 consume unos 38,15 GiB de RAM de host en modo CPU offload; en modo disco se descarga a disco.
- GPU recomendadas: RTX 3090 (escenario documentado), A100 y H100 para mayor concurrencia y contexto.
- Cabe en GPU de consumo: si, al menos en RTX 3090 con `--max-num-seqs 1` y `--max-num-batched-tokens 512`.
- Despliegue: vLLM (build especifico `0.35.0rc1.dev306` citado en la model card) y transformers >= 5.26.0 con auto-round >= 0.17.0, tiktoken y xgrammar.
- Latencia y throughput: no disponibles; la configuracion documentada limita a una secuencia concurrente y 512 tokens por batch, lo que sugiere throughput bajo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-uncensored-AutoRound-W4A16-G128 | 26,9B totales, ~3B activos | no disponible | W4A16 G128 | no disponible | Hugging Face |
| Qwen4-35B-A3B-uncensored (base) | 26,9B totales, ~3B activos | no disponible | BF16 | no disponible | Hugging Face |
| Otras cuantizaciones AutoRound de la familia Qwen4 | no disponible | no disponible | W4A16 | no disponible | no disponible |

No se dispone de datos suficientes para comparar rendimiento con alternativas de la misma categoria; la informacion disponible solo permite comparar el modelo con su base BF16 y con otras variantes de cuantizacion de la misma familia.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar el uso comercial; conviene verificar la licencia del modelo base antes de desplegar en produccion.
- Variante uncensored: el modelo base elimina los filtros de rechazo, por lo que puede generar contenido inapropiado, ofensivo o peligroso; requiere moderacion externa en produccion.
- Riesgo de alucinacion: inherente a los modelos generativos; no hay evaluaciones publicadas que lo cuantifiquen.
- Idiomas soportados no documentados: no se puede garantizar calidad fuera del ingles sin pruebas.
- Contexto no documentado: la configuracion de vLLM usa `max-model-len auto`, lo que sugiere que la longitud de contexto depende de la VRAM disponible.
- Cuantizacion de 4 bits: aunque AutoRound preserva mejor la precision que RTN, hay perdida frente al BF16; la torre de vision y los engrams se mantienen en precision original, pero el resto de pesos lineales no.
- Concurrencia limitada: la configuracion documentada usa `--max-num-seqs 1`, pensada para un unico flujo; no es adecuada para servicios de alta concurrencia sin ajustes.
- Dependencia de un build especifico de vLLM: la model card cita una version concreta (`0.35.0rc1.dev306`), lo que puede complicar el despliegue en entornos estandarizados.
- Sesgos conocidos: no documentados en la informacion disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/electroglyph/Qwen4-35B-A3B-uncensored-AutoRound-W4A16-G128
- Modelo base: https://huggingface.co/electroglyph/Qwen4-35B-A3B-uncensored
- Intel AutoRound (herramienta de cuantizacion): https://github.com/intel/auto-round
- Build de vLLM citado en la model card: https://wheels.vllm.ai/943e6dd49315e5d4329ef7e8df555a1f57af3633/vllm-0.35.0rc1.dev306%2Bg943e6dd49-cp38-abi3-manylinux_2_28_x86_64.whl
- Dataset de calibracion ultrachat_200k: https://huggingface.co/datasets/HuggingFaceH4/ultrachat_200k
- Dataset de calibracion OpenCodeInstruct: https://huggingface.co/datasets/nvidia/OpenCodeInstruct
