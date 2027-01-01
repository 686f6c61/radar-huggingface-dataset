# howlkied/securebound-qwen4-35b-a3b-adapters

## Resumen

SecureBound — Qwen4-35B-A3B appliance adapters es un conjunto de 8 adaptadores LoRA (uno base, `house`, y siete especializados en tareas de operaciones de seguridad) publicados por el usuario `howlkied` sobre el modelo base Qwen/Qwen4-35B-A3B. Su objetivo es convertir un modelo de lenguaje general de arquitectura MoE de 35B parámetros en un asistente de seguridad on-premise orientado a pymes, capaz de hacer triaje de alertas de Wazuh y Suricata, redactar reglas de detección, priorizar vulnerabilidades, generar planes de remediación y producir informes semanales.

El proyecto es la parte "modelo" de un appliance SecureBound que ejecuta localmente Wazuh, Suricata, nmap, Nuclei y Greenbone/OpenVAS; un router determinista selecciona el adaptador adecuado para cada tarea. Cada adaptador está entrenado con LoRA de rango 16 sobre las proyecciones de atención del modelo base, congelando el resto de pesos, y se distribuye tanto en formato PEFT (`safetensors`) como en GGUF LoRA para `llama.cpp`.

El interés actual radica en el enfoque de "especialización por contrato de salida": los adaptadores están entrenados para producir JSON estricto (triaje, hallazgos, remediaciones) o prosa breve con citas de evidencia, y la evaluación reportada por el autor muestra una tasa de validez estructural muy alta (JSON válido en 50/50 y 30/30 en los adaptadores de triaje, frente a 5/50 y 7/30 del base). El repo ocupa 0.2 GB y no registra descargas ni likes en el momento de la consulta.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Adaptadores LoRA sobre modelo base MoE (Qwen/Qwen4-35B-A3B) |
| Parámetros totales | 3.44M por adaptador (0.04% del base); base no disponible en la información |
| Parámetros activos | No disponible |
| Longitud de contexto | 4096 tokens en el ejemplo de despliegue con llama.cpp |
| Tipos de cuantización | GGUF `UD-Q4_K_XL` (base) y LoRA `q8_0`; PEFT `safetensors` en fp16/bf16 |
| Idiomas soportados | No disponible (la model card mentiona inglés para el adaptador `house`) |
| Licencia | Apache-2.0 (base Qwen4-35B-A3B también Apache-2.0) |
| Formato de pesos | `safetensors` (PEFT), GGUF (llama.cpp LoRA q8_0) |
| Librería | peft / Unsloth |
| Tamaño del repo | 0.2 GB |
| Hiperparámetros LoRA | r=16, α=32, dropout 0, solo `q_proj, k_proj, v_proj, o_proj` |
| Modo de razonamiento | Desactivado (`enable_thinking=false` / reasoning effort off) |

## Arquitectura y entrenamiento

Cada adaptador es un LoRA de rango 16 y α=32 con dropout 0 aplicado únicamente a las proyecciones de atención (`q_proj`, `k_proj`, `v_proj`, `o_proj`). Los pesos de expertos, router, embeddings y tablas PLE (engram) permanecen congelados, lo que resulta en 3.44M de parámetros entrenables por adaptador (0.04% del modelo base). El entrenamiento se realizó con Unsloth en modo "GGUF-direct LoRA" sobre el GGUF empaquetado, sin conversión previa a BF16, con offload de 30/40 capas y streaming del engram desde RAM/SSD.

El ajuste usó `adamw_torch`, lr 2e-4, batch efectivo 4, longitud de secuencia 1024 (2048 para `asset-vuln`), durante 2–4 épocas, sobre 2× RTX 3060 de 12 GB (un adaptador por GPU, pico de 9–10.4 GB de VRAM). Los datos de entrenamiento son sintéticos: registros de Wazuh, Suricata, Nuclei, OpenVAS y nmap generados con un LLM profesor (DeepSeek V4.1 Flash, sin modo thinking) más un corpus anterior de era 7B. No se usaron datos de clientes. Las plantillas de Nuclei se validaron con `nuclei -validate` y las reglas XML de Wazuh y de Suricata pasaron comprobación sintáctica.

Los siete adaptadores especializados son: `wazuh-triage` (675/50 ejemplos), `suricata-triage` (320/30), `detection-writer` (530/45), `asset-vuln` (1518/77), `remediation-writer` (180/20), `report-writer` (420/35) y `askme` (330/20). El adaptador `house` (180/20) actúa como capa de voz siempre activa con inglés sencillo para pymes, cita de evidencia exacta, abstención cuando faltan datos, salida JSON solo si se solicita y tratamiento del texto de logs como datos no confiables.

## Capacidades

