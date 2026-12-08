# k4ran909/Fluxnat-Coder-3B

## Resumen

Fluxnat Coder 3B es un modelo de lenguaje especializado en auditoría de seguridad de código fuente, desarrollado por el autor independiente k4ran909 bajo la marca Fluxnat. Está afinado a partir de una base de 3.085.938.688 parámetros mediante QLoRA con Unsloth, sobre corpus de vulnerabilidades, inteligencia de amenazas y trayectorias estructuradas de razonamiento paso a paso orientadas a auditoría de seguridad. Su propósito es actuar como analista SAST autónomo y revisor de código seguro, mapeando hallazgos a identificadores CWE y OWASP Top 10 y proponiendo remediaciones listas para producción.

El modelo se posiciona explícitamente como libre de rechazos para análisis defensivo autorizado, verificación de pentesting y triaje automatizado de vulnerabilidades, un punto diferencial frente a modelos genéricos de código que suelen negarse ante peticiones de auditoría ofensiva. La model card declara una ventana de contexto de 128K tokens, soporte para más de 30 identificadores CWE y técnicas MITRE ATT&CK, e integración con un agente ReAct de 13 herramientas denominado SmartAGENT.

Su relevancia actual radica en el tamaño reducido (3B) combinado con especialización vertical: la model card afirma que cabe en GPUs de consumo con 4 GB de VRAM en cuantización de 4 bits, lo que lo hace desplegable en entornos de desarrollo locales y pipelines de CI/CD con recursos limitados. La licencia Apache 2.0 facilita su adopción comercial, aunque la información publicada sobre benchmarks es inexistente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base no especificada), afinado con QLoRA mediante Unsloth |
| Parametros totales | 3.085.938.688 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 128K tokens (según model card; no verificado) |
| Tipos de cuantizacion | 4 bits mencionado en model card; no se listan formatos concretos (GGUF, AWQ, GPTQ) |
| Idiomas soportados | Inglés y código (según frontmatter de la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers, requiere trust_remote_code) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna más allá de tratarse de un transformer decoder-only de 3B parámetros para generación de texto. El modelo se obtuvo mediante ajuste fino con QLoRA usando la librería Unsloth, partiendo de una base no identificada en la model card. El entrenamiento se realizó sobre datasets curados de vulnerabilidades, corpus de inteligencia de amenazas y trayectorias de razonamiento en cadena (Chain-of-Thought) estructuradas para auditoría de seguridad.

La model card menciona el uso de plantillas de chat con etiquetas de rol tipo im_start/im_end, lo que sugiere un formato conversacional multi-turno. No se especifican el número de tokens de entrenamiento, la composición exacta del dataset, ni si se aplicaron fases de RLHF o DPO. Tampoco se documentan innovaciones arquitectónicas como decodificación especulativa o atención lineal; el valor diferencial declarado es la especialización del ajuste fino y la ausencia de rechazos en contextos de seguridad defensiva.

## Capacidades

- Generación de texto y razonamiento paso a paso orientado a auditoría de seguridad.
- Análisis de flujo de datos contaminados (taint flow) con trazabilidad Source → Sanitizer → Sink.
- Mapeo de hallazgos a más de 30 identificadores MITRE CWE (CWE-89, CWE-78, CWE-22, CWE-79, CWE-502, CWE-918, CWE-611, CWE-798, CWE-1321, CWE-1336, CWE-362, CWE-416, entre otros) y categorías OWASP Top 10.
- Razonamiento ofensivo y de red team: cadenas de explotación multipaso, construcción de payloads (SQLi, XSS, SSTI, SSRF, LFI, reverse shells) y técnicas MITRE ATT&CK (T1558.003, T1068, T1547, T1550).
- Generación de remediaciones seguras listas para producción: consultas parametrizadas, APIs de ejecución segura, canonicalización de rutas.
- Soporte declarado de múltiples ecosistemas: Python, JavaScript/TypeScript/Node.js, Go, C/C++, Java, PHP e infraestructura/Active Directory.
- Integración con agente ReAct de 13 herramientas (SmartAGENT): recon, exploit_db, generate_payload, web_attack, post_exploit, scan_code, fix_code, entre otras.
- Capacidad conversacional multi-turno mediante plantillas de chat con roles system/user/assistant.
- No se documenta soporte explícito de tool calling nativo fuera del agente SmartAGENT, ni capacidades de visión o audio.

## Casos de uso

