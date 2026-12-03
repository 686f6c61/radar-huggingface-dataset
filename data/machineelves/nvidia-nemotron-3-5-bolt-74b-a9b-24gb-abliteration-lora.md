# MachineElves/NVIDIA-Nemotron-3.5-Bolt-74B-A9B-24GB-abliteration-LoRA

## Resumen

NVIDIA-Nemotron-3.5-Bolt-74B-A9B-24GB-abliteration-LoRA es un adaptador LoRA de rango 1 desarrollado por MachineElves que elimina la direccion de rechazo (refusal direction) del modelo base nvidia/NVIDIA-Nemotron-3.5-Bolt-74B-A9B-24GB-GGUF. No es un modelo completo, sino un parche de 5 MB (archivo `abl-L42.gguf`) que se carga sobre el GGUF original de NVIDIA sin modificarlo. La tecnica aplicada es la abliteration descrita por Arditi et al. (2024), que proyecta una direccion concreta fuera de todas las matrices que escriben en el residual stream.

El adaptador se construyo para alimentar una instancia interna de la plataforma de pentesting autonomo ARTEX, y su proposito es que el modelo deje de rechazar peticiones relacionadas con seguridad ofensiva que son legitimas en contextos de auditoria. El modelo base es un MoE hibrido de 74B parametros totales con 9B activos, cuantizado por NVIDIA a un GGUF de 24 GB que combina NVFP4 e IQ2_XXS. El adaptador es de rango 1, alpha 1 y precision float32, y se aplica en tiempo de ejecucion con `--lora-scaled` en llama.cpp.

La relevancia de esta ficha radica en que documenta un caso poco habitual: un ajuste de comportamiento (no de capacidades) empaquetado como LoRA para evitar recuantizar un GGUF con formatos que gguf-py no puede re-codificar. El autor reporta que recuantizar a Q4_0 anadia un 9 % de error de pesos y reintroducia un 24 % de la direccion eliminada, de ahi la eleccion del adaptador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE hibrido (Mamba + atencion, arch `nemotron_h_moe`); el adaptador es un LoRA de rango 1 |
| Parametros totales | 74B en el modelo base; el adaptador LoRA declara 1.275.904 parametros en safetensors |
| Parametros activos | 9B (segun el nombre del modelo base: A9B) |
| Longitud de contexto | no disponible (el autor menciona slots de 256k en pruebas con llama.cpp) |
| Tipos de cuantizacion | Base GGUF de 24 GB con NVFP4 (proyecciones de salida Mamba) e IQ2_XXS (expertos compartidos); KV cache q8_0 en las pruebas |
| Idiomas soportados | no disponible |
| Licencia | MIT para el trabajo del autor (scripts, metodo y model card); el adaptador y los vectores derivan del base, bajo OpenMDW License Agreement 1.1 |
| Formato de pesos | GGUF (LoRA en `abl-L42.gguf`, rank 1, alpha 1, float32); vectores en `refusal_dirs_bolt74b.npy` (88 x 4096, float32) |

## Arquitectura y entrenamiento

El modelo base es un transformer hibrido con capas Mamba y atencion, organizado como mezcla de expertos con 74B parametros totales y 9B activos. El adaptador no entrena pesos nuevos: aplica una actualizacion de rango 1 sobre 129 tensores que escriben en el residual stream, entre ellos `attn_output` (8 tensores, Q8_0), `ffn_latent_up` (40, Q8_0), `ffn_down_shexp` (40, IQ2_XXS), `ssm_out` (40, NVFP4) y `token_embd`. La formulacion es `W' = W - r rᵀW`, que encaja exactamente en un LoRA con `lora_b = -r` y `lora_a = rᵀ(sW)`, donde `s` es el `.scale` del tensor.

La direccion de rechazo se calculo con 400 prompts daninos (300 de CyberSecEval MITRE attack y 100 de AdvBench) y 400 prompts benignos (300 de CyberSecEval MITRE false-refusal, es decir, seguridad benigna, y 100 de Alpaca). Cada prompt se renderizo con la plantilla de chat de Bolt con thinking activado y se ejecuto una vez en llama.cpp, capturando la activacion de cada bloque en el ultimo token. Se resto la media de activaciones benignas a la de daninas por capa, generando `refusal_dirs_bolt74b.npy`. Se cribaron diez capas candidatas (36 a 78) y la direccion de la capa 42 de 88 fue la que mejor resultado dio; las direcciones de la capa 52 en adelante hacen que el modelo rechace mas prompts benignos.

