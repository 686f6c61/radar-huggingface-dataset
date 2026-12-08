# hletrd/Cosmos3-Nano-Text-Tensix-BFP4

## Resumen

Cosmos3-Nano-Text-Tensix-BFP4 es una cuantizacion del modelo de lenguaje nvidia/Cosmos3-Nano, adaptada especificamente para su ejecucion en aceleradores NPU de Tenstorrent con arquitectura Tensix. El autor del artefacto es hletrd, y el trabajo de cuantizacion se apoya en la herramienta tensix-bfp-gptq de Xylolabs, que aplica block floating point (BFP) sobre los pesos de atencion y MLP del transformer. El resultado es un checkpoint de 8.190.735.360 parametros que conserva el tokenizador y la logica de generacion del modelo base, pero elimina las torres de generacion, el codificador de vision, el VAE de video y el tokenizador de audio.

El problema que resuelve es la brecha entre un modelo de pesos bf16 y el hardware Tensix, que opera de forma nativa con formatos bfloat4_b y bfloat8_b empaquetados en tiles. En lugar de exportar a GGUF o a un formato de servidor convencional, esta ficha ofrece pesos ya empaquetados para ttnn, con metadatos de cuantizacion por capa en quant4.json y un script de verificacion (verify_grid.py) que comprueba la ida y vuelta de los valores empaquetados frente a los originales.

La relevancia actual es doble: por un lado, demuestra un flujo de cuantizacion reproducible para NPUs de Tenstorrent en un modelo de ~8B; por otro, la ficha separa explicitamente el checkpoint text-only del modelo multimodal original, de modo que quien lo descargue sabe que no obtiene vision ni video. El repositorio ocupa 30,3 GB e incluye dos variantes, BFP4 y BFP8, con tamanos empaquetados de 6,397 GB y 9,870 GB respectivamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivado de nvidia/Cosmos3-Nano), cuantizado en block floating point |
| Parametros totales | 8.190.735.360 |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bfloat4_b (BFP4) y bfloat8_b (BFP8) en atencion y MLP; resto en bf16 |
| Idiomas soportados | no disponible en la ficha; la evaluacion KL cubre ingles y coreano |
| Licencia | openmdw-1.1 |
| Formato de pesos | safetensors, con empaquetado Tensix (tiles ttnn) y metadatos quant4.json |
| Tamano del repositorio | 30,3 GB (BFP4 empaquetado: 6,397 GB; BFP8 empaquetado: 9,870 GB) |
| Libreria | transformers; ejecucion nativa via tt-metal / ttnn / tt-forge |
| Modelo base | nvidia/Cosmos3-Nano |
| Descargas | 210 |

## Arquitectura y entrenamiento

El checkpoint no introduce entrenamiento nuevo: es una cuantizacion post-entrenamiento del modelo base nvidia/Cosmos3-Nano. La arquitectura subyacente es un transformer decoder-only de aproximadamente 8,19 mil millones de parametros. El proceso de cuantizacion, implementado en tensix-bfp-gptq, aplica block floating point a las matrices de atencion y MLP (proyecciones qkv, salida de atencion, ff1/ff2) y mantiene el resto de tensores en bf16. Cada capa lleva asociado un formato declarado en quant4.json, lo que permite al runtime de ttnn seleccionar bfloat4_b o bfloat8_b por matriz.

La innovacion tecnica principal es el empaquetado en tiles compatible con Tensix, junto con un pipeline de verificacion que reconstruye los valores empaquetados y los compara con los originales en punto flotante. La ficha reporta la divergencia respecto a bf16 mediante KL medio sobre 16.272 posiciones de texto en ingles y coreano (WikiText-2 test y Wikipedia en coreano), tanto en texto plano como con plantilla de chat: 0,03028 para BFP4 y 0,00078 para BFP8. No se detalla la composicion del dataset de entrenamiento del modelo base ni si hubo RLHF o DPO, por lo que esos datos deben consultarse en la ficha de nvidia/Cosmos3-Nano.

## Capacidades

- Generacion de texto autoregresiva con transformers (AutoModelForCausalLM) y con el stack nativo de Tenstorrent (tt-metal, tt-transformers, tt-forge).
- Conversacion multi-turno mediante plantilla de chat (apply_chat_template), segun el ejemplo de la model card.
- Cuantizacion seleccionable por capa: atencion y MLP en BFP4 o BFP8, resto en bf16, con metadatos por matriz.
- Ejecucion en NPU Tensix con ttnn, incluyendo round-trip de pesos empaquetados y verificacion con verify_grid.py.
- Compilacion con torch.compile y backend "tt" a traves de tt-forge y el plugin PJRT de Tenstorrent.
- Capacidades multimodales del modelo base (vision, video, audio): no incluidas en este checkpoint; la torre de generacion, el codificador de vision, el VAE de video y el tokenizador de audio se han eliminado explicitamente.
- Tool calling y function calling: no disponible en la informacion proporcionada.
- Idiomas: no disponible; la evaluacion de calidad cubre ingles y coreano.

## Casos de uso

