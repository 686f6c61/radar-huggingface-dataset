# Luminia-productions/AETHOS-Cerberus-35B-Shogun-v3.3-GGUF

## Resumen

AETHOS Cerberus-35B Shogun v3.3 es un modelo de lenguaje de arquitectura Mixture-of-Experts (MoE) publicado por Luminia Privacy Labs y distribuido en formato GGUF (cuantización Q6_K). Aunque la nomenclatura comercial lo etiqueta como "35B", los metadatos del Hub indican 55.518.065.792 parámetros totales en los pesos, con una arquitectura MoE de 256 expertos sin podar ("zero expert pruning"), lo que lo sitúa en la categoría de modelos de gran capacidad orientados a estaciones de trabajo con 48-80 GB de VRAM o memoria unificada.

El modelo está especializado en ciberseguridad ofensiva y defensiva: razonamiento sobre grafos de ataque multi-etapa, Active Directory/Kerberos/ADCS, IAM en cloud, RBAC de Kubernetes, respuesta a incidentes en Linux (eBPF/memoria), migración a criptografía post-cuántica (ML-KEM/ML-DSA) y auditoría de cadena de suministro/SBOM. Su rasgo diferencial es una ventana de contexto nativa de 1.048.576 tokens (1M), pensada para investigaciones multi-repositorio y triaje de telemetría RF/PCAP.

Es relevante ahora porque se publica bajo licencia Apache 2.0 con transparencia verificable de la plantilla de chat (un archivo Jinja2 de 66 líneas con SHA-256 publicado), en un contexto de reportes sobre repositorios GGUF de terceros con inyecciones de prompt ocultas en plantillas. No obstante, el autor lo describe explícitamente como un "Research Preview" experimental, no como un modelo de producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE), 256 expertos, sin podar; base etiquetada como "qwen4" |
| Parametros totales | 55.518.065.792 (según metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | 1.048.576 tokens (1M) nativos; ejemplo de arranque con `-c 131072` |
| Tipos de cuantizacion | Q6_K (0% Q4); KV cache recomendada q8_0 (no usar Q4_0) |
| Idiomas soportados | inglés (en), neerlandés (nl), francés (fr) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo de 50,6 GB) |
| Pipeline | text-generation |
| SHA-256 del GGUF | `9585950016e43d1d7258c0e94eac0d0d0c42f76838984fa8350bea93b961a889` |
| SHA-256 de la plantilla | `51a7ceebc8987610325af24f9e487c5d9d8f9ec43b8c1cfad835b7bfac783cb0` |
| Descargas / likes | 1.442 / 2 |
| Fecha de creación / actualización | 2026-12-19 / 2026-12-22 |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura Mixture-of-Experts con 256 expertos completos, sin poda de expertos, según la model card. La nomenclatura "qwen4" en los tags y el contrato de arranque (`--chat-template-file qwen4_chat_template.jinja`, override de `eos_token_id` y `eot_token_id`) sugieren que deriva de la familia Qwen4, aunque la model card no detalla la arquitectura base ni el número de capas o dimensiones. El despliegue requiere `llama.cpp` con `--jinja`, atención flash activada (`-fa on`) y offload del tensor `per_layer_token_embd.weight` a CPU mediante `-ot`, lo que indica un componente de embeddings por capa que no cabe cómodamente en VRAM.

No se han publicado en la información disponible datos sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicó RLHF, DPO u otra técnica de alineamiento. La model card menciona capacidades de "Hard-Pivot Reflex" y "Bicameral Synergy": respuesta nativa a señales de homeostasis y curiosidad emitidas por el modelo auxiliar AETHOS-Cerberus-4B-Oracle v3.3, y emparejamiento con AETHOS-Cerberus-9B-Vision v3.3 para verificación multimodal y empírica. También se menciona soporte de `reasoning_effort` en la plantilla de chat y un modo de razonamiento, pero no se especifican detalles técnicos del mecanismo.

## Capacidades

