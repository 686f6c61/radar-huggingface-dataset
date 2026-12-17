# Josh128/Telemachus-2.5-27B-Odysseus

## Resumen

Telemachus-2.5-27B-Odysseus es un adaptador LoRA en FP16 desarrollado por Josh128 sobre el modelo base congelado Ternary-Bonsai-2.5-27B-PTQ1_0 de PrismML, un transformer de 27.000 millones de parametros cuantizado en formato ternario (PTQ1_0) que ocupa 5,93 GB en disco. El adaptador esta afinado especificamente para el harness de agentes Odysseus (v0.20.19) y esta disenado para ejecutarse en una unica GPU de consumo de 8 GB de VRAM con una ventana de contexto de 65.536 tokens.

El problema que resuelve es concreto: el modelo base, dentro de un harness de agentes multi-turno real, presentaba tres fallos sistematicos: bucles de timeout de 150 segundos tras las llamadas a herramientas (8 de 24 turnos CRUD), re-invocaciones repetitivas de herramientas de listado y deriva en los argumentos exactos (solo 13 de 24 turnos con argumentos correctos, un 54,2%). El adaptador, de 79,7 MB y rango 8, se aplica a escala 0,50 en inferencia sin modificar los pesos ternarios congelados.

La relevancia actual radica en que demuestra que un LoRA ligero puede corregir el comportamiento agente de un modelo ternario extremadamente comprimido sin sacrificar el presupuesto de VRAM: en una RTX 3070 Laptop de 8 GB con contexto de 65.536 tokens deja 1.001 MiB de VRAM libre y decodifica a unos 38 tok/s.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Ternary-Bonsai-2.5-27B, pesos ternarios PTQ1_0) + adaptador LoRA rango 8 |
| Parametros totales | 27B (modelo base); adaptador LoRA: 79,7 MB en F16 |
| Parametros activos | no disponible |
| Longitud de contexto | 65.536 tokens (configuracion recomendada con KV cache q4_0) |
| Tipos de cuantizacion | Base: PTQ1_0 (ternario); adaptador: F16 GGUF y safetensors; KV cache: q4_0 |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT), GGUF (LoRA para llama.cpp) |

## Arquitectura y entrenamiento

El modelo base es un transformer de 27.000 millones de parametros cuantizado a precision ternaria mediante el esquema PTQ1_0 de PrismML, que reduce el peso en disco a 5,93 GB. Sobre esa base congelada se entrena un adaptador LoRA de rango 8 en FP16, aplicado a escala 0,50 en inferencia. El adaptador se distribuye en dos formatos equivalentes: `telemachus-27b-v2-r8-ep1-s1337-f16.gguf` (79,7 MB, para llama.cpp) y los pesos PEFT (`adapter_model.safetensors` y `adapter_config.json`) en la raiz del repositorio.

El entrenamiento se realizo durante 1 epoca con rango 8 y tasa de aprendizaje 1e-5. Un hallazgo destacado del autor es el fenomeno de "ternary over-steering": entre cinco candidatos evaluados (c1 a c5), el adaptador con menor perdida de validacion (c3, rango 16, 2 epocas, perdida 0,6634) regresiono el rendimiento agente (ajax de 10/10 a 9/10 y precision de argumentos exactos de 15/23 a 13/23). El adaptador mas ligero (1 epoca, rango 8, escala 0,50) fue el mejor. El autor tambien documento un analisis de paridad de logprobs entre GGUF y NF4 antes de plantear RL off-policy con GRPO, concluyendo que el ruido de cuantizacion (0,0920) supera el desplazamiento del propio adaptador (0,00014) en tokens de razonamiento.

## Capacidades

