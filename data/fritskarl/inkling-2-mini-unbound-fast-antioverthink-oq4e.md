# fritskarl/Inkling-2-Mini-Unbound-Fast-AntiOverthink-oQ4e

## Resumen

Inkling-2-Mini-Unbound-Fast-AntiOverthink-oQ4e es una cuantización de 4 bits en formato MLX (oQ4e) de la variante AntiOverthink del finetune Inkling-2-Mini-Unbound-Fast, publicada por el usuario fritskarl. El modelo original es un MoE de Inkling-2-Mini (desarrollado por thinkingmachines) al que se le han aplicado los merges Lucebox Fast, Unbound v2.1 y Anti-Overthinking, orientados a reducir el tiempo de razonamiento y eliminar la mayoría de rechazos. La cuantización está pensada para Apple Silicon mediante oMLX y el motor externo Splash, con decodificación especulativa DFlash2.

La relevancia de esta publicación es doble: por un lado, ofrece una build de 16 GB que alcanza 62,5 tok/s en un MacBook Pro M3 Max; por otro, la propia model card advierte de que esta build ha quedado superada por las variantes Unbound v3 + Fast + pi, porque en pruebas con el agente de programación pi se quedó atascada en un bucle de 286 llamadas idénticas a herramientas en una de dos ejecuciones. Se mantiene el repositorio por reproducibilidad, no como versión recomendada.

Conviene señalar que el modelo es uncensored (los merges Unbound eliminan la mayoría de rechazos) y que la validación es limitada: un M3 Max, una RTX 5060 Ti, un subconjunto de 40 problemas de HumanEval y una tarea de agente pequeña.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mezcla de expertos); tag `inkling2_loop`, base Inkling-2-Mini |
| Parametros totales | no disponible (el recuento de parametros del repo no esta verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | 131.072 tokens (configuracion recomendada en oMLX; contexto de 128K en la build GGUF equivalente) |
| Tipos de cuantizacion | oQ4e (4 bits con imatrix oQe); expertos enrutados de capas 0-19 en NVFP4 original sin re-redondeo; tensores sensibles a mayor precision |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX) |
| Tamano del repo | 16,9 GB |
| Libreria | mlx |
| Modelo base | thinkingmachines/Inkling-2-Mini (via nokeepai/Inkling-2-Mini-Unbound-GGUF, thiagovelsa/Inkling-2-Mini-Unbound-Fast-AntiOverthink-GGUF, Lucebox/LuceLoop-26B-Fast-GGUF) |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer de tipo mezcla de expertos (MoE) perteneciente a la familia Inkling-2-Mini de thinkingmachines. Sobre esa base se han aplicado varios merges y finetunes encadenados: Lucebox Fast (orientado a velocidad), Unbound v2.1 (eliminación de rechazos) y Anti-Overthinking (reducción del razonamiento extendido). El tag `inkling2_loop` sugiere una variante de bucle de razonamiento sobre la arquitectura original, aunque la model card no detalla su mecanismo interno.

La cuantización oQ4e de fritskarl emplea una imatrix oQe calibrada para 4 bits y conserva los expertos enrutados de las capas 0 a 19 en su precisión NVFP4 original, sin re-redondear, como passthrough. El resto de tensores se cuantiza a 4 bits, manteniendo a mayor precisión los tensores sensibles. No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en las etapas de finetune.

Como innovación destacable, la build está optimizada para decodificación especulativa con el drafter DFlash2 (incoai/Inkling-2-Mini-DFlash2), que oMLX pasa a Splash como motor externo, logrando un rendimiento aproximadamente un 50 % superior al del motor propio de oMLX (41 tok/s frente a 62,5 tok/s).

## Capacidades

- Generación de texto y conversación multi-turno con ventana de contexto de hasta 131.072 tokens.
- Razonamiento con niveles de esfuerzo configurables (off, minimal, low, medium, high, xhigh, max); `high` es el valor seguro por defecto.
- Codigo: supera el subconjunto de 40 problemas de HumanEval con 37-38 aciertos en las builds comparadas.
- Soporte de tool calling y function calling, con integración probada en el agente de programación pi.
- Capacidad de agente y razonamiento multi-paso, aunque con el caveat documentado de bucles de llamadas repetidas en esta build concreta.
- Entrada multimodal de texto e imagen (la configuración de pi declara `input: ["text", "image"]`; la build de reemplazo v3 añade visión).
- Modo uncensored: los merges Unbound eliminan la mayoría de rechazos.
- Capacidades multilingües: no disponible.

