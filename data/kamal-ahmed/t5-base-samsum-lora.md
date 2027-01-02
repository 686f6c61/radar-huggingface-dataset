# kamal-ahmed/t5-base-samsum-lora

## Resumen

t5-base-samsum-lora es un adaptador LoRA sobre el modelo google-t5/t5-base, entrenado por kamal-ahmed para resumir conversaciones de chat en inglés en tercera persona. El adaptador se ha ajustado sobre el dataset SAMSum, compuesto por diálogos estilo mensajería con resúmenes escritos por humanos (14.731 ejemplos de entrenamiento, 818 de validación y 819 de test).

El modelo resuelve la tarea de resumen abstractivo de diálogos cortos, un caso frecuente en herramientas de productividad (resúmenes de hilos de Slack, Teams o WhatsApp). La arquitectura subyacente es el encoder-decoder T5-base de Google, con unos 220 millones de parámetros, y el adaptador LoRA añade un conjunto reducido de pesos entrenables sobre las proyecciones de atención `q` y `v`.

Es relevante ahora como ejemplo ligero y reproducible de ajuste eficiente con PEFT: el repositorio pesa 0,0 GB porque solo contiene los pesos del adaptador, no el modelo base completo. Las métricas declaradas en validación (ROUGE-1 0,4895, ROUGE-L 0,4052, BLEU 0,1772) lo sitúan como un punto de partida razonable para investigación en resumen de diálogos en inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (T5-base) con adaptador LoRA |
| Parametros totales | No disponible (el adaptador LoRA sobre T5-base de ~220M no desglosa el total) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (T5-base admite hasta 512 tokens de entrada; no declarado en la model card) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Inglés (según la model card) |
| Licencia | Apache-2.0 (adaptador); el dataset SAMSum es CC BY-NC-ND 4.0 |
| Formato de pesos | safetensors (adaptador PEFT) |
| Librería | peft |
| Modelo base | google-t5/t5-base |
| Tarea | Summarization (dialogue summarization) |
| Dataset de entrenamiento | knkarthick/samsum |
| Configuración LoRA | r=32, alpha=32, dropout=0,05, módulos objetivo `q` y `v` |
| Tamaño del repo | 0,0 GB |
| Descargas / likes | 34 descargas, 1 like |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA (Low-Rank Adaptation) de rango 32 y alpha 32 con dropout 0,05, aplicado únicamente a las proyecciones de consulta (`q`) y valor (`v`) de la atención del encoder-decoder T5-base. El entrenamiento se realizó con PEFT 0.21.2, Transformers 5.20.2, PyTorch 2.11.0+cu130 y Datasets 4.8.5, sobre el split de entrenamiento de SAMSum (14.731 diálogos).

Hiperparámetros declarados: learning rate 0,001, batch de entrenamiento y evaluación de 8 con acumulación de gradientes de 4 (batch efectivo 32), 3 épocas, optimizador AdamW con betas (0,9, 0,999) y epsilon 1e-08, scheduler lineal y semilla 42. La pérdida de validación final fue 1,4030 tras 1.383 pasos. Según la model card, el modelo base tendía a copiar líneas del diálogo, mientras que el adaptador produce resúmenes breves en tercera persona. La entrada debe ir prefijada con `summarize: `.

## Capacidades

- Resumen abstractivo de conversaciones de chat cortas en inglés, en tercera persona.
- Generación condicionada con prefijo de tarea `summarize: `.
- Resumen de diálogos estilo mensajería (SAMSum: chats de múltiples participantes).
- Inferencia mediante PEFT y Transformers (`AutoPeftModelForSeq2SeqLM`).
- No dispone de tool calling ni function calling.
- No dispone de capacidades de agente ni razonamiento multi-paso.
- Multilingüe: no; solo inglés.
- Visión, audio ni modo de pensamiento: no disponibles.

## Casos de uso

