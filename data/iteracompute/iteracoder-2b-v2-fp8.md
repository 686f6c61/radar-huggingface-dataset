# IteraCompute/IteraCoder-2B-v2-FP8

## Resumen

IteraCoder-2B-v2-FP8 es la versión cuantizada en FP8 de IteraCoder-2B-v2, un modelo de 2.274 millones de parámetros desarrollado por IteraCompute a partir de Qwen/Qwen3.5-2B. Está orientado a generación de código, uso de herramientas (tool calling) y flujos de agentes, y mantiene capacidades de visión al heredar el pipeline image-text-to-text del modelo base. La cuantización emplea el esquema FineGrainedFP8 con bloques de 128×128 en formato E4M3 y activaciones dinámicas, reduciendo el peso de 4,236 GiB en BF16 a 2,959 GiB (un 30,15 % menos).

La relevancia de esta release radica en que permite desplegar un modelo multimodal con soporte de agentes y tool calling en una única GPU de 4-6 GB, con compatibilidad directa con vLLM y SGLang. El proceso de cuantización protege en BF16 nativo los módulos críticos (embeddings, lm_head, los 297 tensores visuales, los 15 tensores MTP y las puertas de estado de DeltaNet), lo que busca preservar la fidelidad funcional del modelo original.

El modelo se publica con licencia Apache 2.0, soporta inglés y chino, y está pensado tanto para servir APIs de alta concurrencia en local como para uso en entornos cloud con Tensor Cores FP8.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer híbrido con DeltaNet y MTP (multi-token prediction), derivado de Qwen3.5-2B |
| Parámetros totales | 2.274.069.824 (2.27 B) |
| Parámetros activos | No disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens (configurado en el ejemplo de vLLM; no se especifica el máximo nativo) |
| Tipos de cuantización | FineGrainedFP8 E4M3, weight_block_size [128,128], activation_scheme dynamic; módulos protegidos en BF16 |
| Idiomas soportados | Inglés (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (FP8), 1 shard; también disponible en BF16 y GGUF (Q4_K_M, Q6_K, Q8_0) en repos separados |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-2B y ha sido afinado por IteraCompute mediante las técnicas indicadas en las etiquetas: rslora, ORPO (preferencia directa sin modelo de recompensa) y RLVR (refuerzo con recompensas verificables), orientadas a mejorar el rendimiento en tareas de código y agentes. La arquitectura combina capas de atención estándar con capas DeltaNet (un mecanismo de estado lineal recurrente) y un cabezal de predicción multi-token (MTP), lo que explica la presencia de puertas de estado específicas (in_proj_a, in_proj_b, conv1d, A_log, dt_bias) que se mantienen en BF16 durante la cuantización.

La cuantización FP8 afecta a 150 matrices densas de atención, DeltaNet y proyecciones MLP del modelo de lenguaje. Los 297 tensores del módulo visual, los 15 tensores MTP, los embeddings, el lm_head y las normalizaciones permanecen en BF16 nativo. La reconstrucción de pesos medida alcanza un SQNR medio de 31,55 dB (mínimo 31,53 dB), equivalente a un RMSE de pesos del 2,645 %. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni el detalle de las fases de RLHF/DPO.

## Capacidades

- Generación de texto y razonamiento en inglés y chino.
- Generación de código y asistencia de programación, con un Pass@1 del 47,2 % según la model card (no se especifica el benchmark exacto).
- Soporte de tool calling y function calling, con parser `qwen3_coder` para vLLM y parser de razonamiento `qwen3`.
- Capacidades de agente y razonamiento multi-paso, reforzadas mediante RLVR.
- Capacidades de visión: procesamiento image-text-to-text con 297 tensores visuales en BF16 nativo.
- Predicción multi-token (MTP) para decodificación especulativa.
- Modo de razonamiento configurable a través del parser de reasoning de vLLM.

## Casos de uso

- Asistente de código local en portátil: con la variante GGUF Q4_K_M (1,23 GiB) o la FP8 en una GPU de 4-6 GB, puede ejecutarse en un portátil de 8 GB de RAM para autocompletado y refactorización de código sin conexión.
- Agente de programación en pipelines de CI/CD: el soporte de tool calling y el parser `qwen3_coder` permiten integrarlo en flujos que invocan herramientas (linters, ejecutores de tests, APIs de repositorios) con razonamiento multi-paso.
- Servicio de API de alta concurrencia en edge: el formato FP8 con Tensor Cores nativos y un peso de 2,96 GiB permite servir múltiples peticiones simultáneas en una única GPU de 6 GB con vLLM o SGLang.
- Atención al cliente bilingüe (inglés/chino): el modelo cubre ambos idiomas y puede gestionar conversaciones multi-turno con hasta 32.768 tokens de contexto.
- Análisis de imágenes con descripción textual: al heredar el pipeline image-text-to-text, puede extraer texto de capturas de pantalla, diagramas o documentación técnica y responder preguntas sobre ellos.
- Generación de documentación técnica a partir de código: combinando visión (capturas de interfaces) y generación de texto, puede producir guías o explicaciones de fragmentos de código.
- Prototipado de agentes multimodales en investigación: el tamaño reducido y la licencia Apache 2.0 facilitan experimentos con RLVR y ORPO sobre el modelo sin costes de licencia.

## Benchmarks y rendimiento

La model card indica un 47,2 % de Pass@1 con una mejora de +8,3 puntos porcentuales respecto al "parent flagship", pero no especifica el benchmark empleado ni la identidad de ese modelo de referencia. No se han publicado en la información disponible resultados detallados de MMLU, HumanEval, GSM8K u otros benchmarks estándar.

| Métrica | Valor |
|---|---|
| Pass@1 (benchmark no especificado) | 47,2 % (+8,3 pp vs. parent flagship) |
| SQNR medio de reconstrucción de pesos | 31,55 dB |
| SQNR mínimo | 31,53 dB |
| RMSE de pesos equivalente | 2,645 % |
| Compresión vs. BF16 | -30,15 % (2,959 GiB vs. 4,236 GiB) |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 3,5-4,5 GB en FP8 (peso de 2,96 GiB más KV cache y overhead); en BF16, unos 5-6 GB; en GGUF Q4_K_M, alrededor de 1,5-2 GB.
- GPU recomendadas: una única GPU de 4-6 GB (por ejemplo, RTX 4060, T4) para FP8; GPU de 8 GB (RTX 4060, T4) para BF16; cualquier GPU con Tensor Cores FP8 (H100, L40S, RTX 4090) para máximo throughput.
- Cabe en GPU de consumo: sí, en RTX 4060 de 8 GB (FP8 y BF16) y en portátiles de 8 GB con la variante GGUF Q4_K_M (1,23 GiB).
- Opciones de despliegue: vLLM y SGLang (soporte nativo FP8), Transformers para BF16, llama.cpp/Ollama/LM Studio para GGUF.
- Latencia y throughput: no se han publicado cifras concretas; la model card menciona que la variante GGUF Q4_K_M es 2,35 veces más rápida, sin especificar la referencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| IteraCoder-2B-v2-FP8 | 2,27 B | 32.768 (configurado) | Apache 2.0 | FP8, BF16, GGUF | Multimodal, tool calling, DeltaNet + MTP |
| Qwen/Qwen3.5-2B (base) | 2 B (aprox.) | No disponible | No disponible | BF16 | Modelo base del que deriva |
| IteraCoder-2B-v2 (BF16) | 2,27 B | 32.768 (configurado) | Apache 2.0 | BF16 | Versión de referencia sin cuantizar (4,24 GiB) |
| IteraCoder-2B-v2-GGUF | 2,27 B | 32.768 (configurado) | Apache 2.0 | GGUF Q4_K_M/Q6_K/Q8_0 | 1,23-1,93 GiB, para llama.cpp/Ollama |

No se dispone de datos de benchmarks comparativos con modelos de otros autores de tamaño similar (por ejemplo, variantes de 2-3 B de otras familias) en la información proporcionada.

## Limitaciones y advertencias

- Solo soporta inglés y chino; no hay evidencia de rendimiento en castellano ni en otros idiomas.
- La cuantización FP8 introduce una pérdida de fidelidad de pesos del 2,645 % (RMSE) y un SQNR de 31,55 dB; aunque los módulos críticos están protegidos en BF16, puede haber degradación en tareas sensibles a precisión numérica.
- El Pass@1 del 47,2 % se reporta sin especificar el benchmark, lo que impide verificar su comparabilidad con otros modelos.
- No se documentan sesgos conocidos ni tasas de alucinación; al ser un modelo de 2 B, es esperable una capacidad limitada en razonamiento complejo frente a modelos de mayor tamaño.
- La longitud de contexto máxima nativa no está confirmada; el valor de 32.768 aparece solo en el ejemplo de configuración de vLLM.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3.5-2B tiene su propia licencia que conviene verificar antes de producción.
- El repositorio tiene solo 4 descargas y 0 likes en el momento de la consulta, por lo que la validación comunitaria es mínima.
- El pipeline declarado es image-text-to-text, pero no se detallan benchmarks de visión ni resolución de imagen soportada.

## Enlaces

- Hugging Face: https://huggingface.co/IteraCompute/IteraCoder-2B-v2-FP8
- Modelo base BF16: https://huggingface.co/IteraCompute/IteraCoder-2B-v2
- Variante GGUF: https://huggingface.co/IteraCompute/IteraCoder-2B-v2-GGUF
- Modelo Qwen3.5-2B: https://huggingface.co/Qwen/Qwen3.5-2B
- Colección IteraCoder: https://huggingface.co/collections/IteraCompute/iteracoder-adaptive-family-08b-2b-4b-9b-27b-6b18fca94c0b2c3f98c28deb
- Plataforma IteraCompute: https://iteracompute.com/
- Catálogo de modelos: https://iteracompute.com/models/
- Documentación de API: https://iteracompute.com/docs.html
- IteraBot Desktop: https://iteracompute.com/harness/
