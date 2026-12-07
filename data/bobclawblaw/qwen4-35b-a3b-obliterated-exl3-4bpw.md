# BobClawblaw/Qwen4-35B-A3B-OBLITERATED-EXL3-4bpw

## Resumen

Qwen4-35B-A3B-OBLITERATED-EXL3-4bpw es una cuantización híbrida EXL3 de 4,00 bits por peso (bpw, codebook `mul1`) del modelo OBLITERATUS/Qwen4-35B-A3B-OBLITERATED, que a su vez deriva del Qwen/Qwen4-35B-A3B de Alibaba. La publica el usuario BobClawblaw y está pensada para servir el modelo de forma nativa en CUDA mediante el motor TensorFold sobre una única GPU RTX 5090 de 32 GB (arquitectura Blackwell, `sm_120`). El modelo base es un transformer disperso de tipo mezcla de expertos (MoE) con 31.884.089.235 parámetros totales y 3.000 millones de parámetros activos por token (de ahí el sufijo A3B), con capacidades multimodales de imagen a texto.

La relevancia de esta ficha no está en el modelo base, sino en la receta de cuantización: el autor consigue meter un MoE de 31,9 mil millones de parámetros con torre de visión y una ventana de contexto de 131.072 tokens en una GPU de consumo, manteniendo el backbone, la visión y las conexiones densas en BF16/F32 sin pérdida, y cuantizando solo las matrices de expertos enrutados a 4,00 bpw. Además, incluye decodificación especulativa con un drafter externo (Cyber-Frost-35B-DFlash2) que dobla el throughput.

El resultado declarado por el autor es de 382,6 tok/s agregados en generación (pico de 539,6 tok/s), 8.250 tok/s de prefill y 151,9 tok/s en decodificación sin drafter, con una tasa de acierto del 100 % en un test de lógica de 10 preguntas en modo thinking. Todo ello con licencia Apache-2.0 heredada del modelo original.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE disperso (40 capas, 256 expertos enrutados por capa) con Gated DeltaNet, atención QSA, hyper-connections, expertos compartidos y torre de visión de 27 capas |
| Parámetros totales | 31.884.089.235 (≈31,9 B) |
| Parámetros activos | 3 B (aproximado, según el sufijo A3B del nombre) |
| Longitud de contexto | 131.072 tokens (verificado en el despliegue del autor) |
| Tipos de cuantización | EXL3 4,00 bpw (codebook `mul1`) en expertos enrutados; BF16/F32 en backbone, densas, visión y embeddings; FP8 E4M3 en la tabla PLE |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (3 shards de expertos + backbone BF16 + 5 shards PLE FP8) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con 40 capas y 256 expertos enrutados por capa, lo que da 30.720 matrices de expertos en total (40 × 256 × 3 proyecciones). Combina atención QSA con capas Gated DeltaNet, hyper-connections y expertos compartidos, además de una torre de visión de 27 capas que habilita el pipeline image-text-to-text. Incluye una tabla PLE (n-gram) de 128 shards en formato FP8 E4M3 con escala por tensor.

La receta de cuantización de esta ficha es la aportación principal: los expertos enrutados se cuantizan con ExLlamaV3 1.7.0 a 4,00 bpw usando calibración Hessiana de 250 × 2048, con SQNR por capa entre 42 y 61 dB. El resto de tensores (1.227 tensores no expertos: Gated DeltaNet, atención QSA, hyper-connections, expertos compartidos, embeddings, `lm_head` y visión) se preservan literalmente en BF16/F32 desde el checkpoint OBLITERATUS. La tabla PLE se mantiene en FP8 y se transmite desde RAM del host, sin ocupar VRAM. No se dispone de información sobre el dataset de entrenamiento, el número de tokens ni si hubo RLHF o DPO en el modelo original.

## Capacidades

- Generación de texto y razonamiento multi-paso, con modo thinking activable (etiquetas think) que eleva el acierto en tests de lógica del 90 % al 100 % según el autor.
- Comprensión de imágenes (pipeline image-text-to-text) con torre de visión de 27 capas; verificado en PNG, JPEG y WebP.
- Soporte de tool calling y function calling (18/18 en structured output, 5/5 en tool calling según la model card).
- Salida estructurada (JSON y formatos restringidos).
- Decodificación especulativa compatible con drafter externo (Cyber-Frost-35B-DFlash2, block-8), con paridad exacta 4/4 frente a decodificación normal.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Contexto largo de 131.072 tokens, útil para documentos extensos y conversaciones multi-turno.

## Casos de uso

- Asistente de razonamiento en local sobre GPU de consumo: con 131.072 tokens de contexto y modo thinking, se puede desplegar en una RTX 5090 para tareas de análisis de documentos largos sin depender de la nube.
- Análisis de documentos con imágenes: la torre de visión permite procesar capturas, diagramas o PDFs escaneados junto con texto en un mismo prompt, útil para extracción de datos estructurados.
- Generación de código con tool calling: el soporte de function calling y salida estructurada permite integrarlo en pipelines de CI/CD o agentes que invocan APIs y ejecutan tests.
- Agentes multi-paso: la combinación de contexto largo, tool calling y decodificación especulativa (1,92× de aceleración) lo hace adecuado para bucles de agente con muchas llamadas encadenadas.
- Atención al cliente automatizada: el contexto de 131.072 tokens permite mantener historiales de conversación extensos y adjuntar documentación de producto en el mismo prompt.
- Prototipado e investigación en hardware único: investigadores que necesiten evaluar un MoE de 31,9 B con visión sin clúster pueden servirlo en una sola RTX 5090 con TensorFold.
- Evaluación de recetas de cuantización: sirve como referencia para estudiar el impacto de EXL3 4 bpw frente a BF16 en tareas de lógica y generación estructurada.

