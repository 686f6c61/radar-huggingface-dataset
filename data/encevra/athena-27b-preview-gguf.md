# Encevra/Athena-27B-Preview-GGUF

## Resumen

Athena-27B-Preview-GGUF es la distribucion cuantizada en formato GGUF del modelo Athena-27B-Preview v0.3, un ajuste fino (LoRA fusionado) sobre Qwen/Qwen3.8-27B desarrollado por Encevra. El modelo esta especializado en una tarea muy concreta: responder preguntas utilizando exclusivamente un documento o pasaje proporcionado por el usuario, citando literalmente la linea exacta en la que se basa la respuesta y emitiendo la etiqueta `ABSTAIN` cuando el pasaje no contiene la informacion solicitada. Esta orientado a razonamiento sobre documentos, QA fundamentado (grounded QA) y NLI de contratos.

La relevancia del modelo reside en su enfoque en la abstención fiable y la trazabilidad de las respuestas, dos problemas criticos en despliegues de recuperacion aumentada (RAG) y analisis documental en entornos legales o financieros. El repositorio incluye solo dos cuantizaciones (Q4_K_M y Q6_K) generadas con llama.cpp, junto con Modelfiles para Ollama, configuracion para LM Studio y sumas de verificacion SHA256.

El modelo base es un transformer denso de aproximadamente 26.900 millones de parametros (26.895.998.464 segun los pesos en safetensors), con licencia Apache 2.0. El repositorio ocupa 38,8 GB e incluye unicamente archivos de texto, sin proyector multimodal ni cabeza de prediccion multi-token.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen/Qwen3.8-27B) |
| Parametros totales | 26.895.998.464 (~26,9 mil millones) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 16.384 tokens (valor usado en los Modelfiles; no se especifica el maximo del modelo base) |
| Tipos de cuantizacion | Q4_K_M (15,59 GiB) y Q6_K (20,57 GiB) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (generado con convert_hf_to_gguf.py --outtype bf16 --no-mtp) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino mediante LoRA sobre Qwen/Qwen3.8-27B, un transformer denso de unos 26,9 mil millones de parametros. El adaptador v0.3 se fusiono con los pesos base y posteriormente se convirtio a GGUF con llama.cpp, omitiendo la cabeza de prediccion multi-token (`--no-mtp`) y sin exportar ningun proyector multimodal. El resultado es un modelo exclusivamente de texto.

El entrenamiento esta orientado a tres tareas: QA fundamentado en documentos, abstención explicita y NLI de contratos. Segun la model card, el adaptador v0.3 se entreno sobre el split oficial de entrenamiento de ContractNLI, por lo que los resultados en ese benchmark no son zero-shot. El modelo fue entrenado con el modo de razonamiento (thinking) desactivado; con la plantilla estandar de Qwen3.8 es necesario desactivar thinking o inyectar un bloque think vacio, ya que el modelo no fue entrenado para usar ese bloque. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de respuestas extractivas fundamentadas en un pasaje proporcionado por el usuario, con formato fijo `ANSWER:` seguido de `QUOTE:` con palabras literales del pasaje.
- Abstención explicita: emite `ANSWER: ABSTAIN` cuando el documento no soporta una respuesta, lo que reduce alucinaciones en tareas documentales.
- Razonamiento sobre documentos largos y preguntas que requieren cruzar informacion entre clausulas (cross-clause reasoning).
- NLI de contratos: determinacion de si un contrato implica, contradice o es neutral respecto a una hipotesis.
- Generacion de texto y conversacion multi-turno dentro de la ventana de contexto configurada.
- Modo thinking desactivado por diseno (no soporta modo de razonamiento extendido de forma nativa).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Soporte de tool calling / function calling: no documentado en la informacion disponible.
- Capacidades de vision o audio: no incluidas (los archivos son solo texto, sin proyector multimodal).

## Casos de uso

- Revision de contratos y clausulas: el modelo recibe el texto de un contrato y una pregunta concreta (por ejemplo, sobre plazos de preaviso o penalizaciones) y devuelve la respuesta con la cita literal de la clausula, lo que permite auditoria manual de cada respuesta.
- QA sobre documentacion interna en pipelines RAG: integrado tras un recuperador, el modelo responde solo con el fragmento recuperado y se abstiene si el fragmento no contiene la respuesta, evitando respuestas inventadas cuando la recuperacion falla.
- Analisis de documentacion regulatoria y financiera: con 16.384 tokens de contexto puede procesar informes extensos y extraer respuestas trazables a lineas concretas del documento, util en cumplimiento normativo.
- Verificacion de afirmaciones (fact-checking documental): dada una afirmacion y un corpus de referencia, el modelo determina si el corpus la soporta y cita la evidencia, o se abstiene si no hay soporte.
- Asistencia legal de primera linea: clasificacion de implicaciones entre hipotesis y clausulas contractuales (NLI de contratos) para triaje previo a la revision de un abogado.
- Despliegue local en estaciones de trabajo: gracias a las cuantizaciones Q4_K_M (15,59 GiB) y Q6_K (20,57 GiB) y a los Modelfiles incluidos, puede ejecutarse con Ollama o LM Studio en hardware de gama alta sin conexion a servicios externos, lo que facilita el tratamiento de documentos confidenciales.
- Extraccion de respuestas en formularios o sistemas de gestion documental: el formato fijo `ANSWER:`/`QUOTE:` permite parsear la salida de forma determinista con temperatura 0 y stop strings definidos.

