# AnosVoldigoad1/PAI-Pocket-AI-Models

## Resumen

PAI Pocket AI Models es un repositorio de modelos para inferencia 100 % offline en Android, mantenido por AnosVoldigoad1. No es un modelo único, sino un catálogo («hub») que reúne pesos ya cuantizados y empaquetados para dos motores: LiteRT-LM (Google) y llama.cpp. Incluye 9 modelos de chat y 2 modelos de embeddings para RAG local, con un registro (`registry.json`) que mapea cada variante a su tamaño exacto, requisitos mínimos de RAM y motor recomendado.

El catálogo es bilingüe inglés-persa y está orientado a dispositivos con entre 3 GB y 8 GB o más de RAM. Combina modelos oficiales (Gemma 4 E2B/E4B, MiniCPM5 1B/2B, LFM3 1.7B, EmbeddingGemma 2) con variantes «uncensored» (abliterated) de Gemma 4, Qwen 3.5 4B y builds híbridos INT2/INT4 con contexto de 64K. Los pesos se distribuyen en formatos `.litertlm` y `.gguf`, alineados a páginas de 16 KB de Android, e incluyen soporte de visión (`mmproj`) y aceleración Vulkan y KleidiAI.

Su relevancia actual reside en que empaqueta y documenta todo el pipeline de despliegue on-device —tamaños exactos, hashes SHA-256, cuantizaciones y mínimos de RAM— en un único punto, simplificando la integración de IA generativa y RAG sin conexión en aplicaciones Android.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No disponible (catálogo heterogéneo; cada variante procede de un modelo base distinto) |
| Parámetros totales | 1.728.801.600 (metadatos del Hub para el repo; cada variante tiene su propio tamaño) |
| Parámetros activos | No disponible |
| Longitud de contexto | Hasta 64K en Gemma 4 E4B Uncensored (ring buffer 2048); 8K en MiniCPM5 1B/2B; no disponible para el resto |
| Tipos de cuantización | INT4 (QAT, GPTQ, abliterated), INT2/INT4 mixto (GSQ-RCO), Q4_0 dinámico con Q6_K en head/embed, WI4B32/WI8 AFP32 |
| Idiomas soportados | Inglés (en) y persa (fa) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.litertlm` (LiteRT-LM) y `.gguf` (llama.cpp); `mmproj` F16 para visión |

## Arquitectura y entrenamiento

El repositorio no define una arquitectura propia: agrupa variantes de modelos base de terceros optimizadas para inferencia en dispositivo. Los motores soportados son LiteRT-LM (para GPU Android con cuantizaciones INT4 e híbridas INT2/INT4) y llama.cpp (GGUF con cuantización dinámica Q4_0 y cabezas/embeddings en Q6_K). Las builds de Gemma 4 incluyen decodificación especulativa multi-token (MTP) y la variante E4B Uncensored emplea un esquema «Heretic GSQ-RCO» mixto INT2/INT4 con contexto de 64K mediante ring buffer de 2048 tokens.

No se documentan detalles de entrenamiento (número de tokens, composición del dataset, fases de RLHF/DPO) para este repositorio, ya que se trata de pesos derivados de modelos públicos. Sí se indica que varias variantes son «abliterated» (eliminación de capas/sesgos de rechazo) y que los builds están alineados a páginas de 16 KB de Android, requisito creciente en el ecosistema de nuevas versiones de Android.

## Capacidades

- Generación de texto conversacional bilingüe inglés-persa.
- Razonamiento multimodal en Gemma 4 E2B y E4B (visión y audio nativos).
- Visión en Qwen 3.5 4B Uncensored (proyección `mmproj` en F16 con llama.cpp).
- Modo «thinking» en Gemma 4 (E2B y E4B, oficial y uncensored).
- Generación de código en Qwen 3.5 4B y MiniCPM5.
- Tool calling / function calling en formato JSON vía LFM3 1.7B (optimizado con KleidiAI ARM).
- Razonamiento multi-paso en MiniCPM5 2B con 8K de contexto.
- Indexación semántica local con EmbeddingGemma 2 740M (multimodal) y 270M (solo texto).
- Ejecución 100 % offline en Android con aceleración Vulkan y KleidiAI.

## Casos de uso

- Asistente conversacional offline en móvil de gama media: con Gemma 4 E2B (2,31 GiB) o LFM3 1.7B (0,98 GiB) en LiteRT-LM/llama.cpp cabe en 3-6 GB de RAM y ofrece respuestas multi-turno sin red.
- RAG documental local: EmbeddingGemma 2 740M indexa PDFs y notas en el dispositivo; el flujo recupera fragmentos y los pasa al modelo de chat para respuestas con contexto local.
- Transcripción y comprensión de imágenes o audio en campo: Gemma 4 E4B oficial (3,25 GiB, visión y audio nativos) permite responder preguntas sobre fotos o grabaciones sin subir datos a la nube.
- Atención al usuario en persa e inglés: Qwen 3.5 4B (2,37-2,56 GiB) cubre QA bilingüe con calidad de código y texto, adecuado para aplicaciones de mercado iraní sin conexión.
- Agentes locales con tool calling: LFM3 1.7B emite JSON válido y llama funciones (calendario, contactos, APIs del sistema) desde el dispositivo con menos de 1 GiB de pesos.
- Autocompletado y generación de código en terminal móvil o IDE ligero: Qwen 3.5 4B o MiniCPM5 2B, con 2-4 GB de pesos, sirven para sugerencias en editor sin dependencia de servidor.
- Análisis visual en contexto largo: Gemma 4 E4B Uncensored 64K permite razonar sobre documentos extensos o conversaciones largas con imágenes mediante el ring buffer de 2048 tokens.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- 3 GB de RAM mínimo: MiniCPM5 1B (756 MiB), LFM3 1.7B (0,98 GiB).
- 4 GB de RAM mínimo: MiniCPM5 2B (1,44 GiB), EmbeddingGemma 2 270M.
- 6 GB de RAM mínimo: Gemma 4 E2B (2,31-2,41 GiB), Qwen 3.5 4B (2,37-2,56 GiB), EmbeddingGemma 2 740M.
- 8 GB de RAM mínimo: Gemma 4 E4B (3,25-3,38 GiB).
- GPU recomendadas: no disponibles (el catálogo apunta a GPU móviles Android; no se especifican modelos concretos de escritorio ni de datacenter).
- Cabe en consumer GPU de escritorio: sí, en RTX 3060 12 GB / RTX 4090 24 GB para las variantes INT4; no aplica a A100/H100 en el diseño original.
- Opciones de despliegue: LiteRT-LM (Android), llama.cpp (multi-plataforma, GGUF), Ollama (si se portan los GGUF), TGI y vLLM no soportados oficialmente para `.litertlm`.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Plataforma |
|---|---|---|---|---|---|
| PAI Pocket (catálogo, Gemma 4 E2B) | 1,7 B aprox. (metadatos Hub) | 8K (E2B); 64K (E4B Uncensored) | INT4 QAT, INT2/INT4 mixto | Apache 2.0 | Android on-device (LiteRT-LM, llama.cpp) |
| Gemma 2 2B (Google) | 2,6 B | 8K | INT4, GGUF | Gemma Terms (uso comercial limitado) | Multiplataforma (llama.cpp, Keras, etc.) |
| Qwen 2.5 3B (Alibaba) | 3,1 B | 32K | GGUF, INT4 | Apache 2.0 (mayoría de tamaños) | Multiplataforma |
| Phi-3 mini (Microsoft) | 3,8 B | 128K | GGUF, INT4 | MIT | Multiplataforma |

## Limitaciones y advertencias

- Catálogo de modelos base de terceros: las garantías de calidad, sesgos y alineación dependen de cada modelo original, no de un entrenamiento propio.
- Varias builds son «uncensored»/abliterated, lo que reduce la seguridad de moderación y aumenta el riesgo de contenido inapropiado; no recomendables en producción orientada al público general sin filtros adicionales.
- El cuantizado INT4 e INT2/INT4 híbrido puede degradar ligeramente el razonamiento, el código y la coherencia en secuencias largas.
- La cobertura de idiomas se limita a inglés y persa; no hay evidencia de soporte en castellano para las variantes descritas.
- Licencia Apache 2.0 del repositorio, pero es necesario revisar las licencias de los modelos base (algunos, como Gemma, tienen términos propios).
- El contexto 64K de Gemma 4 E4B Uncensored depende de un ring buffer de 2048 tokens: la ventana efectiva en inferencia puede verse reducida.
- No se publican benchmarks ni métricas de throughput; la valoración de rendimiento debe hacerse por pruebas propias.
- Los pesos `.litertlm` están orientados a GPU móvil Android con alineación 16 KB; fuera de ese entorno requieren conversión.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/AnosVoldigoad1/PAI-Pocket-AI-Models
- Registro del catálogo: https://huggingface.co/AnosVoldigoad1/PAI-Pocket-AI-Models/resolve/main/registry.json
- Gemma 4 E2B oficial (LiteRT-LM): https://huggingface.co/litert-community/gemma-4-E2B-it-litert-lm
- Gemma 4 E4B oficial (LiteRT-LM): https://huggingface.co/litert-community/gemma-4-E4B-it-litert-lm
- Documentación de LiteRT-LM: https://ai.google.dev/edge/litert
- Guía de páginas de 16 KB en Android: https://developer.android.com/guide/practices/page-sizes
- llama.cpp (GitHub): https://github.com/ggml-org/llama.cpp
- ARM KleidiAI: https://developer.arm.com/community/arm-kleidiai
