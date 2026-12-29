# jalanhi/secura-gguf

## Resumen
Secura GGUF es una conversión comunitaria a formato GGUF del modelo ThreatMon/qwen36-secura, un LLM especializado en ciberseguridad y, en particular, en inteligencia de amenazas (cyber threat intelligence, CTI). El autor de la conversión es jalanhi, y el modelo original fue desarrollado por Enes Özgözler y Gökhan Yüceler para ThreatMon. El modelo base emplea la arquitectura Qwen3.5 (familia Qwen) con 27.700 millones de parámetros en BF16 y está orientado a tareas como el análisis de CVE, la interpretación de CVSS y CWE y la identificación de técnicas MITRE ATT&CK.

La relevancia de esta publicación radica en que permite ejecutar el modelo en local mediante llama.cpp u Ollama en hardware de consumo, algo inviable con el formato original BF16 de 51 GB. El repositorio proporciona cinco niveles de cuantización (Q4_K_M, Q5_K_M, Q6_K, Q8_0 y BF16) generados directamente desde la fuente BF16 para evitar pérdida acumulativa de cuantización. La licencia es Apache 2.0 y el modelo está etiquetado para inglés y francés.

No se dispone de información sobre la longitud de contexto del modelo original ni sobre su proceso de entrenamiento o benchmarks en la documentación proporcionada; los ejemplos de uso emplean una ventana de 8192 tokens, que corresponde a la configuración recomendada en el propio repositorio, no necesariamente al máximo del modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3.5 (transformer, familia Qwen) |
| Parametros totales | 27.7B (26.895.998.464 según metadatos del Hub) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (el ejemplo del repositorio usa 8192 tokens) |
| Tipos de cuantizacion | Q4_K_M, Q5_K_M, Q6_K, Q8_0, BF16 |
| Idiomas soportados | inglés y francés |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (original: BF16 safetensors) |

## Arquitectura y entrenamiento
El modelo base ThreatMon/qwen36-secura se basa en la arquitectura Qwen3.5 de la familia Qwen, con 27.700 millones de parámetros en precisión BF16 safetensors, según indica la model card del repositorio GGUF. No se especifica en la información disponible si utiliza mezcla de expertos (MoE), si el entrenamiento incluyó fases de RLHF o DPO, ni la composición del conjunto de datos o el número de tokens de entrenamiento.

El repositorio jalanhi/secura-gguf es una conversión comunitaria, no oficial, producida con las herramientas de conversión de llama.cpp a partir del BF16 original. La cuantización se realizó directamente desde la fuente BF16 y no desde una versión ya cuantizada, con el objetivo de evitar pérdida acumulativa de precisión. No se documentan innovaciones técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades
- Análisis de vulnerabilidades: interpretación de identificadores CVE y razonamiento sobre su impacto.
- Interpretación de puntuaciones CVSS y clasificaciones CWE.
- Identificación de técnicas de MITRE ATT&CK a partir de descripciones de incidentes o amenazas.
- Análisis de inteligencia de amenazas (CTI) y reportes de seguridad.
- Razonamiento estructurado sobre documentación técnica de ciberseguridad.
- Generación de texto conversacional con soporte multilingüe en inglés y francés.
- Compatible con endpoints (etiqueta `endpoints_compatible` del Hub) y con flujo conversacional.
- No se documentan capacidades de visión, audio, tool calling ni modo de razonamiento extendido (thinking).

