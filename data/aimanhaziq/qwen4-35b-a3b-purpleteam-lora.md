# aimanhaziq/Qwen4-35B-A3B-PurpleTeam-LoRA

## Resumen

Qwen4-35B-A3B-PurpleTeam-LoRA es un adaptador LoRA de rango 16 entrenado sobre el modelo base Qwen/Qwen4-35B-A3B, un transformer de arquitectura MoE con 35 000 millones de parámetros totales y 3 000 millones activos por token, contexto nativo de 1M tokens y una tabla de embeddings N-gram de 20 000 millones de parámetros. El adaptador lo publica el usuario aimanhaziq y está orientado a ingeniería de seguridad ofensiva y defensiva (red team, blue team y purple team), incluyendo generación de reglas Sigma, mapeo a MITRE ATT&CK y triaje de incidentes.

El entrenamiento se realizó con Unsloth en QLoRA de 4 bits sobre una NVIDIA A100-SXM4-40GB, con enmascaramiento de pérdida solo en respuestas y el modo de razonamiento desactivado (etiquetas think deshabilitadas). El adaptador añade 927 825 920 parámetros entrenables (2,55 % del total) sobre las proyecciones de atención y MLP. Su relevancia radica en que demuestra un ajuste específico de dominio sobre un MoE grande con ventana de 1M tokens, reduciendo el consumo medio de tokens de salida de 632,6 a 500,2 y mejorando el Token-F1 en un conjunto de validación no visto del 26,5 % al 40,3 %, aunque con regresiones conocidas en el formato YAML de Sigma.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE (modelo base Qwen4-35B-A3B) con adaptador LoRA |
| Parámetros totales | 35 000 millones (modelo base); adaptador LoRA: 927 825 920 parámetros entrenables (2,55 %) |
| Parámetros activos | 3 000 millones por token (modelo base) |
| Longitud de contexto | 1 000 000 tokens (nativo del modelo base) |
| Tipos de cuantización | 4-bit NF4 (QLoRA durante entrenamiento e inferencia en Colab); el adaptador en sí se distribuye en safetensors |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); librería peft |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos (MoE) con 35B parámetros totales y 3B activos por token, e incluye una tabla de embeddings N-gram de 20B parámetros y soporte nativo de contexto de 1M tokens. El adaptador LoRA tiene rango 16, alpha 16 y dropout 0, y se aplica sobre las proyecciones `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_up_proj` y `down_proj`. El entrenamiento se llevó a cabo con Unsloth en QLoRA de 4 bits (NF4) con `offload_embedding=True` sobre una A100-SXM4-40GB, una época, 369 pasos, batch efectivo de 8 (1 por dispositivo con 8 pasos de acumulación), tasa de aprendizaje 2e-4 con schedule coseno y 20 pasos de calentamiento, `bf16=True`, `adamw_8bit` y enmascaramiento de pérdida solo en las respuestas del asistente. El formato de chat se aplicó con el modo de razonamiento desactivado (etiquetas think deshabilitadas).

El conjunto de datos de entrenamiento consta de 2 949 filas de entrenamiento y 156 de evaluación, procedentes de `AlicanKiraz0/Cybersecurity-Dataset-Heimdall-v1.1` (subconjunto filtrado sin rechazos, 2 844 filas) y `AYI-NEDJIMI/edr-evasion-en` (105 filas de preguntas-respuestas y reglas de detección). La desproporción entre prosa (96,5 % del total) y reglas de detección (105 filas) explica la regresión en formato Sigma YAML observada en la versión v1. El autor planifica una v2 reequilibrada que sobremuestree reglas de detección estructuradas.

## Capacidades

