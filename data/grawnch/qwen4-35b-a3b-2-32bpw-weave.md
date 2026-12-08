# Grawnch/Qwen4-35B-A3B-2.32bpw-Weave

## Resumen

Qwen4-35B-A3B-2.32bpw-Weave es una cuantización vectorial de alta fidelidad del modelo multimodal Qwen/Qwen4-35B-A3B, publicada por el usuario Grawnch bajo el códec propietario Weave WV-v6.6. El objetivo declarado es comprimir el modelo base (56,82B parámetros totales, de los cuales 32,21B corresponden a la MoE enrutada y 20,5B a una tabla de embeddings N-grama por capa) hasta que el núcleo activo quepa íntegramente en 12 GB de VRAM de una GPU de consumo, manteniendo una divergencia KL baja frente a los logits del profesor en BF16.

La relevancia de esta ficha es doble. Por un lado, demuestra hasta dónde llega la cuantización extrema (2,317 bpw en la MoE enrutada) cuando se combina con técnicas de asignación de bits por capa, gauge SwiGLU, permutaciones y SVD rotado de rango 8. Por otro, ilustra un patrón de despliegue híbrido: los pesos activos residen en VRAM mientras la tabla PLE de 20,5B se mantiene en RAM del host (UVA) o en SSD con O_DIRECT, de modo que no consume VRAM.

El resultado es un artefacto muy especializado, orientado a servir el modelo en GPUs de 12 GB (arquitectura sm120, es decir, Blackwell de consumo) mediante la herramienta wv-serve, con un drafter especulativo DFlash2 incluido y una torre de visión de 27 bloques ViT comprimida a 8,5 bpw. No es un modelo nuevo: es un formato de pesos alternativo del Qwen4-35B-A3B original, con licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con capas híbridas GDN (30L) y QSA (10L), 40 bloques, 256 expertos enrutados, torre de visión ViT de 27 bloques, MTP de 1 capa y drafter especulativo DFlash2 |
| Parametros totales | 56,82B (incluye 20,5B de tabla PLE N-grama y torre de visión) |
| Parametros activos | 32,21B en la MoE enrutada (40L × 256E); núcleo denso adicional |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Weave WV-v6.6: VQ4096 / WV6_4B38 (caliente), VQ8_4COSET (frío), SWZ8_G32 (8,5 bpw sin pérdida), SWZ4 para el drafter, PLE en Q4_0 (4,5 bpw) y Q8_0 (8,5 bpw); media de 2,317 bpw en la MoE enrutada |
| Idiomas soportados | no disponible (la model card menciona evaluación multilingüe y poliglota, sin listado de idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repartidos en shards, incluidos ple_q4_0.safetensors y ple_q8_0.safetensors); repo de 47,0 GB |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B combina 40 bloques con dos tipos de capa: 30 capas GDN y 10 capas QSA, más expertos compartidos (SharedExp) y una cabeza lm_head. Sobre esa estructura, esta publicación no entrena nada: aplica cuantización post-entrenamiento (PTQ) con el códec Weave WV-v6.6. La asignación de bits se resuelve con una mochila lagrangiana global que reparte precisión entre down_proj y gate_up (2,406 bpw y 2,273 bpw respectivamente), usando VQ4096/WV6_4B38 para los expertos calientes y VQ8_4COSET para los fríos, con gauge y permutación SwiGLU y una SVD FP16 de rango 8 rotada. El núcleo denso mezcla WV6_4B38 (4,375 bpw) en las proyecciones GDN qkv/z con SWZ8_G32 sin pérdida (8,5 bpw) en out_proj, QSA, SharedExp y lm_head, y mantiene en BF16 los routers, normas, mHC e indexadores.

La tabla PLE de 20,50B (128 shards) se cuantiza por separado y se mantiene fuera de la VRAM: por defecto en Q4_0 (10,73 GiB) y opcionalmente en Q8_0 (20,27 GiB), residiendo en RAM UVA del host o en SSD con O_DIRECT y una LRU caliente de menos de 1 GiB. El paquete incluye además un MTP nativo de 1 capa (fecha 7 de diciembre) y un drafter DFlash2 SWZ4 calibrado (b_draft = 8, longitud de aceptación 3,629) que wv-serve detecta automáticamente con --spec. La validación reportada es de tipo blind: logits calculados desde los shards en disco frente a un profesor BF16 puro, con 49.120 tokens puntuados en cuatro dominios sin solapamiento de 12-gramas exactos.

## Capacidades

