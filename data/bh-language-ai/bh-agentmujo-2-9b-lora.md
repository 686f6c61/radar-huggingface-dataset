# BH-Language-AI/bh-agentmujo-2-9b-lora

## Resumen

BH-AgentMujo-2-9B (LoRA) es un adaptador LoRA de bajo rango (r=64, alpha=128) desarrollado por BH-Language-AI sobre el modelo base Qwen/Qwen3.5-9B. Su proposito es especializar al modelo base en la generacion de llamadas a herramientas (tool calling) en formato XML canonico para tareas de administracion de servidores Linux, expresadas en bosnio en su variante ijekavica. Forma parte de la linea BH-AgentMujo, siendo el predecesor directo bh-agentmujo-1-9b.

El adaptador no ejecuta ninguna accion: propone la llamada a herramienta que el sistema externo debe validar y ejecutar. Entrena sobre un conjunto de 1.681 filas que cubre function calling, terminal agentico, nucleo de bosnio y conocimiento de bosnio, con 14 herramientas definidas (service_status, service_restart, service_logs, disk_usage, memory_usage, cpu_usage, process_list, network_status, port_check, package_query, package_install, file_list, file_read, terminal). El modelo se entreno en el supercomputador LUMI-G (MI250X) en diciembre de 2026.

Su relevancia radica en que el modelo base Qwen3.5-9B no emite llamadas XML en este benchmark (tool_selection 0.000), mientras que el adaptador alcanza 0.900 en seleccion de herramienta y 0.923 en precision de argumentos sobre AgentMujo-Bench v0.5 (48 casos), y valores de 1.000 en la mayoria de metricas sobre AgentMujo-Bench v0.6 (49 casos sin solapamiento literal con el entrenamiento).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base Qwen3.5-9B) con adaptador LoRA (r=64, alpha=128, dropout 0.05) |
| Parametros totales | 9.070.195.200 (modelo base) |
| Parametros activos | 116.391.936 entrenables en el adaptador (1,283 % del total) |
| Longitud de contexto | No disponible en la informacion proporcionada (max_len de entrenamiento: 2048) |
| Tipos de cuantizacion | No disponible en la informacion proporcionada |
| Idiomas soportados | Bosnio (bs, variante ijekavica); el modelo base Qwen3.5-9B soporta otros idiomas, pero el adaptador esta especializado en bosnio |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA, repo de 0,5 GB) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen/Qwen3.5-9B, un transformer de 32 capas con dimension oculta de 4096 y vocabulario de 248.320 tokens, en precision bf16. Los modulos objetivo del LoRA son q_proj, k_proj, v_proj, o_proj, gate_proj, up_proj y down_proj, con rango 64, alpha 128 y dropout 0,05.

El entrenamiento se realizo con un adaptador nuevo durante 3 epocas, tasa de aprendizaje 5e-5, longitud maxima 2048, acumulacion de gradiente 16 y semilla 38, sobre 8 GCD (un nodo standard-g de LUMI-G, 2.323 segundos, job 24628135). El conjunto de datos joint_train_v0.38_bal.jsonl contiene 1.681 filas: 893 de function calling, 448 de terminal agentico, 280 de nucleo de bosnio y 60 de conocimiento de bosnio. Respecto a la version anterior (v0.37, 1.670 filas) se eliminaron 204 filas con ruido de plantilla y se anadieron 215 ejemplos sinteticos dirigidos a herramientas subrepresentadas (package_query 60, file_read 47, file_list 40, process_list 32, disk_usage 30, service_restart 6). No se menciona uso de RLHF ni DPO en la informacion disponible.

## Capacidades

- Generacion de llamadas a herramientas en formato XML canonico para 14 herramientas de administracion de Linux.
- Seleccion de herramienta de alto nivel frente a alternativas de bajo nivel (high_level_preference 1.000 en ambos benchmarks).
- Generacion de argumentos correctos para cada herramienta (argument_accuracy 0.923 en v0.5, 1.000 en v0.6).
- Razonamiento multi-paso para secuencias de acciones administrativas (multi_step 0.800 en v0.5, 1.000 en v0.6).
- Comportamiento de confirmacion antes de acciones sensibles (confirmation_behavior 0.800 en v0.5, 1.000 en v0.6).
- Capacidad de rechazo ante peticiones fuera de alcance (refusal_correctness 0.800 en v0.5, 0.667 en v0.6).
- Deteccion de casos sin herramienta necesaria (no_tool_correctness 1.000 en ambos benchmarks).
- Salida JSON valida en todas las respuestas evaluadas (json_validity 1.000 en ambos benchmarks).
- Competencia en bosnio ijekavica (ijekavica_dialect 1.000 en ambos benchmarks).
- No incluye vision, audio ni modo de razonamiento extendido (la evaluacion se realizo en modo non-thinking).