## Benchmarks y rendimiento

Los resultados publicados corresponden al adaptador v0.3 (pesos fusionados sin cuantizar), no a los archivos GGUF, que no fueron reevaluados tras la cuantizacion.

| Prueba | v0.3 | v0.2 |
|---|---:|---:|
| CUAD held-out (n=200) | 169/200 | 127/200 |
| Documento largo held-out (n=40) | 33/40 | 18/40 |
| Cross-clause held-out (n=40) | 39/40 | 30/40 |
| ContractNLI test oficial (accuracy estilo paper) | 0,885 | no disponible |

Advertencias de la model card: el adaptador v0.3 se entreno sobre el split oficial de entrenamiento de ContractNLI, por lo que la cifra de 0,885 no es zero-shot y esta a la par del mejor resultado publicado con fine-tuning. Las cifras de FACTS Grounding proceden de una muestra no oficial y no son una puntuacion de leaderboard. No se han publicado resultados de benchmarks de MMLU, HumanEval o GSM8K en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 15,6 GiB para Q4_K_M y 20,6 GiB para Q6_K, mas el espacio de la cache KV para el contexto configurado (16.384 tokens en los Modelfiles).
- GPU recomendadas: A100 40 GB, H100, L40S o RTX 4090 (24 GB) para Q4_K_M con contexto completo; para Q6_K se recomienda disponer de al menos 24 GB y vigilar el consumo de la cache KV, o usar GPU de 40 GB o superior.
- Cabe en GPU de consumo: Q4_K_M cabe en RTX 4090 (24 GB) y en RTX 3090 (24 GB); Q6_K es ajustado en 24 GB y puede requerir reducir el contexto o usar offload parcial a CPU.
- Opciones de despliegue: llama.cpp (llama-cli con `--jinja` y `--chat-template-kwargs '{"enable_thinking": false}'`), Ollama (Modelfiles incluidos para Q4_K_M y Q6_K), LM Studio (model.yaml incluido). vLLM y TGI no estan documentados para estos archivos GGUF en la informacion disponible.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Athena-27B-Preview-GGUF | ~26,9 mil millones | 16.384 tokens (configurado) | QA fundamentado con abstención y citas | Apache 2.0 | GGUF, adaptador LoRA y pesos fusionados en Hugging Face |
| Qwen/Qwen3.8-27B (base) | ~26,9 mil millones | No disponible | Modelo generalista | No disponible en la informacion | Hugging Face |
| Alternativas especializadas en grounded QA | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de benchmarks comparables de modelos alternativos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Es una research preview: la model card la describe como vista previa de investigacion para QA fundamentado en documentos, no como producto listo para produccion.
- Los benchmarks publicados describen el adaptador v0.3, no los archivos GGUF; la cuantizacion puede alterar las respuestas y no se realizo reevaluacion posterior.
- El resultado de ContractNLI (0,885) no es zero-shot porque el modelo se entreno con el split oficial de ese benchmark; no debe interpretarse como capacidad de generalizacion a contratos no vistos.
- Las cifras de FACTS Grounding provienen de una muestra no oficial y no constituyen una puntuacion de leaderboard.
- El modelo fue entrenado con thinking desactivado; si se usa la plantilla estandar de Qwen3.8 sin desactivar thinking, gastara tokens en un bloque think para el que no fue entrenado y puede degradar la calidad de la respuesta.
- Idiomas soportados no documentados; el rendimiento fuera del ingles es incierto.
- Capacidades de tool calling, agentes multi-paso y vision no documentadas o no incluidas.
- Riesgo de alucinacion reducido por el mecanismo de abstención, pero no eliminado; conviene validar las citas `QUOTE:` de forma automatica en produccion.
- Sesgos conocidos: no documentados en la informacion disponible.
- Licencia Apache 2.0 permite uso comercial, pero al derivar de Qwen3.8-27B conviene verificar las condiciones del modelo base.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Encevra/Athena-27B-Preview-GGUF
- Adaptador LoRA: https://huggingface.co/Encevra/Athena-27B-Preview
- Pesos fusionados: https://huggingface.co/Encevra/Athena-27B-Preview-Merged
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Sitio web de Encevra: https://encevra.com
- Perfil en X: https://x.com/Encevra
