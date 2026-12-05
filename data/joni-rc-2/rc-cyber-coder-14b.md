# joni-rc-2/RC-Cyber-Coder-14B

## Resumen

RC-Cyber-Coder-14B es un ajuste fino QLoRA del modelo Qwen2.5-Coder-14B-Instruct en su variante abliterated, desarrollado por el usuario joni-rc-2. Está especializado en tareas de ciberseguridad ofensiva y defensiva: pentesting, red team, blue team, CTF y auditoría de sistemas. El modelo se entrenó sobre el dataset RC-CyberSecurity-Combined y está diseñado para generar pruebas de concepto ejecutables, comandos concretos de Kali/WSL y flujos de trabajo de reconocimiento, explotación, escalada de privilegios y reporte.

El modelo parte de una arquitectura transformer densa de 14.770.033.664 parámetros (aproximadamente 14,8 mil millones), con licencia Apache 2.0 y distribución en formato GGUF Q4_K_M de unos 8,4 GB. Su relevancia radica en que combina la base de código de Qwen2.5-Coder con un corpus específico de seguridad, permitiendo su despliegue en una única GPU de 16 GB mediante Ollama o llama.cpp. El autor lo posiciona explícitamente como un copiloto para uso autorizado, no como un autopiloto autónomo.

Es importante señalar que el modelo no emite llamadas estructuradas de herramientas (tool_calls) de forma fiable, por lo que su uso previsto es la interacción conversacional con un operador humano o con un wrapper que ejecute los comandos. La precisión factual depende de emparejarlo con una cadena de herramientas real y una capa de recuperación (RAG) sobre Exploit-DB y NVD/CVE.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen2.5-Coder-14B-Instruct) |
| Parametros totales | 14.770.033.664 (~14,8 B) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 32.768 tokens (num_ctx recomendado por el autor) |
| Tipos de cuantizacion | GGUF Q4_K_M (única publicada en el repo) |
| Idiomas soportados | inglés (en), albanés (sq) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (Q4_K_M, ~8,4 GB) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino QLoRA (mediante Unsloth) sobre Goekdeniz-Guelmez/Josiefied-Qwen2.5-Coder-14B-Instruct-abliterated-v1, que a su vez deriva de Qwen2.5-Coder-14B-Instruct. La arquitectura subyacente es un transformer denso decoder-only de aproximadamente 14,8 mil millones de parámetros, sin mezcla de expertos. El entrenamiento se realizó durante 1 época, 8.095 pasos y aproximadamente 45,3 millones de tokens, con una pérdida media final de entrenamiento de 0,744. El dataset empleado es joni-rc-2/RC-CyberSecurity-Combined, que combina material defensivo, ofensivo y pruebas de concepto del conjunto RC-Skills.

La innovación principal no es arquitectónica sino de comportamiento: el ajuste entrena al modelo para liderar con una comprobación de autorización, no fabricar hallazgos (etiquetando como CONFIRMED solo lo que proviene de salida real de herramientas y como UNVERIFIED el resto) y finalizar con un informe limpio en Markdown. El export final se fusionó y se convirtió a GGUF Q4_K_M. El autor advierte que el QLoRA sacrificó el formato estructurado de function calling en favor de prosa y Markdown, por lo que el modelo tiende a imprimir llamadas como JSON plano sin el wrapper que esperan los frameworks de agentes.

## Capacidades

- Generación de texto y razonamiento técnico en el dominio de ciberseguridad ofensiva y defensiva.
- Producción de pruebas de concepto reales y ejecutables, junto con comandos concretos de Kali/WSL.
- Cobertura de vulnerabilidades web y de API: IDOR, SQLi, SSRF, XSS, XXE, SSTI, deserialización, JWT, GraphQL y condiciones de carrera.
- Active Directory: Kerberoasting, AS-REP, DCSync, golden/silver tickets, ADCS ESC1 y rutas de BloodHound.
- Cloud: SSRF hacia metadata (AWS IMDS, Azure MI, GCP), abuso de IAM y errores de configuración.
- Móvil e ingeniería inversa: APK con jadx y Frida SSL-unpin, triaje de binarios con rizin/Ghidra/checksec.
- Flujos de trabajo recon→exploit→privesc→report con las herramientas adecuadas en cada fase.
- Redacción de informes en Markdown y comprobación de autorización al inicio de la respuesta.
- Capacidades multilingües limitadas a inglés y albanés.
- No soporta de forma fiable tool calling estructurado ni razonamiento agéntico autónomo multi-paso.

