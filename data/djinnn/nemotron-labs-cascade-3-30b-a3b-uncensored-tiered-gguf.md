# djinnn/Nemotron-Labs-Cascade-3-30B-A3B-Uncensored-Tiered-GGUF

## Resumen

Nemotron-Labs-Cascade-3-30B-A3B-Uncensored-Tiered-GGUF es una derivación sin censura del modelo nvidia/Nemotron-Labs-Cascade-3-30B-A3B, publicada por el usuario djinnn. Se trata de un modelo de lenguaje de aproximadamente 30.000 millones de parámetros totales con 3.000 millones activos, basado en una arquitectura híbrida Mixture-of-Experts (Nemotron-H) que combina capas Mamba-2 SSM, capas MoE y capas de atención clásica. El modelo original está desarrollado por NVIDIA Labs y este repositorio ofrece seis niveles de cuantización GGUF (Nano, Lite, Compact, Agent, Pro y Ultra) con distintos equilibrios entre tamaño en disco y calidad.

El modelo resuelve el problema de desplegar un modelo MoE híbrido de gran tamaño en hardware de consumo o GPUs de gama media mediante cuantizaciones agresivas con importance matrix. Es relevante ahora porque combina una ventana de contexto de 1 millón de tokens con un presupuesto de cómputo activo reducido (3B parámetros activos), lo que permite inferencia rápida en GPUs de 8 a 48 GB. La variante "uncensored" aplica una ablación de la dirección de rechazo en el espacio de pesos, de modo que el modelo responde a peticiones que la versión alineada rechaza.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Híbrida Nemotron-H: 52 capas (23 Mamba-2 SSM, 23 MoE con 128 expertos enrutados + 1 compartido, 6 de atención), hidden size 2688, vocabulario 131072 |
| Parámetros totales | 31.577.940.288 (~31,6B) |
| Parámetros activos | ~3B (3.000 millones) |
| Longitud de contexto | 1.048.576 tokens (1M) |
| Tipos de cuantización | GGUF en seis niveles: Nano (1,87 bpw), Lite (2,22 bpw), Compact (2,98 bpw), Agent (4,67 bpw), Pro (6,44 bpw), Ultra (9,86 bpw) |
| Idiomas soportados | Inglés (en) |
| Licencia | OpenMDW-1.1 (etiquetada como "other" en el Hub) |
| Formato de pesos | GGUF (cuantizado con llama-quantize e importance matrix) |

## Arquitectura y entrenamiento

El modelo base es un transformer híbrido de la familia Nemotron-H con 52 capas: 23 capas Mamba-2 SSM, 23 capas MoE (128 expertos enrutados más un experto compartido por capa) y 6 capas de atención clásica. El tamaño oculto es de 2688 y el vocabulario de 131072 tokens. Es un modelo solo de texto: el modelo original no incorpora codificador de visión. La combinación de SSM y atención reduce el coste de contexto largo frente a un transformer denso equivalente, lo que hace viable la ventana de 1M tokens con solo 3B parámetros activos.

La derivación sin censura se realizó extrayendo estados residuales de 48 prompts (24 dañinos y 24 inocuos) en las 52 capas, calculando una dirección de rechazo por capa como la diferencia normalizada de medias y aplicando una proyección ortogonal solo en los tensores escritores de residuo: `attn_output.weight` (6 capas), `ssm_out.weight` (23 capas) y `ffn_down_exps.weight` / `ffn_down_shexp.weight` (23 capas MoE). Se editaron 75 tensores BF16 y se eliminó una norma cuadrada de 2,295e3. Los lectores (q/k/v, ssm_in, ffn_up_*) y los embeddings no se tocaron. Después se recuantizó con importance matrix generada a partir de 32 fragmentos de 512 tokens de prosa y código. No se dispone de información sobre el número de tokens de entrenamiento del modelo base ni sobre el uso de RLHF o DPO.

## Capacidades

- Generación de texto en inglés con ventana de contexto de hasta 1M tokens.
- Razonamiento multi-paso y modo de pensamiento (etiquetas think), desactivado por defecto en los prompts de evaluación con `enable_thinking=false`.
- Generación de código y matemáticas (capacidad esperable por el modelo base, sin benchmarks específicos publicados en la información disponible).
- Conversación multi-turno con plantilla ChatML de Cascade.
- Capacidad de seguir instrucciones y responder a peticiones que el modelo alineado rechaza (variante sin censura).
- No dispone de visión, audio ni otras modalidades: es un modelo solo de texto.
- No se documenta soporte explícito de tool calling ni de agentes en la información proporcionada, aunque el tier "Agent" está orientado a cargas con contexto y ejecución de agentes.

## Casos de uso

- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto muy largo gracias a su ventana de 1M tokens, manteniendo el historial completo de la interacción sin truncar.
- Procesamiento de documentos extensos: análisis de contratos, informes o bases de código completas en una sola pasada, aprovechando la ventana de 1M tokens y el bajo coste de cómputo activo (3B).
- Generación de código en producción: integración en pipelines de CI/CD para revisión, generación de tests o explicación de código, desplegando el tier Agent en GPUs de 24 GB.
- Investigación en seguridad de IA: la variante sin censura permite estudiar comportamientos de modelos ablacionados y comparar respuestas frente al modelo alineado.
- Despliegue en hardware de consumo: los tiers Nano, Lite y Compact permiten ejecutar el modelo en GPUs de 8, 12 y 16 GB respectivamente, con costes de calidad conocidos y documentados.
- Traducción y resumen de correos: el modelo base se evaluó en tareas de resumen de hilos de correo y traducción en→de/en→fr, aunque los resultados de los tiers bajos son muy pobres.
- Experimentación con cuantización extrema: los seis niveles con bpw desde 1,87 hasta 9,86 sirven como referencia para estudiar el impacto de la cuantización en modelos MoE híbridos.

