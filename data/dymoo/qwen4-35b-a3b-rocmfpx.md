# dymoo/Qwen4-35B-A3B-ROCmFPx

## Resumen

Qwen4-35B-A3B-ROCmFPx es una colección de cuantizaciones GGUF de precisión mixta del modelo base Qwen/Qwen4-35B-A3B (BF16), publicada por el usuario dymoo. No se trata de un modelo entrenado desde cero, sino de un artefacto de compresión derivado: aplica el formato propietario ROCmFPx/ROCmIQ (tipos GGML 100..108 con bloques UE4M3) sobre los pesos originales, guiado por un perfil de sensibilidad por capa calculado en BF16. El objetivo es ofrecer alternativas a las cuantizaciones estándar IQ/K-quant con mejor relación calidad/tamaño en hardware AMD (ROCm/HIP) y Vulkan, incluyendo el iGPU Strix Halo.

El modelo base es un MoE de 35.896.263.296 parámetros totales con 3B activos (según la nomenclatura A3B), y la cuantización conserva la arquitectura completa: protege todas las normas 2D PLE en F32, fija ple_key/ple_value en BF16, y mantiene las hyper-conexiones de 4 streams, atención, GDN y shared-experts en Q8_0, con tensores .scale por experto para preservar el rango dinámico UE4M3 en los 256 expertos enrutados.

La relevancia es doble: por un lado, demuestra una metodología reproducible de cuantización guiada por sensibilidad (con verificación KLD/PPL contra logits BF16 exactos); por otro, ataca un nicho poco cubierto, el despliegue de MoE grandes en GPUs integradas AMD mediante llama.cpp con soporte ROCmFPX. El repo ocupa 54,3 GB e incluye cuatro variantes (ROCmFP2, ROCmFP3, ROCmFP4-FAST y ROCmFP4-STRIX) más el engram companion IQ4_NL referenciado en los comandos de ejecución.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer (modelo base Qwen4-35B-A3B); cuantización GGUF de precisión mixta ROCmFPx/ROCmIQ |
| Parametros totales | 35.896.263.296 |
| Parametros activos | 3B (según nomenclatura A3B del modelo base) |
| Longitud de contexto | 32.768 tokens (valor usado en el comando de ejemplo `-c 32768`; el máximo del modelo base no se especifica en la información disponible) |
| Tipos de cuantizacion | ROCmFP2 (3.191 BPW), ROCmFP3 (4.201 BPW), ROCmFP4-FAST (4.706 BPW), ROCmFP4-STRIX (4.898 BPW); tipos GGML 100..108 con bloques UE4M3 |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (ROCmFPx/ROCmIQ); repo de 54,3 GB con cuatro ficheros |

## Arquitectura y entrenamiento

El artefacto no entrena pesos nuevos: parte del checkpoint BF16 de Qwen/Qwen4-35B-A3B y aplica cuantización mixta guiada por un perfil de sensibilidad por capa calculado en BF16 (publicado en dymoo/Qwen4-35B-A3B-Sensitivity). La herramienta empleada es el fork HarshaVardhan3002/ROCmFPX@qwen4, con `LLAMA_ROCMFPX_TENSOR_SCALE=1` y una imatrix BF16 con coincidencia del 100%. Los tipos GGML 100..108 y los layouts de bloque UE4M3 son binariamente compatibles con charlie12345/ROCmFPX una vez que este fusione el soporte qwen4_moe.

La innovación técnica principal es la protección selectiva de tensores: las normas 2D PLE se fijan en F32, ple_key/ple_value en BF16, y las hyper-conexiones de 4 streams, atención, GDN y shared-experts en Q8_0, mientras que los 256 expertos enrutados reciben tensores .scale individuales para preservar el rango dinámico UE4M3. Cada fichero se valida con comprobación de bytes de escala UE4M3 válidos (<= 0x7e), ausencia de fugas de cuantización en tensores no-expertos, y evaluación KLD/PPL contra los mismos logits BF16 de referencia mediante expansión FP16 sin pérdida (0 ULP, error de redondeo 0,00e+00 en todos los formatos UE4M3) con `llama-perplexity --kl-divergence` estándar.

## Capacidades

- Generación de texto conversacional y razonamiento, heredados del modelo base Qwen4-35B-A3B (MoE con 3B activos).
- Capacidad de código y matemáticas del modelo base (no cuantificada de forma específica en la información disponible).
- Soporte de plantillas de chat vía `--jinja` en llama-server, lo que habilita tool calling y function calling si el modelo base lo soporta.
- Ejecución en backends Vulkan, HIP (ROCm) y CPU mediante llama.cpp con el fork ROCmFPX.
- Soporte de engram/PL E mediante fichero companion `Qwen4-35B-A3B-engram-IQ4_NL.gguf_file` y `-ot per_layer_token_embd=CPU`.
- Capacidades multilingües: no disponible.
- Modo thinking, visión o audio: no disponible en la información proporcionada.

