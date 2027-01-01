# bert-ka/BK-Bilge-9B-Vision

## Resumen

BK-Bilge-9B-Vision es un modelo de lenguaje y visión (VLM) de código abierto orientado al turco, desarrollado de forma independiente por el usuario de Hugging Face `bert-ka`. Combina el modelo de lenguaje BILGEM-AI/Bilge-9B-base (arquitectura Qwen3, unos 9.000 millones de parámetros) con el codificador visual google/siglip2-so400m-patch14-384 como torre de visión. El problema que aborda es la falta de modelos multimodal con buen rendimiento nativo en turco, un idioma con cobertura limitada en los VLM generalistas.

El modelo se construye en tres fases: alineación del proyector multimodal, SFT multimodal con datos turcos e ingleses y una fase de ajuste anti-alucinación (v1.1) sobre datos VQA de COCO y RLAIF-V. El autor reporta una mejora relevante en tareas VQA en turco frente a alternativas como LLaVA-1.5-7B y Qwen2.5-VL-3B-Instruct, y advierte de que el modelo tiene un sesgo afirmativo ("yes-bias") mitigado en la versión 1.1. El proyecto no es oficial de TÜBİTAK ni de TÜBİTAK BİLGEM.

La relevancia actual reside en su combinación de licencia comunitaria turca, soporte nativo de turco e inglés y su enfoque de adaptación con LoRA sobre una base ya existente, dentro de modelos de unos 9.000 millones de parámetros con codificador SigLIP2. Su ventana de contexto y demás especificaciones no constan en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLM: LLM Qwen3 (~9B) + codificador visual SigLIP2-SO400M-384 + proyector PixelShuffle 3x3 y MLP GELU de 2 capas |
| Parametros totales | ~9B (según modelo base Bilge-9B-base); detalle exacto no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (inferencia anunciada en BF16 con `lm_head` en FP32) |
| Idiomas soportados | tr, en |
| Licencia | Bilge Community License v1.0 (`bilge-community-1.0`); visión y datasets con restricciones (ver limitaciones) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo acopla el LLM `BILGEM-AI/Bilge-9B-base` (Qwen3, ~9B) con el codificador visual `google/siglip2-so400m-patch14-384` al que se le hacen fine-tuning de las 4 últimas capas. Las características visuales pasan por un PixelShuffle 3x3 que reduce la secuencia a 81 tokens visuales, seguido de un MLP GELU de 2 capas que las proyecta al espacio del LLM. El LLM se adapta mediante LoRA: un LoRA de SFT en turco y un LoRA multimodal con rango 32 y alpha 64.

El entrenamiento se estructura en tres etapas. Primera, alineación (1.200 pasos) donde solo se entrena el proyector usando datos LLaVA-EN y Flickr30K-TR. Segunda, SFT (2.500 pasos) con mezcla 75% turco (`bert-ka/llava-tr-50k-annotations`), 25% inglés (`llava-instruct-mix-vsft`) y repetición de texto en turco; la eval loss baja de 1,895 a 1,334. Tercera, ajuste continuo anti-alucinación (600 pasos, visión congelada) con 30% VQA COCO positiva y con negativos difíciles en turco/inglés, 10% RLAIF-V (`chosen`) y 60% LLaVA-TR/EN y repetición de texto, bajando la eval loss de 1,287 a 0,886. No se mencionan RLHF ni DPO completos; el autor anota DPO multimodal como objetivo de la v2.

## Capacidades

- Generación de texto y respuestas visuales en turco e inglés a partir de imagen y texto (pipeline `image-text-to-text`).
- Comprensión de imágenes mediante SigLIP2 con atención visual de 81 tokens.
- Conversación multiturno en turco e inglés (se reporta una coherencia de turco del 99,5% en VQA).
- Tareas VQA, descripción de imágenes y moderación de respuestas alucinadas (enfocado con la fase anti-alucinación).
- Ajuste de chat mediante plantilla de chat del tokenizer (`apply_chat_template`).
- Control de parada con `stop_ids` e inferencia con parámetros de temperatura y penalización de repetición.
- Soporte de solo imagen (sin audio ni vídeo documentado).
- No se documenta tool calling ni uso de agentes.

## Casos de uso

- Atención al cliente en turco: conversaciones multimodales (capturas, fotos de producto o tickets) con respuestas coherentes en turco; su fortaleza reportada en VQA turca lo hace adecuado para usuarios finales turcos.
- Descripción de imágenes en redes sociales o medios: generación de alt-text y descripciones cortas en turco e inglés a partir de una imagen enviada.
- Moderación y verificación de contenido visual: su ajuste anti-alucinación (F1 78,2 en POPE Adversarial) lo orienta a tareas de detección de afirmaciones falsas sobre imágenes.
- Asistencia en e-commerce: identificación de productos y generación de fichas en turco a partir de fotos, con control de longitud mediante `max_new_tokens`.
- Prototipado de asistentes de accesibilidad: lectura de escenas y respuesta a preguntas sobre la imagen para usuarios con discapacidad visual, en turco.
- Investigación en VLM de bajo recurso: base de pruebas para experimentos de adaptación multimodal en turco con LoRA y datasets comunitarios.
- Evaluación de modelos anti-halucinación: banco de referencia para comparar mecanismos anti-halucinación en VLMs de ~9B con inglés y turco.

