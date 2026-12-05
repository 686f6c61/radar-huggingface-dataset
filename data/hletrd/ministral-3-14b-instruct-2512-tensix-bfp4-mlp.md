# hletrd/Ministral-3-14B-Instruct-2512-Tensix-BFP4-MLP

## Resumen

Ministral-3-14B-Instruct-2512-Tensix-BFP4-MLP es una cuantizacion del modelo Ministral-3-14B-Instruct-2512-BF16 de Mistral AI, adaptada especificamente para las NPU Tensix de Tenstorrent (arquitecturas Wormhole y Blackhole). El trabajo lo firma el usuario hletrd sobre la infraestructura y el repositorio de Xylolabs, y emplea la herramienta tensix-bfp-gptq junto con los formatos de coma flotante por bloques bfloat4_b y bfloat8_b propios de tt-metal/ttnn. El modelo base es un transformer denso de aproximadamente 13.500 millones de parametros, orientado a generacion de texto e instrucciones.

La relevancia de esta ficha es doble. Por un lado, demuestra un flujo de cuantizacion post-entrenamiento (GPTQ) dirigido a aceleradores no convencionales, con exportaciones separadas en BFP4 y BFP8 y una medicion de divergencia KL frente al modelo BF16 de referencia. Por otro, permite ejecutar un modelo de 14B en hardware Tensix con un peso empaquetado de tan solo 10,576 GB en la variante BFP4, manteniendo una divergencia KL media de 0,01849, inferior a la de la referencia Q4_K_M de llama.cpp (0,01473 en la misma metrica, aunque el BFP4 queda ligeramente por encima).

