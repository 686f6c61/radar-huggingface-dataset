# HanaLLM/Qwen4-35B-A3B-Japanese-QLoRA

## Resumen

Qwen4-35B-A3B-Japanese-QLoRA es un adaptador LoRA experimental publicado por HanaLLM sobre el modelo base Qwen/Qwen4-35B-A3B. Su objetivo no es mejorar la inteligencia del modelo, sino la naturalidad de la expresion en japones mediante una tecnica que el autor denomina "editorial distillation": el modelo base genera respuestas y un modelo docente (Gemma 4 31B IT QAT Q4_0) reescribe unicamente la forma linguistica, preservando hechos, logica, numeros y codigo. El resultado es un adaptador PEFT de 14,25 millones de parametros entrenables que se distribuye de forma independiente, sin pesos fusionados.

El adaptador se entrena con QLoRA de solo atencion sobre el backbone de texto del modelo base, dejando congelados el router MoE, los expertos enrutados (en NF4), los expertos compartidos, el encoder de vision y el cabezal MTP. Se trata de una version piloto (v0.1 Experimental, checkpoint epoch_2) pensada para evaluacion, no para produccion. El conjunto de datos es muy reducido: 338 ejemplos adoptados (303 de entrenamiento, 35 de validacion) con 238.982 tokens en total.

La relevancia de esta ficha es doble: por un lado, documenta un caso de adaptacion linguistica de bajo coste (entrenamiento en una sola RTX 5090 en menos de tres horas); por otro, sirve como ejemplo de publicacion de adaptadores PEFT con advertencias explicitas sobre lo que la mejora de perplejidad no implica. El modelo base Qwen4-35B-A3B es un MoE con atencion hibrida (Gated DeltaNet y Qwen Sparse Attention) y un encoder de vision, aunque el adaptador solo afecta al backbone de texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre backbone de texto de Qwen4MoeForCausalLM (MoE con atencion hibrida Gated DeltaNet + Qwen Sparse Attention) |
| Parametros totales | 14.254.080 parametros entrenables (~14,25 M) en 260 tensores LoRA; el modelo base no se incluye en el repo |
| Parametros activos | No disponible (dato del adaptador; el modelo base es MoE A3B, pero no se detalla el reparto activo) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | El adaptador se distribuye en safetensors PEFT; el base se entrena con expertos enrutados en 4-bit NF4; no se publican GGUF ni otras cuantizaciones del adaptador |
| Idiomas soportados | Japones (ja), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA, libreria peft) |

## Arquitectura y entrenamiento

El adaptador se aplica mediante QLoRA de solo atencion sobre el backbone de texto del modelo base. Los modulos entrenables son los de Gated DeltaNet (`in_proj_qkv`, `in_proj_z`, `out_proj` dentro de `linear_attn`) y los de Qwen Sparse Attention (`q_proj`, `k_proj`, `v_proj`, `o_proj` dentro de `self_attn`). Permanecen congelados el router MoE (`mlp.gate`), los expertos enrutados (almacenados en 4-bit NF4), los expertos compartidos, el modulo de embedding N-gram por capa (PLE, offloaded a RAM de CPU en BF16, ~38,15 GiB), las hyper-connections, `embed_tokens`, `lm_head`, el cabezal MTP y el encoder de vision.

La configuracion de entrenamiento usa r=16, lora_alpha=32, lora_dropout=0,05, optimizador PagedAdamW8bit con weight_decay=0,01, tasa de aprendizaje 1e-4 con decaimiento coseno y 10% de warmup, batch efectivo de 8 (batch_size=1, grad_accum=8), 3 epocas y 114 pasos de optimizador, con checkpoint epoch_2 seleccionado de forma provisional. Se ejecuto en una unica NVIDIA GeForce RTX 5090 (32 GB VRAM) con 128 GB de RAM en Windows 11, en aproximadamente 2 h 40 min, con pico de 26,40 GiB de VRAM y 41,21 GiB de RAM, sin OOM ni pasos no finitos.

