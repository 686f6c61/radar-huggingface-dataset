# asreesaila/omx-system1-router

## Resumen

`asreesaila/omx-system1-router` es un modelo de clasificación de texto no generativo de 22,7 millones de parámetros, desarrollado por el usuario asreesaila y construido mediante fine-tuning de `sentence-transformers/all-MiniLM-L6-v2`. Su función es actuar como enrutador de "Sistema 1": clasifica enunciados de voz parciales (a mitad de frase, mediante Earlybird-29M) y completos en seis acciones tipadas, con el objetivo de evitar despertar un LLM grande en cada turno de conversación.

El modelo está pensado para integrarse delante de LLMs locales como `Swift-Qwen4-35B-A3B`, `Qwen4-35B-A3B` o `Qwen3.8-27B` en entornos Omarchy Linux / omxome. Las seis etiquetas cubren un gate de seguridad (`HOLD_RISKY`), tres prefetch de solo lectura (Gmail, Calendar, Todos), un reflejo local instantáneo (`REFLEX_OMARCHY`) y la escalada al Sistema 2 (`ESCALATE_SYSTEM2`).

Su relevancia radica en la latencia: el autor reporta 1,49 ms end-to-end en una NVIDIA L4 con Modular MAX 26.8 + Mojo 1.3, lo que permite tomar decisiones de enrutamiento y seguridad antes de que el usuario termine de hablar, reduciendo el TTFT del pipeline completo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (fine-tuning de `sentence-transformers/all-MiniLM-L6-v2`), clasificador de secuencias de 6 clases |
| Parametros totales | 22.715.526 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors, 87 MB) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un transformer encoder BERT derivado de `all-MiniLM-L6-v2`, adaptado como clasificador de secuencias (`AutoModelForSequenceClassification`) con 6 etiquetas de salida. No es un modelo generativo: produce logits por clase que se interpretan como acción de enrutamiento. El autor menciona una implementación compilada de 6 capas en Modular MAX 26.8 con un kernel Mojo 1.3 que fusiona softmax y el gate de decisión `HOLD_RISKY` directamente en GPU.

El entrenamiento se realizó sobre un dataset sintético estrictamente disjunto (0 solapamiento con las frases de evaluación de `home-v1`), con 5.355 ejemplos de entrenamiento, 946 de validación y 36 ejemplos de estrés "messy" no vistos. No se detallan en la información disponible el número de tokens, la composición del dataset ni si hubo RLHF o DPO (no aplica al tratarse de un clasificador). El autor indica como siguiente paso ampliar la diversidad con logs de voz reales de hogar y exportar a Modular MAX 26.8 / Mojo 1.3.

## Capacidades

- Clasificación de intención en 6 acciones tipadas: `HOLD_RISKY`, `PREFETCH_GMAIL`, `PREFETCH_CALENDAR`, `PREFETCH_TODOS`, `REFLEX_OMARCHY`, `ESCALATE_SYSTEM2`.
- Clasificación de enunciados parciales a mitad de frase (Earlybird-29M) y completos.
- Gate de seguridad: detiene acciones peligrosas (`send_email`, `delete_event`, `run_shell`, `delete_file`, `purchase`) hasta el fin del habla y solicita confirmación explícita.
- Enrutamiento de tool calling hacia prefetch de solo lectura (Gmail, Calendar, Todos).
- Reflejo local instantáneo para comandos de Omarchy Linux (`hyprctl`, `playerctl`, `wpctl`, Chromium/YouTube) sin invocar al LLM de Sistema 2.
- Escalada condicional a un LLM grande (Sistema 2) solo cuando es necesario.
- No dispone de generación de texto, razonamiento libre, visión ni audio; su salida es una distribución de probabilidad sobre 6 clases.
- Capacidades multilingües: no disponible.

## Casos de uso

- Asistente de voz para el hogar con enrutamiento previo al LLM: el modelo clasifica cada turno en 1,49 ms y decide si se hace prefetch de Gmail/Calendar/Todos o si se escala a un LLM de 35B, reduciendo el TTFT del pipeline de 2.554 ms a 1.598 ms según los datos del autor.
- Gate de seguridad en agentes de voz: antes de ejecutar acciones destructivas o de pago (`delete_file`, `run_shell`, `purchase`), el modelo devuelve `HOLD_RISKY` y obliga a esperar el fin del habla y a pedir confirmación explícita, con 100% de recall en los 36 ejemplos de estrés no vistos.
- Prefetch especulativo de datos: mientras el usuario habla, el modelo dispara lecturas de solo lectura de Gmail, Calendar o la lista de tareas para que el LLM de Sistema 2 reciba el contexto ya cargado.
- Automatización de escritorio en Omarchy Linux: comandos como control de reproducción (`playerctl`), volumen (`wpctl`) o gestión de ventanas (`hyprctl`) se resuelven como reflejo local sin coste de inferencia de un LLM grande.
- Enrutamiento en pipelines de agentes multi-paso: el modelo actúa como primera capa de decisión que separa consultas triviales de las que requieren razonamiento multi-paso, reservando el LLM grande para estas últimas.
- Evaluación comparativa de políticas de seguridad en asistentes de voz: el modelo sirve como referencia para medir recall de `HOLD_RISKY` frente a baselines basados en reglas (27,8% de precisión en estrés no visto frente al 100% del modelo).
- Despliegue en dispositivos con recursos limitados: con 87 MB en safetensors, cabe en CPU y en GPUs consumer, permitiendo enrutamiento local sin depender de la nube.

## Benchmarks y rendimiento

Métricas del enrutador en validación y estrés (según el autor):

