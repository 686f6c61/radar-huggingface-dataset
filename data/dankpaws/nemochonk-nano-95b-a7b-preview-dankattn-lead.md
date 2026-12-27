# Dankpaws/NemoChonk-Nano-95B-A7B-Preview-DankAttn-Lead

## Resumen
NemoChonk-Nano-95B-A7B-Preview-DankAttn-Lead es un adaptador LoRA experimental de 11,7 MiB desarrollado por Dankpaws para el modelo base mistralai/NemoChonk-Nano-95B-A7B-Preview, un MoE de 95.000 millones de parametros totales y 7.000 millones activos. El adaptador esta entrenado especificamente para los turnos de "Lead" u orquestador dentro de flujos de trabajo multiagente de programacion, y esta disenado para cargarse junto a DankAttn Agent v1.0 mediante el servido multi-LoRA de DankAttn, compartiendo ambos un unico pool de prefijos KV/GDP en memoria.

El modelo busca resolver el problema de la toma de decisiones en orquestadores de agentes: cuando actuar directamente frente a delegar, como recuperarse de respuestas deficientes de subagentes y como evitar referencias a interfaces ocultas. Es relevante ahora porque DankAttn incluye soporte nativo para Apple Silicon (Metal 4) y ofrece una via de despliegue local eficiente con decodificacion especulativa.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | LoRA adaptador sobre transformer MoE (modelo base: mistralai/NemoChonk-Nano-95B-A7B-Preview) |
| Parametros totales | 95.000 millones (modelo base); 11,7 MiB de pesos del adaptador |
| Parametros activos | 7.000 millones (modelo base, A7B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el adaptador usa safetensors) |
| Idiomas soportados | no disponibles |
| Licencia | MIT |
| Formato de pesos | safetensors (LoRA: adapter_model.safetensors + adapter_config.json) |

## Arquitectura y entrenamiento
El adaptador se inicializa a partir de Dankpaws/NemoChonk-Nano-95B-A7B-Preview-DankAttn-Agent (v1.0) y se entrena sobre los ultimos 8 bloques del transformer (L32-L39) mas final.readout, lo que suma 13 modulos con rango 32 (rango 64 en el readout). El modelo base es un Mixture of Experts de 95.000 millones de parametros totales con 7.000 millones activos, servido a traves de DankAttn Prime v2 pack con decodificacion especulativa MTP.

El entrenamiento se realizo localmente en una Apple M5 Ultra con DPO de longitud equilibrada combinado con SFT (lr=1.5e-5, beta=2.5, tool_weight=2.5, 2 epocas) sobre 170 pares: 140 pares de preferencia de orquestacion Lead y 30 anclas de calidad v9, con ratio de longitud elegida/rechazada de 0,866. El adaptador recomendado se aplica a escala 1.25 con DANKATTN_NC_LORA_DECODE_ONLY=1.

## Capacidades
- Generacion de texto y razonamiento orientado a la toma de decisiones de orquestacion.
- Tool calling y function calling (tal como declara el autor en las etiquetas).
- Orquestacion multiagente: decisiones de delegacion, recuperacion de subagentes fallidos y anti-bucles.
- Control de alcance acotado (*bounded scope*): evita sobre-alcance de tareas y stalls en decisiones de bajo riesgo.
- Respuestas autocontenidas: evita filtraciones de interfaz oculta (*ghost-UI leaks*), reformulando opciones por texto.
- Calibracion entre actuar y preguntar: actua en tareas seguras y reversibles y pregunta solo ante decisiones genuinas o riesgos reales.
- Soporte multi-LoRA bajo DankAttn: el adaptador se sirve junto a DankAttn Agent v1.0 compartiendo el pool de prefijos KV/GDP.
- Orientado a Apple Silicon (Metal 4) y despliegue local.

## Casos de uso
- Orquestacion de agentes de programacion: como adaptador "Lead", dirige turnos de coordinacion y decide que subagente recibe cada tarea, con un +7,82% frente a Agent v1.0 en la suite de orquestacion Lead (26/36 frente a 24/36).
- Recuperacion de subagentes fallidos: gestiona de forma esceptica respuestas incompletas o incorrectas de workers, con 8/8 en Error Recovery & Anti-Loop y 0 bucles registrados.
- Automatizacion CI/CD con agentes: aplicable a tareas RepoGuard-30 con 30/30 y un 13% mas de rapidez frente a Agent v1.0 (28,9 s frente a 33,2 s).
- Asistentes de programacion con multiples adaptadores: despliegue de Lead y Agent simultaneo via multi-LoRA, con prefijos KV reutilizados (reutilizacion completa de 35.754 tokens en 1,0 ms).
- Workflows en Apple Silicon sin GPU dedicada: ejecucion local en Apple M5 Ultra mediante DankAttn con Metal 4 y decodificacion especulativa MTP.
- Tareas de razonamiento dificil con guardas: Hard Reasoning Guard con 8/12 y 7% mas de rapidez que Agent v1.0.
- Decisiones acotadas en produccion: su diseno de respuestas mas cortas (47,8 caracteres de media, -11%) lo hace adecuado para turnos de coordinacion donde se busca brevedad.

## Benchmarks y rendimiento
Resultados de la puerta final de 212 tareas, ejecutada en Apple M5 Ultra (96 GB) con decodificacion especulativa MTP activada, Prime v2 pack, mismo runtime y flags de decodificacion (scale=1.25, DECODE_ONLY=1):

