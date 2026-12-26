# asf0/NVIDIA-Nemotron-3.5-Bolt-E4B-GSQ-W4A16

## Resumen

NVIDIA-Nemotron-3.5-Bolt-E4B-GSQ-W4A16 es una cuantización mixta de precisión (W4A16 con promociones selectivas a W8A16) del modelo base nvidia/NVIDIA-Nemotron-3.5-Bolt-E4B-BF16, desarrollada por el usuario asf0. El modelo está pensado para reducir el consumo de VRAM de inferencia de los pesos en BF16 (15 GB en disco, 14,3 GiB de VRAM) hasta aproximadamente 10 GB en disco y 9,31 GiB de VRAM en vLLM, manteniendo un rendimiento equivalente al original en tareas de razonamiento matemático.

El interés práctico radica en que la cuantización utiliza el formato estándar `compressed-tensors` (`pack-quantized`) y funciona sin kernels personalizados en vLLM upstream (NVIDIA Marlin, AMD ROCm y sistemas con memoria unificada), lo que facilita su despliegue en GPUs de consumo y en dispositivos como AMD Strix Halo. La ficha técnica del modelo está etiquetada como Gemma 4 y conserva las capacidades de tool calling y parsing de razonamiento mediante los parsers `gemma4`.

El modelo es relevante ahora porque demuestra que una cuantización W4 de 4 bits por peso con calibración por bloques (GSQ), asignación sensitiva de presupuesto a W8 (RCO) y ajuste final de escalas y RMSNorm contra logprobs del profesor BF16 (KL-QAD) puede igualar al BF16 en GSM8K de forma estadísticamente indistinguible (p = 1,000), a costa de una penalización apreciable de KLD en texto general (0,1152 frente a 0,0).

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (etiquetado como Gemma 4 en la model card) |
| Parametros totales | Conserva la estructura del modelo base; la model card advierte que el recuento de parámetros no está verificado |
| Parametros activos | No aplica (modelo denso; no es MoE) |
| Longitud de contexto | 65.536 tokens (según la configuración de vLLM recomendada) |
| Tipos de cuantizacion | W4A16-g32 (uint4b8 simétrico) + 15 % del presupuesto promovido a W8A16-g128 (79 proyecciones lineales fusionadas); embeddings, lm_head y embeddings por capa en BF16 |
| Idiomas soportados | No disponible en la información proporcionada (la calibración incluyó texto en inglés, código Python y Wikipedia en francés y español) |
| Licencia | OpenMDW-1.1 |
| Formato de pesos | safetensors con `compressed-tensors` (`pack-quantized`); compatible con transformers y vLLM |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del modelo base nvidia/NVIDIA-Nemotron-3.5-Bolt-E4B-BF16, etiquetado como Gemma 4 (con embeddings por capa `per_layer_*`), de tipo transformer denso. No se dispone de información sobre el número de capas, dimensión oculta, número de cabezas de atención ni tokens de preentrenamiento del modelo base, y no se ha de inferir por el tamaño del repo.

La cuantización se ha realizado en tres fases sobre las proyecciones lineales densas del transformer:
1. GSQ (Gradient-Steered Quantization) por bloques, con 150 pasos de calibración straight-through y `W4A16-g32` a `lr=0,03`, usando 64 secuencias de 1.024 tokens en varios dominios (WikiText-103, código Python, GSM8K, Wikipedia en francés y español).
2. RCO (Reallocation) guiado por sensibilidad, que promueve el 15 % superior del presupuesto extra de bytes (79 proyecciones fusionadas) a `W8A16-g128`, respetando las fronteras de los módulos fusionados de vLLM (`qkv_proj`, `gate_up_proj`).
3. KL-QAD de escalas y pesos de RMSNorm de extremo a extremo, con 160 pasos sobre top-64 logprobs cacheadas del profesor BF16 en 256 secuencias de 1.024 tokens, restaurando la instantánea con menor KLD de validación.

## Capacidades

