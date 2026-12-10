# AR-Security/hotsauce-hs1

## Resumen

Hotsauce HS.1 es un modelo de lenguaje de 32.000 millones de parámetros desarrollado por AR-Security, especializado en ciberseguridad ofensiva y defensiva. Se construye mediante fine-tuning supervisado sobre DeepSeek-R1-Distill-Qwen-32B, un modelo destilado de la familia DeepSeek-R1 con base arquitectónica Qwen2, y se orienta a tareas de penetration testing, red teaming, resolución de retos CTF y análisis de seguridad.

El modelo se entrena sobre un conjunto curado de más de 127.000 muestras de contenido de seguridad, incluyendo writeups de CTF, metodologías profesionales y material de investigación. Su propuesta diferencial es reducir los rechazos innecesarios ante consultas técnicas legítimas de profesionales autorizados, manteniendo respuestas directas y operativas sobre herramientas como Metasploit, Burp Suite, Nmap o Hashcat.

Es relevante porque la mayoría de los modelos generalistas aplican filtros de seguridad que degradan su utilidad en contextos de auditoría autorizada. Hotsauce HS.1 se posiciona como una alternativa de pesos abiertos bajo licencia Apache 2.0, con contexto de 8.000 tokens y un tamaño que permite despliegue en una única GPU de 24 GB mediante cuantización de 4 bits.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen2, destilado de DeepSeek-R1) |
| Parametros totales | 32.000 millones (32B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 8.192 tokens |
| Tipos de cuantizacion | BF16, 8-bit, 4-bit (QLoRA), GGUF Q4_K_M |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers); GGUF mencionado en la model card |
| Modelo base | deepseek-ai/DeepSeek-R1-Distill-Qwen-32B |
| Libreria | transformers |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer decoder-only de tipo denso con la estructura de Qwen2, heredada del checkpoint DeepSeek-R1-Distill-Qwen-32B. Ese modelo base incorpora la capacidad de razonamiento de DeepSeek-R1 destilada sobre Qwen2-32B, de modo que Hotsauce HS.1 conserva el modo de razonamiento paso a paso característico de la familia R1, incluyendo el uso de etiquetas think para delimitar el proceso interno de razonamiento.

El entrenamiento consiste en un fine-tuning supervisado sobre un dataset propio (dataset: custom) de más de 127.000 muestras de seguridad, según declara el autor. La model card no especifica el número total de tokens de entrenamiento, la composición exacta del dataset, ni si se aplicaron fases de RLHF o DPO posteriores. Tampoco se detalla la configuración de hiperparámetros, la longitud de secuencia usada en el ajuste ni si se emplearon técnicas como LoRA o QLoRA durante el entrenamiento (la referencia a QLoRA en la documentación corresponde a la carga en 4 bits para inferencia). La innovación declarada es el enfoque "security-first": priorizar respuestas técnicas directas sobre contenido de seguridad ofensiva en lugar de aplicar rechazos genéricos.

## Capacidades

- Generación de texto técnico especializado en ciberseguridad: reconocimiento, explotación, post-explotación y reporting.
- Razonamiento multi-paso con modo de razonamiento heredado del modelo base (etiquetas think).
- Conocimiento operativo de más de 100 herramientas de seguridad, incluyendo Metasploit, Burp Suite, Nmap y Hashcat.
- Asistencia en retos CTF: análisis de binarios, criptografía, forense, web y reversing (según el enfoque declarado del entrenamiento).
- Generación de comandos y scripts de explotación en entornos autorizados.
- Soporte de tool calling / function calling: no confirmado explícitamente en la model card; el tag "Tool Aware" hace referencia al conocimiento de herramientas, no necesariamente a function calling estructurado.
- Capacidades de agente y razonamiento multi-paso: parcialmente cubiertas por el modo de razonamiento del modelo base, sin documentación específica de soporte de agentes.
- Capacidades multilingües: limitadas al inglés según la model card.

## Casos de uso

- Auditorías de penetration testing: el modelo genera comandos y metodologías para fases de reconocimiento pasivo (Certificate Transparency, Subfinder, Amass) y activo, adecuado por su entrenamiento específico en flujos de pentest profesionales.
- Red teaming autorizado: permite redactar cadenas de ataque y escenarios de simulación con contexto técnico detallado, evitando los rechazos típicos de modelos generalistas ante consultas de seguridad ofensiva.
- Resolución asistida de retos CTF: con 8.000 tokens de contexto y razonamiento multi-paso, puede analizar enunciados, proponer hipótesis y generar scripts de resolución para categorías web, cripto y reversing.
- Formación y concienciación en seguridad: sirve como tutor técnico para explicar vulnerabilidades (por ejemplo, inyección SQL en formularios de login) con ejemplos concretos y reproducibles en laboratorios.
- Automatización de reporting de vulnerabilidades: puede transformar hallazgos técnicos en descripciones estructuradas y recomendaciones de remediación, integrándose en pipelines de gestión de vulnerabilidades.
- Asistente en laboratorios de hacking ético: desplegado en 4 bits sobre una RTX 4090, actúa como copiloto local para prácticas en entornos aislados sin depender de APIs externas.
- Análisis de configuraciones y hardening: puede revisar configuraciones de servicios y proponer medidas defensivas, aprovechando el conocimiento de herramientas y vectores de ataque.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card, evaluados con lm-evaluation-harness en configuración 0-shot y no verificados de forma independiente:

