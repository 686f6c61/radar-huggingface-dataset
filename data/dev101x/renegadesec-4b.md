# dev101x/RenegadeSec-4B

## Resumen

RenegadeSec-4B es un adaptador LoRA especializado en ciberseguridad desarrollado por RenegadeCrew (autor `dev101x`) sobre el modelo base Qwen/Qwen3.5-4B. El modelo está orientado a tres áreas concretas: ingeniería de detección (reglas Sigma, consultas KQL para Microsoft Sentinel, EQL de Elastic), inteligencia de amenazas (CTI: extracción de técnicas MITRE ATT&CK, mapeo de CWE, referencia a CISA KEV) y seguridad de aplicaciones (parcheo seguro de código, análisis de vulnerabilidades).

La propuesta separa explícitamente dos capas: el modelo genera el texto y una aplicación de chat independiente (`renegadesec_chat.py` y `verifiers.py`) valida la estructura de las reglas Sigma y contrasta los identificadores ATT&CK con el catálogo oficial. Los verificadores son código determinista, no parte del modelo, y solo se aplican en la aplicación de chat; con Ollama o `transformers` las respuestas no se validan.

El adaptador tiene 42.467.328 parámetros entrenables con rango r=32 y alpha=64 sobre capas de atención y MLP. Es bilingüe inglés/español, se distribuye con licencia Apache 2.0 y dispone de cuantizaciones GGUF listas para Ollama (Q4_K_M, Q5_K_M, Q8_0). Es relevante ahora porque ofrece un asistente de detección ejecutable en hardware de consumo, con comprobaciones deterministas que reducen el riesgo de alucinación en identificadores críticos como ATT&CK, CWE y CVE.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen/Qwen3.5-4B) con adaptador LoRA PEFT sobre atención y MLP |
| Parametros totales | no disponible (modelo base Qwen3.5-4B; adaptador con 42.467.328 parámetros entrenables) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF: Q4_K_M (2,74 GB), Q5_K_M (3,09 GB), Q8_0 (4,48 GB); bf16 vía transformers |
| Idiomas soportados | Inglés y español |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) y GGUF (Ollama) |

## Arquitectura y entrenamiento

RenegadeSec-4B es un fine-tune LoRA (r=32, alpha=64) sobre Qwen/Qwen3.5-4B, aplicado a las capas de MLP y atención, con 42.467.328 parámetros entrenables. El modelo está entrenado y evaluado en modo no-thinking de Qwen3.5 (`enable_thinking=False`), con respuestas directas y deterministas; la model card recomienda usar el `Modelfile` incluido o `--reasoning-budget 0` en llama.cpp.

Los datos de entrenamiento se dividen por dominio: MITRE CWE Top 35 junto con 372 descripciones reales de vulnerabilidades de ProjectDiscovery Nuclei de CWE único (en inglés y español) para el mapeo de causa raíz. 400 descripciones STIX oficiales de Enterprise ATT&CK y pares contrastivos de sub-técnicas para la extracción de técnicas. 380 reglas Sigma reales de SigmaHQ validadas con análisis YAML estricto sin claves duplicadas, priorizando `|contains|all` y `OriginalFileName`. También incluye parcheo seguro de código, casos de Nginx `off-by-slash` (CWE-22), trampas de alucinación con registros benignos, triaje offline de Base64 UTF-16LE y defensa contra inyección de prompts indirecta en inglés y español. La model card cita evaluación frente a los benchmarks externos CTIBench, SecBench y Meta CyberSecEval 4 / CyberSOCEval.

El modelo original reporta 296/300 en el lector con grounding sobre 9 catálogos y 19/20 en fuera de distribución. La versión v1.0 añade un flujo de Auto-RAG en la aplicación con CISA KEV (2026.12.22), Nuclei 2024–2026, LOLBAS y consultas STIX de MITRE ATT&CK, con sugerencias STIX previas a la recuperación y verificación posterior de ATT&CK ID frente al nombre oficial.

