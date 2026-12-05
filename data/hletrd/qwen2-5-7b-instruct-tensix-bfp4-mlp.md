# hletrd/Qwen2.5-7B-Instruct-Tensix-BFP4-MLP

## Resumen

Qwen2.5-7B-Instruct-Tensix-BFP4-MLP es una cuantizacion del modelo Qwen2.5-7B-Instruct de Alibaba Qwen, adaptada especificamente para su ejecucion sobre aceleradores Tenstorrent Tensix (NPUs) mediante el stack de software tt-metal, ttnn y tt-forge. El trabajo lo firma hletrd (Xylolabs) y emplea cuantizacion de bloque en coma flotante (block floating point, BFP) con formatos bfloat4_b y bfloat8_b, una tecnica nativa del hardware Tensix que reduce el peso de los pesos sin requerir GPUs convencionales.

El modelo resuelve el problema de desplegar un LLM de 7.600 millones de parametros en hardware no-GPU con un coste de memoria notablemente inferior: el checkpoint BFP4 ocupa 6,262 GB empaquetado frente a los 15,23 GB del BF16 original, con una divergencia media KL de 0,0470 frente a BF16. La variante BFP8 (9,114 GB) reduce esa divergencia a 0,00158, lo que la hace practicamente indistinguible del modelo de referencia en calidad de distribucion de probabilidad.

Es relevante ahora porque demuestra una via practica de cuantizacion agresiva (4 bits en las capas MLP) especifica para aceleradores Tensix, un ecosistema en expansion para inferencia de bajo consumo. El modelo base conserva las capacidades de instruccion, tool calling y contexto largo de Qwen2.5, aunque la model card solo declara soporte de ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen2.5-7B-Instruct), cuantizado en formato block floating point para Tensix |
| Parametros totales | 7.615.616.512 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base Qwen2.5-7B-Instruct) |
| Tipos de cuantizacion | bfloat4_b (MLP) + bfloat8_b (attention) en `bfp4/`; bfloat8_b (attention y MLP) en `bfp8/`; resto en bf16 |
| Idiomas soportados | en (segun model card) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (indexados), con metadatos JSON de cuantizacion (`quant4.json`) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del Qwen2.5-7B-Instruct: un transformer decoder-only denso de 7.600 millones de parametros con atencion por cabezas agrupadas (GQA) y RoPE. Sobre esa base, esta publicacion no reentrena el modelo, sino que aplica cuantizacion post-entrenamiento de tipo block floating point (BFP) mediante la herramienta tensix-bfp-gptq. En la variante `bfp4/`, las capas MLP se almacenan en bfloat4_b mientras que la atencion permanece en bfloat8_b y el resto de tensores en bf16; en `bfp8/`, atencion y MLP usan bfloat8_b.

El proceso de cuantizacion se documenta con una metrica de divergencia: la KL media frente a BF16 calculada sobre 16.104 posiciones de texto en ingles y coreano (WikiText-2 test y Wikipedia en coreano). El resultado es 0,0470 para BFP4 y 0,00158 para BFP8. Como referencia, el autor incluye Q4_K_M de llama.cpp con KL 0,0369 y tamano de 4,683 GB, lo que situa a BFP4 ligeramente por encima en divergencia pero con un tamano mayor. No se detalla la composicion del dataset de calibracion ni si hubo ajuste fino adicional.

## Capacidades

- Generacion de texto conversacional e instruccional, heredada de Qwen2.5-7B-Instruct.
- Razonamiento multi-paso y respuesta a instrucciones complejas.
- Generacion de codigo y matematicas (capacidades del modelo base).
- Soporte de tool calling / function calling (propio del modelo base Instruct).
- Capacidades multilingues del modelo base, aunque la model card de esta cuantizacion solo declara ingles.
- Ejecucion nativa en NPUs Tenstorrent Tensix mediante ttnn y tt-forge, ademas de inferencia estandar en transformers con `device_map="auto"`.
- No se documentan capacidades de vision, audio ni modo de razonamiento explicito en la informacion disponible.

## Casos de uso

- Inferencia en hardware Tenstorrent: desplegar el modelo en NPUs Tensix usando el formato `bfp4/` o `bfp8/` para aprovechar la memoria DRAM del acelerador y reducir el coste por token frente a BF16.
- Servicio de chat en ingles con presupuesto de memoria ajustado: el checkpoint BFP4 de 6,262 GB permite cargar el modelo completo en entornos con menos de 8 GB de pesos, manteniendo una KL de 0,0470 frente a BF16.
- Evaluacion de calidad de cuantizacion: usar la metrica KL publicada y los scripts `pack_tensix.py` y `verify_grid.py` para validar el round-trip de los pesos empaquetados antes de poner el modelo en produccion.
- Prototipado de pipelines de generacion de codigo: el modelo base soporta instrucciones y tool calling, por lo que puede integrarse en asistentes de programacion que se ejecuten sobre aceleradores Tensix en lugar de GPUs.
- Investigacion en cuantizacion BFP: servir como referencia reproducible de cuantizacion block floating point sobre un LLM de 7B, comparando BFP4 y BFP8 contra Q4_K_M y BF16.
- Despliegue con transformers en CPU/GPU para pruebas: la model card incluye un ejemplo funcional con `AutoModelForCausalLM` y `device_map="auto"`, util para validar respuestas antes de migrar a Tensix.
- Fine-tuning o evaluacion downstream sobre el checkpoint cuantizado: al estar en safetensors y con licencia Apache 2.0, permite experimentar con tecnicas de recuperacion de precision o adaptadores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la informacion disponible. La unica metrica de calidad publicada es la divergencia KL frente a BF16:

