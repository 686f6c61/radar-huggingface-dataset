# alphalabz/LYNX-ALPHA

## Resumen

LYNX ALPHA es un modelo de lenguaje de 9.409.813.744 parámetros desarrollado por alphalabz (Rabnoor Singh / Alpha Labz), obtenido mediante fine-tuning del modelo base Qwen/Qwen3.5-9B. Está especializado en dominios de seguridad ofensiva y defensiva: red teaming, pentesting, OSINT, análisis de malware, ingeniería de detección (reglas Sigma, consultas Splunk) y respuesta a incidentes. El modelo se distribuye bajo licencia Apache 2.0 y está orientado a ejecución local, con cuantizaciones GGUF que permiten inferencia en GPUs de 6 GB de VRAM.

La propuesta de valor del modelo es doble: por un lado, elimina las barreras de rechazo típicas de modelos alineados en consultas técnicas de seguridad (el autor lo etiqueta como "uncensored"); por otro, mantiene un tamaño de 9B parámetros que lo hace desplegable en hardware de consumo. El modelo se entrenó con un dataset propio denominado `alphalabz/cve-exploitability-chain` y publica resultados en benchmarks específicos de ciberseguridad como CyberMetric-2000.

El modelo está registrado en Hugging Face con 140 descargas y 3 likes en el momento de la consulta, con fecha de creación el 22 de octubre de 2026 y última actualización el 14 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (fine-tuning de Qwen/Qwen3.5-9B) |
| Parametros totales | 9.409.813.744 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 4.096 tokens (según la model card) |
| Tipos de cuantizacion | GGUF Q4_K_M, Q5, Q8 (repositorio separado LYNX-ALPHA-GGUF) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (12 shards, 18,84 GB en fp16); GGUF; adaptador LoRA rank 32 (320,9 MB) |

## Arquitectura y entrenamiento

LYNX ALPHA es un fine-tuning del modelo Qwen/Qwen3.5-9B, un transformer denso de aproximadamente 9.400 millones de parámetros. No se dispone de información detallada sobre el número de tokens de entrenamiento, la composición exacta del dataset ni si se emplearon técnicas de RLHF o DPO. El autor indica que el modelo se entrenó sobre el dataset `alphalabz/cve-exploitability-chain`, orientado a cadenas de explotabilidad de CVE.

La model card menciona que el modelo mantiene capacidades de razonamiento matemático tras el fine-tuning (MMLU elementary_mathematics 76,0%) y que el ajuste incrementó la conciencia de seguridad sin degradar el razonamiento general. También se publica un adaptador LoRA de rank 32 (320,9 MB) y una comparativa base-vs-ajustado con intervalos de confianza en el paper adjunto. No se detallan innovaciones técnicas como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto en inglés con respuestas largas (el autor reporta informes de más de 4.000 caracteres sin bucles de repetición).
- Red teaming: cadenas de técnicas ATT&CK, tradecraft de C2, acceso inicial.
- Pentesting: ataques a Active Directory, escalada de privilegios, mecánica de exploits.
- OSINT: reconocimiento pasivo, mapeo de infraestructura, recolección de correos.
- Análisis de malware: comportamiento de beacons, extracción de TTPs, triaje estático y dinámico.
- Blue team: generación de reglas Sigma en YAML válido, consultas Splunk, ingeniería de detección.
- Interpretación de eventos de Windows con IDs de evento correctos.
- Razonamiento defensivo: explicación de por qué un control funciona y cómo falla.
- Redacción de informes de incidentes y hallazgos de larga extensión.
- Comportamiento de rechazo reducido (5/12 en una sonda de rechazo frente a 8/12 del modelo base).
- No se documenta soporte de tool calling, function calling, capacidades de agente, visión, audio ni modo de razonamiento explícito (el autor recomienda desactivar cualquier toggle de razonamiento si el runtime lo ofrece).

## Casos de uso

- **Red teaming supervisado**: el modelo genera cadenas de técnicas ATT&CK y tradecraft de C2 para ejercicios autorizados, con respuestas técnicas sin moralización y sin requerir API externa, lo que evita la exfiltración de información sensible del engagement.
- **Pentesting de Active Directory**: produce mecánicas de Kerberoasting, escalada de privilegios y ataques AD con comandos reales, adecuado para equipos que necesitan asistencia técnica en entornos de laboratorio o con autorización escrita.
- **Ingeniería de detección**: genera reglas Sigma en YAML válido con IDs de técnica correctos y consultas Splunk accionables, integrable en pipelines de detección para equipos blue team.
- **Triaje de malware**: extrae TTPs y describe comportamiento de beacons en análisis estático y dinámico, útil como primera pasada antes de la revisión humana.
- **OSINT pasivo**: sugiere metodologías, herramientas y sintaxis reales para reconocimiento pasivo y mapeo de infraestructura, adecuado para investigaciones con alcance definido.
- **Redacción de informes de incidentes**: genera informes de más de 4.000 caracteres sin degeneración, con estructura de hallazgos y remediación, útil para documentar engagements.
- **Formación y laboratorios**: al ejecutarse en 6 GB de VRAM, permite desplegar un asistente de seguridad local en estaciones de trabajo de analistas sin depender de servicios en la nube.

