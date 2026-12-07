# Anjielon/ODINO-397B-v34a-TQ1_0

## Resumen

ODINO-397B-v34a-TQ1_0 es una cuantización ternaria extrema del modelo base ornith-ai/Ornith-1.5-397B, publicada por el usuario Anjielon bajo el identificador Anjielon/ODINO-397B-v34a-TQ1_0. Se trata de un archivo GGUF de 94,7 GB que comprime un modelo de mezcla de expertos (MoE) de aproximadamente 417.485 millones de parámetros reales (según el tensor de safetensors del modelo base) hasta 1,911 bits por peso, con un tamaño final declarado de 88,2 GiB. La técnica empleada es TQ1_0, una cuantización ternaria de dos planos implementada mediante kernels Vulkan en un fork de llama.cpp (PR #27765).

El interés del modelo no reside en la arquitectura original, sino en la metodología de compresión: el autor sostiene que una cuantización ternaria de 1,911 bits/peso puede superar a la cuantización IQ1_M de llama.cpp (1,844 bits/peso) en tareas de código y agentes, a pesar de ocupar un 3,6% más de espacio. La model card reporta una ventaja de 23,1 puntos en una suite privada de 143 ensayos emparejados (112 tareas resueltas frente a 79, McNemar p = 5,42e-07), aunque con advertencias explícitas sobre las condiciones de medición y la configuración del segundo plano ternario.

La relevancia actual es doble: por un lado, demuestra que es posible forjar un MoE de 397B parámetros en una única máquina de escritorio; por otro, cuestiona la utilidad de la perplejidad como métrica discriminante, ya que ambos archivos resultan indistinguibles en WikiText-2 (7,5180 frente a 7,5173) mientras difieren en benchmarks de razonamiento y en la suite privada del autor.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) transformer, 512 expertos (según model card); cuantización ternaria TQ1_0 de dos planos |
| Parámetros totales | 417.485.642.496 (dato real de safetensors del modelo base); 397B nominales según la model card |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible (las evaluaciones usan contexto 4096 para perplejidad) |
| Tipos de cuantización | TQ1_0 ternaria, 1,911 bits/peso, dos planos (plano 1: RTN en capas 0-43 y GPTQ en capas 44-59; plano 2 opcional `_exps2` en las 60 capas) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (llama.cpp); repo de 94,7 GB, archivo de 88,2 GiB |

## Arquitectura y entrenamiento

El modelo base Ornith-1.5-397B es un transformer de mezcla de expertos con 512 expertos y 397B parámetros nominales. La model card no documenta el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO; estos datos no están disponibles. La innovación técnica destacable no está en el entrenamiento del modelo original, sino en el proceso de cuantización: el autor describe un "forge" (herramienta Fucina) que combina cuantización RTN (round-to-nearest) en las capas 0-43 con GPTQ transplantado en las capas 44-59 para el primer plano ternario, y añade un segundo plano de corrección (`_exps2`) en todas las 60 capas.

El segundo plano se aplica por defecto en el fork de llama.cpp del autor, salvo que se establezca `ODINO_NO_P2=1` o se restrinja con `ODINO_P2_LAYERS=LO-HI`. La model card aclara que la receta del artículo (sección 5) es solo-cola (capas 44-59), pero que las tablas publicadas no corresponden exactamente a esa configuración: los benchmarks públicos se ejecutaron sin variable de entorno (segundo plano en las 60 capas) y la suite de tareas con `ODINO_NO_P2=1` (sin segundo plano). Esta ambigüedad de configuración es un caveat metodológico relevante.

## Capacidades

- Generación de texto conversacional: el pipeline declarado es text-generation y el tag `conversational` sugiere uso en diálogo multi-turno.
- Razonamiento y conocimiento general: evaluado en MMLU (82,71), HellaSwag (76,40), ARC-Easy (79,00) y ARC-Challenge (57,85), lo que indica competencia en tareas de conocimiento y razonamiento de sentido común.
- Comprensión lectora y verificación factual: BoolQ (89,27) y TruthfulQA MC1 (38,43).
- Razonamiento físico y de sentido común: PIQA (80,90) y Winogrande (66,22).
- Tareas de código y agentes: la suite privada de 143 ensayos emparejados mide "coding-and-agentic work", con 112 tareas resueltas (78,3%) frente a 79 (55,2%) del rival IQ1_M.
- Compatibilidad con endpoints: el tag `endpoints_compatible` indica que puede servirse a través de infraestructura de endpoints compatible.
- Soporte de tool calling, function calling, agentes multi-paso, visión o audio: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible.

## Casos de uso

