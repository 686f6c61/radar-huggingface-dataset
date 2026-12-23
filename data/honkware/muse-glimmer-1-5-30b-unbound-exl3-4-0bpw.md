# Honkware/Muse-Glimmer-1.5-30B-Unbound-exl3-4.0bpw

## Resumen

Muse-Glimmer-1.5-30B-Unbound-exl3-4.0bpw es una cuantizacion de 4.0 bits por peso (bpw) del modelo multimodal nokeepai/Muse-Glimmer-1.5-30B-Unbound, realizada por Honkware con la herramienta pack-llama y empaquetada en formato EXL3 para ExLlamaV3. El objetivo es reducir el peso del modelo de referencia a 17.8 GB (12.7 GiB de VRAM) manteniendo una degradacion de perplejidad del +0.60% frente a BF16, lo que permite ejecutar un modelo de vision-lenguaje de 30B en GPUs de 16 GB o superiores.

El modelo base es un sistema image-text-to-text (procesamiento conjunto de imagen y texto) con arquitectura híbrida de atencion: combina capas de atencion completa sin codificacion posicional (NoPE) y capas de atencion deslizante (sliding attention), segun se deduce de la asignacion de bits por tipo de modulo. La cuantizacion emplea un libro de codigos mul1, 6 bits para la cabeza de salida y para el vision tower, y escalas de salida del tipo yaqa, calibrado con 250 muestras de 2048 tokens.

Es relevante porque demuestra que un modelo de 30B con capacidad de vision puede desplegarse en hardware de consumo de gama alta (RTX 4090, 24 GB) o en GPUs de 16 GB con cuantizacion adicional y decodificacion especulativa mediante drafters DFlash-2, manteniendo la licencia Apache 2.0 del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) con atencion completa NoPE y atencion deslizante |
| Parametros totales | 8.873.597.312 (segun metadatos del Hub; el nombre indica 30B, discrepancia no resuelta en la informacion disponible) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3 a 4.0 bpw (libro de codigos mul1, cabeza de 6 bits, vision tower de 6 bits) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (heredada del modelo base) |
| Formato de pesos | safetensors en formato EXL3 (ExLlamaV3) |

## Arquitectura y entrenamiento

El modelo base sigue una arquitectura de transformer multimodal para tareas image-text-to-text. La receta de cuantizacion revela que la red combina dos tipos de atencion: capas de atencion completa sin codificacion posicional (NoPE) y capas de atencion deslizante, ademas de un vision tower dedicado. Los parametros de entrenamiento del modelo base (numero de tokens, composicion del dataset, uso de RLHF o DPO) no estan disponibles en la informacion proporcionada.

La innovacion destacable de esta ficha es la propia cuantizacion: pack-llama en modo effort=max asigna bits de forma no uniforme por grupo de modulos, con 4.83 bpw de media en atencion completa NoPE, 4.73 bpw en atencion deslizante, 3.88 bpw en las proyecciones gate/up del MLP y 4.24 bpw en down_proj. La calibracion se realizo con 250 muestras de 2048 tokens sobre ExLlamaV3 1.7.5. Se ofrece tambien una variante auto-calibrada (SC) de 4.0 bpw con metricas ligeramente distintas (KL wiki2 de 0.0160 frente a 0.0106, PPL 6.59 frente a 6.55).

## Capacidades

- Generacion de texto conversacional y multimodal (image-text-to-text): el pipeline declarado es image-text-to-text y la receta incluye un vision tower cuantizado a 6 bits, lo que confirma soporte de entrada de imagenes.
- Razonamiento y generacion de texto en formato conversacional.
- Capacidad de vision: procesamiento de imagenes junto con texto.
- Decodificacion especulativa mediante drafters DFlash-2 compatibles con ExLlamaV3 >= 1.7.5 y TabbyAPI (campo draft_model).
- Soporte de servidor HTTP compatible con OpenAI a traves de TabbyAPI.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente multimodal local en GPU de consumo: con 12.7 GiB de VRAM en formato EXL3 a 4.0 bpw, el modelo cabe en una RTX 4090 (24 GB) o en GPUs de 16 GB con margen para el contexto, permitiendo conversaciones image-text-to-text sin depender de la nube.
- Servidor compatible con OpenAI en infraestructura propia: TabbyAPI expone una API HTTP compatible con clientes OpenAI, lo que permite sustituir llamadas a APIs externas en aplicaciones existentes sin reescribir el codigo cliente.
- Procesamiento de documentos con imagenes: al aceptar entrada de imagen y texto, puede usarse para extraer informacion de capturas, formularios o diagramas en pipelines de automatizacion documental.
- Aceleracion de inferencia con decodificacion especulativa: emparejando el modelo con un drafter DFlash-2 (por ejemplo, el de 6.0 bpw de 2.4 GB) se reduce la latencia de generacion en GPUs de 16-32 GB, util en aplicaciones interactivas con requisitos de tiempo real.
- Evaluacion e investigacion de cuantizacion: las metricas qbench publicadas (KL mediana de 0.0035 en wiki2, PPL de 6.55 frente a 6.51 en BF16) permiten usar este build como referencia para estudiar el impacto de EXL3 a 4.0 bpw en modelos multimodales.
- Despliegue en entornos con restricciones de licencia: al heredar Apache 2.0 del modelo base, es apto para uso comercial sin restricciones adicionales impuestas por la cuantizacion.
- Integracion en pipelines de Python: la API directa de ExLlamaV3 permite embeber el modelo en codigo propio para tareas por lotes de generacion multimodal.

## Benchmarks y rendimiento