## Benchmarks y rendimiento

Perplejidad medida con `llama-perplexity -c 512 -b 2048 --chunks 4` (menor es mejor). Referencia BF16 alineada: heldout 12,0201, alice 1,6951. Checkpoint BF16 sin censura: heldout 12,1601, alice 1,7863.

| Tier | heldout PPL | Δ vs BF16 alineado | alice PPL | Δ vs BF16 alineado |
|---|---:|---:|---:|---:|
| Nano | 56,8136 | +372,65% | 32,5933 | +1822,80% |
| Lite | 40,1980 | +234,42% | 23,9795 | +1314,64% |
| Compact | 27,2164 | +126,42% | 12,3108 | +626,26% |
| Agent | 13,3678 | +11,21% | 1,8155 | +7,10% |
| Pro | 12,4370 | +3,47% | 1,8060 | +6,54% |
| Ultra | 12,4893 | +3,90% | 1,8022 | +6,32% |

Benchmark práctico del tier Nano (29 ítems offline: 12 de calidad de opción múltiple, 6 de OCR DocVQA, 3 de resumen de correo, 8 de traducción WMT; decodificación greedy):

| Tarea | Métrica | Resultado |
|---|---|---:|
| Calidad (MMLU/ARC-Easy/HellaSwag/WinoGrande) | accuracy | 0,0 |
| Resumen de hilo de correo | ROUGE-L F1 | 0,1059 |
| Traducción (en→de ×4, en→fr ×4) | BLEU-4 / chrF | 0,0 / 16,04 |

No se han publicado resultados de benchmarks del tier Lite completos en la información disponible (la model card se corta en ese punto).

## Requisitos de hardware

- VRAM estimada por tier: Nano 8 GB, Lite 12 GB, Compact 16 GB, Agent 24 GB, Pro 32 GB, Ultra 48 GB.
- Tamaño en disco real: 7,41 GB (Nano), 8,81 GB (Lite), 11,81 GB (Compact), 18,46 GB (Agent), 25,46 GB (Pro), 38,96 GB (Ultra).
- GPUs recomendadas: el tier Agent (24 GB) es el punto de entrada práctico recomendado; Pro para GPUs de 32 GB y Ultra para 48 GB. Los tiers Nano, Lite y Compact caben en GPUs de consumo de 8, 12 y 16 GB respectivamente.
- En máquinas con memoria unificada de 32 GB, el tier Compact es la opción indicada.
- Opciones de despliegue: formato GGUF compatible con llama.cpp y derivados (Ollama, LM Studio). El Hub marca el repositorio como compatible con endpoints.
- Latencia y throughput: no disponibles en la información proporcionada.
- Nota del autor: el tier Nano queda en 7,41 GB, por encima del objetivo de 5–6 GB; el suelo arquitectónico de ~6,5 GB obliga a `q1_0` en embeddings/atención/FFN denso y colapsa a PPL 21.841, por lo que el plan publicado mantiene embeddings en `q4_0` y atención/FFN en `iq2_s`+.

## Comparativa con modelos similares

| Modelo | Parámetros totales / activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Nemotron-Labs-Cascade-3-30B-A3B (original, NVIDIA Labs) | ~31,6B / ~3B | 1M | OpenMDW-1.1 | Hugging Face (BF16) |
| Esta derivación sin censura (djinnn) | ~31,6B / ~3B | 1M | OpenMDW-1.1 | Hugging Face (GGUF, 6 tiers) |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la información proporcionada, por lo que la comparativa se limita al modelo base y su derivación.

## Limitaciones y advertencias

- La variante sin censura responde a peticiones peligrosas o ilegales que el modelo alineado rechaza; las salidas no están filtradas y la responsabilidad de uso recae en el operador.
- Los tiers Nano, Lite y Compact presentan una degradación de calidad severa: el tier Nano obtiene accuracy 0,0 en el benchmark de calidad de opción múltiple y PPL heldout de 56,8 frente a 12,0 del BF16 alineado.
- Solo soporta inglés; no hay capacidades multilingües documentadas.
- Modelo solo de texto: sin visión, audio ni otras modalidades.
- Riesgo de alucinación no cuantificado en la información disponible; el autor no publica evaluaciones de factualidad.
- La licencia OpenMDW-1.1 y las guías de IA fiable de NVIDIA aplican al uso del modelo; conviene revisar las restricciones antes de un despliegue comercial.
- La ventana de 1M tokens requiere reservar VRAM adicional para KV cache y overhead de runtime, por lo que los presupuestos de VRAM de la tabla son orientativos para el peso del modelo.
- La model card está incompleta en la información proporcionada (se corta en el benchmark del tier Lite), por lo que faltan resultados de los tiers superiores en tareas prácticas.

## Enlaces

- Repositorio GGUF: https://huggingface.co/djinnn/Nemotron-Labs-Cascade-3-30B-A3B-Uncensored-Tiered-GGUF
- Modelo base: https://huggingface.co/nvidia/Nemotron-Labs-Cascade-3-30B-A3B
- Licencia OpenMDW-1.1: https://openmdw.ai/license/1-1/