- Despliegue de un MoE de gran escala en hardware de escritorio: el archivo de 88,2 GiB cabe en una GPU con 96 GiB de VRAM (como la NVIDIA RTX PRO 6000 Blackwell usada en las evaluaciones), lo que permite ejecutar un modelo de 397B parámetros en una sola máquina sin clúster.
- Evaluación de técnicas de cuantización extrema: investigadores que comparan TQ1_0 ternaria frente a IQ1_M pueden usar este archivo como referencia reproducible, con logs disponibles en el repositorio y métricas emparejadas por ítem.
- Generación de código en pipelines locales: la ventaja reportada de +23,1 puntos en tareas de código y agentes sugiere su uso en asistentes de programación autoalojados donde la privacidad impide enviar código a APIs externas.
- Servicio de chat conversacional con contexto moderado: con contexto de 4096 tokens verificado en las evaluaciones de perplejidad, es adecuado para atención al cliente o asistentes internos que no requieran ventanas largas.
- Investigación sobre calibración y planos de corrección: el doble plano `_exps2` y las variables `ODINO_NO_P2` y `ODINO_P2_LAYERS` permiten experimentar con la contribución de cada plano al rendimiento, un caso de uso directamente alineado con la documentación del autor.
- Benchmarking de kernels Vulkan en llama.cpp: el modelo sirve para validar el PR #27765 y medir throughput de kernels ternarios en GPUs Vulkan/RADV (AMD gfx1151) y en Blackwell.
- Prototipado de agentes multi-paso en local: si el modelo base conserva las capacidades agénticas del original, el archivo permite probar flujos de razonamiento multi-paso sin depender de la nube, aunque el soporte explícito de tool calling no está documentado.

## Benchmarks y rendimiento

Los datos provienen de la model card. La comparación es frente a IQ1_M de llama.cpp (85,09 GiB), ejecutada en el mismo fork, misma GPU (NVIDIA RTX PRO 6000 Blackwell, 96 GiB), un modelo por GPU y razonamiento desactivado. La accuracy es la puntuación normalizada por token de llama.cpp con intervalo de Wilson al 95%.

| Benchmark | n | ODINO v3.4a (88,17 GiB) | IQ1_M (85,09 GiB) | Delta |
|---|---|---|---|---|
| HellaSwag | 10.042 | 76,40 [75,56; 77,22] | 74,07 [73,20; 74,92] | +2,33 |
| MMLU | 14.042 | 82,71 [82,07; 83,33] | 80,58 [79,92; 81,23] | +2,13 |
| BoolQ | 3.270 | 89,27 [88,16; 90,28] | 81,28 [79,91; 82,58] | +7,99 |
| ARC-Easy | 2.376 | 79,00 [77,31; 80,59] | 76,52 [74,77; 78,18] | +2,48 |
| ARC-Challenge | 1.172 | 57,85 [55,00; 60,65] | 55,63 [52,77; 58,45] | +2,22 |
| PIQA (subconjunto de 1.000) | 1.000 | 80,90 [78,35; 83,22] | 80,90 [78,35; 83,22] | 0,00 |
| OpenBookQA | 500 | 44,40 [40,10; 48,78] | 43,60 [39,32; 47,98] | +0,80 |
| Winogrande | 1.267 | 66,22 [63,57; 68,77] | 61,64 [58,93; 64,28] | +4,58 |
| TruthfulQA MC1 | 817 | 38,43 [35,16; 41,82] | 36,72 [33,48; 40,08] | +1,71 |
| Perplejidad WikiText-2 (72 chunks, ctx 4096) | 295k tok | 7,5180 ± 0,0519 | 7,5173 ± 0,0510 | +0,0007 |

El test exacto de McNemar por ítem, con corrección de Bonferroni (0,05/10), separa cuatro benchmarks: HellaSwag, MMLU, BoolQ y ARC-Easy (207-148 discordantes, p = 0,002). Winogrande (247-189, p = 0,006) es nominalmente significativo pero no alcanza el umbral corregido. ARC-Challenge, OpenBookQA, PIQA y TruthfulQA MC1 no se separan con estos tamaños muestrales.

La suite privada de 143 ensayos emparejados reporta 112 tareas resueltas (78,3%) frente a 79 (55,2%), con 39 pares discordantes a favor y 6 en contra, McNemar p = 5,42e-07 e intervalo de confianza al 95% por bootstrap emparejado de [+14,7; +31,5] puntos.

Mediciones previas en la APU de escritorio AMD (gfx1151, Vulkan/RADV): perplejidad 7,5903 ± 0,0525 frente a 7,5438 ± 0,0512; HellaSwag en subconjunto aleatorio de 2.108 ítems (semilla 1, sin reemplazo) 75,85% frente a 73,86%; Winogrande 65,67 ± 1,33 frente a 61,09 ± 1,37.

