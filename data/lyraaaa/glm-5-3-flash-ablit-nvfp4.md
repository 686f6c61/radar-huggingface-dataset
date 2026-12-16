# lyraaaa/glm-5.3-flash-ablit-nvfp4

## Resumen

`lyraaaa/glm-5.3-flash-ablit-nvfp4` es una cuantización mixta del modelo GLM-5.3-Flash de zai-org, con la dirección de rechazo eliminada (abliterated) y optimizada para GPUs NVIDIA Blackwell (formato NVFP4 de ModelOpt). El autor, lyraaaa, publica un checkpoint de aproximadamente 190 GB (177 GiB) en disco, pensado para servirse con vLLM y probado en configuraciones de 4x GB10 (clase DGX Spark).

El modelo base GLM-5.3-Flash es un transformer de tipo Mixture-of-Experts con atención MLA (Multi-head Latent Attention), capas KDA y una capa MTP (Multi-Token Prediction) para decodificación especulativa. Esta versión cuantizada mantiene la capa MTP en FP8 para conservar la decodificación especulativa, cuantiza los expertos enrutados en NVFP4 (W4A16, grupo 16) y deja las capas densas, expertos compartidos y proyecciones MLA en FP8 por bloques.

Su relevancia radica en que demuestra una receta de cuantización mixta funcional para modelos MoE grandes en hardware Blackwell, con métricas de degradación medidas frente al checkpoint FP8 original (perplejidad +1,2 % en documentos retenidos) y una guía detallada de optimización de inferencia en vLLM con paralelismo TP2 x PP2 sobre RoCE.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con MLA, capas KDA y capa MTP |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | 1M tokens (servido) |
| Tipos de cuantizacion | NVFP4 (W4A16, grupo 16) en expertos enrutados; FP8 por bloques (grupo 128) y FP8 por canal en resto; BF16 en embeddings, router y normas |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (formato ModelOpt MIXED_PRECISION, librería vllm) |

## Arquitectura y entrenamiento

La arquitectura base es un transformer Mixture-of-Experts con atención MLA (Multi-head Latent Attention), proyecciones KDA y una capa MTP (Multi-Token Prediction) en la capa 45 que se conserva cuantizada en FP8 para permitir decodificación especulativa. El modelo no ha sido entrenado desde cero: es una cuantización del checkpoint zai-org/GLM-5.3-Flash.

El proceso de cuantización emplea GPTQ por capas sobre los expertos enrutados (damping 0.1, Hessianas ponderadas por el cuadrado de la probabilidad del router, búsqueda de escalas por grupo). La calibración usa aproximadamente 550 documentos web y unas 450 rollouts de razonamiento del propio modelo (prompts sintéticos, matemáticas de competición, Codeforces, LeetCode hard), renderizadas con la plantilla de chat. Las proyecciones gate y up se atan a una única escala global por experto para alinearse con el kernel fusionado w1/w3. Además, se aplicó una eliminación de la dirección de rechazo (abliteration) sobre el modelo base antes de cuantizar.

## Capacidades

- Generación de texto y razonamiento multi-paso, con modo de razonamiento (etiquetas think) heredado del modelo base.
- Resolución de problemas matemáticos y de competición (AIME, HMMT) y programación competitiva (Codeforces, LeetCode hard), según los datos de calibración y evaluación.
- Generación de código y soluciones técnicas.
- Decodificación especulativa mediante la capa MTP conservada en FP8 (hasta 2 tokens borrador, con rendimiento dependiente de la temperatura).
- Contexto largo de hasta 1M tokens servido en vLLM.
- Comportamiento sin rechazo: sigue instrucciones que el modelo original rechazaría.
- Soporte de tool calling y agentes: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Servicio de inferencia de contexto largo: con 1M tokens de ventana servida en vLLM, el modelo permite procesar documentos extensos, repositorios completos o historiales de conversación largos en una sola pasada, algo viable gracias a la cuantización NVFP4/FP8 que reduce la huella de memoria.
- Razonamiento matemático y de competición en producción: los datos de calibración y evaluación (AIME, HMMT, Codeforces) indican que el modelo mantiene capacidad de razonamiento tras la cuantización, adecuado para pipelines de resolución de problemas con verificación automática.
- Generación de código asistida: el modelo produce soluciones de programación (LeetCode hard, Codeforces) y puede integrarse en flujos de revisión o generación de parches, aunque el soporte de tool calling no está documentado.
- Despliegue en clústeres pequeños de GPUs Blackwell: la receta TP2 x PP2 sobre 4x GB10 con RoCE permite servir el modelo en infraestructura de clase DGX Spark con ~22 tok/s en un solo stream, útil para equipos con hardware limitado.
- Investigación sobre cuantización de MoE: el checkpoint y su metodología (GPTQ por capas, escalas atadas w1/w3, MTP en FP8) sirven como referencia reproducible para cuantizar otros modelos MoE grandes en NVFP4.
- Evaluación de modelos sin restricciones de rechazo: para investigación de seguridad y análisis de comportamiento, el modelo permite estudiar respuestas que el modelo original bloquearía, bajo responsabilidad del usuario.
- Servicio interactivo con decodificación especulativa: con un token borrador MTP y temperatura 0,7 se obtienen 21-24 tok/s por stream, adecuado para asistentes conversacionales en hardware Blackwell.

