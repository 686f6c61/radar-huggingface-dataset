# Jacksonfk/Agendory-4B-ptBR

## Resumen

Agendory-4B-ptBR es un ajuste fino (fine-tune) en portugues de Brasil del modelo nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16, desarrollado por el usuario independiente Jacksonfk. Esta disenado especificamente para la atencion y gestion de citas por mensajeria tipo WhatsApp en clinicas, salones, talleres y otros negocios con reserva de hora, utilizando tool calling para consultar, agendar, reprogramar y cancelar citas contra una agenda real.

El modelo cuenta con 4.000 millones de parametros, se distribuye en formato BF16 (safetensors) con el adaptador LoRA incluido en la carpeta `adaptador/`, y tiene versiones alternativas cuantizadas a 8 bits (MXFP8) y 4 bits (NVFP4 y Basalt) en repositorios separados. Es relevante como ejemplo de ajuste fino orientado a una tarea vertical concreta (agendamiento conversacional en portugues) con evaluacion empirica publicada, aunque siempre dependiente de un sistema de herramientas externo.

La licencia es OpenMDW 1.1, con la advertencia explicita de que no es un proyecto oficial de NVIDIA ni de WhatsApp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (base: NVIDIA Nemotron Labs Dory 2.0; tags: dory2, sin detalle de arquitectura en la info) |
| Parametros totales | 4.000 millones (segun la model card) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BF16 (16 bits); repos separados en MXFP8 (8 bits), NVFP4 (4 bits) y `.basalt` (4 bits, experimental) |
| Idiomas soportados | Portugues de Brasil (pt-BR) |
| Licencia | OpenMDW 1.1 (`license: other`, `license_name: openmdw-1.1`) |
| Formato de pesos | safetensors (BF16) + adaptador LoRA en `adaptador/`; formatos cuantizados MXFP8, NVFP4 y `.basalt` en repos separados |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna del modelo base NVIDIA Nemotron Labs Dory 2.0 4B, mas alla de estar etiquetado con `dory2` y del nombre de la familia. Tampoco se especifica el numero de tokens de entrenamiento ni la composicion exacta del dataset usado en el ajuste fino.

Se conoce que el modelo parte de `nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16` y que se ajusto por fine-tune (LoRA) sobre dos conjuntos de datos: `FMendonca/conversas-suporte-delivery-ptbr` (conversaciones de soporte de delivery en portugues de Brasil) y `Polygl0t/gigaverbo-v3-sft`. El objetivo del ajuste es que el modelo use herramientas de agenda (consultar horarios, agendar, reprogramar, cancelar) en portugues y mantenga conversaciones multi-turno.

El autor menciona un parametro de configuracion `num_loops` ("voltas") del modelo Dory 2.0 que hace que el modelo reprocese sus propias capas un numero de veces; segun las pruebas del autor, 2 vueltas ofrecen el mejor equilibrio entre acierto y velocidad, mientras que 4 vueltas no mejoran el acierto y hacen las respuestas mas lentas.

## Capacidades

- Generacion de texto conversacional en portugues de Brasil.
- Gestion de citas mediante tool calling: consulta de horarios, agendamiento, reprogramacion y cancelacion.
- Conversaciones multi-turno orientadas a un flujo de atencion al cliente con reserva de hora.
- Capacidad de derivar a un atendente humano cuando el flujo lo requiere.
- Capacidad de controlar el numero de "vueltas" (reprocesado de capas) del modelo base mediante `num_loops`.
- No esta orientado a conversacion general ni a preguntas de conocimiento.
- No se documentan capacidades de vision, audio ni razonamiento matematico especificas.

## Casos de uso