## Benchmarks y rendimiento

Datos declarados por el autor en una RTX 5090 de 32 GB con TensorFold `9e4055339`, contexto de 131.072 tokens y drafter DFlash2 block-8:

| Benchmark | Resultado | Velocidad |
|---|---|---|
| 10-Q Logic Gate (thinking off) | 9/10 (90,0 %) | 382,6 tok/s agregados (pico 539,6 tok/s) |
| 10-Q Logic Gate (thinking on) | 10/10 (100,0 %) | 383,2 tok/s agregados (pico 566,4 tok/s) |
| Decodificación especulativa (DFlash2 vs `--no-drafts`) | Paridad exacta 4/4 | 293,3 vs 153,1 tok/s (1,92×, 3,12 tok/ronda) |
| Verificación de visión | 6/6 (100,0 %) | PNG / JPEG / WebP |
| Salida estructurada / tool calling | 18/18 / 5/5 | 12/12 drafted == plain |
| Decodificación sin drafter | — | 151,9 tok/s (96,4 % de Blackwell NVFP4) |
| Prefill sin drafter (~9,8K tok) | — | 8.250 tok/s (90,1 % de Blackwell NVFP4) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: 25,59 GiB de pesos en GPU con contexto de 131.072 tokens y 3,12 GiB por stream; uso total de 27,4 a 32,6 GiB según configuración.
- GPU recomendada: NVIDIA RTX 5090 de 32 GB (sm_120, Blackwell). El autor la usa como referencia; no se documenta soporte en otras GPU.
- Cabe en GPU de consumo: sí, en RTX 5090 con TensorFold y el drafter opcional. No se garantiza en GPUs de 24 GB sin reducir contexto o prescindir de visión.
- Opciones de despliegue: TensorFold (rama CUDA EXL3 del autor). No se documenta soporte en vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 382,6 tok/s agregados con drafter, 151,9 tok/s sin drafter, 8.250 tok/s de prefill a ~9,8K tokens.
- Almacenamiento: ~41 GiB en disco (3 shards de expertos de 15,3 GiB, backbone de 6,1 GiB, PLE de 19,4 GiB y tokenizer).

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Licencia | Despliegue |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-OBLITERATED-EXL3-4bpw (esta ficha) | 31,9 B | ~3 B | 131.072 | Apache-2.0 | TensorFold, RTX 5090 |
| Qwen/Qwen4-35B-A3B (original BF16) | 31,9 B | ~3 B | no disponible | Apache-2.0 | Requiere más VRAM (BF16) |
| OBLITERATUS/Qwen4-35B-A3B-OBLITERATED | 31,9 B | ~3 B | no disponible | Apache-2.0 | BF16, sin cuantizar |

No se dispone de datos de benchmarks comparativos entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- El modelo es una cuantización de terceros: la calidad depende de la receta EXL3 4 bpw y de la calibración Hessiana; puede degradar tareas sensibles frente al BF16 original.
- Solo se documenta soporte en TensorFold sobre RTX 5090; no hay evidencia de funcionamiento en vLLM, llama.cpp, Ollama o TGI, lo que limita su portabilidad.
- El repo tiene 0 descargas y 0 likes en el momento de la ficha: no hay validación comunitaria independiente de los resultados declarados.
- Los benchmarks son propios del autor (10-Q Logic Gate, verificación de visión) y no equivalen a evaluaciones estándar tipo MMLU o HumanEval.
- Riesgo de alucinación inherente a los modelos generativos; no se documenta mitigación específica.
- Idiomas soportados no disponibles: no se puede garantizar cobertura multilingüe más allá del inglés sin pruebas.
- La tabla PLE se transmite desde RAM del host, por lo que se requiere RAM suficiente y un bus PCIe con ancho de banda adecuado.
- Licencia Apache-2.0 permite uso comercial, pero conviene revisar `PROVENANCE.json` y `README.upstream.md` para trazar restricciones del modelo base.
- El drafter externo (Cyber-Frost-35B-DFlash2) es un componente aparte que hay que descargar y servir; sin él el throughput cae a la mitad.

## Enlaces

- Hugging Face: https://huggingface.co/BobClawblaw/Qwen4-35B-A3B-OBLITERATED-EXL3-4bpw
- Modelo base cuantizado: https://huggingface.co/OBLITERATUS/Qwen4-35B-A3B-OBLITERATED
- Modelo original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Receta y guía de serving: https://github.com/BobClawblaw/qwen4-35b-obliterated-exl3-5090
- Rama TensorFold CUDA EXL3: https://github.com/BobClawblaw/TensorFold/tree/qwen4-35b-5090-exl3
- Telemetría recipe-harness: https://bobclawblaw.github.io/recipe-harness/target/qwen4-35b-obliterated-exl3-5090/20261206-222413-logic/
- 10-Question Logic Gate: https://bobclawblaw.github.io/recipe-harness/logic/qwen4-35b-obliterated-exl3-5090/
