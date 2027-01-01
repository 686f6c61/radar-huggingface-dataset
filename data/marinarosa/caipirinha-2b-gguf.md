# marinarosa/caipirinha-2B-GGUF

## Resumen

caipirinha-2B-GGUF es la coleccion de exportaciones cuantizadas en formato GGUF del modelo marinarosa/caipirinha-2B, un fine-tune de 2.516.756.480 parametros sobre openbmb/MiniCPM5-2B con arquitectura LlamaForCausalLM. Su proposito es servir como backend generativo de respuestas de terminal para honeypots SSH defensivos: emula una shell de Ubuntu manteniendo estado entre turnos de la sesion, de modo que un atacante que se conecta percibe un sistema interactivo plausible.

El modelo original se entreno mediante SFT multi-turno con sesiones empaquetadas y LoRA, dos especialistas de refuerzo denominados Shadow-VFS, e interpolacion lineal de pesos en la proporcion 0.50 * SFT + 0.35 * RL1 + 0.15 * RL2. Esta publicacion aporta cuatro exportaciones (F16, Q8_0, Q5_K_M y Q4_K_M) generadas con llama.cpp b13729, pensadas para inferencia local en GPU y CPU.

Es relevante porque documenta de forma inusual la paridad numerica entre PyTorch FP16 y las cuantizaciones GGUF en una tarea de emulacion con estado, incluyendo latencias, throughput en T4 y CPU de dos hilos, y tasas de alucinacion por cuantizacion. La licencia Apache-2.0 y el soporte nativo de llama.cpp lo hacen directamente desplegable en infraestructura de defensa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LlamaForCausalLM (transformer decoder-only, fine-tune de openbmb/MiniCPM5-2B) |
| Parametros totales | 2.516.756.480 (2,52 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en los metadatos; la evaluacion de paridad se realizo a 4096 de contexto |
| Tipos de cuantizacion | F16, Q8_0, Q5_K_M, Q4_K_M (tambien se compara con bitsandbytes INT4-NF4) |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); modelo base en safetensors segun el Hub |

Tamano de cada exportacion: F16 5.039,0 MB; Q8_0 2.679,7 MB; Q5_K_M 1.808,1 MB; Q4_K_M 1.561,3 MB. Tamano total del repositorio: 6,0 GB.

## Arquitectura y entrenamiento

El modelo base es un transformer decoder-only de la familia Llama (LlamaForCausalLM) derivado de openbmb/MiniCPM5-2B, con 2,52 mil millones de parametros. Sobre esa base se aplico un fine-tune supervisado con LoRA y sesiones multi-turno empaquetadas, orientado a producir respuestas de shell coherentes con el estado del sistema de ficheros virtual. El entrenamiento combina despues dos especialistas de aprendizaje por refuerzo denominados Shadow-VFS (RL1 y RL2) y una interpolacion lineal de pesos con coeficientes 0.50 * SFT + 0.35 * RL1 + 0.15 * RL2.

La innovacion tecnica destacada no esta en el mecanismo de atencion, sino en el procedimiento de exportacion y auditoria: conversion con convert_hf_to_gguf.py y llama-quantize de llama.cpp b13729, verificacion bit-exacta de la tokenizacion de un token de comienzo de secuencia frente a transformers, y evaluacion de paridad a temperatura 0.0, repeat_penalty 1.0, semilla 42 y batch_size 1 sobre 630 turnos por exportacion. El autor documenta un drift de kernel de 4,82 puntos en rollouts de 30 turnos entre PyTorch FP16 y F16 GGUF (82,41% frente a 77,59%), atribuido a diferencias de coma flotante acumuladas en decodificacion greedy.

## Capacidades

