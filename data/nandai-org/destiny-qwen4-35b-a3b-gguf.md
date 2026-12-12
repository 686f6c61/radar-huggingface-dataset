# nandai-org/Destiny-Qwen4-35B-A3B-GGUF

## Resumen

Destiny Qwen 4 es una distribución en formato GGUF del modelo Qwen3.6-35B-A3B, desarrollado originalmente por el equipo Qwen de Alibaba y cuantizado por nandai-org (Nandai Jewels) para su uso en Apple Silicon. Se trata de un modelo de lenguaje de arquitectura Mixture-of-Experts (MoE) con 34.660.610.688 parámetros totales y aproximadamente 3B parámetros activos por token, lo que permite una inferencia sorprendentemente eficiente para su tamaño. Incluye una tabla PLE Engram de 20.5B parámetros y un contexto nativo de 262.144 tokens extensible hasta 1.048.576 (1M) tokens.

El modelo está empaquetado específicamente para su uso local en macOS con chips Apple Silicon (M-series), con cuantizaciones optimizadas para memoria unificada de 16 GB, 24 GB y 32 GB. La distribución incluye tres artefactos GGUF estándar con verificación SHA-256, compatibles con Destiny.app, llama.cpp, Ollama y LM Studio, además de una variante nativa "1Q" propietaria (~11.7 GiB, 25.23 tok/s en M4 Pro).

