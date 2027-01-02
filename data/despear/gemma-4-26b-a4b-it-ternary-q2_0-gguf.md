# DESpear/Gemma-4-26B-A4B-it-Ternary-Q2_0-GGUF

## Resumen

Gemma-4-26B-A4B-it Ternary Q2_0 es una cuantización ternary de 1,58 bits del modelo Google Gemma-4-26B-A4B-it, publicada por el usuario DESpear como artefacto reproducible para probar el soporte de `prism.hadamard` en la arquitectura `gemma4` de `llama.cpp`. Se distribuye en formato GGUF y combina expertos enrutados cuantizados a ternary con el resto de componentes (atención, routers, embeddings y capa core) preservados en BF16, lo que reduce el tamaño del repositorio a 11,3 GB frente a los más de 50 GB de pesos en BF16 del modelo base.

El modelo base es un Mixture of Experts de 26B parámetros totales con aproximadamente 4B parámetros activos por token (designación A4B), pero esta publicación se centra en la compresión agresiva del 87,2% de los parámetros (los expertos enrutados, 22,84B) mediante cuantización ternary bajo una base ortonormal de Walsh-Hadamard, con calibración Hadamard-64 OBS-GPTQ y KL-QAT. Resulta relevante porque demuestra que es posible reducir drásticamente el peso en disco manteniendo un rendimiento razonable en benchmarks públicos, y porque sirve como referencia técnica reproducida para desarrolladores que trabajan con cuantización hadamard en llama.cpp.

La licencia declarada es Apache 2.0, los pesos están en formato GGUF compatible con llama.cpp y el autor ha documentado números de verificación en una NVIDIA RTX 3090 (24 GiB).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) tipo transformer; cuantización ternary con transformación Walsh-Hadamard |
| Parametros totales | 25.233.142.046 (~25,2B; el nombre comercial indica 26B) |
| Parametros activos | no disponible (la designación A4B sugiere ~4B activos, no confirmado en la ficha) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Ternary Q2_0 (GGML_TYPE_Q2_0, QK2_0=64); expertos enrutados a 1,58 bits; core/atención/routers/embeddings en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |
| Tamaño del repositorio | 11,3 GB (~10,8 GB en disco) |
| Modelo base | google/gemma-4-26B-A4B-it |

## Arquitectura y entrenamiento

El modelo base Gemma-4-26B-A4B-it es un Mixture of Experts con 25,2B parámetros totales. Esta publicación cuantiza únicamente los expertos enrutados (22,84B parámetros, 87,2% del total) a 1,58 bits ternary (`GGML_TYPE_Q2_0`, bloque QK2_0=64) tras aplicar una transformación ortogonal de Walsh-Hadamard de bloque 64 (`prism.hadamard` v1, `block_size=64`, `sign_mode=identity`). El resto de componentes —capa core, atención, routers y embeddings— se mantienen a precisión completa en BF16.

El proceso de cuantización descrito por el autor combina calibración Hadamard-64 OBS-GPTQ con un ajuste quirúrgico KL-QAT (quantization-aware training guiado por divergencia KL). No se proporcionan detalles sobre los datos de entrenamiento del modelo base, número de tokens, composición del dataset ni si se aplicó RLHF o DPO. Tampoco se documentan innovaciones adicionales más allá de la transformada Hadamard y la compresión ternary orientada al kernel `prism.hadamard` de llama.cpp.

## Capacidades

- Generación de texto conversacional (pipeline: conversational).
- Razonamiento y matemáticas: los benchmarks publicados incluyen GSM8K (90%), ARC-Challenge (96%) y MMLU-Pro STEM (78,3%).
- Generación de código: HumanEval (94%).
- Compatible con endpoints (tag `endpoints_compatible`).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Capacidades especiales (thinking mode, visión, audio): no disponible.

## Casos de uso

- Evaluación de la cuantización ternary y del kernel `prism.hadamard`: el artefacto se publica explícitamente como test reproducible para verificar el soporte de `gemma4` en `prism.hadamard` de llama.cpp. Se usaría en una RTX 3090 o similar para reproducir las métricas publicadas y validar regresiones en PRs.
- Despliegue local en GPU de consumo con 24 GiB: con ~10,8 GB en disco y BF16 solo en el core, el modelo cabe con holgura en tarjetas de consumo de gama alta (RTX 3090, 4090) y permite ejecutar un MoE de 26B sin cuantizar el core, lo que preserva la calidad de atención y routers.
- Prototipos de razonamiento y matemáticas con presupuesto de VRAM reducido: GSM8K al 90% y ARC-Challenge al 96% lo hacen viable para prototipos internos de resolución de problemas donde no se requiere el modelo completo en BF16.
- Generación asistida de código en entornos de investigación: HumanEval al 94% con un peso desplegable en una sola GPU doméstica lo hace útil para validación rápida de completaciones y tests.
- Inferencia con llama.cpp/Ollama en servidores sin GPUs de 80 GB: al ser GGUF compatible con llama.cpp, puede integrarse en scripts de batch o herramientas CLI donde el objetivo es maximizar throughput (según el autor, ~4.194 t/s en pp512 y ~115,5 t/s en tg128 en RTX 3090).
- Benchmarking comparativo de estrategias de cuantización: sirve como referencia reproducible para comparar ternary Q2_0 con técnicas Hadamard frente a cuantizaciones convencionales (Q4_0, Q4_K_M) en el mismo modelo base.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card (llama.cpp con `LLM_ARCH_GEMMA4` habilitado en `prism.hadamard`, RTX 3090):

