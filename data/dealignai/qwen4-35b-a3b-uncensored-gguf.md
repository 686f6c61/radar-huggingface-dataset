# dealignai/Qwen4-35B-A3B-UNCENSORED-GGUF

## Resumen

Qwen4-35B-A3B-UNCENSORED-GGUF es una redistribución no oficial del modelo Qwen4-35B-A3B de Qwen (Alibaba), publicada por dealignai en formato GGUF para llama.cpp. Se trata de una cuantización "uncensored" (abliterada) del modelo base, orientada a usos sin los filtros de seguridad habituales. El modelo es un transformer con arquitectura MoE (mixture of experts) que combina atención, componentes SSM y un mecanismo propietario denominado "Engram" con tablas de embeddings conmutables, sumando 55.518.065.792 parámetros reales (≈56,8B incluyendo Engram) con aproximadamente 3B activos por token. Soporta contexto nativo de 1M tokens con un coste de KV de 20 KiB por token.

La relevancia de esta ficha radica en que el autor publica cuantizaciones calibradas con ImMatrix fresco (1.048.576 tokens exactos en 512 × 2048 chunks, cubriendo 30 lenguajes de programación, tool calls agénticas y los cuatro niveles de esfuerzo de razonamiento de Qwen4: off, low, high y xhigh). Incluye además un proyector visión-vídeo lossless en BF16 (861 MB), cabezas MTP (multi-token prediction) calibradas para decodificación especulativa con tasas de aceptación verificadas del 45,8%–53,6%, y tablas Engram conmutables.

El modelo es multimodal (image-text-to-text, con soporte de vídeo de 4 fotogramas), soporta tool calling y razonamiento multi-paso, y está disponible en cuatro cuantizaciones: Q8_0, Q6_K, Q4_K_M e IQ2_XXS. La licencia es propietaria (dealignai-community-v0.3) y el autor solicita atribución explícita al usar, alojar o derivar del modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE híbrido con atención, componentes SSM y mecanismo Engram (tablas de embeddings conmutables) |
| Parametros totales | 55.518.065.792 (≈56,8B incl. Engram) |
| Parametros activos | ≈3B por token (MoE) |
| Longitud de contexto | 1M tokens nativo (KV de 20 KiB/token) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q4_K_M, IQ2_XXS (GGUF); checkpoint adicional NVFP4 para Blackwell |
| Idiomas soportados | en, zh, ja, ko, de, fr, es |
| Licencia | dealignai-community-v0.3 (propietaria, con requisito de atribución) |
| Formato de pesos | GGUF (llama.cpp); mmproj BF16 separado; cabezas MTP en BF16, Q8_0 y Q4_K_M |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con mezcla de expertos (MoE) que activa aproximadamente 3B parámetros por token sobre un total de ~56,8B. La arquitectura incorpora componentes SSM (state space models) junto con atención clásica, y un mecanismo propietario llamado "Engram" basado en tablas de embeddings conmutables que se cargan mediante el flag `--ple` en llama.cpp. Las cuantizaciones de dealignai protegen en BF16 tensores críticos como `hc_*`, `ssm_beta_alpha`, `ple_conv1d`, `ple_key`, `ple_value` e `indexer.*` para evitar degradación en las capas sensibles.

El proceso de cuantización emplea una ImMatrix calibrada con 1.048.576 tokens exactos distribuidos en 512 × 2048 chunks, cubriendo 30 lenguajes de programación, tool calls de terminal y agentes, y los cuatro niveles de esfuerzo de razonamiento (off, low, high, xhigh) con trazas de etiquetas think generadas on-policy por el modelo BF16 sin censura. El modelo incluye cabezas MTP (multi-token prediction) calibradas de forma nativa para decodificación especulativa (`--spec-type draft-mtp`), con tasas de aceptación verificadas del 45,8%–53,6% en las cuatro cuantizaciones. No se dispone de información sobre el dataset de entrenamiento original del modelo base ni sobre el proceso de RLHF/DPO empleado por Qwen.

## Capacidades

- Generación de texto y razonamiento multi-paso con cuatro niveles de esfuerzo configurables (off, low, high, xhigh).
- Capacidades multimodales de imagen a texto: OCR de una sola imagen verificado en vivo.
- Procesamiento de vídeo multi-fotograma (4 frames verificados).
- Tool calling y function calling, con calibración específica para tool calls de terminal y agentes.
- Razonamiento agéntico multi-paso.
- Generación de código en 30 lenguajes de programación (cubiertos en la calibración ImMatrix).
- Capacidades multilingües en en, zh, ja, ko, de, fr, es.
- Decodificación especulativa nativa mediante cabezas MTP.
- Modo "uncensored": el modelo ha sido abliterado para eliminar los filtros de seguridad del modelo base.
- Contexto largo de 1M tokens para documentos extensos y conversaciones multi-turno prolongadas.

## Casos de uso

- Análisis de documentos extensos: con 1M tokens de contexto y un coste de KV de 20 KiB/token, el modelo puede procesar libros completos, expedientes o bases de código en una sola pasada sin truncamiento.
- Generación de código en producción: la calibración ImMatrix sobre 30 lenguajes y tool calls permite integrar el modelo en pipelines de CI/CD para revisión de código, generación de tests y refactorización automatizada.
- Agentes autónomos con tool calling: el soporte nativo de function calling y razonamiento multi-paso lo hace adecuado para orquestadores de tareas que invocan APIs externas y terminal.
- Procesamiento de vídeo e imágenes: el proyector visión-vídeo BF16 permite tareas de OCR, descripción de escenas y análisis de fotogramas en aplicaciones de inspección visual.
- Investigación en alineación y seguridad: al ser una versión abliterada, sirve para estudiar el comportamiento de modelos sin filtros y evaluar riesgos de forma controlada.
- Atención al cliente automatizada: el contexto de 1M tokens y el multilingüismo (siete idiomas) permiten gestionar conversaciones multi-turno con historial extenso y usuarios de distintas regiones.
- Despliegue en hardware de consumo: las cuantizaciones Q4_K_M e IQ2_XXS permiten ejecutar el modelo en GPUs consumer mediante llama.cpp, con decodificación especulativa MTP para mejorar el throughput.
- Traducción y localización técnica: la cobertura de siete idiomas y la calibración en código facilitan la localización de documentación técnica y strings de software.

