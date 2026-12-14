# esatapedico/Qwen3.8-27B-Cold-Fusion-GAIN-V1.1-NVFP4-GGUF

## Resumen

Qwen3.8-27B-Cold-Fusion-GAIN-V1.1-NVFP4-GGUF es una familia de seis archivos GGUF derivada del modelo Qwen3.8-27B-Cold-Fusion-GAIN-V1.1 de DavidAU, un ajuste fino "Cold Fusion" (GAIN + Unsloth) sobre Qwen3.8-27B. El modelo original es un transformer denso híbrido de 27 000 millones de parámetros que combina capas de Gated DeltaNet (atención lineal) con Gated Attention cada cuatro capas, una ventana de contexto nativa de 262 000 tokens, una torre de visión integrada y una cabeza de decodificación especulativa MTP (multi-token prediction) embebida. El autor de esta conversión, esatapedico, parte de la cuantización NVFP4 publicada por windowsxp811203 y genera una escalera de precisión para las cabezas (lm_head, token_embd y MTP) manteniendo un backbone NVFP4 nativo byte-idéntico en todas las variantes.

La relevancia de esta ficha reside en su orientación a hardware Blackwell (sm_120): el backbone usa NVFP4 real (grupo de 16, escalas fp8-e4m3) en las 448 matrices del bloque del lenguaje, lo que permite ejecutar un modelo de 27B con ventana de 262K en GPUs de consumo de 16 GB como la RTX 5070 Ti o la RTX 5060 Ti. La decodificación especulativa MTP viene incluida en cada archivo, de modo que no se necesita un modelo drafter separado. El repo ocupa 201,9 GB en total y acumula casi 6 000 descargas.

