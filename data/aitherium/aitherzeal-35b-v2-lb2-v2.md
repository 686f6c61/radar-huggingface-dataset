# Aitherium/AitherZeal-35B-v2-LB2-v2

## Resumen

AitherZeal-35B-v2-LB2-v2 es una cuantización sub-1-bit de tipo GGUF del modelo MoE Qwen/Qwen4-35B-A3B, publicada por Aitherium dentro de su familia de modelos Aither. El checkpoint comprime el tronco AitherZeal-35B v2 con la técnica LB2 v2 (cuantización mixta ponderada por importancia, tipo GGUF 150, 0,787 bits por parámetro) hasta un peso total de 5,207 GiB (5.591.492.480 bytes), de los cuales 2,950 GiB corresponden a los pesos de expertos enrutados (32,21B parámetros en 40 capas × 256 expertos). El objetivo declarado es ejecutar un MoE de 35B íntegramente dentro de una pestaña de Chromium con WebGPU en un portátil con GPU de 12 GB.

El modelo está pensado para despliegue en navegador y en el borde: combina el GGUF con streaming por rangos de bytes desde Cloudflare R2 y un esquema de embeddings por capa (PLE) servidos desde ple.a30.services a razón de 1.408 B/token. El autor reporta 20,88 tok/s con PLE en caché (3,31–4,03 tok/s con PLE por WAN) y una paridad exacta de 44/44 tokens en decodificación greedy frente a CUDA nativo (awzeal-core v1.5.0+).

Su relevancia radica en que demuestra una vía práctica para servir un MoE de 35B en entornos sin instalación y con VRAM muy limitada, a costa de una pérdida de calidad apreciable: el propio autor lo sitúa en 53,1 % en AitherBench, frente al 66,7 % de la variante de 128E a 1,75 bpw y el 73,8 % del flagship PTQ1_0-MoTE de 8,81 GiB.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Mezcla de Expertos), derivado de Qwen/Qwen4-35B-A3B: 40 capas × 256 expertos enrutados |
| Parámetros totales | 35B nominales (modelo base); 32,21B en pesos de expertos enrutados; 5.992.756.352 parámetros de pesos completos según metadatos del Hub |
| Parámetros activos | no disponible (el modelo base es A3B, pero la model card no detalla el número de activos tras la cuantización) |
| Longitud de contexto | no disponible (el flagship de la familia declara 1M de contexto, pero esta variante no lo especifica) |
| Tipos de cuantización | Sub-1-bit LB2 v2 (TYPE_LB2_BIN, tipo GGUF 150), 0,787 bpp (0,7866 bpp en expertos enrutados); cuantización mixta ponderada por importancia |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (librería gguf) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen/Qwen4-35B-A3B, un transformer con mezcla de expertos: 40 capas y 256 expertos por capa, con 32,21B parámetros concentrados en los pesos de expertos enrutados. Sobre ese tronco, Aitherium aplica una cuantización post-entrenamiento propia denominada LB2 v2, descrita como "importance-weighted mixed-rank sub-1-bit": asigna distinto rango y precisión según la importancia de cada peso, logrando 0,7866 bits por parámetro en los expertos y un total de 5,207 GiB. El autor menciona además que la familia emplea QAT (quantization-aware training) y matrices de importancia (imatrix), aunque la model card no detalla el procedimiento completo para esta variante concreta.

Una innovación destacable es la separación entre el cuerpo del modelo y los embeddings por capa (PLE, Per-Layer Embedding), que se sirven por streaming a 1.408 bytes por token desde un servicio externo (ple.a30.services) y se combinan con streaming por rangos de bytes desde Cloudflare R2. Esto permite que el cuerpo del modelo quepa en 5,21 GiB de WebGPU mientras los embeddings se resuelven bajo demanda. La decodificación se implementa en el runtime awzeal-core (CUDA) y en una versión WebGPU para navegador, con paridad exacta de tokens greedy entre ambos.

## Capacidades

