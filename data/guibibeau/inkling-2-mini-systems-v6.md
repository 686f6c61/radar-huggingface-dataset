# guibibeau/Inkling-2-Mini-Systems-v6

## Resumen

Inkling-2-Mini-Systems-v6 es un ajuste fino (fine-tune) de un modelo de lenguaje de 26.388 millones de parámetros orientado a razonamiento técnico, especializado en generación de kernels CUDA/Triton para GPUs Blackwell (SM120), ingeniería de software y auditoría de seguridad defensiva. Lo desarrolla el autor independiente `guibibeau` y se publica bajo licencia Apache 2.0. El modelo se distribuye en formato safetensors de 8 bits (modelopt) y ocupa 20,2 GB en el repositorio de Hugging Face.

El modelo se entrena sobre una única GPU NVIDIA RTX PRO 6000 Blackwell (98 GB) mediante una pipeline de dos etapas: primero un Rejection Fine-Tuning (RFT) multi-dominio con cadenas de razonamiento largas, y después un SimPO verificado por ejecución. La propuesta es relevante porque combina razonamiento de largo alcance con verificación ejecutable del código generado, algo poco habitual en modelos de este tamaño.

La ficha se basa únicamente en la información pública disponible en Hugging Face. No se han publicado datos sobre la arquitectura base subyacente, los idiomas soportados ni la composición completa del dataset de preentrenamiento, por lo que varios campos figuran como "no disponible".

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (base no especificada); adaptadores LoRA BF16 con `r_attn=64`, `r_moe=0`, `r_ctrl=0` |
| Parámetros totales | 26.388.646.440 (26,4 B) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (las trazas de entrenamiento se truncan a 10.240 tokens; se mencionan timeouts con >16k tokens) |
| Tipos de cuantización | Pesos publicados en 8 bits (modelopt); adaptadores en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de una base no especificada en la model card y se ajusta mediante LoRA de bajo rango sobre las capas de atención (`r_attn=64`, 41,0 M de parámetros BF16), sin tocar los expertos MoE ni los controladores de bucle del modelo original. El entrenamiento se ejecuta en una sola NVIDIA RTX PRO 6000 Blackwell SM120 de 98 GB con un pico de 88,0 GB de VRAM en la segunda etapa, y la fusión de los adaptadores se hace de forma "lossless" en BF16 (14,9 s en la etapa 1, 19,1 s en la etapa 2).

La etapa 1 es un Rejection Fine-Tuning multi-dominio sobre 1.035 trazas verificadas de cadena de razonamiento larga (≤10.240 tokens), con una mezcla aproximada del 29 % de kernels GPU, 30 % de SWE con reparaciones de 2/3 turnos, 30 % de ciberseguridad defensiva y 11 % de LiveCodeBench v5 disjunto. Se usa un learning rate de 2,5e-5 con decaimiento coseno y la `val_loss` baja de 0,2316 a 0,1911. La etapa 2 aplica SimPO híbrido con SFT verificado por ejecución sobre 185 pares (rápido/pasa frente a lento/falla), usando retropropagación secuencial de regla de la cadena sin copia del modelo de referencia.

## Capacidades

- Generación de código CUDA y Triton para GPUs Blackwell (SM120), incluyendo kernels verificados por ejecución.
- Razonamiento matemático de competición (evaluado en AIME 2025).
- Ingeniería de software multi-archivo con reparaciones iterativas (Python 3.14, C++20 con ASan+UBSan, Node 24).
- Auditoría de seguridad defensiva multi-archivo con reparaciones de 2/3 turnos.
- Generación de código general (evaluado en LiveCodeBench v6).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: parcial, vía cadenas de razonamiento largas (long-CoT) y reparaciones multi-turno.
- Capacidades multilingües: no disponible.
- Capacidades especiales: modo de razonamiento largo (long-CoT); no se mencionan visión ni audio.

## Casos de uso

- Generación de kernels CUDA/Triton para GPUs Blackwell: el modelo produce kernels optimizados para SM120 y se ha entrenado con verificación de ejecución, por lo que es adecuado para prototipar primitivas de cómputo en entornos con RTX PRO 6000.
- Auditoría de seguridad defensiva multi-archivo: puede revisar repositorios de 3 archivos y proponer reparaciones en 2/3 turnos, útil en pipelines de revisión de código de seguridad.
- Reparación automática de código en producción: soporta reparaciones multi-turno en Python 3.14, C++20 con ASan+UBSan y Node 24, lo que encaja en flujos de CI/CD que requieran parcheo iterativo.
- Razonamiento matemático asistido: sus resultados en AIME 2025 (76,7 %) lo hacen útil para tutoría o verificación de soluciones matemáticas de competición.
- Generación de código general: con un 52,6 % en LiveCodeBench v6, sirve para tareas de programación de dificultad media en asistentes de IDE.
- Optimización de kernels existentes: la evaluación KernelBench-Verified (L1/L2/L3) permite usarlo para reescribir kernels y medir speedup frente a implementaciones de referencia.
- Investigación en RLHF/SimPO: la pipeline de entrenamiento documentada (RFT + SimPO verificado) sirve como referencia reproducible para ajustes de bajo rango en una sola GPU.

## Benchmarks y rendimiento

