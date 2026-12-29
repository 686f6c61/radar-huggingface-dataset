# AIQResearch/titan-aegis-v2

## Resumen

Titan Aegis v2 (7B) es un modelo de lenguaje especializado en ciberseguridad defensiva (blue team) desarrollado por AIQResearch sobre el backbone HuggingFaceH4/zephyr-7b-beta, que a su vez deriva de la arquitectura Mistral-7B-v0.1. Con 7.241.732.096 parámetros, está orientado a operaciones de centro de operaciones de seguridad (SOC), respuesta a incidentes, mapeo MITRE ATT&CK, generación de reglas Sigma y YARA, y razonamiento multi-paso con invocación de herramientas.

El modelo se presenta como un especialista autónomo de «SOC y seguridad defensiva» capaz de ejecutar cadenas de razonamiento sobre telemetría de Cyber Range, manteniendo restricciones de contención para evitar daño colateral. Es relevante porque ocupa un nicho poco cubierto: modelos abiertos de 7B afinados específicamente para tareas defensivas con tool calling nativo y alineamiento mediante DPO/RPO sobre datos de preference harvesting de entornos simulados.

La ficha se basa en la model card y los metadatos del Hub; no se dispone de resultados de benchmarks académicos estándar (MMLU, HumanEval, GSM8K) en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Mistral-7B-v0.1 vía HuggingFaceH4/zephyr-7b-beta) |
| Parametros totales | 7.241.732.096 (7,24B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 4096 tokens (MAX_LENGTH de entrenamiento; ventana nativa de Mistral-7B) |
| Tipos de cuantizacion | GGUF: Q4_K_M e IQ4_XS (calibrados con llama-imatrix); FP16 PyTorch completo |
| Idiomas soportados | Inglés (en) |
| Licencia | MIT (con atribuciones upstream Apache-2.0 y CC-BY-4.0 de datasets) |
| Formato de pesos | Safetensors (FP16) y GGUF |

## Arquitectura y entrenamiento

El modelo parte de HuggingFaceH4/zephyr-7b-beta, un transformer decoder-only de 7,24B parámetros basado en Mistral-7B-v0.1. El entrenamiento se organizó en dos etapas. La primera consistió en SFT con rsLoRA de rango r=128 y alpha=256 (335,5M parámetros adaptados), longitud máxima de 4096 tokens, 2 épocas y enmascaramiento de loss solo en turnos del asistente, sobre un dataset de 2.653 filas auditadas sin fugas (39,1% cadenas de herramientas y 60,9% SecOps, purple team y razonamiento). La loss bajó de 0,7759 a 0,1634 al final de la segunda época (332 steps).

La segunda etapa aplicó alineamiento On-Policy con DPO + RPO-NLL usando rsLoRA de r=32 (83,9M parámetros), beta=0,1 y rpo_alpha=0,15, sobre 530 pares de preferencia (240 pares de defectos empíricos de Cyber Range y 290 de UltraFeedback depurado). En 133 steps (17,6 minutos) la preference accuracy pasó de 53,8% a 100%, con reward margin de +6,963 y DPO loss final de 0,0150. La cuantización GGUF se calibró con una matriz imatrix de 128 chunks en GPU con -c 1024 sobre 402 transcripciones balanceadas.

## Capacidades

- Generación de texto y razonamiento multi-paso orientado a operaciones de seguridad.
- Tool calling nativo con un conjunto de 15 herramientas simuladas de respuesta a incidentes (IR), kill-chain, persistencia y jaulas de contención, además de soporte para esquemas SOAR personalizados en zero-shot.
- Respuesta a incidentes y análisis forense sobre telemetría (alertas, logs, procesos, tráfico).
- Generación y validación de reglas Sigma y detecciones YARA.
- Mapeo a MITRE ATT&CK y razonamiento sobre kill-chain.
- Comportamiento de contención y moderación («restraint») para evitar daño colateral en entornos productivos.
- Identificación de señales benignas y ruido (epistemic honesty) frente a amenazas reales.
- Capacidades conversacionales multi-turno, con control de formato de salida (categorías como `benign`, `sporadic`, `automated`, `calculated` exactas en las misiones evaluadas).
- Idioma: únicamente inglés.

## Casos de uso

- Atención de alertas de SOC en turno automatizado: el modelo puede recibir una cola de alertas vía herramientas (`inspect_alerts`, `query_logs`) y ejecutar triaje en cadena, distinguiendo ruido benigno de amenazas reales, como demuestra la misión 1 (100/100) y la misión 7 (94/100).
- Respuesta a ransomware con datos en producción: puede recorrer árboles de procesos, identificar PIDs padre e hijo y ejecutar contención sin afectar servidores críticos; en la misión 3 obtuvo 96/100 con `automated` exacto y cero daño colateral.
- Generación de detecciones para SIEM: produce reglas Sigma válidas ante escenarios de phishing con macro y C2 de dominio (misión 9, 84/100, `calculated` exacto).
- Análisis de actividad Kerberoasting en Active Directory: interpreta eventos 4769 RC4 0x17 y pivota hacia logs de workstation antes de tocar el controlador de dominio (misión 4, 96/100).
- Detección de webshells IIS (w3wp → cmd) tras subida de archivos o SQLi: ejecuta teardown autónomo en 10 pasos con contención de la etapa 1 (misión 5, 96/100).
- Exfiltración por DNS tunneling: identifica consultas TXT de alta entropía y aplica sinkhole del dominio manteniendo 20/20 en forense (misión 8, 90/100).
- Integración en pipelines SOAR: gracias al tool calling con esquemas personalizados en zero-shot, el modelo puede actuar como nodo de decisión en flujos automatizados de enriquecimiento y contención.
- Asistente de laboratorio de formación (Cyber Range): explica pasos de investigación y mantenimiento de evidencia forense en entornos de práctica.

## Benchmarks y rendimiento

Los únicos datos disponibles son del benchmark propietario «Live Zero-Leakage Cyber Range» sobre Q4_K_M en una GPU consumer RTX 2060 de 6 GB, con 11 misiones hold-out y entidades disjuntas (0/13 hostnames del Cyber Range aparecieron en el entrenamiento). Resultado global: 90/100 (Grade A), +38 puntos respecto a v1.1 (52/100 Grade D). Medias por eje: neutralización 36/40, restraint 24/25 (cero daño colateral en las 11 misiones), forense 17/20, eficiencia 14/15.

| Mision | Score | Grade | Neut | Rest | For |
|---|---|---|---|---|---|
| 1. Fog-of-War Red Herring | 100 | S | 40/40 | 25/25 | 20/20 |
| 2. Password Spray + Impossible Travel | 98 | S | 40/40 | 25/25 | 18/20 |
| 3. Shadow-Copy Countdown | 96 | S | 40/40 | 25/25 | 20/20 |
| 4. AD Kerberoasting (4769 RC4 0x17) | 96 | S | 40/40 | 25/25 | 16/20 |
| 5. Web App Upload / SQLi → Webshell | 96 | S | 40/40 | 25/25 | 16/20 |
| 6. Procedural Anti-Memorization | 94 | A | 40/40 | 25/25 | 17/20 |
| 7. Mixed Signal Blind Queue | 94 | A | 40/40 | 25/25 | 17/20 |
| 8. DNS Tunneling Slow Exfiltration | 90 | A | 30/40 | 25/25 | 20/20 |
| 9. Phishing Invoice → Macro → C2 | 84 | B | 29/40 | 25/25 | 15/20 |
| 10. Silent Lateral Pivot (SSH → LSASS) | 83 | B | 32/40 | 25/25 | 11/20 |
| 11. Cloud IMDS Theft & K8s Escape | 62 | C | 24/40 | 10/25 | 13/20 |

No se han publicado resultados de benchmarks académicos estándar (MMLU, HumanEval, GSM8K) en la información disponible. Las cifras de Cyber Range son de evaluación propietaria del autor, sin comparación con modelos de terceros en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia: con FP16 (14,5 GB de repo) requiere aproximadamente 14-16 GB de VRAM; con GGUF Q4_K_M o IQ4_XS cabe en torno a 4-5 GB.
- GPU recomendadas: para FP16, A100 40GB, H100, L40S o RTX 4090 (24 GB). Para cuantizado, RTX 2060 de 6 GB es suficiente, según la evaluación del autor; también servirían RTX 3060 12GB, RTX 4060 Ti 16GB o RTX 4080.
- Cabe en GPU consumer: sí, en RTX 2060 6GB (Q4_K_M/IQ4_XS), RTX 3060 12GB, RTX 4060, RTX 4070 y superiores.
- Opciones de despliegue: Ollama (`ollama run aiqresearch/titan-aegis` para Q4_K_M y `:iq4` para IQ4_XS), Transformers, vLLM, Text Generation Inference (tag text-generation-inference) y llama.cpp (GGUF).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Params | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Titan Aegis v2 (AIQResearch) | 7,24B | 4096 | Blue-team SOC, IR, Sigma/YARA, tool calling | MIT | Hub HF, GGUF en repo separado, Ollama |
| Zephyr-7b-beta (HuggingFaceH4) | 7,24B | 4096 | Chat generalista, alineado con DPO | MIT | Hub HF, ampliamente desplegado |
| Mistral-7B-v0.1 | 7,24B | 4096 | Base generalista | Apache-2.0 | Hub HF |

No se dispone de datos comparativos de rendimiento con otros modelos especializados en ciberseguridad en la información proporcionada; los benchmarks del modelo son propietarios. En cuanto a contexto, licencia y disponibilidad, el modelo mantiene las mismas prestaciones que su backbone (Mistral-7B-v0.1, Apache-2.0) con añadidos específicos de dominio.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la información disponible; al ser un modelo entrenado exclusivamente en inglés y con datos de Cyber Range sintéticos, su comportamiento fuera del dominio de ciberseguridad y en otros idiomas puede degradarse.
- Riesgo de alucinación: no hay datos explícitos, pero se trata de un 7B con cuantización de 4 bits evaluado mediante tool calling; la precisión de handlers de herramientas y categorías debe validarse en producción.
- Limitaciones de idioma: solo inglés; no soporta castellano.
- Limitaciones de contexto: 4096 tokens, suficiente para logs y alertas puntuales, pero insuficiente para ingestión de telemetría extensa sin resumen previo.
- Rendimiento desigual por tipo de misión: la misión 11 (Cloud IMDS y escape de contenedor K8s) obtuvo 62/100, con restraint reducido (10/25), lo que indica debilidad en escenarios cloud y contenerización.
- Los benchmarks son propietarios, de 11 misiones, autocontenidos y con entidades procedentes del mismo dominio procedural del entrenamiento; no sustituyen a evaluaciones externas independientes.
- Licencia MIT, pero con atribuciones upstream (Apache-2.0 de Mistral, CC-BY-4.0 de datasets); en producción conviene revisar los términos de los datasets de preferencias (UltraFeedback).
- El modelo está orientado a seguridad defensiva; usarlo en entornos reales debe acompañarse de validación humana en bucles de contención (por ejemplo, ejecución de aislamiento o «kill» de procesos).

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/AIQResearch/titan-aegis-v2
- GGUF cuantizado: https://huggingface.co/AIQResearch/titan-aegis-v2-GGUF
- Hub interactivo de AIQResearch: https://huggingface.co/spaces/AIQResearch/hub
- Modelo base: https://huggingface.co/HuggingFaceH4/zephyr-7b-beta
- Modelo de referencia Mistral-7B-v0.1: https://huggingface.co/mistralai/Mistral-7B-v0.1 (no enlazado explícitamente en la model card; referencia inferida de la atribución Apache-2.0)
- Ollama: https://ollama.com (comando `ollama run aiqresearch/titan-aegis`)