Su relevancia radica en ofrecer un modelo de 35B parámetros con contexto de hasta 1M tokens, licencia Apache 2.0 sin restricciones comerciales, y capacidades de razonamiento y generación de código, todo ejecutable localmente en hardware de consumo Apple. Esto lo posiciona como una opción atractiva para desarrolladores que necesitan privacidad, ausencia de costes por token y flujos de trabajo con repositorios largos o documentos extensos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE), transformer con tabla PLE Engram |
| Parámetros totales | 34.660.610.688 (34.66B) |
| Parámetros activos | ~3B por token |
| Longitud de contexto | 262.144 tokens nativo, extensible a 1.048.576 (1M) |
| Tipos de cuantización | GGUF (incluye UD-Q2_K_XL de 11.45 GiB y variante nativa 1Q de ~11.7 GiB) |
| Idiomas soportados | Inglés (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo base Qwen3.6-35B-A3B emplea una arquitectura de mezcla de expertos (MoE) con 34.66B parámetros totales y aproximadamente 3B activos por token. Incorpora una tabla PLE Engram de 20.5B parámetros, un mecanismo que el autor describe como parte de la arquitectura del modelo base. El contexto nativo es de 262.144 tokens, ampliable hasta 1.048.576 tokens. No se dispone de información detallada sobre el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF/DPO en la información proporcionada.

La cuantización fue realizada por nandai-org con calibración imatrix dinámica `UD-` (atribuida a Unsloth AI), generando artefactos GGUF verificados con SHA-256. La variante nativa "1Q" es un formato propietario integrado en Destiny.app para Apple Silicon, con un rendimiento medido de 25.23 tok/s en un M4 Pro con 24 GB de memoria unificada, frente a 21.32 tok/s del estándar UD-Q2_K_XL a 8K de contexto. No se detalla si el modelo base recibió entrenamiento multimodal de visión, aunque la model card indica que el modelo upstream incluye preentrenamiento visión-lenguaje en formato Transformers, pero que los artefactos GGUF de este repositorio están empaquetados para texto, código, razonamiento cuantitativo y flujos de herramientas/JSON estructurados.

## Capacidades

- Generación de texto y razonamiento de múltiples pasos.
- Generación de código y refactorización de repositorios largos gracias al contexto de hasta 1M tokens.
- Razonamiento cuantitativo y matemático.
- Generación de JSON estructurado y esquemas.
- Flujos de trabajo con herramientas y function calling (etiquetas think para razonamiento).
- Capacidades multilingües limitadas a inglés y chino.
- Procesamiento de documentos extensos, auditorías técnicas y comparación de contratos.
- No se confirma soporte de visión en los artefactos GGUF de este repositorio, aunque el modelo base lo incluya en formato Transformers.

## Casos de uso

- Refactorización de repositorios largos: el contexto de hasta 1M tokens permite cargar múltiples archivos y realizar depuración multi-archivo y síntesis arquitectónica localmente en un Mac, sin costes por token.
- Generación de JSON y esquemas estructurados: adecuado para pipelines que requieren salidas JSON válidas (Schema.org JSON-LD, `/llms.txt`, auditorías SEO técnicas) gracias a su capacidad de generación estructurada.
- Investigación financiera y análisis documental: resumen de informes SEC EDGAR, comunicados de bancos centrales y documentos macro, integrado en el estudio de gráficos y backtesting de Destiny Trader (uso informativo, no asesoramiento financiero).
- Creación de minisites y HTML5 responsivo: generación de sitios web instantáneos y revisión de documentos de formato largo con verificación de originalidad.
- Asistencia en escritura y edición: revisión de contratos locales y comparación de documentos, con revisión humana obligatoria (no asesoramiento legal ni médico).
- Chat y Q&A sobre documentos: conversaciones multi-turno con contexto largo para atención al cliente o consultas sobre documentación extensa, ejecutadas localmente en Apple Silicon.
- Automatización de auditorías SEO y AEO: generación de JSON-LD de un solo `@graph` y optimización de citas académicas (arXiv, Crossref, OpenAlex).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente reporta métricas de velocidad de inferencia en Apple Silicon:

| Métrica | Valor |
|---|---|
| Velocidad Destiny Native 1Q (M4 Pro, 24 GB) | 25.23 tok/s |
| Velocidad UD-Q2_K_XL (M4 Pro, 24 GB, 8K contexto) | 21.32 tok/s |
| Memoria IOGPU Destiny 1Q | ~11.7 GiB |
| Tamaño UD-Q2_K_XL | 11.45 GiB |

## Requisitos de hardware

- VRAM/memoria unificada estimada: ~11.45-11.7 GiB para cuantizaciones Q2 (UD-Q2_K_XL y 1Q), apto para Macs con 16 GB de memoria unificada o superior.
- GPU recomendadas: Apple Silicon M-series (M1, M2, M3, M4 y variantes Pro/Max/Ultra) con memoria unificada de 16 GB, 24 GB o 32 GB.
- Cabe en GPU de consumo: sí, en Apple Silicon con 16 GB o más de memoria unificada. No se especifican requisitos para GPU NVIDIA/AMD en la información disponible.
- Opciones de despliegue: Destiny.app (macOS, notarizada), llama.cpp, Ollama, LM Studio.
- Latencia y throughput: 25.23 tok/s en M4 Pro con la variante nativa 1Q y 21.32 tok/s con UD-Q2_K_XL a 8K de contexto. No se dispone de datos para otras configuraciones.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Destiny Qwen 4 (Qwen3.6-35B-A3B) | 34.66B totales, ~3B activos | 262K nativo, 1M extensible | Apache 2.0 | GGUF en HF, Destiny.app |
| Qwen3.6-35B-A3B (base) | 34.66B totales, ~3B activos | 262K nativo, 1M extensible | Apache 2.0 | Transformers, safetensors |
| Alternativas de 30-35B MoE | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre otros modelos comparables de la misma categoría en la documentación proporcionada.

## Limitaciones y advertencias

- Idiomas limitados a inglés y chino; no se garantiza un rendimiento adecuado en castellano u otros idiomas.
- Riesgo de alucinación inherente a los modelos de lenguaje; la model card recomienda revisión humana en contextos legales, médicos y financieros.
- Los artefactos GGUF están empaquetados para texto, código y razonamiento estructurado; no se confirma soporte de visión en esta distribución, aunque el modelo base lo incluya.
- El rendimiento medido se limita a Apple Silicon (M4 Pro, 24 GB); no hay datos de latencia o throughput en otras plataformas.
- La variante nativa "1Q" es un formato propietario de Destiny.app y no es un GGUF estándar; para otros entornos debe usarse UD-Q2_K_XL u otras cuantizaciones estándar.
- La licencia Apache 2.0 permite uso comercial sin restricciones, pero el modelo base y la cuantización deben verificarse con sus respectivos repositorios upstream.
- No se dispone de información sobre sesgos específicos conocidos ni sobre la composición del dataset de entrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/nandai-org/Destiny-Qwen4-35B-A3B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Descarga Destiny para macOS: https://nandai.org/download
- Chat y Q&A de documentos: https://nandai.org/chat
- SEO y AEO Studio: https://nandai.org/seo
- Writing & Clarity: https://nandai.org/writing-engine
- Citation Verifier: https://nandai.org/integrity-engine
- Instant Minisites: https://nandai.org/minisites
- PDF Studio: https://nandai.org/pdf
- Space interactivo 1Q vs 2Q: https://huggingface.co/spaces/nandai-org/Destiny-1Q-vs-2Q-Live-Showcase
- Mirror público: https://nandai.org/git/destiny-app
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
