# bartowski/j4n4_Vex-35B-A3B-CyberAgent-GGUF

## Resumen

Vex-35B-A3B-CyberAgent es un modelo de lenguaje de tipo mezcla de expertos (MoE) con 34.660.610.688 parametros totales, afinado especificamente para tareas de ciberseguridad: auditoria de seguridad, analisis de pentesting, red-team y blue-team, y bucles de agente autonomo con tool calling. El modelo original lo desarrolla j4n4 y deriva de Agents-A1 (arquitectura Qwen3.5-MoE), con un ajuste fino mediante LoRA sobre datasets de ciberseguridad y trayectorias de agente. La ficha que nos ocupa corresponde a la cuantizacion GGUF realizada por bartowski con llama.cpp (release b12843) e imatrix.

El interes practico de esta version reside en que empaqueta un modelo de 35B en ficheros GGUF que van desde 22,32 GB (Q4_K_M) hasta 69,38 GB (bf16), lo que permite ejecutarlo en estaciones de trabajo con GPU de consumo alta o en servidores con una sola GPU profesional. Ademas, el modelo declara soporte multimodal texto-imagen mediante un fichero mmproj separado, y conserva el formato de prompt tipo ChatML con etiquetas think para razonamiento explicito.

Se trata de un modelo marcado como abliterated y uncensored, orientado a entornos controlados de seguridad ofensiva y defensiva, con licencia Apache 2.0. Su ventana de contexto, el numero de parametros activos y los datos de benchmarks no se detallan en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) basada en Qwen3.5-MoE (tag qwen3_5_moe), transformer con capas de atencion estandar |
| Parametros totales | 34.660.610.688 (aproximadamente 35B) |
| Parametros activos | no disponible (el nombre A3B sugiere ~3B activos, pero no se confirma en la informacion) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bf16, Q8_0, Q6_K_L, Q6_K, Q6_K_S, Q5_K_M, Q5_K_S, Q4_K_L, Q4_K_M, IQ4_NL, Q4_1 (lista parcial; el repo incluye mas variantes) |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizado con llama.cpp b12843, con imatrix); pesos originales en safetensors en el modelo base |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura de mezcla de expertos (MoE) heredada de la familia Qwen3.5-MoE, con 34.660.610.688 parametros totales. El sufijo A3B del nombre indica un diseno de pocos parametros activos por token (del orden de 3B), lo que reduce el coste computacional de inferencia frente a un modelo denso del mismo tamano total, aunque este dato no se confirma de forma explicita en la informacion proporcionada. El ajuste fino se realizo mediante LoRA (tag lora) sobre el checkpoint Agents-A1, empleando los datasets Vyber07/cyber-security, cx-cmu/agent_trajectories y NousResearch/hermes-function-calling-v1. No se detalla el numero de tokens de entrenamiento ni si hubo fases de RLHF o DPO.

Como innovaciones destacables, la model card indica que la version GGUF no emplea decodificacion especulativa, que se aplico imatrix durante la cuantizacion para preservar la calidad en precisiones bajas, y que el modelo conserva el modo de razonamiento explicito mediante etiquetas think en el prompt de asistente. El soporte multimodal texto-imagen se activa con un fichero mmproj adicional, no incluido en los pesos principales.

## Capacidades

- Generacion de texto y razonamiento explicito en modo thinking (etiquetas think en el turno del asistente).
- Tool calling y function calling con un formato XML especifico (bloques tool_call y function con parametros tipados), disenado para bucles de agente.
- Razonamiento multi-paso y comportamiento agentico, entrenado con trayectorias de agente (dataset cx-cmu/agent_trajectories).
- Conocimiento especializado en ciberseguridad: auditoria de seguridad, analisis de pentesting, tareas de red-team y blue-team.
- Capacidad multimodal texto-imagen cuando se carga el fichero mmproj correspondiente.
- Multilingue limitado: solo se declara ingles.
- Modelo abliterated y uncensored: no aplica rechazo por defecto en consultas de seguridad ofensiva.

## Casos de uso