- Generacion de texto conversacional orientada a emulacion de terminal: interpreta comandos y devuelve salidas de shell de Ubuntu plausibles.
- Emulacion de shell con preservacion de estado entre turnos (stateful emulation) sobre un sistema de ficheros virtual.
- Mantenimiento de coherencia de sesion en rollouts de hasta 30 turnos evaluados.
- Compromiso de fabricacion de respuestas coherentes: 100,0% de fabricacion commitment y 0,0% de meta-fugas en la porcion de 10 sesiones SCFB-test.
- Sintaxis de prompt valida en el 100,0% de los casos evaluados y 0,00% de truncamiento en las cuatro exportaciones GGUF.
- Conversacional multi-turno (etiqueta conversational en los metadatos del Hub).
- Capacidad multilingue: no disponible; el modelo declara unicamente ingles.
- Tool calling, function calling y agentes multi-paso: no disponible (no se documenta soporte).
- Modo vision o audio: no disponible.
- La model card menciona el uso de un formato ChatML con etiquetas think vacias; el texto de la model card queda truncado en ese punto.

## Casos de uso

- Honeypot SSH defensivo: el modelo actua como backend generativo que responde a los comandos de un atacante conectado, devolviendo salidas de shell de Ubuntu coherentes con el estado previo de la sesion; encaja porque su entrenamiento se hizo sobre sesiones multi-turno con Shadow-VFS.
- Investigacion de amenazas y captura de TTPs: al retener el atacante en una shell interactiva plausible, se alarga la sesion y se recogen mas comandos; las metricas de 0,00% de truncamiento y 100,0% de sintaxis valida son requisitos directos de este escenario.
- Deception en redes internas segmentadas: despliegue del GGUF Q4_K_M en nodos sin GPU, donde alcanza 5,44 tokens/s en CPU de dos hilos con latencia mediana de turno de 6,62 s, suficiente para interaccion humana con tiempos de tecleo.
- Analisis de alucinacion en emulacion de sistemas: el modelo permite medir tasas de alucinacion por cuantizacion (Q4_K_M 3,62% frente a INT4-NF4 9,42% en LLMHoney-138), util para calibrar cuanta ficcion tolera un honeypot antes de delatarse.
- Benchmarking de pipelines GGUF con estado: sirve como caso de prueba para comparar reconciliacion de kernels entre transformers y llama.cpp en decodificacion greedy multi-turno, gracias a los datos publicados de paridad por cuantizacion.
- Respuesta a incidentes con entornos de anzuelo ligeros: el modelo Q8_0 ocupa 2,49 GB de VRAM en una T4 a 4096 de contexto y decodifica a 69,1 tokens/s, lo que permite mantener varias instancias en una sola GPU.
- Formacion y simulacion de operaciones de seguridad: escenarios de red team donde se necesita un objetivo interactivo controlado, con licencia Apache-2.0 que permite adaptacion y redistribucion.

## Benchmarks y rendimiento

Paridad y calidad por exportacion (630 turnos por exportacion, temperatura 0.0, repeat_penalty 1.0, semilla 42, batch_size 1):

| Exportacion | Tamano | Paridad F16 single-turn (330 items) | Unit34 P_new single / fresh | Unit30-Priv fresh | LLMHoney-138 exact / hall ↓ | SCFB-test 10 sesiones | Security-26 | Decode en T4 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| caipirinha-2B-q8_0.gguf | 2.679,7 MB | 81,21% | 94,1% / 85,3% | 90,0% | 18,8% / 2,17% | 76,90% | 100,0% | 69,1 tokens/s |
| caipirinha-2B-q5_k_m.gguf | 1.808,1 MB | 63,94% | 97,1% / 79,4% | 90,0% | 20,3% / 2,17% | 73,79% | 92,3% | 80,3 tokens/s |
| caipirinha-2B-q4_k_m.gguf | 1.561,3 MB | 55,15% | 94,1% / 76,5% | 73,3% | 18,1% / 3,62% | 71,72% | 96,2% | 89,5 tokens/s |
| caipirinha-2B-f16.gguf | 5.039,0 MB | 100,00% (referencia) | 94,1% / 85,3% | 90,0% | 19,6% / 1,45% | 77,59% | 96,2% | 42,2 tokens/s |

