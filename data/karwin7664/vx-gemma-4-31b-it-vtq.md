# karwin7664/VX-Gemma-4-31B-it-VTQ

## Resumen

VX-Gemma-4-31B-it-VTQ es una conversión cuantizada en formato GGUF del modelo google/gemma-4-31B-it, publicada por el usuario karwin7664 y diseñada específicamente para el runtime VoltaXceed-Dense (`vxd`), un motor de inferencia orientado a GPUs CUDA. El modelo base es un transformer denso de 30.697.345.340 parámetros (~31B) con licencia Gemma, y esta conversión ofrece pesos nativos cuantizados en dos variantes de precisión (VTQ_T3P5 a ~3,65 bits por peso y VTQ_T4 a ~4,13 bits por peso) junto con un drafter de decodificación especulativa DFlash de 5 capas con bloque de 16 tokens.

La relevancia de esta ficha reside en que el repositorio demuestra un caso práctico de despliegue de un modelo de 31B en GPUs de gama alta pero no de datacenter, como una V100 de 16 GB, combinando cuantización agresiva con decodificación especulativa sin pérdida. El autor publica benchmarks verificados en hardware físico (V100) que muestran aceleraciones de hasta 7,7x en throughput respecto a la generación autorregresiva pura, con tasas de aceptación E[τ] entre 1,98 y 13,42 según el tipo de prompt.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base google/gemma-4-31B-it); runtime voltaxceed-dense |
| Parametros totales | 30.697.345.340 (~31B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada (el ejemplo de uso emplea --ctx 32768) |
| Tipos de cuantizacion | VTQ_T3P5 (~3,65 bpw), VTQ_T4 (~4,13 bpw, SQNR 22,3 dB); drafter DFlash VTQ_T4 (SQNR 22,31 dB) |
| Idiomas soportados | No disponibles en metadatos; la model card menciona generacion coherente en ingles y coreano (EN + KO) |
| Licencia | gemma |
| Formato de pesos | GGUF (cuantizado, nativo para vxd) |

## Arquitectura y entrenamiento

El modelo base es google/gemma-4-31B-it, un transformer denso de aproximadamente 31B parámetros. Esta conversión no reentrena el modelo: parte de los pesos oficiales del modelo base y los cuantiza a GGUF con el esquema propietario VTQ (VoltaXceed Tensor Quantization) del runtime VoltaXceed-Dense. Se ofrecen dos configuraciones: VTQ_T3P5, que aplica VTQ_T3P5 a las capas FFN y VTQ_T4 a atención y cabeza de salida (~3,65 bpw, 12,05 GiB), y VTQ_T4 uniforme (~4,13 bpw, 14,76 GiB, SQNR de 22,3 dB).

La innovación técnica principal es la integración de decodificación especulativa mediante un drafter DFlash de 5 capas con bloque de 16 tokens (`z-lab/gemma-4-31B-it-DFlash`, 756 MiB), empaquetado junto al modelo. El autor reporta verificación de extremo a extremo en GPU física con generación coherente en inglés y coreano y verificación especulativa sin pérdida, con sumas de comprobación en `SHA256SUMS.txt`. No se proporcionan datos sobre el número de tokens de entrenamiento, composición del dataset ni si el modelo base empleó RLHF o DPO.

## Capacidades

- Generación de texto en inglés y coreano (según la model card).
- Generación de código: los benchmarks incluyen prompts de código (`binary_search`), JSON libre y prosa estructurada.
- Decodificación especulativa sin pérdida con el drafter DFlash incluido, con tasas de aceptación E[τ] de hasta 13,42 en prompts estructurados.
- Razonamiento multi-turno y conversacional (modelo -it, instruction-tuned).
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- No se documentan capacidades de tool calling, function calling, visión, audio ni modo de razonamiento explícito en la información disponible.

## Casos de uso

- Despliegue de un modelo de 31B en una única V100 de 16 GB: la variante VTQ_T3P5 (12,05 GiB) permite cargar el modelo completo en VRAM junto con el drafter DFlash y una ventana KV de 32K, algo inviable con pesos en fp16 (~62 GB).
- Generación de código en producción con baja latencia: con DFlash y temperatura 0,0 el modelo alcanza 128,13 tok/s en prompts de código sobre V100, lo que lo hace adecuado para autocompletado o generación en pipelines de CI/CD donde la latencia importa.
- Salidas estructuradas (JSON) para integración con APIs: 122,13 tok/s en JSON libre con E[τ]=7,08, útil para extracción de datos o generación de respuestas de API en servicios backend.
- Atención al cliente multilingüe EN/KO: el autor verifica generación coherente en inglés y coreano, con 233,97 tok/s en prompts estructurados en coreano, adecuado para chatbots de soporte en esos idiomas.
- Servicio de inferencia local con `vxd serve`: el comando de inicio expone un servidor HTTP en el puerto 8080 con contexto de 32K, apto para entornos on-premise sin acceso a la nube.
- Investigación en cuantización y decodificación especulativa: el repositorio publica métricas de SQNR y E[τ] por tipo de prompt, útil como referencia reproducible para estudiar el impacto de la cuantización en la aceptación especulativa.
- Evaluación de modelos Gemma en hardware legacy (V100): permite a equipos con GPUs Volta probar un 31B instruction-tuned sin migrar a Ampere o Hopper.

## Benchmarks y rendimiento

Benchmarks verificados en V100 según la model card (mejor de 3 ejecuciones, suite `sparkDash` EN y `sparkDash-KO`):

| Configuracion | Suite | Temp | Throughput (tok/s) | E[τ] / Notas |
|---|---|---:|---:|---|
| V100 · VTQ_T3P5 (AR puro) | sparkDash EN Code | 0,0 | 30,52 | 1,00 (baseline) |
| V100 · VTQ_T3P5 + DFlash | sparkDash EN Structured (1→200) | 0,0 | 236,06 | E[τ]=13,42, sin perdida |
| V100 · VTQ_T3P5 + DFlash | sparkDash EN Code (binary_search) | 0,0 | 128,13 | E[τ]=7,50, sin perdida |
| V100 · VTQ_T3P5 + DFlash | sparkDash EN Prose (hash-map) | 0,0 | 52,82 | E[τ]=3,04, sin perdida |
| V100 · VTQ_T3P5 + DFlash | sparkDash EN Free JSON | 0,0 | 122,13 | E[τ]=7,08, sin perdida |
| V100 · VTQ_T3P5 + DFlash | sparkDash-KO Structured | 0,0 | 233,97 | E[τ]=13,42, sin perdida |
| V100 · VTQ_T3P5 + DFlash | sparkDash-KO Code | 0,0 | 142,71 | E[τ]=8,50, sin perdida |
| V100 · VTQ_T3P5 + DFlash | sparkDash-KO Prose | 0,0 | 33,98 | E[τ]=1,98, sin perdida |
| V100 · VTQ_T3P5 + DFlash | sparkDash EN Code | 0,7 | 91,27 | E[τ]=8,23, sin perdida |
| V100 · VTQ_T4 + DFlash | sparkDash EN Code | 0,0 | 131,12 | E[τ]=7,50, sin perdida |

No se han publicado resultados de benchmarks académicos (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: 12,05 GiB para VTQ_T3P5 y 14,76 GiB para VTQ_T4, más 756 MiB del drafter DFlash y la caché KV (el ejemplo usa 32K de contexto).
- GPU recomendadas según el autor: 1× V100 16 GB (VTQ_T3P5 + DFlash + 32K KV), 1× V100 32 GB o RTX 3090 24 GB (VTQ_T4 + DFlash).
- Cabe en GPU de consumo: sí, en RTX 3090 24 GB con VTQ_T4; en GPUs de 16 GB solo con VTQ_T3P5.
- Opciones de despliegue: runtime VoltaXceed-Dense (`vxd serve --model ... --drafter ... --ctx 32768 --port 8080`), con soporte CUDA. No se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: 30,52 tok/s en AR puro y hasta 236,06 tok/s con DFlash en V100, según los benchmarks del autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| VX-Gemma-4-31B-it-VTQ | ~31B (denso) | No disponible (ejemplo con 32K) | Hasta 236 tok/s en V100 con DFlash | gemma | GGUF, runtime vxd |
| google/gemma-4-31B-it (base) | ~31B (denso) | No disponible | No disponible en esta ficha | gemma | Pesos oficiales en HF |
| z-lab/gemma-4-31B-it-DFlash | Drafter de 5 capas | No aplica | E[τ] hasta 13,42 | No disponible | HF, incluido en este repo |

No se dispone de datos de benchmarks comparativos con otros modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Repositorio con muy baja adopción (7 descargas, 0 likes) y creado en diciembre de 2026; no hay evidencia de mantenimiento comunitario.
- Dependencia exclusiva del runtime VoltaXceed-Dense (`vxd`): los pesos GGUF no están garantizados como compatibles con llama.cpp, Ollama u otros motores GGUF estándar.
- La cuantización a ~3,65 bpw (VTQ_T3P5) introduce pérdida de precisión respecto al modelo base; el autor solo reporta SQNR para VTQ_T4 (22,3 dB), no para VTQ_T3P5.
- Los benchmarks publicados son del propio autor, en una única GPU (V100) y con una suite propia (`sparkDash`), sin comparación con evaluaciones estándar.
- Idiomas verificados limitados a inglés y coreano; el rendimiento en castellano no está documentado.
- Licencia Gemma: existen restricciones y obligaciones específicas para uso comercial que deben revisarse antes de desplegar en producción.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se documentan mitigaciones específicas.
- No se documentan capacidades de tool calling, visión ni modo de razonamiento, lo que limita su uso en flujos agénticos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/karwin7664/VX-Gemma-4-31B-it-VTQ
- Modelo base: https://huggingface.co/google/gemma-4-31B-it
- Drafter DFlash: https://huggingface.co/z-lab/gemma-4-31B-it-DFlash
- Runtime VoltaXceed-Dense: https://github.com/wjsghk7664/VoltaXceed-Dense
