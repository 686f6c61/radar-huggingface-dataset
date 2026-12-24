# kaitchup/Qwen4-35B-A3B-dokidoki-humming

## Resumen

Qwen4-35B-A3B-dokidoki-humming es una cuantización de precisión mixta del modelo Qwen/Qwen4-35B-A3B publicada por el usuario kaitchup (Kaitchup), orientada a inferencia visual-texto en GPU con presupuestos de VRAM de 20 GB y 24 GB (medidos sin contar embeddings, torre visual ni la tabla Engram externa). Se distribuye en formato safetensors con cuantización entera simétrica sin punto cero (`has_zero_point=False`), diseñada para los kernels de vLLM Humming (vLLM >= 0.34.0).

La relevancia es práctica: el modelo base es un MoE de 35.000 millones de parámetros totales con 3.000 millones activos, y esta variante reduce el peso en memoria de la LM a 19,99 GB o 23,99 GB según el checkpoint, manteniendo los expertos enrutados en precisión mixta INT de 3, 4 y 5 bits con grupos de 64 y 128, y las proyecciones densas en `s8_g128`. Cada carpeta incluye además los pesos BF16 de `embed_tokens` (1,02 GB) y la torre visual (0,89 GB), más 11 fragmentos BF16 de la tabla per-layer n-gram (Engram) de 40,96 GB descargada a CPU.

Con un repositorio total de 88,8 GB, el modelo se distribuye bajo licencia Apache 2.0 y se publicó el 11 de diciembre de 2026, con última actualización el 22 de diciembre de 2026.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE (modelo base Qwen4-35B-A3B) con torre visual y tabla per-layer n-gram (Engram) |
| Parámetros totales | 35.000 millones (según denominación del modelo base; desglose no disponible) |
| Parámetros activos | 3.000 millones (según denominación del modelo base) |
| Longitud de contexto | 262.144 tokens (medida en evaluación con vLLM y caché KV BF16) |
| Tipos de cuantización | `s3`/`s4`/`s5` con grupos de 64 y 128 en expertos enrutados; `s8_g128` en proyecciones densas; simétrica, sin punto cero; `embed_tokens` y torre visual en BF16; Engram en BF16 con descarga a CPU |
| Idiomas soportados | No disponibles (evaluación cubre siete idiomas naturales y cinco lenguajes de programación según la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compatible con vLLM >= 0.34.0 Humming, sin MTP) |

## Arquitectura y entrenamiento

El modelo es una cuantización post-entrenamiento (PTQ) derivada del MoE multimodal Qwen/Qwen4-35B-A3B. La cadena de transformación se centra en cuantificación entera simétrica por capa: los expertos enrutados emplean esquemas mixtos `s3`/`s4`/`s5` (INT de 3 a 5 bits) con tamaño de grupo 64 o 128, las proyecciones densas usan `s8_g128` (INT8 con grupo 128) y se preservan en BF16 `embed_tokens`, la torre visual y los 11 fragmentos de la tabla Engram per-layer n-gram. Los parámetros de precisión se ajustan de extremo a extremo frente a la referencia BF16.

El checkpoint no incluye pesos MTP (Multi-Token Prediction), de modo que vLLM opera en modo No-MTP. La model card no documenta el proceso de entrenamiento previo del modelo base (número de tokens, composición del dataset, RLHF o DPO), ni datos sobre decodificación especulativa más allá de la ausencia de MTP. La innovación principal es la combinación de formatos y calibración para optimizar el acuerdo con BF16 bajo restricciones de VRAM, no una modificación arquitectónica del modelo.

## Capacidades

- Generación de texto, razonamiento, matemáticas y código, evaluados en `hc2`, `hc2-L`, `voxel-dev` y GPQA Diamond.
- Procesamiento multimodal imagen-texto (`pipeline_tag: image-text-to-text`) mediante torre visual BF16.
- Razonamiento extendido con `xhigh` reasoning effort según la evaluación de la model card.
- Codificación en 3D (voxel), según el dominio de evaluación `voxel-dev`.
- Multilingüismo en siete idiomas naturales y cinco lenguajes de programación (según la model card).
- No se documenta en la información proporcionada soporte explícito de tool calling, function calling ni agentes multi-paso; la evaluación `hc2-L` incluye "agentic coding", lo que sugiere cierta aptitud, pero no hay confirmación de interfaces nativas.

## Casos de uso

