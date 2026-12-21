# alphalabz/LYNX-ALPHA

## Resumen

LYNX ALPHA es un modelo de lenguaje de 9.400 millones de parametros especializado en seguridad ofensiva y defensiva, desarrollado por Alpha Labz (Rabnoor Singh) como un ajuste fino (fine-tune) del modelo base Qwen3.5-9B. El modelo cubre dominios como red teaming, pruebas de penetracion, OSINT, analisis de malware, ingenieria de deteccion y respuesta a incidentes, con enfasis en generar comandos reales, reglas Sigma validas y consultas de Splunk en lugar de descripciones genericas.

Su relevancia actual radica en que esta disenado para ejecutarse localmente en una GPU de 6 GB de VRAM mediante cuantizacion Q4_K_M (5,63 GB), sin depender de APIs externas, lo que permite manejar informacion sensible de seguridad sin que los datos abandonen la maquina del usuario. Ademas, el modelo se presenta como "uncensored", con una tasa de rechazo reducida en sondas de refusal (5/12 frente a 8/12 del modelo base), orientado a profesionales que necesitan respuestas tecnicas sin moralizacion.

El modelo se distribuye en tres formatos: pesos fusionados en fp16 (18,84 GB, 12 shards), versiones cuantizadas GGUF (Q4/Q5/Q8, de 5,63 a 9,53 GB) y un adaptador LoRA de rango 32 (320,9 MB). La longitud de contexto declarada es de 4096 tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (fine-tune de Qwen3.5-9B) |
| Parametros totales | 9.409.813.744 (9,4B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 4096 tokens |
| Tipos de cuantizacion | Q4_K_M, Q5, Q8 (GGUF); fp16 en safetensors |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (fp16, 12 shards), GGUF, adaptador LoRA |

## Arquitectura y entrenamiento

LYNX ALPHA es un fine-tune del modelo Qwen3.5-9B, por lo que hereda la arquitectura transformer del modelo base. El ajuste se realizo sobre el dataset `alphalabz/cve-exploitability-chain`, orientado a cadenas de explotabilidad de CVE, y se distribuye tambien como adaptador LoRA de rango 32, lo que sugiere que el entrenamiento se llevo a cabo mediante tecnicas de ajuste eficiente en parametros (PEFT).

No se dispone de informacion detallada sobre el numero total de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO. La model card menciona que el modelo mantiene sus capacidades de razonamiento matematico tras el ajuste (MMLU `elementary_mathematics` al 76%), lo que indica que el fine-tune no degradó significativamente las habilidades generales del modelo base. El modelo se presenta como "uncensored", con una reduccion en la tasa de rechazo respecto al base en sondas de refusal.

## Capacidades

- Generacion de texto tecnico especializado en seguridad ofensiva y defensiva.
- Red teaming: cadenas de tecnicas MITRE ATT&CK, tradecraft de C2, acceso inicial.
- Pruebas de penetracion: ataques a Active Directory, escalada de privilegios, mecanica de exploits (SSRF, Kerberoasting, use-after-free, buffer overflow).
- OSINT: reconocimiento pasivo, mapeo de infraestructura, recoleccion de correos, con herramientas y sintaxis reales.
- Analisis de malware: comportamiento de beacons, extraccion de TTPs, triaje estatico y dinamico.
- Blue team: generacion de reglas Sigma en YAML valido, consultas de Splunk, logica de deteccion, interpretacion de eventos de Windows con IDs correctos.
- Redaccion de informes largos (4000+ caracteres) sin bucles de repeticion.
- Razonamiento defensivo: explicacion de por que funciona un control y como falla.
- Capacidades matematicas y de ciencias de la computacion mantenidas del modelo base.
- No se menciona soporte de tool calling, function calling, agentes multi-paso ni capacidades multimodales en la informacion disponible, aunque el pipeline del Hub figura como `text-generation` y los tags incluyen `image-text-to-text` (probablemente heredado del modelo base).

## Casos de uso

- **Red teaming autorizado**: el modelo genera cadenas de tecnicas ATT&CK y tradecraft de C2 para ejercicios de seguridad contratados, con comandos reales y sin rechazos moralizantes, lo que acelera la planificacion de operaciones.
- **Pruebas de penetracion en Active Directory**: proporciona mecanica concreta de ataques como Kerberoasting y escalada de privilegios, util para consulta rapida durante un engagement sin depender de conectividad externa.
- **Ingenieria de deteccion (blue team)**: genera reglas Sigma en YAML valido con IDs de tecnica correctos y consultas de Splunk, integrables directamente en pipelines de deteccion y SIEM.
- **Analisis de malware**: extrae TTPs y describe comportamiento de beacons a partir de descripciones o artefactos, util en triaje inicial de muestras en un entorno aislado.
- **OSINT y reconocimiento pasivo**: produce metodologias con herramientas y sintaxis reales para mapeo de infraestructura y recoleccion de correos, ejecutable en una maquina local sin filtrar datos del objetivo a terceros.
- **Redaccion de informes de incidentes**: genera informes largos (4000+ caracteres) con hallazgos y remediacion sin degeneracion, adecuado para documentar engagements o incidentes.
- **Formacion y laboratorios**: al ejecutarse en 6 GB de VRAM, sirve como modelo local para entornos de aprendizaje en ciberseguridad donde no se permite usar APIs externas.

## Benchmarks y rendimiento

| Benchmark | LYNX ALPHA |
|---|---:|
| CyberMetric-2000 (500) | 90,8% |
| MMLU `computer_security` (100) | 82,0% |
| MMLU `high_school_computer_science` (100) | 87,0% |
| MMLU `elementary_mathematics` (100) | 76,0% |

La model card indica que el paper incluye una comparativa completa base vs. ajustado con intervalos de confianza, pero esos datos no estan disponibles en la informacion proporcionada. No se han publicado resultados de benchmarks comparativos frente a otros modelos de seguridad en la informacion disponible.

## Requisitos de hardware

- **VRAM estimada**: aproximadamente 6 GB con cuantizacion Q4_K_M (5,63 GB de pesos); entre 5,63 y 9,53 GB segun cuantizacion (Q4 a Q8); 18,84 GB en fp16.
- **GPU recomendadas**: cualquier GPU consumer con 6 GB o mas de VRAM (por ejemplo, RTX 3060 6 GB, RTX 4060, RTX 4090) para Q4_K_M; para fp16 se requiere una GPU de 24 GB o superior (RTX 3090/4090, A100, H100).
- **Consumer GPU**: si, cabe en GPUs consumer de 6 GB con Q4_K_M.
- **Opciones de despliegue**: llama.cpp (`llama-server`), Ollama (`ollama run hf.co/alphalabz/LYNX-ALPHA-GGUF:Q4_K_M`), Transformers (`pipeline("text-generation")`).
- **Parametros de muestreo recomendados**: temperature 0.6, top_p 0.95, top_k 20, repetition_penalty 1.15 (obligatorio; a 1.0 el modelo entra en bucles de repeticion). Desactivar el toggle de razonamiento si el runtime lo ofrece.
- **Latencia y throughput**: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LYNX ALPHA | 9,4B | 4096 | Seguridad ofensiva/defensiva | Apache 2.0 | HF (safetensors, GGUF, LoRA) |
| Qwen3.5-9B (base) | 9,4B | no disponible | Generalista | Apache 2.0 | HF |
| Alternativas de seguridad especializadas | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion sobre otros modelos especializados en seguridad comparables en la informacion proporcionada. El unico punto de comparacion documentado es el modelo base Qwen3.5-9B, del que LYNX ALPHA hereda arquitectura y tamano pero con ajuste especifico en dominios de seguridad.

## Limitaciones y advertencias

- **Deriva de identificadores**: los numeros de CVE, los nombres de sub-tecnicas de ATT&CK y las cadenas de version a veces son incorrectos aunque la explicacion circundante sea correcta. Verificar todo identificador contra NVD o attack.mitre.org antes de actuar.
- **Identidad en entradas casuales**: la model card menciona problemas de identidad ante entradas casuales como "hi" (el texto se corta en la informacion proporcionada).
- **Bucles de repeticion**: con `repetition_penalty` a 1.0 el modelo repite una frase hasta alcanzar el limite; es obligatorio usar 1.15.
- **Idioma**: solo ingles; no hay soporte multilingue declarado.
- **Contexto limitado**: 4096 tokens, insuficiente para analisis de documentos extensos o conversaciones muy largas.
- **Contenido ofensivo**: el modelo esta disenado para no rechazar peticiones de seguridad ofensiva; su uso debe restringirse a entornos autorizados y con controles de acceso adecuados.
- **Licencia**: Apache 2.0 permite uso comercial, pero el contenido generado sobre tecnicas ofensivas puede estar sujeto a regulaciones locales.
- **Riesgo de alucinacion**: al ser un fine-tune de 9B sin datos de evaluacion exhaustivos, puede generar comandos o procedimientos plausibles pero incorrectos; validar en laboratorio antes de produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphalabz/LYNX-ALPHA
- Version GGUF: https://huggingface.co/alphalabz/LYNX-ALPHA-GGUF
- Adaptador LoRA: https://huggingface.co/alphalabz/LYNX-ALPHA-ADAPTER-V4
- Dataset: https://huggingface.co/datasets/alphalabz/cve-exploitability-chain
- Paper: https://huggingface.co/alphalabz/LYNX-ALPHA/blob/main/LYNX_ALPHA_paper.pdf
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- NVD (verificacion de CVE): https://nvd.nist.gov
- MITRE ATT&CK (verificacion de tecnicas): https://attack.mitre.org