- Generacion de texto con modo de razonamiento (etiquetas think) configurable mediante `--reasoning-effort` (valores soportados: medium y superiores; `low` no esta soportado y cae silenciosamente a `xhigh`).
- Tool calling y function calling nativo, con formato de razonamiento deepseek en llama-server.
- Ejecucion de agentes multi-turno con llamadas a herramientas encadenadas, orientado al harness Odysseus v0.20.19.
- Reduccion de llamadas repetitivas a herramientas: de 2 a 0 en la evaluacion `eval_odysseus_tool_use`.
- Eliminacion de bucles de timeout de 150 segundos en tareas CRUD: de 8 a 0.
- Mejora en la precision de argumentos exactos en llamadas a herramientas: de 54,2% a 65,2%.
- Compatibilidad con bases derivadas sin censura: funciona directamente sobre `OS-Software/Ternary-Bonsai-2.5-27B-Uncensored-Heretic-GGUF` sin reentrenamiento.
- Soporte multilingue: solo ingles.

## Casos de uso

- Agentes de automatizacion CRUD: el adaptador elimina los bucles de timeout de 150 segundos y mejora la ejecucion de tareas CRUD al 91,3%, lo que lo hace adecuado para flujos de creacion, lectura, actualizacion y borrado de registros en entornos donde el modelo base fallaba sistematicamente.
- Asistentes con tool calling en produccion: con 10/10 en el benchmark `eval_ajax_basic_tools` (tanto en esquema como en modo nativo), el modelo puede integrarse en pipelines que requieren invocacion fiable de funciones con argumentos exactos.
- Despliegue en portatiles o equipos de gama media: al caber en una GPU de 8 GB con 1.001 MiB libres a contexto completo de 65.536 tokens, es viable para desarrollo local de agentes sin infraestructura en la nube.
- Agentes de gestion de notas y contactos: el adaptador fue entrenado contra el harness Odysseus, que incluye herramientas como `notes_list` y `contacts_list`; la eliminacion de re-invocaciones repetitivas lo hace adecuado para asistentes personales que gestionan estos dominios.
- Razonamiento multi-paso con presupuesto de contexto amplio: los 65.536 tokens de ventana permiten mantener conversaciones largas con historial de herramientas y resultados intermedios sin truncar.
- Evaluacion y experimentacion con modelos ternarios: el adaptador sirve como caso de estudio reproducible (codigo y scripts publicados en GitHub) para investigar el ajuste fino de modelos cuantizados en precision ternaria.

## Benchmarks y rendimiento

Evaluacion greedy en RTX 3070 de 8 GB, comparando el modelo base (Stock Bonsai 2.5 27B, P0) con el adaptador `c5_v2_r8_ep1_s1337` a escala 0,50:

| Metrica | Base (P0) | Adaptador @ 0,50 | Delta |
|---|---:|---:|---:|
| `eval_ajax_basic_tools` (esquema / nativo) | 10/10 / 10/10 | 10/10 / 10/10 | 0 regresion |
| `eval_odysseus_tool_use` calidad de respuesta | 12/20 | 14/20 | +2 |
| `eval_odysseus_tool_use` llamadas repetitivas | 2 | 0 | -2 (eliminadas) |
| `eval_odysseus_crud` exito de ejecucion | 20/24 (83,3%) | 21/23 (91,3%) | +8,0 pp |
| `eval_odysseus_crud` argumentos exactos | 13/24 (54,2%) | 15/23 (65,2%) | +11,0 pp |
| `eval_odysseus_crud` bucles de timeout de 150 s | 8 | 0 | -8 (eliminados) |
| Fugas visibles de etiquetas think o tokens de control | 0 | 0 | 0 |
| VRAM libre en RTX 3070 de 8 GB (`-c 65536`) | 1.059 MiB | 1.001 MiB | -58 MiB |

Compatibilidad con base Uncensored/Heretic (`OS-Software/Ternary-Bonsai-2.5-27B-Uncensored-Heretic-GGUF`): 10/10 en ajax, 14/20 en calidad de tool use, 0 llamadas repetitivas, 0 bucles de timeout, 0 fugas de etiquetas think, con un ligero trade-off en CRUD multi-turno (19/23 ejecucion, 14/23 argumentos exactos frente a 21/23 y 15/23 sobre PTQ1_0 estandar) y 862 MiB de VRAM libre.

Paridad de logprobs GGUF vs NF4 (escala 0,5, 18 llamadas LLM, 4.406 tokens de rollout):