- Atencion al cliente en clinicas y consultorios: el modelo gestiona el flujo de reserva, reprogramacion y cancelacion de citas por mensaje tipo WhatsApp, invocando herramientas que consultan la agenda real del negocio.
- Salones de peluqueria y estetica: conexion con la agenda del salon para ofrecer huecos disponibles y confirmar citas, con derivacion al personal cuando el caso se sale del flujo.
- Talleres de reparacion mecanica: reserva de turnos para revision o reparacion, con tool calling para comprobar disponibilidad y confirmar el hueco elegido.
- Soporte de delivery y pedidos por chat: el modelo se ajusto tambien sobre conversaciones de soporte de delivery en portugues, lo que lo hace util en flujos de atencion conversacional de pedidos y soporte previo o posterior.
- Automatizacion de recordatorios y reprogramaciones: el modelo puede invocar la herramienta de reprogramacion ante peticiones del cliente de cambiarlo a otro dia u hora.
- Base para prototipos de agentes conversacionales verticales en portugues: investigacion y desarrollo de asistentes que combinen un LLM ajustado con un backend de agenda.
- Punto de partida para ajustes en otros idiomas o escenarios de reserva: el adaptador LoRA incluido permite reutilizar el ajuste sobre la base Dory 2.0 4B.

## Benchmarks y rendimiento

Prueba con 150 conversaciones ficticias, nombres y herramientas fuera del entrenamiento y cliente simulado con otro modelo ("voltas" = numero de reprocesados de capas del modelo base):

| Modelo | Voltas | Resolvio el pedido (IC 95%) | Resolvio sin ningun defecto |
|---|---|---|---|
| Agendory v2 | 1 | 128/150 (79-90%) | 103/150 |
| Agendory v2 | 2 | 139/150 (87-96%) | 120/150 |
| Agendory v2 | 4 | 137/150 (86-95%) | 117/150 |
| Agendory v1 | 2 | 117/150 (71-84%) | 97/150 |
| Qwen3.5-4B, sin ajuste | no aplica | 125/150 (77-88%) | 58/150 |

Versiones en 8 y 4 bits (mismas 150 conversaciones pero con otro cliente simulado, por lo que no deben compararse directamente con la tabla anterior):

| Version | Tamano | Voltas | Resolvio el pedido (IC 95%) | Resolvio sin ningun defecto |
|---|---|---|---|---|
| 8 bits (MXFP8) | 4,7 GB | 1 | 125/150 (77-88%) | 114/150 |
| 8 bits (MXFP8) | 4,7 GB | 2 | 137/150 (86-95%) | 125/150 |
| 4 bits (NVFP4 y MXFP8) | 3,5 GB | 1 | 123/150 (75-87%) | 112/150 |
| 4 bits (NVFP4 y MXFP8) | 3,5 GB | 2 | 134/150 (83-93%) | 129/150 |
| 4 bits en Basalt | 3,5 GB | 2 | 132/150 (82-92%) | 126/150 |

Notas del autor: la prueba favorece al Agendory porque proviene del mismo generador de conversaciones del entrenamiento; con 2 vueltas resuelve mas pedidos que Qwen3.5-4B sin ajustar (p = 0,009, McNemar), mientras que con 1 vuelta empatan. Aun no se ha probado con personas reales.

Rendimiento en una RTX 5090 con vLLM (otro modelo cargado e inactivo en la misma GPU):

| Version | Voltas | Generacion | Primer token | Lectura del prompt |
|---|---|---|---|---|
| 8 bits | 1 | 195 tokens/s | 0,07 s | 20,7 mil tokens/s |
| 8 bits | 2 | 133 tokens/s | 0,11 s | 14,2 mil tokens/s |
| 4 bits | 1 | 222 tokens/s | 0,07 s | 22,7 mil tokens/s |
| 4 bits | 2 | 168 tokens/s | 0,26 s | 15,5 mil tokens/s |

La lectura se midio con un prompt de ~6.800 tokens; la generacion y el primer token, con ~1.400 tokens, una conversacion a la vez.

## Requisitos de hardware

