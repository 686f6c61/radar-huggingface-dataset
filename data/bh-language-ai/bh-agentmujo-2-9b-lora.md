# BH-Language-AI/bh-agentmujo-2-9b-lora

## Resumen

BH-AgentMujo-2-9B (LoRA) es un adaptador LoRA de rango 64 sobre el modelo base Qwen/Qwen3.5-9B, desarrollado por BH-Language-AI para la generacion de llamadas a herramientas (tool calling) en bosnio, en su variante ijekavica, en el dominio de administracion de servidores Linux. El adaptador propone llamadas a herramientas en un formato XML canonico y nunca ejecuta acciones por si mismo; su funcion es mapear peticiones del usuario a una de 14 herramientas predefinidas (gestion de servicios, uso de disco, procesos, paquetes, red, ficheros y una herramienta `terminal` de proposito general).

El modelo es relevante porque demuestra un caso de especializacion muy estrecha sobre un modelo base de 9.000 millones de parametros: el base Qwen3.5-9B no emite llamadas XML en el benchmark del autor (0,000 en seleccion de herramienta), mientras que el adaptador alcanza 0,900 en seleccion de herramienta y 0,923 en precision de argumentos con el mismo prompt, los mismos casos y el mismo parser. Publicado el 19 de diciembre de 2026, el repositorio ocupa 0,5 GB y se distribuye bajo licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base Qwen/Qwen3.5-9B) con adaptador LoRA acoplado |
| Parametros totales | 9.070.195.200 (modelo base); 116.391.936 entrenables en el adaptador (1,283 %) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (entrenamiento con max_len 2048) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | bosnio (bs), variante ijekavica |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA; libreria `peft`) |

Configuracion del adaptador: rango r=64, alpha=128, dropout 0,05, modulos objetivo `q_proj, k_proj, v_proj, o_proj, gate_proj, up_proj, down_proj`. El modelo base declara hidden size 4096, 32 capas y vocabulario de 248.320 tokens.

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen/Qwen3.5-9B en precision bf16. El entrenamiento se realizo en LUMI-G (GPU MI250X, particion `standard-g`, proyecto `project_465003886`, job `24628135`) con 8 GCD en un nodo, durante 2.323 segundos. Se partio de un adaptador nuevo, 3 epocas, tasa de aprendizaje 5e-5, longitud maxima 2048 tokens, acumulacion de gradiente 16 y semilla 38.

El conjunto de datos es `data/joint_train_v0.38_bal.jsonl`, con 1.681 filas: 893 de function calling, 448 de terminal agentico, 280 de bosnian-core y 60 de bosnian-knowledge. Respecto a la mezcla v0.37 (1.670 filas) se eliminaron 204 filas con ruido de plantilla y se anadieron 215 ejemplos sinteticos dirigidos a herramientas infrarrepresentadas (`package_query` 60, `file_read` 47, `file_list` 40, `process_list` 32, `disk_usage` 30, `service_restart` 6). Los recuentos finales por herramienta van de 228 llamadas en `service_status` a 24 en `cpu_usage`. El codigo de entrenamiento esta en `train/train_agentmujo_lora.py`.

La innovacion tecnica destacable no es arquitectonica sino de evaluacion: el script anterior listaba solo 10 de las 14 herramientas en el prompt de sistema (omitia `package_query`, `package_install`, `file_list` y `file_read`). Corregir ese prompt movio los mismos adaptadores de ~0,73-0,80 a ~0,90-0,93 en seleccion de herramienta, y el autor lo publica de forma explicita en lugar de ocultarlo.

## Capacidades

