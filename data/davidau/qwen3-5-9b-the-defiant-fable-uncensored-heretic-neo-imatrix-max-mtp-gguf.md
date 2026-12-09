# DavidAU/Qwen3.5-9B-The-Defiant-Fable-Uncensored-Heretic-NEO-IMATRIX-MAX-MTP-GGUF

## Resumen

Qwen3.5-9B-The-Defiant-Fable-Uncensored-Heretic-NEO-IMATRIX-MAX-MTP-GGUF es una distribución en formato GGUF de un ajuste fino (fine-tune) de la familia Qwen 3.5, publicada por el usuario DavidAU en Hugging Face. El modelo parte de un checkpoint base del propio autor y aplica un proceso multi-etapa de fine-tuning y fusión (merge) sobre hardware local, con el objetivo declarado de elevar la inteligencia general y la capacidad de seguir instrucciones de un modelo de 9B.

La propuesta central es ofrecer un modelo de aproximadamente 8.950 millones de parámetros con un rendimiento en benchmarks de conocimiento general que, según el autor, supera al de modelos mayores como Qwen 3.5 27B en varias pruebas clave. Se distribuye principalmente en cuantizaciones GGUF (tanto "regulares" como variantes MTP, presumiblemente Multi-Token Prediction) con calibración imatrix NEO, lo que lo hace desplegable en hardware de consumo.

