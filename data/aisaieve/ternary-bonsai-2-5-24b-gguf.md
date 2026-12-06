# Aisaieve/Ternary-Bonsai-2.5-24B-GGUF

## Resumen

Ternary-Bonsai-2.5-24B es un modelo de lenguaje derivado de `prism-ml/Ternary-Bonsai-2.5-27B`, publicado por Aisaieve en formato GGUF cuantizado en ternario (1.58 bits por peso, etiquetado como "1.75-bit" en los tags). Se obtiene eliminando 8 capas intermedias del modelo docente de 64 capas, dando como resultado un transformer híbrido de 56 capas y 23.851.848.896 parámetros (23,85 B), con 14 capas de atención completa. Los pesos se copian byte a byte del docente cuantizado, sin entrenamiento de recuperación.

El modelo está pensado para inferencia en dispositivo (on-device) con llama.cpp, y su repo ocupa 16 GB con tres variantes de pesos ternarios de aproximadamente 4,95 GiB cada una. La propuesta es ofrecer un modelo de ~24 B en un espacio de almacenamiento muy reducido, a costa de una pérdida medible de capacidad: MMLU cae 10,2 puntos porcentuales respecto al docente de 27 B y HellaSwag 4,75 pp, brechas que el autor califica de significativas.

Es relevante porque documenta de forma explícita y medible el compromiso entre poda estructurada, cuantización ternaria extrema y calidad resultante, con métricas de calibración (ECE, temperatura) y de velocidad de decodificación (34,70 t/s en tg128 frente a 28,65 t/s del docente en el mismo hardware). La licencia Apache-2.0 permite uso comercial, aunque el autor advierte que no es una release oficial de Prism ML.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer híbrido con atención completa en 14 de 56 capas (hybrid-attention), derivado por poda de profundidad del docente de 64 capas |
| Parámetros totales | 23.851.848.896 (23,85 B) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Ternaria PTQ1_0, 1.58 bits por peso (etiquetada como 1.75-bit); solo se publica esta cuantización |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo es un transformer híbrido de 56 capas, de las cuales 14 mantienen atención completa. Se construye por poda de profundidad estructurada: se eliminan las capas 9, 10, 15, 16, 17, 28, 29 y 31 del docente de 64 capas y 26,90 B parámetros. No hay entrenamiento de recuperación ni ajuste fino tras la poda; los pesos se copian byte a byte desde el GGUF ternario PTQ1_0 del modelo base. La cuantización es ternaria con bloques de 1,58 bits por peso (PTQ1_0), lo que reduce el tamaño a 4,95 GiB frente a los 5,58 GiB del docente, un 11,3% menos.

El autor publica tres variantes con el mismo esqueleto de 56 capas y presupuesto de borrado idéntico (8 capas eliminadas, 56 conservadas, 14 de atención completa), que difieren únicamente en qué capas concretas se eliminan: v1 (capas 9, 10, 15, 16, 17, 28, 29, 31), n2 o Terse (9, 10, 15, 16, 17, 28, 31, 46) y m1p o Flat (9, 10, 15, 16, 17, 31, 45, 46). Las tres pasan un test MMLU pareado con p = 0,81 / 0,54 / 0,54, es decir, son indistinguibles en capacidad y difieren en cadencia de generación. Cada variante tiene un LoRA abliterated correspondiente. No se documentan datos de entrenamiento (número de tokens, composición del dataset) ni etapas de RLHF/DPO en la información disponible, ya que el proceso es puramente de poda sobre un modelo preentrenado.

## Capacidades

- Generación de texto conversacional en inglés, con tres "voces" diferenciadas por ritmo y longitud de frase.
- Razonamiento y conocimiento general medido en MMLU (67,80% en v1, 69,20% en m1p) y HellaSwag (70,43% en v1).
- Roleplay y diálogo multi-turno: v1 es la única variante con evaluación RP-Bench completa (2,40 sobre 5).
- Estilo controlable: n2 produce respuestas más cortas (termina ~47 palabras antes en 8 de 8 aperturas) y m1p genera frases más cortas (10,3 palabras de media) y ritmo uniforme, sin guiones largos en 40 muestras.
- Capacidad de calibración explícita: se publican ECE y temperatura de calibración (T = 1,83 en v1, 1,52 en n2, 1,44 en m1p) para usar la confianza del modelo en tareas de gating.
- Inferencia en dispositivo mediante llama.cpp, con variantes compatibles con endpoints.
- Soporte de tool calling / function calling: no disponible en la información.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información.
- Capacidades multilingües: solo inglés declarado.
- Capacidades especiales (visión, audio, modo thinking): no disponible en la información.

## Casos de uso

