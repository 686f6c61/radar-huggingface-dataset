# jjmm/Qwen3-VL-32B-Instruct-abliterated

## Resumen

`jjmm/Qwen3-VL-32B-Instruct-abliterated` es una variante "abliterada" (sin rechazos) del modelo multimodal Qwen3-VL-32B-Instruct de Alibaba Qwen, derivada del trabajo de huihui-ai sobre dicho modelo base. El proceso de abliteration elimina o reduce los mecanismos internos que provocan respuestas de rechazo, de modo que el modelo deja de responder con negativas del tipo "no puedo describir o analizar esta imagen".

El modelo procesa entradas de imagen y texto (`image-text-to-text`) con más de 33.000 millones de parámetros en formato safetensors, licencia Apache-2.0 y arquitectura `qwen3_vl`. El autor solo aplicó la abliteration a la parte textual, no a la parte visual.

Su relevancia es limitada y de nicho: el repositorio tiene pocas descargas y likes, y está pensado para investigación y entornos controlados donde se requiere que el modelo no rechace peticiones de análisis de imagen, asumiendo la pérdida de salvaguardas de seguridad.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Qwen3-VL (transformer multimodal `qwen3_vl`, espacio de nombres `Qwen3VLForConditionalGeneration`) |
| Parámetros totales | 33.357.390.064 |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (la model card muestra carga en `bfloat16`; se menciona una build GGUF en Ollama) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (repositorio de 66,7 GB) |

## Arquitectura y entrenamiento

El modelo es un finetune multimodal basado en `Qwen/Qwen3-VL-32B-Instruct`. El pipeline es `image-text-to-text` y la clase de inferencia es `Qwen3VLForConditionalGeneration`, con procesador `AutoProcessor`. El autor indica que la abliteration se aplicó únicamente sobre la parte de texto del modelo, no sobre el componente visual.

El proceso de abliteration se realizó siguiendo la metodología de `remove-refusals-with-transformers` (Sumandora), publicada por huihui-ai. No se dispone en la información proporcionada de datos sobre el número de tokens de entrenamiento, la composición del dataset, ni si hubo fases de RLHF o DPO.

## Capacidades

- Generación de texto conversacional en formato chat multimodal.
- Comprensión de imagen: descripción y análisis de imágenes, sin las restricciones de rechazo típicas del modelo base.
- Soporte de múltiples imágenes y vídeo (se recomienda `flash_attention_2` para escenarios multi-imagen y vídeo).
- Capacidad de tool calling, agentes y razonamiento multi-paso: no disponible en la información proporcionada sobre este finetune (heredable del modelo base Qwen3-VL-32B-Instruct, pero no confirmado en la model card de esta variante).
- Modo de razonamiento extendido ("thinking"): no disponible.
- Capacidades multilingües: no disponibles.

## Casos de uso

- Investigación en seguridad de modelos multimodales: analizar cómo cambia el comportamiento de un modelo Qwen3-VL base cuando se le retira el mecanismo de rechazo, comparando respuestas antes y después.
- Evaluación de robustez frente a jailbreaks: usar el modelo como referencia "sin filtro" en experimentos de red teaming y medición de tasas de cumplimiento.
- Análisis de imagen en entornos de laboratorio cerrado: procesar lotes de imágenes internas (por ejemplo, dataset propio) sin que el modelo decline peticiones consideradas sensibles por el filtro base.
- Benchmarking de abliteration: comparar métricas de calidad (fluidez, precisión en descripción de imagen) entre este modelo, el modelo base y otras variantes abliteradas.
- Generación de descripciones de imagen para datasets de entrenamiento en entornos controlados donde el filtro del modelo base bloquea ciertos contenidos.
- Pruebas de despliegue en Ollama: validar la build `huihui_ai/qwen3-vl-abliterated:32b-instruct` (Ollama v0.12.7 o superior) en flujos de trabajo con `ollama run` para experimentación rápida.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: el repo pesa 66,7 GB en safetensors, lo que corresponde a pesos en precisión alta (`bfloat16`, ~33.000 M de parámetros). Para inferencia con `bfloat16` se necesita aproximadamente 60-70 GB de VRAM, por lo que es inviable en GPU consumer.
- GPU recomendadas: A100 80 GB, H100 80 GB o configuraciones multi-GPU (por ejemplo, 2×A6000 o 2×RTX 4090 con cuantización).
- Cabe en GPU consumer: en `bfloat16` no; con cuantización a 4-8 bits (no documentada en esta ficha) podría correr en una RTX 4090 de 24 GB en configuración ajustada, o en un par de GPUs.
- Opciones de despliegue: `transformers` (script de la model card), Ollama (`huihui_ai/qwen3-vl-abliterated:32b-instruct`, requiere Ollama v0.12.7+). No se documentan vLLM, llama.cpp ni TGI en la información disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Multimodal | Disponibilidad |
|---|---|---|---|---|---|
| `jjmm/Qwen3-VL-32B-Instruct-abliterated` | 33.357.390.064 | no disponible | Apache-2.0 | sí (imagen-texto) | Hugging Face |
| `huihui-ai/Huihui-Qwen3-VL-32B-Instruct-abliterated` | equivalente (mismo base) | no disponible | Apache-2.0 | sí (imagen-texto) | Hugging Face, Ollama |
| `Qwen/Qwen3-VL-32B-Instruct` (base) | equivalente | no disponible | Apache-2.0 | sí (imagen-texto) | Hugging Face |

Este repositorio es un espejo/derivado de `huihui-ai/Huihui-Qwen3-VL-32B-Instruct-abliterated`; no aporta diferencias técnicas documentadas respecto a aquel. La comparación con el modelo base se limita al comportamiento de rechazo: solo el componente de texto está abliterado.

## Limitaciones y advertencias

- Filtrado de seguridad reducido: puede generar contenido sensible, controvertido o inapropiado; el autor recomienda evaluación manual y supervisión.
- No apto para audiencias generales ni menores, según las advertencias del propio autor.
- Responsabilidad legal y ética: el uso debe cumplir la normativa local; los autores no asumen responsabilidad por consecuencias.
- Recomendado solo para investigación, pruebas o entornos controlados; se desaconseja su uso en producción o en aplicaciones comerciales de cara al público, pese a la licencia Apache-2.0.
- La abliteration solo afecta al componente de texto; la parte visual mantiene el comportamiento del modelo base.
- Riesgo de alucinación no evaluado en la información disponible.
- Contexto, idiomas soportados y benchmarks no documentados.
- Sin datos sobre sesgos conocidos más allá de las advertencias genéricas del autor.

## Enlaces

- Repo de este modelo: https://huggingface.co/jjmm/Qwen3-VL-32B-Instruct-abliterated
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-32B-Instruct
- Repo original abliterado: https://huggingface.co/huihui-ai/Huihui-Qwen3-VL-32B-Instruct-abliterated
- Repo de Ollama: https://ollama.com/huihui_ai/qwen3-vl-abliterated:32b-instruct
- Metodología abliteration: https://github.com/Sumandora/remove-refusals-with-transformers
- Ollama v0.12.7: https://github.com/ollama/ollama/releases/tag/v0.12.7
- Ko-fi de huihui-ai: https://ko-fi.com/huihuiai
