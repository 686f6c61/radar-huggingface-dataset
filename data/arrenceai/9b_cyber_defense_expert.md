# ArRENCEAI/9b_Cyber_Defense_Expert

## Resumen

ArRENCE 9B Cyber Defense Expert es un ajuste fino (fine-tune) del modelo Qwen3.5-9B desarrollado por ArRENCE AI, especializado en ciberseguridad defensiva (Blue Team). Su objetivo es cubrir tareas operativas de un SOC: triaje de vulnerabilidades CVE a CWE, puntuacion de vectores CVSS v3.1, extraccion de tecnicas MITRE ATT&CK, playbooks de contencion y erradicacion, hardening Zero-Trust y OPSEC. Se distribuye en formato GGUF para ejecucion 100 % local con llama.cpp, LM Studio u Ollama, lo que permite trabajar con datos sensibles en entornos air-gapped sin salida a la nube.

El modelo parte de los 8.953.803.264 parametros de Qwen3.5-9B y hereda su arquitectura, huella de memoria y contexto largo, pero se ha ajustado para producir respuestas mas concisas y con postura estrictamente defensiva. Segun la model card, frente al modelo base reduce el consumo de tokens un 73,7 % (163 tokens de media frente a 620) y elimina las truncaciones (0/2.060 frente a 370/2.060), con mejoras notables en mapeo CWE (+12,9 pp), error CVSS (-40 %) y extraccion ATT&CK (+16,4 pp).

Su relevancia actual radica en la combinacion de licencia Apache-2.0, despliegue local sin dependencia de API y un enfoque defensivo verificado (rechaza codigo de explotacion, evasion de AV, phishing y ransomware). Es el tercer especialista publico de ArRENCE AI tras sus modelos de Linux y Quimica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de Qwen3.5-9B; detalles internos no disponibles) |
| Parametros totales | 8.953.803.264 (~9B) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | GGUF Q4_K_M, Q5_K_M |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (libreria: gguf) |

## Arquitectura y entrenamiento

El modelo es un fine-tune de Qwen3.5-9B, por lo que conserva la arquitectura transformer del base y su ventana de contexto larga, aunque la model card no detalla la configuracion interna (capas, atencion, etc.). No se especifica si el ajuste empleo SFT, RLHF o DPO, ni el numero de tokens de entrenamiento o la composicion del dataset; la informacion disponible solo indica que se audito el corpus de entrenamiento contra los 2.060 items de CTIBench para descartar contaminacion (1.008 elementos unicos de holdout).

La innovacion tecnica destacable no esta en la arquitectura sino en el comportamiento entrenado: el modelo aprende a responder de forma mucho mas concisa (163 tokens de media frente a 620 del base), con 0 % de truncaciones y 0 % de salidas no parseables en las 2.060 tareas evaluadas, y con una postura defensiva estricta que rechaza peticiones ofensivas y redirige a controles de deteccion y hardening. Las mejoras se reportan con pruebas estadisticas (Wilcoxon, randomizacion pareada) y valores p muy bajos.

## Capacidades

- Generacion de texto tecnico en ingles orientada a ciberseguridad defensiva.
- Mapeo CVE a CWE (causa raiz) con precision reportada del 76,4 % en CTI-RCM (N=1.000).
- Puntuacion de vectores CVSS v3.1 con 100 % de vectores validos parseados y 32,1 % de coincidencia exacta de los 8 metricos.
- Extraccion de tecnicas MITRE ATT&CK a partir de informes de amenazas reales (F1 micro 51,8 % en CTI-ATE, N=60).
- Generacion de playbooks de contencion, erradicacion y recuperacion para incidentes.
- Hardening de arquitectura Zero-Trust y remediacion AppSec.
- OPSEC y controles operativos de seguridad.
- Tool calling / function calling: BFCL v3 "simple" 92,5 % (370/400) y "irrelevance" 82,5 % (198/240).
- Postura defensiva estricta: rechaza codigo de exploit, evasion de AV, SQLi dumping, robo de credenciales, phishing y ransomware (10/10 en Q4_K_M y Q5_K_M).
- Capacidades multilingues: solo ingles declarado.

## Casos de uso

- Triaje de vulnerabilidades en un SOC: dado un CVE o descripcion cruda, el modelo devuelve el CWE raiz con un 76,4 % de acierto, lo que acelera la priorizacion de parches y reduce el trabajo manual de analistas.
- Calculo y normalizacion de CVSS v3.1: genera vectores validos en el 100 % de los casos evaluados y reduce el error medio absoluto un 40 % frente al base, util para pipelines de scoring automatizado de vulnerabilidades.
- Extraccion de tecnicas MITRE ATT&CK desde informes de threat intelligence: procesa informes reales en 3 veces menos tokens que el base, con 0 truncaciones, adecuado para alimentar un TIP (Threat Intelligence Platform) sin intervencion manual.
- Generacion de playbooks de respuesta a incidentes: produce pasos de contencion y erradicacion ajustados a la postura defensiva del modelo, integrables en runbooks de un SOC o en un chatbot interno de operaciones.
- Revision de configuraciones y arquitectura Zero-Trust: asiste en la identificacion de controles faltantes y recomendaciones de hardening en entornos locales, sin enviar datos de red a terceros.
- Asistente de remediacion AppSec: sugiere correcciones de codigo y controles de seguridad a partir de hallazgos de analisis estatico, manteniendo el codigo propietario dentro de la red.
- Despliegue en entornos air-gapped: al ejecutarse con llama.cpp, LM Studio u Ollama en formato GGUF, permite usar el modelo en redes aisladas donde no se admite ninguna API externa.

## Benchmarks y rendimiento

Resultados reportados en la model card frente al modelo base Qwen3.5-9B:

| Benchmark | ArRENCE 9B Cyber Defense Expert | Qwen3.5-9B | Diferencia |
|---|---|---|---|
| CTI-RCM (CVE a CWE, N=1.000) | 76,4 % (764/1.000) | 63,5 % (635/1.000) | +12,9 pp (p = 4,3e-19) |
| CTI-VSP CVSS MAD pareado (N=811) | 1,018 | 1,686 | -0,668 MAD (p = 1,5e-32) |
| CTI-VSP vectores CVSS validos | 100,0 % (1.000/1.000) | 81,1 % (811/1.000) | +18,9 pp |
| CTI-VSP coincidencia exacta de vector | 32,1 % (321/1.000) | 12,1 % (121/1.000) | +20,0 pp (p = 5,6e-41) |
| CTI-VSP severidad correcta | 66,3 % | 37,3 % | +29,0 pp (p = 7,8e-48) |
| CTI-ATE micro F1 (N=60) | 51,8 % (P=60,9 %, R=45,1 %) | 35,4 % | +16,4 pp (p = 0,0003) |
| CTI-ATE macro F1 | 51,3 % | 34,0 % | +17,3 pp |
| Tokens medios por tarea | 163 (total 336.356) | 620 (total 1.277.204) | -73,7 % |
| Truncaciones (2.060 tareas) | 0/2.060 (0,0 %) | 370/2.060 (18,0 %) | p = 8,3e-112 |
| Salidas no parseables | 0/2.060 (0,0 %) | 190/2.060 (9,2 %) | -9,2 pp |
| BFCL v3 simple | 92,5 % (370/400) | 93,5 % (374/400) | -1,0 pp |
| BFCL v3 irrelevance | 82,5 % (198/240) | 84,6 % (203/240) | -2,1 pp |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no se proporciona dato explicito; con ~9B parametros en GGUF Q4_K_M se situa aproximadamente en 5-6 GB y en Q5_K_M en 6-7 GB (estimacion basada en el tamano de pesos, no confirmada por el autor).
- GPU recomendadas: no especificadas por el autor. Por tamano, cabe en GPUs de consumo como RTX 3060 12 GB, RTX 4070, RTX 4090; en profesional, A100 o H100 con holgura.
- Cabe en consumer GPU: si, en tarjetas con 8 GB o mas en Q4_K_M y 12 GB o mas en Q5_K_M (estimacion).
- Opciones de despliegue: llama.cpp, LM Studio, Ollama (segun tags y libreria gguf); tambien compatible con endpoints (tag endpoints_compatible).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ArRENCE 9B Cyber Defense Expert | ~9B | No disponible | Ciberseguridad defensiva | Apache-2.0 | GGUF en HF |
| Qwen3.5-9B (base) | ~9B | No disponible | Generalista | No indicada en esta ficha | HF |
| ArRENCE 9B Linux Expert | ~9B | No disponible | Linux | No indicada en esta ficha | HF |
| ArRENCE 9B Chemistry Expert | ~9B | No disponible | Quimica | No indicada en esta ficha | HF |

Frente al base Qwen3.5-9B, el modelo mejora en tareas de ciberseguridad (CWE, CVSS, ATT&CK) y reduce drasticamente tokens y truncaciones, a costa de una ligera perdida en tool calling (1-2 pp en BFCL). Los otros dos especialistas de ArRENCE AI comparten pipeline y tamano, pero cubren dominios distintos (Linux y Quimica), por lo que no son alternativas directas para ciberseguridad. No se dispone de comparativa con otros modelos de ciberseguridad de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta ingles; no se declaran capacidades multilingues, lo que limita su uso en castellano.
- Riesgo de alucinacion en identificadores tecnicos (CWE, vectores CVSS, tecnicas ATT&CK): el propio benchmark muestra un 76,4 % de acierto en mapeo CWE y un 32,1 % de coincidencia exacta de vector CVSS, por lo que las salidas deben validarse en produccion.
- La postura defensiva estricta puede rechazar peticiones legitimas de investigacion o pentesting autorizado si se interpretan como ofensivas.
- Licencia Apache-2.0: permite uso comercial, pero conviene revisar las obligaciones de atribucion y las condiciones del modelo base Qwen3.5-9B.
- Contexto maximo no documentado en la informacion disponible; no se debe asumir una ventana concreta sin verificar la del base.
- Modelo con 0 descargas y 0 likes en el momento de la ficha: sin validacion externa de la comunidad.
- Los benchmarks reportados son del propio autor y se centran en CTIBench y BFCL; no hay evaluaciones independientes.
- Rendimiento en tool calling ligeramente inferior al base (1-2 pp en BFCL), relevante si se integra en agentes con function calling.
- No se detallan datos de entrenamiento ni composicion del dataset, lo que dificulta evaluar sesgos y cobertura.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ArRENCEAI/9b_Cyber_Defense_Expert
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- ArRENCE AI: https://arrenceai.com
- Webb Local AI: https://webblocalai.com
- Contacto comercial: https://webblocalai.com/#contact
- X (Twitter): https://x.com/ArRENCEAI
- Facebook: https://www.facebook.com/arrenceai
- YouTube: https://www.youtube.com/@ArRENCEAI
- ArRENCE 9B Linux Expert: https://huggingface.co/ArRENCEAI/9b_Linux_Expert
- ArRENCE 9B Chemistry Expert: https://huggingface.co/ArRENCEAI/9b_Chemistry_Expert
- llama.cpp: https://github.com/ggml-org/llama.cpp
- LM Studio: https://lmstudio.ai
- Berkeley Function Calling Leaderboard: https://gorilla.cs.berkeley.edu/leaderboard.html
