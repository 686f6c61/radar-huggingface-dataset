# alphalabz/LYNX-ALPHA

## Resumen

LYNX-ALPHA es un ajuste fino (fine-tune) de seguridad ofensiva y defensiva desarrollado por Alpha Labz (Rabnoor Singh) sobre el modelo base Qwen/Qwen3.5-9B. Está diseñado para tareas de red teaming, pentesting, OSINT, análisis de malware y detección (blue team), con respuestas técnicas directas y sin rechazos moralizantes. Su propuesta principal es ejecutarse en local con unos 6 GB de VRAM en cuantización Q4_K_M, evitando el envío de datos sensibles a APIs de terceros.

El modelo tiene 9.409.813.744 parámetros y una ventana de contexto de 4096 tokens, según indica la model card. Se distribuye en tres variantes: pesos fusionados en fp16 (18,84 GB, 12 shards), versiones cuantizadas GGUF (de 5,63 GB a 9,53 GB) y un adaptador LoRA de rango 32 (320,9 MB). La licencia es Apache 2.0 y el único idioma declarado es el inglés.

Es relevante ahora porque cubre un nicho concreto —herramientas ofensivas y de detección con salida accionable (reglas Sigma en YAML válido, consultas Splunk, comandos reales)— manteniendo capacidades de razonamiento general del modelo base. El autor publica además un dataset propio (alphalabz/cve-exploitability-chain) y un breve informe en PDF con la comparativa base frente a ajustado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer basada en Qwen3.5-9B (tipo qwen3_5); detalles internos no disponibles |
| Parametros totales | 9.409.813.744 (9B) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | 4096 tokens (según model card) |
| Tipos de cuantizacion | GGUF Q4_K_M, Q5, Q8 (repositorio GGUF separado); fp16 en pesos fusionados |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (fp16, 12 shards, 18,84 GB); GGUF; adaptador LoRA (rank 32, 320,9 MB) |

| Parametro adicional | Valor |
|---|---|
| Pipeline | text-generation (image-text-to-text en tags) |
| Modelo base | Qwen/Qwen3.5-9B |
| Dataset de ajuste | alphalabz/cve-exploitability-chain |
| Tamano del repo | 18,8 GB |
| Descargas / likes | 596 descargas, 3 likes |
| Fecha de creacion / actualizacion | 2026-10-22 / 2026-12-29 |

## Arquitectura y entrenamiento

LYNX-ALPHA es un fine-tune del modelo Qwen3.5-9B. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. El autor menciona el dataset alphalabz/cve-exploitability-chain como material de ajuste orientado a cadenas de explotación de vulnerabilidades.

La model card destaca que el ajuste preservó el razonamiento matemático del modelo base (76,0 % en MMLU elementary_mathematics) mientras aumentaba el conocimiento en seguridad. También señala que el comportamiento de rechazo se redujo (5/12 frente a 8/12 en una prueba de rechazo), lo que se presenta como capacidad deliberada del ajuste. Existe una comparativa base frente a ajustado con intervalos de confianza en el informe PDF enlazado.

## Capacidades

- Red teaming: cadenas de técnicas ATT&CK, tradecraft de C2 y acceso inicial.
- Pentesting: ataques a Active Directory, escalada de privilegios y mecánica de exploits (SSRF, Kerberoasting, use-after-free, buffer overflow).
- OSINT: reconocimiento pasivo, mapeo de infraestructura y recolección de correos.
- Análisis de malware: comportamiento de beacons, extracción de TTP y triaje estático y dinámico.
- Blue team: generación de reglas Sigma en YAML válido, consultas Splunk y lógica de detección.
- Interpretación de eventos de Windows con identificadores de evento correctos.
- Informes largos de incidentes (más de 4000 caracteres) sin bucles de repetición.
- Identificadores ATT&CK de técnica padre fiables.
- Modo de razonamiento: el autor recomienda desactivar cualquier conmutador de razonamiento en el runtime; no se especifica el mecanismo interno.
- Soporte de tool calling o function calling: no disponible (no se menciona).
- Capacidades de agentes o razonamiento multi-paso: no disponible (no se menciona).
- Capacidades multilingües: solo inglés declarado.

## Casos de uso

- Generación de reglas de detección: el modelo produce YAML Sigma válido con identificadores de técnica ATT&CK, integrable directamente en pipelines de SIEM (por ejemplo Splunk) para equipos blue team.
- Ejercicios de red team en local: al ejecutarse con unos 6 GB de VRAM en Q4_K_M, permite planificar cadenas de ataque y tradecraft de C2 sin que los datos del ejercicio salgan de la máquina del operador.
- Redacción de informes de incidente: con respuestas de más de 4000 caracteres y sin degeneración, sirve para generating informes largos de hallazgos y remediación a partir de notas de triaje.
- Análisis triaje de malware: extracción de TTP y descripción del comportamiento de beacons para clasificar muestras en fases iniciales de análisis.
- Reconocimiento OSINT: generación de metodología, sintaxis de herramientas y mapas de infraestructura en escenarios de recopilación pasiva.
- Laboratorios de formación en seguridad: modelo local sin moralización, utilizado en entornos de práctica para explicar mecánica de exploits y defensas asociadas.
- Auditoría de Active Directory: guiones y razonamiento sobre vectores de escalada de privilegios y ataques como Kerberoasting, con comandos concretos en lugar de descripciones abstractas.