## Capacidades

- Generación de texto técnico de ciberseguridad en inglés y español.
- Generación de reglas Sigma YAML con validación estructural (claves únicas, uso de `|contains|all`, campos de telemetría como Image, OriginalFileName, CommandLine y ParentImage).
- Generación de consultas KQL para Microsoft Sentinel y EQL para Elastic.
- Extracción de técnicas y sub-técnicas MITRE ATT&CK (CTIBench CTI-ATE) con verificación de identificador contra nombre oficial en la aplicación de chat.
- Mapeo de causa raíz CWE (CTIBench CTI-RCM).
- Razón técnica sobre LOLBAS, LOLRMM, Atomic Red Team, CISA KEV y controles NIST 800-53.
- Parcheo seguro de código y hardening de AppSec (incluye Nginx off-by-slash, CWE-22).
- Defensa contra inyección de prompts indirecta en inglés y español.
- Triaje offline de PowerShell `-EncodedCommand` en UTF-16LE (en la aplicación).
- Cadenas de razonamiento multi-step con modo no-thinking para respuestas deterministas.
- No consta soporte de visión, audio ni tool calling nativo del modelo en la información disponible.

## Casos de uso

- Generación de reglas Sigma para un SIEM: el modelo produce YAML estructuralmente válido a partir de una descripción de ataque y, en la aplicación, el verificador comprueba que no haya claves duplicadas antes de pasarlo a producción.
- Extracción de técnicas ATT&CK desde informes CTI: al pegar una descripción de amenaza en inglés o español, el modelo devuelve los identificadores Txxxx con nombre oficial; el verificador de la aplicación detecta mapeos erróneos como `T1558.002 — LSASS Memory`.
- Triaje de vulnerabilidades en un pipeline de AppSec: a partir de la descripción y el código vulnerable, el modelo asigna el CWE raíz y propone un parche seguro, apoyándose en datos reales de Nuclei para reducir falsos positivos.
- Traducción de telemetría de detección entre Microsoft Sentinel (KQL) y Elastic (EQL): útil en equipos SOC con SIEM híbrido o en migraciones de plataforma.
- Análisis de PowerShell ofuscado en un incidente: la aplicación decodifica `-EncodedCommand` en UTF-16LE offline y el modelo redacta un resumen de la técnica y los indicadores detectados.
- Respuesta a preguntas de threat hunting con grounding sobre CISA KEV y LOLBAS: el flujo Auto-RAG de la aplicación limita la referencia a fuentes actualizadas y abstiene cuando la CVE no es reconocida.
- Redacción de informes de purple team: el modelo produce descripciones técnicas bilingües de técnicas de ataque y controles NIST 800-53 asociados para documentación de ejercicios.
- Formación y concienciación de analistas: generación de escenarios de ataque sintéticos y explicaciones guiadas sobre técnicas de ejecución, sin necesidad de exponer datos sensibles.

## Benchmarks y rendimiento

| Evaluacion | Resultado |
|---|---|
| Lector con grounding sobre 9 catálogos (held-out) | 296/300 |
| Lector con grounding fuera de distribución (OOD) | 19/20 |
| Evaluacion externa con Q8_0 | 9/10 |
| Evaluacion externa con Q5_K_M | 8/10 |
| Evaluacion externa con Q4_K_M | 8/10 |

No se han publicado resultados detallados desglosados por benchmark (CTIBench, SecBench, CyberSecEval 4) en la información disponible, solo la mención de que el entrenamiento se realizó frente a ellos.

## Requisitos de hardware

