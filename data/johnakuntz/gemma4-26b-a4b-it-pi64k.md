# JohnAKuntz/Gemma4-26B-A4B-it-PI64K

## Resumen

Gemma4-26B-A4B-it-PI64K es una cuantización GGUF de precisión mixta del modelo `google/gemma-4-26B-A4B-it`, publicada por el usuario JohnAKuntz. Se trata de una compilación orientada a un objetivo muy concreto: ejecutar el modelo completo, con su torre de visión y su ventana de contexto de 65.536 tokens, en una Raspberry Pi 5 de 16 GB que además corre un escritorio Debian completo. Para lograrlo, el autor aplica una asignación de bits guiada por una matriz de importancia (imatrix) en la que los expertos enrutados absorben la mayor parte de la compresión mientras la atención, el embedding y el experto compartido se mantienen en precisión alta.

El modelo base es un transformer de mezcla de expertos (MoE) de 25.233 millones de parámetros totales, con aproximadamente 4.000 millones de parámetros activos por token (según la nomenclatura A4B del nombre). El resultado es un archivo de pesos de 11,16 GiB a 3,80 bits por peso (bpw) medidos, más un proyector visual de 0,75 GiB en Q8_0. La licencia es Apache 2.0.

La relevancia de esta ficha es doble: por un lado, documenta un caso extremo de optimización de memoria para hardware de gama muy baja; por otro, sirve como referencia técnica de cómo estructurar cuantizaciones mixtas en arquitecturas MoE con restricciones de bloques de cuantización. El repositorio sustituye a una compilación anterior solo de texto con el mismo objetivo de placa y contexto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de mezcla de expertos (MoE) con torre de visión, según el modelo base google/gemma-4-26B-A4B-it |
| Parametros totales | 25.233.142.046 (25,23 B) |
| Parametros activos | Aproximadamente 4 B por token (según la nomenclatura A4B del nombre; no se detalla el reparto exacto en la información disponible) |
| Longitud de contexto | 65.536 tokens en esta compilación; el modelo base soporta 262.144 |
| Tipos de cuantizacion | Mezcla: IQ3_XXS, IQ2_S, IQ4_NL, Q6_K, Q8_0 y F32 (detalle por clase de tensor más abajo) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp / Ollama) |

Detalle de tipos por clase de tensor, según la model card:

| Clase | Tensores | Tipo | Parámetros | GiB | bpw |
|---|---:|---|---:|---:|---:|
| Expertos enrutados · `ffn_gate_up_exps` (24 capas) | 24 | IQ3_XXS | 12,17 B | 4,34 | 3,06 |
| Expertos enrutados · `ffn_gate_up_exps` (6 capas de menor importancia) | 6 | IQ2_S | 3,04 B | 0,91 | 2,56 |
| Expertos enrutados · `ffn_down_exps` (las 30) | 30 | IQ4_NL | 7,61 B | 3,99 | 4,50 |
| Atención q/k/v/o + gate/up compartido | 145 | Q6_K | 1,47 B | 1,68 | 6,56 |
| Embedding de tokens (atado a la cabeza de salida) | 1 | Q6_K | 0,74 B | 0,56 | 6,56 |
| `ffn_down` compartido (ancho 2112, Q6_K ilegal) | 30 | Q8_0 | 0,18 B | 0,18 | 8,50 |
| Normas, router, escalas | — | F32 | 0,01 B | 0,04 | — |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con atención, experto compartido denso y expertos enrutados. La model card desglosa el reparto de parámetros del modelo de texto: los expertos enrutados (`ffn_gate_up_exps` y `ffn_down_exps`) concentran 22,84 B (90,5 %), la atención q/k/v/o suma 1,11 B (4,4 %), el embedding de tokens atado a la cabeza de salida aporta 0,74 B (2,9 %), el experto compartido denso 0,54 B (2,1 %) y el router con las normas 0,01 B. Este desglose es clave para entender la estrategia de cuantización.

El proceso de cuantización parte del GGUF oficial Q8_0 de `ggml-org` (26,86 GB) y se re-cuantiza con `--allow-requantize`. La matriz de importancia utilizada es la publicada por bartowski (`imatrix.gguf`), con `imatrix.chunk_count = 822`, 420.000 tokens de calibración y cobertura de las 60 tensores de expertos, la atención y el FFN compartido; el `token_embd` queda fuera porque se mantiene en Q6_K o superior. La asignación de bits sigue un esquema de water-fill: cada tensor `ffn_gate_up_exps` arranca en IQ2_XXS y se promociona un nivel cada vez, en orden de importancia por tensor según la imatrix, mientras el presupuesto de bytes lo permita. No se trata de un esquema top-k-first.

