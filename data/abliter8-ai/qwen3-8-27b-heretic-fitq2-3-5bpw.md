# abliter8-ai/Qwen3.8-27B-Heretic-FITQ2-3.5bpw

## Resumen

Qwen3.8-27B-Heretic-FITQ2-3.5bpw es un checkpoint cuantizado del modelo Qwen3.8 27B Hereatic de Umranz, publicado por abliter8-ai y distribuido en formato FITQ 2.0 (Fewest-Instruction Trellis Quantisation) a 3,5 bits por peso. Parte de un modelo base de 27.360 millones de parámetros con arquitectura híbrida Gated DeltaNet + atención, entrada de texto e imagen y una ventana de contexto de 262.144 tokens, al que se le aplicó una edición de rechazo ("Heretic") mediante ablación direccional antes de cuantizar.

El interés de esta ficha es doble: por un lado, documenta un modelo multimodal conversacional de 27B con contexto muy largo; por otro, muestra el estado del arte en cuantización por trellis, con una pérdida de fidelidad medida de forma objetiva (perplejidad 5,3442 frente a 5,3747 en BF16 de referencia; KLD media 0,0280 sobre 400 matrices). El repositorio ocupa 15,2 GB en disco y se carga con kernels CUDA de ExLlamaV3 nativos.

Se trata de un checkpoint "padre" del que derivan los paquetes de motor optimizados de la familia (BASALT, STRATA, DFlash2), pensado para servir sobre GPU de consumo con 16 GB, DGX Spark GB10, Apple Silicon y AMD Strix Halo mediante runtimes específicos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido Gated DeltaNet + atención (familia Qwen3.8), multimodal texto/imagen |
| Parametros totales | 27.360 millones (metadatos de pesos completos: 7.570.140.160, correspondientes a la representación cuantizada) |
| Parametros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | FITQ 2.0 a 3,5 bpw (códigos fitq_q4k6, fitq_q2k3p5, fitq_q3k4p5 sobre 400 matrices) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (formato FITQ: especificación CC BY 4.0, cuantizador Apache-2.0) |
| Formato de pesos | safetensors (shards canonical FITQ 2.0), librería exllamav3 |

## Arquitectura y entrenamiento

El modelo base es Qwen3.8 27B en su variante híbrida Gated DeltaNet + atención, con 27.360 millones de parámetros y entradas de texto e imagen. Sobre ese checkpoint, Umranz aplicó una edición de rechazo ("Heretic") basada en ablación direccional, que elimina la tendencia a rechazar peticiones; según las mediciones recogidas, el modelo resultante mantiene 0,0 % de respuestas dañinas y 0,0 % de sobre-rechazo en un protocolo de 40+40 casos.

La cuantización FITQ 2.0 (Fewest-Instruction Trellis Quantisation, de Morrowmake) almacena los pesos en grupos donde cada símbolo depende de sus vecinos, en lugar de redondear cada peso de forma independiente. Esta codificación por trellis conserva más precisión a bajos bits por peso (por debajo de 4 bpw) y se decodifica con pocas instrucciones, lo que permite kernels CUDA nativos rápidos. La asignación de 3,5 bpw se distribuye en 400 matrices con tres códigos principales (fitq_q4k6: 173, fitq_q2k3p5: 144, fitq_q3k4p5: 134). No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicó RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento en contexto muy largo (hasta 262.144 tokens).
- Procesamiento de imágenes como entrada (pipeline image-text-to-text), con conversación multimodal multi-turno.
- Generación de código: 7/10 en LCB según las mediciones del autor.
- Matemáticas: 10/10 en MATH.
- Conocimiento general: 10/10 en MMLU.
- Seguimiento de instrucciones: 9/10 en IFEval, sin bloqueos registrados.
- Conversación: promedio del 90,0 % (36/40) en el protocolo "Uniform 4K".
- Edición de rechazo aplicada: 0,0 % de respuestas dañinas y 0,0 % de sobre-rechazo en 40+40 muestras.
- Soporte de tool calling, function calling y agentes: no disponible en la información proporcionada (la model card remite a un archivo AGENTS.md para configuración de agentes).
- Capacidades multilingües: no disponible.

