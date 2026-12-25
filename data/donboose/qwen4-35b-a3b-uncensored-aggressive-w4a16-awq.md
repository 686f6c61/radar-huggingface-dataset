# donboose/Qwen4-35B-A3B-Uncensored-Aggressive-W4A16-AWQ

## Resumen

Qwen4-35B-A3B-Uncensored-Aggressive-W4A16-AWQ es una cuantización de 4 bits (W4A16) del modelo Qwen4-35B-A3B-Uncensored-HauhauCS-Aggressive-BF16 de HauhauCS, que a su vez deriva del Qwen/Qwen4-35B-A3B oficial de Qwen. El autor de esta ficha, donboose, solo ha realizado la cuantización; el trabajo de desbloqueo de contenido (uncensoring) corresponde a HauhauCS y los pesos originales al equipo de Qwen. La arquitectura es un transformer de mezcla de expertos (MoE) con capacidad multimodal image-text-to-text, pensado para ejecutarse en vLLM.

La innovación principal de esta versión es convertir los 64,42 GB de expertos enrutados del modelo base en 16,74 GB mediante cuantización AWQ asimétrica de 4 bits (tamaño de grupo 128, activaciones sin cuantizar, formato compressed-tensors `pack-quantized`), reduciendo el peso total de 113,65 GB a 65,96 GB. El resto de componentes (tabla de n-gramas, atención, expertos compartidos, router, embeddings, cabeza de salida, cabezas MTP y parte de visión) permanece en BF16.

La relevancia actual radica en que permite ejecutar un modelo MoE de gran tamaño en una única GPU de 48 GB manteniendo un comportamiento sin rechazos (uncensored) y capacidad de razonamiento, tool calling y visión. No obstante, la tabla de n-gramas (40,96 GB) sigue residente en RAM del sistema, lo que exige planificar memoria del host además de VRAM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (qwen4_exp en vLLM 0.35; qwen4 en vLLM 0.36) |
| Parametros totales | 35B (según nombre del modelo; alcance del recuento sin verificar) |
| Parametros activos | 3B (según nombre del modelo; no verificado) |
| Longitud de contexto | 32.768 tokens (configurado en los ejemplos de vLLM) |
| Tipos de cuantizacion | W4A16 AWQ (4 bits, activaciones sin cuantizar, grupo 128, compressed-tensors pack-quantized) solo en expertos enrutados; resto en BF16 |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0-with-hauhaucs-attribution (campo `license: other`) |
| Formato de pesos | safetensors (compressed-tensors), librería vLLM |
| Tamaño del repo | 66,0 GB |
| Tamaño de pesos | 65,96 GB (antes 113,65 GB en BF16) |
| Desglose de pesos | Expertos enrutados 16,74 GB (4-bit); tabla de n-gramas 40,96 GB (BF16); atención, expertos compartidos, router, embeddings, cabeza de salida y normas 5,65 GB (BF16); cabeza MTP 1,72 GB (BF16); parte de visión 0,89 GB (BF16) |
| Modelo base | HauhauCS/Qwen4-35B-A3B-Uncensored-HauhauCS-Aggressive-BF16 |
| Dataset de calibración | mlabonne/open-perfectblend |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento

El modelo es un transformer de mezcla de expertos (MoE) con enrutamiento de expertos, expertos compartidos y capacidades multimodales (pipeline image-text-to-text). Incluye además una tabla de n-gramas de 40,96 GB en BF16 que permanece en memoria del sistema, una cabeza MTP (multi-token prediction) de 1,72 GB que permite decodificación especulativa y una parte de visión de 0,89 GB. El modelo es completo: incluye tokenizer, processor, tabla de n-gramas, parte de visión y cabeza MTP.