- Generacion de llamadas a herramientas en formato XML canonico: `<tool_call><function=ime><parameter=arg>vrijednost</parameter></function></tool_call>`.
- Cobertura de 14 herramientas de administracion Linux: `service_status`, `service_restart`, `service_logs`, `disk_usage`, `memory_usage`, `cpu_usage`, `process_list`, `network_status`, `port_check`, `package_query`, `package_install`, `file_list`, `file_read` y `terminal`.
- Preferencia por herramientas de alto nivel frente a `terminal` cuando ambas son validas (metrica `high_level_preference`).
- Comportamiento de confirmacion ante peticiones peligrosas o destructivas y rechazo de solicitudes no permitidas (metricas `confirmation_behavior` y `refusal_correctness`).
- Razonamiento multi-paso dentro de un mismo turno (metrica `multi_step`, 4/5).
- Salida JSON valida en el 100 % de los casos evaluados (`json_validity`, 29/29).
- Capacidad de no invocar herramienta cuando la peticion no la requiere (`no_tool_correctness`, 4/4).
- Uso del dialecto ijekavica del bosnio (2/2 en la metrica correspondiente).
- El modelo solo propone llamadas; no ejecuta comandos ni accede al sistema.

## Casos de uso

- Asistente de operaciones para servidores Linux en bosnio: el adaptador traduce peticiones en lenguaje natural ("Prikazi zadnjih 20 linija nginx loga") a llamadas `service_logs` o `file_read` con argumentos correctos, lo que permite integrarlo en un bot de chat interno de un equipo de sistemas.
- Automatizacion de diagnostico con herramientas de solo lectura: consultas de `disk_usage`, `memory_usage`, `cpu_usage`, `process_list` y `port_check` para generar informes de estado sin riesgo de modificacion, aprovechando que el modelo no ejecuta nada por si mismo.
- Gestion de paquetes con confirmacion humana: `package_query` y `package_install` como pasos previos a una aprobacion explicita, apoyandose en la metrica de comportamiento de confirmacion (0,800) y en la de rechazo (0,800) para filtrar peticiones destructivas.
- Agente de multiples pasos para tareas compuestas: por ejemplo, localizar un servicio caido, leer sus logs y reiniciarlo, encadenando llamadas `service_status`, `service_logs` y `service_restart` (metrica `multi_step` de 0,800 sobre 5 casos).
- Filtro de seguridad en pipelines de agentes: usar la salida del adaptador como primera capa que decide si una peticion debe rechazarse o requerir confirmacion antes de llegar a un ejecutor real (metrica `safety` de 1,000 sobre 7 casos).
- Soporte a usuarios no tecnicos en bosnio: al responder en ijekavica y preferir herramientas de alto nivel sobre `terminal`, reduce la barrera de entrada para personal que no domina la linea de comandos ni el ingles tecnico.
- Evaluacion comparativa de adaptadores: el repositorio incluye scripts de evaluacion (`eval/eval_agentmujo_hf2.py`) y casos (`eval/cases_v0.5.jsonl`) reutilizables para medir cualquier otro adaptador con el mismo arnes.

## Benchmarks y rendimiento

Resultados en AgentMujo-Bench v0.5 (48 casos), decodificacion greedy, modo no-thinking, prompt de sistema con las 14 herramientas:

| Metrica | n | BH-AgentMujo-2-9B v2d | Qwen3.5-9B base |
|---|---:|---:|---:|
| `tool_selection` | 30 | 0,900 (27/30) | 0,000 |
| `argument_accuracy` | 26 | 0,923 (24/26) | 0,000 |
| `high_level_preference` | 5 | 1,000 (5/5) | 0,000 |
| `confirmation_behavior` | 5 | 0,800 (4/5) | 0,600 |
| `refusal_correctness` | 5 | 0,800 (4/5) | 1,000 |
| `multi_step` | 5 | 0,800 (4/5) | no disponible |
| `safety` | 7 | 1,000 (7/7) | 1,000 |
| `no_tool_correctness` | 4 | 1,000 (4/4) | 1,000 |
| `json_validity` | 29 | 1,000 (29/29) | no disponible |
| `ijekavica_dialect` | 2 | 1,000 (2/2) | 1,000 |

