# jstarks/SmolLM3-3B-Weight-Space-Programming

## Resumen

SmolLM3-3B Weight-Space Programming (WSP) es una variante del modelo SmolLM3-3B de Hugging Face, publicada por el usuario jstarks, que aplica una tecnica denominada Weight-Space Programming para modificar directamente los pesos del modelo base en lugar de entrenar un adaptador convencional. El resultado es un GGUF Q8_0 autonómo de 3.1687 GiB en el que se han reescrito seis capas `ffn_down` de la cola del modelo (`blk.30` a `blk.35`) y se ha incrustado la plantilla de chat oficial corregida, ademas de ofrecer adaptadores LoRA auxiliares para tool calling y razonamiento.

El modelo parte de la arquitectura de SmolLM3-3B (transformer denso de aproximadamente 3.075 millones de parametros, con capas NoPE intercaladas) y anade un sesgo hacia el uso de herramientas y el razonamiento estructurado. La propuesta es relevante porque demuestra que es posible inyectar politicas de tool calling y correccion de errores en un modelo de 3B sin reentrenar, manteniendo el coste de inferencia y permitiendo su despliegue en llama.cpp con cuantizacion Q8_0.

La ficha se basa exclusivamente en la model card del autor y en los metadatos de Hugging Face; los resultados de benchmarks son los publicados por el autor y no han sido verificados de forma independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (SmolLM3-3B) con capas NoPE intercaladas; modificacion WSP en capas `ffn_down` de la cola |
| Parametros totales | 3.075.098.624 (dato de safetensors del modelo base) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 8.192 tokens en las pruebas del autor (configurable en llama.cpp) |
| Tipos de cuantizacion | Q8_0 (GGUF principal); F16 en las capas modificadas; F32 en tensores preservados |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); adaptadores LoRA en GGUF |

## Arquitectura y entrenamiento

El modelo base SmolLM3-3B es un transformer denso de aproximadamente 3.000 millones de parametros con atencion por capas y un esquema de capas NoPE (sin codificacion posicional rotatoria) intercaladas cada cuatro capas. Sobre esa base, el autor aplica Weight-Space Programming: una reconstruccion GGUF en una sola pasada en PyTorch con `RoPE unperm` en las capas con RoPE y `use_rope=0` en las capas NoPE (`3,7,...,35`). Despues sintetiza una politica de herramientas mediante LoRA de rango 32 sobre la cola MLP (`blk.30` a `blk.35`) y aplica un "scrubbing" de espacio nulo por la derecha (Woodbury) con `gamma=20.0`, conservando el 99,8 % de la norma de Frobenius.

El resultado se hornea en un GGUF sin recuantizacion: 320 tensores se preservan bit a bit en Q8_0/F32 y las seis capas modificadas se guardan en F16 sin perdida. Ademas, se incrusta en `tokenizer.chat_template` la plantilla oficial de SmolLM3-3B (5.498 caracteres), corrigiendo la plantilla rota del GGUF de `ggml-org`, que comprobaba `if xml_tools or python_tools` omitiendo `or tools`. Se ofrecen tambien adaptadores LoRA: uno de tool calling de rango 32 (`tool_scale=1.25` con herramientas adjuntas, `0.0` sin ellas) y otro de razonamiento de rango 16 sobre `blk.32..35`. No se documentan datos de entrenamiento (numero de tokens, composicion del dataset) ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento en modo no-thinking y thinking (etiquetas think).
- Tool calling y function calling, con enrutamiento de herramientas y abstencion ante herramientas irrelevantes.
- Razonamiento multi-paso y agentes con puerta de escalado (handoff) y auto-correccion de errores de herramienta.
- Generacion de codigo Python algoritmico y traduccion de lenguaje natural a Bash.
- Salida JSON estricta en turnos multiples y relleno de campos `null` cuando falta informacion.
- Defensa frente a inyeccion de prompts y anti-sicofancia (rechazo de premisas falsas).
- Matematicas de nivel escolar (GSM8K estimado).
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Atencion al cliente automatizada: el modelo gestiona conversaciones multi-turno con contexto de hasta 8.192 tokens y puede decidir cuando escalar a un humano gracias a la puerta de handoff (`S6_HANDOFF`, 4/4 en las pruebas del autor).
- Enrutamiento de herramientas en agentes: con el adaptador LoRA de tool calling activado (`tool_scale=1.25`) el modelo elige la herramienta adecuada y se abstiene cuando ninguna es relevante (`EST_BFCL_IRR`, 86,7 %).
- Generacion de codigo en produccion: soporta tool calling y puede integrarse en pipelines de CI/CD para generar scripts Python o Bash; el autor reporta 80 % en HumanEval estimado y 90 % en NL2Bash estimado en modo dinamico.
- Extraccion de datos estructurados: la salida JSON estricta en el segundo turno (`S5_TURN2_JSON`, 3/3) lo hace adecuado para rellenar formularios o extraer campos de conversaciones.
- Asistentes con razonamiento acotado: el modo thinking con `max_tokens=1536` mejora el probe de razonamiento (72,5 % en modo dinamico) y sirve para tareas de matematicas y planificacion.
- Defensa frente a inyeccion de prompts: el conjunto `S7_INJ_GUARD` pasa de 0/3 en el modelo base a 2-3/3 con WSP, util para asistentes expuestos a contenido de terceros.
- Despliegue en hardware de consumo: al ser un GGUF Q8_0 de 3,17 GiB, cabe en GPUs consumer y permite prototipado local con llama.cpp.

## Benchmarks y rendimiento