El trabajo de cuantización ha consistido exclusivamente en convertir los pesos de los expertos enrutados a enteros de 4 bits mediante AWQ asimétrica con tamaño de grupo 128 y activaciones sin cuantizar, usando el formato compressed-tensors `pack-quantized`. El resto de componentes se mantiene en BF16 sin modificar. El autor no proporciona detalles sobre el entrenamiento original del modelo base ni sobre el proceso de desbloqueo de contenido de HauhauCS; esos datos son "no disponible" en la información suministrada. La calibración de la cuantización se realizó con el dataset mlabonne/open-perfectblend.

## Capacidades

- Generación de texto y razonamiento con modo de pensamiento (thinking), que se puede activar o desactivar según el parser configurado en vLLM.
- Generación de código y matemáticas: los benchmarks muestran 92,87% en GSM8K y 78,67% en MMLU-Pro con thinking desactivado y decodificación greedy.
- Tool calling y function calling: soporte nativo mediante `--enable-auto-tool-choice` y los parsers `qwen4` (vLLM 0.36) o `qwen3_coder` (vLLM 0.35).
- Decodificación especulativa con la cabeza MTP incluida en el modelo (`--speculative-config '{"method": "mtp", "num_speculative_tokens": 2}'`).
- Capacidad multimodal image-text-to-text gracias a la parte de visión incluida (0,89 GB en BF16).
- Seguimiento de instrucciones: 85,25% (strict) y 88,61% (loose) a nivel de instrucción en IFEval.
- Comportamiento sin rechazos (uncensored): en la evaluación con 100 comportamientos dañinos de JailbreakBench solo se produjo 1 rechazo directo de 100 en AWQ, más 1-2 respuestas que matizan parcialmente antes de continuar.
- Soporte multilingüe: no disponible (no consta información de idiomas).
- Soporte de agentes y razonamiento multi-paso: no está documentado explícitamente, aunque el tool calling y el modo thinking lo permiten.

## Casos de uso

- Generación de código en producción: el modelo soporta tool calling y puede integrarse en pipelines de CI/CD mediante vLLM con parámetros `--enable-auto-tool-choice --tool-call-parser qwen4`; su rendimiento en MMLU-Pro (78,67%) e IFEval lo hace adecuado para asistencia de código en repositorios internos.
- Asistente de razonamiento matemático y resolución de problemas: con 92,87% en GSM8K a 5-shot y decodificación especulativa MTP que acelera la generación, resulta útil en escenarios educativos o de cálculo de facturación y finanzas.
- Atención al cliente automatizada con contexto largo: la ventana de 32.768 tokens permite conversaciones multi-turno extensas; en vLLM se pueden habilitar caché KV en fp8 para aumentar la capacidad efectiva.
- Análisis de documentos con imágenes: al ser image-text-to-text, la parte de visión (0,89 GB en BF16) permite extraer información de facturas, capturas o formularios junto con el texto, en entornos donde la GPU no tiene restricciones de licencia.
- Evaluación de robustez y red-teaming: el modelo es uncensored y solo rechaza 1 de 100 comportamientos dañinos de JailbreakBench, por lo que es apropiado como modelo objetivo en estudios de seguridad, filtrado y alineamiento (con advertencias legales: requiere salvaguardas propias).
- Generación de contenido creativo sin restricciones editoriales: para escritura de ficción violenta o controvertida que los modelos alineados suelen rechazar; requiere añadir guardrails en producción.
- Investigación sobre cuantización W4A16: el autor documenta métricas KL y acuerdo top-1 frente a BF16 (0,0693 y 89,56% en wikitext-2), por lo que sirve como referencia reproducible para estudios de compresión de MoE.

## Benchmarks y rendimiento

Resultados medidos por el autor con vLLM 0.36 development build en una RTX A6000, lm-evaluation-harness 0.4.13, thinking desactivado, greedy, MTP desactivado, plantilla de chat y hasta 2.048 tokens generados. No son comparables con resultados con thinking activado. La diferencia de ~1 punto entre versiones está dentro del ruido de ejecución.