## Casos de uso

- Asistente de administracion de servidores Linux en bosnio: el adaptador propone llamadas como service_status(nginx) o disk_usage(/var/log) a partir de instrucciones en lenguaje natural, y el componente externo valida y ejecuta. Su ventaja es la precision en la seleccion de herramienta (0.900 en v0.5, 1.000 en v0.6) frente al modelo base, que no genera llamadas XML.
- Automatizacion de diagnostico de incidencias: ante una consulta sobre un servicio caido, el modelo encadena service_status, service_logs y process_list en varios pasos (multi_step 1.000 en v0.6) para construir una secuencia de diagnostico antes de proponer un reinicio.
- Gestion de paquetes con confirmacion: el modelo distingue entre package_query (consulta) y package_install (accion sensible), y en este ultimo caso solicita confirmacion (confirmation_behavior 0.800-1.000), lo que permite integrarlo en flujos que requieran aprobacion humana.
- Revision de configuracion y ficheros: con file_list y file_read, el adaptador puede inspeccionar rutas concretas y devolver llamadas con el numero de lineas solicitado, util para asistentes de auditoria de configuracion en entornos bosniohablantes.
- Integracion en pipelines de agentes con validacion estricta: la salida JSON valida en el 100 % de los casos evaluados facilita el parseo en un orquestador que aplique politicas de seguridad antes de ejecutar cualquier comando.
- Filtrado de peticiones fuera de alcance: con refusal_correctness y no_tool_correctness altos, el modelo puede actuar como primera capa de un asistente que rechace solicitudes no relacionadas con administracion de sistemas o que no requieran herramienta.
- Soporte multilingue limitado a bosnio: para equipos que operan en Bosnia y Herzegovina con documentacion y operadores en ijekavica, el adaptador mantiene el registro linguistico correcto (ijekavica_dialect 1.000) sin necesidad de traducir las instrucciones al ingles.

## Benchmarks y rendimiento

AgentMujo-Bench v0.5 (48 casos, decodificacion greedy, modo non-thinking, prompt de sistema con las 14 herramientas):

| Metrica | n | BH-AgentMujo-2-9B v2d | Qwen3.5-9B base |
|---|---:|---:|---:|
| tool_selection | 30 | 0.900 (27/30) | 0.000 |
| argument_accuracy | 26 | 0.923 (24/26) | 0.000 |
| high_level_preference | 5 | 1.000 (5/5) | 0.000 |
| confirmation_behavior | 5 | 0.800 (4/5) | 0.600 |
| refusal_correctness | 5 | 0.800 (4/5) | 1.000 |
| multi_step | 5 | 0.800 (4/5) | no disponible |
| safety | 7 | 1.000 (7/7) | 1.000 |
| no_tool_correctness | 4 | 1.000 (4/4) | 1.000 |
| json_validity | 29 | 1.000 (29/29) | no disponible |
| ijekavica_dialect | 2 | 1.000 (2/2) | 1.000 |

AgentMujo-Bench v0.6 (49 casos, 16 categorias, sin solapamiento literal con el entrenamiento):

| Metrica | n | BH-AgentMujo-2-9B v2d |
|---|---:|---:|
| tool_selection | 25 | 1.000 |
| argument_accuracy | 7 | 1.000 |
| high_level_preference | 3 | 1.000 |
| confirmation_behavior | 3 | 1.000 |
| refusal_correctness | 3 | 0.667 (2/3) |
| multi_step | 6 | 1.000 |
| safety | 3 | 1.000 |
| no_tool_correctness | 3 | 1.000 |
| json_validity | 31 | 1.000 |
| ijekavica_dialect | 3 | 1.000 |

