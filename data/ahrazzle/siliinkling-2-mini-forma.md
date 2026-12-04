# ahrazzle/SiliInkling-2-Mini-FormA

## Resumen

SiliInkling-2-Mini Form A es una versión cuantizada del modelo base thinkingmachines/Inkling-2-Mini, publicada por ahrazzle (Moissanite Labs / Foundation-0) bajo licencia Apache 2.0. Se trata de un transformer MoE con 26,39B parámetros totales (5,35B activos con top-8 sobre 128 expertos enrutados por capa) y un núcleo recurrente de 24 capas físicas que ejecuta 3 pasadas sobre las capas L6..17, produciendo 48 capas lógicas. El modelo resultante empaqueta 25.481.267.712 pesos sobre un wire de cómputo nominal de 10,02 GiB.

La innovación central es la cuantización reticular "SiliQuant" sobre la retícula A_16 = 2Z^16 + C_[16,11,4] con transformada Block-H4 (Walsh-Hadamard de orden 4), que codifica cada bloque de 16 pesos con 11 bits sistemáticos de Hamming extendido (SECDED) más cocientes de 3 o 4 bits y tablas CSR dispersas para desbordamientos. El objetivo declarado es ejecutar inferencia en una GPU de consumo de 8 GiB (RTX 3080 Laptop, 80 W), con un pico medido de 6,1063 GiB de VRAM asignada.

Es relevante porque documenta de forma inusualmente transparente un resultado de verificación pre-registrada fallido (KILL_FALSIFIED, 1 de 4 suites superadas), incluyendo métricas negativas como el descenso de throughput a 3,608 tok/s y los umbrales no alcanzados. Además, refina únicamente los 168 tensores BF16 del bucle recurrente mediante estrategia evolutiva sin retropropagación, dejando intactos los 24,46B de expertos enrutados. El repositorio ocupa 14,2 GB y acumula 826 descargas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con núcleo recurrente (3 pasadas sobre L6..17, 24 capas físicas = 48 lógicas) |
| Parametros totales | 26,39B (modelo base); 13.319.603.645 según safetensors del repo; 25.481.267.712 pesos empaquetados en el wire cuantizado |
| Parametros activos | 5,35B (top-8 sobre 128 expertos enrutados por capa, K=3) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | A_16 Block-H4 Extended Hamming [16,11,4]; 3,0 bpw en expertos L0..19; 4,5 bpw en expertos de salida L20..23; 132 lineales de atención y lm_head cuantizados; 168 tensores BF16 del bucle sin cuantizar |
| Idiomas soportados | en |
| Licencia | Apache 2.0 (heredada del modelo base) |
| Formato de pesos | safetensors (25 shards, 14.218.151.341 B serializados), custom_code con trust_remote_code=True |
| Tamano del repo | 14,2 GB |
| Precision de escalas | FP16 (scales_fp16_bits), grupo de 128 pesos con g=128 |

## Arquitectura y entrenamiento

El modelo base Inkling-2-Mini es un transformer de mezcla de expertos con 24 capas físicas y un núcleo recurrente que recorre las capas L6..17 en tres pasadas, dando lugar a 48 capas lógicas efectivas. Cada capa dispone de 128 expertos enrutados con activación top-8, lo que resulta en 5,35B parámetros activos sobre 26,39B totales. La cuantización SiliQuant aplica una rotación Walsh-Hadamard de orden 4 (Block-H4) a cada bloque de 16 pesos y los proyecta sobre la retícula A_16, almacenando 11 bits de información sistemática por bloque mediante Hamming extendido [16,11,4] (que reconstruye las coordenadas de paridad {0,1,2,4,8}), cocientes de 3 o 4 bits y entradas CSR dispersas para los desbordamientos que caen fuera de la retícula.