## Casos de uso
- Triage de vulnerabilidades en un SOC: el modelo analiza un CVE concreto, explica su naturaleza, evalúa el CVSS asociado y propone priorización, integrándose en un pipeline que alimenta alertas a los analistas.
- Enriquecimiento de alertas con MITRE ATT&CK: dado un relato de incidente, el modelo identifica la técnica o técnicas pertinentes y genera un resumen estructurado para su incorporación en un sistema de gestión de casos.
- Redacción asistida de informes de amenazas: a partir de notas técnicas, el modelo produce borradores de reportes CTI en inglés o francés con secciones de contexto, impacto y mitigación.
- Formación y concienciación en seguridad: despliegue en local con Ollama para responder preguntas técnicas sobre CWE, CVE y tácticas de atacantes en un entorno sin conexión a internet, adecuado para equipos con requisitos de confidencialidad.
- Asistente de análisis defensivo en estaciones de trabajo: ejecución con llama.cpp en una GPU de consumo (con Q4_K_M, 16 GB) para revisar configuraciones, recomendaciones de hardening o descripciones de vulnerabilidades sin enviar datos a servicios en la nube.
- Clasificación y estructuración de inteligencia: uso del modelo para transformar informes no estructurados (avisos de fabricantes, boletines) en registros estructurados con campos como severidad, producto afectado y vector de ataque.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- VRAM estimada para inferencia según cuantización: Q4_K_M ~16 GB, Q5_K_M ~18 GB, Q6_K ~21 GB, Q8_0 ~30 GB, BF16 ~51 GB (tamaños aproximados de fichero según la model card; la VRAM real depende del contexto configurado y del backend).
- GPU recomendadas: para Q4_K_M, una GPU con al menos 16-24 GB de VRAM (RTX 4090, RTX 3090, A5000); para Q8_0 o BF16, A100 40/80 GB, H100 o múltiples GPU.
- Cabe en GPU de consumo: sí, con Q4_K_M o Q5_K_M en tarjetas de 24 GB (RTX 4090, RTX 3090) usando contexto moderado (por ejemplo, 8192 tokens); en tarjetas de 16 GB, Q4_K_M queda muy justo y puede requerir descarga parcial a RAM.
- Opciones de despliegue: llama.cpp (llama-cli, llama-server), Ollama (mediante Modelfile), y cualquier motor compatible con GGUF; el repositorio no menciona vLLM ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares
No se dispone de datos de benchmarks ni de especificaciones detalladas de modelos comparables en la información proporcionada, por lo que la comparativa cuantitativa no está disponible. Como referencia estructural, el modelo comparte familia (Qwen) y tamaño (27.7B) con otros modelos Qwen de ~27B, pero no se han facilitado resultados que permitan compararlos en tareas de CTI.

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| jalanhi/secura-gguf | 27.7B | no disponible | Apache 2.0 | GGUF | Conversión comunitaria de ThreatMon/qwen36-secura |
| ThreatMon/qwen36-secura | 27.7B | no disponible | Apache 2.0 | BF16 safetensors | Modelo original especializado en CTI |
| Otros modelos Qwen ~27B | no disponible | no disponible | no disponible | no disponible | Sin datos comparativos en la información disponible |

## Limitaciones y advertencias
- Es una conversión comunitaria no oficial: no está afiliada ni respaldada por ThreatMon, según indica el propio autor.
- El modelo original está orientado a investigación en ciberseguridad, análisis defensivo e inteligencia de amenazas; sus salidas pueden contener inexactitudes y deben validarse contra fuentes fiables antes de tomar decisiones operativas de seguridad.
- Riesgo de alucinación en identificadores CVE, puntuaciones CVSS, técnicas MITRE ATT&CK y referencias técnicas: conviene verificar cualquier dato concreto contra bases de datos oficiales.
- Idiomas soportados limitados a inglés y francés; no se documenta soporte de español.
- No se documenta la longitud máxima de contexto del modelo original; usar ventanas mayores que 8192 tokens puede degradar la calidad o exceder la memoria disponible.
- Las cuantizaciones Q4_K_M y Q5_K_M introducen pérdida de precisión respecto al BF16; en tareas de razonamiento técnico fino puede ser preferible Q6_K o Q8_0 si el hardware lo permite.
- La licencia Apache 2.0 permite uso comercial, pero deben respetarse los requisitos de atribución del modelo original y consultar su repositorio para los términos completos.
- No se dispone de información sobre sesgos del modelo ni sobre evaluaciones de seguridad de sus salidas.

## Enlaces
- Repositorio GGUF: https://huggingface.co/jalanhi/secura-gguf
- Modelo base: https://huggingface.co/ThreatMon/qwen36-secura
- Herramienta de conversión: llama.cpp (https://github.com/ggml-org/llama.cpp)
- Ollama: https://ollama.com
