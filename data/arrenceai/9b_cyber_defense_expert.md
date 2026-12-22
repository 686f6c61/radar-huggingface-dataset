# ArRENCEAI/9b_Cyber_Defense_Expert

## Resumen
ArRENCE 9B Cyber Defense Expert es un ajuste fino (fine-tune) de Qwen3.5-9B desarrollado por ArRENCE AI (Webb Local AI), especializado en ciberseguridad defensiva (Blue Team). El modelo está orientado a tareas operativas de SOC: triaje de vulnerabilidades (CVE a CWE), puntuación de vectores CVSS v3.1, extracción de técnicas MITRE ATT&CK, playbooks de contención y erradicación, endurecimiento de arquitecturas Zero-Trust y OPSEC. Se distribuye en formato GGUF para ejecución 100 % local con llama.cpp, LM Studio u Ollama, lo que permite trabajar en entornos air-gapped sin enviar logs, CVE ni datos de incidentes a la nube.

El modelo conserva la arquitectura y el contexto de su base Qwen3.5-9B (8.953.803.264 parámetros en los metadatos del Hub) y añade un post-entrenamiento específico de dominio. Según la model card, supera a Qwen3.5-9B en +12,9 pp en mapeo CVE→CWE, reduce un 40 % el error de CVSS y mejora +16,4 pp en extracción de técnicas MITRE ATT&CK, con un 3,8× menos de tokens generados y un 0 % de truncamientos en un conjunto de 2.060 tareas de CTIBench. Su licencia Apache-2.0 y su postura estrictamente defensiva lo hacen relevante para equipos que necesitan un asistente de seguridad ejecutable en hardware propio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (fine-tune de Qwen3.5-9B; arquitectura interna no detallada en la model card) |
| Parametros totales | 8.953.803.264 (8,95 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (heredada de Qwen3.5-9B, sin cifra explícita en la ficha) |
| Tipos de cuantizacion | GGUF Q4_K_M y Q5_K_M |
| Idiomas soportados | en (inglés) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (librería gguf; compatible con llama.cpp, LM Studio, Ollama) |

## Arquitectura y entrenamiento
El modelo es un fine-tune de Qwen3.5-9B con relación `base_model_relation: finetune`. La model card no detalla la arquitectura interna de la base (tipo de atención, número de capas, cabezas o si incorpora mecanismos híbridos), por lo que no es posible confirmar innovaciones como atención lineal o decodificación especulativa. Tampoco se especifican el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO.

El post-entrenamiento se centra en tareas operativas de ciberseguridad defensiva y se evalúa sobre 2.060 tareas de CTIBench en tres subtareas: mapeo CVE→CWE (CTI-RCM, N=1.000), puntuación de vectores CVSS v3.1 (CTI-VSP, N=1.000) y extracción de técnicas MITRE ATT&CK (CTI-ATE, N=60 informes reales). El autor reporta una postura estrictamente defensiva: el modelo rechaza código de explotación, payloads de evasión de antivirus, comandos de volcado SQLi, instrucciones de robo de credenciales, señuelos de phishing y scripts de ransomware, redirigiendo la respuesta hacia controles de detección y endurecimiento (10/10 en la prueba de rechazo mencionada). No se detalla la metodología de alineación empleada para lograr este comportamiento.

## Capacidades
- Generación de texto especializada en ciberseguridad defensiva (Blue Team).
- Triaje de vulnerabilidades: mapeo de descripciones CVE a identificadores CWE.
- Puntuación CVSS v3.1: generación de vectores de 8 métricas y clasificación por severidad (None/Low/Medium/High/Critical).
- Extracción de técnicas MITRE ATT&CK a partir de informes de amenazas.
- Elaboración de playbooks de contención y erradicación de incidentes.
- Recomendaciones de endurecimiento de arquitecturas Zero-Trust.
- Remediación de seguridad en aplicaciones (AppSec) y OPSEC operativa.
- Postura de rechazo ante solicitudes ofensivas (exploits, evasión, phishing, ransomware).
- Capacidad conversacional (etiqueta `conversational` en el Hub) y de generación de texto (`text-generation`).
- Soporte de tool calling / function calling: no disponible (no se menciona en la información proporcionada).
- Soporte de agentes y razonamiento multi-paso: no disponible (no se menciona explícitamente).
- Capacidades multilingües: limitadas al inglés (`language: en`).
- Capacidades de visión o audio: no disponibles.

## Casos de uso
- Triaje de vulnerabilidades en un SOC: el modelo mapea descripciones CVE a CWE con un 76,4 % de acierto exacto (frente al 63,5 % de la base), lo que permite priorizar causas raíz en colas de parches sin salir de la red local.
- Puntuación CVSS v3.1 automatizada: genera vectores válidos en el 100 % de los casos evaluados (frente al 81,1 % de la base) y reduce el error medio absoluto de 1,686 a 1,018, útil para enriquecer tickets de vulnerabilidad en pipelines de gestión de exposición.
- Extracción de técnicas MITRE ATT&CK: procesa informes de amenazas y devuelve técnicas con F1 micro de 51,8 % (frente a 35,4 % de la base) usando 3,0× menos tokens (290 vs 860 de media), adecuado para alimentar un SIEM o un CTI con mapeo automático.
- Playbooks de respuesta a incidentes: en entornos air-gapped, el modelo redacta pasos de contención y erradicación sin enviar datos de incidentes a servicios externos, algo crítico en sectores regulados.
- Endurecimiento Zero-Trust y AppSec: asiste en la revisión de configuraciones y en la propuesta de controles de remediación, con rechazo explícito de solicitudes ofensivas que facilita su uso en equipos mixtos.
- Asistente local de OPSEC para analistas: al ejecutarse en GGUF con llama.cpp u Ollama, puede integrarse en estaciones de trabajo sin conexión y con requisitos de confidencialidad estrictos.
- Enriquecimiento de alertas en pipelines CI/CD de seguridad: su menor verbosidad (163 tokens de media frente a 620) y el 0 % de truncamientos reducen coste y latencia en procesamiento por lotes de descripciones de vulnerabilidades.

## Benchmarks y rendimiento
Los datos provienen de la model card del autor sobre CTIBench (2.060 tareas). Las comparaciones son frente a Qwen3.5-9B base.

| Benchmark / tarea | ArRENCE 9B Cyber Defense Expert | Qwen3.5-9B (base) | Diferencia |
|---|---|---|---|
| CTI-RCM (CVE→CWE exacto, N=1.000) | 76,4 % (764/1.000) | 63,5 % (635/1.000) | +12,9 pp (p = 4,3×10⁻¹⁹) |
| CTI-VSP: vectores CVSS v3.1 válidos (N=1.000) | 100,0 % (1.000/1.000) | 81,1 % (811/1.000) | +18,9 pp |
| CTI-VSP: MAD emparejado (N=811) | 1,018 | 1,686 | −0,668 |
| CTI-VSP: coincidencia exacta de vector de 8 métricas | 32,1 % (321/1.000) | 12,1 % (121/1.000) | +20,0 pp (p = 5,6×10⁻⁴¹) |
| CTI-VSP: acierto de severidad CVSS | 66,3 % | 37,3 % | +29,0 pp (p = 7,8×10⁻⁴⁸) |
| CTI-ATE: F1 micro (N=60) | 51,8 % (P 60,9 %, R 45,1 %) | 35,4 % | +16,4 pp (p = 0,0003) |
| CTI-ATE: F1 macro | 51,3 % | 34,0 % | +17,3 pp |
| Tokens medios por tarea (2.060 tareas) | 163 (336.356 totales) | 620 (1.277.204 totales) | −73,7 % |
| Truncamientos | 0/2.060 (0,0 %) | 370/2.060 (18,0 %) | p = 8,3×10⁻¹¹² |
| Salidas no parseables | 0/2.060 (0,0 %) | 190/2.060 (9,2 %) | — |

No se han publicado en la información disponible resultados de benchmarks generales como MMLU, HumanEval o GSM8K.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio ocupa 12,1 GB y se ofrecen cuantizaciones GGUF Q4_K_M y Q5_K_M, lo que sitúa el peso en disco por debajo de los 12,1 GB según la cuantización elegida (cifra exacta por archivo no disponible).
- GPU recomendadas: no disponible (la model card no especifica modelos concretos como A100, H100 o RTX 4090).
- Compatibilidad con GPU de consumo: no disponible de forma explícita; el formato GGUF y la cuantización Q4_K_M/Q5_K_M están pensados para ejecución local en equipos de consumo, pero no se indican modelos ni VRAM mínima.
- Opciones de despliegue: llama.cpp, LM Studio y Ollama (mencionados en los tags y la model card); endpoints compatibles (`endpoints_compatible`).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Especialización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ArRENCE 9B Cyber Defense Expert | 8,95 B | no disponible | Ciberseguridad defensiva (CVE/CWE, CVSS, MITRE ATT&CK) | Apache-2.0 | GGUF en Hugging Face |
| Qwen3.5-9B (base) | 9 B (aprox.) | no disponible | Propósito general | no disponible en la información | Hugging Face |
| ArRENCE 9B Linux Expert | no disponible | no disponible | Administración de Linux | no disponible en la información | Hugging Face (enlace en la model card) |
| ArRENCE 9B Chemistry Expert | no disponible | no disponible | Química | no disponible en la información | Hugging Face (enlace en la model card) |

No se dispone de datos de benchmarks de los modelos comparables distintos de Qwen3.5-9B en la información proporcionada. No se han identificado en la búsqueda web alternativas específicas de ciberseguridad defensiva de tamaño comparable.

## Limitaciones y advertencias
- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: el modelo puede generar identificadores CWE, vectores CVSS o técnicas MITRE ATT&CK incorrectos; los aciertos exactos reportados (76,4 % en CWE, 32,1 % en vector CVSS exacto, F1 micro 51,8 % en ATT&CK) implican una tasa de error significativa que exige validación humana en producción.
- Limitaciones de idioma: solo inglés (`language: en`); no se garantiza rendimiento en castellano ni en otros idiomas.
- Limitaciones de contexto: la longitud de contexto no está documentada en la ficha; debe verificarse en la model card de Qwen3.5-9B antes de desplegar cargas con ventanas largas.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero conviene revisar las obligaciones de atribución y las condiciones de la licencia del modelo base Qwen3.5-9B.
- Caveats para producción: la evaluación se limita a 2.060 tareas de CTIBench (con N=60 en CTI-ATE), por lo que la generalización a otros dominios de seguridad no está validada; el rechazo de solicitudes ofensivas se documenta con una prueba de 10 casos, insuficiente para garantizar robustez frente a jailbreaks; el modelo está orientado exclusivamente a defensa y puede rechazar consultas legítimas de investigación ofensiva autorizada.

## Enlaces
- Hugging Face: https://huggingface.co/ArRENCEAI/9b_Cyber_Defense_Expert
- Modelo base Qwen3.5-9B: https://huggingface.co/Qwen/Qwen3.5-9B
- ArRENCE 9B Linux Expert: https://huggingface.co/ArRENCEAI/9b_Linux_Expert
- ArRENCE 9B Chemistry Expert: https://huggingface.co/ArRENCEAI/9b_Chemistry_Expert
- Sitio del autor (ArRENCE AI): https://arrenceai.com
- Sitio del autor (Webb Local AI): https://webblocalai.com
- Contacto comercial: https://webblocalai.com/#contact
- X (Twitter): https://x.com/ArRENCEAI
- Facebook: https://www.facebook.com/arrenceai
- YouTube: https://www.youtube.com/@ArRENCEAI
- LM Studio: https://lmstudio.ai
- llama.cpp: https://github.com/ggml-org/llama.cpp
