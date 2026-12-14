# akamotaco/gemma-4-31B-it-FITQ-4.0bpw

## Resumen

Gemma 4 31B-it FITQ 4.0 bpw es un checkpoint cuantizado del modelo multimodal `google/gemma-4-31B-it`, publicado por el usuario akamotaco en Hugging Face. Se trata de una versión comprimida a 4.0 bits por peso mediante el formato FITQ (Fewest-Instruction Trellis Quantization, versión 1.0), desarrollado por Morrowmake. El resultado es un contenedor único de 18,076 GB (16,83 GiB en disco) que conserva la torre de visión y es compatible de forma nativa con paralelismo tensorial en configuraciones TP=1, TP=2 y TP=4.

El modelo base es un transformer denso multimodal de 60 capas con 256K tokens de contexto nativo, compuesto por 50 capas de atención deslizante y 10 capas de atención global con esquema `k_eq_v`. Al ser una cuantización, no introduce capacidades nuevas: su propósito es reducir los requisitos de memoria del modelo original para que quepa en una única GPU de 24 GB o se reparta entre dos GPUs de 16-20 GB, manteniendo la fidelidad de distribución respecto al BF16 original.

La relevancia de este checkpoint radica en su receta de cuantización conservadora: precisión mixta guiada por Hessian en las 60 capas, torre de visión en INT8 y verificación completa de los 1.430 tensores. La evaluación retenida reporta una coincidencia Top-1 del 86,09 % y un incremento de perplejidad de solo +1,94 % frente al original, con un rendimiento especialmente sólido en dominios de matemáticas y tool calling.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal (60 capas; 50 de atención deslizante + 10 de atención global con `k_eq_v`) |
| Parámetros totales | 31B (heredados del modelo base `google/gemma-4-31B-it`) |
| Parámetros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 256K tokens nativos |
| Tipos de cuantización | FITQ 1.0 a 4.0 bpw; precisión mixta con formatos `t3`, `t3p5`, `t4`, `t5`, `t6`, `plain8`, `int8row`, `exact` y `signs`; torre de visión en INT8 |
| Idiomas soportados | No disponible (la model card no especifica idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | Contenedor único `model.fitq` (18,076 GB; 16,275 GiB de pesos de texto en GPU) |

## Arquitectura y entrenamiento

El modelo base es un transformer denso multimodal de 60 capas que combina 50 capas de atención deslizante con 10 capas de atención global, empleando el esquema `k_eq_v` (igualdad entre key y value). Incorpora una torre de visión embebida con 356 tensores, lo que habilita la modalidad image-text-to-text. El contexto nativo es de 256K tokens.

El proceso de cuantización se realizó desde los pesos BF16 del modelo original con el conversor oficial de Morrowmake/fitq sobre una NVIDIA RTX PRO 6000 Blackwell de 96 GB de VRAM. Se aplicó una asignación de precisión mixta guiada por Hessian de dos lados (`H_in` + `H_out`) más Hessian en la cabeza de salida, con el corpus de calibración empaquetado de 6 dominios (chat, code, math, multilingual, structured, tools; 256 filas × 2.048 tokens = 524.288 tokens). La configuración `--tp-safe 4` limita los bloques de rotación de Hadamard en las proyecciones con sharding por columnas para que el paralelismo tensorial no corte bloques de rotación. La verificación `fitq verify` cubrió los 1.430 tensores con 5.147.872 escalas FP16 finitas y cero reejecuciones por truncamiento del encoder.

## Capacidades

- Generación de texto y razonamiento conversacional multi-turno.
- Comprensión de imágenes y texto (pipeline image-text-to-text) gracias a la torre de visión INT8 incluida.
- Generación de código y matemáticas, con buen comportamiento observado en la evaluación de cuantización (Top-1 del 91,29 % en código y 97,49 % en matemáticas en modo A8).
- Soporte de tool calling y function calling, con Top-1 del 94,43 % en el dominio `tools` (A8).
- Razonamiento multi-paso y uso en agentes, heredado del modelo base.
- Capacidades multilingües, con Top-1 del 79,17 % en el dominio `multilingual` (A8).
- Compatibilidad con paralelismo tensorial nativo (TP=1, TP=2, TP=4).
- No se documentan capacidades de audio ni modo thinking explícito en la información disponible.

## Casos de uso

- Despliegue en una única GPU de consumo alta: con 16,275 GiB de pesos de texto, el checkpoint cabe en una RTX 4090 (24 GB) o en sistemas de memoria unificada, permitiendo servir el modelo completo sin infraestructura de centro de datos.
- Servicio multi-GPU económico: el soporte TP=2 con ~8,14 GiB por GPU permite repartir el modelo entre dos GPUs de 16-20 GB manteniendo el contexto nativo de 256K, útil para clústeres pequeños o estaciones de trabajo.
- Asistentes conversacionales de contexto largo: los 256K tokens nativos permiten gestionar historiales extensos, documentos largos o conversaciones multi-turno sin truncamiento agresivo.
- Análisis de documentos con imagen y texto: la torre de visión INT8 permite procesar capturas, diagramas o formularios junto con instrucciones textuales en un mismo pipeline.
- Automatización con tool calling: el buen rendimiento en el dominio `tools` (Top-1 del 94,43 %) lo hace adecuado para agentes que invocan APIs y funciones estructuradas.
- Generación de código en producción: el rendimiento en el dominio `code` (Top-1 del 91,29 %, con mejora de perplejidad de -6,67 % respecto al original) respalda su uso en asistentes de programación y pipelines de CI/CD.
- Razonamiento matemático y resolución de problemas: el dominio `math` apenas se degrada (Top-1 del 97,49 %, ΔPPL de -1,00 %), lo que lo hace apto para tutoría o verificación de cálculos.

## Benchmarks y rendimiento

La model card no reporta benchmarks estándar (MMLU, HumanEval, GSM8K). Sí incluye la evaluación de fidelidad de cuantización `fitq eval` frente al BF16 original sobre un conjunto retenido de 6 dominios (48 documentos, 1.702 de longitud de secuencia, 33.087 tokens puntuados, 19.477 tokens de alta confianza con p≥0,90, acumulación FP32).

| Modo | KL media | KL macro | KL mediana | Rev KL | Top-1 | Top-5 | HC flips (p≥0,90) | ΔPPL vs original |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| FITQ 4.0 bpw — A8 | 0,3515 | 0,3076 | 0,1502 | 0,3478 | 86,09 % | 96,67 % | 1,98 % (386) | +1,94 % |
| FITQ 4.0 bpw — A16 | 0,3431 | 0,3007 | 0,1404 | 0,3441 | 85,99 % | 96,58 % | 1,87 % (364) | +1,35 % |

Desglose por dominio (A8, FP32):

| Dominio | Docs | Tokens puntuados | KL media | Top-1 | HC flips | ΔPPL |
|---|---:|---:|---:|---:|---:|---:|
| chat | 8 | 8.931 | 0,6379 | 76,36 % | 3,55 % (144) | +7,63 % |
| code | 8 | 5.513 | 0,2487 | 91,29 % | 1,82 % (76) | -6,67 % |
| math | 8 | 6.415 | 0,0258 | 97,49 % | 0,04 % (2) | -1,00 % |
| multilingual | 8 | 6.093 | 0,5364 | 79,17 % | 4,25 % (112) | +1,79 % |
| structured | 8 | 3.910 | 0,1981 | 88,31 % | 1,66 % (39) | +6,06 % |
| tools | 8 | 2.225 | 0,1590 | 94,43 % | 0,73 % (13) | +3,90 % |

No se han publicado resultados de benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM estimada: 16,275 GiB de pesos de texto en GPU; el contenedor completo ocupa 16,83 GiB en disco y 18,076 GB de tamaño de archivo.
- GPU única: cabe en una GPU de 24 GB o superior (por ejemplo, RTX 4090, RTX PRO 6000 Blackwell) dejando margen para el contexto completo de 256K.
- Multi-GPU: con TP=2 se reparte en ~8,14 GiB por GPU, válido para 2× 20 GB o 2× 16 GB; también admite TP=4.
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB) o superiores; en GPUs de 16 GB requeriría reparto entre dos unidades.
- Opciones de despliegue: el formato es específico de FITQ (librería `fitq`), por lo que requiere el runtime de Morrowmake/fitq; no se indica compatibilidad con vLLM, llama.cpp, Ollama o TGI en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato / cuantización | Licencia | Notas |
|---|---|---|---|---|---|
| akamotaco/gemma-4-31B-it-FITQ-4.0bpw | 31B | 256K | FITQ 4.0 bpw (18,076 GB) | Apache 2.0 | Checkpoint cuantizado, TP-safe |
| google/gemma-4-31B-it | 31B | 256K | BF16 | Apache 2.0 (según model card) | Modelo base original |
| Alternativas de 31B cuantizadas a ~4 bpw | No disponible | No disponible | No disponible | No disponible | No se dispone de datos comparables en la información proporcionada |

