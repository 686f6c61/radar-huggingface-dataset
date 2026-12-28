# Koulano/DeepSeek-V4.1-Flash

## Resumen
DeepSeek-V4.1-Flash es un modelo multimodal de tipo Mixture-of-Experts (MoE) publicado en Hugging Face bajo el identificador Koulano/DeepSeek-V4.1-Flash, con licencia MIT y pipeline image-text-to-text. Según la model card, el modelo procesa de forma nativa imágenes y texto, y genera texto de manera autorregresiva con una arquitectura Causal Encoder-Decoder (CED) de 40 capas (20 de encoder causal más 20 de decoder). El backbone declara 552B parámetros y una longitud de contexto de hasta un millón de tokens.

Su relevancia técnica se centra en la compresión del KV cache: la card afirma una huella global de 890 bytes por token (aproximadamente 1/4 de DeepSeek-V4-Flash y 437 veces menor que DeepSeek-V1), gracias a Compressed Sparse Attention 2 (CSA2), caché principal en FP4 (E2M1 con una escala E4M3 cada 16 canales) y SWA Bounded Replay. Además, el modelo activa 8B parámetros por token en prefill y 16B en decode.

La ficha se basa en la información pública disponible en el repositorio (510,3 GB, creado y actualizado el 28 de diciembre de 2026, sin descargas ni likes). Los datos de autoría del repositorio apuntan a Koulano, mientras que la model card hace referencia a la familia DeepSeek; conviene verificar la procedencia antes de un uso en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Causal Encoder-Decoder (CED), Transformer de 40 capas (20 encoder causal + 20 decoder), Mixture-of-Experts |
| Parametros totales | 552B en el backbone; 196B adicionales en Engram (memoria condicional con acceso disperso) |
| Parametros activos | 8B por token en prefill; 16B por token en decode; 6 expertos enrutados activos por token (384 expertos enrutados + 1 compartido por capa MoE) |
| Longitud de contexto | Hasta 1.000.000 tokens (entrenamiento con atención dispersa a 64K y extensión a 1M a los 34T tokens) |
| Tipos de cuantizacion | FP8 (tag), pesos en 8-bit (tag), KV cache principal en FP4 E2M1 con escala E4M3 cada 16 canales |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | Safetensors (biblioteca transformers) |

## Arquitectura y entrenamiento
El modelo emplea una arquitectura Causal Encoder-Decoder en la que el KV cache global del decoder se proyecta desde los estados ocultos finales del encoder, en lugar de derivarse de los estados ocultos de cada capa del decoder. Esta decisión reduce el coste por token a 8B parámetros activos en prefill y 16B en decode. La atención se gestiona mediante Compressed Sparse Attention 2 (CSA2), que asigna a cada capa uno de tres modos estáticos (Full, Reindex o Reuse) para compartir KV principal e indexador K entre capas y reutilizar índices Top-K de atención dispersa. En el decoder, un Hierarchical Sparse Indexer restringe las capas indexadoras posteriores a un conjunto de candidatos construido por la primera capa Full, acotando el coste del indexador independientemente de la longitud de contexto.

El módulo SWA Bounded Replay reconstruye los estados KV de atención de ventana deslizante faltantes reproduciendo solo los n_win tokens más recientes, sin necesidad de persistir el KV SWA en SSD; la card afirma que esto reduce la huella persistente del KV cache a aproximadamente 1/8 de la de DeepSeek-V4-Flash. Otros componentes son Single-Pass mHC (mezcla residual revisada con kernel Mega-mHC), Engram conditional memory (196B parámetros de acceso disperso por búsqueda basada en tokens) y DSpark speculative decoding (generación de borradores semiautorregresiva con verificación programada por confianza). La parte multimodal consta de un vision encoder DeepSeek-ViT entrenado desde cero con 2D-RoPE y downsampling 3×3 pixel-unshuffle, más un proyector MLP de dos capas que convierte imágenes en embeddings visuales procesados junto al texto desde el inicio del preentrenamiento.

El preentrenamiento se realizó desde cero sobre un corpus multimodal de 45T tokens. El postentrenamiento sigue el paradigma estándar SFT → RL → on-policy distillation (OPD) sin modificaciones algorítmicas, con cambios centrados en la síntesis automática a gran escala de tareas y entornos de agente con escalado progresivo de datos, tareas y rollouts. El modelo incluye un ajuste de esfuerzo de razonamiento continuo y controlable (entero 1–100) que intercambia coste de inferencia por precisión.

## Capacidades
- Generación de texto autorregresiva con razonamiento controlable mediante un parámetro entero de esfuerzo (1–100).
- Procesamiento multimodal nativo de imagen y texto (pipeline image-text-to-text).
- Contexto de hasta un millón de tokens, con atención dispersa y KV cache comprimido para cargas con muchas entradas.
- Ejecución de tareas de agente: la card describe datos de entrenamiento específicos de tareas y entornos de agente, además de benchmarks agenticos.
- Decodificación especulativa DSpark para reducir la latencia de generación.
- Memoria condicional Engram de 196B parámetros con acceso disperso por tokens.
- Soporte de tool calling / function calling: no disponible en la información proporcionada (no se detalla de forma explícita).
- Idiomas: no disponible.
- Capacidades de audio u otras modalidades: no disponible.