- VRAM estimada: aproximadamente 2,8 GB con Q4_K_M, 3,2 GB con Q5_K_M y 4,6 GB con Q8_0 (tamaños de fichero GGUF; añadir overhead de contexto).
- En bf16 con `transformers` + PEFT se necesita cargar el modelo base Qwen3.5-4B completo, alrededor de 8 GB de VRAM.
- GPU recomendadas: RTX 4090, L4, A100, H100; cualquiera con más de 6 GB de VRAM ejecuta las cuantizaciones Q4_K_M y Q5_K_M.
- Cabe en GPU de consumo (RTX 3060 12 GB, RTX 4060 Ti, RTX 3080) y en CPU con Q4_K_M, donde se reportan 12,3 tok/s.
- Opciones de despliegue: Ollama (`ollama run hf.co/dev101x/RenegadeSec-4B-GGUF:Q4_K_M`), llama.cpp, `transformers` + `peft` en Python.
- Modo de ejecución recomendado: no-thinking (`enable_thinking=False`, `--reasoning-budget 0`), donde se ha medido el rendimiento reportado.
- La latencia del modo thinking no está documentada.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la información proporcionada. El único punto de referencia es el modelo base Qwen/Qwen3.5-4B, sobre el que se aplica el adaptador LoRA y que no está especializado en ciberseguridad.

| Aspecto | RenegadeSec-4B | Qwen/Qwen3.5-4B (base) | Alternativas especializadas en ciberseguridad |
|---|---|---|---|
| Parametros totales | Base 4B + 42,5 M entrenables | 4B | no disponible |
| Longitud de contexto | no disponible | no disponible | no disponible |
| Especializacion | Deteccion, CTI, AppSec, Sigma, ATT&CK, CWE | Generalista | no disponible |
| Licencia | Apache 2.0 | no disponible | no disponible |
| Formatos | LoRA PEFT + GGUF | safetensors | no disponible |
| Rendimiento | 296/300 grounded, 9/10 Q8_0 | no disponible | no disponible |

## Limitaciones y advertencias

- Las validaciones estructurales (ATT&CK, Sigma, abstención ante CVE desconocidas) solo funcionan en la aplicación de chat; con Ollama o `transformers` las respuestas salen sin comprobar.
- `STRUCTURE OK` significa que la regla Sigma está bien formada, no que detecte el ataque que describe.
- Riesgo de alucinación en CVE, ATT&CK IDs y CWE fuera de los catálogos entrenados; la model card reconoce trampas de alucinación con registros benignos como parte del entrenamiento.
- Modelo entrenado en modo no-thinking; usar el modo thinking degrada el comportamiento esperado y aumenta la variabilidad.
- Cobertura limitada a inglés y español; no se documenta soporte multilingüe adicional.
- Longitud de contexto no documentada; el modo Auto-RAG compensa en parte pero consume ventana.
- Solo texto: no hay capacidades de visión ni audio.
- Licencia Apache 2.0, sin restricciones de uso comercial conocidas, pero el modelo base Qwen3.5-4B tiene su propia licencia que conviene revisar.
- Modelo joven (creado el 22 de diciembre de 2026, 63 descargas, 1 like): sin adopción ni validación independiente.
- El proyecto está en v1.0 y el mantenimiento depende de un único autor; no hay garantías de soporte a largo plazo.

## Enlaces

- Hugging Face: https://huggingface.co/dev101x/RenegadeSec-4B
- Cuantizaciones GGUF: https://huggingface.co/dev101x/RenegadeSec-4B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Repositorio GitHub: https://github.com/renegadecrew/RenegadeSec-4B
- Aplicación de chat: https://github.com/renegadecrew/RenegadeSec-4B/blob/main/app/renegadesec_chat.py
- Verificadores: https://github.com/renegadecrew/RenegadeSec-4B/blob/main/app/verifiers.py
- Modelfile para Ollama: https://github.com/renegadecrew/RenegadeSec-4B/blob/main/Modelfile
- Demo en Colab: https://colab.research.google.com/github/renegadecrew/RenegadeSec-4B/blob/main/RenegadeSec-4B_v1_Colab_Demo.ipynb
- Perfil del autor en GitHub: https://github.com/DevCop95
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