Resultados publicados en la model card (evaluación de una sola semilla; `AIME 2025` n=30, `3-File` n=25, `KBV L3` n=50):

| Benchmark | Base | v5 | v6 (esta versión) |
|---|---|---|---|
| 3-File Long-Horizon Defensive Cyber (p@1/2/3) | 56 / 72 / 80 % | 60 / 80 / 88 % | 68 / 88 / 88 % |
| 3-File Long-Horizon SWE (p@1/2/3) | 52 / 68 / 72 % | 60 / 72 / 76 % | 60 / 80 / 80 % |
| AIME 2025 (eff=0.9) | 70,0 % (21/30) | 76,7 % (23/30) | 76,7 % (23/30) |
| KernelBench-Verified L1 (comp / 4-dist / f1 / geomean) | 95 % / 70 % / 36 % / 0,998x | 95 % / 68 % / 40 % / 1,065x | 98 % / 72 % / 35 % / 0,883x |
| KernelBench-Verified L2 (comp / 4-dist / f1 / geomean) | 88 % / 65 % / 40 % / 0,938x | 94 % / 68 % / 48 % / 0,952x | 94 % / 68 % / 48 % / 0,977x |
| KernelBench-Verified L3 (comp / 4-dist / f1 / geomean) | 76 % / 58 % / 20 % / 0,652x | 86 % / 68 % / 34 % / 0,799x | 86 % / 60 % / 34 % / 0,813x |
| LiveCodeBench v6 | 53,7 % | 54,9 % (Hard 23,8 %) | 52,6 % |
| Held-Out SWE (Py 3.14 / C++20) | 45,2 % / 56,0 % | 44,0 % / 58,3 % | 44,0 % / 52,4 % |
| Held-Out Defensive Cyber (Py / C++20 / Node) | 50,0 % / 61,7 % | 51,7 % / 60,0 % | 48,3 % / 58,3 % |

El propio autor advierte de regresiones de v6 frente a la base en KernelBench L1 geomean (0,883x vs 0,998x), en Held-Out SWE/Cyber (por timeouts vacíos de >16k tokens) y en LiveCodeBench v6 (52,6 % vs 53,7 %).

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 20,2 GB en 8 bits, por lo que se necesitan al menos ~22-24 GB de VRAM para cargar los pesos publicados; en BF16 serían ~53 GB.
- GPU recomendadas: NVIDIA RTX PRO 6000 Blackwell (98 GB) es el hardware de entrenamiento; para inferencia en 8 bits caben GPUs de 24 GB o más (RTX 4090, RTX 3090, A10G, L4 de 24 GB).
- Cabe en GPU consumer: sí, en RTX 4090/3090 de 24 GB con cuantización de 8 bits; en 16 GB requeriría cuantización adicional no publicada.
- Opciones de despliegue: no se especifican en la model card; por formato safetensors son viables vLLM, TGI o transformers. No hay GGUF publicado, así que llama.cpp/Ollama requerirían conversión propia.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de comparativas directas publicadas en la información proporcionada. Como referencia de categoría, se puede contrastar con modelos de tamaño similar, aunque sin datos de rendimiento comparables en los mismos benchmarks:

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Inkling-2-Mini-Systems-v6 | 26,4 B | no disponible | Apache 2.0 | Hugging Face |
| Modelos de ~27B de propósito general | ~27 B | variable | variable | Hugging Face |
| Modelos especializados en código de ~30B | ~30 B | variable | variable | Hugging Face |

No se han publicado comparativas cruzadas con otros modelos en la información disponible.

## Limitaciones y advertencias

- Regresiones documentadas por el autor: peor geomean en KernelBench L1 (0,883x), caída en LiveCodeBench v6 (52,6 % vs 53,7 %) y descensos en Held-Out SWE/Cyber por timeouts vacíos con más de 16k tokens.
- Evaluaciones de una sola semilla (n=25-50), por lo que la varianza estadística es alta y los números deben interpretarse con cautela.
- Riesgo de alucinación no cuantificado; el modelo está entrenado con verificación por ejecución, pero no se documentan tasas de error fuera de los benchmarks.
- Sesgos conocidos: no documentados.
- Limitaciones de contexto: no se especifica la ventana nativa; las trazas de entrenamiento se truncan a 10.240 tokens y se observan timeouts por encima de 16k.
- Idiomas soportados: no disponibles; el entrenamiento se centra en código y razonamiento técnico en inglés.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantías sobre los datos de entrenamiento de la base subyacente.
- Es un ajuste de bajo rango: no se modifican los expertos MoE ni los controladores del modelo base, por lo que las capacidades fuera del dominio técnico dependen enteramente de la base.
- El autor recomienda una versión posterior (v8) para un checkpoint más equilibrado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/guibibeau/Inkling-2-Mini-Systems-v6
- Versión anterior v5: https://huggingface.co/guibibeau/Inkling-2-Mini-Systems-v5
- Versión posterior v8: https://huggingface.co/guibibeau/Inkling-2-Mini-Systems-v8
- Dataset de kernels verificados: https://huggingface.co/datasets/guibibeau/blackwell-m5-verified-kernels
- Dataset de código SWE/cyber verificado: https://huggingface.co/datasets/guibibeau/verified-swe-cyber-code