## Benchmarks y rendimiento

| Benchmark | LYNX ALPHA |
|---|---:|
| CyberMetric-2000 (subconjunto de 500) | 90,8 % |
| MMLU `computer_security` (100) | 82,0 % |
| MMLU `high_school_computer_science` (100) | 87,0 % |
| MMLU `elementary_mathematics` (100) | 76,0 % |

No se han publicado en la información disponible resultados comparativos con otros modelos en estos benchmarks; la comparativa base frente a ajustado, junto con intervalos de confianza, está en el informe PDF del autor.

## Requisitos de hardware

- VRAM estimada: unos 6 GB en cuantización Q4_K_M (peso de 5,63 GB); entre 5,63 GB y 9,53 GB según la cuantización GGUF elegida (Q4 a Q8); 18,84 GB para los pesos fp16.
- GPU recomendadas: no se especifican modelos concretos en la información; el autor enfatiza el requisito de 6 GB de VRAM, por lo que entra en GPUs de gama media y alta de consumo.
- Cabe en GPU de consumo: sí, en cuantización Q4_K_M con al menos 6 GB de VRAM según el autor.
- Opciones de despliegue: llama.cpp (llama-server con `-ngl 99 -c 4096`), Transformers con pipeline `text-generation`, Ollama (`hf.co/alphalabz/LYNX-ALPHA-GGUF:Q4_K_M`). No se mencionan vLLM ni TGI.
- Parámetros de generación recomendados: `repetition_penalty 1.15` (el autor lo marca como obligatorio), temperatura 0,6, top_p 0,95, top_k 20, y modo de razonamiento desactivado si el runtime lo permite.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| LYNX-ALPHA | 9B | 4096 | Apache 2.0 | Fine-tune de Qwen3.5-9B para seguridad ofensiva y defensiva |
| Qwen/Qwen3.5-9B (base) | 9B | No disponible | No disponible en esta información | Modelo base del ajuste; el autor reporta rechazo 8/12 frente a 5/12 del ajustado en una prueba de rechazo |
| LYNX-ALPHA GGUF | 9B | 4096 | Apache 2.0 | Variantes cuantizadas Q4/Q5/Q8 (5,63 GB a 9,53 GB) del mismo modelo |
| LYNX-ALPHA ADAPTER-V4 | LoRA rank 32 | 4096 | Apache 2.0 | Adaptador de 320,9 MB sobre el base |

No se dispone de datos de otros modelos de seguridad comparables en la información proporcionada.

## Limitaciones y advertencias

- Deriva de identificadores: el propio autor advierte de que los números CVE, los nombres de sub-técnicas de ATT&CK y las cadenas de versión pueden ser incorrectos aunque la explicación sea correcta. Recomienda verificar cada identificador en NVD o attack.mitre.org antes de actuar.
- Identidad en entradas informales: ante saludos o respuestas cortas (por ejemplo "hi", "thanks", "ok") el modelo responde hablando de sí mismo en lugar de mantener conversación casual; es un artefacto del entrenamiento.
- Degeneración sin penalización: con `repetition_penalty` a 1,0 el modelo repite una frase hasta alcanzar el límite de generación; el autor indica que 1,15 es necesario.
- Contexto limitado: 4096 tokens, reducido para tareas con documentos largos o conversaciones prolongadas.
- Idioma: solo inglés declarado; no hay garantía de rendimiento en castellano.
- Sesgos y alucinaciones: la model card no detalla sesgos conocidos; el riesgo de alucinación se manifiesta especialmente en identificadores técnicos, como se indica en la sección de fallos.
- Licencia: Apache 2.0 permite uso comercial; no obstante, el modelo está orientado a contenido de seguridad ofensiva (explotación, malware, C2), por lo que su uso en producción debe enmarcarse en contextos autorizados y con revisión legal.
- Modo de razonamiento: si el runtime lo activa, el autor recomienda desactivarlo; no se detalla el efecto exacto.
- Supusable peligrosidad: el ajuste reduce rechazos de forma deliberada (5/12 frente a 8/12); en entornos no supervisados esto aumenta la probabilidad de generar instrucciones de ataque que deben tratarse con controles de acceso.

## Enlaces

- Repositorio principal: https://huggingface.co/alphalabz/LYNX-ALPHA
- Repositorio GGUF: https://huggingface.co/alphalabz/LYNX-ALPHA-GGUF
- Repositorio del adaptador: https://huggingface.co/alphalabz/LYNX-ALPHA-ADAPTER-V4
- Informe PDF: https://huggingface.co/alphalabz/LYNX-ALPHA/blob/main/LYNX_ALPHA_paper.pdf
- Dataset de ajuste: alphalabz/cve-exploitability-chain (referenciado en los metadatos del Hub)
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