Dos restricciones estructurales condicionan el resultado. Por un lado, `ffn_down_exps` tiene ancho 704 (22 × 32), y los cuantizadores K e IQ operan en bloques de 256 elementos, por lo que esos 30 tensores quedan fijados a un tipo de bloque 32; IQ4_NL (4,5 bpw) es la mejor opción legal y reserva 4,28 GB del archivo antes de asignar un solo bit a los expertos. Por otro lado, `ffn_gate_up_exps` tiene ancho 2816 (11 × 256), lo que le permite recorrer toda la escala IQ y concentrar ahí la libertad de asignación. Treinta tensores cayeron a Q8_0 por la restricción del `ffn_down` compartido de ancho 2112; ningún tensor de expertos quedó fuera de la escala prevista.

No se detalla en la información disponible el volumen de tokens de entrenamiento del modelo base, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto conversacional e instructivo (`-it` en el nombre del modelo base).
- Entrada de imagen junto con texto (pipeline `image-text-to-text`), con torre de visión preservada mediante el proyector oficial en Q8_0.
- Razonamiento multi-turno y conversacional.
- Capacidad de contexto largo: 65.536 tokens en esta compilación, con el modelo base soportando hasta 262.144.
- Mezcla de expertos con experto compartido denso siempre activo, lo que permite activar solo una fracción de los parámetros por token.
- Ejecución en llama.cpp y Ollama (etiquetas del repositorio).
- Compatibilidad con endpoints (etiqueta `endpoints_compatible`).
- Capacidades de tool calling, function calling y agentes: no disponibles en la información proporcionada para esta compilación.

## Casos de uso

- Despliegue en Raspberry Pi 5 de 16 GB con escritorio: el caso de uso declarado por el autor. El modelo se ejecuta con el proyector visual cargado y un pico de RSS de 12,82 GiB, dejando unos 2,8 GiB para Debian, un escritorio tipo GNOME y la aplicación Hermes. Adecuado para prototipos de asistente local con entrada de imagen en hardware de bajo consumo.
- Asistente local con entrada de imagen en entornos sin GPU: la torre de visión en Q8_0 (0,75 GiB) permite procesar imágenes junto a texto en un equipo de 16 GB, sin acelerador dedicado.
- Procesamiento de documentos largos en local: la ventana de 65.536 tokens permite resumir o analizar contratos, informes o hilos de conversación extensos en una sola pasada, con caché KV de 520 MiB (no SWA) más 101,56 MiB (SWA) en la configuración medida.
- Evaluación de cuantizaciones mixtas en arquitecturas MoE: el repositorio documenta el reparto de bits por clase de tensor y las restricciones de ancho, lo que lo convierte en referencia para quien diseñe sus propias compilaciones GGUF.
- Experimentación educativa con modelos MoE de 25 B en hardware de gama baja: útil para docencia o investigación aplicada donde el presupuesto de hardware es limitado.
- Pruebas de concepto de asistentes conversacionales multilingües en inglés: el modelo declara soporte solo para inglés, por lo que encaja en productos o demos dirigidos a ese idioma.
- Inferencia por CPU en servidores sin GPU: al ser un GGUF optimizado para llama.cpp, puede ejecutarse en nodos CPU, aunque el prefill de prompts largos es lento (véase la sección de rendimiento).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

La model card sí aporta mediciones de memoria y velocidad de prefill, que se recogen a continuación:

| Configuración | Pico de memoria (VmHWM) |
|---|---:|
| Solo texto, `-ub 256` | 12,32 GiB |
| Solo texto, `-ub 128` | 11,91 GiB |
| Con proyector, tras codificar imagen, `-ub 128` | 12,82 GiB |

| Métrica | Valor |
|---|---|
| Pesos de texto | 11,16 GiB (11.980.674.816 bytes), 3,80 bpw medidos, 658 tensores |
| Proyector visual | 0,75 GiB (Q8_0) |
| Caché KV no SWA (65.536 celdas, 5 capas) | 520,00 MiB (K q8_0: 340,00 MiB; V q4_0: 180,00 MiB) |
| Caché KV SWA (1.280 celdas, 25 capas) | 101,56 MiB (K q8_0: 66,41 MiB; V q4_0: 35,16 MiB) |
| Búfer de cómputo CPU | 42,44 MiB |
| Búfer de cómputo mtmd | 71,19 MiB |
| Prefill de prompt de 16.483 tokens (host x86 de 4 núcleos) | ~14 tok/s (≈19 minutos) |