## Requisitos de hardware

- VRAM estimada: 88,2 GiB para el archivo completo en memoria; se recomienda una GPU con al menos 96 GiB para dejar margen a buffers de contexto y KV cache.
- GPU validadas: NVIDIA RTX PRO 6000 Blackwell (96 GiB) y AMD APU gfx1151 con Vulkan/RADV (mediciones del autor).
- GPU consumer: no cabe en RTX 4090 (24 GiB), RTX 5090 (32 GiB) ni en ninguna GPU consumer actual de menos de 88 GiB; requeriría offloading a RAM del sistema, con la penalización de latencia correspondiente.
- Opciones de despliegue: llama.cpp con el fork del autor (PR #27765) y kernels Vulkan TQ1_0; el soporte de TQ1_0 en la rama principal de llama.cpp no está confirmado en la información disponible. No se documenta compatibilidad con vLLM, TGI u Ollama.
- Throughput y latencia: no disponible. La model card no reporta tokens por segundo ni latencia por petición.

## Comparativa con modelos similares

| Modelo | Parámetros | Bits/peso | Tamaño | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| ODINO-397B-v34a-TQ1_0 | 417,5B (MoE, 512 expertos) | 1,911 | 88,2 GiB | no disponible | no disponible | Hugging Face, 299 descargas |
| IQ1_M de llama.cpp (referencia del autor) | mismo modelo base | 1,844 | 85,1 GiB | no disponible | según modelo base | llama.cpp |
| Ornith-1.5-397B (modelo base sin cuantizar) | 397B nominales | 16 (BF16 presumible) | no disponible | no disponible | no disponible | Hugging Face (ornith-ai) |

La comparativa se limita a estas tres referencias porque la información proporcionada no incluye otros modelos de la misma categoría. Frente a IQ1_M, ODINO gana en cuatro benchmarks públicos con significación corregida y en la suite privada, pero pierde ligeramente en perplejidad y ocupa un 3,6% más. Frente al modelo base sin cuantizar, la comparación no es posible por falta de datos de tamaño y licencia.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si el uso comercial está permitido; hay que consultar la licencia del modelo base ornith-ai/Ornith-1.5-397B antes de cualquier despliegue en producción.
- Idiomas no documentados: no hay información sobre cobertura multilingüe ni calidad por idioma.
- Configuración de evaluación ambigua: los benchmarks públicos se ejecutaron con el segundo plano activo en las 60 capas, mientras que la suite privada usó `ODINO_NO_P2=1` (sin segundo plano); la model card reconoce que el entorno por ejecución no se registró. Los resultados no son directamente reproducibles sin conocer la configuración exacta.
- La receta del artículo (solo-cola, capas 44-59) no corresponde a ninguna de las tablas publicadas, según admite el propio autor.
- Perplejidad no discriminante: WikiText-2 arroja 7,5180 frente a 7,5173, diferencia dentro del error estándar; no debe usarse como única métrica para elegir entre este archivo e IQ1_M.
- Sesgos conocidos: no documentados en la información disponible; al ser una cuantización del modelo base, hereda los sesgos de este, que tampoco se detallan.
- Riesgo de alucinación: no cuantificado; TruthfulQA MC1 de 38,43 indica margen de mejora en veracidad.
- Dependencia de un fork no estándar: requiere el fork de llama.cpp del autor con kernels Vulkan TQ1_0; la integración en la rama principal no está confirmada, lo que añade riesgo de mantenimiento.
- Contexto limitado en las evaluaciones (4096 tokens) y no documentado para el modelo base, lo que desaconseja usos que requieran ventanas largas.
- Tamaño prohibitivo para hardware consumer: 88,2 GiB exigen GPUs de estación de trabajo o servidor con 96 GiB o más.
- Advertencia sobre el tamaño: el archivo ternario es un 3,6% mayor que IQ1_M, por lo que la comparación no es de igual tamaño y el autor lo señala explícitamente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Anjielon/ODINO-397B-v34a-TQ1_0
- Modelo base: https://huggingface.co/ornith-ai/Ornith-1.5-397B
- PR de kernels Vulkan TQ1_0 en llama.cpp: https://github.com/ggml-org/llama.cpp/pull/27765
- Herramienta de forja Fucina (paper y herramientas): https://github.com/Anjielon/fucina
- Logs de evaluación: https://huggingface.co/Anjielon/ODINO-397B-v34a-TQ1_0/tree/main/logs