- Generación de texto conversacional en modalidad `text-generation`.
- Razonamiento y matemáticas: el modelo mantiene un rendimiento en GSM8K equivalente al BF16 (233/250 frente a 232/250).
- Tool calling y function calling: verificado con el parser `gemma4` en vLLM.
- Parsing de razonamiento: verificado con el parser `gemma4` (modo "thinking off" en las pruebas de GSM8K); el modelo puede gestionar etiquetas think.
- Procesamiento de contextos largos: prefill verificado por encima de 5.000 tokens, con configuración de hasta 65.536 tokens.
- Capacidades multimodal: el modelo figura con pipeline `image-text-to-text` y `gemma4` en las etiquetas de Hugging Face; sin embargo, la model card recomienda arrancar vLLM con `--language-model-only`, por lo que las capacidades de visión no están verificadas en esta cuantización.
- Capacidad multilingüe: no disponible como dato declarado; la calibración incluyó datos en francés y español.

## Casos de uso

- Despliegue en GPUs de consumo con 12 GB o menos: el modelo cabe en 9,31 GiB de VRAM en vLLM, lo que permite servir la versión Nemotron 3.5 Bolt E4B en tarjetas como RTX 4080/4090 o Radeon de memoria unificada sin recurrir a offloading.
- Estaciones de trabajo con APU (AMD Strix Halo): medido con `ghcr.io/asf0/strix-vllm:latest`, ofrece 58,18 tokens/s en decode a 2k y 2.176 tokens/s en prefill a 2k, con caché KV en int8 de 87,46 GiB (4,96 M de tokens, 75,7× de cobertura a 65k), lo que permite atender conversaciones largas en local.
- Asistentes conversacionales con tool calling: el soporte de `--enable-auto-tool-choice --tool-call-parser gemma4` permite integrar el modelo en agentes que invocan APIs externas y mantienen estado entre turnos.
- Razonamiento matemático en pipelines de evaluación: plausible como alternativa económica a BF16 para problemas de aritmética de primaria (GSM8K), dado que el resultado emparejado es estadísticamente equivalente al original (p = 1,000).
- Inferencia en entornos CI/CD o de pruebas: como sustituto de BF16 en pruebas de regresión de agentes, con la salvedad de que el KLD frente al BF16 (0,1152) puede introducir variaciones en salidas largas.
- Generación de código en entornos con presupuesto de memoria: el modelo fue calibrado con código Python y mantiene la estructura densa del base; es utilizable en completions de código siempre que se valide la calidad frente al BF16 antes de producción.
- Agentes con razonamiento multi-paso: la combinación de parsers `gemma4` para tool calling y razonamiento permite usar el modelo con modo thinking desactivado o activado según la necesidad de latencia.

## Benchmarks y rendimiento

| Checkpoint | Disco | VRAM (vLLM stock) | BOS-KLD @ 2k (↓) | p95 KLD (↓) | Top-1 vs BF16 (↑) | GSM8K emparejado (n=250) |
|---|---:|---:|---:|---:|---:|---:|
| Bolt-E4B-BF16 (referencia) | 15 GB | 14,3 GiB | 0,000 | 0,000 | 100,0 % | 232/250 (92,8 %) |
| Bolt-E4B-GSQ-W4A16 | 10 GB | 9,31 GiB | 0,1152 | 0,4963 | 88,12 % | 233/250 (93,2 %) |

La prueba emparejada de GSM8K muestra 6 aciertos solo en BF16, 7 aciertos solo en GSQ-W4A16 y p = 1,000 de McNemar bilateral. Como referencia, el modelo hermano W8A16 de asf0 logra un BOS-KLD de 0,00434, 97,92 % de top-1 y 249/250 en GSM8K con 11,41 GiB de VRAM.

## Requisitos de hardware

