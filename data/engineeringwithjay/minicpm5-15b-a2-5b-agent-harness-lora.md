# EngineeringWithJay/MiniCPM5-15B-A2.5B-agent-harness-lora

## Resumen

MiniCPM5-15B-A2.5B-agent-harness-lora es un adaptador LoRA publicado por el usuario EngineeringWithJay sobre el modelo base openbmb/MiniCPM5-15B-A2.5B. Su objetivo es ensenar al modelo a operar harnesses de agentes de codificacion en terminal: el contrato de 4 herramientas de pi (`read`/`write`/`edit`/`bash`) y el contrato de 6 herramientas de OpenCode (`bash`/`read`/`edit`/`write`/`glob`/`grep`), entrenados de forma intercambiable.

El adaptador se entrena con TRL SFTTrainer sobre 1.000 trazas de ejecucion verificadas (500 variantes pi y 500 OpenCode), con rango LoRA 32 sobre todos los modulos lineales. Es un experimento piloto a escala reducida (una epoca, 125 pasos, 11,9 millones de tokens) cuyo interes principal es demostrar la adquisicion del formato de llamada a herramientas en XML `<function name="…"><param …></param></function>` y la eleccion de accion siguiente en trazas de agentes de codificacion.

La relevancia practica es acotada: no es un modelo completo sino un adaptador que debe combinarse con el modelo base MiniCPM5-15B-A2.5B (arquitectura MoE con 15B parametros totales y 2,5B activos, segun la nomenclatura del modelo base). La licencia Apache 2.0 facilita su reutilizacion, pero las limitaciones declaradas por el autor (escala piloto, evaluacion solo en distribucion de entrenamiento) desaconsejan su uso directo en produccion sin un reentrenamiento o validacion adicional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer MoE del modelo base MiniCPM5-15B-A2.5B |
| Parametros totales | No disponible para el adaptador; el modelo base se denomina 15B |
| Parametros activos | No disponible para el adaptador; el modelo base se denomina A2.5B |
| Longitud de contexto | 12.288 tokens (ventana de entrenamiento de las trazas) |
| Tipos de cuantizacion | No disponible (el adaptador se entrena en bf16; el base admite las cuantizaciones que soporte su ecosistema) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador LoRA PEFT) |

## Arquitectura y entrenamiento

El adaptador es un LoRA con `r=32`, `alpha=32`, aplicado a los modulos q/k/v/o/gate/up/down sobre el modelo base MiniCPM5-15B-A2.5B. El entrenamiento usa TRL `SFTTrainer` en bf16, learning rate 2e-4, batch efectivo 8 (batch 1 x acumulacion de gradiente 8), 1 epoca, warmup de 10 pasos, sobre una unica GPU H200 durante 20,5 minutos (125 pasos, 11,9 millones de tokens). La receta se basa en el ejemplo de SFT con tool-calling de TRL.

Los datos de entrenamiento son 1.000 trazas del dataset EngineeringWithJay/minicpm5-agent-harness-traces, balanceadas entre variantes pi (4 herramientas) y OpenCode (6 herramientas), provenientes de cuatro fuentes con ejecucion verificada: SWE-smith, Terminal-Bench 2.0 (ensayos superados), Open-SWE-Traces v2 y Agent-SWE-Traces Qwen3.8-Flash. Cada traza se mantiene entera dentro de una ventana de 12.288 tokens y se formatea en el esquema de mensajes y herramientas de OpenAI con argumentos como diccionarios.

Los resultados de entrenamiento reportados son: perdida de 1,468 a 0,509 (media 0,758), precision media de token de 0,867 y norma de gradiente estable en torno a 0,09. El autor no reporta uso de RLHF ni DPO; es SFT puro sobre trazas de agente.

## Capacidades

- Generacion de llamadas a herramientas en formato XML `<function name="…"><param …></param></function>`, especifico del template del harness de entrenamiento.
- Operacion del contrato de 4 herramientas de pi: `read`, `write`, `edit`, `bash`.
- Operacion del contrato de 6 herramientas de OpenCode: `bash`, `read`, `edit`, `write`, `glob`, `grep`.
- Prediccion del siguiente turno del asistente en una traza de agente de codificacion (eleccion de accion y argumentos).
- Capacidad de emitir llamadas a herramientas parseables: 100 % en la evaluacion retenida (frente a 0,6 % del base).
- Concordancia con la accion de referencia de la traza: 85,0 % en la evaluacion retenida.
- Soporte de modo thinking desactivado (`enable_thinking=False`), que coincide con la distribucion de entrenamiento de bloques think vacios.
- Capacidades multilingues: no documentadas en la informacion disponible.
- Vision, audio u otras modalidades: no documentadas para este adaptador.

## Casos de uso