## Benchmarks y rendimiento

Evaluación de calidad frente al checkpoint FP8 original (profesor forzado sobre 70 documentos retenidos, 59k tokens, y 8 rollouts de razonamiento retenidos, 16k tokens):

| Metrica | FP8 vs FP8 (ruido) | FP8 vs este NVFP4 |
|---|---|---|
| Perplejidad, documentos retenidos | 5,567 / 5,532 | 5,567 / 5,637 (+1,2 %) |
| Acuerdo top-1, documentos retenidos | 0,983 | 0,927 |
| KL aproximada (top-k), documentos retenidos | 0,014 | 0,044 |
| Perplejidad, rollouts de razonamiento | No disponible | 4,573 / 4,617 (+1,0 %) |
| Acuerdo top-1, rollouts | No disponible | 0,893 |

Rendimiento medido en 4x GB10 con TP2 x PP2 sobre anillo RoCE de 200G, MTP con 1 token borrador, prefill eager y CUDA graphs `FULL_DECODE_ONLY`:

| Metrica | Valor |
|---|---|
| Decodificación, un stream | ~22 tok/s |
| Prefill (prompt de 14k tokens) | ~1.350 tok/s |
| Agregado, 4 concurrentes | ~40 tok/s |
| Agregado, 8 concurrentes | ~45-48 tok/s |
| Contexto servido | 1M tokens |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: el checkpoint ocupa ~190 GB (177 GiB) en disco; la memoria de inferencia debe cubrir pesos más caché KV, por lo que se requiere un entorno multi-GPU. No se dispone de cifra exacta de VRAM en la información proporcionada.
- GPU recomendadas: NVIDIA Blackwell (probado en 4x GB10, clase DGX Spark). El formato NVFP4 requiere soporte hardware de FP4 en Blackwell.
- Cabe en consumer GPU: no disponible; el tamaño del checkpoint descarta GPUs de consumo individuales.
- Opciones de despliegue: vLLM (librería declarada, probado con vLLM 0.32 personalizado). Otras opciones (llama.cpp, Ollama, TGI) no están documentadas para este formato.
- Latencia y throughput: ~22 tok/s en un stream, ~40 tok/s a 4 concurrentes, ~45-48 tok/s a 8 concurrentes; prefill ~1.350 tok/s con prompt de 14k tokens; latencia de seguimiento con caché de prefijo reducida de 15,7 s a 6,2 s con `--max-num-batched-tokens 8704`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| lyraaaa/glm-5.3-flash-ablit-nvfp4 | No disponible | 1M | Perplejidad +1,2 % vs FP8; ~22 tok/s en 4x GB10 | MIT | Hugging Face |
| zai-org/GLM-5.3-Flash (FP8) | No disponible | No disponible | Referencia de calidad | No disponible | Hugging Face |
| Otros modelos comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

La única alternativa documentada en la información disponible es el checkpoint FP8 original de zai-org, del que este modelo deriva y frente al cual se mide la degradación.

## Limitaciones y advertencias

- El modelo ha eliminado la dirección de rechazo (abliterated): seguirá instrucciones que el modelo original rechazaría. El usuario es responsable del uso.
- Riesgo de alucinación no cuantificado en la información disponible; la cuantización introduce degradación medible (acuerdo top-1 de 0,927 frente a 0,983 del FP8).
- Idiomas soportados no disponibles; no se documenta cobertura multilingüe.
- La licencia MIT permite uso comercial, pero el modelo base y la eliminación de rechazo pueden implicar consideraciones legales y éticas adicionales no cubiertas por la licencia.
- El formato NVFP4 requiere hardware Blackwell; no es portable a GPUs Ampere o Hopper sin reconversión.
- Las optimizaciones de rendimiento descritas (vLLM 0.32 personalizado, transporte NCCL a medida, orden de rangos Ray, tamaño de bloque de caché KDA de 4.352 tokens) son específicas del entorno del autor y no se ha verificado su necesidad en builds estándar actuales.
- Con 2 tokens borrador MTP a temperatura 0,7, la aceptación del segundo token cae al 35 % y el throughput baja a 15,6 tok/s; se recomienda 1 token borrador en uso interactivo.
- El recuento de parámetros no está verificado; no se debe inferir tamaño de pesos ni VRAM a partir de él.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta; no hay validación comunitaria independiente.

## Enlaces

- Hugging Face: https://huggingface.co/lyraaaa/glm-5.3-flash-ablit-nvfp4
- Modelo base: https://huggingface.co/zai-org/GLM-5.3-Flash
