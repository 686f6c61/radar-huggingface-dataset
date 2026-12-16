# MaskYuan/Moire-EXL3-80B-122B

## Resumen

Moiré-EXL3-80B-122B es un repositorio de checkpoints cuantizados en EXL3 (formato de ExLlamaV3) que empaqueta los expertos enrutados de dos modelos MoE de Qwen: Qwen3-Next-80B-A3B (Instruct y Thinking) y Qwen3.5-122B-A10B. El autor, MaskYuan, aplica compresión de baja precisión a las matrices de expertos para que todos los expertos enrutados quepan en una sola GPU, evitando el offloading a CPU o la fragmentación en múltiples dispositivos. El repositorio incluye cuatro checkpoints: Q80 y Q122 orientados a contexto largo, y Q80T y Q122T como previsualizaciones de modo thinking.

La propuesta es relevante porque reduce el peso de los expertos enrutados entre 6,35x y 7,85x respecto a BF16: Q80 pasa de 154,62 GB a 19,71 GB y Q122 de 231,93 GB a 30,80 GB. Con ello, Q80 cabe en una RTX 4090 de 24 GiB con ventana de 851.968 tokens, y Q122 cabe en una L40S con ventana de 1.572.864 tokens, ambos con escalado YaRN y caché KV cuantizada. La licencia es Apache 2.0, heredada de los modelos base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (derivada de Qwen3-Next y Qwen3.5) |
| Parametros totales | 80B (Q80/Q80T) y 122B (Q122/Q122T) |
| Parametros activos | 3B (Q80/Q80T) y 10B (Q122/Q122T) |
| Longitud de contexto | 262.144 tokens nativos; hasta 851.968 (Q80) y 1.572.864 (Q122) con YaRN y KV cuantizada |
| Tipos de cuantizacion | EXL3 (baja precisión, formato ExLlamaV3) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato EXL3 (shards) |

## Arquitectura y entrenamiento

Los checkpoints derivan de tres modelos base: Qwen3-Next-80B-A3B-Instruct, Qwen3-Next-80B-A3B-Thinking y Qwen3.5-122B-A10B. Q80 y Q80T tienen 48 capas de texto, hidden size 2.048, 512 expertos enrutados con 10 activos por token y 16 cabezas de query frente a 2 de KV. Q122 y Q122T mantienen 48 capas, hidden size 3.072, 256 expertos enrutados con 8 activos por token y 32 cabezas de query frente a 2 de KV. La cuantización EXL3 comprime las matrices de expertos antes de la inferencia; cuando el router selecciona un experto distinto, la GPU lee sus pesos empaquetados directamente de la memoria del dispositivo.

Q80T incorpora una cabeza de salida rank-16 separada en `head/`, mientras que Q122T incluye el adaptador fusionado en sus seis shards. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO en los modelos base. La innovación destacable es la compresión de expertos enrutados con EXL3, que permite mantener todos los expertos residentes en una única GPU.

## Capacidades

- Generación de texto y razonamiento, con variantes thinking (Q80T, Q122T) y no thinking (Q80, Q122).
- Contexto largo: ventanas de 262.144 tokens nativos y hasta 851.968 (Q80) y 1.572.864 (Q122) con YaRN y KV cuantizada.
- Razonamiento matemático y de sentido común: evaluado en AIME, GPQA y MMLU-Pro.
- Generación de código: evaluado en HumanEval, MBPP y LiveCodeBench.
- Recuperación en contexto largo: evaluado con RULER a 512K.
- Capacidades multilingües: no disponible.
- Soporte de tool calling y agentes: no disponible en la información proporcionada.

## Casos de uso

- Análisis de documentos extensos en una sola GPU: Q80 puede procesar hasta 851.968 tokens en una RTX 4090 de 24 GiB, lo que permite resumir o consultar libros completos, expedientes o bases de código sin fragmentar el contexto.
- Recuperación de información en corpus masivos: Q122 alcanza 1.572.864 tokens en una L40S, adecuado para búsqueda de aguja en heno sobre archivos históricos o legales.
- Razonamiento matemático en producción: las variantes thinking (Q80T, Q122T) obtienen 86,67% y 90,00% en AIME con presupuesto de 48K, útiles para tutoría o verificación de cálculos.
- Generación de código asistida: Q80 resolvió 147/164 problemas de HumanEval y 229/257 de MBPP, apto para autocompletado y revisión de código en pipelines de CI/CD.
- Evaluación de calidad de modelos cuantizados: el repositorio publica resultados pareados frente a BF16, útil para investigadores que comparan pérdida de precisión por cuantización.
- Despliegue en infraestructura de gama media: al caber Q80 en una RTX 4090 y Q122 en una L40S, permite servir modelos MoE de 80B-122B sin clústeres multi-GPU.
- Modo thinking para tareas de razonamiento multi-paso: Q122T con presupuesto de 64K resuelve problemas adicionales de LiveCodeBench, adecuado para depuración compleja.

## Benchmarks y rendimiento

| Modelo | GPU | Recuperación (tokens de entrada) | Decode corto | Memoria pico |
|---|---|---|---|---|
| Q80 | RTX 4090, límite 24 GiB | 851.944 | 165,97 tokens/s | 23,976 GiB |
| Q122 | L40S | 1.572.352 | 149,85 tokens/s | 43,570 GiB |

Calidad en contexto largo: Q122 obtuvo 79,74% en RULER a 512K frente a 81,15% de BF16 (26 pares de longitud emparejada en 13 tareas; nueve tareas empatadas). Q122 retuvo el 97,63% de la puntuación BF16 en promedio en MMLU-Pro, GPQA y AIME. Q80 resolvió 147/164 en HumanEval y 229/257 en MBPP, frente a 153 y 227 de BF16.

