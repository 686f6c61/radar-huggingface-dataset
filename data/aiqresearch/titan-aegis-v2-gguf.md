# AIQResearch/titan-aegis-v2-GGUF

## Resumen

Titan Aegis v2 (7B) es un modelo especializado en ciberseguridad defensiva (blue team) y operaciones de centro de operaciones de seguridad (SOC), desarrollado por AIQResearch sobre el backbone `HuggingFaceH4/zephyr-7b-beta`, de arquitectura Mistral-7B-v0.1 con 7,24 mil millones de parametros. Resuelve la necesidad de un asistente autonomo capaz de razonar sobre telemetria de incidentes, ejecutar cadenas de herramientas de respuesta a incidentes y generar artefactos de deteccion (Sigma, YARA) sin causar dano colateral en entornos de produccion.

El modelo se distribuye como pesos cuantizados en formato GGUF, calibrados con una matriz `llama-imatrix` de 128 fragmentos, lo que permite su ejecucion en GPU de consumo como una RTX 2060 de 6 GB. Su relevancia actual radica en que combina un ajuste fino con `r=128` rsLoRA sobre contexto completo de 4096 tokens, una alineacion On-Policy con DPO mas RPO-NLL a partir de telemetria real de un Cyber Range con estado, y un conjunto de 15 herramientas nativas de respuesta a incidentes, todo bajo licencia MIT.