## Casos de uso

- Asistencia de programación en local sobre Apple Silicon: el modelo se integra con oMLX y Splash como endpoint compatible con la API de OpenAI (`http://127.0.0.1:8000/v1`), de modo que herramientas como pi pueden apuntar a él sin cambios de código. A 62,5 tok/s en un M3 Max es viable para ciclos de edición y test en editor.
- Agente de corrección de bugs en proyectos pequeños: la tarea de referencia de la model card (arreglar 3 bugs y 4 tests fallidos en un proyecto Python) se resolvió en 3 de 3 ejecuciones con 0 bucles en las builds IQ4_NL, aunque esta build AntiOverthink falló en una de dos ejecuciones con un bucle de 286 llamadas, por lo que no es adecuada para agentes autónomos sin supervisión.
- Prototipado de chatbots sin filtros de contenido: para equipos que necesitan un modelo base sin rechazos y añaden su propia capa de moderación en la aplicación, el modelo evita las negativas automáticas del modelo original.
- Inferencia con contexto largo en portátil: con 131.072 tokens de ventana y 16 GB de pesos, permite analizar repositorios o documentos extensos sin salir de un Mac con memoria unificada.
- Evaluación comparativa de cuantizaciones: el repositorio incluye una tabla HumanEPi con KL frente a precisión completa, HumanEval y rendimiento del agente, útil como referencia metodológica para comparar builds de 4 bits.
- Despliegue en GPU consumer de 16 GB: la build GGUF equivalente (IQ4_NL-16GB) se ejecutó completa en una RTX 5060 Ti de 16 GB con llama.cpp, lo que sirve de referencia de memoria para esta cuantización.
- Generación de código con ejecución verificada: el subconjunto de HumanEval ejecutado contra tests (greedy, esfuerzo `high`, máximo 8.192 tokens por problema) da una señal rápida de calidad de código.

## Benchmarks y rendimiento

Datos de la tabla HumanEPi incluida en la model card (HumanEval = subconjunto fijo de 40 problemas ejecutados contra tests; pi agent = 3 ejecuciones de corrección de 3 bugs en un proyecto Python; generación medida en MacBook Pro M3 Max con Splash 1.7.3 / oMLX 0.8.4 y drafter DFlash2):

| Build | Motor | Tamano | KL vs precision completa | HumanEval (40) | pi agent | Generacion |
|---|---|---:|---:|---:|---|---:|
| Precisión completa, NVFP4 + BF16 (referencia) | Splash, Mac | 21 GiB | — | 37 | 3/3, 0 bucles | 48,0 tok/s |
| thiagovelsa IQ4_NL | Splash, Mac | 16,4 GiB | 0,0082 | 38 | 3/3, 0 bucles | 50,7 tok/s |
| IQ4_NL-16GB GGUF | Splash, Mac | 14,0 GiB | 0,0145 | 38 | 3/3, 0 bucles | 50,9 tok/s |

Los datos de la fila IQ3_M GGUF y de la propia build oQ4e no aparecen completos en la información proporcionada. Para la build oQ4e se indica un rendimiento de 62,5 tok/s en M3 Max con Splash y DFlash2, y de unos 41 tok/s con el motor propio de oMLX y el drafter DSpark. No se han publicado resultados de benchmarks estándar (MMLU, GSM8K, HumanEval completo) en la información disponible.

## Requisitos de hardware

