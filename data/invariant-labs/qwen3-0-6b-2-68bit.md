# invariant-labs/Qwen3-0.6B-2.68bit

## Resumen

Qwen3-0.6B-2.68bit es una cuantización extrema de pesos completa del modelo Qwen3-0.6B de Alibaba, desarrollada por invariant-labs. El artefacto empaqueta los 596 millones de parámetros del modelo base en 199.349.579 bytes (2,68 bits por peso), combinando un cuerpo a 2 bits, una tabla de embeddings atada a 4 bits y normas en precisión fp16. A diferencia de las cuantizaciones GGUF convencionales, los códigos se entrenaron mediante destilación de conocimiento on-policy en lugar de ajustarse a posteriori, lo que preserva parcialmente el razonamiento matemático en cadena a esta anchura de bits.

El modelo está especializado en matemáticas: mantiene el 59,20 % en GSM8K con modo think frente al 63,20 % del FP16, pero sacrifica 12,9 puntos de MMLU y aproximadamente la mitad de su capacidad de código. Esto refleja la composición del corpus de destilación: unos 71,5 millones de tokens de rollouts sobre prompts de GSM8K más unos 30 millones de texto general, sin datos de código.

Es relevante como demostración de que la destilación on-policy permite conservar capacidades de razonamiento a densidades de bits donde las cuantizaciones post-hoc colapsan (las variantes UD-IQ1_S, UD-IQ1_M y UD-IQ2_XXS obtienen 0,00-1,60 en GSM8K think). No obstante, el repositorio no incluye kernels de bajo bit: es un formato de almacenamiento con un decodificador exacto que se ejecuta a velocidad y memoria fp16 tras desempaquetar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3-0.6B), pesos empaquetados en formato de bajo bit |
| Parametros totales | 596.049.920 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base Qwen3-0.6B; no especificada en la model card) |
| Tipos de cuantizacion | Cuerpo a 2 bits, embeddings atados a 4 bits, normas en fp16; media de 2,68 bits/peso |
| Idiomas soportados | en (evaluación centrada en inglés; multilingüe no probado) |
| Licencia | apache-2.0 |
| Formato de pesos | Artefacto empaquetado propietario (`packed.pt` + `reload.json` + `ledger.json`); se desempaqueta a un directorio estándar de `transformers` en fp16 |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-0.6B, un transformer denso de 596 millones de parámetros. La cuantización no sigue el enfoque clásico de ajuste post-hoc: los códigos de bajo bit se entrenaron con destilación de conocimiento on-policy, es decir, generando rollouts del propio modelo cuantizado y alineándolos con las distribuciones del modelo FP16 de referencia. El corpus de destilación comprende aproximadamente 71,5 millones de tokens de rollouts sobre prompts de GSM8K (29.930 rollouts de GSM8K y MATH, ambos modos de razonamiento, publicados como dataset) más unos 30 millones de tokens de texto general, sin datos de código.

El empaquetado distribuye el presupuesto de bytes de forma asimétrica: 187.891.712 bytes en códigos, 11.166.848 bytes en estadísticas de grupo, 65.536 bytes en normas y nada retenido en fp16. La carga en frío es exacta y verificable: `reload.json` registra que los pesos decodificados, los logits de sonda y los tokens de sonda greedy coinciden bit a bit, con hash `packed_sha256` 7480b1f9e8975b0f0b3a6282c78af2b3e7eb496a01c668270f56a20cc8bd8271. No hay kernel fusionado de bajo bit en el repositorio; la inferencia decodificada corre a velocidad y memoria fp16.

## Capacidades

