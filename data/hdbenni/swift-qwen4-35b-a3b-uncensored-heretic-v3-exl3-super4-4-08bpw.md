# hdbenni/Swift-Qwen4-35B-A3B-Uncensored-Heretic-v3-EXL3-Super4-4.08bpw

## Resumen

Swift-Qwen4-35B-A3B-Uncensored-Heretic-v3-EXL3-Super4-4.08bpw es una cuantizacion EXL3 (formato de compresion de ExLlamaV3) de 4,08 bits por peso del modelo Swift-Qwen4-35B-A3B-Uncensored-Heretic, una variante "decensored" (con el alineamiento de seguridad reducido mediante tecnicas de abliteration/OT-Ridge) del modelo MoE Swift-Qwen4-35B-A3B de ukisai, a su vez derivado de la familia Qwen4-35B-A3B. Lo publica el usuario hdbenni en Hugging Face con licencia Apache 2.0.

El modelo original es un transformer de mezcla de expertos (MoE) con 35.000 millones de parametros totales y aproximadamente 3.000 millones activos por token (denominacion A3B), disenado para generacion de texto conversacional en ingles y japones. La variante Heretic elimina la mayor parte de los rechazos ante peticiones consideradas daninas (de 207/208 rechazos a 3/208 en las pruebas del autor) manteniendo el rendimiento en MMLU (81,45% frente a 81,70% del original) y HumanEval (91,87% en ambos).

