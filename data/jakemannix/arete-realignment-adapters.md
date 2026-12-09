# jakemannix/arete-realignment-adapters

## Resumen

LoRArete es un conjunto de adaptadores LoRA de rango 4 publicados por el usuario jakemannix sobre el modelo base Qwen/Qwen3.8-27B. El repositorio incluye dos variantes: LoRArete, que replica y según el autor mejora el ajuste completo de 55 GB publicado por NousResearch como Arete-27B, y Undone-Arete, que aplica el adaptador sobre NousResearch/Arete-27B para restaurar el enmarcado original de Qwen. El objetivo declarado es el "realineamiento" del comportamiento del modelo en ingles y mandarin, tanto con modo de razonamiento activado como desactivado.

El interes tecnico del artefacto esta en la eficiencia: un adaptador de unos 115 MB y rango 4 pretende aproximar el efecto de un fine-tune completo de 55 GB, lo que reduce drasticamente los requisitos de almacenamiento y distribucion. El repositorio ocupa 0,2 GB en total y se distribuye bajo licencia Apache 2.0, con la libreria PEFT como dependencia de carga.

No obstante, la informacion publicada es muy limitada: no hay resultados de benchmarks, no se detalla la composicion del dataset de entrenamiento ni el numero de tokens utilizados, y no se especifican los idiomas soportados mas alla de la mencion cualitativa al ingles y al mandarin. La ficha refleja esa escasez de datos de forma explicita.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only Qwen3_5ForCausalLM |
| Parametros totales | No disponible para el adaptador; el modelo base es Qwen/Qwen3.8-27B (27B, segun el identificador) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo base, no especificada) |
| Tipos de cuantizacion | No disponible (los pesos del adaptador se distribuyen en safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | Ingles y mandarin mencionados en la model card; lista oficial no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptadores PEFT/LoRA, rango 4) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA de rango 4 sobre las capas del modelo Qwen3_5ForCausalLM, cargable mediante PeftModel.from_pretrained. El repositorio contiene al menos dos subcarpetas: lorarete_r4 (o la raiz del repo) y undone_arete_r4. El primero se entrena sobre Qwen/Qwen3.8-27B; el segundo se aplica sobre NousResearch/Arete-27B para revertir el estilo de enmarcado introducido por ese fine-tune.

No se especifica en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de RLHF, DPO o SFT. Tampoco se detalla la configuracion de entrenamiento (learning rate, epochs, target modules). La unica innovacion tecnica declarada es la reduccion de un fine-tune completo de 55 GB a un adaptador de aproximadamente 115 MB manteniendo, segun el autor, el comportamiento objetivo en ingles y mandarin con el modo de razonamiento activado y desactivado.

## Capacidades

- Generacion de texto y razonamiento heredados del modelo base Qwen3.8-27B.
- Modo de razonamiento conmutable (Think ON / Think OFF), segun la model card.
- Realineamiento de comportamiento y enmarcado de respuestas en ingles y mandarin.
- Aplicacion reversible: Undone-Arete permite recuperar el estilo original de Qwen sobre Arete-27B.
- Carga ligera mediante PEFT, compatible con el ecosistema transformers.
- Soporte de tool calling, agentes o vision: no documentado en la informacion disponible (depende del modelo base).

## Casos de uso

- Investigacion sobre realineamiento: comparar el efecto de un LoRA de rango 4 frente a un fine-tune completo de 55 GB para estudiar que senales de comportamiento se capturan en adaptadores de baja dimensionalidad.
- Experimentacion con enmarcado politico o estilistico: el espacio political-realignment-explorer permite evaluar lado a lado las respuestas del modelo base y del adaptador.
- Despliegue con recursos limitados: al ocupar unos 115 MB, el adaptador se puede versionar y distribuir junto al modelo base sin duplicar pesos completos.
- Evaluacion bilingue ingles-mandarin: util para probar la consistencia del comportamiento en ambos idiomas con razonamiento activado y desactivado.
- Reversion de fine-tunes: Undone-Arete sirve para auditar que cambios introduce Arete-27B sobre Qwen y recuperar el comportamiento original cuando sea necesario.
- Prototipado rapido de variantes de comportamiento: entrenar y sustituir adaptadores LoRA sin reinstanciar el modelo base de 27B en memoria.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card afirma que LoRArete iguala o mejora a Arete-27B, pero no aporta metricas numericas ni metodologia de evaluacion.

## Requisitos de hardware

- El adaptador en si ocupa aproximadamente 115 MB y 0,2 GB el repositorio completo; el coste real lo determina el modelo base de 27B.
- Inferencia del modelo base en FP16/BF16: se estima en torno a 54 GB de VRAM (27B x 2 bytes), sin contar cache KV; no confirmado en la informacion disponible.
- GPU recomendadas para el modelo base sin cuantizar: A100 80 GB, H100 80 GB o varias GPU con paralelismo de tensor.
- En GPU de consumo: viable con cuantizacion del modelo base (por ejemplo, 4 bits) en RTX 4090 24 GB o superiores; no se documentan recetas oficiales.
- Opciones de despliegue: transformers + PEFT es el flujo documentado; vLLM, TGI, llama.cpp u Ollama no se mencionan en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LoRArete (este repo) | Adaptador rango 4 sobre 27B | No disponible | Safetensors PEFT | Apache 2.0 | Hugging Face |
| NousResearch/Arete-27B | 27B | No disponible | Pesos completos (55 GB) | No disponible en la informacion | Hugging Face |
| Qwen/Qwen3.8-27B | 27B | No disponible | Pesos completos | No disponible en la informacion | Hugging Face |

No se dispone de datos de rendimiento comparativos entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Ausencia total de benchmarks publicados: la afirmacion de mejora sobre Arete-27B no esta respaldada con metricas verificables.
- No se documenta el dataset de entrenamiento, lo que impide evaluar sesgos introducidos por el realineamiento.
- El "realineamiento" puede alterar el comportamiento del modelo base de forma no deseada en tareas ajenas al objetivo declarado.
- Riesgo de alucinacion inherente al modelo base, no cuantificado para el adaptador.
- Idiomas: solo se mencionan ingles y mandarin; el rendimiento en castellano no esta documentado.
- La licencia Apache 2.0 del adaptador no exime de verificar las condiciones del modelo base y de Arete-27B.
- Repositorio con muy poca traccion (29 descargas, 0 likes) y sin validacion independiente; usar con cautela en produccion.
- El identificador del modelo base (Qwen3.8-27B) y la arquitectura declarada (Qwen3_5ForCausalLM) no coinciden de forma evidente; conviene verificar compatibilidad antes de desplegar.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/jakemannix/arete-realignment-adapters
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Fine-tune de referencia: https://huggingface.co/NousResearch/Arete-27B
- Demo interactiva: https://huggingface.co/spaces/jakemannix/political-realignment-explorer
- Repositorio del adaptador citado en el codigo de ejemplo: https://huggingface.co/jakemannix/lorarete-qwen3.8-27b-lora