- Generación de texto técnico en inglés, neerlandés y francés.
- Razonamiento sobre grafos de ataque multi-etapa y arquitectura defensiva.
- Especialización en ciberseguridad: Active Directory/Kerberos/ADCS, IAM en cloud y pipelines CI/CD con OIDC, RBAC de Kubernetes, respuesta a incidentes en Linux con eBPF y análisis de memoria.
- Migración a criptografía post-cuántica (ML-KEM, ML-DSA) y auditoría de cadena de suministro/SBOM.
- Contexto nativo de 1.048.576 tokens para investigaciones multi-repositorio y triaje de telemetría RF/PCAP.
- Tool calling y cadenas anidadas de llamadas a herramientas en JSON; la plantilla incluye formato OpenAI-compatible de `<tools>`, `<tool_call>` y `<tool_response>`.
- Autonomía multi-paso ("multi-step autonomy") para tareas de agente.
- Modo de razonamiento con selección de `reasoning_effort` (etiquetas think en la plantilla).
- Respuesta nativa a señales de homeostasis y curiosidad del modelo Oracle 4B (integración bicameral).
- Sin filtrado de prompts de terceros ("zero cloud censorship"), según el autor.
- Capacidad multimodal indirecta: no es un modelo de visión, pero puede emparejarse con AETHOS-Cerberus-9B-Vision v3.3.

## Casos de uso

- Auditoría de seguridad de Active Directory y ADCS: el modelo puede analizar configuraciones de Kerberos, rutas de escalada de privilegios y certificados ADCS en investigaciones de varios cientos de miles de tokens, gracias a su contexto de 1M que permite cargar múltiples volcados y logs en una sola sesión.
- Revisión de IAM en cloud y pipelines CI/CD con OIDC: útil para detectar permisos excesivos, roles asumibles y flujos de federación inseguros en repositorios de infraestructura como código, con tool calling para consultar APIs o ficheros de estado.
- Triaje de incidentes en Linux: análisis de capturas de memoria, trazas eBPF y logs de sistema en una ventana de contexto amplia, manteniendo coherencia entre eventos separados temporalmente.
- Auditoría de cadena de suministro y SBOM: revisión de dependencias, manifiestos y ficheros de build en busca de componentes comprometidos, aprovechando el contexto largo para cubrir monorepos completos.
- Planificación de migración post-cuántica: evaluación de inventarios criptográficos y propuesta de sustitución por ML-KEM/ML-DSA, con razonamiento multi-paso sobre dependencias entre servicios.
- Agente de investigación multi-repositorio: orquestación de llamadas a herramientas anidadas en JSON para navegar código, ejecutar consultas y consolidar hallazgos, con el modo de razonamiento activado para tareas complejas.
- Asistencia en respuesta a incidentes con verificación multimodal: emparejado con AETHOS-Cerberus-9B-Vision v3.3 para contrastar capturas de pantalla o diagramas con el análisis textual.
- Evaluación local en estaciones de trabajo soberanas: despliegue en equipos con 48-80 GB de VRAM o memoria unificada para entornos con requisitos de privacidad y sin filtrado en la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card menciona un "Deterministic Eval Harness" en el repositorio `luminiaproductions-ai/aethos-eval-harness`, pero no incluye cifras de MMLU, HumanEval, GSM8K ni de evaluaciones de ciberseguridad.

## Requisitos de hardware