| Benchmark | Resultado |
|---|---|
| ARC-Challenge | 96% |
| GSM8K | 90% |
| MMLU-Pro STEM | 78,3% |
| HumanEval | 94% |
| pp512 (throughput prompt) | ~4.194 t/s |
| tg128 (throughput generación) | ~115,5 t/s |

No se han publicado en la información disponible resultados comparativos directos frente al modelo base en BF16 ni frente a otras cuantizaciones del mismo. No se inventan números adicionales.

## Requisitos de hardware

- Tamaño en disco: ~10,8 GB (repositorio 11,3 GB). VRAM estimada para inferencia: aproximadamente entre 12 GB y 14 GB considerando pesos más KV cache, aunque la ficha no aporta cifras explícitas.
- GPU recomendadas: NVIDIA RTX 3090 (verificado por el autor, ~4.194 t/s en pp512 y ~115,5 t/s en tg128); RTX 4090 por VRAM y arquitectura tabla de consumo; A100/H100 si se busca mayor ancho de banda de memoria.
- Cabe en consumer GPU: sí, previsiblemente en RTX 3090/4090 y GPUs con 16-24 GB; no confirmado para GPUs de 8-12 GB.
- Opciones de despliegue: llama.cpp (formato GGUF y soporte `gemma4` en `prism.hadamard`); no se documenta soporte explícito de vLLM, TGI, Ollama ni otros motores.
- Latencia y throughput: cifras publicadas por el autor en RTX 3090: pp512 ~4.194 t/s, tg128 ~115,5 t/s.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| DESpear/Gemma-4-26B-A4B-it-Ternary-Q2_0-GGUF (este) | 25,2B totales (~4B activos presumibles) | no disponible | Apache 2.0 | GGUF, llama.cpp | 1,58 bits en expertos; core BF16; 11,3 GB |
| google/gemma-4-26B-A4B-it (base) | 25,2B totales | no disponible | no disponible en la ficha | Hugging Face | Pesos sin cuantizar; referencia de calidad |
| Cuantizaciones GGUF convencionales de Gemma-4-26B-A4B-it (Q4_K_M, Q5_K_M) | 25,2B totales | no disponible | depende del autor | Hugging Face | No hay datos en esta ficha para comparar rendimiento |

No se dispone en la información proporcionada de comparativas con otros modelos de la misma categoría (MoE de ~25B u otras cuantizaciones del mismo base), por lo que los resultados comparativos deben considerarse "no disponible".

## Limitaciones y advertencias

- Cuantización ternary agresiva (1,58 bits) en el 87,2% de los parámetros: aunque el autor reporta benchmarks razonables, es esperable cierta pérdida de calidad respecto al modelo base en BF16; no se documenta la magnitud de esa pérdida.
- Licencia: Apache 2.0 declarada en el repositorio, pero la licencia del modelo base (`google/gemma-4-26B-A4B-it`) no se detalla en la información proporcionada; conviene revisar los términos del modelo base antes de uso comercial.
- Idiomas soportados no documentados: no se puede asumir cobertura multilingüe.
- Contexto máximo no documentado: no se puede planificar el uso con ventanas largas sin verificar en el modelo base.
- Riesgo de alucinación: no evaluado en la ficha publicada.
- Soporte de tool calling, agentes y pipelines multi-paso no documentado.
- Repositorio recién creado (0 descargas, 0 likes) y sin pipeline definido: la procedencia técnica depende del autor individual DESpear y no de un equipo consolidado.
- Dependencia de una rama o PR específico de llama.cpp (`prism.hadamard` en `LLM_ARCH_GEMMA4`): el modelo puede no cargar en versiones estándar de llama.cpp ni en otros motores sin soporte de Q2_0 hadamard.
- Sesgos: no documentados.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/DESpear/Gemma-4-26B-A4B-it-Ternary-Q2_0-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Repositorio llama.cpp (referenciado por el autor): https://github.com/ggml-org/llama.cpp
- No se han proporcionado más enlaces (papers, blogs, demos) en la información disponible.