La característica diferencial es su naturaleza "heretic" y "abliterated": el modelo ha sido modificado para eliminar los mecanismos de rechazo y censura, orientándose a generación creativa sin restricciones, rol y ficción. Incluye además modos de razonamiento ("thinking") e instruct conmutables. La licencia declarada es Apache 2.0.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen 3.5), con soporte MTP |
| Parametros totales | 8.953.803.264 (~8,95B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (regulares y MTP), mxfp8, mxfp4, bf16/16-bit; quants Q6/Q8 con modos extra |
| Idiomas soportados | ar, zh, en, fr, de, hi, id, it, ja, ko, pl, pt, ru, es, th, vi |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (repo de 204,9 GB con múltiples quants); base en bfloat16 |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de la familia Qwen 3.5, con 8,95 mil millones de parámetros. No se especifica en la información disponible si emplea atención lineal, SSM o arquitectura híbrida; se trata presumiblemente de un transformer denso estándar. La variante MTP sugiere soporte de Multi-Token Prediction, técnica que puede acelerar la decodificación, aunque la model card no detalla su implementación.

El entrenamiento consistió en un proceso multi-etapa y multi-modelo: varios fine-tunes de 9B de Qwen 3.5 del mismo autor fueron fusionados y ajustados posteriormente. El autor indica que el ajuste se realizó "post Heretic'ing", es decir, tras aplicar la ablación de rechazos, y que el bloque de razonamiento fue compactado y reforzado. No se aportan datos sobre número de tokens de entrenamiento, composición del dataset ni uso explícito de RLHF o DPO. La calibración imatrix NEO se aplica para generar las cuantizaciones GGUF.

## Capacidades

- Generación de texto generalista, con énfasis en instrucciones y seguimiento de consignas.
- Razonamiento en modo "thinking" mediante etiquetas think, con bloque de razonamiento compactado.
- Generación de código y tareas de programación (etiqueta "coder").
- Escritura creativa, ficción y roleplaying sin restricciones de contenido (modelo "uncensored"/"heretic").
- Capacidades multimodales de imagen a texto (pipeline image-text-to-text declarado).
- Soporte multilingüe en 16 idiomas, incluido el español.
- Modos conmutables de razonamiento e instruct (hasta 5+5 modos en las variantes Q6/Q8 "plusIQ", con modos Spoon y Einstein).
- Posible soporte de tool calling en la versión "tools" (Q6 y Q8), según la model card.

## Casos de uso

- Escritura creativa y ficción sin filtros: el modelo está entrenado para no rechazar peticiones, lo que lo hace adecuado para narrativa adulta, guiones y desarrollo de personajes sin bloqueos de contenido.
- Roleplaying y personajes conversacionales: su naturaleza "heretic" y su capacidad multi-turno permiten mantener personajes coherentes en contextos de juego de rol.
- Asistente de razonamiento local: los modos thinking conmutables permiten activar razonamiento paso a paso para problemas de lógica o matemáticas en entornos de escritorio.
- Generación de código en local: la etiqueta "coder" y el formato GGUF permiten integrarlo en editores o pipelines sin depender de la nube.
- Procesamiento de documentos con imágenes: el pipeline image-text-to-text posibilita tareas de descripción o extracción a partir de capturas y figuras.
- Traducción y atención multilingüe: con 16 idiomas soportados, sirve para prototipos de traducción o atención al cliente en varios idiomas.
- Experimentación e investigación en seguridad: útil para estudiar el comportamiento de modelos ablacionados y sus sesgos en entornos controlados.

## Benchmarks y rendimiento

Resultados publicados por el autor (modo instruct), comparados con modelos base:

| Modelo | arc/c | arc/e | boolq | hswag | obkqa | piqa | wino |
|---|---|---|---|---|---|---|---|
| Defiant-Fable 9B (bf16) | 0,649 | 0,832 | 0,895 | 0,713 | 0,482 | 0,783 | 0,699 |
| Defiant-Fable 9B (mxfp8) | 0,647 | 0,836 | 0,895 | 0,706 | 0,460 | 0,784 | 0,695 |
| Defiant-Fable 9B (mxfp4) | 0,640 | 0,824 | 0,886 | 0,703 | 0,468 | 0,780 | 0,691 |
| Qwen3.5-9B-Instruct (mxfp8) | 0,571 | 0,719 | 0,895 | 0,683 | 0,426 | 0,770 | 0,671 |
| Qwen3.5-27B-Instruct (mxfp8) | 0,557 | 0,711 | 0,868 | 0,533 | 0,452 | 0,706 | 0,695 |
| Qwen3.6-27B-Instruct (mxfp8) | 0,647 | 0,803 | 0,910 | 0,773 | 0,450 | 0,806 | 0,742 |
| Qwen3.6-35B-A3B-Instruct (mxfp8) | 0,581 | 0,757 | 0,892 | 0,751 | 0,428 | 0,803 | 0,688 |

El autor afirma que el modelo supera 7 de 7 benchmarks frente a Qwen 3.5 9B y Qwen 3.5 27B, y alcanza a Qwen 3.6 27B en algunos casos, tanto en 4 como en 8 bits. Estos datos proceden de la model card y no están verificados de forma independiente.

## Requisitos de hardware

- VRAM estimada: en bf16, ~18 GB; en cuantización Q8, ~10 GB; en Q6, ~7-8 GB; en Q4, ~5-6 GB (estimación según 8,95B parámetros).
- GPU recomendadas: A100 o H100 para bf16; RTX 4090 (24 GB) para bf16 o Q8; RTX 3090/4080 (16-24 GB) para Q8; GPUs de 8-12 GB para Q4/Q5.
- Cabe en GPU de consumo: sí, en cuantizaciones Q4-Q6 en tarjetas de 8-12 GB; Q8 requiere 12-16 GB.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, vLLM (con soporte GGUF), TGI; los quants MTP pueden ofrecer mayor velocidad de decodificación.
- Latencia y throughput: no disponibles; el autor menciona variantes MTP "rápidas" sin cifras concretas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento (arc/c) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Defiant-Fable 9B (este) | 8,95B | no disponible | 0,649 | Apache 2.0 | GGUF en HF |
| Qwen3.5-9B-Instruct | 9B | no disponible | 0,571 | Apache 2.0 | HF |
| Qwen3.5-27B-Instruct | 27B | no disponible | 0,557 | Apache 2.0 | HF |
| Qwen3.6-27B-Instruct | 27B | no disponible | 0,647 | Apache 2.0 | HF |

Según los datos del autor, este modelo de 9B iguala o supera en arc/c a modelos de 27B, con la ventaja de requerir mucho menos hardware. La comparación se limita a los benchmarks aportados por el propio autor.

## Limitaciones y advertencias

- Al ser un modelo "uncensored"/"heretic", no aplica filtros de seguridad: puede generar contenido inapropiado, ofensivo o dañino; no apto para producción orientada al público sin capas de moderación adicionales.
- Riesgo elevado de alucinación y de respuestas no veraces, agravado por la eliminación de rechazos.
- Los benchmarks son autoinformados por el autor y no han sido verificados de forma independiente.
- No se especifica la longitud de contexto, lo que limita la planificación de aplicaciones que dependan de ventanas largas.
- Aunque la licencia es Apache 2.0, el modelo base y las condiciones de los datos de entrenamiento podrían imponer restricciones adicionales no detalladas.
- El proceso de ablación puede degradar el razonamiento en tareas que requieren matices éticos o de seguridad.
- El repositorio es muy grande (204,9 GB) por la multitud de cuantizaciones; conviene descargar solo el quant necesario.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DavidAU/Qwen3.5-9B-The-Defiant-Fable-Uncensored-Heretic-NEO-IMATRIX-MAX-MTP-GGUF
- Modelo base: https://huggingface.co/DavidAU/Qwen3.5-9B-The-Defiant-Fable-Uncensored-Heretic-NEO-IMATRIX-MAX-MTP
- Perfil del autor: https://huggingface.co/DavidAU
- Colecciones del autor: https://huggingface.co/DavidAU/collections
- Modelo 27B recomendado por el autor: https://huggingface.co/DavidAU/Qwen3.6-27B-Fable-Fusion-711-Uncensored-Heretic-NM-DAU-NEO-MAX-MTP-GGUF