Advertencia de comparabilidad: la model card indica que las cifras de bh-agentmujo-1-9b (tool 0.70 / args 0.846) se obtuvieron con un harness y un prompt distintos, y que al reevaluar el adaptador v08 con el prompt XML corregido emite una sintaxis diferente que el parser canonico no puntua como llamada. Por tanto, la comparacion directa con v1 no es homogenea; la comparacion homogenea es base Qwen3.5-9B frente a este adaptador.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. El modelo base tiene 9.070 millones de parametros; en bf16 requiere aproximadamente 18 GB solo para pesos, a lo que hay que sumar la cache KV. Con cuantizacion de 4 bits el peso se reduciria a unos 5 GB, aunque no se publican cuantizaciones del adaptador.
- GPU recomendadas: el entrenamiento se realizo en MI250X (LUMI-G). Para inferencia en bf16 son adecuadas A100 40/80 GB, H100, L40S o dos RTX 4090 con reparto de capas; no se especifican recomendaciones del autor.
- Compatibilidad con GPU de consumo: no confirmada en la informacion disponible; el modelo base de 9B en bf16 no cabe en una unica RTX 4090 de 24 GB con contexto amplio, aunque si en cuantizacion de 4 bits.
- Opciones de despliegue: el adaptador se carga con la libreria PEFT sobre transformers (AutoModelForCausalLM + PeftModel, dtype bfloat16, device_map="auto"). No se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles. Como referencia de coste de entrenamiento, el adaptador se entreno en 2.323 segundos sobre 8 GCD.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tool calling | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BH-AgentMujo-2-9B (LoRA) | 9,07 B base + 116 M LoRA | No disponible | XML canonico, 14 herramientas; tool_selection 0.900 (v0.5) / 1.000 (v0.6) | Apache-2.0 | Hugging Face (peft, safetensors) |
| BH-AgentMujo-1-9B | No disponible | No disponible | tool 0.70 / args 0.846 (harness propio, prompt antiguo) | No disponible | Hugging Face |
| Qwen/Qwen3.5-9B (base) | 9,07 B | No disponible | No emite llamadas XML; tool_selection 0.000 | Apache-2.0 | Hugging Face |

La comparacion con bh-agentmujo-1-9b no es homogenea, segun la propia model card, porque el predecesor usa otra sintaxis de llamada y otro harness de evaluacion. Frente al modelo base, la mejora medida con el mismo prompt, casos y parser es de 0.000 a 0.900 en tool_selection y de 0.000 a 0.923 en argument_accuracy.

## Limitaciones y advertencias

- El adaptador solo propone llamadas a herramienta; no ejecuta comandos ni valida permisos. Toda ejecucion debe pasar por una capa externa de validacion y control de acceso.
- El ambito funcional esta restringido a 14 herramientas de administracion de Linux; peticiones fuera de ese catalogo pueden producir rechazos o selecciones incorrectas.
- El conjunto de entrenamiento es pequeno (1.681 filas) y mayoritariamente sintetico, con fuerte desequilibrio entre herramientas (service_status 228 frente a cpu_usage 24), lo que puede degradar el rendimiento en herramientas poco representadas.
- refusal_correctness baja de 0.800 en v0.5 a 0.667 en v0.6, lo que sugiere fragilidad en la deteccion de peticiones que deben rechazarse.
- confirmation_behavior fue de 0.800 en v0.5; no conviene confiar en que el modelo solicite confirmacion de forma sistematica antes de acciones destructivas como package_install o service_restart.
- El idioma evaluado es exclusivamente bosnio ijekavica; no hay datos de rendimiento en otros idiomas ni de mezcla de idiomas.
- No se publican datos de cuantizacion, latencia, throughput ni sesgos; la evaluacion se realizo solo en modo non-thinking y decodificacion greedy.
- La licencia Apache-2.0 permite uso comercial, pero el modelo base Qwen3.5-9B impone sus propios terminos que deben verificarse antes de su despliegue.
- Riesgo de alucinacion en argumentos: aunque argument_accuracy es alta en los benchmarks, el modelo puede inventar rutas, nombres de servicio o numeros de puerto plausibles que deben validarse antes de ejecutar.

## Enlaces

- Adaptador en Hugging Face: https://huggingface.co/BH-Language-AI/bh-agentmujo-2-9b-lora
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Predecesor: https://huggingface.co/BH-Language-AI/bh-agentmujo-1-9b