## Limitaciones y advertencias

- Es una cuantización, no un modelo nuevo: hereda todos los sesgos y limitaciones del modelo base `google/gemma-4-31B-it`.
- Riesgo de alucinación inherente al modelo base; la cuantización añade una degradación adicional medible (ΔPPL global de +1,94 % en A8 y +1,35 % en A16).
- El dominio `chat` es el más afectado: KL media de 0,6379, Top-1 del 76,36 % y ΔPPL de +7,63 %, con 144 flips de alta confianza; conviene revisar la calidad en conversación antes de producción.
- El dominio `structured` también muestra degradación (ΔPPL de +6,06 %), relevante para salidas JSON o formatos estrictos.
- El dominio `multilingual` presenta la mayor KL macro (0,7733) y Top-1 del 79,17 %, lo que sugiere mayor sensibilidad en idiomas distintos del inglés.
- La licencia Apache 2.0 se indica en la model card del checkpoint, pero conviene verificar los términos del modelo base de Google antes de uso comercial.
- El formato FITQ requiere el runtime específico de Morrowmake; no se documenta compatibilidad con ecosistemas de inferencia estándar, lo que limita la portabilidad.
- No se especifican los idiomas soportados en la información disponible.

## Enlaces

- Hugging Face del checkpoint: https://huggingface.co/akamotaco/gemma-4-31B-it-FITQ-4.0bpw
- Modelo base: https://huggingface.co/google/gemma-4-31B-it
- Repositorio FITQ (Morrowmake): https://github.com/Morrowmake/fitq
