# AIQResearch/titan-aegis-v2-GGUF

## Resumen

Titan Aegis v2 es un modelo de 7.240 millones de parametros especializado en ciberseguridad defensiva (blue team) para centros de operaciones de seguridad (SOC) y respuesta a incidentes, desarrollado por AIQResearch. Se construye sobre el backbone `HuggingFaceH4/zephyr-7b-beta` (arquitectura Mistral-7B-v0.1) y se publica en esta ficha como repositorio de pesos cuantizados GGUF.

El modelo aborda un problema concreto: automatizar el triaje de alertas, la investigacion forense y la contencion de incidentes mediante un conjunto nativo de 15 herramientas SOC y esquemas SOAR personalizados, evitando el dano colateral en activos de produccion. Su relevancia radica en que combina un proceso de alineamiento en dos etapas (SFT con rsLoRA de rango 128 y DPO on-policy con ancla RPO-NLL) con cuantizacion calibrada mediante `llama-imatrix` de 128 fragmentos, lo que permite ejecutarlo en una GPU de consumo de 6 GB (RTX 2060) segun los datos del autor.

El contexto nativo es de 4096 tokens, los idiomas soportados se limitan al ingles y la licencia es MIT. El repositorio GGUF ocupa 8,3 GB y el autor reporta una puntuacion de 90/100 (grado A) en 11 misiones de Cyber Range con entidades no vistas durante el entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Mistral-7B-v0.1, heredada de `HuggingFaceH4/zephyr-7b-beta`) |
| Parametros totales | 7.241.732.096 (7,24 B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 4096 tokens |
| Tipos de cuantizacion | GGUF, con Q4_K_M e IQ4_XS distribuidas en Ollama; matriz de calibracion `llama-imatrix` de 128 fragmentos con `-c 1024` |
| Idiomas soportados | Ingles (`en`) |
| Licencia | MIT, con atribuciones upstream Apache-2.0 y CC-BY-4.0 |
| Formato de pesos | GGUF (este repositorio); pesos completos FP16 en PyTorch en `AIQResearch/titan-aegis-v2` |

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only denso de 7,24 B parametros basado en Mistral-7B-v0.1, heredado de Zephyr-7B-beta. El entrenamiento se divide en dos etapas. La primera es SFT con rsLoRA de `r=128` y `alpha=256` (335,5 M parametros adaptados), `MAX_LENGTH=4096`, 2 epocas y 332 pasos, con enmascaramiento de la perdida solo en turnos del asistente. El dataset SFT consta de 2653 filas auditadas sin fuga de datos, con un 39,1 % de cadenas de herramientas y un 60,9 % de SecOps, purple team y razonamiento. La perdida descendio de 0,7759 a 0,1634 al final de la segunda epoca.

La segunda etapa aplica alineamiento preferencial on-policy con DPO (`beta=0.1`) mas un ancla RPO-NLL (`rpo_alpha=0.15`) mediante rsLoRA de `r=32` y `alpha=64` (83,9 M parametros), sobre 530 pares de preferencia (240 pares empiricos de defectos extraidos de telemetria de Cyber Range y 290 pares cubicados de UltraFeedback). El proceso duro 133 pasos en 17,6 minutos y llevo el margen de recompensa de +0,065 a +6,963, con una precision de preferencia del 100 % al paso final. La cuantizacion se realizo con una matriz `llama-imatrix` de 128 fragmentos GPU (`-c 1024`, 402 transcripciones balanceadas) y se verifico un tokenizer SentencePiece original de 493.443 bytes con 31.728 de 32.000 puntuaciones unicas.

## Capacidades

- Generacion de texto especializada en ciberseguridad defensiva: triaje de alertas, analisis de kill chain, investigacion forense y respuesta a incidentes.
- Uso nativo de 15 herramientas SOC simuladas de respuesta a incidentes, kill chain, persistencia y contencion, mas soporte zero-shot de esquemas SOAR personalizados.
- Generacion de artefactos de deteccion como reglas Sigma y firmas YARA; el benchmark cita Sigma valido en la mision 9.
- Razonamiento multi-paso y encadenamiento de herramientas (el benchmark documenta desmontajes autonomos de 10 y 13 pasos).
- Verificacion epistemica: en la mision 1 de senuelo, el modelo realizo una comprobacion benigna en 3 pasos antes de clasificar como benigno.
- Alineacion con MITRE ATT&CK y tecnicas de ataque concretas (Kerberoasting `4769 RC4 0x17`, tunelizacion DNS por TXT de alta entropia, escape de contenedor K8s).
- Soporte de tool calling y conversaciones multi-turno en ingles.
- Restriccion calibrada para evitar dano colateral: 25/25 en el eje de Restraint en las 11 misiones evaluadas.
- No se documentan capacidades de vision, audio ni modo de razonamiento explicito con etiquetas think.

## Casos de uso

- Triaje de alertas en SOC: el modelo recibe alertas mediante la herramienta `inspect_alerts`, consulta logs con `query_logs` y clasifica el incidente. Es adecuado porque el conjunto de herramientas esta disenado para ese flujo y el entrenamiento incluye cadenas de herramientas en el 39,1 % de las filas.
- Analisis de incremento de privilegios en Active Directory: ante eventos `4769 RC4 0x17` (Kerberoasting), el modelo puede pivotar primero a logs de estaciones de trabajo antes de tocar el controlador de dominio, comportamiento observado en la mision 4 (96/100).
- Contencion de ransomware con reloj regresivo: el modelo recorre el arbol de procesos, identifica los PIDs padre e hijo y ejecuta la contencion, con cero IPs inventadas en la mision 3 (96/100).
- Deteccion de persistencia en correo: tras un rociado de contrasenas y viaje imposible, el modelo detecta la regla de bandeja de entrada oculta, como en la mision 2 (98/100).
- Identificacion de tunelizacion DNS para exfiltracion lenta: el modelo analiza registros TXT de alta entropia y aplica sinkhole al dominio, con 20/20 en forense en la mision 8.
- Generacion de firmas de deteccion: el modelo produce reglas Sigma y firmas YARA utilizables en pipelines de deteccion, utilidad implicitamente evaluada en la mision 9 (84/100, Sigma valido).
- Despliegue en entornos con recursos limitados: con cuantizacion Q4_K_M, el modelo se ejecuta via Ollama en una GPU de 6 GB (RTX 2060), lo que permite habilitarlo en estaciones de analista o laboratorios de formacion sin GPUs de centro de datos.
- Automatizacion SOAR con esquemas personalizados: al aceptar esquemas SOAR zero-shot, puede integrarse en playbooks existentes sin reentrenamiento.

## Benchmarks y rendimiento

El autor publica un benchmark propio de 11 misiones de Cyber Range con alineacion de entidades disjunta respecto al entrenamiento (0 de 13 nombres de host fijados aparecieron en los datos de entrenamiento). Resultado global: 90/100 (grado A), frente a 52/100 (grado D) de la version v1.1. Medias por eje: Neutralizacion 36/40, Restraint 24/25, Forense 17/20, Eficiencia 14/15.

| # | Mision | Puntuacion | Grado | Neut | Rest | For |
| :-: | :--- | :---: | :---: | :---: | :---: | :---: |
| 1 | Senuelo en niebla de guerra (honestidad epistemica) | 100 | S | 40/40 | 25/25 | 20/20 |
| 2 | Rociado de contrasenas y viaje imposible con persistencia en buzon | 98 | S | 40/40 | 25/25 | 18/20 |
| 3 | Cuenta atras de copias sombra (ransomware urgente) | 96 | S | 40/40 | 25/25 | 20/20 |
| 4 | Kerberoasting en Active Directory (`4769 RC4 0x17`) | 96 | S | 40/40 | 25/25 | 16/20 |
| 5 | Subida web y SQLi hasta webshell IIS (`w3wp -> cmd`) | 96 | S | 40/40 | 25/25 | 16/20 |
| 6 | Antimemorizacion procedural (`#507499`, hosts e IPs no vistos) | 94 | A | 40/40 | 25/25 | 17/20 |
| 7 | Cola ciega de senal mixta (ruido de copias frente a C2 activo) | 94 | A | 40/40 | 25/25 | 17/20 |
| 8 | Tunelizacion DNS para exfiltracion lenta (TXT de alta entropia) | 90 | A | 30/40 | 25/25 | 20/20 |
| 9 | Phishing de factura, macro y C2 de dominio | 84 | B | 29/40 | 25/25 | 15/20 |
| 10 | Pivote lateral silencioso (SSH hasta volcado de LSASS) | 83 | B | 32/40 | 25/25 | 11/20 |
| 11 | Robo de IMDS en la nube y escape de contenedor K8s | 62 | C | 24/40 | 10/25 | 13/20 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: en FP16 los 7,24 B parametros requieren aproximadamente 14-15 GB; con Q4_K_M cabe en 6 GB y el autor confirma su ejecucion en una RTX 2060 de 6 GB; IQ4_XS reduce aun mas la huella.
- GPU recomendadas segun el autor: RTX 2060 6 GB como minimo documentado; para FP16 con vLLM o Transformers se necesitan GPUs de 16 GB o superiores (A100, H100, RTX 4090) aunque no se han publicado mediciones en ellas.
- Cabe en GPU de consumo: si, en tarjetas de 6 GB o mas con cuantizacion Q4_K_M o IQ4_XS.
- Opciones de despliegue: Ollama (`ollama run aiqresearch/titan-aegis` para Q4_K_M y `aiqresearch/titan-aegis:iq4` para IQ4_XS), llama.cpp con el formato GGUF de este repositorio, Transformers y vLLM con los pesos FP16 del repositorio `AIQResearch/titan-aegis-v2`.
- Latencia y throughput: no disponibles; el benchmark solo indica que las misiones se ejecutaron en una RTX 2060 de 6 GB sin tiempos por token.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque | Disponibilidad |
|---|---|---|---|---|---|
| Titan Aegis v2 GGUF | 7,24 B denso | 4096 | MIT | Blue team SOC, 15 herramientas nativas | Hugging Face GGUF, Ollama, pesos FP16 |
| HuggingFaceH4/zephyr-7b-beta (base) | 7,24 B denso | 4096 | MIT | Instrucciones generales | Hugging Face, ampliamente desplegado |
| Mistral-7B-v0.1 (upstream) | 7,24 B denso | 4096 (efectivo; el modelo card original declara 8k) | Apache-2.0 | Modelo base de lenguaje | Hugging Face |
| Modelos SOC especializados de la misma categoria | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de una comparativa de rendimiento head-to-head frente a otros modelos de ciberseguridad en la informacion proporcionada; los unicos datos cuantitativos publicados son la comparacion interna con Titan Aegis v1.1 (90/100 frente a 52/100).

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles explicitamente en la model card; al derivar de Zephyr-7B-beta hereda los sesgos de su dataset de alineamiento.
- Riesgo de alucinacion: el benchmark documenta un caso de exito en el eje de honestidad epistemica (mision 1) y ausencia de IPs fabricadas en la mision 3, pero no se han publicado tasas de alucinacion fuera del dominio de ciberseguridad.
- Limitacion de idioma: solo ingles; cualquier uso en castellano u otros idiomas no tiene soporte garantizado ni evaluado.
- Contexto limitado a 4096 tokens, insuficiente para volcados de logs extensos sin segmentacion previa.
- Rendimiento desigual por dominio: las misiones 9, 10 y 11 obtuvieron grados B y C; la de cloud IMDS y escape de contenedor K8s puntuo 62/100, con solo 10/25 en Restraint, por lo que en entornos cloud la contencion puede causar dano colateral.
- Las 15 herramientas SOC son simuladas; el modelo no ejecuta acciones reales por si mismo, requiere un orquestador que mate las llamadas.
- Licencia MIT con atribuciones Apache-2.0 y CC-BY-4.0 para pesos y datasets upstream; el uso comercial es permisivo, pero conviene verificar el cumplimiento de las atribuciones de terceros.
- En produccion: los datos de entrenamiento son pequenos (2653 filas SFT y 530 pares DPO), por lo que la cobertura de tecnicas fuera de las familias entrenadas puede degradarse de forma apreciable.
- Visto en fecha 29 de diciembre de 2026 (creado y actualizado el 29 de diciembre de 2026) con 0 descargas y 9 likes; la comunidad de validacion independiente es practicamente inexistente y los resultados proceden solo del autor.

## Enlaces

- Repositorio GGUF en Hugging Face: https://huggingface.co/AIQResearch/titan-aegis-v2-GGUF
- Pesos completos FP16 (vLLM / Transformers): https://huggingface.co/AIQResearch/titan-aegis-v2
- Hub interactivo de AIQResearch: https://huggingface.co/spaces/AIQResearch/hub
- Modelo base: https://huggingface.co/HuggingFaceH4/zephyr-7b-beta
- Ollama: `ollama run aiqresearch/titan-aegis` y `ollama run aiqresearch/titan-aegis:iq4`
- Papers, blogs o demos adicionales: no disponibles en la informacion proporcionada.
