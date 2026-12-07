# ahrazzle/SiliInkling-2-Mini-FormA

## Resumen

SilInkling-2-Mini Form A es una versión cuantizada del modelo `thinkingmachines/Inkling-2-Mini`, publicada por el autor ahrazzle bajo el paraguas de Moissanite Labs / Foundation-0. Se trata de un transformer con mezcla de expertos (MoE) cuyo objetivo es reducir el peso en memoria del modelo base para que pueda ejecutarse en un host con una GPU de consumo de 8 GiB (RTX 3080 Laptop, clase 80 W). El modelo base declara 26,39B parámetros totales, 26,07B de texto y 5,35B activos con K=3, con 24 capas físicas y un núcleo recurrente de 3 pasadas (L6..17) que equivale a 48 capas lógicas y 128 expertos enrutados por capa con top-8.

La innovación principal es la cuantización reticular `A_16 Block-H4` con código Extended Hamming `[16, 11, 4]` (SECDED), que rota cada bloque de 16 pesos mediante una transformada de Walsh-Hadamard de orden 4 y los proyecta sobre la retícula `A_16 = 2Z^16 + C_[16,11,4]`. El autor reporta cero errores de síndrome en 1.592.579.232 bloques verificados y un pico de VRAM de 6,1063 GiB durante inferencia en vivo, con 3,608 tok/s y 11,668 J/tok en una build de verificación previa al endurecimiento.