## Casos de uso
- Atención al cliente con conversaciones largas: el contexto de hasta 1M tokens y un KV cache de 890 bytes por token permiten mantener hilos multi-turno extensos con historial completo sin reentrenamiento, reduciendo el coste de memoria frente a un Transformer convencional.
- Procesamiento de documentos e informes extensos con imágenes: al aceptar image-text-to-text de forma nativa, el modelo puede analizar documentos escaneados, tablas y gráficos junto al texto en una sola pasada, útil para extracción de datos y resúmenes de expedientes.
- Pipelines de agentes con muchas entradas: el coste de prefill de 8B parámetros activos por token favorece escenarios donde el contexto de entrada domina (RAG masivo, repositorios de código, registros de conversaciones), con mejor relación coste/precisión mediante el esfuerzo de razonamiento ajustable.
- Automatización de tareas de agente con herramientas: el entrenamiento centrado en tareas y entornos de agente y el ajuste de esfuerzo de razonamiento lo hacen adecuado para flujos de varios pasos donde se puede subir el esfuerzo en pasos críticos.
- Análisis de repositorios de código o bases de conocimiento: el contexto de 1M tokens permite cargar múltiples archivos o documentos relacionados y formular consultas transversales.
- Generación asistida con decodificación especulativa: DSpark puede integrarse en servidores de inferencia para reducir la latencia percibida en tareas de generación interactiva.
- Evaluación de razonamiento con presupuesto variable: el entero 1–100 de esfuerzo de razonamiento permite desplegar un mismo modelo con distintos niveles de coste según la criticidad de la consulta.

## Benchmarks y rendimiento
La model card incluye una sección de resultados de evaluación del modelo base, pero los valores numéricos no están presentes en la información proporcionada; solo se indica que la evaluación se realizó en un framework interno y que las puntuaciones dentro de 0,3 se consideran equivalentes. No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- Tamaño del repositorio: 510,3 GB, lo que implica un almacenamiento considerable para los pesos en safetensors y cuantizaciones 8-bit/FP8.
- VRAM estimada: no disponible de forma explícita. La card destaca que el KV cache global ocupa 890 bytes por token y que la caché persistente se reduce aproximadamente a 1/8 frente a DeepSeek-V4-Flash, pero no detalla la VRAM necesaria para los pesos.
- GPU recomendadas: no disponible en la información proporcionada.
- Compatibilidad con GPU de consumo: no disponible; el tamaño de 552B parámetros del backbone y la memoria de pesos hacen improbable su ejecución en GPU de consumo, pero no se confirma en la información.
- Opciones de despliegue: no se mencionan vLLM, llama.cpp, Ollama ni TGI; solo se indica compatibilidad con endpoints y con la biblioteca transformers.
- Latencia y throughput: no disponibles; se menciona DSpark speculative decoding como mecanismo para reducir latencia, sin cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | KV cache por token | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash | 552B backbone + 196B Engram | 1M tokens | 890 bytes (FP4) | MIT | Repositorio Hugging Face Koulano/DeepSeek-V4.1-Flash |
| DeepSeek-V4-Flash | No disponible | No disponible | ~4× mayor que V4.1-Flash según la card | No disponible | No disponible en la información |
| DeepSeek-V1 | No disponible | No disponible | ~437× mayor que V4.1-Flash según la card | No disponible | No disponible en la información |

Otras alternativas de la misma categoría (multimodales MoE de gran tamaño con contexto largo) no están documentadas en la información proporcionada.

## Limitaciones y advertencias
- Procedencia y autoría: el repositorio pertenece a Koulano con 0 descargas y 0 likes, pero la model card referencia la familia y la documentación de DeepSeek; conviene verificar la legitimidad y los pesos antes de cualquier uso en producción.
- Idiomas soportados no disponibles: no se puede confirmar el rendimiento multilingüe ni la calidad en castellano.
- Riesgo de alucinación: no hay datos publicados de evaluación ni de mitigaciones concretas en la información disponible.
- Sesgos conocidos: no disponibles.
- Restricciones de licencia: la licencia declarada es MIT, permisiva para uso comercial, pero la ausencia de verificación del origen de los pesos añade un riesgo legal que debe revisarse.
- Requisitos de hardware no detallados: el tamaño de 510,3 GB del repositorio y los parámetros declarados implican infraestructura de alto coste, sin cifras oficiales de VRAM ni de despliegue.
- Resultados de benchmarks ausentes en la información: la sección de evaluación de la model card está truncada, por lo que no se pueden validar las afirmaciones de rendimiento.
- Dependencia de componentes propietarios o kernels específicos (CSA2, DSpark, Mega-mHC): su disponibilidad fuera del stack del autor no está confirmada en la información.

## Enlaces
- Hugging Face: https://huggingface.co/Koulano/DeepSeek-V4.1-Flash
- Technical Report (referenciado en la card): https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash/blob/main/DeepSeek_V41_Tech_Report.pdf
- Web de DeepSeek: https://www.deepseek.com/
- Chat de DeepSeek: https://chat.deepseek.com/
- Organización en Hugging Face: https://huggingface.co/deepseek-ai
- Twitter/X de DeepSeek: https://twitter.com/deepseek_ai
- Logo y recursos referenciados en la card: https://github.com/deepseek-ai/DeepSeek-V2/blob/main/figures/logo.svg