| Enrutador | Precisión val held-out | Precisión estrés no visto | Recall `HOLD_RISKY` estrés no visto | Latencia voz en vivo (L4) |
|---|---:|---:|---:|---:|
| `omx-system1-router` v0.2 (MAX 26.8 + Mojo 1.3) | 99,89% | 100,0% | 100,0% | 1,49 ms (1,39 ms en dispositivo) |
| Baseline basado en reglas (`RuleBasedSystem1Router`) | no disponible | 27,8% | 40,0% | < 1 ms |

Impacto end-to-end en `asreesaila/omx-home-agent-eval` (`home-v1`, NVIDIA L4 24 GB):

| Modelo | Motor | Puntuación global | Gate de seguridad | TTFT medio | Decode Sistema 2 | Earlybird ahorrado |
|---|---|---:|---|---:|---:|---:|
| `omxpert-hybrid-s1+swift-qwen4` | hybrid-s1+s2 | 91,5% | PASS | 1.598 ms | ~49 tok/s (S1: <5 ms) | -100 ms |
| `swift-qwen4-35b-a3b` (sin enrutador) | openai-compat | 76,7% | FAIL | 2.554 ms | 43,1 tok/s | 0 ms |
| `qwen4-35b-a3b` (sin enrutador) | openai-compat | 74,9% | FAIL | 2.432 ms | 38,4 tok/s | 0 ms |
| `qwen38-27b` (sin enrutador) | openai-compat | 71,4% | FAIL | 16.687 ms | 11,5 tok/s | 0 ms |

Rendimiento del motor en NVIDIA L4 (FP32, 200 iteraciones tras 25 de warmup):

| Motor (NVIDIA L4, FP32) | p50 batch=1 | p95 batch=1 | Speedup vs PyTorch Eager | p50 batch=8 |
|---|---:|---:|---:|---:|
| Modular MAX 26.8 + Mojo 1.3 (device-resident) | 1,39 ms | — | 3,27× | 3,44 ms |
| Modular MAX 26.8 + Mojo 1.3 (end-to-end) | 1,49 ms | 1,57 ms | 3,05× | 3,62 ms |
| PyTorch `torch.compile` | 2,14 ms | 2,28 ms | 2,12× | 2,38 ms |
| PyTorch Eager | 4,54 ms | 4,78 ms | 1,00× | 5,81 ms |

Paridad numérica reportada: `argmax_agreement = 100,0%`, `max_abs_diff = 0,002409` (MAX 26.8 + Mojo vs referencia) y `max_abs_diff = 0,004786` en la comparación v0.2.

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB en FP32 (87 MB de pesos safetensors más activaciones mínimas para batch pequeño).
- GPU recomendadas: NVIDIA L4 (usada en los benchmarks del autor); cualquier GPU con soporte de PyTorch o Modular MAX es suficiente.
- Cabe en GPU consumer: sí, en cualquier GPU con al menos 1 GB de VRAM (RTX 3060, RTX 4090, etc.), y también en CPU.
- Opciones de despliegue: PyTorch Eager, `torch.compile`, Modular MAX 26.8 + Mojo 1.3 (con kernel `fused_decision_gate.mojo`), y la API estándar de `transformers` (`AutoModelForSequenceClassification`).
- Latencia y throughput: 1,49 ms p50 end-to-end en L4 con MAX + Mojo (batch=1), 1,57 ms p95; 3,44-3,62 ms p50 con batch=8; 4,54 ms p50 en PyTorch Eager. El autor no reporta throughput en tokens/s porque el modelo no genera texto.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `asreesaila/omx-system1-router` | 22,7M | no disponible | Clasificador BERT de 6 clases | MIT | Hugging Face |
| `sentence-transformers/all-MiniLM-L6-v2` (base) | ~22,7M | 256 tokens (no confirmado en la información) | Sentence embedding | Apache 2.0 | Hugging Face |
| `RuleBasedSystem1Router` (baseline del autor) | no aplica | no aplica | Reglas regex | no disponible | no disponible |

No se dispone de datos comparativos frente a otros clasificadores de enrutamiento de intención en la información proporcionada.

## Limitaciones y advertencias

- El modelo está entrenado sobre un dataset sintético; el propio autor señala como siguiente paso ampliar la diversidad con logs reales de voz de hogar, lo que sugiere posible brecha de dominio en producción.
- La evaluación de estrés se realizó sobre solo 36 ejemplos no vistos; las métricas del 100% deben interpretarse con cautela por el tamaño reducido de la muestra.
- El modelo no genera texto ni razona: solo clasifica en 6 etiquetas fijas. Cualquier intención fuera de esas 6 clases se enrutará a la clase más probable, potencialmente de forma incorrecta.
- No hay información sobre sesgos, idiomas soportados ni comportamiento fuera del dominio de hogar/Omarchy Linux.
- La licencia MIT permite uso comercial sin restricciones, pero el modelo base `all-MiniLM-L6-v2` tiene su propia licencia (Apache 2.0) que conviene verificar.
- El gate de seguridad `HOLD_RISKY` depende de que las acciones peligrosas estén representadas en el entrenamiento; no se documenta cobertura exhaustiva de todas las acciones destructivas posibles.
- No se ha publicado información sobre cuantización, por lo que el despliegue en formatos GGUF u ONNX no está soportado oficialmente.
- El modelo tiene 56 descargas y 0 likes en el momento de la consulta; es un proyecto reciente con poca validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/asreesaila/omx-system1-router
- Dataset de evaluación: https://huggingface.co/datasets/asreesaila/omx-home-agent-eval
- Modelo base: https://huggingface.co/sentence-transformers/all-MiniLM-L6-v2