- Generación de texto conversacional y continuaciones de contexto largo, heredadas del modelo base.
- Razonamiento, matemáticas y código, con dominios de evaluación específicos (math_heldout, code_heldout) en la auditoría del autor.
- Capacidades multimodales de visión: torre ViT de 27 bloques más merger, comprimida a 8,5 bpw con coseno extremo a extremo de 0,99965; se puede desactivar con --no-vision para liberar 0,56 GiB.
- Decodificación especulativa integrada mediante el drafter DFlash2 incluido, activable con wv-serve --spec.
- Decodificación multi-token (MTP) de una capa con coseno post_mixer de 0,997979.
- Soporte multilingüe y poliglota evaluado en el informe del autor (seis dominios OOD), sin listado explícito de idiomas.
- Evaluación específica de salida JSON estricta en la auditoría OOD.
- Tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.

## Casos de uso

- Despliegue de un MoE de 56,82B en una GPU de consumo de 12 GB: el núcleo de texto y cabeza ocupa 11,04 GiB y el conjunto con visión y MTP llega a 11,90 GiB, por lo que encaja en tarjetas sm120 con --embed-in-ram --no-vision y deja margen para KV cache.
- Servicio de inferencia en estaciones de trabajo con poca VRAM pero 32 GB o más de RAM: la tabla PLE Q8_0 (20,27 GiB) se fija en RAM del host y ofrece la mejor fidelidad (KLD 0,14742) sin ocupar VRAM.
- Despliegue en portátiles o equipos con NVMe rápido y RAM limitada: mantener la PLE en SSD con O_DIRECT y una LRU de menos de 1 GiB añade solo un 1-3 % de coste en tokens por segundo según el autor, lo que permite servir el modelo en máquinas de 16 GB de RAM.
- Análisis de documentos e imágenes (VQA): la torre de visión comprimida permite responder preguntas sobre imágenes; la prueba de humo reportada procesa 100 tokens visuales con logits finitos y salida coherente.
- Generación de código y matemáticas en local: los dominios code_heldout y math_heldout muestran la menor degradación relativa (KLD 0,1094 y 0,1301 con PLE Q4_0), lo que lo hace apto para asistentes de programación sin conexión.
- Evaluación e investigación en cuantización extrema: el repo sirve como referencia reproducible de PTQ a 2,32 bpw con logits de profesor BF16 públicos y métricas KLD y Top-1 por dominio.
- Prototipado de pipelines especulativos: el drafter DFlash2 incluido permite medir el impacto de la decodificación especulativa (longitud de aceptación 3,629) sobre el throughput real en sm120.

## Benchmarks y rendimiento

Evaluación blind de 4 dominios puros en BF16 (49.120 tokens puntuados), según los datos del autor:

| Modelo / variante | Tamano nucleo 40L | KLD combinada | Top-1 | wt2_test | c4_val | math_heldout | code_heldout |
|---|---:|---:|---:|---:|---:|---:|---:|
| WV-v6.4-12GB (2,03 bpw, PLE-Q4_0) | 10,48 GiB | 0,21089 | 83,47 % | 0,2850 | 0,1911 | 0,1781 | 0,1351 |
| ISTA-GSQ-RCO IQ2_S (Q8_0) | 13,31 GiB | 0,19549 | 84,38 % | 0,2389 | 0,1677 | 0,1617 | 0,1980 |
| WV-v6.6-12GB PTQ-only (PLE-Q4_0) | 10,53 GiB | 0,18473 | 85,31 % | 0,2404 | 0,1582 | 0,1705 | 0,1408 |
| WV-v6.5-12GB (2,29 bpw, PLE-Q4_0 / Q8_0) | 10,48 GiB | 0,17299 / 0,17218 | 85,14 % / 85,26 % | 0,2335 | 0,1572 | 0,1405 | 0,1160 |
| Unsloth UD-IQ2_XXS (IQ4_NL / Q8_0) | 11,06 GiB (11,90 con mmproj) | 0,16706 / 0,16606 | 84,94 % / 85,02 % | 0,2208 | 0,1536 | 0,1343 | 0,1193 |
| WV-v6.6-12GB (2,32 bpw, PLE-Q4_0) | 10,53 GiB (11,04 con cabeza) | 0,14894 | 86,39 % | 0,1942 | 0,1329 | 0,1301 | 0,1094 |
| WV-v6.6-12GB (2,32 bpw, PLE-Q8_0) | 10,53 GiB (11,04 con cabeza) | 0,14742 | 86,49 % | 0,1928 | 0,1323 | 0,1280 | 0,1061 |

