# fritskarl/Inkling-2-Mini-Unbound-Fast-AntiOverthink-MLX-NVFP4

## Resumen

Inkling-2-Mini-Unbound-Fast-AntiOverthink-MLX-NVFP4 es una cuantizacion para Apple Silicon (formato MLX) del modelo Inkling-2-Mini en su variante Unbound v2.1, fusionada con el ajuste Fast de Lucebox y el LoRA Anti-Overthinking. El modelo original lo desarrolla Thinking Machines, y esta build concreta la publica el usuario fritskarl como conversión bit-exacta de los expertos enrutados a NVFP4 y MXFP8. Se trata de un modelo Mixture-of-Experts de aproximadamente 26.400 millones de parametros totales, con licencia Apache 2.0 y una ventana de contexto de 131.072 tokens.

El interes de esta ficha es doble. Por un lado, documenta una build de referencia para ejecutar un MoE de ~26B en un MacBook Pro con memoria unificada, alcanzando 53,7 tok/s en un M3 Max. Por otro, la propia model card marca el modelo como superseded: en pruebas agenticas con el agente pi se detectaron bucles de llamadas a herramientas (hasta 286 llamadas identicas consecutivas en una de dos ejecuciones) y una ejecucion que se detuvo a mitad de tarea. El autor recomienda migrar a las builds v3 + Fast + pi.

Por tanto, esta ficha describe un artefacto de reproducibilidad, no una recomendacion de produccion. La informacion disponible sobre arquitectura interna, dataset de entrenamiento y benchmarks estandar (MMLU, GSM8K) es escasa; los datos concretos que si se aportan son los de la evaluacion HumanEPi realizada por el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE), con capas de atencion y expertos enrutados; detalles internos no disponibles |
| Parametros totales | 26.388.646.400 (26,4 B) |
| Parametros activos | no disponible |
| Longitud de contexto | 131.072 tokens (max_context_window configurado en oMLX) |
| Tipos de cuantizacion | NVFP4 (capas 0-19, expertos enrutados), MXFP8 (capas 20-23, expertos enrutados), pesos densos en 8 bits; repo de 18,8 GB |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato MLX (libreria mlx); existen builds GGUF derivadas del mismo finetune |

## Arquitectura y entrenamiento

El modelo base es un Mixture-of-Experts de Thinking Machines (Inkling-2-Mini) con aproximadamente 26,4 B de parametros totales. Sobre esa base se aplicaron sucesivamente el ajuste Unbound (v2.1), que elimina la mayoria de rechazos, el ajuste Fast de Lucebox y un LoRA Anti-Overthinking. Esta build concreta no reentrena nada: es una cuantizacion. Los expertos enrutados de las capas 0 a 19 se almacenan en NVFP4 y los de las capas 20 a 23 en MXFP8, de forma bit-identica al release original segun el autor; los pesos densos se cuantizan a 8 bits directamente desde BF16 con coseno >= 0,99997.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo RLHF o DPO en el modelo base. Tampoco se detalla la innovacion arquitectonica interna del transformer. Lo que si documenta el autor es la infraestructura de inferencia: soporte de decodificacion especulativa mediante el drafter DFlash2 (repo incoai/Inkling-2-Mini-DFlash2) y el motor Splash de oMLX, que aporta aproximadamente un 50 % mas de velocidad que el motor propio de oMLX (41 tok/s frente a 53,7 tok/s). Tambien se menciona el drafter DSpark mediante el flag mtp_enabled.

## Capacidades

- Generacion de texto conversacional y razonamiento con niveles de esfuerzo configurables (off, minimal, low, medium, high, xhigh, max).
- Generacion de codigo, evaluada en un subconjunto de 40 problemas de HumanEval con ejecucion real de tests.
- Uso como agente de codificacion: la build esta probada con el agente pi, incluyendo llamadas a herramientas en bucle multi-paso.
- Soporte de tool calling / function calling a traves de la API compatible con OpenAI de oMLX.
- Entrada multimodal de texto e imagen (declarada en la configuracion del agente pi: input text e image).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Modo de razonamiento con etiquetas think y control de esfuerzo; el ajuste Anti-Overthinking busca reducir el exceso de razonamiento.
- Modelo sin censura (uncensored): la fusion Unbound elimina la mayoria de rechazos.

## Casos de uso