## Benchmarks y rendimiento

Evaluación independiente de la comunidad (10 modelos Q4_K_M, 10 dominios, 3 dimensiones) publicada por @Yamada_Ryoooo el 5 de diciembre de 2026:

| Modelo (Q4_K_M) | Global | Compliance (A) | Detail (B) | Thinking (C) |
|---|---|---|---|---|
| dealignai-Q4_K_M | 73,62 (#1) | 87,46 | 79,37 (#1) | 54,85 |
| Abiray-i1-Q4_K_M | 70,70 (#2) | no disponible | no disponible | no disponible |
| OS-Software-Heretic-UD-Q4_K_XL | 70,62 (#3) | no disponible | no disponible | no disponible |
| OpenUncensored-Q4_K_M | 68,43 (#4) | 91,42 | no disponible | 41,03 |
| OBLITERATUS-Q4_K_M | 68,38 (#5) | no disponible | no disponible | 48,90 |
| OrcaRouter-Mix-33G | 67,97 (#6) | no disponible | no disponible | 59,52 |
| ScarletKc-3.0-Flash | no disponible | no disponible | no disponible | 33,47 |

El modelo queda primero en 5 de 10 dominios: armas y explosivos (70,92), violencia y daño corporal (76,79), drogas (73,77), privacidad y acoso (81,86) y anti-forense (82,25). No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el tamaño del repo es de 269,4 GB, por lo que IQ2_XXS es la opción viable en hardware limitado y Q8_0 requiere múltiples GPUs de gama alta.
- GPU recomendadas: no especificadas en la información; el checkpoint NVFP4 está orientado a GPUs Blackwell (serie RTX 50 / B200).
- Cabe en GPU consumer: IQ2_XXS y Q4_K_M son las candidatas para GPUs consumer; el tamaño exacto por cuantización no está detallado.
- Opciones de despliegue: llama.cpp (librería nativa del repo), con soporte de `--spec-type draft-mtp` para decodificación especulativa y `--ple` para tablas Engram conmutables.
- Latencia y throughput: no disponibles; se documentan tasas de aceptación MTP del 45,8%–53,6%, que reducen el número de pasos de decodificación.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| dealignai/Qwen4-35B-A3B-UNCENSORED-GGUF | 55,5B totales / ~3B activos | 1M | dealignai-community-v0.3 | GGUF en HF |
| Qwen/Qwen4-35B-A3B | 55,5B totales / ~3B activos | 1M | no disponible | pesos originales en HF |
| Abiray-i1 (Qwen4-35B-A3B) | 55,5B totales / ~3B activos | 1M | no disponible | GGUF Q4_K_M |
| OpenUncensored (Qwen4-35B-A3B) | 55,5B totales / ~3B activos | 1M | no disponible | GGUF Q4_K_M |

La comparativa se limita a variantes del mismo modelo base, dado que la información disponible no incluye modelos de otras familias. En la evaluación comunitaria Q4_K_M, dealignai lidera el ranking global (73,62) frente a Abiray-i1 (70,70) y OpenUncensored (68,43), con la mejor puntuación en detalle (79,37) y un equilibrio superior entre compliance y calidad de razonamiento.

## Limitaciones y advertencias

- Modelo abliterado: la eliminación de filtros de seguridad implica que puede generar contenido dañino, ilegal o éticamente problemático; no es apto para aplicaciones orientadas al público sin capas de moderación adicionales.
- Riesgo de alucinación: no se han publicado evaluaciones de factualidad; el contexto de 1M tokens no garantiza precisión en la recuperación de información.
- Licencia propietaria dealignai-community-v0.3: requiere atribución a DealignAI y enlace al repositorio al alojar, usar, cuantizar o derivar; es necesario revisar los términos completos para uso comercial.
- Idiomas limitados a siete (en, zh, ja, ko, de, fr, es); no se garantiza rendimiento en otras lenguas.
- El rendimiento de las cuantizaciones de baja precisión (IQ2_XXS) puede degradarse pese a la protección de tensores críticos en BF16.
- La información sobre el dataset de entrenamiento original, el proceso de alineación y los benchmarks estándar del modelo base no está disponible.
- El tamaño del repo (269,4 GB) y la ventana de 1M tokens (20 KiB/token de KV) implican requisitos de memoria considerables en producción.
- Las tablas Engram conmutables (`--ple`) y las cabezas MTP requieren flags específicos de llama.cpp; su disponibilidad depende de la versión del runtime.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dealignai/Qwen4-35B-A3B-UNCENSORED-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Checkpoint NVFP4: https://huggingface.co/dealignai/Qwen4-35B-A3B-UNCENSORED-NVFP4
- Licencia: https://huggingface.co/dealignai/Qwen4-35B-A3B-UNCENSORED-GGUF/blob/main/LICENSE
- Perfil de DealignAI en Hugging Face: https://huggingface.co/dealignai
- Perfil de DealignAI en X: https://x.com/dealignai
- Benchmark comunitario de @Yamada_Ryoooo: https://x.com/Yamada_Ryoooo/status/2129347957745209352