- Triaje de alertas de Wazuh (JSON de alerta + hallazgo de cumplimiento SCA/CIS) con salida JSON estructurada: severidad, descripción, juicio de falso positivo, tácticas MITRE, acción y explicación de cumplimiento.
- Triaje de alertas de Suricata (eve.json) con explicación, probabilidad de falso positivo y recomendaciones de ajuste o ignorado.
- Generación de reglas de detección: XML de Wazuh, firmas de Suricata y plantillas YAML de Nuclei validadas con `nuclei -validate`.
- Priorización de vulnerabilidades: unificación de salidas de nmap, Nuclei y OpenVAS en una lista de hallazgos con ranking de remediación por host.
- Redacción de planes de remediación en inglés sencillo: riesgo, urgencia, responsable, pasos de corrección, verificación y alternativas si hay bloqueo.
- Redacción de informes semanales: Executive Summary, Risk Assessment, Findings y Remediation Plan en prosa.
- Chat contextualizado sobre el appliance (`askme`), anclado en un índice local.
- Cumplimiento de contratos de salida: JSON válido con claves exactas cuando se solicita, y abstención explícita cuando falta evidencia.
- Tratamiento de texto de logs como datos no confiables (defensa frente a inyección de prompts en logs).
- Capacidad multilingüe: no disponible (los datos y ejemplos del adaptador `house` están en inglés).

## Casos de uso

- Triaje automatizado de alertas en un SOC de pyme: el adaptador `wazuh-triage` recibe el JSON de alerta y el hallazgo de cumplimiento y devuelve un triaje JSON con severidad, MITRE y acción recomendada; en la evaluación del autor produce JSON válido con claves exactas en 50/50 casos frente a 5/50 del modelo base, lo que permite integrarlo directamente en pipelines de ticketing.
- Redacción de reglas de detección bajo demanda: el adaptador `detection-writer` convierte una petición de detección en XML de Wazuh, firma de Suricata o plantilla de Nuclei; 45/45 salidas fueron JSON válido, 42/45 con claves de esquema y 41/45 validadas por el motor, lo que reduce el trabajo manual en un equipo pequeño sin ingenieros de detección dedicados.
- Priorización de vulnerabilidades por host: con `asset-vuln`, las salidas de nmap, Nuclei y OpenVAS se unifican en una lista de hallazgos con ranking de remediación; 31/32 salidas JSON válidas en la evaluación, útil para decidir qué parchear primero en inventarios de pymes.
- Generación de planes de remediación para personal no técnico: `remediation-writer` transforma un hallazgo en riesgo, urgencia, responsable, pasos de corrección y verificación en inglés sencillo; 20/20 JSON válidos con claves, pensado para entregar al cliente final o a un proveedor de TI externo.
- Informes semanales de seguridad: `report-writer` toma hechos semanales y redacta Executive Summary, Risk Assessment, Findings y Remediation Plan; con una longitud media de 899 caracteres frente a 2431 del base, produce documentos más concisos y estructurados.
- Chat operativo sobre el appliance: `askme` responde preguntas del operador sobre el historial del box, anclado en un índice local, con respuestas medias de 231 caracteres frente a 1400 del base, evitando divagaciones.
- Ajuste de firmas de IDS: `suricata-triage` explica el eve.json, estima probabilidad de falso positivo y sugiere tuning o reglas de ignorado; 30/30 JSON válidos frente a 7/30 del base.
- Asistente de voz para operadores pyme: el adaptador `house` aplica estilo directo, cita de evidencia y clasificación de acciones en `do now / schedule / monitor / ignore`, diseñado para ejecutarse debajo de los adaptadores de tarea cuando el runtime admite dos LoRA.

## Benchmarks y rendimiento

La model card reporta una evaluación por pares ciega sobre conjuntos de holdout, utilizando DeepSeek V4.1 Flash como juez, con orden A/B aleatorizado y puntuación 1–5 frente a una respuesta de referencia. Los resultados son los siguientes:

| Adaptador | Victorias LoRA | Victorias base | Puntuación media LoRA / base | Estructural |
|---|---|---|---|---|
| `house` | 19 | 1 | 4.20 / 2.70 | 686 vs 1454 caracteres |
| `detection-writer` | 45 | 0 | 4.11 / 2.67 | 45/45 JSON válido (base 3/45); 42/45 claves; 41/45 validado por motor |
| `wazuh-triage` | 50 | 0 | 4.52 / 2.78 | 50/50 JSON válido con claves exactas (base 5/50) |
| `suricata-triage` | 30 | 0 | 4.47 / 2.47 | 30/30 JSON válido con claves exactas (base 7/30) |
| `asset-vuln` | 32 | 0 | 4.12 / 2.47 | 31/32 JSON válido (base 1/32) |
| `remediation-writer` | 20 | 0 | 4.70 / 2.85 | 20/20 JSON válido con claves (base 4/20) |
| `report-writer` | 31 | 4 | 3.89 / 3.03 | prosa; 899 vs 2431 caracteres |
| `askme` | 19 | 1 | 4.55 / 3.05 | prosa; 231 vs 1400 caracteres |