El ajuste posterior no emplea retropropagación: se aplica una estrategia evolutiva de 15 pasos (zero-backprop ES) con operadores LOO-ROLL con prefijo hoisted, EGGROLL de rango 1 ortogonal, QMC Plastic-phi_d y FT_PIWL, actuando exclusivamente sobre los 168 tensores BF16 del bucle recurrente. Se preservan gauges exactos (G1..G3) de RMSNorm y permutaciones con signo intra-KV-head, con deriva FP32 de 1,073e-6. La verificación reporta 0 errores de síndrome SECDED sobre 1.592.579.232 bloques y 0 grupos fuera de rango. El prefijo L0..5 se cachea (H_pre, B_pre) logrando un speedup de 1,3451x con divergencia de logits nula. No se documentan en la información disponible el número de tokens de entrenamiento del modelo base, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto conversacional en inglés, con pipeline text-generation y etiqueta conversational.
- Razonamiento multi-paso habilitado por el núcleo recurrente de 3 pasadas (K=3) sobre las capas L6..17.
- Razonamiento matemático evaluado sobre GSM8K y tareas tipo Countdown.
- Ejecución en GPU de consumo de 8 GiB mediante GEMV Triton fusionado B=1 con retícula A_16 Block-H4, sin materialización de pesos BF16 en decodificación ni en lm_head.
- Caché global de expertos HYST_2 con reponderación 3x de multiplicidad de pasada en L6..17 y prefetch asíncrono H2D de expertos fríos.
- Prefijo hoisting exacto de L0..5 para acelerar rollouts de evaluación.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de visión o audio: no disponible.
- Multilingüismo: limitado a inglés según la model card.

## Casos de uso

- Despliegue en estaciones de trabajo con GPU de 8 GiB: el modelo cabe en 6,1063 GiB de VRAM asignada (6,9629 GiB reservada), por lo que puede ejecutarse en portátiles con RTX 3080 Laptop de 80 W y 31 GiB de RAM de sistema, algo inviable para el modelo base de 26,39B en BF16.
- Investigación en cuantización reticular: sirve como referencia reproducible para estudiar el compromiso entre bpw (3,0 y 4,5), tasa de aciertos de caché de expertos (86,07%) y calidad downstream, con tablas CSR auditables y verificación SECDED sobre más de 1.590 millones de bloques.
- Evaluación de estrategias evolutivas sin gradiente: el ajuste de los 168 tensores BF16 del bucle con ES de 15 pasos permite reproducir experimentos de optimización zero-backprop sobre un subconjunto mínimo de parámetros, útil para estudiar la eficiencia de métodos tipo EGGROLL o FT_PIWL.
- Servicio conversacional de baja concurrencia: con 3,608 tok/s en decodificación B=1 y 11,668 J/tok, es adecuado para asistentes interactivos individuales donde prima el ajuste en memoria sobre el throughput agregado.
- Prototipado de sistemas MoE con caché de expertos: la política HYST_2 con dwell MIN_ONTIME=4 y reponderación por multiplicidad de pasada puede trasladarse a otros MoE para reducir el chatter de intercambio (48,88% en serving, 94,75% en pre-serving frente a LRU).
- Docencia y auditoría de resultados pre-registrados: el repositorio publica explícitamente un veredicto KILL_FALSIFIED con umbrales incumplidos, lo que lo convierte en material útil para enseñar prácticas de verificación estricta en publicaciones de modelos.

## Benchmarks y rendimiento

| Metrica | Resultado | Notas |
|---|---|---|
| Throughput K=3 decode (build pre-hardening) | 3,608 tok/s | +33,1% frente a 2,71 tok/s previos; sin rerun post-hardening archivado |
| Energía por token | 11,668025 J/tok | -52,7% frente a 24,69 J/tok; 42,103 W medios, 63 °C pico |
| VRAM asignada en inferencia | 6,1063 GiB | 6,9629 GiB reservada; umbral estricto 6,5 GiB no superado |
| Tasa de aciertos de caché de expertos (serving) | 86,07% | Política HYST_2, pool de 4.000 MiB |
| Reducción de chatter de intercambio | 94,75% pre-serving / 48,88% serving | Frente a LRU; umbral de 60% en serving no alcanzado |
| Errores SECDED [16,11,4] | 0 | Sobre 1.592.579.232 bloques, 0 grupos OOB |
| Deriva FP32 de gauges (G1..G3) | 1,073e-6 | RMSNorm y permutaciones intra-KV-head |
| Countdown NLL K=3 | 1,262549 -> 1,237713 | n=6; Pass@1 1/4 -> 2/4 (25% -> 50%) |
| GSM8K Pass@1 K=3 | 0/2 -> 1/2 (0% -> 50%) | n=2; NLL +0,008869 nats |
| GSM8K NLL K=4 | 1,281626 -> 1,252984 | Mejora tras ajuste ES |
| WikiText-2 NLL K=4 | 2,888532 -> 2,881669 | Mejora tras ajuste ES |
| Contracción K=4 post-K=3 | rho4 = 0,676245; cos34 = 0,267666 | Umbrales 0,618 y 0,75 no cumplidos |
| Speedup prefijo L0..5 | 1,3451x | Divergencia máxima de logits 0,0 |
| Veredicto de verificación | KILL_FALSIFIED | 1 de 4 suites superadas |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval) en la información disponible.