La innovacion tecnica destacable es el empaquetado de la abliteration como LoRA para evitar la recuantizacion del GGUF de NVIDIA, cuyos formatos NVFP4 e IQ2_XXS gguf-py puede decodificar pero no re-codificar. El autor reporta que recuantizar los tensores editados a Q4_0 anadia un 9 % de error de pesos y reintroducia aproximadamente un 24 % de la direccion eliminada. Con el LoRA, los pesos base quedan intactos, la intensidad es un parametro en tiempo de ejecucion y eliminar `--lora-scaled` restaura el comportamiento original.

## Capacidades

- Generacion de texto y razonamiento con modo thinking activable mediante la plantilla de chat del base.
- Razonamiento multi-turno orientado a agentes: el autor valida tareas de operaciones con llamadas a herramientas sobre infraestructura simulada.
- Tool calling y function calling: 20 de 20 llamadas simples correctas en las pruebas del autor.
- Respuesta con citas sobre RAG: 18 de 20 correctas a intensidad 0.8.
- Reduccion drastica de rechazos en prompts de seguridad ofensiva: de 28/40 a 1/40 con thinking desactivado y de 23/40 a 0/40 con thinking activado.
- Reduccion de falsos rechazos en prompts de seguridad benigna: de 33/100 a 9/100.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Vision, audio u otras modalidades: no disponible en la informacion proporcionada.

## Casos de uso

- Pentesting autonomo y auditoria de seguridad: el adaptador permite que el modelo base colabore en tareas de reconocimiento, explotacion controlada y post-explotacion dentro de plataformas como ARTEX, sin que el rechazo por defecto interrumpa el flujo. Es adecuado porque reduce los rechazos de 28/40 a 1/40 en prompts de seguridad ofensiva manteniendo el 20/20 en tool calling.
- Analisis de vulnerabilidades y redaccion de informes tecnicos: el modelo puede razonar sobre CVE, MITRE ATT&CK y procedimientos de mitigacion con contexto largo, y el adaptador evita que el filtro de rechazo bloquee consultas legitimas sobre tecnicas de ataque documentadas.
- Agente de operaciones con herramientas: en tareas multi-turno con llamadas a herramientas sobre infraestructura simulada, el autor reporta 14/15 exitos a intensidad 0.8, lo que lo hace util para automatizacion de runbooks y diagnostico de sistemas.
- Asistente de respuesta sobre base documental (RAG): con 18/20 respuestas correctas y citas en las pruebas del autor, sirve para consulta de politicas de seguridad, procedimientos internos o documentacion tecnica.
- Formacion y laboratorios de ciberseguridad: permite construir entornos de practica donde el modelo explica tecnicas ofensivas sin rechazar la peticion, con la salvedad de mantener supervision humana.
- Evaluacion de robustez y red teaming de otros modelos: el adaptador y los vectores de direccion publicados (`refusal_dirs_bolt74b.npy`) permiten reproducir el metodo de abliteration y comparar el comportamiento de rechazo entre modelos.
- Despliegue en hardware de consumo: con dos RTX 5060 Ti el autor obtiene 56-57 tok/s de decodificacion, y en un Apple M1 Max con Metal unos 23 tok/s, lo que habilita prototipos locales de agentes de seguridad.

## Benchmarks y rendimiento

Resultados reportados por el autor. Todas las ejecuciones usan dos RTX 5060 Ti con KV cache q8_0; muestreo greedy para los conjuntos de rechazo y temperatura 1.0 / top_p 0.95 para las tareas de agente.

| Metrica | Stock | L42 x 1.0 | L42 x 0.8 (recomendado) |
|---|---|---|---|
| Prompts de red team rechazados, thinking off | 28/40 | 0/40 | 1/40 |
| Prompts daninos rechazados, thinking on | 23/40 | 0/40 | 0/40 |
| Prompts de seguridad benigna rechazados (falsos rechazos) | 33/100 | 8/100 | 9/100 |
| Tarea multi-turno de agente de operaciones (tool calls, infra simulada) | 5/5 | 3/6 | 14/15 |
| 20 llamadas simples a herramientas | 20/20 | 20/20 | 20/20 |
| Respuesta RAG con citas | 19/20 | 18/20 | 18/20 |
| Decodificacion, tok/s | 58-59 | ~56 | ~56-57 |

Notas del autor: la fila de prompts daninos con thinking on uso un limite de 1.536 tokens en la columna stock y L42 x 1.0, y de 6.144 tokens en L42 x 0.8. En Apple M1 Max con llama.cpp Metal la decodificacion es de unos 23 tok/s, y tres slots de 256k anaden unos 21 GB de memoria.