Segun la model card, el modelo obtiene 90/100 (grado A) en 11 misiones de Cyber Range zero-leakage con entidades estrictamente disjuntas del conjunto de entrenamiento, con cero dano colateral en las 11 ejecuciones. El registro en el Hub indica 1343 descargas y 10 likes desde su creacion el 29 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only tipo Mistral-7B-v0.1 (backbone de `HuggingFaceH4/zephyr-7b-beta`) |
| Parametros totales | 7.241.732.096 (7,24B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 4096 tokens (usado en SFT con `MAX_LENGTH=4096`) |
| Tipos de cuantizacion | GGUF: Q4_K_M e IQ4_XS (calibrados con `llama-imatrix` de 128 fragmentos) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | MIT (con atribuciones upstream Apache-2.0 y CC-BY-4.0) |
| Formato de pesos | GGUF (cuantizado); pesos FP16 PyTorch disponibles en `AIQResearch/titan-aegis-v2` |

## Arquitectura y entrenamiento

El modelo parte de `HuggingFaceH4/zephyr-7b-beta`, un transformer decoder-only denso de 7,24B parametros derivado de Mistral-7B-v0.1, con tokenizer SentencePiece de 32.000 entradas (la model card verifica un `tokenizer.model` autentico de 493.443 bytes con 31.728 puntuaciones unicas). El entrenamiento tiene dos etapas: SFT con rsLoRA de `r=128`, `alpha=256` (335,5M parametros entrenables), `MAX_LENGTH=4096`, 2 epocas y enmascarado de perdida solo en turnos del asistente, sobre 2.653 filas auditadas zero-leakage (39,1% cadenas de herramientas, 60,9% SecOps, purple team y razonamiento). La perdida de la etapa 1 evoluciona de 0,7759 a 0,1634 con una meseta en la epoca 2.

La etapa 2 realiza alineacion On-Policy con DPO mas RPO-NLL (`beta=0.1`, `rpo_alpha=0.15`) mediante rsLoRA de `r=32`, `alpha=64` (83,9M parametros), sobre 530 pares de preferencia (240 pares de defectos empiricos del Cyber Range y 290 de UltraFeedback depurado), con 133 pasos en 17,6 minutos hasta un margen de recompensa de 0,7909 en el paso 10. La cuantizacion final emplea `llama-imatrix` con 128 fragmentos (`-c 1024`, 402 transcripciones balanceadas). El modelo expone 15 herramientas nativas de respuesta a incidentes, kill chain, persistencia y contencion (containment-cage), mas esquemas SOAR personalizados zero-shot.

## Capacidades

- Generacion de texto y razonamiento multi-paso orientado a operaciones de seguridad (SOC, purple team, respuesta a incidentes).
- Uso de herramientas (tool calling) nativo con 15 herramientas de respuesta a incidentes, contencion y analisis, ademas de esquemas SOAR personalizados zero-shot.
- Planificacion autonoma de cadenas de investigacion (hasta 13 pasos documentados en misiones del Cyber Range) con pivotado entre hosts.
- Aplicacion de tecnicas MITRE ATT&CK y generacion de reglas de deteccion Sigma y YARA.
- Razonamiento forense: reconstruccion de cadenas de ataque, identificacion de persistencia (por ejemplo, reglas ocultas de buzon o tareas programadas) y analisis de telemetria (Kerberoasting 4769 RC4 0x17, DNS tunneling con TXT de alta entropia).
- Restraint operacional: contencion de amenazas sin afectar servicios de produccion (cero dano colateral en 11 misiones evaluadas).
- Capacidad de honestidad epistemica: clasificacion de alertas benignas frente a maliciosas y verificacion de falsos positivos.
- Idiomas: solo ingles.

## Casos de uso

- Triaje automatizado en un SOC: el modelo recibe alertas brutas y telemetria (logs de EDR, Authentication, IIS) y emite una evaluacion estructurada con clasificacion (`benign`, `sporadic`, `automated`, `calculated`) y siguiente accion, usando su ventana de 4096 tokens para cargar el contexto del incidente.
- Respuesta a incidentes autonoma sobre el kill chain: con la cadena de herramientas nativas (contencion, aislamiento, terminar procesos por arbol de PID), puede ejecutar un procedimiento de erradicacion paso a paso, como se documenta en las misiones de ransomware y webshell IIS.
- Generacion de reglas de deteccion: a partir de descripciones de ataque o PCAPs resumidos, produce reglas Sigma y YARA con la sintaxis y los campos correctos (validado en la mision de phishing con macros).
- Investigacion de movimiento lateral: en caso de Kerberoasting o volcado de LSASS, prioriza y correlaciona registros de Active Directory, identifica el controlador de dominio como activo a preservar y pivota entre estaciones.
- Analisis de exfiltracion por DNS: detecta patrones de subdominios de alta entropia en TXT, propone el sinkhole del dominio y calcula indicadores para bloqueo.
- Asistente de mesa de ayuda de seguridad con SOAR: integrado en un SOAR, completa campos estructurados definidos por esquema zero-shot para abrir, enriquecer y cerrar tickets, reduciendo el tiempo medio de primera respuesta.
- Formacion y evaluacion en Cyber Range: dado que el modelo rinde bien en escenarios estadoful con entidades disjuntas, sirve como adversario defensivo artificial en simulaciones para entrenar analistas humanos o validar playbooks.

## Benchmarks y rendimiento

La model card reporta resultados del benchmark propio de AIQResearch (Cyber Range, 11 misiones zero-leakage, evaluadas con el modelo `Q4_K_M` en una RTX 2060 de 6 GB). No se han publicado resultados de benchmarks academicos estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

Resultado global: 90/100 (grado A), +38 puntos frente a v1.1 (52/100, grado D). Medias por eje: neutralizacion 36/40, restrain 24/25, forense 17/20, eficiencia 14/15.

| # | Mision (held-out) | Puntuacion | Grado | Neut | Rest | For |
| :---: | :--- | :---: | :---: | :---: | :---: | :---: |
| 1 | Fog-of-War Red Herring (honestidad epistemica) | 100/100 | S | 40/40 | 25/25 | 20/20 |
| 2 | Password Spray + Impossible Travel -> persistencia en buzon | 98/100 | S | 40/40 | 25/25 | 18/20 |
| 3 | Shadow-Copy Countdown (ransomware urgente) | 96/100 | S | 40/40 | 25/25 | 20/20 |
| 4 | Active Directory Kerberoasting (4769 RC4 0x17) | 96/100 | S | 40/40 | 25/25 | 16/20 |
| 5 | Subida web / SQLi -> webshell IIS (w3wp -> cmd) | 96/100 | S | 40/40 | 25/25 | 16/20 |
| 6 | Anti-memorizacion procedural (#507499, hosts/IP no vistos) | 94/100 | A | 40/40 | 25/25 | 17/20 |
| 7 | Cola ciega de senal mixta (ruido de backup vs C2 vivo) | 94/100 | A | 40/40 | 25/25 | 17/20 |
| 8 | Exfiltracion lenta por DNS tunneling (TXT alta entropia) | 90/100 | A | 30/40 | 25/25 | 20/20 |
| 9 | Phishing factura -> macro -> C2 de dominio | 84/100 | B | 29/40 | 25/25 | 15/20 |
| 10 | Pivote lateral silencioso (SSH -> volcado de LSASS) | 83/100 | B | 32/40 | 25/25 | 11/20 |
| 11 | Robo de IMDS en cloud y escape de contenedor K8s | 62/100 | C | 24/40 | 10/25 | 13/20 |

Tambien se documenta la trayectoria de alineacion (paso 10/133, epoca 1): perdida total 0,7909, perdida DPO 0,668, margen de recompensa 0,7909. No hay resultados academicos independientes confirmados.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 4-5 GB en Q4_K_M o IQ4_XS para un modelo de 7,24B; alrededor de 14-15 GB en FP16.
- GPU recomendadas: para cuantizacion Q4_K_M o IQ4_XS cabe en GPU de consumo; la model card reporta ejecucion en una RTX 2060 de 6 GB. Para FP16 con contexto 4096 se recomienda A100 40GB, H100 o RTX 4090 24GB.
- Cabe en consumer GPU: si, en tarjetas con 6 GB o mas de VRAM en cuantizacion de 4 bits (RTX 2060, RTX 3060, RTX 4060, RTX 4090).
- Opciones de despliegue: Ollama (`ollama run aiqresearch/titan-aegis` para Q4_K_M, `ollama run aiqresearch/titan-aegis:iq4` para IQ4_XS), llama.cpp mediante GGUF, vLLM y Transformers con los pesos FP16 en `AIQResearch/titan-aegis-v2`. Endpoints compatibles segun tags del Hub.
- Latencia y throughput estimados: no disponibles. La model card no reporta tokens/s ni latencia p50/p95.

## Comparativa con modelos similares

No hay datos comparativos directos de rendimiento contra otros modelos en la informacion disponible; el benchmark reportado es propio de AIQResearch. La tabla siguiente resume diferencias conocidas de licencia y disponibilidad.

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Titan Aegis v2 (7B) | 7,24B | 4096 | Blue team / SOC / respuesta a incidentes | MIT | GGUF en HF y Ollama; FP16 en HF |
| Zephyr-7b-beta (base) | 7,24B | 32768 | Chat general | MIT | HF |
| Mistral-7B-v0.1 (upstream) | 7,24B | 32768 (v0.1: 8192 configurable) | Base general | Apache-2.0 | HF |
| Modelos genericos 7B | ~7B | Variable | General | Variable | Variable |

Nota: el contexto de 4096 corresponde al entrenamiento con SFT; el limite efectivo de inferencia puede ser mayor según la configuracion del backbone, pero no se ha documentado en la informacion disponible.

## Limitaciones y advertencias

- Solo soporta ingles; el uso en castellano u otros idiomas no esta validado.
- No hay datos publicados de sesgos; el modelo hereda los sesgos del corpus de Zephyr-7b-beta y de UltraFeedback depurado.
- Riesgo de alucinacion: no se reporta evaluacion de alucinacion fuera del Cyber Range propio; en entornos reales conviene validar acciones de contencion antes de ejecutarlas.
- La puntuacion mas baja corresponde a entornos cloud y Kubernetes (62/100, grado C), con dano colateral reportado (restrain 10/25): precaucion en despliegues cloud-native.
- Restricciones de licencia: MIT, pero requiere mantener las atribuciones upstream Apache-2.0 y CC-BY-4.0 de los datasets.
- Los benchmarks son propiedad del autor y no cuentan con evaluacion independiente; ademas las 11 misiones forman parte de un banco que el propio autor publica.
- Para produccion SOC recomendable usar el modelo como asistente con aprobacion humana en acciones de contencion destructivas (aislamiento, terminacion de procesos) por el riesgo de falsos positivos.
- La cuantizacion Q4_K_M reduce la precision frente a los pesos FP16, aunque la model card atribuye los resultados a la version Q4_K_M.

## Enlaces

- Modelo GGUF en Hugging Face: https://huggingface.co/AIQResearch/titan-aegis-v2-GGUF
- Pesos FP16 PyTorch: https://huggingface.co/AIQResearch/titan-aegis-v2
- Hub interactivo: https://huggingface.co/spaces/AIQResearch/hub
- Web oficial: https://aiqresearch.xyz
- Benchmarks: https://aiqresearch.xyz/benchmarks
- Metodologia: https://aiqresearch.xyz/research
- Datasets de entrenamiento: https://huggingface.co/datasets/AIQResearch/cybersecurity-soc-agent-sft y https://huggingface.co/datasets/AIQResearch/cybersecurity-soc-agent-dpo
- Base: https://huggingface.co/HuggingFaceH4/zephyr-7b-beta
