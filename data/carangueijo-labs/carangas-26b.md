# Carangueijo-Labs/Carangas-26B

## Resumen

Carangas-26B es un modelo de lenguaje de tipo MoE con bucle (looped MoE) desarrollado por Carangueijo Labs, adaptado mediante ajuste fino del modelo base `thinkingmachines/Inkling-2-Mini` para portugués brasileño natural y directo. Cuenta con 26.388.641.280 parámetros totales, de los cuales 3.4B están activos por pasada y 5.4B efectivos a lo largo de 3 pasadas, lo que permite un equilibrio entre capacidad y coste computacional por token generado.

El modelo se distribuye bajo licencia Apache-2.0 con pesos en formato safetensors y una variante cuantizada en GGUF publicada en un repositorio separado. Su propuesta diferencial es la eliminación de "slop" de IA (clichés y guiones largos en portugués) mediante un pipeline de SFT con LoRA, DPO y RLVR anti-bucle sobre rollouts on-policy, manteniendo un rendimiento competitivo en benchmarks de portugués (ENEM, BLUEX) y MMLU-Pro.

Es relevante ahora porque ofrece una alternativa open-weight para despliegues en portugués brasileño sin depender de destilación de modelos cerrados, aunque su tamaño total exige hardware con más de 24 GB de VRAM o 32 GB+ de memoria unificada para cuantizaciones de 4 bits.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Looped MoE (Mixture of Experts con bucle) |
| Parametros totales | 26.388.641.280 |
| Parametros activos | 3.4B por pasada; 5.4B efectivos en 3 pasadas |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (variante publicada en repo separado; IQ3_S, Q4_K_M, q8_0 mencionados) |
| Idiomas soportados | pt, en |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (repo principal), GGUF (repo cuantizado) |

## Arquitectura y entrenamiento

Carangas-26B emplea una arquitectura looped MoE derivada de `thinkingmachines/Inkling-2-Mini`. El modelo ejecuta 3 pasadas sobre el mismo bloque de expertos, activando 3.4B parámetros por pasada y alcanzando 5.4B parámetros efectivos en total, sobre un total de 26.388.641.280 parámetros. Esta configuración busca aumentar la capacidad efectiva sin incrementar proporcionalmente el coste por token.

El entrenamiento se estructuró en tres fases documentadas en el apéndice experimental del proyecto: (1) SFT con LoRA en portugués brasileño sobre el modelo base post-entrenado, con 27.428 registros y 19.84M tokens durante 3.000 pasos, omitiendo el midtraining CLM tras comprobar una ganancia mínima en dev-loss; (2) alineamiento DPO con parada temprana en el paso 150 (85.9% de win rate), fusionado en pesos de 16 bits; y (3) RLVR anti-bucle on-policy, con 1.496 rollouts MBPP en GGUF q8_0 que generaron 165 pares de preferencia para DPO (72.2% de win rate) con `reasoning_effort=0.0`. Una barrido de interpolación en espacio de pesos (α ∈ {0.15, 0.30, 0.50}) no mejoró los resultados y fue descartado.

## Capacidades

- Generación de texto en portugués brasileño e inglés con estilo directo y sin clichés de IA (0 guiones largos y 0 clichés en una auditoría de 24 sondas PT-BR).
- Razonamiento y respuesta a preguntas de opción múltiple (evaluado en MMLU-Pro, ENEM y BLUEX).
- Generación de código (evaluado en HumanEval pass@1).
- Soporte de tool calling: la auditoría PT-BR reporta 3 llamadas válidas a herramientas.
- Capacidad de razonamiento multi-paso mediante el mecanismo de bucle de 3 pasadas.
- Capacidades multilingües limitadas a portugués e inglés.
- No se documentan capacidades de visión, audio ni modo thinking explícito en la información disponible.

## Casos de uso

- Atención al cliente en portugués brasileño: el modelo puede gestionar conversaciones multi-turno con un tono natural y sin clichés, adecuado para productos dirigidos al mercado de Brasil.
- Generación de código en pipelines de CI/CD: con HumanEval pass@1 de 78.05% en q8_0 y soporte de tool calling, puede integrarse en flujos de revisión o generación de tests.
- Evaluación educativa y tutoría: su rendimiento en ENEM (67.18%) y BLUEX (65.64%) lo hace útil para generar explicaciones y preguntas de práctica en portugués.
- Agentes de razonamiento multi-paso: el bucle de 3 pasadas permite encadenar razonamiento interno antes de emitir la respuesta final en tareas de planificación.
- Generación de contenido editorial en portugués: la auditoría anti-slop (0 clichés, 0 guiones largos) lo hace adecuado para redacción de artículos y documentación con estilo controlado.
- Despliegue local en estaciones de trabajo con GPU de 24 GB o más: mediante GGUF Q4_K_M o q8_0 en llama.cpp u Ollama, para prototipado y pruebas de concepto sin infraestructura cloud.
- Investigación en alineamiento: el apéndice experimental público (0001–0069) documenta el pipeline SFT/DPO/RLVR, útil como referencia reproducible para experimentos de alineamiento en portugués.

