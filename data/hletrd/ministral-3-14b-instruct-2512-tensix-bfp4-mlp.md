# hletrd/Ministral-3-14B-Instruct-2512-Tensix-BFP4-MLP

## Resumen

Ministral-3-14B-Instruct-2512-Tensix-BFP4-MLP es una cuantizacion del modelo Ministral-3-14B-Instruct-2512-BF16 de Mistral AI, adaptada especificamente para las NPU Tensix de Tenstorrent (arquitecturas Wormhole y Blackhole). El trabajo lo firma el usuario hletrd y se apoya en la herramienta tensix-bfp-gptq de Xylolabs. El objetivo es claro: hacer que un modelo de 13.506 millones de parametros pueda ejecutarse de forma eficiente en hardware de inferencia dedicado, reduciendo el peso de los pesos de 51,4 GB a unos 10,6 GB empaquetados en la variante BFP4.

La innovacion principal reside en el uso de block floating point (bfloat4_b y bfloat8_b), un formato nativo de las NPU Tensix que permite comprimir las matrices del MLP a 4 bits por bloque mientras se mantiene la atencion en bfloat8_b y el resto en bf16. El autor reporta una divergencia media de KL de 0,01849 frente al BF16 original, medida sobre 12.104 posiciones en ingles y coreano, lo que da una referencia cuantitativa de la perdida de fidelidad.

Es relevante ahora porque el ecosistema Tenstorrent esta madurando (TT-NN 0.83.0, tt-metal v0.81.1) y este tipo de exportaciones permiten desplegar modelos de la familia Mistral en aceleradores alternativos a GPU, con un consumo de 76,1 W en decodificacion sobre un chip Blackhole. La licencia Apache 2.0 facilita su adopcion comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Ministral-3-14B-Instruct-2512), cuantizada con block floating point |
| Parametros totales | 13.506.073.600 |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bfloat4_b (MLP), bfloat8_b (atencion), bf16 (resto) en la variante BFP4; bfloat8_b en atencion y MLP en la variante BFP8 |
| Idiomas soportados | en, fr, es, de, it, pt, nl, zh, ja, ko, ar |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (con metadatos quant4.json e indice de safetensors) |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer decoder-only de 14B de la familia Ministral, del que esta ficha solo cubre la version cuantizada. La torre de vision y su proyector se han eliminado deliberadamente en esta exportacion, por lo que el modelo resultante es exclusivamente de texto. La cuantizacion se aplica con block floating point, un esquema en el que un bloque de valores comparte un exponente comun y cada elemento se almacena con una mantisa reducida; en Tensix esto se materializa en los tipos bfloat4_b y bfloat8_b.

El proceso de cuantizacion usa la herramienta tensix-bfp-gptq de Xylolabs y produce dos carpetas: text-bfp4 (MLP en bfloat4_b, atencion en bfloat8_b, resto bf16, 10,576 GB empaquetados) y text-bfp8 (atencion y MLP en bfloat8_b, 15,609 GB). El autor valida la fidelidad con una metrica de divergencia KL media sobre 12.104 posiciones de WikiText-2 y Wikipedia en coreano, en texto plano y con plantilla de chat, con un limite de 1,5 veces la referencia Q4_K_M. Ademas, verifica en dispositivo que 32 tokens greedy coinciden con transformers sobre los mismos pesos y que las capas 0, 20 y 39 alcanzan un PCC de al menos 0,99996. No se detalla en la informacion disponible el volumen de tokens de entrenamiento ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto en once idiomas: ingles, frances, espanol, aleman, italiano, portugues, neerlandes, chino, japones, coreano y arabe.
- Razonamiento y respuesta conversacional multi-turno mediante plantilla de chat (apply_chat_template).
- Generacion de codigo y matematicas, heredadas del modelo base Ministral-3-14B-Instruct.
- No incluye vision: la torre de vision y el proyector fueron eliminados en esta exportacion.
- Soporte de tool calling y function calling: no confirmado en la informacion disponible para esta variante cuantizada.
- Capacidades de agente y razonamiento multi-paso: no confirmadas en la informacion disponible.
- Modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia en NPU Tenstorrent: el caso natural es desplegar el modelo en placas Wormhole o Blackhole (por ejemplo TT-QuietBox 2) usando tt-metal y TT-NN, aprovechando los formatos nativos bfloat4_b y bfloat8_b para reducir el uso de DRAM.
- Servicio de texto en produccion con bajo consumo: con 76,1 W en decodificacion sobre un chip Blackhole, encaja en entornos donde la eficiencia energetica es critica, como edge computing industrial o centros de datos con restricciones de potencia.
- Atencion al cliente multilingue: al cubrir once idiomas, puede gestionar conversaciones en espanol, frances, aleman, arabe o japones con una sola instancia, simplificando el despliegue.
- Generacion de codigo asistida: integrable en pipelines de desarrollo para autocompletar, explicar o refactorizar fragmentos, siempre que se valide la calidad tras la cuantizacion BFP4.
- Procesamiento por lotes de documentos: con un prefill de 2.937 tok/s en pp512 sobre Blackhole, es adecuado para resumir o clasificar lotes de texto en ingles y coreano, idiomas cubiertos por la validacion KL.
- Prototipado e investigacion en hardware alternativo: sirve como banco de pruebas para estudiar el impacto de block floating point en la calidad de un modelo de 14B, comparando las variantes BFP4 y BFP8.
- Despliegue en entornos con licencia permisiva: al ser Apache 2.0, puede incorporarse a productos comerciales sin obligaciones de copyleft, sujeto a las condiciones del modelo base.