- Generación de texto conversacional en inglés (pipeline text-generation, tag conversational).
- Razonamiento y conocimiento general, con rendimiento medido de 53,1 % en AitherBench (345 tareas) según el autor.
- Ejecución local en navegador mediante WebGPU, sin instalación de software adicional.
- Streaming de pesos y embeddings desde la nube (Cloudflare R2 y ple.a30.services), lo que permite ejecutar el modelo con una huella local mínima.
- Compatibilidad con endpoints (tag endpoints_compatible), pensada para integrarse en infraestructuras de inferencia existentes.
- No se documentan en la información disponible capacidades de tool calling, agentes, visión, audio ni modo de razonamiento extendido para esta variante concreta.
- Capacidad multilingüe limitada al inglés según el campo language de la model card.

## Casos de uso

- Demostraciones de IA en navegador sin instalación: el modelo se carga en una pestaña de Chromium con WebGPU y streaming desde R2, lo que permite ofrecer un MoE de 35B a usuarios finales sin que instalen nada ni descarguen varios gigabytes de pesos.
- Prototipado rápido de asistentes conversacionales en portátiles con GPU de 12 GB: con 5,21 GiB de huella en WebGPU y 20,88 tok/s con PLE en caché, es viable iterar sobre prompts y flujos conversacionales en máquinas de gama media.
- Educación y divulgación técnica: sirve para explicar en vivo cómo funciona un MoE, la cuantización sub-1-bit y el streaming de pesos, ejecutando el modelo real en el navegador del aula.
- Evaluación de técnicas de cuantización extrema: investigadores pueden comparar la calidad de LB2 v2 (0,787 bpp) frente a variantes de mayor precisión de la misma familia (PTQ1_0 a 1,75 bpw, PTQ1_0-MoTE a 8,81 GiB) usando los mismos benchmarks AitherBench.
- Despliegue en entornos con VRAM muy restringida: cuando no hay GPU dedicada y solo se dispone de un portátil con 12 GB, esta variante es la única de la familia que cabe íntegramente en WebGPU con streaming de PLE.
- Integración en pipelines de inferencia compatibles con endpoints: el tag endpoints_compatible sugiere que puede servirse a través de APIs estándar para aplicaciones que necesiten un modelo local de bajo consumo de memoria.
- Pruebas de paridad numérica entre backends: la paridad 44/44 en decodificación greedy frente a CUDA lo convierte en una referencia útil para validar implementaciones WebGPU de kernels de atención y MoE.

## Benchmarks y rendimiento

| Benchmark / métrica | Resultado | Notas |
|---|---|---|
| AitherBench (345 tareas) | 53,1 % | Según el autor; la variante 128E obtiene 66,7 % y el flagship PTQ1_0-MoTE 73,8 % |
| Decodificación en Chromium WebGPU | 20,88 tok/s | Con PLE en caché, GPU de portátil de 12 GB |
| Decodificación con PLE por WAN | 3,31–4,03 tok/s | Streaming remoto de embeddings |
| Paridad greedy frente a CUDA (awzeal-core v1.5.0+) | 44/44 (100 %) | Coincidencia exacta de tokens |
| Bits por parámetro | 0,787 bpp (0,7866 en expertos) | Tipo GGUF 150 (TYPE_LB2_BIN) |

No se han publicado en la información disponible resultados de benchmarks estándar como MMLU, HumanEval o GSM8K para esta variante.

## Requisitos de hardware

- VRAM estimada para inferencia: 5,21 GiB para el cuerpo del modelo en WebGPU; el esquema completo con PLE en memoria requiere aproximadamente 18,61 GiB según la tabla de la familia (dato correspondiente a la variante 128E, no confirmado para LB2 v2).
- GPU recomendadas: el autor valida el funcionamiento en una GPU de portátil de 12 GB con Chromium WebGPU; no se especifican modelos concretos de GPU para esta variante.
- Cabe en GPU de consumo: sí, en GPU de portátil de 12 GB mediante WebGPU; el flagship de la familia reporta 148–179 tok/s en RTX 5090, pero para LB2 v2 no hay datos de GPU de escritorio.
- Opciones de despliegue: navegador Chromium con WebGPU, runtime awzeal-core (CUDA, v1.5.0+), streaming desde Cloudflare R2 y ple.a30.services; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI para el tipo GGUF 150.
- Latencia y throughput: 20,88 tok/s con PLE en caché; 3,31–4,03 tok/s con PLE por WAN. No se reporta TTFT para esta variante.