- Auditoría SAST en CI/CD: integración del modelo en pipelines para analizar diffs de código en cada pull request, detectando inyecciones SQL, XSS o deserialización insegura y bloqueando fusiones con hallazgos críticos mapeados a CWE.
- Triaje automatizado de vulnerabilidades: clasificación de alertas de escáneres existentes, priorizando por explotabilidad y categoría OWASP, reduciendo el ruido de falsos positivos mediante razonamiento de flujo de datos.
- Revisión de código seguro en desarrollo local: con 3B parámetros y cuantización de 4 bits, puede ejecutarse en una GPU de consumo para que el desarrollador audite funciones antes de commitear, sin enviar código a servicios externos.
- Verificación de pentesting autorizado: generación y análisis de cadenas de explotación multipaso y payloads en entornos de laboratorio, con mapeo a técnicas MITRE ATT&CK para documentar el informe.
- Remediación asistida: dado un hallazgo, el modelo produce parches concretos (consultas parametrizadas, APIs seguras, canonicalización de rutas) que el equipo puede revisar e integrar.
- Análisis de infraestructura y Active Directory: detección de contenedores Docker ejecutados como root, fugas de secretos en .env, escaladas de privilegios SUID/Sudo en Linux y abuso de ACL o Kerberoasting en AD.
- Formación y concienciación en seguridad: uso como tutor conversacional que explica causa raíz y superficie de ataque de vulnerabilidades reales sobre fragmentos de código del equipo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 6-7 GB en FP16 para los 3.085 millones de parámetros; la model card afirma que cabe en 4 GB en cuantización de 4 bits.
- GPU recomendadas: RTX 3060/4060 (12 GB u 8 GB), RTX 4090, A100, H100; cualquier GPU con al menos 4-8 GB de VRAM según cuantización.
- Cabe en GPU de consumo: sí, según la model card, en GPUs con 4 GB o más en 4 bits.
- Opciones de despliegue: transformers con trust_remote_code (documentado); vLLM, llama.cpp, Ollama y TGI no están confirmados en la información disponible, aunque al ser un transformer estándar son candidatos plausibles.
- Latencia y throughput: no disponibles. El repo ocupa 24,7 GB, lo que sugiere pesos en precisión completa o múltiples formatos además de safetensors.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Fluxnat Coder 3B | 3,09B | 128K (declarado) | Auditoría de seguridad y SAST | Apache 2.0 | Hugging Face |
| Qwen2.5-Coder-3B | 3,09B | 32K (versión base) | Código general | Apache 2.0 | Hugging Face |
| Llama-3.2-3B-Instruct | 3,21B | 128K | Propósito general | Llama 3.2 Community | Hugging Face |

La comparación se limita a parámetros, contexto y licencia, ya que no hay datos de benchmarks publicados para Fluxnat Coder 3B que permitan contrastar rendimiento. Frente a modelos de código generalistas, su ventaja declarada es la especialización en seguridad y la ausencia de rechazos en auditoría; su desventaja es la falta de validación independiente y de métricas reproducibles.

## Limitaciones y advertencias

- No hay benchmarks publicados ni evaluaciones independientes que respalden las capacidades declaradas en la model card.
- Riesgo de alucinación en la identificación de vulnerabilidades y, especialmente, en la generación de exploits o parches que podrían ser incorrectos o inseguros.
- El modelo está orientado a análisis defensivo autorizado; su uso ofensivo sin permiso puede vulnerar leyes y políticas de uso aceptable, aunque la licencia Apache 2.0 no impone restricciones adicionales.
- Idiomas: solo inglés y código según la model card; el rendimiento en castellano no está documentado.
- La ventana de 128K tokens es una afirmación de la model card no verificada; el comportamiento real en contextos largos puede degradarse.
- La base sobre la que se aplicó el ajuste fino no se identifica, lo que dificulta evaluar sesgos heredados.
- Requiere trust_remote_code=True, lo que implica ejecutar código del repositorio; conviene auditar los archivos antes de cargarlo en producción.
- El tamaño del repo (24,7 GB) es desproporcionado para 3B parámetros y puede indicar pesos duplicados o en precisión completa, encareciendo el almacenamiento y la descarga.
- Las remediaciones generadas deben revisarse por un humano antes de aplicarse; no sustituyen una revisión de seguridad formal.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/k4ran909/Fluxnat-Coder-3B
- Repositorio del agente SmartAGENT: https://github.com/k4ran909/smartAGENT
- Unsloth (librería de ajuste fino): https://github.com/unslothai/unsloth
- Licencia Apache 2.0: https://opensource.org/licenses/Apache-2.0