Total agregado: 246–6 (97.6%) sobre 252 ítems de holdout evaluados. El desglose completo está en `results/SUMMARY.md` del repositorio. No se han publicado resultados de benchmarks académicos (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma directa. El ejemplo de despliegue de la model card describe una disposición de referencia de una GPU de 24 GB de VRAM más 32 GB de RAM del sistema, con `-cmoe` para mantener los pesos de expertos MoE en RAM del sistema.
- El propio entrenamiento de los adaptadores se realizó en 2× RTX 3060 de 12 GB con un pico de 9–10.4 GB de VRAM por adaptador, entrenando sobre el GGUF empaquetado con offload de 30/40 capas.
- GPU recomendadas: no se especifican modelos concretos en la documentación; la referencia es una GPU de 24 GB de VRAM (perfil RTX 4090 / A5000 / L4 24 GB) más 32 GB de RAM. No se indica soporte en GPUs de 12 GB en inferencia completa.
- Despliegue: `llama.cpp` (recomendado, build con soporte Qwen4, `qwen4exp`) con `llama-server`, `--lora` para cargar el adaptador GGUF y `--ple` para el segundo shard del base; también Unsloth/PEFT con `FastLanguageModel.from_pretrained(..., gguf_packed=True, offload_layers="auto")`.
- Parámetros de ejecución del ejemplo: `-c 4096 -ngl 99 -cmoe -fa on --jinja --port 8080` y `chat_template_kwargs` con `enable_thinking: false` en la llamada a `/v1/chat/completions`.
- Latencia y throughput: no disponibles.
- No se recomienda cargar varios adaptadores de tarea simultáneamente; el adaptador `house` puede situarse debajo de un adaptador de tarea solo si el runtime soporta dos LoRA.

## Comparativa con modelos similares

No se han publicado comparativas directas en la información disponible. Como referencia de la categoría, se compara con el modelo base sobre el que se construye y con la familia de adaptadores del propio proyecto:

| Modelo / adaptador | Parámetros | Contexto | Rendimiento (evaluación del autor) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SecureBound Qwen4-35B-A3B (adaptadores) | 3.44M LoRA por adaptador sobre base MoE 35B | 4096 en ejemplo de despliegue | 97.6% de victorias en 252 ítems de holdout | Apache-2.0 | Hugging Face (peft/GGUF) |
| Qwen/Qwen4-35B-A3B (base) | 35B tótales (activos no disponibles) | No disponible | 6/252 victorias frente a los adaptadores | Apache-2.0 | Hugging Face |
| Adaptador `house` | 3.44M LoRA | No disponible | 19/20 victorias vs base; 4.20 vs 2.70 | Apache-2.0 | Incluido en el repo |
| Adaptador `detection-writer` | 3.44M LoRA | No disponible | 45/45 victorias vs base; 41/45 validado por motor | Apache-2.0 | Incluido en el repo |

Otros modelos comparables de la misma categoría (asistentes de seguridad especializados) no se han identificado en la información disponible.

## Limitaciones y advertencias

- Los datos de entrenamiento son sintéticos (generados por un LLM profesor) más un corpus anterior de era 7B; no se usaron datos de clientes, por lo que el rendimiento en entornos reales de producción no está validado en la información disponible.
- La evaluación se realizó con un juez LLM (DeepSeek V4.1 Flash) y conjuntos de holdout pequeños (20–77 ítems por adaptador); no es una evaluación humana ni una benchmark independiente.
- El conteo de parámetros está sin verificar por la plataforma y no debe usarse para inferir el tamaño de los pesos ni la VRAM necesaria.
- Los adaptadores fueron entrenados con el modo thinking desactivado; si se llama con el template por defecto de Qwen4 (`reasoning_effort=high`), el prompt deja de coincidir con el formato de entrenamiento y el rendimiento puede degradarse. Es obligatorio pasar `enable_thinking: false`.
- No se recomienda cargar varios adaptadores de tarea a la vez, ya que cada uno está entrenado para un contrato de salida distinto y pueden interferir entre sí.
- El adaptador `house` está redactado para inglés sencillo orientado a pymes; no hay soporte multilingüe documentado.
- Riesgo de alucinación: no cuantificado en la información disponible; el adaptador `house` está diseñado para abstenerse cuando faltan datos y citar evidencia exacta, pero no hay métricas de tasa de alucinación publicadas.
- Sesgos conocidos: no disponibles.
- La licencia Apache-2.0 permite uso comercial, pero la responsabilidad sobre la exactitud de reglas de detección y planes de remediación generados recae en el operador; las plantillas de Nuclei se validaron con `nuclei -validate`, pero las reglas XML de Wazuh y Suricata solo con comprobación sintáctica.
- El despliegue requiere un build de `llama.cpp` con soporte Qwen4 (`qwen4exp`), lo que puede limitar la portabilidad a versiones estables del ecosistema.
- El repositorio no registra descargas ni likes en el momento de la consulta; no hay evidencia de adopción comunitaria.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/howlkied/securebound-qwen4-35b-a3b-adapters
- Modelo base Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- `llama.cpp`: https://github.com/ggml-org/llama.cpp
- Resultados detallados: `results/SUMMARY.md` (dentro del repositorio)
- Papers, blogs, demos y otros enlaces: no disponibles en la información proporcionada.