## Requisitos de hardware

- VRAM/RAM estimada: 12,82 GiB de pico con proyector e imagen procesada; 11,91 GiB solo texto con `-ub 128`. En una placa con 15,6 GiB utilizables quedan unos 2,8 GiB para el sistema operativo y aplicaciones.
- GPU recomendadas: no se especifican en la información proporcionada. El diseño está orientado a CPU (Raspberry Pi 5, Cortex-A76) y a un host x86 de 4 núcleos para la construcción.
- ¿Cabe en GPU de consumo? No se indica; el foco declarado es CPU y placas de 16 GB. La viabilidad en GPUs de consumo no está documentada.
- Opciones de despliegue: llama.cpp (build 1.1.0-dev, commit `1697369` citado) y Ollama. La etiqueta `endpoints_compatible` sugiere compatibilidad con endpoints.
- Ajustes de memoria disponibles: `--cache-type-k q4_0` reduce 0,18 GiB; `-c 49152` reduce 0,13 GiB; `-ub 128` ahorra 0,41 GiB frente a `-ub 256` a costa de velocidad de prefill en prompts cortos.
- Latencia y throughput: prefill de ~14 tok/s en un prompt de 16.483 tokens sobre host x86 de 4 núcleos (≈19 minutos). La velocidad de decodificación no está disponible. El autor advierte que los núcleos Cortex-A76 de la Pi 5 son varias veces más lentos por cloc que el host de construcción.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Gemma4-26B-A4B-it-PI64K (esta ficha) | 25,23 B totales, ~4 B activos | 65.536 (base: 262.144) | Apache 2.0 | GGUF mixto (3,80 bpw) | Optimizado para Raspberry Pi 5 de 16 GB con visión |
| google/gemma-4-26B-A4B-it (base) | 25,23 B totales, ~4 B activos | 262.144 | Apache 2.0 | Safetensors (bf16) | Modelo original sin cuantizar; requiere hardware muy superior |
| Cuantización uniforme 4 bits del mismo base | 25,23 B totales | 65.536 | Apache 2.0 | GGUF | 14,6 GB de pesos, pico cercano a 19 GiB con proyector; no cabe en 16 GB |
| Cuantización uniforme 3 bits del mismo base | 25,23 B totales | 65.536 | Apache 2.0 | GGUF | Cabe en 16 GB pero gasta precisión en atención y embedding |

No se dispone de datos de benchmarks comparativos entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Idiomas: el modelo declara únicamente inglés; no se garantiza un rendimiento adecuado en castellano u otros idiomas.
- Contexto reducido: esta compilación limita la ventana a 65.536 tokens frente a los 262.144 del modelo base; usos que requieran el contexto completo deben recurrir al modelo original.
- Prefill lento: un prompt de 16.483 tokens tarda unos 19 minutos en un host x86 de 4 núcleos; en Raspberry Pi 5 será sustancialmente más lento. No es apto para cargas interactivas con prompts largos.
- Presupuesto de memoria muy ajustado: 12,82 GiB de pico dejan poco margen en una placa de 16 GB; un escritorio más pesado puede requerir reducir contexto o cambiar el tipo de caché K.
- Pérdida de precisión por cuantización: los expertos enrutados se comprimen a IQ2_S e IQ3_XXS en varias capas, lo que puede degradar la calidad frente al modelo base en tareas sensibles; no se han publicado evaluaciones de calidad en la información disponible.
- Riesgo de alucinación: inherente a los modelos de lenguaje; no hay evaluación específica para esta compilación.
- Sesgos: no documentados en la información proporcionada; deben asumirse los del modelo base.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las condiciones del modelo base `google/gemma-4-26B-A4B-it` y de la imatrix de terceros utilizada en la calibración.
- Repositorio con muy poca tracción: 708 descargas y 0 likes en el momento de la consulta; no es una compilación mantenida por el equipo de Google ni por ggml-org.
- Dependencia de una build concreta de llama.cpp (1.1.0-dev, commit `1697369`) para el comportamiento de caché KV descrito; versiones distintas pueden cambiar el consumo de memoria.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/JohnAKuntz/Gemma4-26B-A4B-it-PI64K
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Matriz de importancia de bartowski: no se proporciona URL directa en la información disponible
- GGUF oficial Q8_0 de ggml-org: no se proporciona URL directa en la información disponible
- llama.cpp: no se proporciona URL directa en la información disponible
- Ollama: no se proporciona URL directa en la información disponible