| Formato | Tamano empaquetado (GB) | KL media vs BF16 |
|---|---|---|
| `bfp4/` (MLP bfloat4_b, attention bfloat8_b) | 6,262 | 0,0470 |
| `bfp8/` (attention y MLP bfloat8_b) | 9,114 | 0,00158 |
| BF16 (Qwen2.5-7B-Instruct) | 15,23 | 0 |
| Q4_K_M (llama.cpp) | 4,683 | 0,0369 |

La KL se calcula sobre 16.104 posiciones de ingles y coreano (WikiText-2 test y Wikipedia en coreano). No se aportan datos de latencia ni throughput.

## Requisitos de hardware

- VRAM/RAM para inferencia: aproximadamente 6,3 GB para `bfp4/` y 9,1 GB para `bfp8/` en pesos empaquetados; en inferencia con transformers en bf16 se requiere espacio adicional para activaciones y cache KV.
- Hardware objetivo: NPUs Tenstorrent Tensix con tt-metal v0.81.1 y el plugin `pjrt-plugin-tt==1.4.0`.
- GPUs convencionales: al ser safetensors estandar, puede cargarse en GPUs con suficiente memoria (una RTX 4090 de 24 GB cubre el modelo en bf16 con holgura; una GPU de 8-12 GB puede alojar la variante BFP4 si el runtime la soporta).
- Consumer GPU: si, en tarjetas con al menos 8 GB para la variante BFP4 en el runtime adecuado; la variante BFP8 requiere alrededor de 10-12 GB.
- Opciones de despliegue: transformers con `device_map="auto"`, tt-transformers con `--use_hf_rope`, tt-forge con `torch.compile(backend="tt")` y ejecucion directa en Tensix mediante ttnn.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / tamano | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen2.5-7B-Instruct-Tensix-BFP4-MLP (este) | 7,62 B | no disponible | safetensors BFP4/BFP8, 6,26-9,11 GB | Apache 2.0 | Hugging Face, 190 descargas |
| Qwen2.5-7B-Instruct (base) | 7,62 B | no disponible | safetensors BF16, 15,23 GB | Apache 2.0 | Hugging Face |
| Q4_K_M de llama.cpp (referencia del autor) | 7,62 B | no disponible | GGUF, 4,68 GB | Apache 2.0 (derivada) | Distribucion via llama.cpp |
| Otras cuantizaciones Tensix de 7B | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa se limita a las alternativas citadas en la propia model card; no se dispone de datos de rendimiento en tareas para establecer una comparacion cualitativa.

## Limitaciones y advertencias

- La cuantizacion BFP4 introduce una divergencia KL de 0,0470 frente a BF16, superior a la de Q4_K_M (0,0369); puede degradar tareas sensibles a la precision numerica.
- La model card solo declara soporte de ingles, aunque el modelo base es multilingue; el comportamiento en otros idiomas tras la cuantizacion no esta documentado.
- No se publican resultados de benchmarks de tareas, por lo que no es posible cuantificar la perdida de rendimiento en MMLU, HumanEval u otras pruebas.
- El modelo esta pensado para hardware Tensix; fuera de ese ecosistema la ventaja de tamano se mantiene, pero el soporte de runtime para BFP4/BFP8 en GPUs convencionales no esta garantizado.
- Riesgo de alucinacion inherente al modelo base Qwen2.5-7B-Instruct, no mitigado por la cuantizacion.
- Requiere tt-metal v0.81.1 y el flag `--use_hf_rope` para ejecucion en Tensix; versiones distintas pueden no ser compatibles.
- Licencia Apache 2.0 permite uso comercial, pero se debe conservar el aviso `NOTICE` con los cambios realizados.
- El repositorio tiene 190 descargas y 0 likes, lo que indica una validacion comunitaria limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hletrd/Qwen2.5-7B-Instruct-Tensix-BFP4-MLP
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Repositorio de la herramienta de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- Documentacion de Tenstorrent: https://docs.tenstorrent.com
- Blog de Qwen2.5: https://qwenlm.github.io/blog/qwen2.5/
- Paper de Qwen2 referenciado: arxiv:2407.10671
