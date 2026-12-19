# MidhatN/Qwen4-35B-A3B-HexagonV81

## Resumen

Qwen4-35B-A3B-HexagonV81 es una cuantización especializada del modelo Qwen/Qwen4-35B-A3B, publicada por el usuario MidhatN, orientada a la ejecución en el NPU Hexagon v81 de los SoC Qualcomm Snapdragon SM8850, SM8845 y SM8750 (Adreno 840, 829 y 830) mediante Vulkan y el motor propio "Harmony". El modelo mantiene la arquitectura MoE del Qwen4-35B-A3B (35.000 millones de parámetros totales, 3.000 millones activos) y añade capacidades multimodales de visión y generación de imágenes ("image-text-to-text", con soporte para Ming-Image y FireRed-Edit).

El interés de esta ficha radica en que documenta un caso poco habitual: un modelo de 35B comprimido para ejecutarse íntegramente en un móvil Android (16 GB LPDDR5X, sin root) con resultados medidos en silicio real, incluyendo prefill de 211,87 tok/s y decodificación sostenida de 23,9 tok/s. Es relevante para desarrolladores que evalúan inferencia on-device de modelos MoE grandes, cuantización agresiva (q4img, q4state, FITQ) y aceleración NPU en Android.

La licencia declarada es Apache 2.0, heredada del modelo base, y los idiomas soportados son inglés, árabe (con atención específica a RTL), chino y multilingüe.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (base Qwen4-35B-A3B); runtime propietario Harmony Hexagon v81 |
| Parametros totales | 35B (según nomenclatura del modelo base) |
| Parametros activos | 3B (MoE, según nomenclatura del modelo base) |
| Longitud de contexto | No disponible (evaluado hasta 8K en la suite strat60) |
| Tipos de cuantizacion | FITQ, q4img, q4state, dflash2, engram (cuantización propia del autor) |
| Idiomas soportados | en, ar, zh, multilingual |
| Licencia | Apache 2.0 |
| Formato de pesos | No disponible (repo de 122,3 GB; runtime harmony-hexagon-v81) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen4-35B-A3B, un transformer de mezcla de expertos con 35B parámetros totales y 3B activos por token. Sobre esa base, el autor aplica un pipeline de cuantización propio denominado FITQ (con variantes q4img y q4state) y un runtime llamado Harmony (versiones v1.3.0 a v1.5.0) que compila y ejecuta las capas en el NPU Hexagon v81 mediante Vulkan. La model card menciona componentes técnicos como "dflash2", "engram", "alphacentauri" y "wave-13c", así como un modo de decodificación especulativa o de atención con "AL=3.00" en la prueba de needle de 1.843 tokens.

No se dispone de información sobre el dataset de entrenamiento original de Qwen4-35B-A3B ni sobre si el autor realizó ajuste fino adicional; la model card describe únicamente el proceso de cuantización y evaluación. La evaluación de calidad de cuantización se realizó contra el profesor BF16 sin tocar ("Untouched BF16 Teacher") en 40/40 capas, con una KL forward macro de 0,08828 en 7 dominios y 0,09261 en 6 dominios a 2K, una concordancia Top-1 del 90,90 % y Top-5 del 99,28 %.

## Capacidades

- Generación de texto y razonamiento multi-paso (evaluado con 93,33 % en razonamiento dentro de strat60).
- Generación de código (100 % en el subconjunto de coding de strat60, 15/15).
- Matemáticas (100 % en el subconjunto de math, 15/15).
- Contexto largo: evaluado con precisión del 100 % en 2K-8K y prueba de needle de 1.843 tokens con 23,9 tok/s.
- Tool calling / function calling: 100 % en BFCL v4 (6/6).
- Multimodal: pipeline image-text-to-text, con soporte de visión, generación de imágenes (Ming-Image-0.2) y edición (FireRed-Edit).
- Multilingüe con soporte específico de árabe RTL (66,67 % en el grader automático estricto).
- Ejecución on-device en Android sobre NPU Hexagon v81 (SM8850/SM8845/SM8750) con suspensión/reanudación sin OOM.
- Modo de cuantización con estado (q4state) y decodificación con prefetch (12 GB D0.5, +11,2 % de velocidad).

## Casos de uso

- Asistente conversacional on-device en Android: el modelo puede ejecutarse íntegramente en un Redmagic 11 Pro (SM8850, 16 GB LPDDR5X) sin root, gestionando conversaciones multi-turno con contexto de hasta 8K tokens y decodificación sostenida de ~24 tok/s, lo que permite asistentes privados sin conexión a la nube.
- Generación de código en movilidad: con 100 % en el subconjunto de coding y soporte de tool calling (BFCL v4 al 100 %), puede integrarse en editores móviles o pipelines de CI/CD locales para autocompletado y generación de tests.
- Automatización de agentes con function calling: el 100 % en BFCL v4 lo hace adecuado para orquestar herramientas locales (calendario, ficheros, APIs del dispositivo) en flujos multi-paso sin depender de servidores externos.
- Atención al cliente en árabe y multilingüe: el soporte RTL y la evaluación específica en árabe (66,67 %) permiten desplegar chatbots en mercados de Oriente Medio, aunque con verificación humana en produccion por la tasa de acierto moderada.
- Generación y edición de imágenes en dispositivo: el runtime Harmony ejecuta Ming-Image-0.2 y FireRed-Edit con aceleración NPU (S3-DiT Block 0 con speedup de 18,91x frente a CPU y similitud coseno de 0,9999925), útil para edición de fotos local sin subir datos a la nube.
- Evaluación de cuantización y research de inferencia móvil: el modelo sirve como banco de pruebas para medir KL forward, acuerdo Top-1/Top-5 y delta de perplejidad frente a BF16 en un MoE de 35B comprimido a ~4 bits.
- Procesamiento de documentos largos en movilidad: la prueba de needle de 1.843 tokens sin fallos y el 100 % en 2K-8K permiten resumir o consultar documentos extensos directamente en el teléfono.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados, `verified: false` en el model-index):