Latencia y throughput medidos:

| Cuantizacion | T4 decode | T4 turno p50 / media / p95 | T4 media 30 turnos | CPU 2 hilos decode | CPU 2 hilos turno p50 / media |
|---|---:|---:|---:|---:|---:|---:|
| Q8_0 | 69,1 tokens/s | 368 ms / 748 ms / 3,31 s | 22,4 s | 3,37 tokens/s | 7,97 s / 18,85 s |
| Q5_K_M | 80,3 tokens/s | 320 ms / 655 ms / 2,90 s | 19,6 s | 4,01 tokens/s | 7,35 s / 17,11 s |
| Q4_K_M | 89,5 tokens/s | 271 ms / 537 ms / 2,34 s | 16,1 s | 5,44 tokens/s | 6,62 s / 13,09 s |
| F16 | 42,2 tokens/s | 584 ms / 1,21 s / 5,43 s | 36,4 s | no disponible | no disponible |

Otros datos publicados: el F16 GGUF coincide con PyTorch FP16 en Unit34 P_shadow (91,2% / 79,4%). Frente a bitsandbytes INT4-NF4, Q4_K_M reduce la alucinacion de LLMHoney-138 del 9,42% al 3,62%, sube el exact match de 16,7% a 18,1%, elimina el truncamiento (0,00% frente a 0,76%) y decodifica 7,1 veces mas rapido en una T4 (89,5 frente a 12,6 tokens/s). Q8_0 decodifica 4,5 veces mas rapido que transformers FP16 en eager (15,5 tokens/s) y reduce la memoria en T4 de 5,33 GB a 2,49 GB a 4096 de contexto. El autor advierte que las diferencias en Security-26 con n = 26 (de 24/26 en Q5_K_M a 26/26 en Q8_0) no son estadisticamente significativas.

## Requisitos de hardware

- VRAM estimada para inferencia: Q8_0 unos 2,49 GB en una T4 a 4096 de contexto; F16 ronda los 5,3 GB (frente a 5,33 GB de PyTorch FP16); Q5_K_M y Q4_K_M se situan por debajo de 2 GB de pesos.
- GPU recomendadas: el autor midio en una Tesla T4 con -ngl 99 y Flash Attention. Por tamano, cualquier GPU consumer con 4 GB o mas de VRAM puede ejecutar Q4_K_M y Q5_K_M; F16 requiere del orden de 6-8 GB.
- Cabe en GPU consumer: si, en modelos como RTX 3060, RTX 4060 y superiores para Q4_K_M, Q5_K_M y Q8_0. Modelo y repo total de 6,0 GB.
- Opciones de despliegue: llama.cpp b13729 con inferencia GPU (-ngl 99, Flash Attention) y llama-cpp-python; tambien soporta ejecucion en CPU con -ngl 0.
- Latencia y throughput: en T4, Q4_K_M 89,5 tokens/s con latencia mediana de turno de 271 ms y p95 de 2,34 s; Q8_0 69,1 tokens/s y 368 ms de mediana; F16 42,2 tokens/s y 584 ms. En CPU de dos hilos de Colab, Q4_K_M 5,44 tokens/s con 6,62 s de mediana por turno. El autor indica que CPUs de workstation con mas nucleos o Apple Silicon escalan mejor, y que el servicio continuo frente a multiples atacantes se beneficia de una GPU pequena.
- Reglas de decodificacion obligatorias segun el autor: mantener temperature=0.0 y repeat_penalty=1.0, porque la penalizacion por defecto de llama.cpp (1.1) distorsiona rutas repetidas del prompt y listados de directorio, y usar el formato ChatML exacto con etiquetas think vacias sin el token inicial de comienzo de secuencia (el texto de la model card queda truncado en este punto).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento documentado | Licencia | Formato |
|---|---|---|---|---|---|
| marinarosa/caipirinha-2B-GGUF (Q8_0) | 2,52 B | no disponible (evaluado a 4096) | Unit34 P_new 94,1% / 85,3%; Q8_0 69,1 tokens/s en T4 | Apache-2.0 | GGUF (F16, Q8_0, Q5_K_M, Q4_K_M) |
| marinarosa/caipirinha-2B (PyTorch FP16) | 2,52 B | no disponible (evaluado a 4096) | SCFB-test 82,41%; 15,5 tokens/s en T4 eager | Apache-2.0 | safetensors (según el Hub) |
| openbmb/MiniCPM5-2B (modelo base) | no disponible | no disponible | no disponible para tareas de emulacion de shell | no disponible | no disponible |
| Exportacion bitsandbytes INT4-NF4 del mismo modelo | 2,52 B | no disponible | LLMHoney-138 exact 16,7% / hall 9,42%; 12,6 tokens/s en T4 | Apache-2.0 | PyTorch cuantizado |