- Resumen de hilos de chat de atención al cliente: el modelo condensa conversaciones breves en inglés en un resumen de terceros; su ventana efectiva (hasta 512 tokens en T5-base) es adecuada para hilos cortos.
- Generación automática de notas de reunión: a partir de transcripciones estilo chat, produce un resumen conciso que puede guardarse como registro.
- Investigación académica en resumen de diálogos: sirve como referencia reproducible de ajuste LoRA sobre T5-base con métricas ROUGE/BLEU declaradas.
- Prototipado de features de productividad: integrar el adaptador en una app que resuma conversaciones de Slack o Teams (en inglés) sin necesitar el modelo base reentrenado.
- Pipeline de evaluación comparativa: usar el adaptador como baseline frente a otros modelos de resumen de diálogos en SAMSum.
- Educación y demostraciones: ejemplo didáctico de PEFT/Transformers con código mínimo y peso descargable de 0,0 GB más el modelo base.
- Moderación asistida: resumir rápidamente conflictos o peticiones en hilos para revisión humana.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (dataset SAMSum, split de validación, 818 ejemplos). No verificados externamente (`verified: false`).

| Métrica | Valor |
|---|---|
| ROUGE-1 | 0,4895 |
| ROUGE-2 | 0,2460 |
| ROUGE-L | 0,4052 |
| ROUGE-Lsum | 0,4049 |
| BLEU | 0,1772 |
| Pérdida de validación | 1,4030 |

Evolución por épocas declarada:

| Epoch | Step | Validation Loss | ROUGE-1 | ROUGE-2 | ROUGE-L | ROUGE-Lsum | BLEU |
|---|---|---|---|---|---|---|---|
| 1,0 | 461 | 1,4479 | 0,4728 | 0,2366 | 0,3981 | 0,3977 | 0,1639 |
| 2,0 | 922 | 1,4113 | 0,4814 | 0,2383 | 0,4003 | 0,3998 | 0,1673 |
| 3,0 | 1383 | 1,4030 | 0,4895 | 0,2460 | 0,4052 | 0,4049 | 0,1772 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card. Con T5-base (~220M) y el adaptador LoRA, la inferencia en FP32 ronda 1–2 GB; en FP16/bf16, menos de 1 GB (estimación orientativa basada en el tamaño del modelo base, no declarada por el autor).
- GPU recomendadas: GPU consumer con ≥4 GB es suficiente para T5-base en FP16; también CPU.
- Cabe en GPU consumer: sí, en cualquier GPU NVIDIA con ≥4 GB (GTX 1650, RTX 3060, RTX 4090) y en Apple Silicon.
- Opciones de despliegue: Transformers + PEFT (`AutoPeftModelForSeq2SeqLM`), según el snippet de la model card. No se indica compatibilidad con vLLM, llama.cpp, Ollama o TGI (el adaptador está en formato PEFT/safetensors, no GGUF).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Base | Parámetros | Contexto | Métricas SAMSum | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| t5-base-samsum-lora | google-t5/t5-base | ~220M + LoRA (r=32) | 512 (T5-base, no declarado) | ROUGE-1 0,4895 / ROUGE-L 0,4052 / BLEU 0,1772 (val, no verificado) | Apache-2.0 (adaptador) | Hugging Face, PEFT |
| google-t5/t5-base (sin ajuste) | — | ~220M | 512 | No disponible | Apache-2.0 | Hugging Face |
| Otros adaptadores SAMSum sobre T5/base | No disponible | No disponible | No disponible | No disponible | No disponible | Hugging Face |

No se dispone de datos de benchmarks comparativos frente a alternativas específicas en la información proporcionada.

## Limitaciones y advertencias

- Riesgo de alucinación: la model card indica que el modelo puede afirmar cosas falsas, por ejemplo convertir una pregunta ("¿Cubre esto el seguro?") en un hecho.
- Puede omitir detalles importantes o confundir hablantes.
- No entrenado para otros idiomas ni para documentos largos (los diálogos SAMSum son cortos; T5-base limita a 512 tokens).
- Licencia del adaptador Apache-2.0, pero SAMSum se distribuye bajo CC BY-NC-ND 4.0 (no comercial); verificar términos antes de usos fuera de investigación.
- El modelo está orientado a aprendizaje e investigación, no a producción sin validación adicional.
- Métricas declaradas no verificadas (`verified: false`) y de un único autor, con 34 descargas y 1 like; fiabilidad no auditada.
- Requiere prefijar la entrada con `summarize: `; sin ello el rendimiento queda indefinido.
- Sesgos conocidos: no disponibles en la información proporcionada.

## Enlaces

- Hugging Face: https://huggingface.co/kamal-ahmed/t5-base-samsum-lora
- Modelo base: https://huggingface.co/google-t5/t5-base
- Dataset SAMSum: https://huggingface.co/datasets/knkarthick/samsum