- VRAM/memoria: aproximadamente 16 GB de pesos para la cuantización oQ4e (tamaño del repo 16,9 GB); la build GGUF IQ4_NL-16GB equivalente ocupa 14,0 GiB y cabe completa en una GPU de 16 GB.
- GPU recomendadas: Apple Silicon con memoria unificada (medido en MacBook Pro M3 Max de 128 GB, 400 GB/s); NVIDIA RTX 5060 Ti de 16 GB (probado con llama.cpp b12776, modelo completo en GPU); no se han probado A100 ni H100.
- Memoria reducida: oMLX 0.8.4 puede mantener los expertos enrutados en SSD y Splash puede hacer streaming de los expertos que no caben, lo que permitiría ejecutarlo en Macs de 16 GB a menor velocidad (no probado).
- Despliegue: oMLX con motor externo Splash (recomendado), motor propio de oMLX con DSpark, llama.cpp y LM Studio para las builds GGUF equivalentes; no se menciona soporte de vLLM ni TGI.
- Latencia y throughput: 62,5 tok/s en M3 Max con Splash + DFlash2; ~41 tok/s con el motor propio de oMLX; 50,9 tok/s para la build IQ4_NL-16GB GGUF en el mismo hardware.
- Configuración recomendada: `temperature 0.6`, `top_p 0.95`, `top_k 0`, `max_context_window 131072`, `mtp_enabled false`, `loopcd_enabled false`; evitar muestreo DRY.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini-Unbound-Fast-AntiOverthink-oQ4e (esta build) | no disponible (MoE, 16,9 GB en 4 bits) | 131.072 | 62,5 tok/s en M3 Max; bucle en 1 de 2 ejecuciones pi | Apache 2.0 | MLX, HF |
| Inkling-2-Mini-Unbound-v3-Fast-pi-final-oQ4e | no disponible | 131.072 | 8 ejecuciones pi sin bucles, 3,9 min de media con 38 llamadas | Apache 2.0 | MLX, HF |
| Inkling-2-Mini-Unbound-v3-Fast-pi-final-16GB-128K-GGUF | no disponible | 128K | no disponible | Apache 2.0 | GGUF, HF |
| Precisión completa NVFP4 + BF16 (referencia) | no disponible | no disponible | 48,0 tok/s; HumanEval 37; pi 3/3 | Apache 2.0 | Splash, Mac |

Las builds v3 + Fast + pi son los reemplazos recomendados por el propio autor de la cuantización, con mejor comportamiento en agentes y soporte de visión.

## Limitaciones y advertencias

- Build superada: la model card recomienda usar las variantes Unbound v3 + Fast + pi; esta build se conserva solo por reproducibilidad.
- Bucles de herramientas: en una prueba con el agente pi se registraron 286 llamadas idénticas consecutivas antes de detenerla; en la otra ejecución se detuvo a mitad de tarea. Los usuarios también informaron de interpretación excesiva al pie de la letra y repetición de llamadas.
- Modelo uncensored: los merges Unbound eliminan la mayoría de rechazos; la responsabilidad de uso y del filtrado en la aplicación recae en el usuario.
- Validación limitada: un M3 Max, una RTX 5060 Ti, un subconjunto de 40 problemas de HumanEval y una tarea de agente pequeña.
- Riesgo de alucinación y sesgos: no disponible en la información proporcionada.
- Idiomas: no disponible.
- Licencia Apache 2.0: permite uso comercial, pero los merges y finetunes intermedios pueden arrastrar condiciones adicionales no detalladas en la model card.
- El modelo base es una variante Anti-Overthinking; el esfuerzo `low` solo se probó en una sesión pi corta (3/3 corregidos, sin bucles), sin pruebas en sesiones largas.
- El recuento de parámetros del repositorio no está verificado; no debe inferirse el tamaño real de pesos ni la VRAM a partir de él.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/fritskarl/Inkling-2-Mini-Unbound-Fast-AntiOverthink-oQ4e
- Modelo base original: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Finetune de referencia (thiagovelsa): https://huggingface.co/thiagovelsa/Inkling-2-Mini-Unbound-Fast-AntiOverthink-GGUF
- Merge Lucebox Fast: https://huggingface.co/Lucebox/LuceLoop-26B-Fast-GGUF
- Finetune Unbound: https://huggingface.co/nokeepai/Inkling-2-Mini-Unbound-GGUF
- Drafter DFlash2: https://huggingface.co/incoai/Inkling-2-Mini-DFlash2
- Reemplazo recomendado (Apple Silicon, con visión): https://huggingface.co/fritskarl/Inkling-2-Mini-Unbound-v3-Fast-pi-final-oQ4e
- Reemplazo recomendado (GPU 16 GB, 128K): https://huggingface.co/fritskarl/Inkling-2-Mini-Unbound-v3-Fast-pi-final-16GB-128K-GGUF
- Reemplazo recomendado (llama.cpp / LM Studio): https://huggingface.co/fritskarl/Inkling-2-Mini-Unbound-v3-Fast-pi-final-IQ3_M-GGUF
- Build GGUF IQ4_NL-16GB del mismo finetune: https://huggingface.co/fritskarl/Inkling-2-Mini-Unbound-Fast-AntiOverthink-IQ4_NL-16GB-GGUF