## Benchmarks y rendimiento

Datos de rendimiento en Tenstorrent Blackhole (TT-QuietBox 2), un chip de una placa p300c, batch 1, decodificacion trazada, relojes de fabrica, media de 3 ejecuciones con tensix-runner 5fd3503 sobre TT-NN 0.83.0:

| Metrica | text-bfp8 |
|---|---|
| Prefill pp512 (tok/s) | 2.937 |
| Primer token con prompt de 512 tokens (ms) | 174,3 |
| Decodificacion tg128 (tok/s) | 20,4 |
| Decodificacion a profundidad 4096 (tok/s) | 19,6 |
| Potencia en decodificacion (W) | 76,1 |

Fidelidad frente a BF16:

| Variante | Tamano empaquetado (GB) | KL media |
|---|---|---|
| text-bfp4 | 10,576 | 0,01849 |
| text-bfp8 | 15,609 | 0,00046 |

No se han publicado resultados de benchmarks de calidad tipo MMLU, HumanEval o GSM8K en la informacion disponible.

## Requisitos de hardware

- VRAM/DRAM estimada: la variante BFP4 ocupa 10,576 GB empaquetados y la BFP8 15,609 GB; el repo completo pesa 51,4 GB.
- Hardware objetivo: NPU Tensix de Tenstorrent, arquitecturas Wormhole y Blackhole (probado en una placa p300c con un chip Blackhole).
- GPU consumer: no es el destino de esta exportacion; la carga en transformers con dtype bfloat16 y device_map auto requiere memoria suficiente para los pesos en bf16, muy por encima de una RTX 4090 de 24 GB.
- Opciones de despliegue: tt-metal v0.81.1 con tt-transformers y la demo simple_text_demo.py; tambien carga en transformers para validacion en CPU/GPU.
- Herramientas auxiliares: tensix-runner 5fd3503 para mediciones, pack_tensix.py y verify_grid.py para empaquetar y verificar matrices.
- Latencia y throughput: primer token en 174,3 ms con prompt de 512 tokens y 20,4 tok/s en decodificacion sobre Blackhole (variante BFP8).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Hardware objetivo | Notas |
|---|---|---|---|---|---|
| Ministral-3-14B-Instruct-2512-Tensix-BFP4-MLP (este) | 13,5B | no disponible | Apache 2.0 | NPU Tensix (Wormhole, Blackhole) | Cuantizado BFP4/BFP8, sin vision |
| Ministral-3-14B-Instruct-2512-BF16 (base) | 13,5B | no disponible | Apache 2.0 | GPU/CPU | Precision completa, incluye vision |
| Ministral-3-14B-Instruct-2512-Tenstorrent-Tensix (repo unificado de Xylolabs) | 13,5B | no disponible | Apache 2.0 | NPU Tensix | Contiene las carpetas text-bfp4 y text-bfp8 |

No se dispone de datos de benchmarks de calidad comparables entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion BFP4 introduce una divergencia media de KL de 0,01849 frente a BF16; puede degradar tareas sensibles a la precision, como matematicas o generacion de codigo complejo.
- Se ha eliminado la torre de vision: no admite entradas de imagen, a diferencia del modelo base.
- La validacion KL se limita a ingles y coreano; el rendimiento en los otros nueve idiomas declarados no esta cuantificado.
- El modelo esta pensado para NPU Tensix; ejecutarlo en GPU o CPU con transformers es posible pero no aprovecha los formatos bfloat4_b y bfloat8_b.
- Requiere versiones concretas de software (tt-metal v0.81.1, TT-NN 0.83.0, KMD 2.12.0, firmware 19.15.0); incompatibilidades de version pueden romper la carga.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se documentan mitigaciones especificas en esta variante.
- Sesgos conocidos: no documentados en la informacion disponible.
- Licencia Apache 2.0 heredada del modelo base; conviene revisar la tarjeta del modelo original para condiciones adicionales.
- El autor indica que la tarjeta del modelo base queda truncada en la informacion disponible, por lo que podrian existir clausulas no recogidas aqui.

## Enlaces

- Hugging Face: https://huggingface.co/hletrd/Ministral-3-14B-Instruct-2512-Tensix-BFP4-MLP
- Modelo base: https://huggingface.co/mistralai/Ministral-3-14B-Instruct-2512-BF16
- Repo unificado de Xylolabs: https://huggingface.co/Xylolabs/Ministral-3-14B-Instruct-2512-Tenstorrent-Tensix
- Herramienta de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- Runner de medicion: https://github.com/XylolabsInc/tensix-runner
- Commit del runner: https://github.com/XylolabsInc/tensix-runner/tree/5fd350392f5354d3226a7308a6cccb6106af653b
- tt-metal: https://github.com/tenstorrent/tt-metal
- Benchmarks completos: https://huggingface.co/hletrd/Ministral-3-14B-Instruct-2512-Tensix-BFP4-MLP/blob/main/BENCHMARKS.md