La innovacion metodologica es la "editorial distillation": el alumno (Qwen4-35B-A3B con razonamiento desactivado) responde primero a prompts japoneses nuevos en dominios diversos (roleplay multi-turno, conversacion diaria, ciencia y tecnologia, explicaciones especializadas, logica y codigo, matices del japones); despues el docente (Gemma 4 31B IT QAT Q4_0 con razonamiento activado) recibe el system prompt y el historial y reescribe solo la expresion japonesa (lexico, colocaciones, pragmatica, flujo de frases y parrafos), preservando hechos, logica, numeros, codigo, matematicas y tono de personaje. Una validacion programatica descarta muestras con numeros eliminados, codigo alterado, matematicas perdidas o kanji fuera de CP932, y normaliza flechas y simbolos LaTeX espurios a Unicode. El dataset final tiene 338 ejemplos (303 train, 35 val, split estratificado 90/10), 238.982 tokens totales y 197.638 tokens con perdida activa (media 707,0, maximo 2.027). El desglose por categoria es: rp 107 ejemplos / 11.934 tokens, daily 106 / 46.822, nuance_ja 69 / 69.219, science_tech 31 / 34.108, specialist 19 / 28.472 y logic_code 6 / 7.083. Se usa la plantilla de chat oficial de Qwen4 sin thinking (`enable_thinking=False`), con mascara -100 en sistema, usuario y turnos previos, calculando la perdida solo sobre la respuesta final del asistente.

## Capacidades

- Generacion de texto en japones e ingles sobre el modelo base Qwen4-35B-A3B.
- Mejora de naturalidad en japones: seleccion lexica, colocaciones, pragmatica y flujo de frases y parrafos, segun la metodologia de destilacion editorial.
- Conversacion multi-turno y roleplay con tono de personaje preservado (categoria rp del dataset).
- Conversacion cotidiana y explicaciones tecnicas o especializadas en japones.
- Razonamiento logico y generacion de codigo, aunque con solo 6 ejemplos de entrenamiento en la categoria logic_code.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada para el adaptador (depende del modelo base).
- Capacidades de agente y razonamiento multi-paso: no disponible en la informacion proporcionada para el adaptador.
- Capacidades multilingues limitadas a ja y en segun los metadatos; el adaptador no entrena otros idiomas.
- Vision: el encoder de vision del modelo base queda congelado y excluido del adaptador; no se documenta su uso.
- Modo thinking: el adaptador se entrena con la plantilla sin thinking (`enable_thinking=False`); no se documenta soporte de modo thinking en el adaptador.

## Casos de uso

- Localizacion y pulido de textos japoneses: el adaptador reescribe respuestas generadas por el modelo base para mejorar lexico, colocaciones y pragmatica, util en pipelines de traduccion o redaccion asistida donde se parte de un borrador y se busca naturalidad nativa.
- Asistentes conversacionales en japones: gracias al entrenamiento en dialogos multi-turno con persona (categoria rp, 107 ejemplos), puede mantener conversaciones con tono consistente en escenarios de atencion al cliente o acompanamiento, siempre que se valide la calidad en produccion.
- Generacion de contenido editorial en japones: articulos, explicaciones y material divulgativo donde importa el registro y el flujo de parrafos, con la advertencia de que la mejora es estilistica y no de conocimiento.
- Prototipado de adaptadores linguisticos de bajo coste: sirve como referencia reproducible para equipos que quieran adaptar un MoE grande a un idioma concreto usando una sola GPU consumer (RTX 5090, 32 GB) y QLoRA.
- Investigacion en destilacion editorial: el diseno alumno-docente con validacion programatica (preservacion de numeros, codigo y matematicas) es un caso de estudio para experimentos de reescritura controlada.
- Evaluacion de naturalidad frente a perplejidad: util para laboratorios que quieran contrastar metricas de PPL con juicios humanos en japones, dado que el autor advierte explicitamente que la reduccion de PPL no implica mejora de inteligencia.
- Base para experimentos de matices del japones: la categoria nuance_ja (69 ejemplos, 69.219 tokens con perdida) concentra el mayor volumen de tokens y puede servir de punto de partida para estudiar pragmatica y estilo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona una evaluacion con metricas legibles por maquina y una reduccion de perplejidad (PPL) en un corpus reservado, pero los valores concretos no se incluyen en la informacion proporcionada. El autor advierte que la mejora de PPL no implica mejora de inteligencia, precision factual ni capacidad de razonamiento.