## Casos de uso

- Despliegue en iGPU AMD Strix Halo: la variante ROCmFP4-STRIX (22,00 GB) está pensada para ejecutarse en la GPU integrada de Strix Halo con `-ngl 99` y contexto de 32K, aprovechando el soporte HIP/Vulkan del fork ROCmFPX; es el escenario principal del autor.
- Servidor de inferencia local con llama-server: el comando de ejemplo arranca un servidor compatible con la API de OpenAI (`--jinja`, `-c 32768`), adecuado para prototipos y herramientas internas que necesiten un MoE de 35B en una sola máquina.
- Comparación de metodologías de cuantización: los datos de KLD/PPL frente a BF16 y frente a Unsloth permiten evaluar empíricamente el impacto de ROCmFPx frente a IQ/K-quant en tareas de generación, útil para investigadores que estudien compresión de MoE.
- Reproducción de pipelines de cuantización: el repo documenta la herramienta, el perfil de sensibilidad y los comandos, lo que sirve como referencia para cuantizar otros MoE con protección selectiva de tensores.
- Evaluación de calidad bajo restricciones de memoria: ROCmFP2 (14,33 GB) permite probar el modelo en equipos con VRAM limitada, a costa de una caída notable en coincidencia Top-1 (78,42%) frente a BF16.
- Investigación sobre decodificación especulativa: el companion DFly2 (zero-KV speculative drafter) del mismo autor se puede combinar con estas cuantizaciones para acelerar la generación, aunque la información disponible no detalla su integración exacta.

## Benchmarks y rendimiento

Los datos publicados son de fidelidad de cuantización (KLD, PPL y coincidencia Top-1) frente a BF16, no benchmarks de tareas (MMLU, HumanEval, GSM8K). No se han publicado resultados de benchmarks de tareas en la información disponible.

| Variante | BPW no-engram | Tamano | KLD medio vs BF16 | KLD mediana | KLD 99,9% | PPL | Top-1 igual |
|---|---:|---:|---:|---:|---:|---:|---:|
| Qwen4-35B-A3B BF16 (ref) | 16,000 | 71,85 GB | 0,0000 | 0,0000 | 0,000 | 6,1439 | 100,00% |
| SG-ROCmFP2 | 3,191 | 14,33 GB | — | 0,1278 | 5,963 | — | 78,42% |
| SG-IQ3_S | 4,071 | 18,28 GB | 0,0969 | 0,0322 | 2,993 | 6,2665 | 87,57% |
| UD-IQ3_S (Unsloth) | 4,073 | 18,29 GB | 0,0740 | 0,0265 | 2,204 | 5,8898 | 89,35% |
| SG-ROCmFP3 | 4,201 | 18,87 GB | — | 0,0430 | 4,336 | — | 85,93% |
| SG-IQ4_XS | 4,562 | 20,48 GB | 0,0646 | 0,0211 | 2,321 | 6,1730 | 90,04% |
| UD-IQ4_XS (Unsloth) | 4,569 | 20,52 GB | 0,0615 | 0,0202 | 1,864 | 6,1820 | 90,52% |
| SG-MXFP4 | 4,688 | 21,05 GB | 0,0798 | 0,0271 | 2,263 | 6,0915 | 88,80% |
| SG-ROCmFP4-FAST | 4,706 | 21,13 GB | — | 0,0226 | 2,402 | — | 89,89% |
| SG-ROCmFP4-STRIX | 4,898 | 22,00 GB | — | 0,0199 | 2,256 | — | 90,45% |
| SG-Q4_K | 5,251 | 23,58 GB | 0,0495 | 0,0152 | 2,051 | 6,1302 | 91,43% |
| UD-Q4_K_M (Unsloth) | 5,270 | 23,66 GB | 0,0445 | 0,0143 | 1,509 | 6,1131 | 91,57% |

Lectura técnica: las variantes ROCmFPx no publican KLD medio ni PPL en la tabla (marcados con —), solo mediana, cola 99,9% y Top-1. En términos de Top-1, ROCmFP4-STRIX (90,45%) queda por encima de SG-IQ4_XS (90,04%) y ligeramente por debajo de UD-IQ4_XS (90,52%), con tamaños comparables (22,00 GB frente a 20,52 GB). ROCmFP2 es la opción más agresiva (14,33 GB) pero con Top-1 del 78,42%, lo que sugiere degradación apreciable.

