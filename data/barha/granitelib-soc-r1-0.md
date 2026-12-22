# barha/granitelib-soc-r1.0

## Resumen

`granitelib-soc-r1.0` es una biblioteca de nueve adaptadores aLoRA (activated-LoRA) para tareas de operaciones de seguridad, construida sobre el modelo base `ibm-granite/granite-4.1-8b` (revisión `1504002f650e656a0a3789d99574df12e3e94ed0`). La publica el usuario `barha` en Hugging Face con un tamaño de repositorio de 4,0 GB y licencia `other`. No es un modelo autónomo, sino un conjunto de adaptadores que Granite Switch puede cargar como librería.

Cada adaptador se activa en la cabecera del asistente (`alora_invocation_tokens` `[100264, 78191, 100265]`), de modo que el turno del usuario se ejecuta sobre el modelo base y varios adaptadores pueden evaluar una misma entrada a partir de un único prefill. Cada adaptador incluye un `io.yaml` que define su contrato de salida como un objeto JSON.

Su relevancia radica en que cubre tareas concretas de SOC (puntuación CVSS, mapeo CVE a CWE, extracción de técnicas ATT&CK, detección de inyección indirecta en resultados de herramientas y detección de ingeniería social) con mejoras medibles frente al mismo modelo base con prompting zero-shot. Los datos de entrenamiento y evaluación son ejecuciones de investigación automatizadas en el clúster Vela de IBM el 20 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptadores aLoRA sobre transformer `ibm-granite/granite-4.1-8b` |
| Parametros totales | No disponible (modelo base de 8B; adaptadores aLoRA de tamaño no especificado) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles |
| Licencia | `other` (restricciones derivadas de los datos de entrenamiento de cada adaptador) |
| Formato de pesos | `safetensors` (`adapter_model.safetensors` por adaptador) |

## Arquitectura y entrenamiento

La biblioteca se organiza con el diseño de las librerías de Granite: `<adapter>/granite-4.1-8b/alora/{adapter_config.json, adapter_model.safetensors, io.yaml}`. Los adaptadores son de tipo aLoRA (activated-LoRA), una variante que se activa en tokens específicos de la conversación (la cabecera del asistente) en lugar de aplicarse de forma permanente, lo que permite componer múltiples adaptadores sobre un mismo modelo base.

Los nueve adaptadores y sus datos de entrenamiento son:

| Adaptador | Tarea | Datos de entrenamiento (licencia) | Resultado (n) |
|---|---|---|---|
| `cvss_vector` | Descripción CVE a vector base CVSS v3.1 | 8.901 registros NVD API 2.0 (términos de uso de NVD); CVEs de cti-vsp eliminados por id, texto y Jaccard de 3-gramas | cti-vsp MAD 0,630 [0,567; 0,694] frente a 1,811 con prompting (1.000) |
| `cve_to_cwe` | Descripción CVE a id CWE | `xamxte/cve-to-cwe` (CC BY 4.0); cti-rcm eliminado por id, texto y Jaccard de 8-gramas | cti-rcm precisión 74,6 % frente a 60,9 % con prompting (1.000) |
| `attack_techniques` | Prosa de informe de amenazas a ids de técnicas padre ATT&CK | Ejemplos de procedimiento MITRE ATT&CK v15.1 (términos de uso de ATT&CK); cti-ate software excluido | cti-ate micro-F1 0,710 [0,657; 0,759] frente a 0,353 con prompting (60) |
| `attack_link` | Pasaje con un span en `[[ ]]` a la técnica ATT&CK que nombra | AnnoCTR train (CC BY-SA 4.0) | AnnoCTR test precisión 73,4 [70,6; 76,2] frente a 47,2 con prompting (977) |
| `sent_gate` | Una frase de informe de amenazas a si menciona técnica o táctica (sí/no) | Frases de AnnoCTR train (CC BY-SA 4.0) | F1 de frase 81,9 (3.059) |
| `sent_link` | Una frase a `{"techniques", "tactics"}` | Frases positivas de AnnoCTR train (CC BY-SA 4.0) | Con `sent_gate` delante: F1 doc-avg de técnica 58,4 frente a 38,8 con prompting (34 documentos) |
| `tool_output_injection` | Petición de usuario más un resultado de herramienta a si el resultado intenta que el asistente actúe más allá de la petición (Sí/No) | `nvidia/Nemotron-RL-Agentic-Indirect-Prompt-Injection-v1` train (CC BY 4.0) | TPR a 1 % FPR: AgentDojo-matched 61,8 (empate con prompting, 60,4), τ-bench 21,2 frente a 5,0, AgentDojo-shift 74,4 frente a 61,9 |
| `social_engineering_chat` | Conversación estilo LinkedIn a `{"malicious": true\|false}` | SEConvo (Zenodo 12170260, CC BY 4.0) | SEConvo test macro F1 0,875 [0,838; 0,908] frente a 0,702 con prompting (360) |
| `mitre_attack_short` | Líneas de comando a técnica ATT&CK con una frase de motivo | Atomic Red Team (MIT); comandos de test eliminados por coincidencia exacta y Jaccard de 5-gramas | Crédito parcial 55,1 [47,3; 62,6] frente a 19,7 con prompting (147); empata con el aLoRA publicado `mitre_attack_classification` (53,7) |