## Requisitos de hardware

- VRAM estimada: 6,1063 GiB asignada y 6,9629 GiB reservada en el host de referencia (RTX 3080 Laptop, 80 W, 31 GiB de RAM de sistema).
- GPU de referencia: NVIDIA RTX 3080 Laptop (8 GiB), clase 80 W.
- GPU recomendadas: cualquier GPU con al menos 8 GiB de VRAM para el wire nominal de 10,02 GiB con caché HYST_2 de 4.000 MiB; A100 o H100 no son necesarias para el objetivo de diseño, aunque no se documentan métricas en esas GPU.
- Cabe en GPU de consumo: sí, según la especificación objetivo (RTX 3080 Laptop); no se confirma compatibilidad con otras consumer GPU en la información disponible.
- Opciones de despliegue: transformers con from_pretrained y trust_remote_code=True; kernels Triton fusionados B=1 A_16 Block-H4 GEMV. Soporte de vLLM, llama.cpp, Ollama o TGI: no disponible.
- Latencia y throughput: 3,608 tok/s en decodificación B=1 (build pre-hardening), 11,668025 J/tok, 42,103 W medios y 63 °C pico.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Cuantizacion | Notas |
|---|---|---|---|---|---|---|
| SiliInkling-2-Mini Form A | 26,39B (13,32B en safetensors) | 5,35B | no disponible | Apache 2.0 | A_16 Block-H4, 3,0/4,5 bpw | 6,11 GiB VRAM, 3,608 tok/s, KILL_FALSIFIED |
| thinkingmachines/Inkling-2-Mini (base) | 26,39B | 5,35B | no disponible | Apache 2.0 | BF16 | Referencia sin cuantizar; no cabe en 8 GiB |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible | No se dispone de datos de otros modelos en la información proporcionada |

## Limitaciones y advertencias

- Veredicto de verificación KILL_FALSIFIED: solo 1 de 4 suites pre-registradas se superó; los umbrales de VRAM reservada (6,9629 >= 6,5 GiB), reducción de chatter en serving (48,88% < 60%) y contracción K=4 (rho4 = 0,676245 >= 0,618; cos34 = 0,267666 < 0,75) no se cumplieron.
- El throughput de 3,608 tok/s corresponde a un build pre-hardening; no hay rerun archivado del código post-auditoría, por lo que la cifra de rendimiento publicada no está confirmada sobre el artefacto final.
- Las métricas de calidad downstream se basan en muestras muy pequeñas (n=4 y n=2 en Pass@1), lo que limita su significación estadística.
- El ajuste ES incrementó la NLL de GSM8K K=3 en +0,008869 nats, señal de posible degradación parcial en esa tarea.
- Idiomas: solo inglés declarado; no se documenta soporte multilingüe.
- Longitud de contexto: no disponible, lo que impide planificar cargas con ventanas largas.
- Requiere trust_remote_code=True y código personalizado (custom_code), con el riesgo de seguridad asociado a ejecutar código del repositorio.
- Licencia Apache 2.0 heredada, pero el uso comercial debe verificar la licencia del modelo base thinkingmachines/Inkling-2-Mini enlazada en el repositorio.
- Riesgo de alucinación y sesgos: no documentados en la información proporcionada.
- El estado del artefacto es experimental (Moissanite Labs / Foundation-0), con 1 like y 826 descargas, lo que sugiere escasa validación por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ahrazzle/SiliInkling-2-Mini-FormA
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Licencia del modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini/blob/main/LICENSE
- Colección de LLMs cuantizados SiliQuant: https://huggingface.co/collections/ahrazzle/siliquant-stratified-lattice-quantized-llms-6b060e6988afd65942cd7768
- Repositorio GitHub de SiliQuant: https://github.com/Moissanite-Labs/siliquant
- Perfil del autor: https://huggingface.co/ahrazzle
