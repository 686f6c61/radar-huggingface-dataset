# kingjones777/Qwen3.5-4B-Flexible-Chat-Template-SuperRoc-GGUF

## Resumen

Qwen3.5-4B-Flexible-Chat-Template-SuperRoc-GGUF es una coleccion de cuantizaciones GGUF del modelo distil-labs/Qwen3.5-4B-flexible-chat-template, publicadas por el usuario kingjones777. El modelo base es un Qwen3.5-4B al que distil-labs aplico un unico cambio en la plantilla de chat: un mensaje de sistema que no aparece en primera posicion se renderiza donde esta, en lugar de provocar un error. Los pesos, el tokenizador y el resto de la plantilla son identicos a los de Qwen/Qwen3.5-4B.

El repositorio incluye tres ficheros principales (LEAN, FAST y COHERENT) orientados a la placa Strix Halo de AMD (Ryzen AI Max+ 395, gfx1151) y al motor Super Roc 0.28.2 o superior. Las cuantizaciones utilisan el formato ROCmFP4/ROCmFP5, disenado para GPUs AMD (4,25 bits por peso con una escala por cada 32 pesos), y se acompainan de un drafter DFlash2 de oneiron-dev para decodificacion especulativa. La relevancia actual radica en que ofrece inferencia local de un modelo de 4B con ventanas de hasta 131.072 tokens y velocidades de miles de tokens por segundo en hardware integrado AMD, algo poco habitual fuera de GPUs dedicadas.