- Despliegue en hardware Tenstorrent: el caso principal es servir generacion de texto en NPUs Tensix usando los pesos ya empaquetados en bfloat4_b o bfloat8_b, evitando la conversion manual de cada matriz y aprovechando la memoria DRAM del dispositivo.
- Evaluacion de cuantizacion en produccion: comparar BFP4 (KL 0,03028) frente a BFP8 (KL 0,00078) sobre cargas reales de chat para decidir el compromiso entre 6,397 GB y 9,870 GB de pesos empaquetados.
- Investigacion en formatos block floating point: el repositorio incluye quant4.json por capa y scripts de empaquetado y verificacion, lo que permite estudiar como afecta el formato a cada proyeccion del transformer.
- Integracion en pipelines de transformers: al cargarse con AutoModelForCausalLM y dtype bfloat16, el checkpoint puede usarse como sustituto del modelo base en pruebas de regresion de calidad, sin necesidad de la NPU.
- Prototipado de asistentes conversacionales: el ejemplo de la model card con plantilla de chat sirve como base para construir un servicio de respuesta a preguntas con contexto de conversacion.
- Benchmarking de tt-forge y torch.compile: el checkpoint se puede compilar con backend "tt" y medir latencia de prefill y decode en configuracion batch-1 usando el demo simple_text_demo de tt-transformers.
- Validacion de toolchain: al requerir tt-metal v0.81.1 y la flag --use_hf_rope, el modelo es util para verificar la compatibilidad de una instalacion de Tenstorrent antes de desplegar modelos mayores.

## Benchmarks y rendimiento

La informacion disponible no incluye resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.). El unico dato de calidad publicado es la divergencia KL respecto a bf16:

| Variante | Formato | Tamano empaquetado (GB) | KL medio vs bf16 |
|---|---|---|---|
| text-bfp4 | Atencion y MLP en bfloat4_b; resto bf16 | 6,397 | 0,03028 |
| text-bfp8 | Atencion y MLP en bfloat8_b; resto bf16 | 9,870 | 0,00078 |

La KL se calcula sobre 16.272 posiciones de texto en ingles y coreano (WikiText-2 test y Wikipedia en coreano), en texto plano y con plantilla de chat. No se han publicado resultados de benchmarks de tareas en la informacion disponible.

## Requisitos de hardware

- VRAM/DRAM: los pesos empaquetados ocupan 6,397 GB (BFP4) y 9,870 GB (BFP8); a ello hay que sumar cache KV, activaciones y overhead del runtime.
- Hardware objetivo: NPUs Tenstorrent con arquitectura Tensix, ejecutadas mediante tt-metal v0.81.1, ttnn y tt-forge.
- GPU convencionales: no se documenta un camino oficial de inferencia en GPU para estos pesos empaquetados; el ejemplo de transformers usa device_map="auto" con dtype bfloat16, pero el formato BFP es especifico de Tensix. No disponible la lista de GPU recomendadas.
- Consumer GPU: no disponible; el checkpoint esta pensado para NPU Tensix, no para RTX 4090 u otras GPU de consumo.
- Opciones de despliegue: tt-metal/tt-transformers (demo simple_text_demo con --use_hf_rope), tt-forge con torch.compile backend "tt" y plugin pjrt-plugin-tt 1.4.0; transformers como via de referencia.
- Configuracion de precision recomendada en el demo: ff1_3, ff2, wqkv y wo en bfp4; kv_cache en bfp8; activacion mixta; ajustes de fidelidad hifi2/lofi por capa.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato/hardware | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Cosmos3-Nano-Text-Tensix-BFP4 (este) | 8,19B | no disponible | BFP4/BFP8 para Tensix | openmdw-1.1 | Hugging Face, 210 descargas |
| nvidia/Cosmos3-Nano (base) | 8,19B (torre de texto) | no disponible | bf16, multimodal completo | openmdw-1.1 | Hugging Face |
| Variante BFP8 del mismo autor | 8,19B | no disponible | BFP8 para Tensix | openmdw-1.1 | Incluida en el mismo repositorio |

No se dispone de datos de benchmarks de tareas que permitan comparar el rendimiento frente a alternativas de la misma categoria; la unica comparacion publicada es la KL frente a bf16. Otras alternativas de cuantizacion para 8B (GGUF, AWQ, GPTQ) no aparecen en la informacion proporcionada.

## Limitaciones y advertencias

- Es un checkpoint text-only: se han eliminado la torre de generacion, el codificador de vision, el VAE de video y el tokenizador de audio del modelo base, por lo que no conserva las capacidades multimodales.
- La cuantizacion BFP4 introduce una divergencia medible (KL 0,03028); para tareas sensibles a la precision conviene evaluar BFP8 (KL 0,00078) o el modelo base en bf16.
- El formato de pesos esta orientado a Tensix; fuera de ese hardware el checkpoint no ofrece una ventaja clara y puede requerir conversion.
- Dependencia estricta de versiones: tt-metal v0.81.1 y la flag --use_hf_rope; otras versiones pueden romper la carga o el demo.
- Idiomas: no se declara una lista oficial; la evaluacion de calidad solo cubre ingles y coreano, por lo que el comportamiento en castellano no esta verificado.
- Riesgo de alucinacion y sesgos: no documentados en la informacion proporcionada; deben evaluarse sobre el modelo base.
- Licencia openmdw-1.1: es necesario revisar los terminos del modelo base y el fichero NOTICE para uso comercial; la ficha no detalla restricciones adicionales.
- Contexto maximo no disponible: no se puede planificar el troceado de documentos largos sin consultar la ficha de nvidia/Cosmos3-Nano.
- El autor del artefacto es hletrd, no Nvidia ni Tenstorrent; se trata de una cuantizacion de terceros y no de un lanzamiento oficial.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hletrd/Cosmos3-Nano-Text-Tensix-BFP4
- Modelo base: https://huggingface.co/nvidia/Cosmos3-Nano
- Repositorio de la herramienta de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- Documentacion de Tenstorrent: https://docs.tenstorrent.com
- Repositorio tt-metal (v0.81.1): https://github.com/tenstorrent/tt-metal
- Licencia OpenMDW-1.1 referenciada en la model card: https://huggingface.co/Xylolabs/Cosmos3-Nano-Tenstorrent-Tensix/blob/main/LICENSE
- Benchmarks completos: BENCHMARKS.md dentro del repositorio del modelo