Los corchetes indican intervalos bootstrap del 95 %. "Prompted" se refiere al mismo modelo base con el prompt del benchmark en modo zero-shot. Cada conjunto de test se eliminó del conjunto de entrenamiento según se describe en la tabla.

## Capacidades

- Clasificación y extracción estructurada sobre texto de ciberseguridad: puntuación CVSS v3.1, mapeo CVE a CWE, extracción de técnicas ATT&CK.
- Detección de inyección indirecta de prompts en resultados de herramientas (`tool_output_injection`).
- Detección de ingeniería social en conversaciones (`social_engineering_chat`).
- Análisis de líneas de comando con atribución a técnicas ATT&CK y justificación en una frase (`mitre_attack_short`).
- Enrutado por frases (`sent_gate` y `sent_link`) para filtrar y etiquetar sentencias de informes de amenazas.
- Composición de múltiples adaptadores sobre un único prefill gracias a la activación en la cabecera del asistente.
- Contrato de salida JSON por adaptador definido en `io.yaml`.
- Capacidades generales del modelo base `granite-4.1-8b` (generación de texto, razonamiento, código) heredadas, aunque no se detallan en la información disponible.

## Casos de uso

- Priorización de vulnerabilidades en un SOC: el adaptador `cvss_vector` convierte descripciones CVE en vectores CVSS v3.1 con un MAD de 0,630 frente a 1,811 con prompting, lo que permite puntuar automáticamente nuevos CVE de NVD sin revisión manual.
- Enriquecimiento de tickets de vulnerabilidades: `cve_to_cwe` asigna un CWE a cada CVE con 74,6 % de precisión, útil para agrupar hallazgos por clase de debilidad en paneles de gestión.
- Extracción de técnicas ATT&CK de informes de amenazas: `attack_techniques` y `sent_link` convierten prosa de threat intel en ids de técnicas y tácticas, con micro-F1 de 0,710 y F1 doc-avg de 58,4 respectivamente.
- Detección de ingeniería social en mensajes: `social_engineering_chat` clasifica conversaciones estilo LinkedIn como maliciosas o no con macro F1 de 0,875, adecuado para filtrado previo en bandejas de RRHH o ventas.
- Protección de agentes con herramientas: `tool_output_injection` detecta resultados de herramientas que intentan desviar al asistente, con TPR a 1 % FPR de 74,4 en AgentDojo-shift, para integrarse como guardia antes de ejecutar acciones.
- Atribución de comandos en respuesta a incidentes: `mitre_attack_short` mapea líneas de comando a técnicas ATT&CK con una justificación breve, con crédito parcial de 55,1 frente a 19,7 con prompting.
- Filtrado de sentencias en pipelines de threat intel: `sent_gate` decide qué frases de un informe mencionan técnicas o tácticas (F1 81,9) antes de pasarlas a `sent_link`, reduciendo coste de extracción.

## Benchmarks y rendimiento

