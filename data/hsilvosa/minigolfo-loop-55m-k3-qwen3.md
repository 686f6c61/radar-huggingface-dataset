# hsilvosa/minigolfo-loop-55m-k3-qwen3

## Resumen

minigolfo-loop-55m-k3-qwen3 es un modelo de lenguaje de 55 millones de parámetros únicos desarrollado por el usuario hsilvosa dentro del marco de reglas Minigolfo del proyecto cervanteslabs/parametro-golfo. Se trata de un looped transformer puro con un patrón de capas `2 + 3×3 + 1` (6 capas físicas que se ejecutan como 12 capas lógicas con K=3) entrenado desde cero sobre 500 millones de tokens en es, ca, gl y eu.

El modelo resuelve un problema concreto de eficiencia: reduce un 43,6 % los parámetros únicos frente a un baseline denso equivalente (97,6 M ejecutados por token) sin renunciar a la profundidad efectiva, gracias al bucle de ejecución del núcleo. Se exporta desenrollado como un `Qwen3ForCausalLM` estándar en safetensors, lo que permite cargarlo con la librería transformers sin necesidad de `trust_remote_code`.

Es relevante ahora porque documenta una receta completa y reproducible de entrenamiento con Muon + AdamW, curriculum de pesos y evaluación por bits-per-byte en lenguas peninsulares minoritarias (catalán, gallego, euskera), un nicho con pocos modelos abiertos de este tamaño.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Looped transformer puro `2 + 3×3 + 1` (6 capas físicas, 12 ejecutadas, K=3, r=0), exportado como `Qwen3ForCausalLM` |
| Parametros totales | 55.060.992 únicos; 97.538.304 ejecutados por token |
| Parametros activos | No es MoE; no disponible un desglose de activos |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | es, ca, gl, eu |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (carpetas `ck_010`..`ck_100`) |

Otros datos técnicos: d=768, heads=12, kv_heads=12, SwiGLU con d_ff=2048, RMSNorm, QK-Norm, embeddings atados, tokenizador `spanislm-16k-baseline`. Tamaño del repositorio: 2,0 GB.

## Arquitectura y entrenamiento

El modelo sigue una arquitectura de looped transformer con una secuencia de capas `2 + 3×3 + 1`: dos capas de entrada, un núcleo de tres capas que se itera tres veces (K=3) y una capa de salida, lo que da seis capas físicas y doce ejecuciones efectivas. Al exportarse desenrollado, el checkpoint resultante es un transformer denso estándar de 12 capas compatible con `Qwen3ForCausalLM`, de modo que el bucle solo existe durante el entrenamiento y no requiere código personalizado en inferencia.

El entrenamiento cubre 500.000.000 de tokens (20.000 pasos × 25 filas × 1.000 tokens) sobre el dataset `rubenfb23/parametro-golfo-train` (revisión `afaac338583a34e7437504a26f2bfb12f7424285`), con semilla 101 y un coste aproximado de 2,926 × 10¹⁷ FLOPs. El optimizador combina Muon (lr=0,012, wd=0,04, warmup de momento de 0,85 a 0,95 en 100 pasos) con AdamW para embeddings y normas (emb_lr=0,008, norm_lr=0,004, beta2=0,99), calendario wsd_linear (warmup 50, cooldown lineal al 45 %, floor 0,02) y WeightEMA con min_alpha=0,005. No se indica uso de RLHF ni DPO.

## Capacidades

- Generación de texto causal en español, catalán, gallego y euskera.
- Modelado de lenguaje de propósito general a escala pequeña (55 M de parámetros únicos).
- Evaluación reproducible mediante la métrica `spanislm_bpb_heldout` v1.2 con `prefix_token_id=1`.
- Compatibilidad nativa con la pila de transformers mediante la clase `Qwen3ForCausalLM` (sin `trust_remote_code`).
- Cinco checkpoints intermedios (`ck_010`, `ck_025`, `ck_050`, `ck_075`, `ck_100`) para estudiar la evolución del entrenamiento.
- Tool calling, agentes, visión, audio, modo thinking y razonamiento multi-paso: no disponibles o no documentados en la información proporcionada.

## Casos de uso