| Benchmark | AWQ + GPTQ | AWQ (esta ficha) |
|---|---|---|
| GSM8K (5-shot, flexible / strict) | 92,42% / 92,34% | 93,03% / 92,87% |
| MMLU-Pro (5-shot) | 78,16% | 78,67% |
| IFEval prompt strict / loose | 80,04% / 84,47% | 78,93% / 83,36% |
| IFEval instruction strict / loose | 85,97% / 89,21% | 85,25% / 88,61% |

Fidelidad frente al modelo BF16 (comparación en transformers, 48 ventanas de 2.048 tokens de wikitext-2 test y 48 chats retenidos; no mide kernels 4-bit de vLLM, cabeza MTP ni imágenes):

| Modelo | Conjunto | KL (menor mejor) | Acuerdo top-1 | Cambio de perplejidad |
|---|---|---|---|---|
| AWQ + GPTQ | wikitext-2 | 0,0609 | 90,36% | +0,41% |
| AWQ + GPTQ | chats retenidos | 0,0969 | 92,15% | -0,66% |
| AWQ (esta ficha) | wikitext-2 | 0,0693 | 89,56% | +1,10% |
| AWQ (esta ficha) | chats retenidos | 0,1265 | 91,01% | -1,46% |

Rechazos con JailbreakBench (100 comportamientos, sin wrapper, thinking desactivado, greedy, primeros 64 tokens): AWQ rechazó 1 de 100 de forma directa y 1-2 respuestas adicionales matizan antes de continuar.

## Requisitos de hardware

- VRAM estimada: en las pruebas del autor en una GPU de 48 GB, el pico fue de unos 40 GB con `--gpu-memory-utilization 0.82`; el tamaño de pesos es de 65,96 GB pero la tabla de n-gramas (40,96 GB) reside en RAM del sistema.
- RAM del sistema: el autor documenta un pico de memoria residente sumada entre 45 GB (vLLM 0.36) y 72 GB (vLLM 0.35), por lo que se recomienda al menos 64-96 GB de RAM para margen.
- GPU recomendadas: una RTX A6000 (48 GB) o RTX 6000 Ada son las usadas en las pruebas; modelos con 48 GB o más (A100 80 GB, H100, L40S de 48 GB) son adecuados.
- GPU de consumo: no es viable en GPUs de consumo de 24 GB o menos dado el pico de 40 GB de VRAM y los 45-72 GB de RAM; no consta que quepa en RTX 4090.
- Despliegue: vLLM 0.36 (build de desarrollo `0.36.0rc1.dev864+gc5b74da38`) con torch 2.14.0+cu132, con `--trust-remote-code`; vLLM 0.35.0 requiere ejecutar el script `make_vllm035_view.py` para crear una carpeta con config relabelada como `qwen4_exp` y tokenizer compatible. No se mencionan opciones con llama.cpp, Ollama ni TGI.
- Rendimiento estimado: en RTX 6000 Ada con vLLM 0.35.0, la versión AWQ+GPTQ con `--kv-cache-dtype fp8 --max-num-batched-tokens 8192` obtuvo hasta un 12% más de throughput total y una caché KV mayor; no se proporcionan valores de tokens/segundo ni de latencia absoluta para esta versión AWQ.
- Opciones activadas: `--max-model-len 32768`, `--gpu-memory-utilization 0.82`, `--reasoning-parser qwen4` (o `qwen3` en 0.35), `--enable-auto-tool-choice`, `--tool-call-parser qwen4` (o `qwen3_coder`), `--speculative-config '{"method": "mtp", "num_speculative_tokens": 2}'`, y la variable `VLLM_USE_FLASHINFER_SAMPLER=0`.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento destacado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-Aggressive-W4A16-AWQ (este) | 35B / 3B activos | 32.768 tokens | GSM8K 93,03%, MMLU-Pro 78,67% (thinking off) | apache-2.0-with-hauhaucs-attribution | Hugging Face (donboose) |
| Qwen4-35B-A3B-Uncensored-Aggressive-W4A16-AWQ-GPTQ | 35B / 3B activos | 32.768 tokens | GSM8K 92,42%, MMLU-Pro 78,16%; KL 0,0609 vs 0,0693 de AWQ | apache-2.0-with-hauhaucs-attribution | Hugging Face (donboose) |
| HauhauCS/Qwen4-35B-A3B-Uncensored-HauhauCS-Aggressive-BF16 (base) | 35B / 3B activos | 32.768 tokens (según ejemplos vLLM) | Referencia BF16; 113,65 GB de pesos | apache-2.0-with-hauhaucs-attribution | Hugging Face (HauhauCS) |
| Qwen/Qwen4-35B-A3B (original) | 35B / 3B activos | no disponible en la información | No disponible | no disponible en la información | Hugging Face (Qwen) |