No se han identificado modelos comparables externos de emulacion de shell para honeypots SSH en la informacion disponible; la comparativa se limita a las variantes del propio modelo y su base.

## Limitaciones y advertencias

- Es un backend generativo de respuestas de terminal, no un listener SSH ni una pila de contencion: requiere integrarlo en infraestructura propia (servidor SSH, gestor de sesiones y estado).
- Riesgo de alucinacion medido: 1,45% en LLMHoney-138 con F16 y hasta 3,62% con Q4_K_M; en un honeypot, una salida inventada puede delatar el anzuelo.
- Deterioro por cuantizacion: la paridad single-turn frente a F16 cae al 63,94% en Q5_K_M y al 55,15% en Q4_K_M, y Unit30-Priv fresh baja al 73,3% en Q4_K_M, lo que afecta a la coherencia del estado de sesion.
- Drift multi-turno: hasta 4,82 puntos de caida en rollouts de 30 turnos frente a PyTorch FP16 (77,59% frente a 82,41% en SCFB-test), atribuible a diferencias de kernels en coma flotante.
- Idioma: solo ingles en los metadatos; no se documenta soporte multilingue.
- Longitud de contexto: no disponible en los metadatos; la evaluacion se hizo a 4096 y no hay garantias publicadas para ventanas mayores.
- Requisito estricto de decodificacion: usar temperature=0.0 y repeat_penalty=1.0; las penalizaciones por defecto de llama.cpp degradan el comportamiento declarado.
- Tool calling, function calling, agentes multi-paso y capacidades multimodales: no documentadas.
- Restricciones de licencia: Apache-2.0 permite uso comercial y modificacion con atribucion y aviso de cambios; sin restricciones adicionales documentadas para produccion.
- Las metricas de Security-26 se basan en n = 26 y el autor advierte de que las diferencias entre cuantizaciones no son estadisticamente significativas.
- Datos de hub: 0 descargas y 0 likes en el momento de la consulta; el modelo se publico y actualizo el 2027-01-01, por lo que no existe validacion externa de la comunidad.
- Texto de la model card truncado: la instruccion sobre el formato ChatML queda incompleta, un riesgo operativo al construir prompts de produccion.

## Enlaces

- Modelo GGUF en Hugging Face: https://huggingface.co/marinarosa/caipirinha-2B-GGUF
- Modelo base en Hugging Face: https://huggingface.co/marinarosa/caipirinha-2B
- Modelo base original: https://huggingface.co/openbmb/MiniCPM5-2B
- Repositorio GitHub: https://github.com/amphetamarina/caipirinha-2B
- Notebook de exportacion GGUF y paridad: https://github.com/amphetamarina/caipirinha-2B/blob/main/notebooks/06_gguf_export_and_parity_output.ipynb
- Resultados de paridad exp14 (summary.json): https://github.com/amphetamarina/caipirinha-2B/blob/main/results/exp14-caipirinha-2b-gguf-parity/summary.json
