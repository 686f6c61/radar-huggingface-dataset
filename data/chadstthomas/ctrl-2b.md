# chadstthomas/CTRL-2B

## Resumen

CTRL-2B es un adaptador QLoRA sobre el modelo base MiniCPM5-2B, desarrollado por el usuario chadstthomas bajo el paraguas del proyecto Expedient. Su propósito es responder preguntas de soporte técnico sobre la infraestructura cloud de Expedient, operando siempre en un modo "retrieval-grounded": el runtime recupera y reordena pasajes de una base de conocimiento, entrega los tres mejores al modelo y verifica la confianza de la respuesta antes de emitirla. No es un modelo de propósito general, sino un componente especializado dentro de un pipeline de soporte empresarial.

El modelo se distribuye como adaptador PEFT (QLoRA r16, α32) sobre MiniCPM5-2B, con pesos en safetensors y una exportación GGUF Q8_0 verificada. El repositorio ocupa 4,7 GB e incluye tanto los pesos del adaptador como artefactos de evaluación. La licencia es Apache 2.0.

La relevancia de CTRL-2B reside en su enfoque de evaluación: en lugar de métricas genéricas, mide recall y precisión de hechos numéricos sobre un corpus de 939 pasajes y 94 preguntas, con una compuerta de abstención calibrada que detecta 15 de 15 preguntas fuera de dominio. Es un ejemplo de modelo verticalizado con métricas de producción explícitas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (MiniCPM5-2B) con adaptador QLoRA |
| Parametros totales | 596.049.920 (adaptador PEFT; el base es MiniCPM5-2B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NF4 double-quant (entrenamiento); GGUF Q8_0 (exportacion verificada) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT), GGUF |

## Arquitectura y entrenamiento

El modelo es un adaptador QLoRA de rango 16 y alpha 32 sobre MiniCPM5-2B, con learning rate 2e-4, scheduler coseno, batch efectivo de 16 y 4 épocas, totalizando 211 pasos de entrenamiento (~54 minutos en una RTX 4050 Laptop de 6 GB). El cómputo se realizó en bf16 con cuantización NF4 double-quant del modelo base. La supervisión se aplica únicamente sobre los turnos del asistente mediante enmascaramiento por prefijo de cadena con fallo explícito ("fail-loud string-prefix masking").

El corpus de entrenamiento consta de 939 filas (845 train / 94 val) tras revisión y deduplicación, provenientes de cinco fuentes: documentación de Nutanix (522 filas), VMware VCF9 (504), base de conocimiento propia de Expedient (218), Zerto (71) y Cohesity (62). Del total inicial de 1.377 filas, 258 fueron revisadas por humanos y 681 promovidas mediante verificación automatizada de páginas fuente. Un experimento de control con un modelo de 4B no aportó ganancia clara de calidad a cambio del doble de tamaño (19,9 s/paso frente a 15,4), por lo que se optó por la variante de 2B.

## Capacidades

- Generación de texto especializada en respuestas de soporte técnico sobre infraestructura cloud (Nutanix, VMware, Zerto, Cohesity, Expedient).
- Respuestas ancladas a pasajes recuperados (retrieval-grounded): el modelo está entrenado para usar los tres extractos proporcionados por el runtime.
- Abstención calibrada: la compuerta compuesta (lens 0.74) detecta preguntas fuera de dominio y evita responder.
- Reproducción precisa de hechos numéricos y versiones (RPO, vCPUs, footprint de centros de datos, etc.).
- Robustez ante parafraseo: recall y precisión de 0.962 sobre preguntas reescritas manualmente.
- Soporte de tool calling: no disponible.
- Soporte de agentes multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Capacidades especiales (thinking mode, vision, audio): no disponible.

## Casos de uso

- Atención al cliente automatizada sobre infraestructura cloud: el modelo responde consultas sobre Nutanix, VMware VCF9, Zerto y Cohesity usando los tres pasajes recuperados, con una precisión de hechos numéricos del 94,5% en la evaluación de producción.
- Mesa de ayuda interna para operaciones de TI: responde preguntas sobre solicitudes de "remote hands", tickets OSC/SMC y project change requests, reduciendo escalados a nivel 2.
- Consultas de recuperación ante desastres: responde sobre configuraciones de RPO (Async 1 hora, NearSync 1–15 min) y limitaciones (síncrono no soportado) en despliegues de Nutanix DR.
- Filtrado y redacción de PII: responde sobre qué tipos de datos detecta el filtro de prompts de AI CTRL (email, teléfono, SSN, tarjeta de crédito, direcciones IP), útil como capa de documentación interactiva.
- Dimensionamiento de clústeres Kubernetes: responde sobre requisitos de vCPUs por nodo trabajador en clústeres CSE, evitando errores de despliegue.
- Asistente de preventa técnica: responde sobre el footprint agregado de centros de datos (35 MW, 472K sq ft, 247K raised floor) para propuestas comerciales.
- Despliegue en navegador (variante hermana CTRL-0.6B): para demos interactivas dentro de una pestaña, usando el GGUF Q4_K_M de 378 MB con llama.cpp WASM.