Evaluación thinking a 32K (1.441 preguntas): Q80T 75,92% frente a 78,63% de BF16 (brecha de 2,71 pp); Q122T 84,11% frente a 84,66% de BF16 (brecha de 0,56 pp). Subir el límite de salida de 32K a 48K añadió diez respuestas correctas por modelo; a 64K, Q122T resolvió dos problemas adicionales de LiveCodeBench.

| Benchmark | Items | Q80T 32K | Q80T 48K | Q80T 64K | Q122T 32K | Q122T 48K | Q122T 64K |
|---|---:|---:|---:|---:|---:|---:|---:|
| AIME | 60 | 78,33 | 86,67 | 86,67 | 88,33 | 90,00 | 90,00 |
| GPQA | 198 | 71,72 | 71,72 | 71,72 | 82,32 | 83,84 | 83,84 |
| MMLU-Pro | 1.001 | 81,82 | 81,82 | 81,82 | 87,81 | 87,81 | 87,81 |
| LiveCodeBench | 182 | 47,25 | 50,00 | 50,00 | 64,29 | 67,58 | 67,58 |

## Requisitos de hardware

- VRAM estimada: Q80 19,32 GiB de pesos (23,976 GiB pico en RTX 4090); Q122 33,72 GiB de pesos (43,570 GiB pico en L40S); Q80T 20,47 GiB; Q122T 39,07 GiB.
- GPU recomendadas: RTX 4090 (24 GiB) para Q80; L40S para Q122; H100 para ejecuciones sharded de referencia.
- Cabe en consumer GPU: Q80 sí, en RTX 4090 con 25 MiB de margen bajo el límite de 24 GiB; Q122 no cabe en consumer de 24 GiB.
- Opciones de despliegue: ExLlamaV3 (formato EXL3); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 165,97 tokens/s en decode corto para Q80 en RTX 4090; 149,85 tokens/s para Q122 en L40S.
- El contexto largo requiere escalado YaRN y caché KV cuantizada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Moiré Q80 | 80B totales / 3B activos | 851.968 tokens (con YaRN) | Apache 2.0 | Hugging Face, EXL3 |
| Qwen3-Next-80B-A3B (BF16) | 80B / 3B | 262.144 tokens | Apache 2.0 | Hugging Face |
| Moiré Q122 | 122B / 10B | 1.572.864 tokens (con YaRN) | Apache 2.0 | Hugging Face, EXL3 |
| Qwen3.5-122B-A10B (BF16) | 122B / 10B | 262.144 tokens | Apache 2.0 | Hugging Face |

Frente a sus padres BF16, Moiré reduce el peso de expertos enrutados entre 6,35x y 7,85x y amplía la ventana efectiva con YaRN, a costa de una pérdida de calidad medida (1,41 pp en RULER a 512K para Q122; 2,71 pp en evaluación thinking a 32K para Q80T).

## Limitaciones y advertencias

- Pérdida de calidad por cuantización: Q122 cae 1,41 pp en RULER a 512K frente a BF16, con degradaciones notables en tareas de palabras frecuentes (-33,33 pp), seguimiento de variables (-20 pp) y palabras comunes (-15 pp).
- En modo thinking a 32K, Q80T responde 39 preguntas menos correctamente que su padre BF16.
- El contexto largo (más allá de 262.144 tokens) exige YaRN y caché KV cuantizada, lo que añade configuración y puede afectar al rendimiento.
- Q122 no cabe en GPUs consumer de 24 GiB; requiere L40S o superior.
- No se dispone de información sobre idiomas soportados, sesgos, riesgo de alucinación ni soporte de tool calling.
- Licencia Apache 2.0: permite uso comercial, pero se heredan las condiciones de los modelos base de Qwen.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; madurez y soporte comunitario limitados.

## Enlaces

- Hugging Face: https://huggingface.co/MaskYuan/Moire-EXL3-80B-122B
- Checkpoint Q80: https://huggingface.co/MaskYuan/Moire-EXL3-80B-122B/tree/main/long-context/Q80
- Checkpoint Q122: https://huggingface.co/MaskYuan/Moire-EXL3-80B-122B/tree/main/long-context/Q122
- Checkpoint Q80T: https://huggingface.co/MaskYuan/Moire-EXL3-80B-122B/tree/main/release/Q80T-RFT4-CE
- Checkpoint Q122T: https://huggingface.co/MaskYuan/Moire-EXL3-80B-122B/tree/main/release/Q122T-Step46
- Configuración de contexto largo: https://huggingface.co/MaskYuan/Moire-EXL3-80B-122B/blob/main/long-context/README.md
- Resultados JSON: https://huggingface.co/MaskYuan/Moire-EXL3-80B-122B/blob/main/long-context/results.json
- Notas de evaluación: https://huggingface.co/MaskYuan/Moire-EXL3-80B-122B/blob/main/evaluation/README.zh.md
- Resultados pareados: https://huggingface.co/MaskYuan/Moire-EXL3-80B-122B/blob/main/evaluation/paired.json
- Demo: https://huggingface.co/MaskYuan/Moire-EXL3-80B-122B/blob/main/release/demo.py
- Modelo base Qwen3-Next-80B-A3B-Thinking: https://huggingface.co/Qwen/Qwen3-Next-80B-A3B-Thinking
- Modelo base Qwen3.5-122B-A10B: https://huggingface.co/Qwen/Qwen3.5-122B-A10B