## Requisitos de hardware

- VRAM estimada (solo pesos): 14,33 GB (ROCmFP2), 18,87 GB (ROCmFP3), 21,13 GB (ROCmFP4-FAST), 22,00 GB (ROCmFP4-STRIX). Hay que sumar KV cache para el contexto elegido; con 32K tokens el consumo adicional puede ser significativo en un MoE de este tamaño.
- GPU objetivo declarada: iGPU AMD Strix Halo con ROCm/HIP y Vulkan. El comando del autor usa `-ngl 99` (todas las capas en GPU) y desplaza `per_layer_token_embd` a CPU.
- GPU recomendadas: no se especifican modelos discretos; por tamaño, ROCmFP2 cabría en GPUs consumer con 16 GB o más (RTX 4080/4090, RX 7900 XT/XTX), y las variantes FP4 en GPUs con 24 GB o más. No confirmado por el autor.
- Despliegue: llama.cpp con el fork HarshaVardhan3002/ROCmFPX@qwen4 (rama qwen4); no se menciona soporte en vLLM, TGI, Ollama ni otros motores. Se requiere el fichero companion de engram para el flag `--ple`.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| dymoo/Qwen4-35B-A3B-ROCmFPx | 35,9B totales / 3B activos | 32K (ejemplo) | apache-2.0 | GGUF ROCmFPx | Cuantización mixta guiada por sensibilidad, orientada a ROCm/Vulkan |
| dymoo/Qwen4-35B-A3B-GGUF | 35,9B / 3B activos | no disponible | apache-2.0 | GGUF IQ/K-quant | Misma base, cuantizaciones estándar guiadas por sensibilidad |
| unsloth/Qwen4-35B-A3B-GGUF | 35,9B / 3B activos | no disponible | no disponible | GGUF UD-* | Referencia de comparación en la tabla KLD/PPL del autor |
| Qwen/Qwen4-35B-A3B (base) | 35,9B / 3B activos | no disponible | apache-2.0 | safetensors BF16 | Modelo original sin cuantizar (71,85 GB en GGUF BF16) |

## Limitaciones y advertencias

- No es un modelo nuevo: hereda todos los sesgos, alucinaciones y limitaciones del modelo base Qwen4-35B-A3B, que no se documentan en esta ficha por falta de información.
- La cuantización introduce degradación medible: ROCmFP2 baja al 78,42% de coincidencia Top-1 frente a BF16; ROCmFP3 al 85,93%; ROCmFP4-FAST al 89,89%; ROCmFP4-STRIX al 90,45%. Para tareas sensibles a la fidelidad, conviene usar las variantes FP4 o superiores.
- Dependencia de un fork no oficial de llama.cpp (HarshaVardhan3002/ROCmFPX@qwen4); la compatibilidad binaria con charlie12345/ROCmFPX depende de que se fusione qwen4_moe. Sin ese fork, los ficheros no son utilizables en llama.cpp estándar.
- El flag `--ple` requiere un fichero companion de engram separado (Qwen4-35B-A3B-engram-IQ4_NL.gguf_file) y el offload de `per_layer_token_embd` a CPU; omitirlo puede impedir la carga o alterar el comportamiento.
- Idiomas soportados no documentados en esta ficha; la cobertura multilingüe real depende del modelo base.
- Licencia apache-2.0 en el artefacto de cuantización; conviene verificar que la licencia del modelo base permite el uso comercial en el contexto previsto (la información disponible indica apache-2.0 para ambos, pero no se detallan restricciones adicionales).
- Repo con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia comunitaria de validación independiente de los resultados KLD/PPL publicados por el autor.
- No hay datos de throughput ni latencia en Strix Halo, por lo que el rendimiento real en producción es desconocido.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/dymoo/Qwen4-35B-A3B-ROCmFPx
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Perfil de sensibilidad BF16 por capa: https://huggingface.co/dymoo/Qwen4-35B-A3B-Sensitivity
- GGUFs estándar guiados por sensibilidad: https://huggingface.co/dymoo/Qwen4-35B-A3B-GGUF
- Drafter especulativo DFly2: https://huggingface.co/dymoo/Qwen4-35B-A3B-DFly2
- Colección del autor: https://huggingface.co/collections/dymoo/qwen4-35b-a3b-open-speculative-and-quantization-suite-6b1320b154a19681daddba0f
- Fork ROCmFPX (rama qwen4): https://github.com/HarshaVardhan3002/ROCmFPX/tree/qwen4
- GGUFs de referencia Unsloth: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