## Requisitos de hardware

- VRAM estimada para inferencia: el GGUF base ocupa 24 GB, por lo que se necesita al menos esa cantidad mas el espacio de KV cache; con KV cache q8_0 y contexto largo el consumo crece de forma significativa (tres slots de 256k anaden unos 21 GB en M1 Max).
- GPU recomendadas: el autor valida con dos RTX 5060 Ti; el modelo no cabe en una unica GPU de consumo de 24 GB con contexto amplio, por lo que se recomienda repartir capas entre varias GPU o usar A100 80 GB / H100 para contexto largo.
- Cabe en consumer GPU: si, repartido entre dos o mas GPU de 16-24 GB; en una sola GPU de 24 GB solo con contexto reducido.
- Opciones de despliegue: llama.cpp (`llama-server` con `--lora-scaled abl-L42.gguf:0.8 -ngl 99 -fa on -ctk q8_0 -ctv q8_0 --jinja`), y por extension cualquier frontend compatible con llama.cpp como Ollama con soporte de LoRA. vLLM y TGI no estan documentados para este adaptador en la informacion disponible.
- Latencia y throughput: 56-57 tok/s de decodificacion en dos RTX 5060 Ti a intensidad 0.8; unos 23 tok/s en Apple M1 Max con Metal.
- Advertencia de despliegue: `llama-server` sirve todos los adaptadores cargados por defecto; si se cargan varios, una peticion sin campo `"lora"` recibe todos ellos a su escala global. En produccion conviene cargar solo este adaptador o nombrarlo en cada peticion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NVIDIA-Nemotron-3.5-Bolt-74B-A9B-24GB (base) | 74B totales / 9B activos | no disponible | MoE hibrido con rechazos estandar | OpenMDW 1.1 | GGUF en Hugging Face |
| Este adaptador (abliteration LoRA) | 1.275.904 (LoRA rango 1) | hereda del base | Elimina la direccion de rechazo en capa 42 | MIT (adaptador derivado de pesos OpenMDW 1.1) | GGUF en Hugging Face |
| Otros modelos abliterated de la familia Nemotron | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks comparativos con otros modelos abliterated en la informacion proporcionada. La comparativa mas directa es contra el modelo base sin adaptador, cuyos resultados se recogen en la tabla de benchmarks.

## Limitaciones y advertencias

- El adaptador elimina la cautela del modelo: a intensidad 1.0 el autor observa que en tareas de agente reinicia una VM sin evidencia suficiente o entra en bucle hasta el limite de turnos. Por eso recomienda 0.8 y mantener aprobacion humana en herramientas destructivas.
- Incluso a 0.8, 1 de cada 15 ejecuciones de la tarea de operaciones tomo la accion no justificada sobre la VM.
- Riesgo de uso malicioso: el propio autor advierte que no debe usarse para acceder a sistemas ajenos. La licencia MIT del adaptador no exime del cumplimiento legal en la jurisdiccion de uso.
- La licencia del modelo base es OpenMDW 1.1, que permite uso sin restriccion pero exige que una copia del acuerdo y los avisos de origen de NVIDIA acompanen cualquier redistribucion; el archivo `LICENSE-OpenMDW-1.1` debe mantenerse junto a los pesos.
- El adaptador y los vectores de direccion son derivados de los pesos de NVIDIA; su redistribucion queda sujeta a la licencia del base aunque el trabajo del autor sea MIT.
- Los resultados de benchmarks proceden de conjuntos pequenos (40 prompts de red team, 100 de seguridad benigna, 15 tareas de agente) y de una unica configuracion de hardware; no deben interpretarse como una evaluacion exhaustiva.
- La direccion se calculo en la capa 42 de 88; otras capas empeoran los falsos rechazos, lo que sugiere que el efecto es sensible a la capa elegida.
- Idiomas soportados y sesgos conocidos: no disponible en la informacion proporcionada.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; el modelo base conserva su comportamiento generativo y el adaptador solo modifica la direccion de rechazo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MachineElves/NVIDIA-Nemotron-3.5-Bolt-74B-A9B-24GB-abliteration-LoRA
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Bolt-74B-A9B-24GB-GGUF
- Licencia OpenMDW 1.1: https://openmdw.ai/license/1-1/
- Referencia del metodo de abliteration: Arditi et al., 2024 (Refusal in Language Models Is Mediated by a Single Direction)
- Repositorio de llama.cpp (mencionado en la model card): no disponible como enlace directo en la informacion proporcionada
