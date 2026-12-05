# milemileman/MileOne-RP-Qwen4-35B-A3B

## Resumen

MileOne-RP-Qwen4-35B-A3B es un ajuste fino (fine-tune) de tipo roleplay y prosa literaria sobre el modelo Qwen4-35B-A3B, desarrollado por el usuario independiente milemileman. Se trata de un experimento comunitario, no afiliado al equipo Qwen ni a Alibaba, cuyo objetivo es mejorar la voz de personaje, el subtexto y el ritmo narrativo del modelo base sin degradar su seguimiento de contexto largo ni sus trazas de razonamiento. El modelo base es una arquitectura MoE de 35B parametros con aproximadamente 3B activos, y el fine-tune se realizo mediante LoRA restringido exclusivamente a las proyecciones de los expertos compartidos.

El ajuste emplea dos etapas: un SFT suave seguido de una ronda de RPO (preferencia) anclada, con enmascaramiento de las etiquetas think para que el modelo conserve el comportamiento de razonamiento nativo de Qwen4 y solo aprenda estilo y preferencia sobre la prosa final. Se distribuye principalmente como un GGUF cuantizado en IQ4_XS (unos 29,07 GiB) pensado para ejecutarse en hardware de consumo con 16 GB de VRAM y 32 GB de RAM, ademas del adaptador PEFT LoRA original para quien quiera fusionarlo con los pesos base.