El repo ocupa 10,5 GB e incluye tambien ficheros mas antiguos basados en Q4_0/imatrix recuantizados a ROCmFP4.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de Qwen3.5-4B; detalles internos no disponibles) |
| Parametros totales | 4.205.751.296 (segun metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | hasta 131.072 tokens (configurada via `--context`) |
| Tipos de cuantizacion | ROCmFP4 (4,25 bits/peso), ROCmFP5, Q6_K, Q8_0, FP32 para normas y escalas; fichero antiguo Q4_0 + imatrix + ROCmFP4 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (con fichero `.recipe.json` por variante) |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna ni sobre el proceso de entrenamiento del modelo base en la documentacion proporcionada. Los metadatos indican que desciende de Qwen3.5-4B, del que hereda pesos, tokenizador y plantilla de chat, con la unica modificacion de plantilla realizada por distil-labs (soporte de mensajes de sistema en cualquier posicion de la conversacion).

Las cuantizaciones emplean el formato ROCmFP4, definido como 4,25 bits por peso con una unica escala para 32 pesos, optimizado para GPUs AMD. Segun la model card, el reparto de precision del fichero antiguo es: capas feed-forward, atencion, capas recurrentes y cabeza de borrador integrada en ROCmFP4 (1,95 GB); embeddings de entrada en Q6_K (0,52 GB); cabeza de borrador y capas recurrentes en Q8_0 (18 MB); normas y escalas en FP32 (4 MB). Se menciona la existencia de capas recurrentes y de una cabeza de borrador integrada, pero no se detalla la arquitectura hibrida concreta. El repositorio tambien recomienda el drafter oneiron-dev/Qwen3.5-4B-DFlash2-GGUF (Q4_K_M) para acelerar la generacion mediante decodificacion especulativa.

## Capacidades

- Generacion de texto conversacional (pipeline text-generation, tag conversational).
- Conversaciones multi-turno con contexto configurable hasta 131.072 tokens.
- Plantilla de chat flexible: admite mensajes de sistema en cualquier posicion sin lanzar error.
- Tool calling: la model card reporta 96 de 96 llamadas a herramientas correctas con los tres ficheros.
- Razonamiento con "thinking" desactivable (en las mediciones se usa thinking off).
- Generacion de codigo (se evaluo con tareas de programacion y texto de codigo).
- Decodificacion especulativa mediante drafter DFlash2 externo.
- Capacidades multilingues: no disponible en la informacion.

## Casos de uso

- Asistente local en placa Strix Halo (Ryzen AI Max+ 395): con 2,4-2,9 GB por fichero y hasta 131.072 tokens de contexto, es viable mantener sesiones largas en memoria compartida del chip sin GPU dedicada, a velocidades medidas de 2.629-4.130 tok/s de prompt processing y 70-118 tok/s de generacion.
- Agentes con tool calling: la plantilla permite insertar mensajes de sistema en mitad de la conversacion, lo que encaja con frameworks de agentes que inyectan instrucciones nuevas durante un bucle multi-paso; la card reporta 96/96 llamadas correctas.
- Generacion de codigo asistida en local: los benchmarks propios sobre prompts de codigo de 4K y 32K tokens muestran mayor velocidad en codigo que en prosa (por ejemplo, 112,8 tok/s en LEAN a 4K), adecuado para autocompletado y refactorizacion en entornos sin conexion.
- Servidor compatible con API: el despliegue con `superroc serve` expone el modelo en 127.0.0.1:8080 con parametro `--context`, integrable en clientes que hablen con endpoints compatibles (tag endpoints_compatible).
- Evaluacion comparativa de cuantizaciones: el repositorio documenta metricas de "same next word" (92,3 % LEAN, 94,2 % FAST, 95,5 % COHERENT) frente al modelo en precision completa, permitiendo elegir el fichero segun el compromiso velocidad/fidelidad.
- Investigacion sobre cuantizacion ROCmFP4 en GPUs AMD integradas: el fichero antiguo reporta perplejidad 9,50 frente a 9,46 de un Q4_K_M estandar sobre un documento tecnico en ingles de 11K tokens, util como referencia reproducible.

## Benchmarks y rendimiento

Rendimiento medido en Ryzen AI Max+ 395 (gfx1151), 128 GB, perfil "performance", unos 140 W bajo carga, Super Roc 0.28.1-rc3 (kernels equivalentes a 0.28.2), thinking off, temperatura 0, una peticion a la vez, cache vacia, 128 tokens generados:

| Fichero | Tamano | Prompt processing, hasta | Generacion, hasta | Same next word vs precision completa |
|---|---:|---:|---:|---:|
| LEAN (ROCmFP4-w3) | 2,4 GB | 4.130 tok/s | 256 tok/s | 92,3 % |
| FAST (ROCmFP5-w3) | 2,7 GB | 3.665 tok/s | 226 tok/s | 94,2 % |
| COHERENT (ROCmFP5-w3) | 2,9 GB | 3.586 tok/s | 194,0 tok/s | 95,5 % |

Desglose por escenario (prompt / generacion en tok/s):

| Prompt / generacion | prose 4K | code 4K | prose 32K | code 32K |
|---|---:|---:|---:|---:|
| LEAN | 4.079 / 84,7 | 4.130 / 112,8 | 3.211 / 73,5 | 2.838 / 93,0 |
| FAST | 3.607 / 92,2 | 3.665 / 118,1 | 2.818 / 71,4 | 2.697 / 89,1 |
| COHERENT | 3.581 / 79,3 | 3.586 / 108,5 | 2.837 / 70,8 | 2.629 / 94,9 |

Fichero anterior (release 0.20.3, misma maquina): 2.440,9 tok/s de prompt processing, 74,23 tok/s de generacion, 107,0 tok/s en codigo. Perplejidad 9,50 sobre documento tecnico ingles de 11K tokens (contexto 4096) frente a 9,46 de Q4_K_M estandar.

Tool calling: 96/96 llamadas correctas con los tres ficheros. "Same next word" calculado sobre 10.341 posiciones de prosa inglesa, codigo y chats.

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: los ficheros actuales ocupan entre 2,4 y 2,9 GB en disco; el repo completo son 10,5 GB. En Strix Halo se usa memoria unificada de 128 GB.
- GPU objetivo: Ryzen AI Max+ 395 (gfx1151) en placa Strix Halo. El formato ROCmFP4 esta disenado para GPUs AMD; no se documenta soporte en NVIDIA.
- GPU consumer: no disponible; no se ofrecen mediciones en RTX 4090 ni similares.
- Despliegue: Super Roc 0.28.2 o superior (`superroc serve`); requiere el fichero `.recipe.json` de cada variante y opcionalmente el drafter oneiron-dev/Qwen3.5-4B-DFlash2-GGUF en Q4_K_M. Soporte de llama.cpp, Ollama, vLLM o TGI: no disponible (ROCmFP4 no es un tipo de tensor reconocido por Hugging Face por ahora).
- Contexto: 131.072 tokens posibles; reducir `--context` reduce el consumo de memoria. Sin `--context`, el servidor elige la conversacion mas larga que quepa.
- Latencia/throughput: 4.130 tok/s de prompt processing y 256 tok/s de generacion maximos en LEAN; 70-118 tok/s de generacion en los escenarios medidos. Con limites de potencia mas bajos, el chip rinde menos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Rendimiento documentado | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Este repo (Qwen3.5-4B-Flexible-Chat-Template-SuperRoc-GGUF) | 4,21B | 131.072 | ROCmFP4/FP5, Q6_K, Q8_0 | 4.130 / 256 tok/s max (Strix Halo); 96/96 tool calls; PPL 9,50 | Apache 2.0 | Hugging Face (776 descargas) |
| distil-labs/Qwen3.5-4B-flexible-chat-template | 4,21B | no disponible | precision completa | referencia para "same next word" (100 %) y PPL | no disponible en la informacion | Hugging Face |
| Qwen/Qwen3.5-4B | 4,21B | no disponible | no disponible | no disponible | no disponible en la informacion | Hugging Face |
| oneiron-dev/Qwen3.5-4B-DFlash2-GGUF (drafter) | no disponible | no disponible | Q4_K_M | no disponible (acelera generacion) | no disponible | Hugging Face |

## Limitaciones y advertencias

- Dependencia fuerte del motor Super Roc 0.28.2 y de los ficheros `.recipe.json`: las cuantizaciones ROCmFP4/ROCmFP5 no son tipos de tensor estandar y Hugging Face puede mostrar un etiquetado de precision distinto al real.
- Las mediciones de rendimiento corresponden a una unica maquina (Ryzen AI Max+ 395, perfil performance, ~140 W) y a prompts concretos; la velocidad depende del texto y el codigo suele ser mas rapido que la prosa.
- Perdida de fidelidad: la coincidencia de siguiente palabra frente al modelo en precision completa baja al 92,3 % en LEAN; COHERENT esta mas cerca (95,5 %) pero es mas lento.
- La model card no documenta idiomas soportados ni sesgos; no hay evaluacion multilingue disponible.
- Riesgo de alucinacion inherente a modelos de 4B, agravado por cuantizaciones agresivas; no hay benchmarks estandar (MMLU, HumanEval, GSM8K) publicados.
- El contexto de 131.072 tokens requiere memoria suficiente; usar longitudes menores si el sistema va justo.
- La licencia Apache 2.0 del repo no aclara necesariamente la licencia del modelo base ni del drafter; conviene verificar las condiciones de distil-labs, Qwen y oneiron-dev antes de uso comercial.
- El repositorio tiene 0 likes y 776 descargas, con ultima actualizacion el 30 de diciembre de 2026: es un proyecto reciente y de autor individual, sin validacion externa amplia.
- El tag `rocm-fp4` y `strix-halo` implican soporte solo para GPUs AMD especificas; no hay evidencia de funcionamiento en otras plataformas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/kingjones777/Qwen3.5-4B-Flexible-Chat-Template-SuperRoc-GGUF
- Modelo base: https://huggingface.co/distil-labs/Qwen3.5-4B-flexible-chat-template
- Modelo original: https://huggingface.co/Qwen/Qwen3.5-4B
- Drafter DFlash2: https://huggingface.co/oneiron-dev/Qwen3.5-4B-DFlash2-GGUF
- Super Roc (release 0.28.2): https://github.com/kingjones30/superroc/releases/tag/v0.28.2
- Prompts de referencia Strix Benchmarks: https://github.com/JohannesBertens/strix-benchmarks
- Perfil de distil-labs: https://huggingface.co/distil-labs
- Perfil de oneiron-dev: https://huggingface.co/oneiron-dev