Metricas de cuantizacion publicadas por el autor (qbench frente a BF16, referencia PPL 6.51 en wiki2):

| Suite | med KL | mean KL | p90 KL | p99 KL | PPL | ΔPPL |
|---|---|---|---|---|---|---|
| wiki2 (32x2048) | 0.0035 | 0.0106 | 0.0212 | 0.1254 | 6.55 | +0.60% |
| wiki2_long (8x4096) | 0.0031 | 0.0101 | 0.0199 | 0.1171 | 6.13 | +0.67% |
| self-gen (20k) | 0.0031 | 0.0162 | 0.0449 | 0.1619 | 1.59 | -1.48% |

Comparativa interna con la variante auto-calibrada:

| BPW | Tamano | VRAM | wiki2 KL | self-gen KL | PPL | ΔPPL |
|---|---|---|---|---|---|---|
| 4.0 (este repo) | 17.8 GB | 12.7 GiB | 0.0106 | 0.0162 | 6.55 | +0.60% |
| 4.0 (SC) | 17.8 GB | 12.7 GiB | 0.0160 | 0.0122 | 6.59 | +1.13% |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 12.7 GiB segun el autor (peso de 17.8 GB en EXL3 a 4.0 bpw), mas el espacio adicional para la cache KV segun la longitud de contexto.
- GPU recomendadas: RTX 4090 (24 GB) con margen amplio; GPUs de 16 GB (por ejemplo, RTX 4080 o A4000) con margen ajustado; A100/H100 para despliegues de mayor concurrencia.
- Cabe en GPU de consumo: si, en RTX 4090 y en GPUs de 16 GB, especialmente si se anade un drafter DFlash-2 compacto (1.4-2.4 GB).
- Opciones de despliegue: TabbyAPI (servidor HTTP compatible con OpenAI), text-generation-webui (loader ExLlamaV3), API Python directa de ExLlamaV3. No se mencionan llama.cpp, Ollama ni TGI, ya que el formato EXL3 es especifico de ExLlamaV3.
- Decodificacion especulativa: soportada con drafters DFlash-2 en ExLlamaV3 >= 1.7.5 o TabbyAPI (campo draft_model). Drafters disponibles: 3.0 bpw (1.4 GB), 4.0 bpw (1.7 GB), 6.0 bpw (2.4 GB, recomendado por defecto) y 8.0 bpw (3.0 GB).
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-Unbound-exl3-4.0bpw (este) | 8.873.597.312 segun Hub (nombre indica 30B) | no disponible | EXL3 4.0 bpw, 17.8 GB | Apache 2.0 | Vision tower a 6 bits; KL wiki2 0.0106 |
| Muse-Glimmer-1.5-30B-Unbound-exl3-SC-4.0bpw | idem | no disponible | EXL3 4.0 bpw auto-calibrado, 17.8 GB | Apache 2.0 | Mismo tamano; KL wiki2 0.0160, PPL 6.59 |
| nokeepai/Muse-Glimmer-1.5-30B-Unbound (BF16) | idem | no disponible | safetensors BF16 | Apache 2.0 | Referencia sin cuantizar; PPL 6.51 en wiki2 |
| Muse-Glimmer-1.5-30B-assistant (drafters) | no disponible | no disponible | EXL3 3.0-8.0 bpw y BF16 | no disponible | Modelos auxiliares para decodificacion especulativa, no comparables como modelo principal |

No se dispone de datos de modelos comparables de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- Discrepancia de parametros: los metadatos del Hub indican 8.873.597.312 parametros, mientras que el nombre del modelo indica 30B; conviene verificar el modelo base antes de planificar el despliegue.
- Sesgos conocidos: no disponible en la informacion proporcionada.
- Riesgo de alucinacion: inherente a los modelos generativos; no se aportan evaluaciones especificas de fidelidad en la informacion disponible.
- Limitaciones de contexto e idioma: la longitud de contexto y los idiomas soportados no estan documentados en la informacion proporcionada.
- Restricciones de licencia: Apache 2.0 heredada del modelo base; la cuantizacion no anade restricciones, pero deben consultarse los terminos, la citacion y la documentacion de seguridad del repositorio upstream.
- Compatibilidad de inferencia: el formato EXL3 solo es utilizable con ExLlamaV3 (>= 1.7.5 para decodificacion especulativa) y cargadores compatibles como TabbyAPI o text-generation-webui; no es portable a llama.cpp, Ollama ni TGI.
- La variante SC presenta mayor degradacion en wiki2 (+1.13% frente a +0.60% de PPL), por lo que la eleccion entre ambos builds debe considerarse segun el dominio de uso.
- El modelo esta marcado como `inference: false` en la model card, aunque se documentan rutas de inferencia con ExLlamaV3; implica que no funciona con la libreria estandar de transformers sin un cargador especifico.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-Unbound-exl3-4.0bpw
- Modelo base: https://huggingface.co/nokeepai/Muse-Glimmer-1.5-30B-Unbound
- Variante auto-calibrada: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-Unbound-exl3-SC-4.0bpw
- ExLlamaV3: https://github.com/turboderp-org/exllamav3
- pack-llama: https://github.com/Honkware/pack-llama
- TabbyAPI: https://github.com/theroyallab/tabbyAPI
- text-generation-webui: https://github.com/oobabooga/text-generation-webui
- Drafter 3.0 bpw: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-assistant-exl3-3.0bpw
- Drafter 4.0 bpw: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-assistant-exl3-4.0bpw
- Drafter 6.0 bpw: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-assistant-exl3-6.0bpw
- Drafter 8.0 bpw: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-assistant-exl3-8.0bpw
- Drafter BF16 de referencia: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-assistant
