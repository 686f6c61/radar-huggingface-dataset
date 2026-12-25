# datakurre/gemma-4-E4B-it-rk3588-2.0.0

## Resumen

`datakurre/gemma-4-E4B-it-rk3588-2.0.0` es una conversión del modelo multimodal `google/gemma-4-E4B` (variante instruction-tuned) realizada por el usuario datakurre para ejecutarse sobre la NPU del SoC Rockchip RK3588. La conversión aplica cuantización w8a8 (pesos y activaciones en 8 bits) y utiliza la versión 2.0.0 del runtime RKLLM, de modo que el modelo pueda desplegarse en placas SBC con RK3588 (por ejemplo, Orange Pi 5, Radxa Rock 5 o FriendlyElec NanoPi) sin depender de GPU externa.

El modelo base pertenece a la familia Gemma 4 de Google DeepMind, publicada bajo licencia Apache 2.0, con 4,5B de parámetros efectivos (8B contando embeddings), arquitectura densa de 42 capas, ventana de contexto de 128K tokens y soporte multimodal de texto, imagen y audio. La variante E4B destaca por su eficiencia en dispositivo (Per-Layer Embeddings) y por sus capacidades de razonamiento con modos de pensamiento configurables, además de soporte nativo de tool calling y de rol `system`.

La relevancia de esta ficha radica en que documenta una ruta de despliegue de un modelo de última generación en hardware embebido con NPU dedicada, un escenario cada vez más común en robótica, edge computing y aplicaciones de privacidad local donde no se puede depender de la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso con atención híbrida (sliding window local + atención global), Per-Layer Embeddings (PLE) y Proportional RoPE (p-RoPE); encoders dedicados de visión (~150M) y audio (~300M) |
| Parametros totales | 4,5B efectivos; 8B incluyendo embeddings (modelo base) |
| Parametros activos | No aplica (arquitectura densa) |
| Longitud de contexto | 128K tokens (modelo base) |
| Tipos de cuantizacion | w8a8 (pesos y activaciones en 8 bits) para RKLLM 2.0.0 |
| Idiomas soportados | Más de 140 idiomas (modelo base); no se detalla la cobertura tras la conversión |
| Licencia | Apache 2.0 (con enlace a la licencia de Gemma 4 de Google) |
| Formato de pesos | Repositorio de 11,7 GB en formato transformers; pesos convertidos para RKLLM 2.0.0 (formato RKNN/RKLLM) |

## Arquitectura y entrenamiento

El modelo base Gemma 4 E4B emplea una arquitectura transformer decoder-only densa con 42 capas y una ventana de atención híbrida: intercala capas de atención local con ventana deslizante de 512 tokens y capas de atención global, garantizando que la última capa sea siempre global. Las capas globales usan claves y valores unificados y Proportional RoPE (p-RoPE) para reducir el consumo de memoria en contextos largos. Los Per-Layer Embeddings (PLE) añaden a cada capa del decoder una pequeña tabla de embeddings por token, lo que explica la diferencia entre parámetros efectivos (4,5B) y totales con embeddings (8B). El vocabulario tiene 262K tokens.

El modelo base incorpora encoders dedicados de visión (~150M de parámetros) y audio (~300M) que procesan las modalidades antes de pasarlas al LLM. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en la información proporcionada. La conversión a RK3588 aplica cuantización w8a8 y, según la model card, el modelo ha sido optimizado con un LoRA cuyo detalle no se especifica. La conversión se realizó con la herramienta `ez-er-rkllm-toolkit` y es compatible con RKLLM 2.0.0.

## Capacidades

- Generación de texto y razonamiento con modos de pensamiento configurables (etiquetas think).
- Procesamiento multimodal de entrada: texto, imagen (con soporte de relación de aspecto y resolución variable) y audio (nativo en E2B, E4B y 12B).
- Generación de código y matemáticas, con mejoras notables en benchmarks de programación según la model card del base.
- Soporte nativo de function calling / tool calling.
- Capacidades agénticas y razonamiento multi-paso para agentes autónomos.
- Soporte multilingüe en más de 140 idiomas.
- Soporte nativo del rol `system` para conversaciones estructuradas.
- Salida únicamente de texto (entrada any-to-any, salida text).

## Casos de uso