- Auditoria de configuraciones y codigo: el modelo puede revisar ficheros de infraestructura, politicas y fragmentos de codigo en busca de malas practicas de seguridad, apoyandose en su ajuste sobre el dataset Vyber07/cyber-security.
- Analisis de resultados de pentesting: interpretar salidas de escaneres y herramientas, priorizar hallazgos y redactar informes tecnicos dentro de un pipeline de evaluacion controlado.
- Agente autonomo de respuesta a incidentes: gracias al entrenamiento en trayectorias de agente y al tool calling en formato XML, puede encadenar llamadas a herramientas (consulta de logs, enriquecimiento de IoCs) en bucles multi-paso.
- Asistente de red-team en laboratorio: generacion de hipotesis de ataque y planes de prueba en entornos aislados, aprovechando que el modelo es uncensored y no bloquea contenido ofensivo.
- Automatizacion de triaje de alertas: clasificacion y resumen de alertas SIEM con contexto largo, integrado via API compatible con endpoints (tag endpoints_compatible).
- Despliegue local en estacion de trabajo: con la cuantizacion Q4_K_M (22,32 GB) puede ejecutarse en una GPU de consumo de gama alta o en CPU con llama.cpp, lo que facilita su uso en entornos air-gapped donde no se permite enviar datos a la nube.
- Generacion de codigo de herramientas de seguridad: el ajuste sobre hermes-function-calling-v1 favorece la produccion de llamadas a funciones bien formadas y scripts de automatizacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (pesos + overhead de contexto): Q4_K_M ~22,3 GB de pesos, con overhead adicional de KV cache; Q5_K_M ~27 GB; Q6_K ~30,7 GB; Q8_0 ~36,9 GB; bf16 ~69,4 GB.
- GPU recomendadas: para Q4_K_M, una RTX 4090 (24 GB) o RTX 3090 (24 GB) es suficiente en la mayoria de configuraciones; para Q6_K y superiores se recomienda A100 40 GB, L40S o H100.
- Cabe en GPU de consumo: si, en cuantizaciones Q4 y Q5 con GPUs de 24 GB; las variantes Q6 y Q8 requieren 32 GB o mas.
- Opciones de despliegue: llama.cpp (version b12843 o superior, usada para la cuantizacion), Ollama, y servidores compatibles con endpoints (tag endpoints_compatible). No se menciona soporte explicito de vLLM o TGI para el formato GGUF.
- Latencia y throughput: no disponibles. Al ser un MoE con pocos parametros activos, se espera un throughput superior al de un modelo denso de 35B, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|
| Vex-35B-A3B-CyberAgent (esta ficha) | 34,66B totales (MoE) | no disponible | Ciberseguridad y agentes | Apache 2.0 | GGUF en HF (bartowski) y safetensors en el modelo base |
| Qwen3.5-MoE (modelo base de la familia) | no disponible | no disponible | Proposito general | no disponible | no disponible |
| Agents-A1 (checkpoint de partida) | no disponible | no disponible | Agentes y tool calling | no disponible | no disponible |

No se dispone de datos de benchmarks ni de especificaciones completas de los modelos comparables en la informacion proporcionada, por lo que la comparacion cuantitativa no es posible.

## Limitaciones y advertencias

- Modelo abliterated y uncensored: no aplica filtros de seguridad por defecto, lo que supone un riesgo elevado si se despliega sin salvaguardas externas o fuera de entornos controlados.
- Riesgo de alucinacion: como cualquier LLM, puede generar comandos, rutas o referencias de vulnerabilidades inexistentes; en ciberseguridad esto puede derivar en acciones erroneas si se ejecuta de forma autonoma.
- Solo se declara soporte de ingles; el rendimiento en castellano no esta garantizado.
- No se especifican la longitud de contexto ni los parametros activos, lo que dificulta el dimensionamiento de despliegues en produccion.
- El uso comercial esta permitido por la licencia Apache 2.0, pero el caracter uncensored puede incumplir politicas de proveedores cloud o de plataformas de despliegue.
- La cuantizacion GGUF con imatrix preserva calidad, pero las variantes Q4 y Q5 pueden degradar el razonamiento multi-paso y la fidelidad del tool calling en comparacion con bf16.
- El soporte multimodal requiere descargar y cargar el fichero mmproj por separado; no esta incluido en los pesos principales.
- El repo ocupa 568,4 GB por la acumulacion de todas las cuantizaciones; conviene descargar solo el fichero necesario.

## Enlaces

- Repositorio GGUF: https://huggingface.co/bartowski/j4n4_Vex-35B-A3B-CyberAgent-GGUF
- Modelo base (safetensors): https://huggingface.co/j4n4/Vex-35B-A3B-CyberAgent
- Fichero Q4_K_M recomendado: https://huggingface.co/bartowski/j4n4_Vex-35B-A3B-CyberAgent-GGUF/blob/main/j4n4_Vex-35B-A3B-CyberAgent-Q4_K_M.gguf
- Release de llama.cpp usado: https://github.com/ggml-org/llama.cpp/releases/tag/b12843
- Dataset de ciberseguridad: https://huggingface.co/datasets/Vyber07/cyber-security
- Dataset de trayectorias de agente: https://huggingface.co/datasets/cx-cmu/agent_trajectories
- Dataset de function calling: https://huggingface.co/datasets/NousResearch/hermes-function-calling-v1