- Modelado de lenguaje y perplejidad en lenguas peninsulares: uso del checkpoint `ck_100` para medir bits-per-byte en es, ca, gl y eu como referencia en experimentos de tokenización o curricula; es adecuado por su evaluación pública en estas cuatro lenguas.
- Investigación sobre looped transformers: comparación directa entre los checkpoints `ck_010`..`ck_100` para estudiar cómo evoluciona la pérdida al iterar el núcleo K=3; el desenrollado a Qwen3 estándar elimina la necesidad de código personalizado.
- Prototipado de generación de texto en catalán, gallego y euskera: inferencia ligera en CPU o GPU consumer para tareas de completado de texto o generación corta en idiomas con pocos modelos abiertos de este tamaño.
- Educación y divulgación: el modelo sirve como ejemplo trabajado de receta de entrenamiento (Muon + AdamW, wsd_linear, WeightEMA) reproducible desde cero con 500 M de tokens.
- Experimentos de destilación o preentrenamiento continuo: por su licencia Apache 2.0 y formato safetensors estándar, puede usarse como inicialización para fine-tuning en dominios específicos.
- Benchmarking de eficiencia de inferencia: comparar el coste de cargar un Qwen3 de 12 capas (97,5 M ejecutados) frente a un modelo denso equivalente, útil para calibrar despliegues en dispositivos limitados.
- Generación de texto en pipelines con `transformers` sin dependencias externas: al ser un `Qwen3ForCausalLM` estándar, se integra sin cambios en código existente que ya soporte Qwen3.

## Benchmarks y rendimiento

Resultados de la evaluación `spanislm_bpb_heldout` v1.2 (`prefix_token_id=1`), bits-per-byte (menor es mejor):

| Corte | ES | CA | GL | EU | Ponderado |
|---|---|---|---|---|---|
| `ck_010` | 1,2215 | 1,3733 | 1,4354 | 1,5951 | 1,3694 |
| `ck_025` | 1,1279 | 1,2699 | 1,3273 | 1,4754 | 1,2657 |
| `ck_050` | 1,0886 | 1,2196 | 1,2767 | 1,4151 | 1,2177 |
| `ck_075` | 1,0468 | 1,1725 | 1,2329 | 1,3608 | 1,1720 |
| `ck_100` | 0,9985 | 1,1141 | 1,1720 | 1,2883 | 1,1143 |

No se han publicado resultados en MMLU, HumanEval, GSM8K ni otros benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM estimada: el checkpoint ejecutado equivale a un Qwen3 de 12 capas con ~97,5 M de parámetros; en fp32 ocuparía unos 0,4 GB de pesos más activaciones; en bf16, unos 0,2 GB. No se proporcionan datos oficiales de VRAM.
- GPU recomendadas: no disponibles; por tamaño cabe en cualquier GPU consumer (GTX 1060, RTX 3060, RTX 4090) y previsiblemente en CPU.
- Opciones de despliegue: `transformers` con `Qwen3ForCausalLM` (formato safetensors estándar); vLLM, llama.cpp, Ollama o TGI no están documentados en la información disponible.
- Latencia y throughput estimados: no disponibles.
- El repositorio ocupa 2,0 GB en disco porque incluye cinco checkpoints (`ck_010`..`ck_100`).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Evaluación publicada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| minigolfo-loop-55m-k3-qwen3 | 55,1 M únicos / 97,5 M ejecutados | No disponible | BPB `spanislm_bpb_heldout` por lengua (0,9985 ES en `ck_100`) | Apache 2.0 | Hugging Face |
| Baseline denso parametro-golfo | 97,6 M | No disponible | No detallado en la información disponible | No disponible | No disponible |
| Alternativas de tipo Qwen3 pequeños | No disponible en la información | No disponible | No disponible | No disponible | No disponible |

Nota: la única comparación citada en la model card es frente al baseline denso de 97.638.912 parámetros del mismo proyecto, frente al cual se reduce un 43,6 % el número de parámetros únicos. No hay datos de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Tamaño reducido (55 M de parámetros): no cabe esperar razonamiento complejo, código, matemáticas avanzadas ni conocimiento factual fiable.
- Riesgo de alucinación alto en tareas generativas abiertas por su escala y por el volumen modesto de entrenamiento (500 M de tokens).
- Solo soporta cuatro lenguas (es, ca, gl, eu); el rendimiento en euskera es el más bajo de las cuatro (BPB 1,2883 en `ck_100`).
- Longitud de contexto no especificada: no debe asumirse una ventana amplia sin medirla.
- No hay información sobre sesgos, filtrado de datos ni evaluaciones de seguridad.
- Licencia Apache 2.0 permite uso comercial, pero no se documentan garantías ni evaluaciones de producción.
- El modelo está pensado como ejercicio de entrenamiento bajo las reglas Minigolfo; no hay evidencia en la información disponible de su idoneidad para aplicaciones en producción.

## Enlaces

- Hugging Face: https://huggingface.co/hsilvosa/minigolfo-loop-55m-k3-qwen3
- Repositorio parametro-golfo: https://github.com/cervanteslabs/parametro-golfo
- Código de entrenamiento (commit): https://github.com/hsilvosa/loop/commit/b22e64ff398cc5ff1051726731dff6e7725a37ac
- Pull request base: https://github.com/cervanteslabs/loop/pull/1
- Dataset: https://huggingface.co/datasets/rubenfb23/parametro-golfo-train