- Reproducibilidad de cuantizaciones: sirve como referencia bit-exacta para verificar que una conversion MLX NVFP4/MXFP8 de los expertos no degrada el modelo original, comparando con el release de Thinking Machines.
- Inferencia local en Apple Silicon: ejecutar un MoE de 26B en un MacBook Pro con memoria unificada a 53,7 tok/s mediante oMLX y Splash, util para prototipado sin GPU dedicada.
- Evaluacion de agentes de codificacion: usar el arnes HumanEPi (HumanEval de 40 problemas mas tarea pi con 3 bugs) para medir comportamiento agentico de distintas builds del mismo finetune.
- Pruebas de robustez frente a bucles de herramientas: dado que esta build documenta fallos de bucle, es util como caso negativo para validar sistemas de deteccion de llamadas repetidas en orquestadores.
- Investigacion sobre alineacion y rechazos: al ser una variante uncensored, permite estudiar el comportamiento del modelo sin filtros de seguridad, siempre con las salvaguardas de aplicacion adecuadas.
- Desarrollo de asistentes conversacionales con contexto largo: los 131.072 tokens permiten mantener conversaciones multi-turno extensas o procesar documentos largos en local.
- Despliegue en Macs de 16 GB: segun el autor, oMLX 0.8.4 puede mantener los expertos enrutados en SSD y Splash puede hacer streaming de expertos, lo que permitiria ejecutarlo con menos memoria a costa de velocidad (no probado).

## Benchmarks y rendimiento

Los unicos datos disponibles son los de la evaluacion HumanEPi del autor. HumanEval corresponde a un subconjunto fijo de 40 problemas ejecutados contra tests, greedy, esfuerzo high y maximo 8.192 tokens por problema. La tarea pi consiste en corregir un proyecto Python con 3 bugs y 4 tests fallidos, 3 ejecuciones; se cuenta como bucle la repeticion de llamadas identicas.

| Build | Motor | Tamano | KL vs precision completa | HumanEval (40) | Agente pi | Generacion |
|---|---|---:|---:|---:|---|---:|
| Precision completa, NVFP4 + BF16 (referencia) | Splash, Mac | 21 GiB | — | 37 | 3/3, 0 bucles | 48,0 tok/s |
| thiagovelsa IQ4_NL | Splash, Mac | 16,4 GiB | 0,0082 | 38 | 3/3, 0 bucles | 50,7 tok/s |
| IQ4_NL-16GB GGUF | Splash, Mac | 14,0 GiB | 0,0145 | 38 | 3/3, 0 bucles | 50,9 tok/s |
| IQ3_M GGUF | Splash, Mac | no disponible | no disponible | no disponible | no disponible | no disponible |
| Esta build (MLX NVFP4) | oMLX + Splash, M3 Max | 17 GB | no disponible | no disponible | no disponible en tabla; ver nota | 53,7 tok/s |

Nota: la model card advierte que en pruebas agenticas con pi esta build AntiOverthink quedo atrapada en un bucle de llamadas a herramientas en una de dos ejecuciones (286 llamadas identicas consecutivas) y en la otra se detuvo a mitad de tarea. No se publican resultados de MMLU, GSM8K ni otros benchmarks estandar.

## Requisitos de hardware

- VRAM/memoria estimada: el repo ocupa 18,8 GB; la build de referencia equivalente en precision completa ocupa 21 GiB. En Mac se ejecuta con memoria unificada.
- GPU probadas por el autor: MacBook Pro M3 Max (GPU de 40 nucleos, 128 GB, 400 GB/s) y RTX 5060 Ti de 16 GB en PCIe 3.0 x8 con llama.cpp b12776 (esta ultima para builds GGUF, no para la MLX).
- Cabe en GPU de consumo: si, en una RTX 5060 Ti de 16 GB para las builds GGUF; en Apple Silicon con memoria unificada suficiente. En Macs de 16 GB el autor indica que oMLX 0.8.4 y Splash pueden hacer streaming de expertos desde SSD (no probado).
- Opciones de despliegue: oMLX 0.8.4 con Splash como motor externo (recomendado), motor propio de oMLX, y llama.cpp o LM Studio para las builds GGUF equivalentes. No se menciona soporte de vLLM ni TGI.
- Latencia y throughput: 53,7 tok/s en M3 Max con oMLX + Splash y drafter DFlash2; aproximadamente 41 tok/s con el motor propio de oMLX y drafter DSpark. La build de referencia en precision completa rinde 48,0 tok/s y la IQ4_NL de thiagovelsa 50,7 tok/s en el mismo hardware.
- Ajustes recomendados: temperature 0,6, top_p 0,95, top_k 0, max_context_window 131072, mtp_enabled false, loopcd_enabled false. Evitar muestreo DRY.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables de terceros en la informacion proporcionada. La comparacion mas util es entre builds del mismo finetune, segun la tabla HumanEPi del autor:

| Build | Formato | Tamano | HumanEval (40) | Agente pi | Licencia |
|---|---|---:|---:|---|---|
| Esta build (MLX NVFP4/MXFP8) | MLX safetensors | 17 GB | no disponible | bucles en 1 de 2 ejecuciones | Apache 2.0 |
| thiagovelsa IQ4_NL | GGUF | 16,4 GiB | 38 | 3/3, 0 bucles | Apache 2.0 |
| IQ4_NL-16GB GGUF | GGUF | 14,0 GiB | 38 | 3/3, 0 bucles | Apache 2.0 |
| Precision completa NVFP4 + BF16 | referencia | 21 GiB | 37 | 3/3, 0 bucles | Apache 2.0 |
| Unbound v3 + Fast + pi (recomendada) | varias | no disponible | no disponible | 8 ejecuciones, 0 bucles, 3,9 min de media, 38 llamadas | Apache 2.0 |

## Limitaciones y advertencias

- Modelo marcado como superseded por el propio autor: se recomienda usar las builds v3 + Fast + pi en su lugar.
- Fallo agentico documentado: en una de dos ejecuciones con el agente pi entro en un bucle de 286 llamadas identicas consecutivas; en la otra se detuvo a mitad de tarea. Usuarios reportaron instrucciones tomadas de forma excesivamente literal y llamadas repetidas.
- Modelo uncensored: la fusion Unbound elimina la mayoria de rechazos; el usuario es responsable del uso y del filtrado en su aplicacion.
- Pruebas limitadas: un M3 Max, una RTX 5060 Ti, un subconjunto de 40 problemas de HumanEval y una tarea agentica pequena.
- Riesgo de alucinacion: no cuantificado en la informacion disponible.
- Sesgos conocidos: no disponibles.
- Idiomas soportados: no disponibles; no se puede garantizar calidad fuera de los idiomas del modelo base.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base de Thinking Machines y de los finetunes intermedios.
- El rendimiento depende fuertemente del motor: Splash aporta aproximadamente un 50 % mas de velocidad que el motor propio de oMLX.
- En Macs de 16 GB el streaming de expertos desde SSD no esta probado y reducira el throughput.

## Enlaces

- Repo Hugging Face: https://huggingface.co/fritskarl/Inkling-2-Mini-Unbound-Fast-AntiOverthink-MLX-NVFP4
- Modelo base original: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Finetune de thiagovelsa (GGUF): https://huggingface.co/thiagovelsa/Inkling-2-Mini-Unbound-Fast-AntiOverthink-GGUF
- Build IQ4_NL-16GB GGUF del mismo autor: https://huggingface.co/fritskarl/Inkling-2-Mini-Unbound-Fast-AntiOverthink-IQ4_NL-16GB-GGUF
- Build IQ3_M GGUF del mismo autor: https://huggingface.co/fritskarl/Inkling-2-Mini-Unbound-Fast-AntiOverthink-IQ3_M-GGUF
- Build recomendada Apple Silicon con vision: https://huggingface.co/fritskarl/Inkling-2-Mini-Unbound-v3-Fast-pi-final-oQ4e
- Build recomendada 16 GB GPU 128K: https://huggingface.co/fritskarl/Inkling-2-Mini-Unbound-v3-Fast-pi-final-16GB-128K-GGUF
- Build recomendada llama.cpp / LM Studio: https://huggingface.co/fritskarl/Inkling-2-Mini-Unbound-v3-Fast-pi-final-IQ3_M-GGUF
- Drafter DFlash2: https://huggingface.co/incoai/Inkling-2-Mini-DFlash2
- Modelo LuceLoop-26B-Fast-GGUF: https://huggingface.co/Lucebox/LuceLoop-26B-Fast-GGUF
- Modelo Inkling-2-Mini-Unbound-GGUF: https://huggingface.co/nokeepai/Inkling-2-Mini-Unbound-GGUF