## Casos de uso

- Analítica de documentos extensos con imágenes: el modelo admite entrada de texto e imagen y 262.144 tokens de contexto, lo que permite ingerir informes, contratos o expedientes completos con sus figuras y hacer preguntas sobre ellos en una sola pasada, sin troceado agresivo.
- Asistentes de código en GPU de consumo: con 3,5 bpw y 15,2 GB de repo, cabe en tarjetas de 16 GB (RTX 5060 Ti/5070 Ti) y rinde 63,1 tok/s en código (s8) en configuración dual-16 GB, adecuado para autocompletado y refactorización local.
- Despliegue en estaciones de trabajo Apple Silicon: el runtime TensorFold v1.4.10 Metal permite ejecutar el checkpoint en macOS/iOS/iPadOS; el autor indica que la descompresión binaria está verificada offline, aunque la ejecución completa figura como "untested".
- Servidores pequeños en DGX Spark GB10: con kernels CUDA `opt2` afinados, se obtienen 29,6/40,2/44,0 tok/s según configuración, 74,4 en C8 y 933 pp/s de prefill, útil para entornos de un solo nodo con memoria unificada.
- Inferencia sobre AMD Strix Halo (128 GB UMA): el paquete `.faf`/`-STRATA` HIP alcanza 52,6/81,0 tok/s y 176,3 con B=16 en el 95 % de cobertura, lo que habilita asistentes locales de 27B en portátiles y mini-PCs con memoria unificada.
- Investigación sobre cuantización y edición de modelos: al ser el checkpoint padre del que derivan los paquetes de motor por velocidad (BASALT, DFlash2, STRATA), sirve para reproducir protocolos de medición (KLD, PPL, refusal) y consolidar cambios de cuantización.
- Evaluación de seguridad de modelos "sin rechazo": con 0,0 % de sobre-rechazo declarado, es un candidato para estudios de red-teaming, pero requiere una capa de política externa antes de exponerlo a usuarios finales.

## Benchmarks y rendimiento

| Metrica | Resultado | Referencia |
|---|---|---|
| Perplejidad (PPL) | 5,3442 | BF16 de referencia: 5,3747 |
| KLD media | 0,0280 | sobre 400 matrices |
| KLD mediana | 0,0128 | — |
| KLD p90 | 0,0646 | — |
| Uniform 4K (agregado) | 90,0 % (36/40) | 0 % refusals |
| LCB | 7/10 | — |
| MATH | 10/10 | — |
| MMLU | 10/10 | — |
| IFEval | 9/10 | 0 stalls |
| Refusal (n=40+40) | 0,0 % dañino / 0,0 % sobre-rechazo | — |
| Velocidad dual-16 GB | 39,45 tok/s (prosa, s4) · 63,13 tok/s (código, s8) | — |
| Velocidad Spark GB10 (s16) | 29,6/40,2/44,0 tok/s · C8 74,4 · 933 pp/s | — |
| Velocidad BASALT 2,5 bpw en Blackwell | 119,8 / 161,9 tok/s | variante optimizada distinta |

No se han publicado resultados de MMLU, HumanEval o GSM8K en formato estándar comparables con otros modelos en la información disponible; las cifras anteriores son las reportadas por el autor bajo su propio protocolo.

## Requisitos de hardware