- Automatizacion de tareas de edicion de codigo en terminal: el adaptador permite que el modelo base emita llamadas `read`/`write`/`edit`/`bash` en el formato esperado por el harness pi, habilitando bucles de agente que leen archivos, aplican parches y ejecutan comandos.
- Integracion en OpenCode: al entrenarse tambien con el contrato de 6 herramientas, puede usarse como capa de seleccion de herramienta (`glob`, `grep`, `bash`, etc.) en pipelines que ya hablan ese esquema.
- Investigacion sobre adquisicion de formato de tool-calling: sirve como caso de estudio reproducible de como un adaptador LoRA de rango 32 ensena un formato de cableado XML concreto a un modelo que no lo emitia de forma nativa.
- Generacion de trazas sinteticas para aumento de datos: el adaptador puede producir turnos de asistente con llamadas a herramientas que luego se filtran y se usan para ampliar datasets de SFT de agentes.
- Prototipado de agentes SWE en entornos controlados: util para experimentar con politicas de siguiente accion sobre tareas tipo SWE-smith antes de invertir en un fine-tune a mayor escala.
- Evaluacion comparativa de harnesses: permite medir, con el mismo modelo base, como cambia la concordancia de accion al pasar del contrato de 4 al de 6 herramientas, aunque el autor advierte que no se ha medido transferencia entre harnesses.
- Base para escalado: el autor propone como siguiente paso escalar a 3.000 trazas y re-evaluar, por lo que el adaptador sirve como punto de partida documentado para ese experimento.

## Benchmarks y rendimiento

Evaluacion funcional retenida del autor: 160 prefijos paso a paso de trazas no vistas (colas de SWE-smith y Open-SWE-Traces), decodificacion greedy, `enable_thinking=False`, maximo 350 tokens nuevos, misma GPU H200, 16,7 minutos.

| Metrica | Base | Adaptador |
|---|---:|---:|
| Emitio una llamada a herramienta parseable | 0,6 % | 100 % |
| Nombre de herramienta dentro del toolset del harness | 0,6 % | 100 % |
| Argumentos conformes al esquema (requeridos presentes, sin claves desconocidas) | 0,6 % | 74,4 % |
| Concordancia de siguiente accion con la traza de referencia | 0,0 % | 85,0 % |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor advierte que la comparacion base vs adaptador mide principalmente adquisicion de formato y eleccion de accion, no una afirmacion de que el base no sepa usar herramientas en sus formatos nativos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma especifica; depende del modelo base MiniCPM5-15B-A2.5B y de su cuantizacion. El adaptador en si ocupa 0,1 GB en el repositorio.
- GPU recomendadas: el entrenamiento se realizo en una H200; para inferencia se recomienda una GPU con memoria suficiente para el base en bf16 (clase A100/H100) o cuantizaciones que permitan GPUs de consumo.
- Cabe en GPU de consumo: no confirmado en la informacion disponible; depende de la cuantizacion del base.
- Opciones de despliegue: transformers + PEFT (`PeftModel.from_pretrained`) segun el ejemplo de uso del autor. No se documentan vLLM, llama.cpp, Ollama ni TGI para este adaptador.
- Latencia y throughput: no disponibles. El entrenamiento reporta 20,5 minutos para 125 pasos y 11,9 millones de tokens en una H200, dato de entrenamiento, no de inferencia.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria (adaptadores LoRA de tool-calling para harnesses de agentes de codificacion) con datos de parametros, contexto, rendimiento y licencia que permitan una comparacion rigurosa.

## Limitaciones y advertencias

- Escala piloto: 1 epoca sobre 1.000 trazas; el autor lo describe como modelado de comportamiento, no como un ajuste de agente listo para produccion.
- Evaluacion solo en la distribucion de entrenamiento (las mismas cuatro fuentes); no se ha medido transferencia entre harnesses ni a nuevos dominios.
- Brecha del 25,6 % entre llamadas emitidas (100 %) y argumentos conformes al esquema (74,4 %); es el objetivo declarado de la siguiente iteracion.
- El adaptador esta acoplado al formato XML concreto del template de entrenamiento; su uso fuera de ese formato no esta validado.
- El dashboard de trackio no recibio metricas en vivo; las cifras de entrenamiento provienen del log del job y las de evaluacion del log del job de evaluacion.
- Sesgos conocidos: no documentados en la informacion disponible.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; al ser un adaptador de agente, el riesgo de acciones erroneas en terminal (`bash`) es relevante y requiere sandboxing.
- Restricciones de licencia: Apache 2.0, permisiva para uso comercial, pero sujeta tambien a la licencia del modelo base openbmb/MiniCPM5-15B-A2.5B.
- Idiomas soportados: no disponibles; no se documenta cobertura multilingue.
- Para produccion se recomienda validar en trazas fuera de distribucion y con el harness objetivo real antes de desplegar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/EngineeringWithJay/MiniCPM5-15B-A2.5B-agent-harness-lora
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B
- Dataset de trazas: https://huggingface.co/datasets/EngineeringWithJay/minicpm5-agent-harness-traces
- Dashboard de entrenamiento (trackio): https://huggingface.co/spaces/EngineeringWithJay/minicpm5-agent-harness-lora-trackio
- Ejemplo de SFT con tool-calling de TRL: https://github.com/huggingface/trl/blob/b1e22ad/examples/sft_tool_calling/sft_tiny_aya_tool_calling.py