Su relevancia radica en que demuestra una receta de bajo coste (unos 27 minutos de entrenamiento en una sola GPU de 96 GB) para especializar un MoE grande en escritura creativa manteniendo intactas las capas de atencion y los expertos enrutados, lo que preserva el contexto largo. Esta orientado a usos de rol conversacional, escritura de prosa y front-ends como SillyTavern.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Qwen4) con capas GDN (linear_attn) y QSA (self_attn); fine-tune LoRA sobre expertos compartidos |
| Parametros totales | 56.376.690.560 (segun safetensors); el nombre comercial indica 35B |
| Parametros activos | Aproximadamente 3B (denominacion A3B) |
| Longitud de contexto | 32.768 tokens (configuracion de servicio recomendada) |
| Tipos de cuantizacion | IQ4_XS (publicada); el adaptador permite generar Q4_K_M, Q5_K_M, Q8_0, etc. |
| Idiomas soportados | Ingles (segun model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (IQ4_XS) y safetensors (adaptador PEFT LoRA) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con 40 capas, de las cuales 30 son capas GDN (linear_attn) y 10 son capas QSA (self_attn), con 256 expertos enrutados y expertos compartidos. El fine-tune congela por completo las capas de atencion, los 256 expertos enrutados y aplica LoRA unicamente a las 120 proyecciones MLP de los expertos compartidos (gate_proj, up_proj, down_proj en 40 capas x 3). El adaptador tiene rango 32, alpha 64 y 9,83M parametros entrenables. Esta restriccion se adopto porque iteraciones previas que adaptaban GDN y QSA degradaban el seguimiento de contexto largo en la franja de 8K-12K tokens.

El entrenamiento consta de dos etapas sobre un dataset privado y curado de roleplay literario y preferencias. La etapa 1 es un SFT suave de 0,75 epocas con lr=5e-5 (coseno), acumulacion de gradiente 4 y 8,0 minutos, con 134 conversaciones de entrenamiento y 10 de validacion; la perdida de prosa en validacion bajo de 1,9559 a 1,7716. La etapa 2 es un RPO anclado inicializado desde el mejor adaptador SFT, con beta=0,15, ancla NLL alpha=0,20, lr=1,5e-5, acumulacion 8 y 163 pares de preferencia durante 19,1 minutos. Ademas, las etiquetas think se enmascaran en la perdida (-100) para que el modelo solo aprenda estilo sobre la prosa final. Una ablacion con una segunda ronda de RPO sobre pares de contexto largo (8K-11K) empeoro la evaluacion ciega de 6,79 a 5,57, por lo que se descarto.

## Capacidades

- Generacion de texto y escritura creativa: prosa literaria, voz de personaje, subtexto y control de ritmo narrativo.
- Roleplay conversacional multi-turno, orientado a front-ends como SillyTavern.
- Razonamiento nativo de Qwen4 conservado mediante etiquetas think, con presupuesto de razonamiento configurable.
- Seguimiento de contexto largo (hasta 32K tokens en la configuracion recomendada), preservado al no tocar las capas de atencion.
- Soporte de plantilla Jinja de Qwen4 para chat.
- Capacidades multilingues limitadas al ingles segun la model card.
- No se documenta soporte explicito de tool calling, vision ni audio en la informacion disponible.

## Casos de uso

- Roleplay conversacional en SillyTavern: el modelo mantiene voz de personaje y subtexto a lo largo de sesiones largas gracias a su contexto de 32K tokens y al enmascaramiento de las etiquetas think, que separa razonamiento de prosa.
- Escritura de ficcion y prosa literaria: adecuado para generar narrativa con ritmo y coherencia estilistica, ya que el SFT y el RPO se entrenaron especificamente sobre prosa curada.
- Simulacion de personajes para prototipos de videojuegos o narrativa interactiva: su naturaleza MoE con 3B activos permite decodificacion rapida en hardware de consumo, util para iterar dialogos en tiempo real.
- Generacion de dialogos con continuidad de canon en contextos de 8K-11K tokens: el diseno de LoRA sobre expertos compartidos evita las perdidas de seguimiento observadas al adaptar capas de atencion.
- Despliegue local en estaciones de trabajo con 16 GB de VRAM y 32 GB de RAM: el GGUF IQ4_XS y las recetas de llama.cpp o Strata permiten servir el modelo con offloading a RAM del sistema.
- Base para otros fine-tunes de rol: el adaptador LoRA publicado (19,7 MB) puede fusionarse con Qwen4-35B-A3B para generar otras cuantizaciones o experimentar con nuevas mezclas de preferencias.
- Evaluacion comparativa de tecnicas de alineacion (SFT + RPO anclado) en modelos MoE grandes, dado que la model card documenta la ablacion negativa de una segunda ronda de RPO.

## Benchmarks y rendimiento

La model card incluye una evaluacion ciega con 4 jueces LLM sobre 9 escenarios (5 de holdout/OOD/contexto largo y 4 literarios no vistos), con rubrica 0-10 y etiquetas aleatorizadas. Los resultados disponibles son parciales (la tabla se corta en el modelo base).

| Modelo | Media ciega ronda 4 | Parte 1 (holdout/contexto largo) | Parte 2 (literario no visto) |
|---|---:|---:|---:|
| MileOne-Qwen4-35B-A3B | 6,79 | 6,64 | 6,97 |
| Ablacion RPO segunda ronda (no publicada) | 5,57 | 4,62 | 6,78 |
| Qwen4-35B-A3B base | no disponible (tabla truncada) | no disponible | no disponible |

Rendimiento de inferencia reportado por el autor (RTX 4060 Ti 16 GB, 32 GB DDR5, contexto 32K):

| Motor | Decodificacion | Prefill |
|---|---:|---:|
| Strata v0.1.74 (Loop OFF) | 72,5-74,8 tok/s | 513-1.608 tok/s |
| llama.cpp b12977 (CUDA 12.4) | ~37-51,6 tok/s | no disponible |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el GGUF IQ4_XS ocupa 29,07 GiB y no cabe entero en 16 GB de VRAM; requiere offloading a RAM del sistema.
- GPU recomendadas: el autor valida RTX 4060 Ti 16 GB; para carga completa en VRAM se necesitarian GPUs de 32 GB o mas (A100 40 GB, H100, RTX 6000 Ada). El entrenamiento se realizo en una sola GPU de 96 GB.
- Cabe en GPU de consumo: si, en 16 GB de VRAM con 32 GB de RAM mediante offloading de expertos (ncmoe) y cache de expertos.
- Opciones de despliegue: llama.cpp (llama-server con --jinja, -fa, -ctk/-ctv q8_0, --spec-type draft-mtp), Strata v0.1.74, y cualquier runtime compatible con GGUF. El adaptador PEFT permite fusionar y generar otras cuantizaciones.
- Latencia y throughput: 72,5-74,8 tok/s de decodificacion en Strata y ~37-51,6 tok/s en llama.cpp; prefill de 513-1.608 tok/s (prompt de 11,2K tokens procesado en ~7,0 s en Strata).
- Ajustes de muestreo recomendados: temperature 0,75, min_p 0,06, top_p 0,95, top_k 0; DRY activado (multiplier 0,8, base 1,75, allowed_length 2) o repetition_penalty 1,05; max response tokens 1400-1600; reasoning budget 512.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MileOne-RP-Qwen4-35B-A3B | 56,4B totales / ~3B activos | 32K | Roleplay y prosa literaria | Apache 2.0 | GGUF IQ4_XS + adaptador LoRA |
| Qwen4-35B-A3B (base) | 56,4B totales / ~3B activos | no disponible en la informacion | Modelo generalista | Apache 2.0 | Pesos base en Hugging Face |
| Ablacion RPO segunda ronda (no publicada) | 56,4B totales / ~3B activos | 8K-11K en entrenamiento | Roleplay (descartada) | no aplica | No publicada |

No se dispone de datos de otros fine-tunes de rol comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo orientado exclusivamente al ingles segun la model card; el rendimiento en castellano no esta documentado.
- Riesgo de alucinacion y de deriva de canon en contextos largos, especialmente si se usa razonamiento sin limite; se recomienda fijar un reasoning budget (por ejemplo 512) y evitar samplers muy calientes.
- En sesiones largas (prueba de estres de 200 turnos) el modelo mostro eco de frases y parrafos si no se activa DRY o una penalizacion de repeticion ligera.
- El uso de presets con temperature 1,0 y min_p 0,0 degrada la continuidad fisica y espacial en un MoE de 35B cuantizado a IQ4_XS.
- Es un experimento comunitario no afiliado a Qwen ni a Alibaba; no hay garantias de soporte ni de mantenimiento.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen4-35B-A3B y de los datos de entrenamiento (privados) antes de desplegarlo en produccion.
- El GGUF no cabe completo en 16 GB de VRAM; el rendimiento depende del ancho de banda de la RAM y del almacenamiento NVMe.
- La evaluacion ciega es limitada (4 jueces LLM, 9 escenarios) y no sustituye a una evaluacion humana ni a benchmarks estandar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/milemileman/MileOne-RP-Qwen4-35B-A3B
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio llama.cpp (conversion y cuantizacion): https://github.com/ggml-org/llama.cpp
- SillyTavern (front-end de rol recomendado): https://github.com/SillyTavern/SillyTavern