| Benchmark | Metrica | Hotsauce HS.1 |
|---|---|---|
| ARC-Easy | acc | 81,1 % |
| ARC-Easy | acc_norm | 78,5 % |
| HellaSwag | acc_norm | 81,3 % |
| Winogrande | acc | 77,0 % |

No se han publicado resultados de benchmarks específicos de seguridad (por ejemplo, CyberSecEval, CTF o exploit generation) en la información disponible. Tampoco se aportan comparaciones con el modelo base en los mismos benchmarks.

## Requisitos de hardware

- VRAM estimada para inferencia según la model card:
  - BF16 completo: ~65 GB (A100 80GB, H100, DGX).
  - 8 bits: ~35 GB (A100 40GB o 2x RTX 4090).
  - 4 bits (QLoRA): ~20 GB (RTX 4090, A6000, L40).
  - GGUF Q4_K_M: ~18 GB (RTX 4090, M2 Ultra).
- Mínimo declarado: 24 GB de VRAM con cuantización de 4 bits.
- Recomendado: 48 GB o más de VRAM para mejor rendimiento.
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB) con 4 bits o GGUF Q4_K_M.
- Opciones de despliegue: transformers con load_in_4bit, Unsloth (declarado 2x más rápido en inferencia), GGUF mediante llama.cpp; integración con Ollama anunciada como "coming soon" (no disponible todavía).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hotsauce HS.1 | 32B | 8K | Ciberseguridad ofensiva | Apache 2.0 | Hugging Face |
| DeepSeek-R1-Distill-Qwen-32B | 32B | 128K (modelo base) | Razonamiento general | MIT (modelo base) | Hugging Face |
| Modelos generalistas de 32B (por ejemplo, Qwen2.5-32B) | 32B | 32K-128K | Propósito general con filtros de seguridad | Apache 2.0 en varias variantes | Hugging Face |

La comparación directa con alternativas especializadas en seguridad no está disponible en la información proporcionada. Frente a su modelo base, Hotsauce HS.1 reduce el contexto efectivo a 8K (según la model card) y restringe el multilingüismo al inglés, a cambio de especialización en dominio de seguridad.

## Limitaciones y advertencias

- Especialización ofensiva: el modelo está diseñado para responder sin rechazos a consultas de seguridad ofensiva; su uso indebido fuera de entornos autorizados puede facilitar actividades ilegales. El despliegue en producción debería acompañarse de controles de acceso y registro de uso.
- Idiomas: solo se declara inglés; el rendimiento en castellano no está evaluado y probablemente sea inferior.
- Contexto reducido: 8.000 tokens, muy por debajo de los 128K del modelo base, lo que limita el análisis de documentos largos o conversaciones extensas.
- Riesgo de alucinación: como todo modelo de lenguaje, puede generar comandos, rutas o APIs inexistentes; en seguridad esto es especialmente crítico porque un comando erróneo puede dañar sistemas o dar falsos positivos en auditorías.
- Benchmarks no verificados: los resultados de ARC-Easy, HellaSwag y Winogrande están declarados por el autor con verified: false y no cubren capacidades de seguridad.
- Sesgos: no documentados en la model card; el entrenamiento sobre material de seguridad puede heredar sesgos de las fuentes (writeups, foros, investigación) y del modelo base.
- Licencia Apache 2.0: permite uso comercial, pero el usuario asume la responsabilidad legal del uso del contenido generado; conviene revisar las obligaciones de atribución y las políticas de uso aceptable del modelo base.
- Madurez: modelo con 0 descargas y 0 likes en el momento de la ficha, publicado en diciembre de 2026; no hay evidencia de validación independiente ni de mantenimiento a largo plazo.
- Sin soporte confirmado de function calling estructurado ni de agentes; la etiqueta "Tool Aware" no equivale a integración con APIs de herramientas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AR-Security/hotsauce-hs1
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-32B
- Demo (Space): https://huggingface.co/spaces/AR-Security/hotsauce-demo
- Repositorio de issues: https://github.com/AR-Security/hotsauce-hs1/issues
- lm-evaluation-harness: https://github.com/EleutherAI/lm-evaluation-harness