- Servicio multimodal en GPU de 24 GB: el checkpoint de 24 GB (23,99 GB On-GPU) permite atender entradas de imagen y texto en una única GPU de 24 GB, como RTX 4090 o L4, sin paralelizar el modelo.
- Despliegue en GPU de 20 GB: el checkpoint de 20 GB (19,99 GB) encaja en GPUs de 20 GB (por ejemplo, RTX 4000 Ada o A4000 si se dispone de suficiente memoria) para entornos supervisados con contexto acotado.
- Razonamiento de alto contexto: con 262.144 tokens de contexto y caché KV en BF16, el modelo sirve tareas de análisis de documentos largos o código de gran extensión.
- Inferencia multimodal con vLLM: la integración nativa con vLLM >= 0.34.0 Humming (no-MTP) simplifica el despliegue en servidores mediante su API compatible con OpenAI.
- Codificación asistida de alto lenguajes: los datos de evaluación cubren cinco lenguajes de programación y el dominio `hc2-L` de "agentic coding", por lo que es apto para asistentes de código en entornos de desarrollo.
- Evaluación y experimentación de cuantización: la disponibilidad de gráficos de precisión por capa y métricas KL/EAR permite a investigadores reproducir y comparar estrategias de cuantización mixta.
- Aplicaciones que requieran retirar la tabla Engram a CPU: los 40,96 GB de Engram BF16 se descargan a CPU, de modo que el modelo puede coexistir con otras cargas de GPU en el mismo nodo.
- Generación de contenido 3D/voxel: el historial de evaluación en `voxel-dev` sugiere cierta utilidad para tareas de generación de código 3D, siempre que se valide en el dominio concreto.

## Benchmarks y rendimiento

| Modelo | On-GPU GB | `hc2` KL@10 ↓ | `hc2` EAR@10 ↑ | `hc2-L` EAR@10 ↑ | `voxel-dev` EAR@10 ↑ | GPQA Diamond (%) ↑ |
|---|---:|---:|---:|---:|---:|---:|
| dokidoki 20GB | 19,99 | 0,0760 | 91,92 % | 91,38 % | 94,73 % | 90,2 |
| dokidoki 24GB | 23,99 | 0,0555 | 93,48 % | 92,94 % | 95,85 % | 87,4 |
| dondon Q5_K_S | 23,98 | 0,0513 | 93,65 % | 93,10 % | 95,99 % | 87,9 |
| Unsloth UD-Q4_K_XL | 23,83 | 0,0684 | 93,37 % | 92,82 % | 95,79 % | 87,6 |
| Unsloth UD-Q2_K_XL | 15,38 | 0,1306 | 89,59 % | 88,95 % | 93,57 % | 86,9 |
| Qwen4-35B-A3B BF16 | 69,11 | — | — | — | — | 86,9 |

Datos de la model card, medidos con vLLM 0.34.0 + Humming (No-MTP), caché KV BF16, y para GPQA Diamond con `xhigh` reasoning effort y 262.144 tokens de contexto (198 preguntas × 2 ejecuciones, `temperature=1.0`, `top_p=0.95`, `top_k=20`). Las cifras de KL@10 y EAR@10 corresponden a la evaluación de la model card; no se dispone de MMLU, HumanEval ni GSM8K.

## Requisitos de hardware