## Benchmarks y rendimiento

| Modelo | POPE Adversarial F1 (%) | Turkish-VLM-Mix TR ROUGE-L (%) |
|---|---:|---:|
| BK-Bilge-9B-Vision (v1.1) | 78,2 | 31,7 |
| LLaVA-1.5-7B | 80,0 | 16,8 |
| Qwen2.5-VL-3B-Instruct | 86,5 | 21,5 |

Los datos corresponden a evaluación con n=200 y decodificación greedy según el autor. En la versión 1.0 el autor reporta F1=62,5 y Acc=45,5 en POPE Adversarial (yes-bias), que en la v1.1 pasa a F1=78,2, Acc=78,5 y Yes=53,0. La mejora de eval loss en SFT se reporta como 1,895 → 1,334 (v1) y 1,287 → 0,886 (v1.1).

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial; por tamaño (~9B) se espera en BF16 un rango aproximado de 18-20 GB para pesos, sin contar KV cache ni imagen.
- GPU recomendadas: no documentadas; por tamaño son razonables A100 40/80 GB, H100 o RTX 4090 24 GB (en BF16 con precaución de contexto).
- Cabe en GPU de consumo: previsiblemente en RTX 4090/3090 (24 GB) en BF16 si el contexto es moderado; el autor no publica requisitos oficiales.
- Opciones de despliegue: el autor muestra script propio `modeling_bilge_vl.load_bilge_vl` con `transformers>=5.0.0`, `peft>=0.20.0` y `accelerate`; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | POPE Adv. F1 | VQA turco ROUGE-L | Licencia | Disponibilidad |
|---|---:|---|---:|---:|---|---|
| BK-Bilge-9B-Vision (v1.1) | ~9B | no disponible | 78,2 | 31,7 | bilge-community-1.0 | Hugging Face |
| LLaVA-1.5-7B | 7B | no disponible | 80,0 | 16,8 | no disponible en la información | Hugging Face |
| Qwen2.5-VL-3B-Instruct | 3B | no disponible | 86,5 | 21,5 | no disponible en la información | Hugging Face |

En VQA turca supera de forma clara a las dos alternativas; en POPE Adversarial queda por detrás de ambas. La comparativa se limita a los datos reportados por el autor.

## Limitaciones y advertencias

- Alucinación: el propio autor indica que los 81 tokens visuales limitan la lectura de texto pequeño, documentos densos, tablas y conteo fino.
- OCR y documentos: `384x384` con 81 tokens limita el reconocimiento de texto y tablas; errores documentados.
- Sesgo afirmativo ("yes-bias"): mitigado en v1.1 pero con Yes=53,0, aún no equilibrado.
- Idiomas: el modelo está orientado al turco e inglés; no se garantiza comportamiento correcto en otros idiomas.
- Licencia: la base LLM usa `BILGEM-AI/Bilge-9B-base` bajo Bilge Community License v1.0 (`https://bilge.gov.tr/license`); los datasets visuales (LLaVA, COCO, RLAIF-V) son de solo investigación/no comercial, lo que condiciona el uso comercial del modelo combinado.
- El proyecto es una contribución comunitaria (`bert-ka`), no oficial de TÜBİTAK ni de TÜBİTAK BİLGEM.
- Restricción de inferencia: usar `repetition_penalty=1.0` y `add_special_tokens=False`; mantener `lm_head` en FP32.
- `transformers>=5.0.0` y `peft>=0.20.0` obligatorios en el ejemplo oficial; verificaciones de compatibilidad adicionales no documentadas.
- Obligación de informar al usuario final de que las salidas son producto de IA (según la model card).
- No hay datos de ventana de contexto, cuantizaciones ni benchmarks adicionales; no deben asumirse.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bert-ka/BK-Bilge-9B-Vision
- Modelo base LLM: https://huggingface.co/BILGEM-AI/Bilge-9B-base
- Codificador visual: https://huggingface.co/google/siglip2-so400m-patch14-384
- Licencia: https://bilge.gov.tr/license
- Datasets: `bert-ka/llava-tr-50k-annotations`, `HuggingFaceH4/llava-instruct-mix-vsft`, `detection-datasets/coco`, `openbmb/RLAIF-V-Dataset`, `serhatkagans/turkish-chat-sft-v3`