## Requisitos de hardware

- El adaptador en si ocupa 0,1 GB en el repositorio; el coste real lo determina el modelo base Qwen4-35B-A3B.
- VRAM estimada para inferencia del modelo base: no disponible en la informacion proporcionada; el entrenamiento del adaptador uso 26,40 GiB de pico en una RTX 5090 con expertos enrutados en NF4 y PLE offloaded a RAM.
- GPU recomendadas: no disponibles de forma explicita; el entrenamiento se realizo en una NVIDIA GeForce RTX 5090 (32 GB). Para el modelo base completo se requeriria hardware de mayor capacidad, no detallado.
- Cabe en GPU consumer: el entrenamiento QLoRA cupo en una RTX 5090; la inferencia del base completo no esta documentada.
- Opciones de despliegue: el adaptador es PEFT y se carga con la libreria peft sobre transformers; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Japanese-QLoRA (este) | 14,25 M entrenables (adaptador sobre base MoE) | No disponible | Sin benchmarks publicados; mejora de PPL no cuantificada en la informacion | Apache 2.0 | Hugging Face, 0 descargas, 0 likes |
| Qwen/Qwen4-35B-A3B (base) | No disponible en detalle (MoE A3B) | No disponible | No disponible | Apache 2.0 | Hugging Face |
| google/gemma-4-31B-it (docente) | 31B (segun nombre) | No disponible | No disponible | Apache 2.0 | Hugging Face |
| lmstudio-community/gemma-4-31B-it-QAT-GGUF (docente cuantizado) | 31B (segun nombre), Q4_0 | No disponible | No disponible | Apache 2.0 | Hugging Face |

No se dispone de datos de rendimiento comparables entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Version experimental (v0.1 Experimental, checkpoint epoch_2 provisional): no apta para produccion sin validacion adicional.
- La reduccion de PPL en un corpus reservado no implica mejora de inteligencia, precision factual ni razonamiento; el autor lo advierte de forma explicita.
- Dataset muy pequeno (338 ejemplos, 303 de entrenamiento) y desequilibrado: solo 6 ejemplos de logica y codigo, lo que limita la mejora en esas areas.
- Riesgo de alucinacion heredado del modelo base; el adaptador no lo corrige y solo reescribe la forma.
- Idiomas limitados a japones e ingles; no se entrena ni evalua en castellano ni en otros idiomas.
- El adaptador no incluye pesos fusionados, Loop Adapter, LangGuard ni packs de personaje; requiere cargar el modelo base por separado.
- Componentes congelados (router MoE, expertos, vision, MTP) no se adaptan; el encoder de vision no se entrena.
- Entrenado con plantilla sin thinking; el comportamiento con modo thinking no esta documentado.
- Licencia Apache 2.0 permite uso comercial, pero las advertencias del autor sobre calidad experimental deben tenerse en cuenta en cualquier despliegue.
- Sin descargas ni likes en el momento de la consulta; sin validacion externa conocida.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/HanaLLM/Qwen4-35B-A3B-Japanese-QLoRA
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Modelo docente (upstream): https://huggingface.co/google/gemma-4-31B-it
- Modelo docente cuantizado (GGUF QAT): https://huggingface.co/lmstudio-community/gemma-4-31B-it-QAT-GGUF