Notas del autor: la verificación de repack entre STE en memoria y recarga desde disco da una diferencia de KLD de 0,00e+00 (Top-5 del 98,54 % con Q4 y 98,55 % con Q8; KLD macro por dominio igualada de 0,14165 con Q4 y 0,13983 con Q8). La mejora neta frente a WV-v6.5-12GB es de -13,90 % (PLE-Q4_0) y -14,38 % (PLE-Q8_0) de KLD, y frente a Unsloth UD-IQ2_XXS de -10,85 % y -11,23 % con +1,47 % de acuerdo Top-1 y 0,53 GiB menos de pesos en las 40 capas. La auditoría OOD multilingüe, poliglota y JSON estricto cubre 32.744 posiciones sin fuga de datos, con resultados truncados en la información disponible. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM para inferencia: 11,04 GiB con núcleo de texto y cabeza; 11,90 GiB con visión y MTP; 10,53 GiB si solo se consideran los pesos de las 40 capas. Con --no-vision se liberan 0,56 GiB y con --embed-in-ram la tabla embed_tokens (0,50 GiB) sale de VRAM.
- RAM del host: 10,73 GiB para la PLE Q4_0 o 20,27 GiB para la Q8_0 si se fija en UVA; alternativa de SSD con O_DIRECT y LRU de menos de 1 GiB.
- GPU recomendadas: arquitectura sm120 (Blackwell de consumo, p. ej. RTX 50xx de 12 GB o superior). No se documenta soporte para A100, H100 ni RTX 4090 en la información disponible.
- Cabe en GPU de consumo de 12 GB; el autor lo posiciona explícitamente como flagship de 12 GB.
- Opciones de despliegue: wv-serve (con flags --spec, --no-vision, --embed-in-ram, --ple-precision q4_0|q8_0). No se mencionan vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponibles de forma absoluta; el autor cifra en un 1-3 % el coste en TPS de mantener la PLE en SSD y reporta una longitud de aceptación de 3,629 para el drafter y de 3,664 para el MTP.

## Comparativa con modelos similares

| Modelo | Parametros | Tamano nucleo | KLD (4 dominios) | Top-1 | Licencia | Disponibilidad |
|---|---|---:|---:|---:|---|---|
| Qwen4-35B-A3B-2.32bpw-Weave (PLE-Q4_0) | 56,82B totales / 32,21B activos | 10,53 GiB (11,04 con cabeza) | 0,14894 | 86,39 % | Apache 2.0 | Hugging Face (Grawnch) |
| Qwen4-35B-A3B-2.32bpw-Weave (PLE-Q8_0) | 56,82B totales / 32,21B activos | 10,53 GiB (11,04 con cabeza) | 0,14742 | 86,49 % | Apache 2.0 | Hugging Face (Grawnch) |
| Unsloth UD-IQ2_XXS del mismo base | 56,82B totales / 32,21B activos | 11,06 GiB (11,90 con mmproj) | 0,16706 / 0,16606 | 84,94 % / 85,02 % | Apache 2.0 (heredada) | Hugging Face (Unsloth) |
| ISTA-GSQ-RCO IQ2_S | no disponible | 13,31 GiB | 0,19549 | 84,38 % | no disponible | no disponible |
| WV-v6.5-12GB (versión previa del mismo autor) | 56,82B totales / 32,21B activos | 10,48 GiB | 0,17299 / 0,17218 | 85,14 % / 85,26 % | Apache 2.0 | Hugging Face (Grawnch) |

## Limitaciones y advertencias

- No es un modelo nuevo ni un fine-tune: es una cuantización PTQ del Qwen4-35B-A3B; cualquier sesgo del base se hereda sin mitigación adicional documentada.
- La cuantización a 2,317 bpw en la MoE enrutada introduce degradación medible: KLD de 0,14894 frente al profesor BF16, con peor comportamiento relativo en wt2_test (0,1942) que en código (0,1094).
- El despliegue depende de la herramienta wv-serve y del códec Weave WV-v6.6, propietario del autor; no hay evidencia de compatibilidad con vLLM, llama.cpp u otros runners estándar.
- El rendimiento óptimo asume GPU sm120; en arquitecturas anteriores el soporte no está documentado.
- La PLE fuera de VRAM añade dependencia de RAM (10,73 o 20,27 GiB) o de la latencia de SSD; el coste reportado del 1-3 % en TPS es una cifra del autor no verificada de forma independiente.
- La evaluación se limita a métricas de divergencia de logits (KLD, Top-1) sobre dominios del propio autor; no hay benchmarks de tarea estándar publicados, por lo que el rendimiento real en MMLU, HumanEval o GSM8K es desconocido.
- Riesgo de alucinación: no cuantificado en la información disponible; aplican las advertencias generales del modelo base.
- Idiomas soportados: no listados explícitamente, aunque se evalúan dominios multilingües.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen/Qwen4-35B-A3B y del códec Weave antes de producción.
- El repo ocupa 47,0 GB porque incluye ambas variantes de PLE; en máquinas de 16-32 GB de RAM hay que pasar --ple-precision q4_0 para evitar problemas de memoria.
- El modelo tiene 0 descargas y 0 likes en el momento de la ficha, sin validación independiente de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Grawnch/Qwen4-35B-A3B-2.32bpw-Weave
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Logits de referencia BF16 del profesor: https://huggingface.co/Grawnch/Qwen4-35B-A3B-BF16-Reference-Logits
- Paper, blog, repositorio de código y demo: no disponibles en la información proporcionada.
