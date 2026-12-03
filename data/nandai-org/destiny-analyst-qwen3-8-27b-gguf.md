# nandai-org/Destiny-Analyst-Qwen3.8-27B-GGUF

## Resumen

Destiny Analyst es una cuantización GGUF del modelo denso Qwen3.8-27B, publicada por nandai-org (Nandai Jewels) como componente analítico de su aplicación Destiny para macOS. El modelo base lo desarrolla el equipo Qwen de Alibaba y está orientado a razonamiento, generación de código, contexto largo y síntesis factual estructurada. Esta variante concreta se distribuye en formato GGUF con cuantizaciones verificadas mediante SHA-256 y está pensada para ejecución local en Apple Silicon con memoria unificada de 24 GB o más.

La relevancia de esta ficha radica en que empaqueta un modelo de 26.895.998.464 parámetros (aproximadamente 27B) con una ventana de contexto nativa de 262.144 tokens, extensible hasta 1.000.000 según la model card, bajo licencia Apache 2.0 sin restricciones de uso comercial. El autor lo posiciona como especialista en investigación cuantitativa, ingeniería de software y redacción estructurada, con un modo de profundidad de razonamiento controlable.

Conviene señalar que la model card incluye abundante material promocional sobre la aplicación Destiny y sus flujos de trabajo, pero aporta pocos detalles técnicos sobre el proceso de entrenamiento del modelo base. Los datos de benchmarks no se publican en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Qwen3.8-27B); 64 capas segun model card |
| Parametros totales | 26.895.998.464 (~27B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 262.144 tokens nativos, extensible hasta 1.000.000 segun model card |
| Tipos de cuantizacion | UD-Q4_K_M (15,66 GiB), Q3_K_S (11,45 GiB), UD-Q6_K (20,47 GiB) |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (con imatrix) |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer denso de aproximadamente 27B parámetros y 64 capas, según los datos de la model card. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron fases de RLHF o DPO en el modelo base Qwen3.8-27B. La model card menciona que el modelo upstream incluye preentrenamiento visión-lenguaje en formato Transformers, pero que esta cuantización GGUF está verificada únicamente para texto denso, razonamiento cuantitativo, salida estructurada JSON/schema y flujos de código.

La innovación destacable de este paquete es el proceso de cuantización con imatrix (matriz de importancia) y la verificación criptográfica de cada artefacto mediante digest SHA-256 fijado antes de la activación. Se ofrecen tres niveles de cuantización con tamaños exactos en bytes documentados. El autor indica compatibilidad con endpoints y un modo de razonamiento de profundidad controlable, aunque no detalla el mecanismo técnico de esa funcionalidad.

## Capacidades

- Generación de texto denso con énfasis en síntesis factual de alta densidad.
- Razonamiento cuantitativo y análisis de documentos financieros (informes SEC EDGAR, comunicados de bancos centrales, informes de posicionamiento).
- Generación de código y esquemas: componentes HTML/CSS/TypeScript, documentación técnica y revisión multiarchivo.
- Salida estructurada JSON y Schema.org JSON-LD con grafos multi-entidad.
- Redacción técnica y académica estructurada, con verificación de citas (arXiv, Crossref, OpenAlex según la model card).
- Modo de razonamiento con profundidad controlable (etiquetas think, según la model card).
- Capacidades multilingües limitadas a inglés y chino.
- No se documenta soporte explícito de tool calling ni de function calling en la información disponible.
- No se documenta soporte de agentes multi-paso más allá de la mención genérica a flujos de trabajo de la aplicación.

## Casos de uso

- Análisis de informes financieros regulatorios: el modelo puede procesar presentaciones SEC EDGAR o comunicados de política monetaria y sintetizar los puntos clave, aprovechando su ventana de contexto de 262K tokens para ingerir documentos completos sin fragmentación.
- Generación de esquemas JSON-LD complejos: útil para autoría de grafos Schema.org multi-entidad en proyectos SEO/AEO, donde la salida estructurada y el razonamiento sobre entidades relacionadas son críticos.
- Revisión de código multiarchivo: con contexto largo puede cargar varios ficheros de un repositorio y generar revisiones o componentes TypeScript coherentes con el resto del proyecto.
- Redacción de documentación técnica: generación de hubs de documentación y guías a partir de especificaciones extensas, manteniendo consistencia terminológica gracias al contexto amplio.
- Revisión de contratos y documentos legales: comparación de cláusulas y elaboración de resúmenes ejecutivos estructurados con residencia de datos local, adecuado para entornos que no pueden enviar documentos a la nube.
- Ejecución local en Mac para investigación sensible: al correr íntegramente en Apple Silicon con memoria unificada, permite analizar datos propietarios sin salida a servicios externos, con cuantización Q4_K_M en equipos de 24-32 GB.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card incluye gráficos de throughput para Apple M4 Pro con 24 GB de memoria unificada, pero no se proporcionan cifras numéricas de rendimiento en tareas estándar (MMLU, HumanEval, GSM8K u otras) en el material consultado.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 24 GB o más para UD-Q4_K_M (15,66 GiB de pesos); 24 GB para Q3_K_S (11,45 GiB); 36 GB o más para UD-Q6_K (20,47 GiB).
- El autor orienta el paquete a Apple Silicon (M1, M2, M3, M4) con memoria unificada; no se documentan requisitos para GPU dedicadas NVIDIA o AMD.
- En consumer GPU: no se confirma compatibilidad; un modelo de 27B en Q4 requiere al menos 16-20 GB de VRAM, lo que lo situaría al límite de una RTX 4090 (24 GB), pero no hay validación documentada en la información disponible.
- Opciones de despliegue: llama.cpp y entornos compatibles con GGUF; el autor distribuye la aplicación Destiny para macOS y menciona compatibilidad con endpoints. No se documenta soporte de vLLM ni TGI para este paquete.
- Latencia y throughput: solo se aportan gráficos de telemetría para M4 Pro sin cifras textuales; no disponible como dato numérico.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Destiny Analyst Qwen3.8-27B GGUF | ~27B denso | 262K (hasta 1M) | Apache 2.0 | GGUF | Cuantizaciones verificadas, orientado a Apple Silicon |
| Qwen3.8-27B (base) | ~27B denso | 262K (hasta 1M) | Apache 2.0 | Safetensors | Modelo upstream, incluye visión en formato Transformers |
| Alternativas de ~27-32B denso | no disponible | no disponible | no disponible | no disponible | No se dispone de datos verificados de modelos comparables en la información proporcionada |

No se dispone de información suficiente para establecer una comparativa cuantitativa con modelos alternativos de la misma categoría; los datos de rendimiento del modelo base no se incluyen en el material consultado.

## Limitaciones y advertencias

- Idiomas limitados a inglés y chino; el rendimiento en castellano no está documentado y probablemente sea inferior.
- La model card es fundamentalmente promocional y no aporta detalles sobre el entrenamiento, los datos ni los benchmarks; la evaluación independiente es imposible con la información disponible.
- Riesgo de alucinación inherente a los modelos de lenguaje, agravado en dominios financieros y legales donde la model card advierte explícitamente que se requiere revisión humana.
- El modelo no constituye asesoramiento financiero, legal ni médico, según las advertencias del propio autor.
- Aunque la licencia Apache 2.0 permite uso comercial sin restricciones, la cuantización GGUF concreta y su verificación son responsabilidad de nandai-org; conviene validar los checksums antes de desplegar.
- Las capacidades de visión del modelo base no están verificadas en esta cuantización GGUF, que solo cubre texto.
- No se documenta soporte de tool calling ni de agentes multi-paso, lo que limita su uso en pipelines automatizados complejos.
- El enfoque en Apple Silicon deja sin validar el despliegue en GPU dedicadas o entornos de servidor convencionales.

## Enlaces

- Hugging Face: https://huggingface.co/nandai-org/Destiny-Analyst-Qwen3.8-27B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Sitio del autor: https://nandai.org
- Descarga de la aplicación: https://nandai.org/download
- Calculadora de memoria unificada GGUF: https://nandai.org/tools/gguf-vram-calculator
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- DOI Zenodo 1: https://doi.org/10.5281/zenodo.24711716
- DOI Zenodo 2: https://doi.org/10.5281/zenodo.24711718
- DOI Zenodo 3: https://doi.org/10.5281/zenodo.24712377
- DOI Zenodo 4: https://doi.org/10.5281/zenodo.24712381
- X oficial: https://x.com/nandaiorg