- VRAM para la LM en GPU: 19,99 GB (checkpoint 20 GB) o 23,99 GB (checkpoint 24 GB), excluyendo `embed_tokens` (1,02 GB BF16), torre visual (0,89 GB BF16) y la tabla Engram en CPU (40,96 GB BF16).
- Tamaño total de descarga por checkpoint: 21,90 GB (20 GB) o 25,90 GB (24 GB), excluyendo Engram.
- GPUs recomendadas: modelos con 24 GB para el checkpoint 24 GB (RTX 4090, A10, L4) y GPU de 20 GB para el checkpoint 20 GB; el modelo base BF16 ocupa 69,11 GB On-GPU y requiere GPUs de 80 GB tipo A100/H100 o sharding multi-GPU.
- Cabe en GPU de consumo: sí, el checkpoint 24 GB cabe en RTX 4090 (24 GB) con margen mínimo; el 20 GB requiere tarjeta de al menos 20 GB.
- Despliegue: vLLM >= 0.34.0 con Humming (soporte nativo); `kaiLLM` no está soportado hasta su rebase a vLLM >= 0.34.0. Para GGUF con llama.cpp y kaiLLM se recomiendan los repositorios `suisui` y `dondon`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Cuantización | On-GPU GB | Contexto | Doc/bench clave | Licencia | Disponibilidad |
|---|---|---:|---|---|---|---|
| dokidoki 20GB | mixed-INT safetensors (vLLM) | 19,99 | 262.144 | EAR@10 91,92 %, GPQA 90,2 % | Apache 2.0 | HF (kaitchup) |
| dokidoki 24GB | mixed-INT safetensors (vLLM) | 23,99 | 262.144 | EAR@10 93,48 %, GPQA 87,4 % | Apache 2.0 | HF (kaitchup) |
| dondon Q5_K_S | GGUF (llama.cpp) | 23,98 | no disponible | KL@10 0,0513, EAR@10 93,65 % | no disponible | HF (kaitchup) |
| Unsloth UD-Q4_K_XL | GGUF dinámico | 23,83 | no disponible | KL@10 0,0684, EAR@10 93,37 % | no disponible | HF (Unsloth) |
| Qwen4-35B-A3B BF16 | BF16 | 69,11 | 262.144 | referencia | Apache 2.0 (según tags) | HF (Qwen) |

## Limitaciones y advertencias

- Modelo cuantizado: las métricas KL@10/EAR@10 muestran degradación no nula frente a BF16 (mayor en el checkpoint 20 GB). Para tareas sensibles conviene evaluar el checkpoint en el dominio propio.
- No incluye MTP, por lo que no puede usarse decodificación especulativa nativa con vLLM en este estado.
- La tabla Engram (40,96 GB BF16) requiere descarga a CPU; su ausencia o mala gestión degrada la calidad y añade requisitos de RAM/host.
- La torre visual y `embed_tokens` permanecen en BF16: el presupuesto de "20/24 GB On-GPU" no incluye esos 1,91 GB adicionales.
- Compatibilidad restringida: solo vLLM >= 0.34.0 Humming de forma nativa; `kaiLLM` requiere rebase y llama.cpp necesita los checkpoints GGUF alternativos.
- Repositorio joven (publicado en diciembre de 2026, con 0 descargas y 1 "like"), sin ecosistema consolidado de reportes externos.
- Sesgos conocidos y riesgos de alucinación: no documentados específicamente para este checkpoint; aplican los del modelo base, no disponibles en la información proporcionada.
- Licencia Apache 2.0: permite uso comercial y modificación con atribución; no obstante, la model card no aclara las condiciones de los datos de entrenamiento heredados del modelo base, no disponibles.
- No se documenta soporte explícito de tool calling/function calling ni de idiomas concretos; la evaluación cubre siete idiomas naturales y cinco lenguajes de programación.
- El autor advierte explícitamente en la model card de no fiarse a ciegas de sus métricas y de probar el modelo antes de desplegarlo.

## Enlaces

- Hugging Face: https://huggingface.co/kaitchup/Qwen4-35B-A3B-dokidoki-humming
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Checkpoint 20 GB (ruta referida en la model card): https://huggingface.co/kaitchup/Qwen4-35B-A3B-dokidoki-humming/Qwen4-35B-A3B-dokidoki-20GB
- Checkpoint 24 GB (ruta referida en la model card): https://huggingface.co/kaitchup/Qwen4-35B-A3B-dokidoki-humming/Qwen4-35B-A3B-dokidoki-24GB
- Alternativa GGUF suisui: https://huggingface.co/kaitchup/Qwen4-35B-A3B-suisui-GGUF
- Alternativa GGUF dondon: https://huggingface.co/kaitchup/Qwen4-35B-A3B-dondon-GGUF
- Boletin del autor: https://kaitchup.substack.com/subscribe
- Apoyo al autor: https://buymeacoffee.com/kaitchup
- Guía de cuantización (enlace de la model card): https://kaitchup.substack.com/p/qwen4-35b-a3b-quantization-guide
- Comparativa GGUF y VRAM (enlace de la model card): https://kaitchup.substack.com/p/qwen4-35b-a3b-gguf-vram-requirements-comparison
- Paper referenciado por tag arXiv: https://arxiv.org/abs/2505.22988 (título y contenido no disponibles en la información proporcionada)
- Gráficos de precisión por capa y evaluación: https://huggingface.co/datasets/kaitchup/model-card-assets
