# alphalabz/LYNX-ALPHA

## Resumen
LYNX ALPHA es un modelo de lenguaje especializado en seguridad ofensiva y defensiva, desarrollado por Rabnoor Singh (Alpha Labz) mediante un ajuste fino (fine-tuning) del modelo base Qwen3.5-9B de Alibaba. Su objetivo es cubrir dominios técnicos de ciberseguridad como red teaming, pentesting, OSINT, análisis de malware, ingeniería de detección y respuesta ante incidentes, ofreciendo respuestas técnicas detalladas sin rechazos moralizantes.

El modelo se presenta con un enfoque claramente práctico: busca ejecutarse en hardware de consumo (6 GB de VRAM con cuantización Q4_K_M) y generar informes extensos (superando los 4.000 caracteres) sin bucles de repetición, además de producir reglas Sigma válidas y comandos reales para herramientas de seguridad.

Con 9.409.813.744 parámetros totales (aproximadamente 9,4 mil millones), una ventana de contexto declarada de 4.096 tokens y licencia Apache 2.0, LYNX ALPHA es relevante porque permite a equipos de seguridad y desarrolladores ejecutar análisis y asistencia técnica local sin depender de APIs externas ni enviar datos sensibles a terceros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.5-9B, según modelo base) |
| Parametros totales | 9.409.813.744 (~9,4B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4.096 tokens |
| Tipos de cuantizacion | Q4_K_M, Q5, Q8 (disponibles en GGUF); fp16 en pesos fusionados |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (12 shards, 18,84 GB fp16); GGUF (5,63 GB a 9,53 GB); adaptador LoRA rank 32 (320,9 MB) |

## Arquitectura y entrenamiento
LYNX ALPHA es un ajuste fino del modelo base Qwen3.5-9B de Alibaba. El autor no detalla en la información disponible la arquitectura exacta del modelo base (más allá de estar etiquetado como qwen3_5 y usar transformers), pero se trata de un transformer de 9,4 mil millones de parámetros con capacidades de generación de texto y, según los tags del Hub, de imagen-texto-a-texto (image-text-to-text).

El entrenamiento se realizó sobre el dataset `alphalabz/cve-exploitability-chain`, orientado a cadenas de explotación de CVE. La model card menciona que el modelo mantiene capacidades de razonamiento general (por ejemplo, matemáticas elementales al 76% en MMLU) tras el ajuste fino, y que en una prueba de rechazo reduce las negativas de 8/12 (base) a 5/12. También recomienda desactivar cualquier toggle de razonamiento del runtime y usar `repetition_penalty` de 1.15 para evitar degeneración en respuestas largas. No se especifican en la información disponible datos como número total de tokens de entrenamiento, composición exacta del dataset ni si se aplicó RLHF o DPO.

## Capacidades
- Red teaming: generación de cadenas de técnicas ATT&CK, tácticas de comando y control (C2) y acceso inicial.
- Pentesting: ataques a Active Directory, escalada de privilegios y mecánicas de explotación.
- OSINT: reconocimiento pasivo, mapeo de infraestructura y recolección de correos electrónicos.
- Análisis de malware: extracción de TTPs, análisis de comportamiento de beacons y triaje estático/dinámico.
- Blue team y detección: producción de reglas Sigma en YAML válido, consultas Splunk y lógica de detección.
- Informes extensos: redacción de informes de incidentes de más de 4.000 caracteres sin degeneración.
- Interpretación de eventos de Windows con IDs y significados correctos.
- Razonamiento defensivo: explicación de por qué funciona un control y cómo falla.
- Tool calling / function calling: no disponible en la información proporcionada.
- Capacidades multi-turno y agentes: lenguaje conversacional, pero sin detalles explícitos sobre soporte de agentes multi-paso.
- Modo de razonamiento: la model card recomienda desactivar el toggle de razonamiento; no se detallan etiquetas think en la información disponible.
- Multilingüismo: solo inglés.

## Casos de uso
- Automatización de análisis de vulnerabilidades: el modelo puede recibir la descripción de una CVE y generar una cadena de explotación paso a paso con comandos reales, útil para equipos de pentesting que documentan prueba de conceptos.
- Ingeniería de detección: generar reglas Sigma en YAML válido con IDs de técnicas ATT&CK correctos para integrarlas en pipelines de SIEM y validar la cobertura de detección.
- Respuesta a incidentes local: al ejecutarse con 6 GB de VRAM y sin API externa, permite redactar informes de incidentes extensos sin enviar datos confidenciales a terceros.
- Análisis de malware: ayuda a extraer TTPs y comportamiento de beacons a partir de descripciones de muestras, acelerando el triaje inicial de un analista.
- OSINT en investigaciones autorizadas: asiste en metodologías de reconocimiento pasivo con herramientas y sintaxis reales (por ejemplo, consultas de infraestructura y recolección de correos).
- Formación y laboratorios de seguridad: en entornos de red team o CTF, el modelo explica mecanismos como SSRF, Kerberoasting o buffer overflow con comandos aplicables.
- Automatización de consultas defensivas: puede generar y depurar consultas Splunk para detección de eventos sospechosos en entornos Windows.

## Benchmarks y rendimiento

| Benchmark | LYNX ALPHA |
|---|---:|
| CyberMetric-2000 (500) | 90,8 % |
| MMLU `computer_security` (100) | 82,0 % |
| MMLU `high_school_computer_science` (100) | 87,0 % |
| MMLU `elementary_mathematics` (100) | 76,0 % |

La model card indica que se incluye una comparación completa entre modelo base y ajustado, con intervalos de confianza, en el paper enlazado (`LYNX_ALPHA_paper.pdf`). No se han publicado más resultados comparativos con otros modelos en la información disponible.

## Requisitos de hardware
- VRAM estimada: 6 GB para inferencia con cuantización Q4_K_M (archivo GGUF de 5,63 GB). Las versiones Q5 y Q8 requieren hasta 9,53 GB.
- GPU recomendadas: no disponible explícitamente en la información; en función del tamaño, cabría en GPUs de consumo como RTX 3060 (12 GB) o RTX 4060 (8 GB) con Q4_K_M.
- Cabe en GPU de consumo: sí, según la model card, con 6 GB de VRAM usando Q4_K_M.
- Opciones de despliegue: llama.cpp (`llama-server`), Transformers (`pipeline("text-generation")`), Ollama (`hf.co/alphalabz/LYNX-ALPHA-GGUF:Q4_K_M`). No se mencionan vLLM ni TGI en la información disponible.
- Latencia y throughput estimados: no disponibles en la información proporcionada.
- Ajustes recomendados: temperatura 0,6, top_p 0,95, top_k 20, `repetition_penalty` 1,15, contexto 4.096 y, si el runtime lo permite, desactivar el toggle de razonamiento.

## Comparativa con modelos similares
No se dispone de datos comparativos con otros modelos en la información proporcionada. La model card solo compara LYNX ALPHA con su propio modelo base (Qwen3.5-9B) en comportamiento de rechazo (5/12 frente a 8/12) y menciona que el paper incluye la comparación base-frente-ajustado. No se dispone de resultados de modelos alternativos de seguridad ofensiva en el material facilitado.

## Limitaciones y advertencias
- Los identificadores técnicos (números CVE, nombres de sub-técnicas ATT&CK y cadenas de versión) pueden desviarse o ser incorrectos aunque la explicación circundante sea correcta; se recomienda verificar cada identificador en NVD o attack.mitre.org antes de usarlo.
- Riesgo de alucinación en identificadores y datos concretos de vulnerabilidades.
- En entradas casuales (como un simple "hi"), el comportamiento puede ser inconsistente; la model card no detalla este punto en la información disponible.
- El modelo está orientado a seguridad ofensiva y tiene comportamiento "uncensored" (sin moralizar); su uso debe limitarse a entornos autorizados (pentesting con permiso, laboratorios, red teaming) y cumplir la legislación aplicable.
- Solo soporta inglés; no hay soporte multilingüe declarado.
- Ventana de contexto limitada a 4.096 tokens, insuficiente para documentos muy extensos.
- Requiere `repetition_penalty` de 1,15 en la práctica para evitar bucles de repetición; sin ese ajuste, puede repetir una frase hasta alcanzar el límite de tokens.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantías ni análisis de idoneidad técnica; la verificación de las salidas es responsabilidad del usuario.

## Enlaces
- Modelo principal: https://huggingface.co/alphalabz/LYNX-ALPHA
- Versión GGUF: https://huggingface.co/alphalabz/LYNX-ALPHA-GGUF
- Adaptador LoRA: https://huggingface.co/alphalabz/LYNX-ALPHA-ADAPTER-V4
- Paper (PDF): https://huggingface.co/alphalabz/LYNX-ALPHA/blob/main/LYNX_ALPHA_paper.pdf
- Dataset: https://huggingface.co/datasets/alphalabz/cve-exploitability-chain
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- NVD (verificación de CVEs): https://nvd.nist.gov
- MITRE ATT&CK (verificación de técnicas): https://attack.mitre.org