- Asistente conversacional en dispositivo: el modelo cabe en 4,95 GiB y corre en una RTX 4060 Laptop de 8 GB a 34,70 t/s en tg128, lo que permite desplegar un asistente de ~24 B en portátiles sin conexión a la nube.
- Roleplay y narrativa interactiva: v1 tiene una puntuación RP-Bench de 2,40 sobre 5 y un estilo medido (11,6 palabras por frase, 0,17 de proporción de diálogo), adecuado para generar ficción conversacional con control de cadencia.
- Generación de diálogo compacto: la variante n2 (Terse) reduce la longitud de salida en ~47 palabras por turno y baja la proporción de diálogo a 0,12, útil en interfaces con espacio limitado o respuestas de baja latencia.
- Narración rápida y staccato: m1p (Flat) produce las frases más cortas (10,3 palabras) y ritmo uniforme, apropiado para resúmenes, subtítulos o guiones con estilo seco.
- Despliegue en entornos con RAM limitada: con 15,8 GB de RAM y GPU de 8 GB se obtienen 584,43 t/s en pp512 y 34,70 t/s en tg128, lo que hace viable servir el modelo en hardware de consumo.
- Experimentación con cuantización ternaria: el modelo sirve como referencia reproducible para estudiar el impacto de la poda de profundidad sobre calibración (ECE de 12,15% en v1 frente a 7,65% en n2) y sobre la distribución de salida (KLD 0,2545, acuerdo top-1 del 78,53%).
- Filtrado con umbral de confianza: dado que se publica la temperatura de calibración, se puede usar la probabilidad del modelo para descartar respuestas de baja confianza, corrigiendo el sesgo de sobreconfianza de v1 (16% de sus errores a confianza ≥0,9) dividiendo por 1,83.

## Benchmarks y rendimiento

Mediciones realizadas en i7-12650H / 15,8 GB RAM / RTX 4060 Laptop 8 GB, fork de llama.cpp PrismML `b12262`, corpus wikitext-2-raw v1 test.

| Métrica | Docente 27B | 24B v1 | n2 (Terse) | m1p (Flat) | 22B (hermano menor) |
|---|---:|---:|---:|---:|---:|
| Capas / parámetros | 64 / 26,90 B | 56 / 23,85 B | 56 / 23,85 B | 56 / 23,85 B | 52 / 22,32 B |
| Capas de atención completa | 16 | 14 | 14 | 14 | 14 |
| Tamaño | 5,58 GiB | 4,95 GiB | 4,95 GiB | 4,95 GiB | 4,63 GiB |
| PPL@512×8 | 12,1476 | 11,2064 | 11,4616 | 11,5898 | 11,9528 |
| KLD@512 (docente‖modelo) | — | 0,2545 ± 0,0099 | — | — | 0,3597 ± 0,0117 |
| Acuerdo top-1@512 | 99,951% (self) | 78,53% | — | — | 74,27% |
| HellaSwag 1204 | — | 848 (70,43%) | 852 (70,76%) | 840 (69,77%) | 798 (66,28%) |
| MMLU 500 (zero-shot) | 390 (78,00%) | 339 (67,80%) | 342 (68,40%) | 346 (69,20%) | 284 (56,80%) |
| ECE (cuatro vías, 15 bins) | 7,73% | 12,15% | 7,65% | 7,39% | — |
| Temperatura de calibración T (2-fold) | 1,84 | 1,83 | 1,52 | 1,44 | — |
| RP-Bench global /5 | — | 2,40 | no ejecutado | no ejecutado | 1,70 |
| tg128 | 28,65 ± 1,37 t/s | 34,70 ± 1,40 t/s | igual | igual | 36,13 ± 1,45 t/s |
| pp512 | 414,89 ± 15,40 t/s | 584,43 ± 30,45 t/s | igual | igual | 573,74 ± 44,72 t/s |

Notas del autor: la PPL inferior al docente no es una mejora, ya que el KLD de 0,2545 y el acuerdo top-1 del 78,53% indican que la distribución ya no es la misma (uno de cada cinco tokens greedy difiere). La brecha de −10,2 pp en MMLU (p = 6,5 × 10⁻⁷) es significativa. Las diferencias entre las tres variantes (4 ítems MMLU, 12 ítems HellaSwag) están dentro del ruido y no deben usarse para elegir build.

## Requisitos de hardware