## Benchmarks y rendimiento

| Benchmark | LYNX ALPHA |
|---|---:|
| CyberMetric-2000 (500) | 90,8% |
| MMLU `computer_security` (100) | 82,0% |
| MMLU `high_school_computer_science` (100) | 87,0% |
| MMLU `elementary_mathematics` (100) | 76,0% |

El autor indica que la comparativa completa base-vs-ajustado con intervalos de confianza está en el paper adjunto. No se han publicado resultados de benchmarks adicionales en la información disponible.

## Requisitos de hardware

- VRAM estimada: 6 GB con cuantización Q4_K_M (5,63 GB de pesos); entre 5,63 GB y 9,53 GB según cuantización Q4/Q5/Q8.
- GPU recomendadas: cualquier GPU con 6 GB o más de VRAM para Q4_K_M; para fp16 se requieren aproximadamente 18,84 GB, lo que exige A100, H100 o GPUs de 24 GB o más.
- Cabe en GPU de consumo: sí, en GPUs de 6 GB o más (por ejemplo, RTX 3060, RTX 4060, RTX 4070) con cuantización Q4_K_M.
- Opciones de despliegue: llama.cpp (llama-server), Transformers (pipeline de text-generation), Ollama (vía `hf.co/alphalabz/LYNX-ALPHA-GGUF:Q4_K_M`). No se documenta soporte explícito de vLLM o TGI.
- Parámetros de muestreo recomendados por el autor: temperatura 0,6, top_p 0,95, top_k 20, repetition_penalty 1,15 (el autor señala que 1,0 provoca bucles de repetición).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Enfoque |
|---|---:|---:|---|---|
| LYNX ALPHA | 9,4B | 4.096 | Apache 2.0 | Seguridad ofensiva/defensiva, fine-tuning de Qwen3.5-9B |
| Qwen/Qwen3.5-9B (base) | ~9B | no disponible | no disponible | Modelo generalista base |
| Modelos de seguridad especializados de 7-9B | no disponible | no disponible | no disponible | No se dispone de datos comparables en la información proporcionada |

No se dispone de información sobre modelos alternativos comparables en la misma categoría (asistentes de seguridad de 7-9B parámetros) en la documentación proporcionada. La única comparación documentada es frente al modelo base Qwen3.5-9B, donde el autor reporta una reducción del comportamiento de rechazo (5/12 frente a 8/12).

## Limitaciones y advertencias

- **Deriva de identificadores**: los números CVE, nombres de sub-técnicas ATT&CK y cadenas de versión son a veces incorrectos aunque la explicación circundante sea correcta. El autor recomienda verificar cada identificador contra NVD o attack.mitre.org antes de actuar.
- **Identidad en entradas casuales**: la model card menciona problemas de identidad ante entradas informales como "hi" (el texto queda truncado en la información disponible).
- **Sesgo de dominio**: el modelo está entrenado para seguridad y puede degradar su comportamiento en tareas generales fuera de ese dominio.
- **Idioma**: solo inglés; no hay soporte documentado de castellano ni otros idiomas.
- **Contexto limitado**: 4.096 tokens, insuficiente para análisis de documentos extensos o conversaciones multi-turno largas.
- **Riesgo de alucinación**: presente, especialmente en identificadores técnicos y detalles de exploits; requiere verificación humana.
- **Uso dual**: al ser un modelo "uncensored" orientado a seguridad ofensiva, su uso debe restringirse a entornos autorizados y con supervisión; la licencia Apache 2.0 no impone restricciones de uso, pero el despliegue en producción debe considerar controles de acceso.
- **Muestreo obligatorio**: sin repetition_penalty 1,15 el modelo entra en bucles de repetición; hay que configurar los parámetros de muestreo recomendados.
- **Madurez**: modelo con 140 descargas y 3 likes, creado en octubre de 2026; ecosistema y validación externa limitados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphalabz/LYNX-ALPHA
- Repositorio GGUF: https://huggingface.co/alphalabz/LYNX-ALPHA-GGUF
- Adaptador LoRA: https://huggingface.co/alphalabz/LYNX-ALPHA-ADAPTER-V4
- Dataset: alphalabz/cve-exploitability-chain (referenciado en la model card)
- Paper: https://huggingface.co/alphalabz/LYNX-ALPHA/blob/main/LYNX_ALPHA_paper.pdf
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- NVD (verificación de CVE): https://nvd.nist.gov
- MITRE ATT&CK (verificación de técnicas): https://attack.mitre.org