| Suite / Metrica | Modelo base | Agent v1.0 (@1.0) | Lead v1.0 (@1.25) | Delta |
|---|---:|---:|---:|---:|
| Lead Orchestrator (36 casos) | 18/36 (50,00%) | 24/36 (64,06%) | 26/36 (71,88%) | +7,82% (+2) |
| — No Ghost-UI (4) | 75,0% | 50,0% | 75,0% | +25,0% |
| — Bounded Scope (4) | 0,0% | 25,0% | 50,0% | +25,0% |
| — Decisive Judgment (4) | 0,0% | 50,0% | 75,0% | +25,0% |
| Ghost-UI Leaks | 1 | 1 | 0 | Eliminadas |
| Longitud media respuesta final | 62,8 chars | 53,7 chars | 47,8 chars | -11,0% |
| Error Recovery & Anti-Loop (8) | 8/8 | 8/8 (15,0 s) | 8/8 (14,7 s) | Empate, 0 bucles |
| RepoGuard-30 (30, Linux) | 30/30 | 30/30 (33,2 s) | 30/30 (28,9 s) | Empate, 13% mas rapido |
| Hard Reasoning Guard (12) | 4/12 | 8/12 (98,0 s) | 8/12 (91,4 s, algo 4/4) | Empate, 7% mas rapido |
| Blind Agent Tasks (16) | 13/16 | 14/16 (12,1 s) | 14/16 (10,4 s) | Empate, 14% mas rapido |
| Contract-500 (100/500 llamadas) | 82/100 (439/500) | 93/100 (477/500, 96,0% schema) | 85/100 (471/500, 96,4% schema) | -8 lotes, +0,4% schema, 17% mas rapido |

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible para el modelo base; el adaptador ocupa 11,7 MiB y el par Lead + Agent completo ~24 MiB en memoria.
- GPU recomendadas: Apple M5 Ultra (96 GB) es el entorno de evaluacion declarado por el autor, con soporte Metal 4.
- Aptitud para GPU de consumo: no disponible; dado el soporte declarado de Apple Silicon, el despliegue esta pensado para hardware Apple, no para GPUs NVIDIA de consumo.
- Opciones de despliegue: DankAttn (multi-LoRA con `lora_decode_only = true`) mediante `~/.config/dankattn/dankattn.toml` o variables de entorno `DANKATTN_NC_LORAS` y `DANKATTN_NC_LORA_DECODE_ONLY`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles de forma general; en pruebas hay tiempos parciales (e.g., 35.754 tokens de prompt frio en 6.684,6 ms, reutilizados en 1,0 ms por el siguiente adaptador).

## Comparativa con modelos similares
Comparativa dentro de la misma familia de adaptadores sobre el mismo base NemoChonk-Nano-95B-A7B-Preview:

| Adaptador | Enfoque | Lead Orchestrator (36) | Contract-500 (100) | Longitud media respuesta | Tiempo RepoGuard-30 | Licencia | Disponibilidad |
|---|---|---:|---:|---:|---:|---|---|
| DankAttn Lead v1.0 (@1.25) | Orquestador / Lead | 26/36 (71,88%) | 85/100 | 47,8 chars | 28,9 s | MIT | HF (Dankpaws) |
| DankAttn Agent v1.0 (@1.0) | Worker / subagente | 24/36 (64,06%) | 93/100 | 53,7 chars | 33,2 s | MIT | HF (Dankpaws) |
| Modelo base NemoChonk-Nano-95B-A7B-Preview | Base sin adaptar | 18/36 (50,00%) | 82/100 | 62,8 chars | no disponible | no disponible | HF (mistralai) |

No se dispone de comparativas con modelos de terceros fuera de la familia NemoChonk en la informacion proporcionada.

## Limitaciones y advertencias
- Adaptador experimental: segun el autor, esta ajustado sobre los pesos exactos de NemoChonk y no es transferible a otros modelos.
- Requiere evaluacion a escala 1.25 con DANKATTN_NC_LORA_DECODE_ONLY=1 sobre los ultimos 8 bloques (L32-L39 mas final.readout); otros valores de escala no han sido documentados.
- En cargas de trabajo con lotes densos de 5 llamadas JSON, el adaptador Agent v1.0 obtiene mejores resultados (93/100 frente a 85/100 en Contract-500), por lo que Lead no es la opcion preferida para ese escenario.
- Ausencia de datos sobre idiomas soportados, sesgos, riesgo de alucinacion y longitud de contexto: no disponibles.
- El modelo base y el adaptador estan vinculados a DankAttn y Apple Silicon; no hay constancia de despliegue en otros runtimes.
- El contenido del adaptador es minimo (11,7 MiB) pero depende por completo del pack Prime v2 y del runtime DankAttn; sin ellos no es utilizable.
- Riesgo de alucinacion y sesgos: no disponibles en la informacion proporcionada.

## Enlaces
- Hugging Face: https://huggingface.co/Dankpaws/NemoChonk-Nano-95B-A7B-Preview-DankAttn-Lead
- Adaptador complementario (Agent v1.0): https://huggingface.co/Dankpaws/NemoChonk-Nano-95B-A7B-Preview-DankAttn-Agent
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Checksums declarados en la model card: `089a777d21871e91c9f5237b64ebdfbb0a81a2f561fa731620bbf2316ac31010 adapter_model.safetensors` y `ca759c8536384b5e9fb6baed4938e9d197e12dbd19bc6227db33fe0b0fd439d4 adapter_config.json`
- Documentacion de configuracion de DankAttn: no disponible en la informacion proporcionada.