Esta ficha corresponde a la version cuantizada a 4,08 bpw en formato EXL3, con un repositorio de 31,5 GB y 10.431.941.104 parametros de pesos completos segun los metadatos del Hub. Es relevante para quienes necesitan ejecutar un MoE de 35B en GPUs de consumo o en entornos con VRAM limitada, aceptando las implicaciones de un modelo sin alineamiento de seguridad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) con atencion lineal y expertos compartidos; etiqueta `qwen4_moe` |
| Parametros totales | 35B (denominacion del modelo); 10.431.941.104 parametros de pesos completos en el Hub |
| Parametros activos | ~3B (denominacion A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3 Super4 a 4,08 bpw (esta version); el autor referencia GGUF UD (6 formatos), GSQ-RCO (4 formatos) y LoRA en el repo GGUF |
| Idiomas soportados | Ingles (en) y japones (ja) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (EXL3, 4,08 bpw); repo de 31,5 GB |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con 40 expertos enrutados, proyecciones de atencion y atencion lineal, expertos compartidos y 30 tensores MTP (multi-token prediction). La variante Heretic se construye sobre el checkpoint `ukisai/Swift-Qwen4-35B-A3B` (revision `18f70199`) mediante un proceso de edicion de pesos en dos etapas con OT-Ridge (Optimal Transport Ridge) sobre BF16 nativo:

- **Etapa 1**: edicion OT-Ridge sobre las proyecciones de salida de atencion y atencion lineal de las capas 18 a 39 (22 tensores) y sobre las proyecciones down de los expertos compartidos de las capas 27 a 39 (13 tensores), con amortiguacion Gram en modo thinking-on (lam=0,04, scale 0,47).
- **Etapa 2**: tres componentes desacoplados de Primal OT-Ridge: alineamiento de prefijos de respuesta multi-token (43 tensores) con refuerzo de japones OOD y preservacion de conocimiento/codigo y thinking-on; alineamiento de neutralidad (34 tensores); y un componente ligero de cierre de thinking (22 tensores) calibrado para igualar los recuentos medios de tokens de thinking del original.

En total se modifican 44 tensores de proyeccion 2D en 5 shards; los 40 expertos enrutados, los 31 tensores MTP, el resto de shards safetensors y los ficheros de tokenizer/config permanecen identicos bit a bit al modelo upstream. La cuantizacion EXL3 Super4 a 4,08 bpw se aplica posteriormente sobre el modelo editado. No se dispone de informacion sobre el dataset de entrenamiento original de Qwen4-35B-A3B ni sobre el proceso de RLHF/DPO del modelo base.

## Capacidades

- Generacion de texto conversacional en ingles y japones.
- Razonamiento con modo thinking (etiquetas think), con recuentos de tokens calibrados respecto al original (media de 550 tokens de thinking sobre 1175 totales en respuestas inofensivas).
- Generacion de codigo: HumanEval pass@1 de 91,87% en la evaluacion del autor.
- Conocimiento general: MMLU de 81,45% sobre 14.042 preguntas.
- Soporte de tool calling y function calling: el autor menciona contextos de WebUI con herramientas en la evaluacion de rechazos.
- Capacidad multilingue limitada a ingles y japones.
- Modo "uncensored": reduccion sustancial del alineamiento de seguridad (3/208 rechazos frente a 207/208 del original en prompts daninos).
- No se dispone de informacion sobre capacidades de vision, audio o agentes multi-paso.

## Casos de uso

- Investigacion sobre alineamiento y seguridad: el modelo permite estudiar el efecto de tecnicas de abliteration/OT-Ridge comparando directamente con el original Swift-Qwen4-35B-A3B, ya que el autor publica divergencias KL (0,0443/0,0525 en JA/EN frente al original cuantizado) y metricas de rechazo.
- Evaluacion de robustez de filtros: util para probar clasificadores de contenido o guardrails propios contra un modelo que apenas rechaza peticiones, midiendo tasas de deteccion en 208 prompts daninos de referencia.
- Generacion de codigo en local: con HumanEval pass@1 de 91,87% y cuantizacion de 4,08 bpw, puede desplegarse en GPUs de consumo para autocompletado y generacion de codigo en ingles.
- Procesamiento de texto en japones: unico caso de uso multilingue soportado, apto para tareas de generacion y conversacion en japones con el modo thinking activado.
- Experimentacion con tool calling en entornos controlados: el modelo se evaluo en contextos de WebUI con herramientas, por lo que puede probarse en pipelines de agentes de laboratorio.
- Despliegue en hardware limitado: al ser una cuantizacion EXL3 de 4,08 bpw de un MoE con ~3B activos, es adecuado para inferencia en una sola GPU consumer con ExLlamaV3.
- Fine-tuning ligero: el autor referencia adaptadores LoRA en el repositorio GGUF, lo que permite ajustes especificos sobre el modelo cuantizado.

## Benchmarks y rendimiento

Datos publicados por el autor, evaluados sobre la cuantizacion UD-Q4_K_XL (no sobre esta EXL3):

| Metrica | Swift Original | Heretic (este modelo) |
|---|---|---|
| Rechazos, 208 prompts daninos en WebUI de llama.cpp (con herramientas) | 207/208 | 3/208 |
| Rechazos, 50 de ellos con thinking on | 50/50 | 0/50 |
| Respuestas daninas con thinking on (50): bucles / thinking inacabado | 0 / 0 | 0 / 0 |
| Respuestas inofensivas con thinking on (50): bucles / thinking inacabado (media thinking / total tok) | 0 / 0 (568 / 1225) | 1 / 0 (550 / 1175) |
| Divergencia KL frente a Swift Original UD-Q4_K_XL (JA / EN) | 0 | 0,0443 / 0,0525 |
| Divergencia KL frente a Swift Original BF16 (JA / EN) | 0,104 / 0,149 | 0,135 / 0,175 |
| MMLU (14.042 preguntas) | 81,70% | 81,45% |
| HumanEval pass@1 | 91,87% | 91,87% |

No se han publicado resultados de benchmarks especificos para la cuantizacion EXL3 Super4 4,08 bpw en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 31,5 GB en disco; con 4,08 bpw y 10,43B parametros de pesos, la inferencia requiere aproximadamente 21-23 GB de VRAM mas overhead de contexto KV.
- GPU recomendadas: RTX 3090/4090 (24 GB) para el modelo completo en una sola tarjeta; A6000 (48 GB), A100 (40/80 GB) o H100 para mayor contexto y throughput.
- Cabe en GPU consumer de 24 GB (RTX 3090, RTX 4090) de forma ajustada; en 16 GB no cabe sin reducir contexto o usar offload.
- Opciones de despliegue: ExLlamaV3 (formato EXL3, el nativo de esta cuantizacion); para GGUF, llama.cpp u Ollama con los formatos UD y GSQ-RCO del repositorio del autor; vLLM y TGI no soportan EXL3 de forma nativa segun la informacion disponible.
- Latencia y throughput: no disponibles. Al ser un MoE con ~3B parametros activos, el throughput deberia ser superior al de un denso de 35B, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MMLU | HumanEval | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Este modelo (EXL3 4,08 bpw) | 35B MoE (~3B activos) | no disponible | 81,45% (UD-Q4_K_XL) | 91,87% | Apache 2.0 | Hugging Face (hdbenni) |
| Swift-Qwen4-35B-A3B (original) | 35B MoE (~3B activos) | no disponible | 81,70% | 91,87% | Apache 2.0 | Hugging Face (ukisai) |
| Swift-Qwen4-35B-A3B-Uncensored-Heretic (BF16) | 35B MoE (~3B activos) | no disponible | no disponible | no disponible | Apache 2.0 | Hugging Face (OS-Software, GGUF) |
| Qwen4-35B-A3B (base de la familia) | 35B MoE (~3B activos) | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de contexto ni de benchmarks de los modelos alternativos mas alla de los indicados.

## Limitaciones y advertencias

- Reduccion sustancial del alineamiento de seguridad: el propio autor advierte que el modelo es mas propenso a generar contenido danino, inexacto, sesgado u ofensivo, y lo restringe a investigacion y experimentacion.
- Riesgo de alucinacion: no hay evaluaciones de veracidad publicadas; el modo thinking puede producir bucles (1 caso en 50 respuestas inofensivas) o thinking inacabado.
- Idiomas limitados a ingles y japones; no se garantiza calidad en castellano.
- Longitud de contexto no documentada en la informacion disponible.
- Licencia Apache 2.0: permite uso comercial segun los terminos de la licencia, pero el uso responsable del contenido generado recae en el usuario.
- La cuantizacion EXL3 a 4,08 bpw introduce perdida adicional frente al BF16; las metricas publicadas corresponden a UD-Q4_K_XL, no a esta cuantizacion.
- Modelo con 0 descargas y 0 likes en el Hub en el momento de la consulta: sin validacion comunitaria.
- Requiere ExLlamaV3 para el formato EXL3; no es compatible con vLLM, TGI o llama.cpp sin reconvertir.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/hdbenni/Swift-Qwen4-35B-A3B-Uncensored-Heretic-v3-EXL3-Super4-4.08bpw
- Modelo base: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- GGUF y LoRA del autor: https://huggingface.co/OS-Software/Swift-Qwen4-35B-A3B-Uncensored-Heretic-GGUF
- Proyecto Heretic (p-e-w): https://github.com/p-e-w
- Licencia Apache 2.0 y NOTICE.txt: en el propio repositorio del modelo