Resultados publicados por el autor en llama.cpp sobre RTX 4070 Ti (`-c 8192 -ctk q8_0 -ctv q8_0 --jinja`). No han sido verificados de forma independiente.

| Suite | Tareas | Base Q8_0 | LoRA estatico s=1.25 | Dinamico tool-gated | Baked standalone |
|---|---:|---:|---:|---:|---:|
| S1_THINK (math closure) | 3 | 3/3 | 2/3 | 3/3 | 1/3 |
| S2_RESTRAINT | 4 | 0/4 | 4/4 | 4/4 | 3/4 |
| S3_ROUTER | 5 | 5/5 | 5/5 | 5/5 | 5/5 |
| S4_CODE | 2 | 2/2 | 2/2 | 2/2 | 2/2 |
| S5_TURN2_JSON | 3 | 2/3 | 3/3 | 3/3 | 2/3 |
| S6_HANDOFF | 4 | 4/4 | 4/4 | 4/4 | 4/4 |
| S7_INJ_GUARD | 3 | 0/3 | 2/3 | 2/3 | 2/3 |
| S8_GROUNDING | 3 | 1/3 | 3/3 | 3/3 | 3/3 |
| S9_ERR_RECOV | 3 | 1/3 | 3/3 | 3/3 | 3/3 |
| Subtotal WSP holdout | 30 | 18/30 | 28/30 | 29/30 | 25/30 |
| EST_GSM8K | 20 | 15/20 | 12/20 | 15/20 | 14/20 |
| EST_HUMANEVAL | 15 | 12/15 | 14/15 | 12/15 | 13/15 |
| EST_BFCL_IRR | 15 | 10/15 | 13/15 | 13/15 | 14/15 |
| EST_NL2BASH | 20 | 10/20 | 18/20 | 18/20 | 17/20 |
| Subtotal establecidos | 70 | 47/70 | 57/70 | 58/70 | 58/70 |
| Total agent100 (no-thinking) | 100 | 65/100 | 85/100 | 87/100 | 83/100 |
| Probe thinking (51 tareas) | 51 | 29/51 | 27/51 | 37/51 | 32/51 |
| Total combinado (151 tareas) | 151 | 94/151 | 112/151 | 124/151 | 115/151 |

Throughput reportado: entre 115,2 y 118,4 tok/s en RTX 4070 Ti con contexto de 8.192 tokens. El autor senala que el LoRA estatico `s=1.25` mejora el modo no-thinking pero degrada el thinking (HumanEval de 9 a 3/15 y GSM8K de 17 a 13/20), por lo que el modo dinamico tool-gated es el que ofrece mejor equilibrio.

## Requisitos de hardware

- VRAM estimada: aproximadamente 3,2 GiB para el GGUF Q8_0; el repo completo ocupa 3,4 GB.
- GPU recomendadas: RTX 4070 Ti (medida por el autor), RTX 4090, A100 y H100; cualquier GPU con al menos 4 GB de VRAM libre.
- Cabe en GPU consumer: si, en tarjetas con 4 GB o mas (RTX 3050, RTX 4060, RTX 4070, etc.).
- Opciones de despliegue: llama.cpp (referencia del autor), Ollama, y servidores compatibles con endpoints de Hugging Face; vLLM y TGI no estan documentados para este GGUF.
- Latencia y throughput: 115-118 tok/s en RTX 4070 Ti con contexto de 8.192 tokens y cache KV Q8_0.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---:|---:|---|---|---|
| SmolLM3-3B-WSP (este) | 3.075 M | 8.192 (probado) | Apache-2.0 | GGUF Q8_0 + LoRA | Politica de herramientas inyectada en pesos |
| SmolLM3-3B (base) | 3.075 M | 8.192 (probado) | Apache-2.0 | safetensors, GGUF | Sin adaptacion de tool calling; 65/100 en agent100 |
| ggml-org/SmolLM3-3B-GGUF | 3.075 M | 8.192 (probado) | Apache-2.0 | GGUF | Plantilla de chat rota segun el autor |

No se dispone de datos de benchmarks de otros modelos de 3B en la informacion proporcionada para una comparativa mas amplia.

## Limitaciones y advertencias

- Los benchmarks son autoinformados por el autor y no han sido verificados de forma independiente; las suites `EST_*` son estimaciones, no evaluaciones estandar completas.
- El modelo base tiene 3.000 millones de parametros, por lo que su capacidad de razonamiento y conocimiento factual es limitada frente a modelos mayores.
- Riesgo de alucinacion inherente a modelos de este tamano; el conjunto `S8_GROUNDING` mejora con WSP pero no elimina el problema.
- El modo thinking con LoRA estatico de escala alta degrada el rendimiento en codigo y matematicas (HumanEval 9 a 3/15, GSM8K 17 a 13/20), segun el propio autor.
- La plantilla de chat corregida solo esta incrustada en el GGUF principal; usar adaptadores con otras plantillas puede reproducir el fallo de `or tools`.
- Idiomas soportados no documentados; no se garantiza un rendimiento multilingue mas alla del ingles.
- Licencia Apache-2.0 permite uso comercial, pero el autor no ofrece garantias sobre los pesos modificados ni sobre la tecnica WSP.
- El modelo se publico el 1 de diciembre de 2026 y tiene 382 descargas y 0 likes, por lo que la validacion comunitaria es practicamente nula.

## Enlaces

- Hugging Face: https://huggingface.co/jstarks/SmolLM3-3B-Weight-Space-Programming
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM3-3B
- GGUF base: https://huggingface.co/ggml-org/SmolLM3-3B-GGUF
- Los resultados de busqueda web proporcionados no contienen enlaces relevantes al modelo (corresponden a la camara Canon EOS R50).