- Descarga: 14,15 GiB en 5 archivos grandes (15,2 GB de repo con 23–29 archivos); no es un requisito de memoria, ya que hay que sumar caché de contexto y buffers del motor.
- VRAM de inferencia: no disponible como cifra directa; a 3,5 bpw los pesos ocupan aproximadamente 14 GiB, más KV cache (la ventana de 262.144 tokens exige cuantización o gestión agresiva de caché).
- GPU de consumo: probado en RTX 5060 Ti / 5070 Ti 16 GB (`sm_120`) con `exllamav3_ext` u `opt2`.
- GPU profesionales: la model card menciona RTX 3090 (`sm_86`, 18/18 paridad, 678,1 GB/s) y DGX Spark GB10 (`sm_121a`, 495,9 GB/s); el paquete BASALT está orientado a Blackwell (119,8/161,9 tok/s a 2,5 bpw).
- Apple Silicon: soporte vía TensorFold v1.4.10 Metal 4 NAX (ejecución no probada en el registro del autor).
- AMD Strix Halo 128 GB UMA: probado vía `.faf` / `-STRATA` HIP.
- Motores de despliegue: `exllamav3_ext`, runtimes nativos FITQ 2.0, TensorFold v1.4.10, HIP; no se confirma compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: 39,5/63,1 tok/s en dual-16 GB (prosa/código), 29,6–44,0 tok/s y 933 pp/s de prefill en Spark GB10, según configuración de split.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / cuantizacion | Rendimiento declarado | Licencia |
|---|---|---|---|---|---|
| Qwen3.8-27B-Heretic-FITQ2-3.5bpw (este) | 27,36 B | 262.144 | safetensors FITQ 2.0 a 3,5 bpw | PPL 5,3442 · KLD 0,0280 · 39,5/63,1 tok/s dual-16 GB | Apache-2.0 |
| Qwen3.8-27B-Heretic-FITQ2-3.5bpw-BASALT | 27,36 B | 262.144 | FITQ 2.0 a 2,5 bpw, pack optimizado | 119,8/161,9 tok/s en Blackwell | Apache-2.0 |
| Paquete `-STRATA` (HIP, AMD) | 27,36 B | 262.144 | `.faf` HIP | 52,6/81,0 tok/s · B=16 176,3 | Apache-2.0 |
| Qwen3.8-27B base / BF16 | 27,36 B | 262.144 | BF16 | PPL de referencia 5,3747 | no disponible |

Los tres primeros comparten base y cuantizador; las diferencias son el motor, el bit rate y la plataforma objetivo. No se dispone de comparativas frente a modelos de otros fabricantes en la información proporcionada.

## Limitaciones y advertencias

- Edición de rechazo ("Heretic") por ablación direccional: aunque el protocolo de 40+40 no detecta sobre-rechazo, eliminar la capa de rechazo reduce la barrera de seguridad del modelo; no debe exponerse a usuarios finales sin filtros externos.
- El autor advierte de que no hay mediciones registradas para esta revisión concreta ("Nothing is recorded in our registry for this repository"): las cifras provienen de una revisión anterior y deben tratarse como reportadas, no reproducidas.
- El modelo es entrenamiento/edición de terceros (Umranz) sobre un Qwen3.8 27B cuya model card original no forma parte de la información disponible; los idiomas soportados no se especifican.
- Riesgo de alucinación: no se han publicado tasas específicas; como cualquier LLM de 27B con contexto de 262.144 tokens, el riesgo crece con ventanas muy largas y entradas multimodales.
- Compatibilidad de motores restringida: el checkpoint está diseñado para `exllamav3_ext` y runtimes FITQ 2.0; los pesos no son GGUF ni safetensors estándar y no se menciona soporte para llama.cpp, Ollama, vLLM o TGI.
- Requiere kernels CUDA específicos (opt2) en Blackwell: los A100/H100 no aparecen en la matriz de compatibilidad publicada, por lo que su rendimiento no está verificado.
- La variante BASALT a 2,5 bpw puede degradar calidad frente a este 3,5 bpw aunque sea más rápida; para precisión máxima conviene el BF16 de referencia.
- La licencia Apache-2.0 aplica al checkpoint, pero la especificación del formato FITQ se publica bajo CC BY 4.0 y el cuantizador bajo Apache-2.0; conviene revisar atribución al empaquetar productos derivados.

## Enlaces

- Hugging Face: https://huggingface.co/abliter8-ai/Qwen3.8-27B-Heretic-FITQ2-3.5bpw
- Modelo base: https://huggingface.co/Umranz/Qwen3.8-27B-heretic
- Variante optimizada BASALT: https://huggingface.co/abliter8-ai/Qwen3.8-27B-Heretic-FITQ2-3.5bpw-BASALT
- Colección FITQ2 Qwen 3.8 & Inkling 2: https://huggingface.co/collections/abliter8-ai/fitq2-qwen-38-and-inkling-2-6b2e6164acf6dcaacef2426a
- Repositorio del cuantizador FITQ (Morrowmake): https://github.com/Morrowmake/fitq