| Segmento | Tokens | Media \|Δlp\| | p95 \|Δlp\| | KL bruta | KL Schulman k3 | Fuera de [0,8; 1,2] | Top-1 match |
|---|---:|---:|---:|---:|---:|---:|---:|
| Todos los tokens del asistente | 4.406 | 0,0921 | 0,4776 | 0,0529 | 0,0305 | 11,62% | 90,65% |
| Tokens de razonamiento (etiquetas think) | 3.186 | 0,1254 | 0,5924 | 0,0730 | 0,0417 | 15,85% | 87,16% |
| Post-razonamiento (llamadas y respuestas) | 1.220 | 0,0050 | 0,0007 | 0,0005 | 0,0013 | 0,57% | 99,75% |

## Requisitos de hardware

- VRAM estimada: el modelo base ternario ocupa 5,93 GB en disco; el adaptador anade 79,7 MB. Con contexto de 65.536 tokens y KV cache q4_0 en una RTX 3070 de 8 GB quedan 1.001 MiB libres.
- GPU recomendadas: RTX 3070 Laptop de 8 GB (verificado por el autor); cualquier GPU consumer con 8 GB o mas deberia ser suficiente.
- Cabe en GPU consumer: si, con 8 GB de VRAM y contexto completo de 65.536 tokens.
- Opciones de despliegue: llama.cpp / llama-server con el fork de PrismML (`--lora-scaled`, `-fa on`, `-ctk q4_0 -ctv q4_0`, `--kv-mean-center`). vLLM, Ollama y TGI: no disponible en la informacion proporcionada.
- Throughput estimado: aproximadamente 38 tok/s de decodificacion en RTX 3070 Laptop de 8 GB con `-c 65536` y KV q4_0.
- Latencia: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento agente | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Telemachus-2.5-27B-Odysseus (este) | 27B base ternario + LoRA r8 | 65.536 | CRUD 91,3%, 0 timeouts, 0 repetitivas | Apache 2.0 | Hugging Face (153 descargas) |
| Ternary-Bonsai-2.5-27B-PTQ1_0 (base) | 27B ternario | 65.536 | CRUD 83,3%, 8 timeouts, 2 repetitivas | Apache 2.0 | Hugging Face (PrismML) |
| Ternary-Bonsai-2.5-27B-Uncensored-Heretic | 27B ternario | no disponible | CRUD 19/23 con adaptador, 0 timeouts | no disponible | Hugging Face (OS-Software) |

## Limitaciones y advertencias

- Solo soporta ingles; no hay capacidades multilingues declaradas.
- El adaptador esta afinado especificamente para el harness Odysseus v0.20.19; su comportamiento fuera de ese entorno no esta validado.
- `--reasoning-effort low` no esta soportado en el modelo base y cae silenciosamente a `xhigh` (mas de 6.000 tokens de razonamiento), lo que puede disparar el consumo de contexto y la latencia.
- El analisis de paridad GGUF vs NF4 muestra un 15,85% de tokens de razonamiento fuera de la banda de clipping de GRPO en el paso 0, lo que indica que el ajuste fino con RL off-policy sobre esta base ternaria es problematico.
- En la base Uncensored/Heretic el adaptador funciona, pero con un trade-off en CRUD multi-turno (19/23 frente a 21/23 en ejecucion y 14/23 frente a 15/23 en argumentos exactos).
- El repositorio tiene 0 likes y 153 descargas; el ecosistema de validacion externa es muy limitado.
- El recuento de parametros no esta verificado por la plataforma; los datos de tamano proceden de la model card del autor.
- Riesgo de alucinacion y sesgos: no disponible en la informacion proporcionada.

## Enlaces

- Hugging Face: https://huggingface.co/Josh128/Telemachus-2.5-27B-Odysseus
- Modelo base: https://huggingface.co/prism-ml/Ternary-Bonsai-2.5-27B-GGUF
- Repositorio GitHub (codigo, scripts y documentacion): https://github.com/JoshuaTutuianu/Telemachus-2.5-27B-Odysseus
- Harness Odysseus: https://github.com/odysseus-dev/odysseus
- Base Uncensored/Heretic: https://huggingface.co/OS-Software/Ternary-Bonsai-2.5-27B-Uncensored-Heretic-GGUF