- VRAM estimada para inferencia: 9,31 GiB con vLLM stock en NVIDIA (Marlin) y AMD ROCm. En AMD Strix Halo, con `GPU_UTIL=0.80` y `STRIX_LM_HEAD_W8=w4rescore`, los pesos ocupan 10,17 GiB y la caché KV int8 llega a 87,46 GiB (4,96 M de tokens).
- GPUs recomendadas: cualquier GPU NVIDIA con Marlin o AMD con ROCm que disponga de al menos 10 GB de VRAM libre; funciona en memoria unificada.
- GPU de consumo: cabe en tarjetas de 12/16 GB y en dispositivos de memoria unificada como Strix Halo con Radeon 8060S.
- Opciones de despliegue: vLLM upstream (recomendado por la model card) con `compressed-tensors`; en Strix Halo se usa la imagen `ghcr.io/asf0/strix-vllm:latest` del repositorio github.com/asf0/libstrix y los flags `--attention-backend=TRITON_ATTN --kv-cache-dtype=int8_per_token_head`.
- Rendimiento medido: 58,18 tok/s de decode a 2k en Strix Halo (+36,0 % frente a 42,78 tok/s del BF16) y 2.176 tok/s de prefill a 2k. No se dispone de throughput de referencia en GPUs NVIDIA o AMD ROCm en la información proporcionada.
- Configuración recomendada: `--language-model-only --max-model-len 65536 --enable-auto-tool-choice --tool-call-parser gemma4 --reasoning-parser gemma4` y generación con `temperature=1.0, top_p=0.95, top_k=64`.

## Comparativa con modelos similares

| Modelo | Cuantización | Disco | VRAM | BOS-KLD @ 2k | Top-1 vs BF16 | GSM8K (n=250) |
|---|---|---:|---:|---:|---:|---:|
| nvidia/NVIDIA-Nemotron-3.5-Bolt-E4B-BF16 | BF16 | 15 GB | 14,3 GiB | 0,000 | 100,0 % | 232/250 |
| asf0/NVIDIA-Nemotron-3.5-Bolt-E4B-GSQ-W4A16 | W4A16 + W8A16 selectivo | 10 GB | 9,31 GiB | 0,1152 | 88,12 % | 233/250 |
| asf0/NVIDIA-Nemotron-3.5-Bolt-E4B-W8A16 | W8A16 | no disponible | 11,41 GiB | 0,00434 | 97,92 % | 249/250 |

No se dispone de datos sobre otras cuantizaciones alternativas (AWQ, GPTQ, GGUF, etc.) del mismo modelo base en la información proporcionada.

## Limitaciones y advertencias

- La KLD de 0,1152 y el p95 de 0,4963 indican una divergencia apreciable respecto al BF16 en distribución de logprobs en texto general; el rendimiento en GSM8K es equivalente, pero no garantiza fidelidad en todas las tareas.
- El top-1 frente al BF16 es del 88,12 %, es decir, aproximadamente uno de cada ocho tokens elegidos no coincide con el del modelo original.
- Los pesos `embed_tokens`, `lm_head` y los embeddings por capa permanecen en BF16, por lo que no se benefician de la reducción de memoria.
- El uso multimodal está en principio soportado por la arquitectura `gemma4` y `image-text-to-text`, pero la model card recomienda ejecutar con `--language-model-only`; las capacidades de visión no han sido verificadas en esta cuantización.
- Los idiomas soportados no están declarados; aunque la calibración incluyó francés y español, no hay evidencia de evaluación multilingüe.
- La licencia OpenMDW-1.1 la hereda del modelo base de NVIDIA; las restricciones concretas de uso comercial y redistribución han de consultarse en https://openmdw.ai/license/1-1/.
- El recuento de parámetros y el tamaño real de los pesos no deben inferirse del tamaño del repo (10,7 GB), que incluye ficheros de cuantización y metadatos.
- La cuantización está calibrada para vLLM (Marlin, ROCm) y no se ha verificado en llama.cpp, Ollama, TGI ni TensorRT-LLM; su uso en esos motores requiere conversión externa.
- Existe riesgo de que la degradación de KLD se acumule en generaciones muy largas o en tareas fuera de los dominios de calibración (WikiText, código Python, GSM8K, Wikipedia francesa y española).
- El modelo cuantizado depende de kernels de vLLM actualizados que soporten `compressed-tensors pack-quantized`; versiones antiguas de vLLM pueden no cargarlo correctamente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/asf0/NVIDIA-Nemotron-3.5-Bolt-E4B-GSQ-W4A16
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Bolt-E4B-BF16
- Modelo hermano W8A16: https://huggingface.co/asf0/NVIDIA-Nemotron-3.5-Bolt-E4B-W8A16
- Licencia OpenMDW-1.1: https://openmdw.ai/license/1-1/
- Repositorio libstrix: https://github.com/asf0/libstrix
- Imagen de contenedor Strix vLLM: https://ghcr.io/asf0/strix-vllm:latest