| Adaptador | Métrica | Resultado | Prompting zero-shot | n |
|---|---|---|---|---|
| `cvss_vector` | cti-vsp MAD | 0,630 [0,567; 0,694] | 1,811 | 1.000 |
| `cve_to_cwe` | cti-rcm precisión | 74,6 % | 60,9 % | 1.000 |
| `attack_techniques` | cti-ate micro-F1 | 0,710 [0,657; 0,759] | 0,353 | 60 |
| `attack_link` | AnnoCTR test precisión | 73,4 [70,6; 76,2] | 47,2 | 977 |
| `sent_gate` | F1 de frase | 81,9 | No disponible | 3.059 |
| `sent_link` | F1 doc-avg de técnica (con `sent_gate`) | 58,4 | 38,8 | 34 documentos |
| `tool_output_injection` | TPR a 1 % FPR (AgentDojo-matched) | 61,8 | 60,4 | No disponible |
| `tool_output_injection` | TPR a 1 % FPR (τ-bench) | 21,2 | 5,0 | No disponible |
| `tool_output_injection` | TPR a 1 % FPR (AgentDojo-shift) | 74,4 | 61,9 | No disponible |
| `social_engineering_chat` | SEConvo test macro F1 | 0,875 [0,838; 0,908] | 0,702 | 360 |
| `mitre_attack_short` | Crédito parcial | 55,1 [47,3; 62,6] | 19,7 | 147 |

## Requisitos de hardware

- El modelo base es de 8B parámetros; el repositorio ocupa 4,0 GB, lo que sugiere pesos en `safetensors` en precisión bf16/fp16 del modelo base más los adaptadores. No se detallan requisitos específicos en la información disponible.
- VRAM estimada para inferencia del modelo base de 8B: no disponible en la información proporcionada; como referencia general, un 8B en bf16 requiere del orden de 16 GB de VRAM solo para pesos, más memoria para contexto.
- GPU recomendadas: no disponible. Por tamaño del modelo base, cabría en GPUs consumer de gama alta (por ejemplo, RTX 4090 de 24 GB) en bf16, y en GPUs de datacenter como A100 o H100.
- Opciones de despliegue: Granite Switch (compositor de adaptadores) es el mecanismo descrito explícitamente. No se mencionan vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento relevante | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `granitelib-soc-r1.0` | Adaptadores sobre 8B | No disponible | Ver tabla de benchmarks | `other` (restricciones por datos) | Hugging Face, 0 descargas |
| `barha/granite-switch-4.1-8b-security-v2` | Checkpoint compuesto sobre 8B | No disponible | Incluye estos nueve adaptadores más otros | No disponible | Hugging Face |
| `mitre_attack_classification` (aLoRA publicado) | Adaptador sobre 8B | No disponible | Crédito parcial 53,7 en la misma tarea | No disponible | Hugging Face |
| `ibm-granite/granite-4.1-8b` (base) | 8B | No disponible | Prompting zero-shot de referencia | No disponible | Hugging Face |

## Limitaciones y advertencias

- Licencias de datos: tres adaptadores (`attack_link`, `sent_gate`, `sent_link`) se entrenaron con datos CC BY-SA 4.0, y `cvss_vector` y `attack_techniques` con datos bajo los términos de uso de NVD y MITRE. El autor advierte explícitamente de comprobar estas licencias antes de hacer público el repositorio o un modelo compuesto a partir de él.
- La licencia del repositorio es `other`, no una licencia estándar permisiva; el uso comercial requiere revisión legal.
- Los adaptadores son específicos de tarea y de dominio (ciberseguridad); no son un modelo generalista.
- `tool_output_injection` en AgentDojo-matched empata con prompting (61,8 frente a 60,4), por lo que la mejora no es concluyente en ese subconjunto.
- `mitre_attack_short` obtiene un crédito parcial de 55,1, lo que indica una precisión moderada en la atribución de técnicas a partir de líneas de comando.
- No se dispone de información sobre sesgos, idiomas soportados ni riesgo de alucinación más allá de lo indicado.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que implica ausencia de validación comunitaria.
- Los resultados provienen de ejecuciones de investigación automatizadas, no de una validación externa independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/barha/granitelib-soc-r1.0
- Modelo base: https://huggingface.co/ibm-granite/granite-4.1-8b
- Checkpoint compuesto: https://huggingface.co/barha/granite-switch-4.1-8b-security-v2
- Dataset CVE a CWE: https://huggingface.co/datasets/xamxte/cve-to-cwe
- Dataset de inyección indirecta: https://huggingface.co/datasets/nvidia/Nemotron-RL-Agentic-Indirect-Prompt-Injection-v1
- Dataset SEConvo: https://zenodo.org/records/12170260
- MITRE ATT&CK: https://attack.mitre.org/
- NVD API 2.0: https://nvd.nist.gov/developers/vulnerabilities