Esta variante concreta (BFP4-MLP) aplica bfloat4_b a las capas MLP y bfloat8_b a la atencion, dejando el resto en bf16. La torre de vision y su proyector se han eliminado del export, por lo que el modelo resultante es exclusivamente de texto. La licencia es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Ministral-3), cuantizado para NPU Tensix |
| Parametros totales | 13.506.073.600 (13,5B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | BFP4 (MLP bfloat4_b), BFP8 (atencion bfloat8_b), resto bf16; tambien existe export BFP8 completo |
| Idiomas soportados | en, fr, es, de, it, pt, nl, zh, ja, ko, ar |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (empaquetados para ttnn/Tensix), con metadatos quant4.json e indice de safetensors |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de Mistral AI afinado para instrucciones, con 13,5B de parametros. Esta version no reentrena el modelo: aplica cuantizacion post-entrenamiento con GPTQ sobre los pesos BF16 originales, usando el esquema de block floating point de Tensix. En la carpeta text-bfp4, las proyecciones MLP (ff1_3 y ff2) se almacenan en bfloat4_b, las proyecciones de atencion (wqkv y wo) en bfloat8_b y el resto de tensores permanecen en bf16. La variante text-bfp8 mantiene atencion y MLP en bfloat8_b.

La validacion de la cuantizacion se hace mediante divergencia KL sobre 12.104 posiciones de texto en ingles y coreano (WikiText-2 test y Wikipedia en coreano), tanto en texto plano como con la plantilla de chat, con un limite de KL media fijado en 1,5 veces la referencia Q4_K_M. Los resultados reportados son 0,01849 para BFP4 y 0,00046 para BFP8, frente a 0,01473 de Q4_K_M y 0 del BF16. El export incluye scripts pack_tensix.py y verify_grid.py para empaquetar y verificar las matrices en el dispositivo, y requiere tt-metal v0.81.1 con la opcion --use_hf_rope para ejecutar mediante tt-transformers.

## Capacidades

- Generacion de texto e instrucciones en 11 idiomas (ingles, frances, espanol, aleman, italiano, portugues, neerlandes, chino, japones, coreano y arabe).
- Razonamiento y respuesta conversacional multi-turno mediante plantilla de chat.
- Generacion de codigo y matematicas (capacidades heredadas del modelo base Instruct).
- Inferencia sobre NPU Tensix de Tenstorrent (Wormhole y Blackhole) con los formatos bfloat4_b y bfloat8_b de ttnn.
- Ejecucion tambien en transformers estandar cargando los pesos con dtype bfloat16 y device_map auto.
- No incluye vision: la torre de vision y su proyector se han eliminado del export.
- Soporte de tool calling y agentes: no confirmado en la informacion disponible para esta variante cuantizada.

## Casos de uso

- Despliegue en aceleradores Tenstorrent: usar la carpeta text-bfp4 para servir el modelo en Wormhole o Blackhole con tt-metal v0.81.1, aprovechando el empaquetado nativo bfloat4_b/bfloat8_b y el script pack_tensix.py para preparar las matrices.
- Inferencia de bajo consumo de memoria: con 10,576 GB empaquetados en BFP4, el modelo cabe en entornos con DRAM limitada en la NPU, permitiendo servir un 14B donde un BF16 (27,01 GB) no cabria.
- Evaluacion de calidad de cuantizacion: emplear la metrica KL reportada (0,01849 frente a 0,01473 de Q4_K_M) para decidir entre BFP4 y BFP8 segun el presupuesto de precision y memoria.
- Prototipado en transformers: cargar los pesos con AutoModelForCausalLM y dtype bfloat16 para validar respuestas y plantillas de chat antes de pasar al backend ttnn.
- Generacion de texto multilingue: atender consultas en espanol, frances, aleman, chino, japones, coreano o arabe gracias a la cobertura de 11 idiomas del modelo base.
- Asistentes conversacionales y generacion de codigo en pipelines internos: usar la plantilla de chat del tokenizer para tareas de instruccion, con la salvedad de que el tool calling no esta confirmado en esta variante.
- Verificacion de integridad del empaquetado: ejecutar verify_grid.py con la opcion --device para comprobar el round-trip de los valores empaquetados antes de poner el modelo en produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La unica metrica reportada es la divergencia KL frente al modelo BF16:

| Exportacion | Formatos | Tamano empaquetado (GB) | KL media a BF16 |
|---|---|---|---|
| text-bfp4 | MLP bfloat4_b; atencion bfloat8_b; resto bf16 | 10,576 | 0,01849 |
| text-bfp8 | Atencion y MLP bfloat8_b; resto bf16 | 15,609 | 0,00046 |
| BF16 (base) | - | 27,01 | 0 |
| Q4_K_M (llama.cpp) | - | 8,239 | 0,01473 |

La KL se calcula sobre 12.104 posiciones de ingles y coreano (WikiText-2 test y Wikipedia coreana), en texto plano y con plantilla de chat.

## Requisitos de hardware

- VRAM/DRAM estimada: 10,576 GB empaquetados para text-bfp4 y 15,609 GB para text-bfp8; el BF16 de referencia ocupa 27,01 GB.
- Hardware objetivo: NPU Tensix de Tenstorrent, arquitecturas Wormhole y Blackhole, con tt-metal v0.81.1 y tt-transformers.
- Ejecucion en GPU: posible mediante transformers con dtype bfloat16 y device_map auto, pero en ese caso se pierde la ventaja del formato BFP y se necesita memoria equivalente al BF16 (unos 27 GB), lo que exige GPU de clase A100/H100 o similar.
- GPU de consumo: no hay datos que confirmen un ajuste comodo en GPU consumer con la cuantizacion BFP, ya que el formato esta pensado para ttnn; para consumer seria mas adecuado el export Q4_K_M de llama.cpp (8,239 GB).
- Opciones de despliegue: tt-metal/tt-transformers sobre Tensix (recomendado), transformers estandar para validacion, y llama.cpp unicamente con la variante Q4_K_M del modelo base.
- Latencia y throughput: no disponibles en la informacion proporcionada; la model card menciona un test de rendimiento batch-1 en tt-transformers pero no publica cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ministral-3-14B-Instruct-2512-Tensix-BFP4-MLP (esta ficha) | 13,5B | No disponible | BFP4/BFP8 para Tensix | Apache 2.0 | Hugging Face (hletrd), 210 descargas |
| Ministral-3-14B-Instruct-2512-BF16 (base) | 13,5B | No disponible | BF16 | Apache 2.0 | Hugging Face (mistralai) |
| Ministral-3-14B-Instruct-2512-Tenstorrent-Tensix (Xylolabs) | 13,5B | No disponible | BFP4 y BFP8 en un unico repo | Apache 2.0 | Hugging Face (Xylolabs) |
| Q4_K_M de llama.cpp (referencia de KL) | 13,5B | No disponible | Q4_K_M, 8,239 GB | Apache 2.0 | Formato GGUF |

La comparativa se limita al ecosistema del mismo modelo base, ya que no se dispone de datos de rendimiento de tareas que permitan contrastar con alternativas de otros fabricantes.

## Limitaciones y advertencias

- Modelo solo de texto: la torre de vision y su proyector se han eliminado, por lo que no admite entradas de imagen.
- La cuantizacion BFP4 introduce una divergencia KL de 0,01849, superior a la de Q4_K_M (0,01473); para tareas sensibles a la precision conviene usar text-bfp8 (0,00046).
- Dependencia estricta de tt-metal v0.81.1 y de la opcion --use_hf_rope; versiones distintas pueden no ser compatibles.
- La validacion KL se limita a ingles y coreano; el comportamiento en el resto de los 11 idiomas no esta medido.
- No hay datos publicados de benchmarks de tareas ni de latencia/throughput, lo que dificulta estimar el rendimiento en produccion.
- Riesgo de alucinacion inherente al modelo base Instruct; no se documentan mitigaciones especificas en esta variante.
- Sesgos: no se documentan sesgos conocidos en la informacion disponible.
- Licencia Apache 2.0, con la restriccion adicional del modelo base: no usar el modelo de forma que infrinja, se apropie indebidamente o vulnere derechos de terceros, incluidos los de propiedad intelectual.
- El repositorio ocupa 51,4 GB porque incluye varias exportaciones; descargar solo la carpeta necesaria con --include.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hletrd/Ministral-3-14B-Instruct-2512-Tensix-BFP4-MLP
- Modelo base: https://huggingface.co/mistralai/Ministral-3-14B-Instruct-2512-BF16
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Documentacion de Tenstorrent: https://docs.tenstorrent.com
- tt-metal (v0.81.1): https://github.com/tenstorrent/tt-metal
- Repositorio de referencia de Xylolabs: https://huggingface.co/Xylolabs/Ministral-3-14B-Instruct-2512-Tenstorrent-Tensix