## Comparativa con modelos similares

| Modelo | Parámetros | Huella | Contexto | Rendimiento | Licencia |
|---|---|---|---|---|---|
| AitherZeal-35B-v2-LB2-v2 (esta ficha) | 35B MoE (base) | 5,21 GiB WebGPU + 1,4 KB/tok PLE | no disponible | 53,1 % AitherBench; 20,88 tok/s WebGPU | Apache-2.0 |
| AitherZeal-35B-v2-128E | 35B MoE (base) | 5,49 GiB GPU (18,61 GiB con PLE) | no disponible | 66,7 % AitherBench; 55–73 tok/s RTX 5070 Laptop | Apache-2.0 |
| AitherZeal-35B-v2-PTQ1_0-MoTE | 35B MoE (base) | 8,81 GiB GPU (21,93 GiB con PLE) | 1M | 73,8 % AitherBench; 148–179 tok/s RTX 5090 | Apache-2.0 |
| Qwen/Qwen4-35B-A3B (base) | 35B MoE | no disponible | no disponible | no disponible en la información | Apache-2.0 |

La comparativa muestra el compromiso de la familia: LB2 v2 reduce la huella a 5,21 GiB y habilita el navegador, pero pierde 13,6 puntos de AitherBench frente a la variante 128E a prácticamente la misma VRAM, y 20,7 puntos frente al flagship PTQ1_0-MoTE.

## Limitaciones y advertencias

- Pérdida de calidad significativa: 53,1 % en AitherBench frente al 66,7 % de la variante 128E; el propio autor recomienda la 128E para GPU de 12 GB y el flagship para estaciones de trabajo.
- La cuantización sub-1-bit (0,787 bpp) es agresiva y puede degradar el razonamiento y la fidelidad factual en tareas fuera del benchmark del autor.
- Riesgo de alucinación: no hay datos publicados de evaluación de fidelidad ni de tasas de alucinación para esta variante.
- Idiomas: solo inglés según la model card; no se garantiza un rendimiento aceptable en castellano u otros idiomas.
- Dependencia de servicios externos: el streaming de pesos desde Cloudflare R2 y de embeddings PLE desde ple.a30.services implica que la inferencia depende de la red; sin conexión, el modelo no puede ejecutarse completo.
- Compatibilidad de formato: el tipo GGUF 150 (TYPE_LB2_BIN) es una extensión propietaria; no se documenta soporte en llama.cpp, vLLM, Ollama ni TGI, por lo que el despliegue queda ligado a los runtimes de Aitherium.
- Longitud de contexto no especificada para esta variante; no debe asumirse el 1M del flagship.
- Licencia Apache-2.0: permite uso comercial, pero el modelo base y las dependencias de runtime deben verificarse por separado.
- Los datos de rendimiento proceden del autor y no se han contrastado con evaluaciones independientes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Aitherium/AitherZeal-35B-v2-LB2-v2
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Flagship de la familia: https://huggingface.co/Aitherium/AitherZeal-35B-v2-PTQ1_0-MoTE
- Variante 128E (release en GitHub): https://github.com/Aitherium/aitherkvcache/releases/tag/aitherzeal-35b-v2-128e-ptq1-mote
- Runtime CUDA awzeal-core: https://github.com/Aitherium/awzeal-core
- Servicio de streaming PLE: https://ple.a30.services
- Variante 4B para navegador y borde: https://huggingface.co/Aitherium/AitherBits-4B-v2-PTQ1_0