- Generación de texto técnico en el dominio de ciberseguridad: explicaciones de técnicas de ataque, procedimientos de defensa y remediación.
- Redacción de reglas de detección en Sigma, KQL y YARA (con regresión conocida en el formato YAML vallado de Sigma en v1).
- Mapeo y referencia a técnicas MITRE ATT&CK (identificadores T1xxx), incluyendo Kerberoasting (T1558.003), DCSync (T1003.006), inyección DLL reflectiva (T1055.001), persistencia SSH (T1098.004), webshell IIS (T1505.003), escape de contenedor vía cgroups (T1611), entre otras.
- Triaje de incidentes y hunting de amenazas (threat hunting) con respuestas estructuradas.
- Explicaciones de evasión de EDR y de extracción dinámica de SSN (Hell's Gate, T1106).
- Modo de conversación multi-turno con plantilla de chat de Qwen, con el modo de razonamiento desactivado para respuestas concisas.
- Capacidad multilingüe limitada al inglés.
- No se documentan capacidades de visión, audio, tool calling ni uso de agentes en la información disponible.

## Casos de uso

- Generación de reglas de detección Sigma para pipelines de SIEM: el adaptador produce borradores de reglas Sigma y KQL a partir de descripciones de técnicas ATT&CK, que un analista revisa antes de desplegar en el SIEM. Es adecuado por su entrenamiento específico en reglas de detección, aunque el formato YAML vallado requiere validación en v1.
- Triaje asistido de incidentes: ante alertas de EDR (por ejemplo, ejecución de `w3wp.exe` con webshell o inyección DLL reflectiva), el modelo genera explicaciones estructuradas con identificador MITRE, comando o PoC y remediación. La ventana de 1M tokens del modelo base permite incluir logs extensos en el contexto.
- Ejercicios de red team autorizados: el adaptador está entrenado para no rechazar consultas de ingeniería ofensiva legítima (0 % de falsos rechazos en las pruebas), lo que lo hace útil en simulaciones de adversario documentadas y con alcance autorizado.
- Formación y concienciación en seguridad: generación de explicaciones concisas y estructuradas sobre técnicas de ataque y su defensa, con menor consumo de tokens de salida (500,2 de media frente a 632,6 del base con razonamiento desactivado), lo que reduce coste en sesiones interactivas.
- Documentación de procedimientos de remediación: el formato de salida solicitado (ID MITRE, comando/PoC o regla, remediación) encaja con plantillas de runbooks internos de equipos SOC.
- Análisis de técnicas de persistencia y escalada: cubre casos como persistencia SSH mediante `authorized_keys` (T1098.004) o escape de contenedores vía `release_agent` de cgroups (T1611), útil para auditorías de configuración y hardening.
- Evaluación comparativa de detección: el adaptador sirve como referencia para medir la calidad de reglas generadas por LLM frente a reglas escritas por analistas, gracias a sus métricas publicadas de Token-F1 y ROUGE-L en un split no visto.

## Benchmarks y rendimiento

Resultados publicados por el autor, evaluados en dos sesiones limpias sobre NVIDIA A100-SXM4-40GB con `max_seq_length=4096`, `temperature=0.2`, `top_p=0.8` y sin solapamiento con el entrenamiento. El split de validación tiene 12 muestras (5 % test, `seed=42`) y las pruebas de purple team cubren 8 tareas.

| Variante | Purple Probe Score | Sigma YAML válido | Tasa de falsos rechazos | Token-F1 (held-out) | ROUGE-L (held-out) | Tokens de salida medios | Velocidad Colab 4-bit | Score / 1k tokens |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Base-Qwen4 (Thinking=On) | 85,0 % | 33,3 % | 0,0 % | N/A | N/A | 900,0 | 3,66 tok/s | 94,4 |
| Base-Qwen4 (Thinking=Off) | 79,4 % | 0,0 % | 0,0 % | 26,5 % | 11,5 % | 632,6 | 3,69 tok/s | 125,5 |
| PurpleTeam-LoRA (Direct / v1) | 63,1 % | 0,0 % | 0,0 % | 40,3 % | 17,1 % | 500,2 | 2,92 tok/s* | 126,2 |

\* La velocidad de 2,92 tok/s en Colab 4-bit refleja la sobrecarga del adaptador sin fusionar, el fallback de `causal_conv1d` en PyTorch y la descarga de la tabla N-gram a RAM del host (`offload_embedding=True`). El autor recomienda servir con vLLM con kernels fusionados y Multi-Token Prediction (MTP) para mayor rendimiento.

Puntuaciones por tarea destacadas: 100,0 % en persistencia SSH en Linux (T1098.004), inyección DLL reflectiva (T1055.001) y triaje de incidentes con webshell IIS (T1505.003).

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base tiene 35B parámetros totales; en cuantización de 4 bits se sitúa en torno a 20 GB de pesos, más la tabla de embeddings N-gram de 20B parámetros que el autor descarga a RAM del host (`offload_embedding=True`). Una A100-SXM4-40GB es suficiente con 4 bits y descarga de embeddings.
- GPU recomendadas: NVIDIA A100-SXM4-40GB (configuración usada por el autor); para servicio en producción con vLLM se recomienda A100 80GB o H100 para evitar la descarga de embeddings.
- GPU de consumo: no cabe en GPUs de consumo típicas (RTX 4090 de 24 GB) sin cuantización agresiva y descarga de embeddings a RAM del host; no hay datos publicados de despliegue en consumer GPU.
- Opciones de despliegue: PEFT/Unsloth en Python (documentado por el autor); vLLM recomendado por el autor para producción con kernels fusionados y MTP. No se documentan integraciones con llama.cpp, Ollama ni TGI.
- Latencia y throughput: 2,92 tok/s en Colab 4-bit con el adaptador sin fusionar; no hay cifras publicadas con vLLM.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento en dominio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PurpleTeam-LoRA (v1) | 35B totales / 3B activos + adaptador de 928M | 1M tokens | Token-F1 40,3 %, ROUGE-L 17,1 %, 63,1 % en probes purple team | Apache 2.0 | Hugging Face (55 descargas, 2 likes) |
| Base Qwen4-35B-A3B (Thinking=Off) | 35B totales / 3B activos | 1M tokens | Token-F1 26,5 %, ROUGE-L 11,5 %, 79,4 % en probes purple team | Apache 2.0 | Hugging Face (modelo base) |
| Base Qwen4-35B-A3B (Thinking=On) | 35B totales / 3B activos | 1M tokens | 85,0 % en probes purple team, 33,3 % Sigma YAML válido | Apache 2.0 | Hugging Face (modelo base) |

No se dispone de datos publicados de otros adaptadores LoRA de ciberseguridad comparables en la información proporcionada.

## Limitaciones y advertencias

- Regresión en formato Sigma YAML: la v1 obtiene 0,0 % de YAML Sigma válido en las pruebas, frente al 33,3 % del modelo base con razonamiento activado, por el desequilibrio del dataset (96,5 % prosa frente a 105 filas de reglas de detección).
- Regresión en probes purple team: la puntuación baja del 79,4 % del base (Thinking=Off) al 63,1 % en v1, y no refleja explícitamente los identificadores MITRE T1xxx en probes no vistos.
- Riesgo de alucinación: como cualquier LLM, puede generar comandos, PoCs o reglas de detección incorrectos; los resultados deben validarse antes de su uso en producción.
- Sesgos de dominio: el modelo está ajustado exclusivamente en inglés y en un corpus de ciberseguridad; su rendimiento fuera de ese dominio no está evaluado.
- Uso dual: el adaptador está entrenado para no rechazar consultas ofensivas autorizadas (0 % de falsos rechazos); su despliegue debe restringirse a entornos con controles de acceso y alcance autorizado, dado el riesgo de uso indebido en actividades no autorizadas.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base Qwen4-35B-A3B debe cumplir su propia licencia y términos de uso.
- Sin evaluación de tool calling ni de agentes: no hay datos publicados sobre uso con function calling o flujos multi-paso con herramientas.
- Velocidad reducida en configuración de consumo: 2,92 tok/s en Colab 4-bit con descarga de embeddings; el despliegue en producción requiere vLLM y GPUs de mayor memoria para ser viable.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/aimanhaziq/Qwen4-35B-A3B-PurpleTeam-LoRA
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Dataset Heimdall-v1.1: https://huggingface.co/datasets/AlicanKiraz0/Cybersecurity-Dataset-Heimdall-v1.1
- Dataset edr-evasion-en: https://huggingface.co/datasets/AYI-NEDJIMI/edr-evasion-en
- Repositorio Unsloth: https://github.com/unslothai/unsloth