- Generación de texto en inglés con razonamiento matemático en cadena (modo think) y sin cadena (modo nothink).
- Resolución de problemas aritméticos y de matemáticas de nivel escolar (GSM8K, MATH), su punto fuerte tras la destilación.
- Razonamiento de sentido común básico (ARC-easy 51,39; ARC-challenge 25,94; HellaSwag 32,59; PIQA 63,28; WinoGrande 52,57).
- Generación de código limitada: HumanEval think 23,78 y MBPP think 16,14, aproximadamente la mitad que el FP16.
- Conocimiento general degradado: MMLU 34,48 frente a 47,33 del FP16.
- Soporte de tool calling / function calling: no disponible (no documentado en la model card).
- Soporte de agentes y razonamiento multi-paso: no disponible (no documentado; el razonamiento en cadena existe pero no se valida para uso agéntico).
- Capacidades multilingües: no evaluadas; la model card advierte que la evaluación es centrada en inglés.
- Capacidad especial: modo think / nothink heredado de Qwen3, con etiquetas think.

## Casos de uso

- Investigación sobre cuantización extrema: sirve como referencia reproducible para estudiar cuánto razonamiento sobrevive a 2,68 bits/peso con destilación on-policy, comparando directamente con las variantes GGUF UD-IQ1/IQ2 y Q2_K del mismo harness.
- Evaluación de pipelines de destilación: el dataset de rollouts publicado (29.930 ejemplos de GSM8K y MATH) y el `ledger.json` permiten replicar el presupuesto por tensor y auditar la metodología.
- Almacenamiento y distribución de bajo coste: con 199 MB en disco, es viable versionar el artefacto en repositorios o entornos con cuotas estrictas, desempaquetando a fp16 solo en el momento de la inferencia.
- Pruebas de regresión de decodificación exacta: el `reload.json` con hash y coincidencia bit a bit facilita validar conversiones y decodificadores en pipelines de CI.
- Educación y demostraciones de matemáticas escolares: para preguntas de aritmética tipo GSM8K en inglés, el modo think retiene el 59,20 % de la precisión FP16 con un artefacto 5,8 veces menor.
- Prototipado de asistentes matemáticos sin requisitos de código ni conocimiento general: adecuado cuando el dominio se restringe a problemas aritméticos y el despliegue prioriza tamaño sobre amplitud.

## Benchmarks y rendimiento

Resultados del harness propio del autor (GSM8K 250 preguntas 8-shot, MMLU 14.042 preguntas 5-shot, resto zero-shot sobre splits completos; HumanEval y MBPP vía EvalPlus):

| Metrica | FP16 | Este modelo | UD-IQ1_S | UD-IQ1_M | UD-IQ2_XXS | Q2_K |
|---|---|---|---|---|---|---|
| Tamano | 1162 MiB · 16,00 b/w | 199 MiB · 2,68 b/w | 205 MiB · 2,88 b/w | 211 MiB · 2,96 b/w | 223 MiB · 3,14 b/w | 283 MiB · 3,98 b/w |
| GSM8K think | 63,20 | 59,20 | 0,00 | 1,20 | 1,60 | 3,20 |
| GSM8K nothink | 30,00 | 31,20 | 0,00 | 0,80 | 0,80 | 5,20 |
| MMLU | 47,33 | 34,48 | 2,26 | 4,09 | 25,85 | 30,14 |
| ARC-easy | 60,86 | 51,39 | 28,41 | 28,87 | 33,12 | 40,91 |
| ARC-challenge | 31,23 | 25,94 | 21,84 | 21,42 | 19,62 | 22,27 |
| HellaSwag | 37,56 | 32,59 | 26,16 | 26,23 | 27,62 | 32,20 |
| PIQA | 67,74 | 63,28 | 54,13 | 52,29 | 55,98 | 61,53 |
| WinoGrande | 56,27 | 52,57 | 50,43 | 52,72 | 48,78 | 51,85 |
| LAMBADA acc | 40,42 | 32,19 | 0,00 | 0,19 | 4,37 | 19,48 |
| HumanEval think | 46,34 | 23,78 | 0,00 | 0,00 | 0,00 | 0,00 |
| HumanEval nothink | 40,24 | 19,51 | 0,00 | 0,00 | n/a | 8,54 |
| MBPP think | 43,12 | 16,14 | 0,00 | 0,00 | n/a | n/a |
| MBPP nothink | 42,59 | 19,84 | n/a | 0,00 | n/a | n/a |
| WikiText-2 PPL | 20,96 | 28,42 | 10.381 | 1.285 | 202 | 42,69 |
| KL a FP16 | -0,00 | 0,45 | 6,44 | 4,46 | 2,49 | 0,82 |