- **Asistente local en placa RK3588 para robótica**: el modelo puede ejecutarse en la NPU del SoC para interpretar instrucciones de voz (audio) e imágenes de cámara (visión) y generar comandos de control, manteniendo los datos en el dispositivo sin conexión a la nube.
- **Atención al cliente en el edge**: con 128K tokens de contexto, el modelo puede gestionar conversaciones multi-turno con historial extenso en dispositivos de bajo consumo, útil en kioscos o terminales de punto de venta.
- **Procesamiento de documentos con imagen y texto**: la entrada multimodal permite extraer información de capturas, formularios o fotografías y generar resúmenes estructurados localmente, adecuado para entornos con requisitos de privacidad.
- **Agentes autónomos con tool calling**: el soporte nativo de function calling y razonamiento multi-paso permite integrar el modelo en flujos agénticos que invocan APIs locales o controlan actuadores en un dispositivo embebido.
- **Generación de código asistida en el borde**: para desarrolladores que trabajan en entornos aislados o sin acceso a la nube, el modelo puede ofrecer autocompletado y explicación de código ejecutándose en la NPU.
- **Transcripción y comprensión de audio en tiempo real**: gracias al encoder de audio nativo (~300M), el modelo puede recibir audio y generar respuestas textuales en aplicaciones de accesibilidad o domótica por voz.
- **Clasificación y enrutado de consultas multilingües**: con más de 140 idiomas, puede actuar como primer nivel de un pipeline que detecta el idioma y enruta la petición al servicio adecuado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- **VRAM/RAM estimada**: el repositorio ocupa 11,7 GB en formato transformers; tras la conversión w8a8 para RKLLM, el consumo de memoria se reduce aproximadamente a un byte por parámetro más overhead, aunque no se proporciona una cifra exacta en la información disponible.
- **GPU recomendadas**: no aplica; el modelo está diseñado para la NPU del SoC Rockchip RK3588. Para el modelo base sin conversión se requeriría una GPU con al menos 16 GB de VRAM en precisión completa, o menos con cuantización.
- **Compatibilidad con GPU de consumo**: el modelo convertido no está pensado para GPU; el modelo base E4B (8B totales) podría caber en GPUs de consumo como RTX 4090 (24 GB) en cuantización de 8 bits o inferior.
- **Opciones de despliegue**: RKLLM 2.0.0 sobre NPU RK3588; herramientas asociadas como `rknn-llm` (airockchip) y `ezrknn-llm` (Pelochus). Para el modelo base, transformers, vLLM o llama.cpp (no confirmado en la información disponible).
- **Latencia y throughput**: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Modalidades | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gemma-4-E4B-it-rk3588-2.0.0 | 4,5B efectivos (8B con embeddings) | 128K | Texto, imagen, audio | Apache 2.0 | Hugging Face (conversión comunitaria) |
| google/gemma-4-E4B (base) | 4,5B efectivos (8B con embeddings) | 128K | Texto, imagen, audio | Apache 2.0 | Hugging Face (oficial) |
| gemma-4-E2B | 2,3B efectivos (5,1B con embeddings) | 128K | Texto, imagen, audio | Apache 2.0 | Hugging Face (oficial) |
| gemma-4-12B Unified | 11,95B | 256K | Texto, imagen, audio | Apache 2.0 | Hugging Face (oficial) |

La comparativa se limita a variantes de la misma familia Gemma 4, ya que no se dispone de datos de benchmarks ni de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- **Riesgo de alucinación**: como todo modelo generativo, puede producir información incorrecta o inventada, especialmente en tareas de razonamiento complejo o con contexto ambiguo.
- **Sesgos**: no se documentan sesgos específicos en la información disponible; el modelo base hereda los sesgos de sus datos de entrenamiento, no detallados.
- **Cobertura tras la conversión**: la cuantización w8a8 y el LoRA aplicado pueden degradar ligeramente la calidad respecto al modelo base; no se proporcionan métricas de evaluación post-conversión.
- **Idiomas**: aunque el base soporta más de 140 idiomas, no se especifica si la conversión mantiene el mismo rendimiento multilingüe.
- **Licencia**: Apache 2.0, pero con enlace a la licencia específica de Gemma 4 de Google; conviene revisar los términos de uso comercial de Gemma 4 antes de desplegar en producción.
- **Dependencia de hardware**: el modelo convertido solo es ejecutable en NPU RK3588 con RKLLM 2.0.0; no es portable a otras plataformas sin reconversión.
- **Salida solo texto**: aunque la entrada es any-to-any, la salida es únicamente texto, lo que limita aplicaciones que requieran generación de imagen o audio.
- **Documentación escasa**: la model card de la conversión no detalla el LoRA aplicado, el proceso de cuantización ni métricas de rendimiento, lo que dificulta evaluar su calidad en producción.

## Enlaces

- Hugging Face: https://huggingface.co/datakurre/gemma-4-E4B-it-rk3588-2.0.0
- Modelo base: https://huggingface.co/google/gemma-4-E4B
- Colección Gemma 4: https://huggingface.co/collections/google/gemma-4
- GitHub Gemma: https://github.com/google-gemma
- Blog de lanzamiento: https://blog.google/innovation-and-ai/technology/developers-tools/gemma-4/
- Documentación: https://ai.google.dev/gemma/docs/core
- Technical Report: https://arxiv.org/abs/2607.02770
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- RKLLM GitHub: https://github.com/airockchip/rknn-llm
- Reddit RockchipNPU: https://reddit.com/r/RockchipNPU
- EZRKNN-LLM: https://github.com/Pelochus/ezrknn-llm/
- Toolkit de conversión: https://github.com/c0zaut/ez-er-rkllm-toolkit