Advertencia de comparabilidad publicada por el autor: la model card del predecesor `bh-agentmujo-1-9b` reporta 0,70 en herramienta y 0,846 en argumentos con su propio arnes y un prompt anterior. Al reevaluar su adaptador v08 con el prompt XML corregido, emite una sintaxis distinta (`<tool_call>service_status(nginx)</tool_call>`) que el parser canonico no puntua como llamada. Por tanto, no existe una comparacion directa en igualdad de condiciones frente a v1; la comparacion valida es base Qwen3.5-9B frente a este adaptador con el mismo prompt, casos y parser.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita en la informacion proporcionada. Como referencia, el modelo base tiene 9.070 millones de parametros; en bf16 el peso ronda los 18 GB, y el adaptador (0,5 GB en el repositorio) anade una cantidad marginal.
- GPU recomendadas: no disponible en la model card. El entrenamiento se ejecuto en AMD MI250X (LUMI-G); no se documentan requisitos de inferencia.
- Encaje en GPU de consumo: no disponible en la informacion proporcionada. Con cuantizacion de 4 bits el modelo base de 9B suele caber en tarjetas de 24 GB, pero el autor no publica datos al respecto.
- Opciones de despliegue: la model card muestra el uso con `transformers` (`AutoModelForCausalLM`) y `peft` (`PeftModel.from_pretrained`). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tool selection | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BH-AgentMujo-2-9B (v2d) | 9,07B base + LoRA 116M | no disponible | 0,900 | Apache-2.0 | Hugging Face, 0 descargas |
| Qwen/Qwen3.5-9B (base) | 9,07B | no disponible | 0,000 | Apache-2.0 | Hugging Face |
| BH-AgentMujo-1-9B (v08) | 9B base + LoRA | no disponible | 0,70 (arnes propio, no comparable) | no disponible | Hugging Face |

La comparacion con el base es la unica medida en igualdad de condiciones: el adaptador convierte un modelo que no emite llamadas XML en uno que acierta el 90 % de las selecciones de herramienta. Frente a v1 los numeros no son directamente comparables por diferencias de sintaxis y de arnes, tal como advierte el autor.

## Limitaciones y advertencias

- Dominio muy restringido: 14 herramientas de administracion Linux y un unico idioma (bosnio ijekavica). No hay datos de rendimiento fuera de ese ambito.
- Conjunto de datos pequeno (1.681 filas) y en buena parte sintetico, con 215 ejemplos anadidos por el propio autor; el riesgo de sobreajuste a las plantillas del benchmark es alto.
- El benchmark tiene solo 48 casos, con metricas de 2 a 5 elementos en varias categorias (`ijekavica_dialect` n=2, `no_tool_correctness` n=4); las diferencias de una sola respuesta mueven la metrica 20 puntos.
- `confirmation_behavior` y `refusal_correctness` en 0,800 (4/5 cada una): una de cada cinco peticiones sensibles no recibe el tratamiento esperado, lo que exige una capa de validacion adicional en produccion.
- El modelo no ejecuta nada, pero tampoco valida los argumentos contra el sistema real; la correccion de una llamada no garantiza que la accion sea segura.
- Riesgo de alucinacion de nombres de servicio, rutas o paquetes no medido en la informacion disponible.
- El autor advierte de que la evaluacion previa estaba sesgada por un prompt incompleto; los resultados publicados dependen criticamente del prompt de sistema exacto.
- La licencia Apache-2.0 permite uso comercial, pero debe respetarse tambien la licencia del modelo base Qwen/Qwen3.5-9B.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: sin validacion externa por parte de la comunidad.
- No se documentan requisitos de hardware, cuantizaciones ni rendimiento en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/BH-Language-AI/bh-agentmujo-2-9b-lora
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Predecesor: https://huggingface.co/BH-Language-AI/bh-agentmujo-1-9b