- VRAM estimada: ~5 GiB para los pesos en PTQ1_0 (4,95 GiB de archivo), más overhead de contexto y KV cache; el autor ejecuta con éxito en una GPU de 8 GB.
- GPU recomendadas: RTX 4060 Laptop 8 GB validada por el autor; por capacidad de memoria, cualquier GPU con ≥6-8 GB de VRAM puede alojar los pesos, aunque no se han publicado mediciones en A100, H100 u otras.
- Cabe en GPU de consumo: sí, validado en RTX 4060 Laptop 8 GB con 15,8 GB de RAM de sistema.
- Opciones de despliegue: llama.cpp (fork PrismML `b12262` recomendado por el autor), formato GGUF; compatible con endpoints. No se documentan vLLM, TGI ni Ollama.
- Latencia y throughput medidos: 34,70 ± 1,40 t/s en tg128 y 584,43 ± 30,45 t/s en pp512 en el hardware de referencia, un 21,1% más rápido en decodificación que el docente de 27 B (28,65 t/s).

## Comparativa con modelos similares

| Modelo | Parámetros | Capas | Tamaño | MMLU 500 | HellaSwag 1204 | Licencia | Disponibilidad |
|---|---:|---:|---:|---:|---:|---|---|
| Ternary-Bonsai-2.5-24B v1 | 23,85 B | 56 | 4,95 GiB | 339 (67,80%) | 848 (70,43%) | Apache-2.0 | GGUF en HF |
| Ternary-Bonsai-2.5-24B n2 | 23,85 B | 56 | 4,95 GiB | 342 (68,40%) | 852 (70,76%) | Apache-2.0 | GGUF en HF |
| Ternary-Bonsai-2.5-24B m1p | 23,85 B | 56 | 4,95 GiB | 346 (69,20%) | 840 (69,77%) | Apache-2.0 | GGUF en HF |
| Ternary-Bonsai-2.5-22B (hermano menor) | 22,32 B | 52 | 4,63 GiB | 284 (56,80%) | 798 (66,28%) | no disponible | GGUF en HF |
| Docente Ternary-Bonsai-2.5-27B | 26,90 B | 64 | 5,58 GiB | 390 (78,00%) | no disponible | no disponible | GGUF en HF |

Los tres builds de 24 B son estadísticamente indistinguibles en capacidad (p = 0,81 / 0,54 / 0,54 en MMLU pareado) y se diferencian solo en estilo. El hermano de 22 B rinde claramente peor (56,80% en MMLU, 1,70 en RP-Bench) y el docente de 27 B supera a todos en MMLU con 78,00%.

## Limitaciones y advertencias

- Pérdida de capacidad significativa: MMLU cae 10,2 pp y HellaSwag 4,75 pp respecto al docente, con p = 6,5 × 10⁻⁷ en MMLU; el autor lo califica explícitamente como "no es poda gratis".
- Distribución alterada: KLD de 0,2545 y acuerdo top-1 del 78,53% implican que uno de cada cinco tokens greedy difiere del docente, pese a una PPL aparentemente mejor.
- Sobreconfianza en v1: ECE de 12,15% y 16% de sus errores a confianza ≥0,9; el autor recomienda dividir la confianza por 1,83 antes de usarla para gating, o emplear n2 / m1p.
- Solo inglés: el campo `language` declara únicamente `en`; no se documenta soporte multilingüe.
- Solo una cuantización: todos los números se refieren exclusivamente a PTQ1_0 (1,58 bpw); no se probaron builds bf16, Q8_0 ni Q4 del mismo base.
- Evaluación incompleta en n2 y m1p: no tienen puntuación RP-Bench, tasa de bucles ni tasa de EOS; no debe transferirse el comportamiento de roleplay de v1 a estas variantes.
- Longitud de contexto no documentada en la información disponible.
- No es una release oficial de Prism ML: es un modelo modificado con cambios declarados bajo Apache-2.0 §4(b); no debe implicarse respaldo del autor original.
- Riesgo de alucinación: no se publican métricas específicas de factualidad más allá de MMLU y HellaSwag; la calibración imperfecta de v1 agrava el riesgo en producción.
- Protocolo de evaluación revisado: los valores absolutos antiguos de MMLU no son citables (el banco de preguntas previo tenía un bug de truncamiento; el docente se movió +33 ítems al reconstruirlo).
- PPL no sirve para elegir variante: la dispersión entre builds (0,02-0,03 nats) está dentro del error estándar (0,11 a 4.096 tokens); se recomienda elegir por "voz".

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Aisaieve/Ternary-Bonsai-2.5-24B-GGUF
- Modelo base: https://huggingface.co/prism-ml/Ternary-Bonsai-2.5-27B-gguf
- llama.cpp (fork PrismML, build `b12262`): no disponible como enlace directo en la información proporcionada
- Informe técnico del autor (§23): no disponible como enlace directo en la información proporcionada
- Paper, blog o demo adicionales: no disponible en la información proporcionada