Es relevante ahora porque demuestra que un MoE de más de 26B parámetros puede servirse en hardware de consumo mediante cuantización reticular agresiva (objetivo de 3,0 bpw en expertos de L0..19 y 4,5 bpw en L20..23), caché de expertos global ponderada por pasadas del bucle y un GEMV Triton fusionado que evita materializar pesos BF16 en decodificación B=1. El autor publica además una disposición de verificación pre-registrada con resultado `KILL_FALSIFIED`, es decir, transparencia sobre qué umbrales no se alcanzaron.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con núcleo recurrente de 3 pasadas (24 capas físicas, 48 lógicas), 128 expertos enrutados por capa top-8 |
| Parametros totales | 13.319.603.645 según safetensors del repo; la model card declara 26,39B totales / 26,07B texto / 5,35B activos K=3 para el modelo base |
| Parametros activos | 5,35B (K=3, dato del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Cuantización reticular `A_16 Block-H4` con Extended Hamming `[16, 11, 4]`, cocientes de 3 y 4 bits, tablas CSR dispersas de desbordamiento, escalas FP16; 168 tensores BF16 del bucle sin cuantizar |
| Idiomas soportados | en |
| Licencia | apache-2.0 (heredada del modelo base) |
| Formato de pesos | safetensors (25 shards, 14,2 GB de repo, payload serializado de 13,2417 GiB) |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE con 128 expertos enrutados por capa y top-8, organizado en 24 capas físicas con un núcleo recurrente de 3 pasadas sobre L6..17, lo que produce 48 capas lógicas. La cuantización se aplica de forma estratificada: 3,0 bpw objetivo en expertos de L0..19, 4,5 bpw en expertos de salida L20..23, 132 lineales de atención y `lm_head`. Cada bloque de 16 pesos se rota con Block-H4 y se cuantiza sobre la retícula `A_16`, almacenando 11 bits sistemáticos de información por bloque (coordenadas de paridad `{0, 1, 2, 4, 8}` reconstruidas), cocientes de 3 o 4 bits, entradas CSR de desbordamiento y escalas FP16.

El ajuste fino se realiza mediante una estrategia de evolución de estrategias (ES) sin retropropagación, denominada `zero-backprop-es`, con 15 pasos y órbita completa `[6..17]`, aplicada estrictamente sobre los 168 tensores BF16 del bucle. Combina `LOO-ROLL` con hoisting de prefijo, `EGGROLL` ortogonal de rango 1, QMC Plastic-φ_d y `FT_PIWL`. El autor reporta que no se modifica ningún experto de los 24,46B enrutados. También se aplican gauges exactos de RMSNorm (G1..G3) y permutación con signo intra-cabezas KV con deriva FP32 de 1,073e-6, y hoisting exacto de prefijo L0..5 que acelera 1,3451x con deriva 0,0.

## Capacidades

- Generación de texto conversacional en inglés, con pipeline `text-generation` y carga vía `from_pretrained` con `trust_remote_code=True`.
- Razonamiento multi-paso con modo de bucle recurrente K configurable (K=3 y K=4 evaluados en la model card).
- Razonamiento matemático y de conteo: se reportan evaluaciones en Countdown y GSM8K con métricas de NLL y Pass@1.
- Soporte de decodificación especulativa implícita mediante el bucle recurrente de 3 pasadas, que reutiliza estados del núcleo.
- Ejecución con caché de expertos global `HYST_2` con residencia mínima de 4 pasos y ponderación 3x en L6..17.
- Prefetch asíncrono fijado (pinned) de expertos fríos vía H2D para reducir chatter de intercambio.
- Capacidad de servir en GPU de consumo de 8 GiB mediante GEMV Triton fusionado sin materializar pesos BF16 en B=1.
- No se declaran capacidades de visión, audio, tool calling ni function calling en la información disponible.

## Casos de uso

- Despliegue de un MoE de gran tamaño en estaciones de trabajo con GPU de consumo: el modelo cabe en 6,1063 GiB de VRAM asignada y 6,9629 GiB reservada, lo que permite ejecutarlo en una RTX 3080 Laptop de 8 GiB con 31 GiB de RAM de sistema, sin necesidad de GPU de centro de datos.
- Investigación en cuantización reticular: sirve como referencia reproducible de la técnica `A_16 Block-H4` con Extended Hamming `[16, 11, 4]`, incluyendo verificación de síndrome SECDED sobre 1.592.579.232 bloques y tablas CSR de desbordamiento consultables.
- Estudio de eficiencia energética en inferencia: con 11,668 J/tok y 42,103 W de media a 63 °C de pico, es útil para comparar coste energético por token frente a alternativas BF16 en el mismo hardware.
- Evaluación de estrategias de evolución sin gradiente: el autor documenta 15 pasos de ES sobre 168 tensores BF16 del bucle, lo que permite reproducir el ajuste fino con `zero-backprop-es` sin tocar los 24,46B de expertos enrutados.
- Pruebas de caché de expertos en MoE: la caché `HYST_2` con 86,07% de acierto en servicio y 94,75% de reducción de chatter previo al servicio (48,88% durante servicio) es un caso práctico para validar políticas de reemplazo frente a LRU.
- Benchmarking de decodificación B=1: el GEMV Triton fusionado con `A_16 Block-H4` sin materialización BF16 permite medir latencia y throughput en decodificación autoregresiva con un solo usuario, escenario típico de asistentes locales.
- Reproducción de verificación pre-registrada: la disposición `KILL_FALSIFIED` con 1 de 4 suites aprobadas y los recuentos pequeños (n=4, n=2 Pass@1) sirven como ejemplo metodológico de publicación transparente de resultados negativos.

## Benchmarks y rendimiento

| Metrica | Resultado | Notas |
|---|---|---|
| Throughput K=3 | 3,608 tok/s | Build de verificación previa al endurecimiento; sin rerun post-endurecimiento archivado |
| Mejora de throughput | +33,1% (de 2,71 a 3,608 tok/s) | GEMV Triton B=1 fusionado |
| Energía por token | 11,668025 J/tok | Frente a 24,69 J/tok previo (-52,7%) |
| Potencia media / pico térmico | 42,103 W / 63 °C | Host RTX 3080 Laptop clase 80 W |
| VRAM asignada en pico | 6,1063 GiB | Reservada 6,9629 GiB |
| Acierto de caché de expertos en servicio | 86,07% | Pool global `HYST_2`, 4.000 MiB |
| Reducción de chatter de intercambio | 94,75% pre-servicio / 48,88% en servicio | Frente a LRU |
| Errores de síndrome SECDED `[16, 11, 4]` | 0 en 1.592.579.232 bloques | 0 grupos fuera de rango |
| Deriva FP32 de gauges G1..G3 | 1,073e-6 | RMSNorm y permutación intra-KV |
| NLL Countdown K=3 | 1,262549 → 1,237713 | n=6, tras 15 pasos ES |
| Pass@1 Countdown | 1/4 → 2/4 (25% → 50%) | n=4 |
| Pass@1 GSM8K | 0/2 → 1/2 (0% → 50%) | n=2, con +0,008869 nats de NLL |
| NLL GSM8K K=4 | 1,281626 → 1,252984 | n=6 |
| NLL WikiText-2 | 2,888532 → 2,881669 | n=6 |
| Aceleración por hoisting L0..5 | 1,3451x | Deriva 0,0 en logits |
| Contracción post-K=3 a K=4 | rho4 = 0,676245 / cos34 = 0,267666 | Umbral exigido: rho4 < 0,618 y cos34 ≥ 0,75 (no cumplido) |

## Requisitos de hardware

- VRAM estimada para inferencia: 6,1063 GiB asignada en pico y 6,9629 GiB reservada, según la model card.
- GPU objetivo declarada: RTX 3080 Laptop (8 GiB, clase 80 W) con 31 GiB de RAM de sistema.
- Cabe en GPU de consumo de 8 GiB; no se documentan requisitos para GPUs de 6 GiB o inferiores.
- GPUs de centro de datos (A100, H100) no se mencionan en la información disponible; el diseño está orientado a hardware de consumo.
- Despliegue: carga vía `transformers` con `trust_remote_code=True`; el kernel Triton `B=1` `A_16 Block-H4` GEMV es específico de esta release. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Throughput y latencia: 3,608 tok/s y 11,668025 J/tok en decodificación B=1 sobre el host de referencia; sin datos de prefill ni de serving concurrente.
- Caché de expertos: pool global de 4.000 MiB con residencia mínima de 4 pasos y prefetch asíncrono H2D.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SilInkling-2-Mini Form A | 13,32B en safetensors del repo; 26,39B totales / 5,35B activos K=3 declarados para el base | no disponible | `A_16 Block-H4` con Extended Hamming `[16, 11, 4]`, 3-4 bits | apache-2.0 | Hugging Face, 1.147 descargas, 1 like |
| thinkingmachines/Inkling-2-Mini (base) | 26,39B totales / 26,07B texto / 5,35B activos K=3 | no disponible | BF16 sin cuantizar | apache-2.0 | Hugging Face |
| Alternativas de la misma categoría (MoE cuantizados para consumo) | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks comparativos frente a otras alternativas en la información proporcionada.

## Limitaciones y advertencias

- La disposición de verificación pre-registrada es `KILL_FALSIFIED` con 1 de 4 suites aprobadas: tres suites no superaron todos los umbrales estrictos (VRAM reservada 6,9629 GiB ≥ 6,5; recorte de chatter en servicio 48,88% < 60%; contracción K=4 con rho4 = 0,676245 ≥ 0,618 y cos34 = 0,267666 < 0,75; NLL GSM8K K=3 +0,008869 nats).
- Los recuentos de evaluación son muy pequeños (n=4 y n=2 en Pass@1), por lo que las tasas reportadas tienen alta varianza y no deben extrapolarse a producción.
- El throughput de 3,608 tok/s corresponde a una build de verificación previa al endurecimiento; no hay rerun archivado de la build post-auditoría, que añade resta exacta de delta CSR y comprobaciones CSR cacheadas por versión sin sincronización GPU-CPU por llamada.
- El modelo solo declara soporte de inglés (`en`); no se documentan capacidades multilingües.
- No se declaran capacidades de tool calling, function calling, visión, audio ni modo thinking explícito.
- La licencia es apache-2.0 heredada del modelo base, lo que permite uso comercial, pero conviene verificar los términos del modelo base en su propio repositorio.
- El uso requiere `trust_remote_code=True` y código personalizado (`custom_code`), lo que implica auditar el código remoto antes de desplegar.
- El kernel Triton y las tablas CSR son específicos de esta release; la portabilidad a otros backends de inferencia no está documentada.
- Riesgo de alucinación y sesgos: no se documentan evaluaciones de sesgo ni de toxicidad en la información disponible.
- Longitud de contexto no disponible, lo que impide planificar cargas con ventanas largas.
- Discrepancia entre los 13,32B parámetros del safetensors del repo y los 26,39B declarados para el modelo base; conviene tratarla como una diferencia de conteo o de empaquetado no aclarada en la información disponible.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/ahrazzle/SilInkling-2-Mini-FormA
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Licencia del modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini/blob/main/LICENSE
- Colección de LLMs cuantizados: https://huggingface.co/collections/ahrazzle/siliquant-stratified-lattice-quantized-llms-6b060e6988afd65942cd7768
- Repositorio GitHub de Siliquant: https://github.com/Moissanite-Labs/siliquant