## Benchmarks y rendimiento

Resultados medidos por el autor sobre el corpus de evaluación (94 preguntas, 939 pasajes):

| Evaluacion | Filas | Indice | Hit@3 | Recall | Precision |
|---|---|---|---|---|---|
| Held-out val (open-book) | 26 | 257 | 26/26 | 0.962 | 0.962 |
| Produccion (open-book) | 94 | 939 | 94/94 | 0.943 | 0.945 |
| Closed-book, held-out (adaptador) | 26 | — | — | 0.772 | 0.865 |
| Closed-book, held-out (base MiniCPM5-2B) | 26 | — | — | 0.692 | — |
| GGUF Q8_0 (llama-server, open-book) | 26 | — | — | 1.000 | 0.981 |
| Parafraseo manual (open-book) | 26 | — | 26/26 | 0.962 | 0.962 |

Compuerta de abstención: 15/15 preguntas fuera de dominio detectadas (máximo OOD 0.723, umbral 0.740, percentil 25 de parafraseo 0.748). La abstención solo por prompt alcanza únicamente el 20%, por lo que la compuerta es imprescindible.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador PEFT sobre MiniCPM5-2B en bf16 requiere aproximadamente 4–5 GB; en cuantización NF4 ronda los 2–3 GB.
- GPU recomendadas: RTX 4050 Laptop (6 GB) suficiente para entrenamiento e inferencia; RTX 4090, A100 o H100 para mayor throughput en producción.
- Cabe en GPU de consumo: sí, en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070 y superiores; también en GPUs de 6 GB con cuantización.
- Opciones de despliegue: llama.cpp / llama-server (GGUF Q8_0 verificado con paridad), PEFT + transformers, vLLM (compatible con endpoints), Ollama.
- Latencia y throughput: no disponible (el autor reporta 15,4 s/paso durante entrenamiento, no inferencia).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Recall (closed-book) | Precision | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| CTRL-2B | 596M (adaptador) | no disponible | 0.772 | 0.865 | Apache 2.0 | Hugging Face |
| CTRL-0.6B (hermano) | ~600M base Qwen3-0.6B | no disponible | 0.692 | 0.846 | Apache 2.0 | Hugging Face, GGUF Q4_K_M 378 MB |
| MiniCPM5-2B (base) | ~2B | no disponible | 0.692 | no disponible | no disponible | Hugging Face |

La comparativa con modelos de propósito general de tamaño similar no está disponible en la información proporcionada, ya que CTRL-2B está verticalizado a un corpus concreto y sus métricas no son trasladables a benchmarks estándar (MMLU, HumanEval, GSM8K).

## Limitaciones y advertencias

- Modelo verticalizado: solo responde con fiabilidad sobre el corpus de Expedient (Nutanix, VMware VCF9, Zerto, Cohesity y KB propia); fuera de ese dominio debe abstenerse.
- Dependencia de la compuerta: la abstención solo por prompt funciona en el 20% de los casos; sin la compuerta compuesta (lens 0.74) el modelo responde a preguntas fuera de dominio.
- Dependencia del retrieval: el rendimiento open-book (0.943/0.945) cae a 0.772/0.865 en closed-book; el sistema requiere el pipeline de recuperación y reranking.
- Riesgo de alucinación numérica: aunque la precisión es alta, la métrica de precisión mide números inventados como señal de alucinación; en producción conviene validar cifras críticas.
- Sesgos conocidos: no disponible.
- Idiomas soportados: no disponible; la model card está en inglés y el corpus es en inglés.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base MiniCPM5-2B tiene su propia licencia que debe verificarse por separado.
- Corpus parcialmente revisado: 681 de las 939 filas fueron promovidas por verificación automatizada, no por revisión humana.
- Fecha de creación y actualización (2026) y referencias a "v2 corpus" sugieren un proyecto en evolución; verificar la versión antes de desplegar.

## Enlaces

- Hugging Face: https://huggingface.co/chadstthomas/CTRL-2B
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-2B
- Model card interactiva: https://huggingface.co/spaces/expedient-ai/ctrl-2b-info
- Demo del hermano CTRL-0.6B: https://huggingface.co/spaces/expedient-ai/ctrl-0.6b-demo
- Hermano CTRL-0.6B: https://huggingface.co/expedient-ai/CTRL-0.6B
- LINEAGE.json: https://huggingface.co/expedient-ai/CTRL-2B/blob/main/LINEAGE.json
- MEASUREMENTS.md: https://huggingface.co/expedient-ai/CTRL-2B/blob/main/MEASUREMENTS.md
- INSTRUMENTS.sha256: https://huggingface.co/expedient-ai/CTRL-2B/blob/main/INSTRUMENTS.sha256