- VRAM estimada: el repo GGUF Q6_K ocupa 50,6 GB; se recomienda GPU de 48-80 GB o estación de trabajo con memoria unificada de alta capacidad. El tensor `per_layer_token_embd.weight` debe offloadearse a CPU (`-ot '^per_layer_token_embd\.weight$=CPU'`).
- GPU recomendadas: A100 80 GB, H100 80 GB, RTX A6000 48 GB (ajustado), workstations con memoria unificada (p. ej. Apple Silicon de gama alta o sistemas con 64-128 GB).
- No cabe en GPU de consumo de 24 GB en Q6_K; el autor remite a AETHOS-Shogun-20B-Apex v2.0 (16,05 GiB de VRAM) para ese escenario.
- Opciones de despliegue: `llama-server` de llama.cpp con `-ngl 99`, `-np 1`, `-ctk q8_0`, `-ctv q8_0`, `-fa on`, `--jinja`, plantilla `qwen4_chat_template.jinja` y overrides de `eos_token_id`/`eot_token_id`. No se documenta compatibilidad con vLLM, TGI u Ollama.
- Latencia y throughput: no disponible.
- Restricciones de arranque: no usar `--reasoning-format deepseek`, no usar KV cache Q4_0, mantener `dry_multiplier=0` para tool calling y pasar `--override-kv` como una sola bandera separada por comas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| AETHOS Cerberus-35B Shogun v3.3 | 55,5B totales (MoE, 256 expertos) | 1M nativo | Apache 2.0 | GGUF Q6_K | Especializado en ciberseguridad; research preview |
| AETHOS-Shogun-20B-Apex v2.0 | ~20B (según nombre) | 393K en VRAM pura; 1M nativo en A100 | no disponible en la información | GGUF | Versión podada para GPU de 24 GB; 16,05 GiB de VRAM |
| AETHOS-Cerberus-9B-Vision v3.3 | ~9B (según nombre) | no disponible | no disponible en la información | GGUF | Modelo de visión complementario para verificación |
| AETHOS-Cerberus-4B-Oracle v3.3 | ~4B (según nombre) | no disponible | no disponible en la información | GGUF | Emite señales de homeostasis y curiosidad al Shogun |

No se dispone de datos de benchmarks ni de modelos comparables de otras familias en la información proporcionada.

## Limitaciones y advertencias

- Modelo etiquetado por el autor como "Research Preview" experimental, no apto para producción sin evaluación propia.
- Los modelos de producción de Luminia (AETHOS Forge-27B, stack PALAMEDES) no son públicos; este checkpoint es una versión abierta limitada.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no cuantificado; en dominios de ciberseguridad, las salidas deben verificarse empíricamente (el autor recomienda emparejarlo con el modelo de visión para verificación).
- Idiomas limitados a inglés, neerlandés y francés; no se declara soporte de español.
- La licencia Apache 2.0 permite uso comercial, pero el autor reserva sus servicios comerciales y auditorías soberanas a su plataforma privada; conviene revisar los términos de la licencia y cualquier aviso adicional del repositorio.
- La nomenclatura "35B" no coincide con los 55,5B parámetros totales de los metadatos; el número de parámetros activos no está disponible, lo que dificulta estimar coste de inferencia.
- Requiere configuración específica de `llama.cpp` (overrides de tokens, plantilla externa, offload de embeddings); una configuración incorrecta puede degradar el tool calling.
- La plantilla de chat debe verificarse por SHA-256 antes de usarla con agentes de código, dado el contexto de repositorios GGUF con inyecciones ocultas.
- No se documenta compatibilidad con servidores de inferencia distintos de llama.cpp.
- El contexto de 1M es nativo, pero el ejemplo de arranque usa 131.072 tokens; el rendimiento real a 1M no está cuantificado.

## Enlaces

- Hugging Face: https://huggingface.co/Luminia-productions/AETHOS-Cerberus-35B-Shogun-v3.3-GGUF
- Plantilla de chat: https://huggingface.co/Luminia-productions/AETHOS-Cerberus-35B-Shogun-v3.3-GGUF/blob/main/qwen4_chat_template.jinja
- Modelo complementario 20B: https://huggingface.co/Luminia-productions/AETHOS-Shogun-20B-Apex-GGUF
- Modelo Oracle 4B: https://huggingface.co/Luminia-productions/AETHOS-Cerberus-4B-Oracle-v3.3-GGUF
- Modelo Vision 9B: https://huggingface.co/Luminia-productions/AETHOS-Cerberus-9B-Vision-v3.3-GGUF
- SDK Python: https://github.com/luminiaproductions-ai/luminia-sdk-python
- Eval harness: https://github.com/luminiaproductions-ai/aethos-eval-harness
- Sitio del autor: https://luminiaproductions.com
- Plataforma: https://platform.luminiaproductions.com
- Contacto: https://luminiaproductions.com/contact/
