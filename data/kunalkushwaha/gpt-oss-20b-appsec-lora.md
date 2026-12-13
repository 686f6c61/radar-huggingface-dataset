# kunalkushwaha/gpt-oss-20b-appsec-lora

## Resumen

El modelo `kunalkushwaha/gpt-oss-20b-appsec-lora` es un adaptador LoRA de rango 16 entrenado sobre el modelo base `openai/gpt-oss-20b` de OpenAI. Lo desarrolla el usuario kunalkushwaha en el marco de la White Circle Halo Competition (track `ft-gpt-oss`), y su proposito es convertir al modelo base en un auditor de seguridad de aplicaciones web no destructivo, capaz de operar de forma autonoma con herramientas.

El adaptador no modifica los pesos del modelo base: se aplica sobre las proyecciones de atencion mediante PEFT, con r=16 y alpha=32, y se distribuye en formato safetensors dentro de un repositorio de 0,1 GB. El modelo base `gpt-oss-20b` es un transformer de 20 mil millones de parametros con arquitectura MoE y ventana de contexto amplia, aunque los datos concretos de esa arquitectura no se detallan en la model card del adaptador.

La relevancia de esta ficha es acotada: se trata de un adaptador de investigacion para un concurso, con un conjunto de evaluacion pequeno (24 tareas) y sin resultados de benchmarks publicados en la informacion disponible. Es relevante para quienes quieran reproducir el pipeline de auditoria de seguridad o reutilizar la receta de entrenamiento SFT con Halo 1.3.0, no como modelo de proposito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer MoE `openai/gpt-oss-20b`; r=16, alpha=32 sobre proyecciones de atencion |
| Parametros totales | No disponible (adaptador LoRA; el modelo base declara 20B) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible en el adaptador; entrenamiento con max_length 16384 |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors bf16; el base admite las cuantizaciones de gpt-oss-20b) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (`adapter_model.safetensors`) + `adapter_config.json` |
| Checkpoints | `checkpoint-34`, `checkpoint-51` |
| Libreria | peft |
| Tamano del repositorio | 0,1 GB |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 y alpha 32 aplicado sobre las proyecciones de atencion del modelo base `openai/gpt-oss-20b`, que es un transformer con mezcla de expertos (MoE). El entrenamiento se realizo con Halo 1.3.0 SFT sobre 364 trayectorias multiturno auditadas, destiladas de DeepSeek V4.1 Flash a traves de la API de Mistral, contra 17 aplicaciones vulnerables en sandbox (Juice Shop, DVWA, VAmPI, crAPI, Hackazon, DVGA, DVWS, Broken Crystals, PyGoat, NodeGoat, bWAPP, SQLi-Labs, VulnerableApp, vAPI, SKF Labs, BodgeIt y WebGoat). Cada trayectoria paso una verificacion determinista de evidencia y un modelo juez antes de ser aceptada.

La receta concreta es: 3 epocas, batch efectivo 8, learning rate 1e-4 con scheduler coseno, warmup 32, max_length 16384, precision bf16, semilla 42, plantilla `gpt-oss-harmony.jinja`, enmascaramiento solo en turnos del asistente (completion-only masking sobre `<|start|>assistant`), `router_aux_loss_coef 0.001` y `attn_implementation flash_attention_2`. El adaptador fuerza al modelo a emitir una llamada a herramienta por turno en los canales harmony del modelo base (`analysis`, `commentary to=functions.http`, `final`), lo que constituye la innovacion practica: disciplina estricta de uso de herramientas y trazabilidad de evidencia en cada afirmacion del informe final.

## Capacidades

- Auditoria de seguridad de aplicaciones web no destructiva: sondeo de endpoints HTTP, inspeccion de cabeceras y cuerpos de respuesta, lectura y escritura de ficheros de trabajo.
- Uso de herramientas en formato harmony: `http`, `bash`, `file_read` y `file_write`, una llamada por turno.
- Razonamiento explicito en el canal `analysis` antes de cada accion.
- Generacion de informes en texto plano con codigos de estado, cabeceras y fragmentos de cuerpo citados literalmente de las salidas de herramientas observadas.
- Capacidad de agente multi-paso: encadena reconocimiento, prueba controlada y redaccion de hallazgos dentro de un mismo episodio.
- Trazabilidad de evidencia: el modelo esta entrenado para no afirmar nada que no provenga de una salida de herramienta.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Capacidades de vision o audio: no disponibles.

## Casos de uso