## Benchmarks y rendimiento

| Modelo | ENEM Full (BF16) | BLUEX Full (BF16) | MMLU-Pro n=500 (BF16) | HumanEval pass@1 (164) | Auditoría PT-BR 24 sondas (BF16) |
|---|---|---|---|---|---|
| Carangas-26B (0044/0043/0045) | 67.18% | 65.64% | 55.00% | 78.05% (128/164, q8_0) | 0 guiones largos, 0 clichés, 3 tool calls válidas |
| Inkling-2-Mini (base sin tocar, 0022) | 68.44% | 66.13% | 56.40% | no evaluado | — |
| Caranga-26B v1 (pre-RLVR, 0036/0040) | 67.25% | 65.15% | 54.40% | 68.90% (113/164, BF16) | 0 guiones largos, 0 clichés, 2 tool calls válidas |

Notas del autor: Carangas-26B queda ligeramente por debajo del base Inkling-2-Mini en opción múltiple (-1.26 pp ENEM, -0.49 pp BLUEX, -1.40 pp MMLU-Pro) mientras adapta el tono y la fraseología PT-BR. La comparación de HumanEval no es controlada BF16 a BF16: v1 se evaluó en BF16 y Carangas-26B en q8_0 GGUF.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el repo pesa 52.8 GB en safetensors. La variante IQ3_S GGUF ocupa 11.7 GiB en disco, pero el autor advierte que no cabe en una Mac Apple Silicon de 18 GB de memoria unificada (aborta al cargar).
- GPU recomendadas: el autor sugiere 32 GB+ de memoria unificada o una GPU de al menos 24 GB para Q4_K_M.
- Consumer GPU: no cabe en GPUs de 16 GB o menos; requiere al menos 24 GB para cuantizaciones de 4 bits.
- Opciones de despliegue: llama.cpp, Ollama y otros motores compatibles con GGUF (la variante cuantizada se publica en `Carangueijo-Labs/Carangas-26B-GGUF`).
- Latencia y throughput: no disponibles.
- Alternativa para hardware limitado: el autor recomienda `Carangueijo-Labs/Carangas-4B-GGUF` (2.74 GB Q4_K_M imatrix), que supera a Carangas-26B en ENEM (76.03% vs 67.18%) y BLUEX (68.73% vs 65.64%) y cabe en portátiles estándar.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | MMLU-Pro | ENEM | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Carangas-26B | 26.4B totales / 3.4B activos | no disponible | 55.00% | 67.18% | Apache-2.0 | safetensors + GGUF |
| Inkling-2-Mini (base) | no disponible | no disponible | 56.40% | 68.44% | no disponible en la información | Hugging Face |
| Caranga-26B v1 | 26.4B (misma familia) | no disponible | 54.40% | 67.25% | Apache-2.0 | checkpoint pre-RLVR |
| Carangas-4B-GGUF | 4B (familia Carangas) | no disponible | no disponible | 76.03% | Apache-2.0 | GGUF |

## Limitaciones y advertencias

- Riesgo de alucinación: no se documenta una evaluación específica de tasas de alucinación en la información disponible.
- Sesgos: el modelo está ajustado específicamente a portugués brasileño y puede tener un sesgo hacia ese registro lingüístico; no se reportan evaluaciones de sesgo.
- Limitaciones de idioma: solo se declaran pt y en; no hay soporte documentado para otras lenguas.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el modelo base `thinkingmachines/Inkling-2-Mini` tiene su propia licencia no detallada en la información proporcionada, lo que conviene verificar antes de producción.
- Hardware: el autor advierte explícitamente que el tamaño en disco no equivale a la memoria en tiempo de ejecución; IQ3_S (11.7 GiB) aborta en una Mac de 18 GB de memoria unificada.
- Comparación de benchmarks no controlada: HumanEval de Carangas-26B se midió en q8_0 GGUF frente a BF16 en la versión anterior, por lo que la comparación es indicativa.
- Precisión y motor de inferencia distintos entre evaluaciones pueden afectar la reproducibilidad de los resultados reportados.
- No se dispone de información sobre longitud de contexto, latencia ni throughput, lo que limita la planificación de despliegues en producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Carangueijo-Labs/Carangas-26B
- Pesos cuantizados GGUF: https://huggingface.co/Carangueijo-Labs/Carangas-26B-GGUF
- Proyecto Carangas (Space): https://huggingface.co/spaces/Carangueijo-Labs/Carangas
- Apéndice experimental (GitHub): https://github.com/Carangueijo-Labs/carangas-docs
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Alternativa ligera: https://huggingface.co/Carangueijo-Labs/Carangas-4B-GGUF
