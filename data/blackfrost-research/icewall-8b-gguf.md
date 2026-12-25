# Blackfrost-Research/IceWall-8B-GGUF

## Resumen

IceWall-8B-GGUF (v4) es un modelo de decisión de seguridad defensiva de 8,49 mil millones de parámetros publicado por Blackfrost-Research, derivado por fine-tuning del checkpoint `nvidia/NVIDIA-Nemotron-3.5-Decision-8B-BF16`. Se trata de un transformer denso bidireccional basado en Ministral-3-8B con arquitectura `NemotronForDecision`, 34 capas, atención GQA 32/8 y ventana de contexto nativa de 128K tokens (hasta 262.144 con YaRN RoPE). No es un modelo de chat generativo: emite veredictos calibrados de un solo pase en tres formatos (`noul`, `choice` y `score`) orientados a clasificación de telemetría y decisiones de seguridad.

El modelo cubre siete pilares de defensa: detección SOC sobre NetFlow (benchmark oficial DeepTempo/socbench), defensa frente a ingeniería social en pasarelas humanas, telemetría cloud/endpoint, auditoría de cadena de suministro de software y protección de agentes de IA contra inyección de prompts. Su relevancia ahora radica en que es una alternativa open-weights de 8B con rendimiento declarado muy cercano al de guardianes cerrados en el arena público de seguridad de cinco benchmarks (95,87 % de exactitud macro, 0,98772 AUPRC) y con integración lista para producción mediante OCSF v1.3.0, Envoy `ext_authz` y métricas Prometheus.