## Casos de uso

- Pentesting web autorizado: el modelo propone cadenas de explotación para IDOR, SQLi o SSRF y genera comandos de sqlmap o curl listos para ejecutar, adecuado por su entrenamiento específico en estas clases de vulnerabilidad.
- Auditoría de Active Directory: guía la enumeración y el abuso de Kerberoasting, AS-REP o ADCS ESC1, apoyándose en su conocimiento de Impacket y BloodHound para planificar el ataque.
- Retos CTF: actúa como asistente interactivo que sugiere técnicas de explotación y comandos concretos durante el desarrollo del reto, con la ventana de 32.768 tokens para mantener contexto de sesión.
- Revisión de seguridad en la nube: analiza configuraciones de IAM y detecta rutas de SSRF hacia servicios de metadata, generando recomendaciones y comandos de verificación.
- Formación y concienciación: sirve como entorno de práctica controlado para enseñar metodología de pentesting, con la comprobación de autorización incorporada como parte del flujo.
- Ingeniería inversa de aplicaciones móviles: propone flujos con jadx y Frida para SSL-unpin y triaje de binarios, útil en laboratorios de análisis.
- Redacción de informes de auditoría: produce el informe final en Markdown a partir de los hallazgos, etiquetando cada uno como CONFIRMED o UNVERIFIED según la evidencia disponible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 8,4 GB de pesos en Q4_K_M más overhead de contexto; el autor indica que cabe en una única GPU de 16 GB.
- GPU recomendadas: RTX 4090 (24 GB), RTX 4080 (16 GB), A100 o H100 para despliegues concurrentes.
- Cabe en GPU de consumo: sí, en tarjetas con 16 GB o más (RTX 4080, RTX 4090, RTX 4060 Ti de 16 GB).
- Opciones de despliegue: Ollama (`ollama run hf.co/joni-rc-2/RC-Cyber-Coder-14B:Q4_K_M`), llama.cpp (`llama-cli`), y potencialmente vLLM o TGI si se convierte a otros formatos, aunque el repo solo publica GGUF.
- Parámetros sugeridos: temperature 0.6, num_ctx 32768.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Especialización |
|---|---|---|---|---|---|
| RC-Cyber-Coder-14B | ~14,8 B | 32.768 | Apache 2.0 | GGUF Q4_K_M | Ciberseguridad ofensiva/defensiva |
| Qwen2.5-Coder-14B-Instruct | ~14,8 B | 32.768 | Apache 2.0 | safetensors, GGUF | Código general |
| Goekdeniz-Guelmez/Josiefied-Qwen2.5-Coder-14B-Instruct-abliterated-v1 | ~14,8 B | 32.768 | Apache 2.0 | safetensors | Código sin censura (abliterated) |

Los datos de rendimiento comparativo no están disponibles en la información proporcionada.

## Limitaciones y advertencias

- El modelo es una variante abliterated, sin censura, y el operador asume toda la responsabilidad sobre su uso.
- Uso restringido a sistemas propios o con autorización escrita explícita; el uso ofensivo no autorizado queda fuera de alcance y puede ser ilegal.
- Riesgo de alucinación: el autor advierte que el entrenamiento enseña formato y método, no verdad factual; toda afirmación no verificada debe tratarse como hipótesis.
- No emite tool_calls estructurados de forma fiable, lo que impide su uso como agente autónomo en frameworks como OpenCode.
- Idiomas limitados a inglés y albanés; no se garantiza calidad en castellano.
- Solo se publica cuantización Q4_K_M en GGUF; no hay safetensors ni otras cuantizaciones en el repo.
- La licencia Apache 2.0 permite uso comercial, pero las restricciones de uso autorizado son responsabilidad del operador.
- Los nombres de herramientas y frameworks mencionados son marcas de sus respectivos propietarios.

## Enlaces

- Hugging Face: https://huggingface.co/joni-rc-2/RC-Cyber-Coder-14B
- Dataset de entrenamiento: https://huggingface.co/datasets/joni-rc-2/RC-CyberSecurity-Combined
- NOTICE del dataset: https://huggingface.co/datasets/joni-rc-2/RC-CyberSecurity-Combined/blob/main/NOTICE
- Modelo base: https://huggingface.co/Goekdeniz-Guelmez/Josiefied-Qwen2.5-Coder-14B-Instruct-abliterated-v1