- VRAM estimada: ~8,2 GB para la version BF16 (16 bits); ~4,7 GB para MXFP8 (8 bits); ~3,5 GB para NVFP4 (4 bits) y `.basalt` (4 bits). La estimacion de VRAM para inferencia se deriva del tamano de los repositorios segun la model card.
- GPU recomendadas: la model card aporta mediciones en una RTX 5090. No se indican datos de A100, H100 ni RTX 4090.
- GPU de consumo: las versiones de 8 y 4 bits caben en GPU de consumo tipo RTX 5090. Para BF16 (8,2 GB) se necesitaria, como minimo, una GPU de consumo con mas de 8 GB de VRAM, pero no se aportan mediciones.
- Despliegue: vLLM con soporte Dory 2.0 (`fladhak/vllm`, rama `dory2-rebase-20261103`). La model card muestra el comando `vllm serve Jacksonfk/Agendory-4B-ptBR`. No se documentan llama.cpp, Ollama ni TGI.
- Latencia y throughput: en RTX 5090 con vLLM, 133 tokens/s de generacion (8 bits, 2 vueltas) y 168 tokens/s (4 bits, 2 vueltas), con primer token entre 0,07 s y 0,26 s. No se aportan datos para otros modelos de GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Idioma | Ajuste de tarea | Voltas | Resolvio el pedido | Sin defectos | Licencia |
|---|---|---|---|---|---|---|---|
| Agendory-4B-ptBR (v2) | 4B | pt-BR | Si (agendamiento) | 2 | 139/150 | 120/150 | OpenMDW 1.1 |
| Qwen3.5-4B, sin ajuste | No disponible | No disponible | No | no aplica | 125/150 | 58/150 | No disponible |
| Agendory v1 | No disponible | pt-BR | Si | 2 | 117/150 | 97/150 | No disponible |

No se dispone de comparaciones con otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Riesgo de alucinacion en datos de contacto: en pruebas en 16 bits, el modelo uso un telefono u otro dato que el cliente no habia indicado en 1 de 150 conversaciones (2 vueltas), 2 de 150 (4 vueltas) y 6 de 150 (1 vuelta); en 8 bits con 2 vueltas, completo con ceros un CPF incompleto y grabo la cita (1 de 150).
- Puede consultar la agenda con telefonos o CPF de relleno (por ejemplo, 9999999999) antes de pedir el dato real.
- Puede ofrecer un horario sin consultar la agenda, repetir preguntas o soltar alguna palabra en ingles (2, 9 y 2 casos en 150 con 2 vueltas).
- Puede equivocarse con el dia de la semana de una fecha; conviene pasar en el prompt de sistema la fecha actual y un calendario de los proximos dias.
- No apto para orientacion medica, diagnostico, dosis o triaje de urgencias: el modelo base rindio mal en cuestiones medicas en portugues.
- No debe tomar decisiones autonomas sobre personas, como negar atencion.
- No apto para conversacion general ni preguntas de conocimiento.
- La evaluacion es con cliente simulado y generador de conversaciones similar al de entrenamiento; no se ha probado con personas reales.
- Licencia OpenMDW 1.1: conviene revisar sus terminos para uso comercial.
- Tratar las conversaciones como datos personales conforme a la LGPD y avisar al cliente de que habla con un asistente automatico.
- El proyecto no tiene vinculo ni respaldo de NVIDIA ni de WhatsApp.

## Enlaces

- Hugging Face (modelo): https://huggingface.co/Jacksonfk/Agendory-4B-ptBR
- Version MXFP8 (8 bits): https://huggingface.co/Jacksonfk/Agendory-4B-ptBR-MXFP8
- Version NVFP4 (4 bits): https://huggingface.co/Jacksonfk/Agendory-4B-ptBR-NVFP4
- Version NVFP4 Basalt: https://huggingface.co/Jacksonfk/Agendory-4B-ptBR-NVFP4-Basalt
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16
- Dataset de conversaciones de soporte delivery: https://huggingface.co/datasets/FMendonca/conversas-suporte-delivery-ptbr
- Dataset SFT: https://huggingface.co/datasets/Polygl0t/gigaverbo-v3-sft
- Licencia OpenMDW 1.1: https://openmdw.ai/license/1-1/
- Repositorio vLLM con soporte Dory 2.0: https://github.com/fladhak/vllm (rama `dory2-rebase-20261103`)
