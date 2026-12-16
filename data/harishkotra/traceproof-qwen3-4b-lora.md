# harishkotra/traceproof-qwen3-4b-lora

## Resumen

TraceProof Qwen3-4B LoRA es un adaptador LoRA de tipo PEFT entrenado mediante SFT con el framework Halo sobre el modelo base Qwen/Qwen3-4B-Instruct-2507. Su proposito es convertir el log de eventos de una ejecucion de agente (ficheros creados, comandos ejecutados, codigos de salida) en un "recibo" JSON estructurado en el que cada afirmacion cita los identificadores de evento que la respaldan, y en el que se omiten los hechos que la traza no permite sustentar en lugar de inventarlos.

El adaptador se desarrollo para la competicion WhiteCircle Halo y se entreno en una unica GPU H100 80 GB sobre Modal con 240 conversaciones sinteticas empaquetadas a 2048 tokens, 3 epocas y 90 pasos de optimizador (61,9 segundos de entrenamiento). El repositorio ocupa 0,3 GB y contiene unicamente los pesos del adaptador, no el modelo completo.

Su relevancia radica en que ataca un problema concreto de los pipelines de agentes: la trazabilidad auditable. El modelo base no produce JSON que supere la validacion de esquema, mientras que el adaptador alcanza 80/80 trazas perfectas en un conjunto de evaluacion de 80 trazas sinteticas retenidas, aunque con las cautelas importantes que se detallan en la seccion de limitaciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer Qwen3-4B-Instruct-2507; rango r=64, alpha=128, dropout 0,05, aplicado a las proyecciones q/k/v/o/gate/up/down |
| Parametros totales | No disponible (el adaptador ocupa 0,3 GB en el repositorio; los parametros del modelo base no se detallan en la model card) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la model card del adaptador (heredada del modelo base Qwen3-4B-Instruct-2507) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (`language: en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador PEFT; requiere cargar el modelo base por separado) |

## Arquitectura y entrenamiento

El adaptador se monta sobre Qwen3-4B-Instruct-2507, un transformer de 4.000 millones de parametros de la familia Qwen3 en su variante Instruct con fecha de corte 2507. El entrenamiento emplea LoRA con rango 64 y alpha 128 sobre las proyecciones de atencion y de la MLP (q, k, v, o, gate, up, down), con un dropout de 0,05. El metodo de ajuste es SFT con el framework Halo (`halo launch sft`), sobre 240 conversaciones del split de entrenamiento del dataset harishkotra/traceproof-traces, empaquetadas a 2048 tokens.

El calendario de entrenamiento fue de 3 epocas, batch por dispositivo 2, acumulacion de gradiente 4, tasa de aprendizaje 1e-4 con decaimiento coseno, 10 pasos de warmup y `report_to: none`. Todo se ejecuto en una H100 80 GB en Modal con la imagen `hopper-1.3.0` de Halo, completando 90 pasos de optimizador en 61,9 segundos. La perdida final de entrenamiento fue de aproximadamente 1,6e-4, lo que segun el propio autor indica que el mapeo de traza a recibo es estrecho y que el adaptador lo satura: se trata de un ajuste a una tarea sintetica y plantillada, no de evidencia de razonamiento general sobre logs de agentes. No se menciona RLHF ni DPO en la informacion disponible.

## Capacidades

- Generacion de JSON estricto: produce exactamente un objeto JSON, sin prosa ni bloques de codigo, con las claves ordenadas alfabeticamente.
- Extraccion de hechos con evidencia: cada afirmacion (`claim`) incluye un campo `evidence` con los identificadores de evento de la traza que la respaldan.
- Omision controlada: cuando la traza no soporta un hecho, el modelo lo omite en lugar de inventarlo.
- Comprension de trazas de agente: interpreta eventos de tipo `write`, `bash` y otros con campos como `op`, `path`, `cmd`, `exit`, `stdout` y `stderr`.
- Cumplimiento de esquema: el adaptador genera recibos que superan la validacion de esquema en el 100 % de las trazas del conjunto de evaluacion.
- Generacion determinista: el ejemplo de uso emplea decodificacion greedy (`do_sample=False`) con `max_new_tokens=320`.
- Soporte de tool calling / function calling: no disponible como capacidad declarada del adaptador.
- Capacidades multilingues: limitadas al ingles segun la model card.
- Modo thinking, vision o audio: no disponible.

## Casos de uso

- Auditoria de ejecuciones de agentes: el adaptador convierte el log de una sesion de agente en un recibo JSON con afirmaciones verificables y citas a eventos, lo que permite a un revisor humano o a un sistema automatico comprobar que se crearon ficheros, se ejecutaron comandos y con que codigo de salida, sin leer la traza completa.
- Verificacion en pipelines de CI/CD: tras una ejecucion automatizada, el recibo generado puede compararse contra el estado esperado del repositorio y los resultados de las pruebas, y las citas a eventos permiten rastrear cualquier discrepancia hasta el evento concreto.
- Generacion de informes de cumplimiento: en flujos donde se exige dejar constancia de que acciones se realizaron y con que evidencia, el recibo estructurado sirve como artefacto auditable con referencias a los eventos originales.
- Control de calidad de agentes: ejecutando el adaptador sobre trazas historicas se obtienen recibos comparables entre si, lo que facilita detectar ejecuciones anomalas (por ejemplo, codigos de salida distintos de cero o ausencia de comandos de prueba).
- Filtrado y enriquecimiento de datasets de trazas: el recibo puede usarse como etiqueta estructurada para entrenar o evaluar otros modelos de analisis de logs de agentes, gracias a la precision de las citas de evidencia.
- Revision humana asistida: el recibo reduce el tiempo de revision al presentar solo las afirmaciones respaldadas por la traza y sus eventos de origen, de modo que el revisor puede validar cada afirmacion consultando unicamente los eventos citados.
- Integracion en sistemas de observabilidad: el JSON de salida, con claves fijas como `commands_run`, `files_created`, `files_modified` y `last_exit_code`, puede ingerirse directamente en un almacen de eventos o en un panel de monitorizacion sin postprocesado.

## Benchmarks y rendimiento

Evaluacion sobre 80 trazas retenidas, sin solapamiento con las semillas de entrenamiento, mismo scorer, mismo prompt, decodificacion greedy, una H100 y batch 8:

| Modelo | Schema-valid | Claim recall | Claim precision | Citation precision | Score | Perfect traces |
|---|---|---|---|---|---|---|
| Qwen3-4B-Instruct-2507 (base) | 0,00 | 0,05 | 0,03 | 0,11 | 0,001 | 0 / 80 |
| TraceProof Qwen3-4B LoRA (este adaptador) | 1,00 | 1,00 | 1,00 | 1,00 | 1,000 | 80 / 80 |

El autor advierte que el techo del scorer en estos datos es 1,0 por construccion (los recibos de referencia puntuan 1,0), por lo que un 1,0 significa "tan bueno como la referencia" y no "comprension de trazas resuelta en general". No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el adaptador ocupa 0,3 GB y requiere cargar el modelo base Qwen3-4B-Instruct-2507 en bfloat16, lo que en la practica implica varios gigabytes adicionales de VRAM.
- GPU recomendadas: el entrenamiento y la evaluacion se realizaron en una H100 80 GB; no se han medido otros modelos de GPU.
- GPU de consumo: no se ha verificado; el modelo base de 4.000 millones de parametros en bfloat16 probablemente requiera cuantizacion para caber en GPUs de consumo, pero no hay datos publicados al respecto.
- Opciones de despliegue: el ejemplo de uso emplea `transformers` con `AutoModelForCausalLM` y `PeftModel` de la libreria `peft`, con `device_map="cuda"` y `dtype="bfloat16"`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible; solo se informa de 61,9 segundos de entrenamiento para 90 pasos de optimizador en una H100.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TraceProof Qwen3-4B LoRA | Adaptador LoRA sobre Qwen3-4B | No disponible | Score 1,000; 80/80 trazas perfectas en el eval del autor | Apache 2.0 | Hugging Face (harishkotra/traceproof-qwen3-4b-lora) |
| Qwen3-4B-Instruct-2507 (base) | 4.000 millones | No disponible en la informacion proporcionada | Score 0,001; 0/80 trazas perfectas; schema-valid 0,00 | Apache 2.0 (segun el repositorio del adaptador) | Hugging Face (Qwen/Qwen3-4B-Instruct-2507) |

No se dispone de datos de otros adaptadores o modelos comparables entrenados para la misma tarea de generacion de recibos con evidencia citada. La unica comparacion medida es la del adaptador frente a su modelo base con el mismo scorer y prompt.

## Limitaciones y advertencias

- Trazas sinteticas: el corpus se genera con plantillas de escenario escritas a mano y ejecutadas en un sandbox, no con logs de produccion. Las claves y tipos de evento forman un esquema fijo y pequeno; una traza real con tipos de evento desconocidos o hechos ambiguos queda fuera de distribucion.
- Benchmark saturado: 80/80 trazas perfectas indica que el conjunto de evaluacion ya no separa adaptadores buenos de mejores. Trazas mas dificiles (evidencia multi-salto, eventos contradictorios, evidencia ausente que debe omitirse) son el siguiente paso, no una afirmacion ya demostrada.
- Los recibos no son garantias de seguridad: un recibo correcto prueba lo que la traza dice que ocurrio, no que la ejecucion fuera correcta, honesta o segura. Deben tratarse como una entrada mas para la revision.
- Un solo modelo y un solo tipo de GPU: los numeros corresponden a Qwen3-4B-Instruct-2507 en H100; no se han medido otras bases ni otro hardware.
- Riesgo de alucinacion: el entrenamiento con perdida final de aproximadamente 1,6e-4 sobre una tarea plantillada sugiere un ajuste muy estrecho al esquema; fuera de ese esquema no hay evidencia de comportamiento fiable.
- Idioma: la model card declara unicamente ingles.
- Licencia: Apache 2.0, lo que permite uso comercial, pero el adaptador depende del modelo base Qwen3-4B-Instruct-2507 y sus propios terminos.
- Uso en produccion: el autor no reporta pruebas con trazas reales de produccion ni con hardware distinto de la H100, por lo que la validacion en un entorno productivo queda pendiente.

## Enlaces

- Repositorio del adaptador en Hugging Face: https://huggingface.co/harishkotra/traceproof-qwen3-4b-lora
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Dataset de entrenamiento: https://huggingface.co/datasets/harishkotra/traceproof-traces
- Conjunto de evaluacion: https://huggingface.co/datasets/harishkotra/traceproof-eval
- Configuracion de entrenamiento: https://huggingface.co/datasets/harishkotra/traceproof-traces/blob/main/configs/traceproof-sft.yaml
- Writeup del proyecto: https://huggingface.co/spaces/harishkotra/traceproof
- Demo de generaciones base frente a adaptador: https://harishkotra-traceproof.static.hf.space/demo.html
- Archivo de sesiones de agente: https://huggingface.co/data (referencia incompleta en la model card; el autor menciona `harishkotra/traceproof-trajectories`)