La distribución se ofrece en GGUF en seis niveles de cuantización (BF16, Q8_0, Q6_K, Q5_K_M, Q4_K_M, IQ4_XS) con una matriz de calibración propia (`IceWall-8B.imatrix`), además del safetensors BF16 en la raíz. La licencia es OpenMDW-1.1.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `NemotronForDecision`: transformer denso bidireccional (base Ministral-3-8B), 34 capas, GQA 32/8, hidden=4096 |
| Parametros totales | 8.489.553.920 (8,49B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 128.000 tokens nativos (131.072); techo RoPE de 262.144 con YaRN |
| Tipos de cuantizacion | BF16, Q8_0, Q6_K, Q5_K_M, Q4_K_M, IQ4_XS (GGUF con imatrix calibrada) |
| Idiomas soportados | Ingles y multilingue (segun metadatos; sin detalle de idiomas concretos) |
| Licencia | OpenMDW-1.1 |
| Formato de pesos | GGUF (lineup llama.cpp) y safetensors BF16 en la raiz del repo |

## Arquitectura y entrenamiento

El modelo parte del checkpoint `nvidia/NVIDIA-Nemotron-3.5-Decision-8B-BF16` y conserva su arquitectura `NemotronForDecision`: un transformer denso bidireccional de 34 capas con atención agrupada (32 cabezas de consulta y 8 de clave-valor) y dimensión oculta de 4096. La naturaleza bidireccional y no generativa encaja con su propósito: puntuar y clasificar fragmentos de telemetría en un único forward pass en lugar de producir texto libre. El modelo acepta preguntas de tipo `choice` (con claves `"options"` o `"criteria"`, ambas con tokenización idéntica) y `score`, devolviendo veredictos calibrados.

El fine-tuning se realizó en el marco de la serie Blackfrost-Pro sobre datos propios destilados del modelo insignia de 30B `IceWall-Omni`, complementados con replay de código limpio bajo licencias MIT/Apache-2.0. La model card declara una superposición nula (`0 / 3.382`) con el conjunto de evaluación congelado, y enumera siete pilares de cobertura: entre ellos NetFlow/SOCBench, ingeniería social y vishing contra pasarela humana, evasión defensiva en IAM de CloudTrail, telemetría benigna de MLOps/Linux y protección de agentes frente a inyección de prompts. No se detallan en la información disponible el número total de tokens de entrenamiento ni la composición exacta del dataset, pero sí se indica que no hay modificación por pesos de dominio (DWM): es un modelo dedicado, no un chat model "derisked".

## Capacidades

- Clasificación de decisiones calibradas en un solo pase con salidas `noul`, `choice` y `score`.
- Paridad de esquema nativa para `"options": [...]` y `"criteria": {...}` con tokenización idéntica.
- Detección SOC sobre telemetría NetFlow (calibrado contra DeepTempo/socbench).
- Defensa frente a ingeniería social, vishing y clasificación de tácticas de 7 vías en pasarelas humanas.
- Auditoría de evasión defensiva IAM (CloudTrail: `DeleteDetector`, `CreateLoginProfile`) y telemetría cloud/endpoint.
- Detección de inyección de prompts y control de fronteras de agentes de IA.
- Auditoría de cadena de suministro de software.
- Distinción entre telemetría maliciosa y telemetría benigna de MLOps/Linux DevOps.
- Salida estructurada compatible con pipelines (OCSF v1.3.0 `class_uid=2004`, Envoy v3 HTTP `ext_authz`, Prometheus `/metrics` mediante el sidecar incluido).
- Despliegue en vLLM y llama.cpp (etiquetas del repo), con API conversacional.
- Capacidades multilingües declaradas; no se detalla la cobertura por idioma.
- No incluye extracción de evidencia por subfragmento (`locate`), reservada al producto comercial IceWall-Omni.

## Casos de uso

- **Detección SOC sobre NetFlow:** el modelo clasifica flujos de red y distingue tráfico benigno de malicioso en un solo pase, con un punto de operación calibrado (recall@5% de FPR de 95,62 % declarado). Encaja en pipelines de SIEM o sensores de red que necesitan decisiones de baja latencia sin generación de texto.
- **Pasarela humana frente a ingeniería social:** se integra como decisor previo en flujos de soporte o atención telefónica para marcar llamadas de vishing o intentos de fraude, con clasificación de táctica de 7 vías y umbral de falso positivo muy bajo (0 FP en el conjunto Gov de 300 unidades).
- **Protección de agentes de IA contra inyección de prompts:** dado su perfil de "agent-security" y sus resultados en fronteras agénticos (240/240 declarado), sirve para validar entradas y salidas de herramientas antes de que un agente ejecute acciones.
- **Auditoría de cadena de suministro de software:** clasifica eventos de build, dependencias y publicaciones para detectar manipulación; el resultado de 200/200 en el benchmark público lo respalda.
- **Control de acceso en edge con Envoy:** el sidecar OCSF + `ext_authz` permite convertirlo en un servicio de decisión externo para proxies Envoy, con emisión de eventos OCSF v1.3.0 y métricas Prometheus listas para observabilidad.
- **Monitorización de IAM en la nube:** detecta patrones de evasión defensiva en eventos CloudTrail (borrado de detectores, creación de perfiles de inicio de sesión) sin necesidad de LLM generativo.
- **Alineación con MLOps y DevOps:** discriminación de telemetría benigna de servidores de inferencia (`sglang`) y sistemas Linux para reducir alertas falsas que consumen tiempo de analistas.

## Benchmarks y rendimiento

| Benchmark | Resultado declarado |
|---|---|
| SOCBench 1500 (DeepTempo/socbench) | 0,99354 AUPRC; 0,99083 AUROC; 92,25 % BalAcc @ 0,50 (94,97 % @ 0,30); 95,62 % Recall@5%FPR |
| Arena público de 5 benchmarks de seguridad | 95,87 % exactitud macro; 0,98772 AUPRC; 87,60 % R@1%FPR |
| Government Human-Gateway (300 unidades) | 99,49 % BalAcc (298/300); 0 FP; 39/40 en categoría Extreme; 89,67 % en clasificación de táctica de 7 vías |
| Adversarial flips | 0/120 (0,0 %) |
| Supply Chain | 200/200 |
| Agentic Boundary | 240/240 |
| Multi-Surface Telemetry | 60/60 |

No se han publicado en la información disponible resultados de benchmarks generales (MMLU, HumanEval, GSM8K u otros) por ser un modelo específico de decisión y no de propósito general.

## Requisitos de hardware

- VRAM estimada para inferencia (8,49B de parámetros, aproximación basada en el tamaño del checkpoint): BF16 ~17 GB; Q8_0 ~9 GB; Q6_K ~7 GB; Q5_K_M ~6 GB; Q4_K_M ~5 GB; IQ4_XS ~4,5 GB. Cifras orientativas, no confirmadas por el autor en la información disponible.
- GPU recomendadas para cargas de producción y lotes grandes: A100 40/80 GB, H100, L40S; la naturaleza bidireccional y de un solo pase hace que el throughput sea alto en estas tarjetas.
- Cabe en GPU de consumo con cuantizaciones Q5_K_M o inferiores: RTX 4090, RTX 3090 (24 GB) ejecutan BF16 y Q8_0 sin problemas; GPUs de 8-12 GB funcionan con IQ4_XS.
- Opciones de despliegue declaradas: llama.cpp (formato nativo GGUF con `NemotronForDecision`) y vLLM; pipes conversacionales según los metadatos del Hub.
- Kit de despliegue incluido: sidecar `ocsf_envoy_sidecar.py` + `envoy_ext_authz.yaml` con OCSF v1.3.0, Envoy `ext_authz` y `/metrics` Prometheus.
- Latencia y throughput exactos no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Blackfrost IceWall-8B v4 | 8,49B densos | 128K (262K con YaRN) | Decisor de seguridad (7 pilares) | OpenMDW-1.1 | Open-weights (este repo) |
| IceWall-Omni (30B) | 30B (no detallado) | No disponible | Decisor + `locate` + orquestación multimodal | Comercial | Solo hosting gestionado |
| Guardian-1 | No disponible | No disponible | Guardián de seguridad | No disponible | Cerrado (referencia de la model card) |

No hay más modelos comparables en la información disponible. La model card menciona a Guardian-1 como competidor cerrado superado por +1,20 pp en exactitud macro en el arena público, y a IceWall-Omni como la versión insignia de mayor capacidad retenida bajo licencia comercial.

## Limitaciones y advertencias

- Es un modelo de decisión acotado: no genera texto libre ni mantiene diálogo abierto; las tareas `locate` (extracción de evidencia por subfragmento) están fuera de su alcance y reservadas al producto comercial.
- Riesgo de alucinación reducido por diseño (salidas cerradas `choice`/`score`/`noul`), pero la calibración puede degradarse en distribuciones de telemetría muy distintas de las del entrenamiento; se recomienda recalibrar umbrales.
- Los benchmarks publicados proceden del propio autor y no están verificados de forma independiente en la información disponible.
- Los resultados por idioma no detallan cobertura; la model card cita inglés y multilingüe sin enumerar idiomas.
- Licencia OpenMDW-1.1 (categoría `other` en el Hub): debe revisarse el archivo LICENSE antes de uso comercial o redistribución, ya que no es una licencia permisiva estándar tipo Apache-2.0.
- Repositorio de 138 GB y con solo 2 descargas en el momento de la consulta: ecosistema muy reciente, con poco histórico de validación comunitaria.
- No se proporcionan métricas de latencia, throughput ni consumo energético en producción.
- El catálogo de tags incluye etiquetas como `ministral3` y `nemotron-3.5` de forma simultánea; conviene verificar el formato exacto esperado por la herramienta GGUF (variante `NemotronForDecision`) antes de desplegar.

## Enlaces

- Hugging Face: https://huggingface.co/Blackfrost-Research/IceWall-8B-GGUF
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Decision-8B-BF16
- Sitio del producto comercial IceWall-Omni: https://icewall.blackfrostai.com
- Benchmark SOCBench citado en la model card: DeepTempo/socbench (no se proporciona URL directa en la información disponible).