| Benchmark | Metrica | Valor |
|---|---|---|
| strat60 (59/60) | Precision micro y macro (%) | 98,33 |
| strat60 Coding (15/15) | Precision (%) | 100,00 |
| strat60 Long-Context 2K-8K (15/15) | Precision (%) | 100,00 |
| strat60 Math (15/15) | Precision (%) | 100,00 |
| strat60 Reasoning (14/15) | Precision (%) | 93,33 |
| BFCL v4 Tool Calling (6/6) | Precision (%) | 100,00 |
| arabic_rtl grader estricto (8/12) | Precision (%) | 66,67 |
| Prefill P=2000 (V5-A Wave-13C, SM8850) | tok/s | 211,87 |
| Prefill P=2000 solo NPU Hexagon v81 | tok/s | 191,86 |
| Decode con prefetch 12 GB D0.5 | Speedup (%) | 11,2 |
| Needle 1.843 tokens (AL=3.00) | tok/s | 23,9 |
| Gate-3 suspend/resume 10x sin OOM | Tasa de exito (%) | 100,0 |
| Memoria recuperada por ciclo de suspension | MiB | 6.657,3 |
| S3-DiT Block 0 (Ming-Image) vs CPU | Speedup (x) | 18,91 |
| S3-DiT Block 0 similitud coseno vs CPU-ref | Cosine | 0,9999925 |
| WanVAE 256x256 vs CPU | Speedup (x) | 5,54 |
| WanVAE 256x256 PSNR vs BF16 | dB | 56,73 |
| 512x512 12 pasos, 3 etapas | Tiempo (s) | 391,95 |
| RAM pico de staging 512x512 | MiB | 168,91 |
| KL forward macro 7 dominios (V5-A Base) | KL | 0,08828 |
| KL forward macro 6 dominios 2K (vs V4 0,11002) | KL | 0,09261 |
| Acuerdo Top-1 vs BF16 | % | 90,90 |
| Contencion Top-5 vs BF16 | % | 99,28 |
| Delta de perplejidad relativo vs BF16 | % | 0,854 |
| Flips de alta confianza p>=0,9 | % | 0,364 |

## Requisitos de hardware

- VRAM/RAM: el runtime está diseñado para 16 GB LPDDR5X en un Redmagic 11 Pro (SM8850). El repo de pesos ocupa 122,3 GB, por lo que la ejecución requiere staging por capas (RAM pico de staging de 168,91 MiB en la generación 512x512).
- GPU/NPU recomendados: NPU Hexagon v81 en Snapdragon SM8850, SM8845 y SM8750; GPU Adreno 840, 829 y 830 vía Vulkan.
- Consumer GPU: no hay datos de ejecución en GPU de escritorio; el runtime Harmony está orientado a Android y NPU.
- Despliegue: motor Harmony (v1.3.0 a v1.5.0) sobre Android; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: prefill de 211,87 tok/s (P=2000) y decode de 23,9 tok/s en la prueba de needle de 1.843 tokens; generación de imagen 512x512 en 391,95 s (12 pasos, 3 etapas).
- Suspensión/reanudación: 100 % de exito en 10 ciclos sin OOM, recuperando 6.657,3 MiB por ciclo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-HexagonV81 | 35B totales / 3B activos | No disponible (evaluado hasta 8K) | Apache 2.0 | Hugging Face (0 descargas, 2 likes) | Cuantización on-device para NPU Hexagon v81 |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / 3B activos | No disponible | Apache 2.0 | Hugging Face | Modelo original sin cuantización móvil |
| Qwen3-30B-A3B (referencia de la familia) | 30B totales / 3B activos | No disponible | Apache 2.0 | Hugging Face | Alternativa MoE de tamaño similar; sin runtime NPU específico |

No se dispone de datos de benchmarks comparativos directos entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Los benchmarks declarados tienen `verified: false`; no han sido verificados de forma independiente.
- La precisión en árabe RTL es del 66,67 % (8/12), insuficiente para producción sin revisión humana.
- El modelo está fuertemente acoplado al runtime Harmony y al NPU Hexagon v81; no hay evidencia de ejecución en GPU de escritorio ni en otros backends.
- El repo pesa 122,3 GB y requiere staging por capas; no es un checkpoint convencional de safetensors/GGUF.
- La licencia Apache 2.0 se hereda del modelo base, pero el runtime Harmony y los formatos propietarios (FITQ, q4img, q4state, dflash2, engram) pueden tener restricciones adicionales no detalladas.
- Riesgo de alucinación no cuantificado en la información disponible; el delta de perplejidad relativo frente a BF16 es del 0,854 % y los flips de alta confianza del 0,364 %, lo que indica degradación menor pero no nula por cuantización.
- El modelo tiene 0 descargas y 2 likes en Hugging Face, lo que sugiere una validación comunitaria muy limitada.
- No se especifica la longitud de contexto máxima soportada por el runtime; las evaluaciones solo cubren hasta 8K.

## Enlaces

- Hugging Face: https://huggingface.co/MidhatN/Qwen4-35B-A3B-HexagonV81
- Informe de evaluación: https://huggingface.co/MidhatN/Qwen4-35B-A3B-HexagonV81/blob/main/harmony_eval_report.json
- Release del motor Harmony v1.5.0: https://github.com/midhatn/harmony-hexagon-v81/releases/tag/v1.5.0
- Repositorio del motor: https://github.com/midhatn/harmony-hexagon-v81
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