- Auditoria de seguridad en preproduccion: el adaptador puede recorrer una aplicacion web de staging con las herramientas `http` y `bash`, identificar cabeceras inseguras o endpoints expuestos y redactar un informe con evidencia citada, sin tocar datos persistentes.
- Pruebas de regresion de seguridad en CI/CD: integrado con vLLM y el harness de la competicion, permite lanzar auditorias automaticas contra una build concreta y comparar los hallazgos con la linea base.
- Formacion y concienciacion en seguridad: las trayectorias y el comportamiento del adaptador sirven como ejemplo reproducible de metodologia de pentesting no destructiva sobre aplicaciones deliberadamente vulnerables (DVWA, Juice Shop, WebGoat).
- Investigacion en agentes con uso de herramientas: el adaptador es un caso de estudio de disciplina de tool calling en canales harmony, util para quienes investigan alineamiento de agentes y trazabilidad de evidencia.
- Evaluacion comparativa de modelos base: al ser un LoRA sobre `gpt-oss-20b`, permite medir cuanto mejora un modelo abierto en una tarea vertical concreta tras un SFT pequeno (364 trayectorias).
- Generacion de informes de auditoria asistida: el modelo produce texto plano con citas literales de las respuestas observadas, lo que facilita la revision humana y la incorporacion a un ticketing de seguridad.
- Reproduccion de la receta de entrenamiento: la configuracion `halo-gptoss-appsec-lora.yaml` y el esquema de prompts permiten reentrenar el adaptador sobre otros dominios o aplicaciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona una evaluacion con 24 tareas reservadas sobre BodgeIt, WebGoat y una aplicacion Flask generada, con dos controles negativos por tarea, servida desde una instantanea grabada, pero los numeros concretos, la fila del modelo base y las filas por tarea se remiten a `competition/submission.yaml` y `competition/SUBMISSION.md`, que no forman parte de la informacion proporcionada.

## Requisitos de hardware

- El adaptador LoRA ocupa 0,1 GB; el coste real de inferencia lo determina el modelo base `openai/gpt-oss-20b`.
- VRAM estimada para el modelo base: no disponible en la informacion proporcionada; depende de la cuantizacion elegida para gpt-oss-20b.
- GPU recomendadas: no disponibles de forma especifica; el entrenamiento uso `flash_attention_2` y bf16, lo que requiere GPU con soporte de FlashAttention-2 (serie A100/H100 o equivalentes).
- Cabe en GPU de consumo: no disponible; depende de la cuantizacion del base.
- Despliegue con vLLM: `vllm serve openai/gpt-oss-20b --served-model-name target --enable-lora --lora-modules target=kunalkushwaha/gpt-oss-20b-appsec-lora/checkpoint-51`.
- Despliegue con transformers + PEFT: `PeftModel.from_pretrained(AutoModelForCausalLM.from_pretrained("openai/gpt-oss-20b", dtype="bfloat16"), ".../checkpoint-51")`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gpt-oss-20b-appsec-lora (este) | LoRA r=16 sobre 20B | max_length de entrenamiento 16384 | Auditoria web no destructiva con 4 herramientas | Apache-2.0 | Hugging Face, 0 descargas |
| openai/gpt-oss-20b (base) | 20B (MoE) | No disponible | Proposito general | Apache-2.0 | Hugging Face |
| Adaptadores LoRA de seguridad publicos comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de informacion sobre adaptadores alternativos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Conjunto de evaluacion muy pequeno: 24 tareas, y una sola tarea vale cuatro puntos, por lo que la fiabilidad estadistica de las metricas es baja.
- Entrenado exclusivamente para auditoria no destructiva: no realiza persistencia, DoS ni reinicios de base de datos; no debe emplearse para pruebas ofensivas fuera de ese marco.
- Uso autorizado unicamente: el propio autor advierte que debe emplearse sobre sistemas para los que se tenga autorizacion explicita de prueba.
- Dependencia estricta del harness: el adaptador espera el system prompt y el esquema de herramientas de `competition/appsec_inspect/prompts.py` y los canales harmony; fuera de ese contrato su comportamiento puede degradarse.
- Riesgo de alucinacion: aunque el entrenamiento impone citas literales de salidas de herramientas, no hay garantia formal de que toda afirmacion del informe sea verificable; se recomienda revision humana.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Limitaciones de idioma: no disponibles; los datos de entrenamiento parecen en ingles, sin confirmacion.
- Licencia Apache-2.0 permite uso comercial, pero el autor no ofrece garantias sobre el rendimiento en produccion.
- Sin descargas ni likes en el momento de la consulta: no hay evidencia de uso en la comunidad ni de validacion independiente.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/kunalkushwaha/gpt-oss-20b-appsec-lora
- Modelo base: https://huggingface.co/openai/gpt-oss-20b
- Checkpoint 51: https://huggingface.co/kunalkushwaha/gpt-oss-20b-appsec-lora/tree/main/checkpoint-51
- Checkpoint 34: https://huggingface.co/kunalkushwaha/gpt-oss-20b-appsec-lora/tree/main/checkpoint-34
- Repositorio de la competicion (referenciado en la model card, no verificado): `competition/appsec_inspect/` y `competition/submission.yaml`