Las celdas `n/a` corresponden a etapas no alcanzadas por el límite de gasto del entorno de evaluación. Un control Q8_0 por la misma ruta reproduce la referencia FP16 (PPL 20,9096 frente a 20,9551; KL 0,0011), lo que descarta artefactos de conversión.

## Requisitos de hardware

- VRAM de inferencia: tras desempaquetar, el modelo se ejecuta en fp16 y requiere aproximadamente 1,2 GB de VRAM para los pesos, más caché KV y activaciones según la longitud de contexto.
- Almacenamiento: 199 MB para el artefacto empaquetado; el checkpoint fp16 desempaquetado ocupa del orden de 1,2 GB.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM efectiva para fp16 en contextos cortos (RTX 3060, RTX 4060, T4, L4); A100/H100 no son necesarias.
- Cabe en GPU de consumo: sí, en todas las GPU consumer modernas con 4 GB o más.
- Opciones de despliegue: desempaquetar con `unpack.py` a un directorio `transformers` y servir con `AutoModelForCausalLM`, vLLM o TGI. No hay kernel de bajo bit en el repositorio, por lo que llama.cpp/Ollama no aplican directamente al artefacto empaquetado.
- Latencia y throughput: equivalentes a Qwen3-0.6B en fp16; no se publican cifras concretas en la model card.

## Comparativa con modelos similares

| Modelo | Parametros | Tamano | GSM8K think | MMLU | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen3-0.6B-2.68bit (este) | 596 M | 199 MiB · 2,68 b/w | 59,20 | 34,48 | Apache-2.0 | Hugging Face |
| Qwen3-0.6B UD-IQ1_S | 596 M | 205 MiB · 2,88 b/w | 0,00 | 2,26 | Apache-2.0 | GGUF publicado |
| Qwen3-0.6B UD-IQ2_XXS | 596 M | 223 MiB · 3,14 b/w | 1,60 | 25,85 | Apache-2.0 | GGUF publicado |
| Qwen3-0.6B Q2_K | 596 M | 283 MiB · 3,98 b/w | 3,20 | 30,14 | Apache-2.0 | GGUF publicado |
| Qwen3-0.6B FP16 | 596 M | 1162 MiB · 16,00 b/w | 63,20 | 47,33 | Apache-2.0 | Hugging Face |

La ventaja diferencial es el razonamiento matemático: con menos bytes que cualquier alternativa publicada, conserva 59,20 en GSM8K think donde las GGUF de tamaño comparable caen a 0-3,20. La contrapartida es MMLU inferior a Q2_K (34,48 frente a 30,14, ventaja de 4,34 puntos para este modelo) y un formato no estándar que exige desempaquetado.

## Limitaciones y advertencias

- Fortaleza exclusivamente matemática: MMLU 34,48 y tasas de código reducidas a la mitad son reales y no se corrigen con ajustes de muestreo.
- Sin kernel de bajo bit: es un formato de almacenamiento más un decodificador exacto; la inferencia decodificada consume memoria y tiempo de fp16.
- Evaluación centrada en inglés; el comportamiento multilingüe no está probado.
- Riesgo de alucinación y degradación en conocimiento general y código, dado el corpus de destilación sin datos de código.
- Restricciones de licencia: Apache-2.0, heredada de Qwen/Qwen3-0.6B; uso comercial permitido con las condiciones de la licencia base.
- Los rollouts on-policy de la etapa final no se conservaron; solo se publica el dataset de 29.930 rollouts de GSM8K y MATH y la receta en `generation_metadata.json`.
- No hay soporte documentado de tool calling ni de uso agéntico; no desplegar como modelo pequeño de propósito general.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay validación externa de los resultados.

## Enlaces

- Hugging Face: https://huggingface.co/invariant-labs/Qwen3-0.6B-2.68bit
- Dataset de rollouts: https://huggingface.co/datasets/invariant-labs/qwen3-0.6b-math-rollouts
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