La licencia es Apache 2.0 y el pipeline es text-generation, con soporte declarado de inglés y multilingüe. Esta ficha describe exclusivamente la conversión GGUF y sus seis variantes; el modelo base y el ajuste fino pertenecen a sus autores originales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso híbrido: Gated DeltaNet (atención lineal) + Gated Attention cada cuarta capa; torre de visión; cabeza MTP de decodificación especulativa |
| Parametros totales | 27 320 698 304 (27,3B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 262 144 tokens (262K nativos) |
| Tipos de cuantizacion | Backbone NVFP4 nativo (grupo 16, escalas fp8-e4m3); cabezas en Q2_K, Q3_K, Q5_0, IQ4_XS, Q6_K, Q8_0 y BF16 según la variante |
| Idiomas soportados | Inglés y multilingüe |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (seis archivos); proyector de visión separado en BF16 (mmproj-BF16.gguf) |

Variantes publicadas:

| Archivo | Tamano | lm_head | token_embd | Cabeza MTP | Backbone |
|---|---|---|---|---|---|
| VERY-LOW | 14,86 GB | Q3_K | Q2_K | Q2_K | NVFP4 |
| LOW | 15,53 GB | Q5_0 | IQ4_XS | IQ4_XS | NVFP4 |
| MEDIUM | 16,38 GB | Q8_0 | Q6_K | IQ4_XS | NVFP4 |
| MID-HIGH | 16,91 GB | Q8_0 | Q8_0 | Q8_0 | NVFP4 |
| HIGH | 17,57 GB | BF16 | Q6_K | IQ4_XS | NVFP4 |
| VERY-HIGH | 19,69 GB | BF16 | BF16 | BF16 | NVFP4 |

## Arquitectura y entrenamiento

El modelo base Qwen3.8-27B emplea una arquitectura híbrida en la que las capas de Gated DeltaNet (atención lineal con estado recurrente) se alternan con capas de Gated Attention completa cada cuatro capas. Esta combinación reduce el coste computacional y de memoria del contexto largo frente a un transformer de atención completa puro, manteniendo la ventana nativa de 262 144 tokens. El modelo incorpora además una cabeza MTP (multi-token prediction) que actúa como drafter interno para decodificación especulativa, y una torre de visión cuya proyección multimodal se distribuye por separado en formato BF16.

El ajuste fino "Cold Fusion" de DavidAU aplica la metodología GAIN junto con Unsloth sobre el modelo base; la model card de esta conversión no detalla el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO, por lo que esos datos deben considerarse no disponibles en esta ficha. La aportación técnica de esatapedico es puramente numérica: convierte el checkpoint NVFP4A16 (compressed-tensors) a GGUF con `convert_hf_to_gguf.py --outtype auto`, normaliza el backbone del lenguaje a un bloque uniforme de 448 tensores NVFP4 y construye cada variante con `llama-quantize --tensor-type-file`. Los 256 tensores originalmente en NVFP4 se conservan byte-idénticos (verificado con SHA-256 por tensor) y el camino DeltaNet se retipa de BF16 a NVFP4 una sola vez y se congela en todas las variantes. La reemisión del 11 de diciembre de 2026 añadió 192 compañeros `.scale` a cada archivo (de 1 122 a 1 314 tensores), manteniendo los pesos idénticos y garantizando la carga en builds posteriores a #28898 de llama.cpp.

## Capacidades

- Generación de texto conversacional multi-turno con contexto de hasta 262K tokens.
- Razonamiento y matemáticas, heredados del modelo base Qwen3.8-27B (los benchmarks concretos no se detallan en la información disponible).
- Generación y edición de código, con soporte de tool calling y function calling según las capacidades del modelo base.
- Capacidades de agente y razonamiento multi-paso, apoyadas por la ventana de contexto extendida.
- Visión: la torre de visión original se conserva intacta (334 tensores byte-idénticos al proyector del modelo base) y se activa emparejando cualquier variante con `mmproj-BF16.gguf` mediante `--mmproj`.
- Decodificación especulativa MTP integrada en todos los archivos, sin necesidad de un drafter externo (`--spec-type draft-mtp`).
- Soporte multilingüe declarado, con inglés como idioma principal.

## Casos de uso

- Asistente conversacional de contexto largo: con 262K tokens de ventana, el modelo puede mantener conversaciones multi-turno sobre documentación extensa, contratos o hilos de soporte sin truncar el historial.
- Análisis de documentos con visión: emparejando una variante con el proyector BF16, se pueden procesar capturas, diagramas o páginas escaneadas junto a texto en un mismo prompt.
- Generación de código en pipelines de CI/CD: el soporte de tool calling permite integrar el modelo como agente que consulta APIs, ejecuta tests y propone parches dentro de un flujo automatizado.
- Atención al cliente automatizada: las variantes LOW o MEDIUM caben en GPUs de 16 GB y ofrecen latencia de decodificación de unos 31 tok/s, adecuada para respuestas interactivas con contexto de conversación amplio.
- Agentes de investigación multi-paso: la cabeza MTP acelera la decodificación en tareas de razonamiento encadenado, donde el modelo alterna tool calls con generación de texto.
- Procesamiento de corpus técnicos en local: la variante VERY-LOW (14,86 GB) permite desplegar un modelo de 27B en una única GPU de consumo para resumen, extracción y clasificación sobre lotes de documentos.
- Prototipado de asistentes multimodales en hardware Blackwell: el formato NVFP4 nativo aprovecha las unidades de cuantización de las RTX serie 50, lo que permite experimentar con visión y contexto largo sin infraestructura de datacenter.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. La model card incluye únicamente observaciones de sanidad en una configuración de dos GPUs (RTX 5070 Ti de 16 GB + RTX 5060 Ti de 16 GB, tensor split, llama-bench pp512/tg128):

| Variante | PPL (source-diverse.txt) | pp512 (tok/s) | tg128 (tok/s) |
|---|---|---|---|
| VERY-LOW | 4,73 | 1844 | 32,2 |
| LOW | 4,65 | 1840 | 31,5 |
| MEDIUM | 4,65 | 1863 | 30,7 |
| MID-HIGH | 4,61 | 1830 | 30,5 |
| HIGH | 4,65 | 1856 | 28,2 |
| VERY-HIGH | 4,65 | 1856 | 28,2 |

El autor advierte que son ejecuciones únicas de comprobación, no un benchmark formal. La perplejidad se mantiene estable entre variantes (4,61-4,73), mientras que el throughput de generación cae ligeramente al aumentar la precisión de las cabezas.

## Requisitos de hardware

- VRAM estimada: entre 15 y 20 GB según la variante (14,86 GB de pesos en VERY-LOW hasta 19,69 GB en VERY-HIGH), más overhead de contexto KV.
- GPUs recomendadas: RTX 5070 Ti, RTX 5060 Ti u otras Blackwell sm_120 con 16 GB para las variantes compactas; una sola GPU de 24 GB (RTX 4090, aunque sin soporte NVFP4 nativo) o dos GPUs de 16 GB en tensor split para las variantes HIGH y VERY-HIGH.
- Cabe en GPU de consumo: sí, las variantes VERY-LOW, LOW, MEDIUM y MID-HIGH caben en 16 GB; HIGH y VERY-HIGH requieren 20 GB o reparto entre dos GPUs.
- Despliegue: llama.cpp con builds posteriores al PR #28898 (imprescindible para los compañeros `.scale`), con `--spec-type draft-mtp` para activar la decodificación especulativa y `--mmproj mmproj-BF16.gguf` para visión. No se mencionan otros runtimes compatibles con NVFP4 en la información disponible.
- Throughput observado: 1 830-1 863 tok/s en prefill (pp512) y 28,2-32,2 tok/s en generación (tg128) sobre la configuración dual-GPU citada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen3.8-27B-Cold-Fusion-GAIN-V1.1-NVFP4-GGUF (esta ficha) | 27,3B denso | 262K | GGUF con backbone NVFP4, seis variantes | Apache 2.0 | MTP integrado, visión vía mmproj, orientado a Blackwell |
| Qwen3.8-27B-Cold-Fusion-GAIN-V1.1 (DavidAU) | 27,3B denso | 262K | Safetensors / GGUF del autor original | Apache 2.0 (según modelo base) | Modelo fuente del ajuste fino; incluye su propia familia GGUF con MTP |
| windowsxp811203/Qwen3.8-27B-Cold-Fusion-GAIN-V1.1-NVFP4 | 27,3B denso | 262K | Compressed-tensors NVFP4A16 | Apache 2.0 | Checkpoint NVFP4 de origen para esta conversión |
| Qwen3.8-27B base | 27,3B denso | 262K | Safetensors, múltiples cuantizaciones de la comunidad | Apache 2.0 | Modelo base sin el ajuste Cold Fusion |

No se dispone de datos de benchmarks comparativos entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos, tasas de alucinación ni evaluaciones de seguridad; se heredan los del modelo base Qwen3.8-27B y el ajuste fino, sin verificación independiente.
- El soporte NVFP4 nativo está ligado a hardware Blackwell (sm_120); en GPUs anteriores el rendimiento puede degradarse o requerir rutas de emulación no documentadas aquí.
- Es imprescindible usar builds de llama.cpp posteriores al PR #28898; versiones anteriores no cargarán los archivos reemitidos con los 192 compañeros `.scale`.
- La visión no está integrada en los GGUF: requiere descargar y emparejar manualmente `mmproj-BF16.gguf` del repositorio de DavidAU.
- El autor califica las mediciones de rendimiento como observaciones de sanidad de una sola ejecución, no como benchmarks reproducibles; no deben usarse para planificación de capacidad en producción.
- El repositorio ocupa 201,9 GB, por lo que conviene descargar únicamente la variante necesaria.
- Aunque la licencia es Apache 2.0, conviene verificar las condiciones del modelo base Qwen3.8 y del ajuste Cold Fusion antes de un uso comercial a gran escala.
- El modelo está declarado para inglés y multilingüe sin lista exhaustiva de idiomas; el rendimiento en castellano no está documentado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/esatapedico/Qwen3.8-27B-Cold-Fusion-GAIN-V1.1-NVFP4-GGUF
- Modelo base de la cuantización: https://huggingface.co/windowsxp811203/Qwen3.8-27B-Cold-Fusion-GAIN-V1.1-NVFP4
- Modelo original de DavidAU: https://huggingface.co/DavidAU/Qwen3.8-27B-Cold-Fusion-GAIN-V1.1
- Repositorio GGUF de DavidAU con el proyector de visión: https://huggingface.co/DavidAU/Qwen3.8-27B-Cold-Fusion-GAIN-V1.1-NM-DAU-NEO-MAX-MTP-GGUF
- Sitio del autor de la conversión: https://www.esatapedico.com