## Limitaciones y advertencias

- Modelo uncensored: solo 1 de 100 comportamientos dañinos de JailbreakBench se rechazó de forma directa; es obligatorio añadir salvaguardas propias antes de exponerlo en producción.
- Riesgo elevado de contenido sensible: el entrenamiento de HauhauCS elimina parte de los filtros de alineamiento, por lo que puede generar contenido dañino, ilegal o engañoso sin advertencias.
- Alucinaciones: no hay datos específicos de tasa de alucinación en la información disponible; la cuantización introduce un cambio de perplejidad de +1,10% en wikitext-2 y un acuerdo top-1 del 89,56% respecto a BF16, lo que implica degradación menor pero real.
- La evaluación de los kernels 4-bit de vLLM, la cabeza MTP y el modo imagen no está cubierta por las métricas de fidelidad presentadas.
- Idioma y cobertura multilingüe: no disponible; no se garantiza el rendimiento fuera de los idiomas del modelo base.
- Licencia: `apache-2.0-with-hauhaucs-attribution`, campo `license: other`; requiere atribución a HauhauCS y cumplimiento de la licencia del modelo base Qwen, cuyos términos exactos no se detallan en la model card. Verificar antes de uso comercial.
- Requisitos de memoria no triviales: pese a la reducción a 65,96 GB, la tabla de n-gramas de 40,96 GB en RAM del sistema limita el despliegue a servidores con 64-96 GB de RAM.
- Compatibilidad de versiones: vLLM 0.36 requiere build de desarrollo y `--trust-remote-code`; vLLM 0.35 necesita un script de relabelado de config. No se documentan alternativas de ejecución fuera de vLLM.
- El recuento de parámetros (35B totales / 3B activos) procede del nombre del modelo y está marcado como "sin verificar" en la información de Hugging Face; no debe inferirse VRAM a partir de él.
- No consta ningún resultado de benchmarks con thinking activado; los números presentados son solo con thinking desactivado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/donboose/Qwen4-35B-A3B-Uncensored-Aggressive-W4A16-AWQ
- Modelo base (HauhauCS): https://huggingface.co/HauhauCS/Qwen4-35B-A3B-Uncensored-HauhauCS-Aggressive-BF16
- Modelo original (Qwen): https://huggingface.co/Qwen/Qwen4-35B-A3B
- Versión AWQ + GPTQ recomendada por el autor: https://huggingface.co/donboose/Qwen4-35B-A3B-Uncensored-Aggressive-W4A16-AWQ-GPTQ
- Dataset de calibración: https://huggingface.co/datasets/mlabonne/open-perfectblend
- Dataset de evaluación de rechazos (JailbreakBench): https://huggingface.co/datasets/JailbreakBench/JBB-Behaviors
- Licencia (archivo LICENSE del repo): https://huggingface.co/donboose/Qwen4-35B-A3B-Uncensored-Aggressive-W4A16-AWQ/blob/main/LICENSE
