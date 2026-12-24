# abliter8-ai/NemoChonk-Nano-95B-A7B-GSQ-RCO-EXL3-1.94bpw

## Resumen

NemoChonk-Nano-95B-A7B-GSQ-RCO-EXL3-1.94bpw es una cuantización EXL3 de precisión mixta (1,9422 bits por peso) del checkpoint híbrido MoE de 95.000 millones de parámetros con 7.000 millones activos de Mistral, distribuida por el usuario abliter8-ai. El modelo base emplea una arquitectura híbrida que combina capas Mamba-2, atención dispersa (sparse attention) y mezcla de expertos (MoE) con enrutamiento, además de un módulo de predicción multi-token (MTP) embebido para decodificación especulativa.

La relevancia de esta variante radica en su estrategia de compresión selectiva: mantiene intacto el núcleo denso (proyecciones de Mamba-2, atención, expertos compartidos y FFN densas a 4–6 bpw), la cabeza de salida a 6 bpw y el codificador de visión a 6 bpw, mientras reduce los expertos enrutados más fríos (el 50 % inferior, 7.168 pares) a 1,5 bpw. El resultado es un checkpoint de 25,87 GiB (27,8 GB en el repositorio) pensado para GPUs de consumo de 16–24 GiB, aproximadamente 2,625 GiB más pequeño que la variante de 2,18 bpw del mismo autor.

El modelo es multimodal (image-text-to-text), soporta decodificación especulativa mediante el drafter MTP embebido y está publicado bajo licencia Mistral 5 Open Weight. Su estado es `STAGED_UNEVALUATED`: las comprobaciones de integridad offline han pasado, pero las evaluaciones en vivo de perplejidad, KLD, código y throughput están pendientes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida: Mamba-2 + atención dispersa + MoE con enrutamiento, con MTP embebido para decodificación especulativa |
| Parametros totales | 95B (según la model card; recuento no verificado) |
| Parametros activos | 7B (según la model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3 (`mul1`), precisión mixta a 1,9422 bpw: expertos enrutados fríos a 1,5 bpw, expertos calientes a 2,0–3,0 bpw, tronco denso a 4,0–6,0 bpw, `lm_head` a 6,0 bpw, `embed_tokens` en BF16, codificador de visión a 6,0 bpw |
| Idiomas soportados | Inglés (en), francés (fr), alemán (de), chino (zh); la model card no menciona árabe pese a la etiqueta `ar` del repositorio |
| Licencia | Mistral 5 Open Weight License (`mistral-5-ecosystem-open-weight-license`) |
| Formato de pesos | Safetensors en formato EXL3 (librería `exllamav3`) |
| Repositorio | 27,8 GB; checkpoint total 25,87 GiB |
| Estado | `STAGED_UNEVALUATED` (integridad offline verificada) |

## Arquitectura y entrenamiento

El modelo base, `mrfakename/NemoChonk-Nano-95B-A7B-Preview-HF` (derivado de `mistralai/NemoChonk-Nano-95B-A7B-Preview`), es un transformer híbrido de Mistral que intercala capas Mamba-2 con atención dispersa y capas MoE. La model card indica 14.336 pares de expertos enrutados, 312 proyecciones densas en el tronco (Mamba-2, atención dispersa, proyecciones latentes, expertos compartidos y FFN densas), un `lm_head` y un codificador de visión con 210 tensores. Incluye además un drafter MTP (multi-token prediction) embebido con 147,0 MiB de proyecciones densas en BF16 y 512 expertos MTP a 2,0 bpw.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si el modelo base empleó RLHF o DPO. La cuantización se realizó con la metodología GSQ-RCO + EXL3 (`mul1`) del autor, que ordena los expertos enrutados mediante un ranking combinado de importancia por enrutamiento entre dominios y profundidad de capa. Los 7.168 pares más fríos (50 %) se cuantizan a 1,5 bpw (24 palabras de trellis por tile), el 14 % superior (2.007 pares) a 2,5–3,0 bpw y el 36 % restante (5.161 pares) a 2,0 bpw. No hay expertos por debajo de 1,5 bpw. La verificación offline cubrió 28.984 matrices con perfil de bits y sumas SHA256.

## Capacidades

- Generación de texto y conversación multi-turno (pipeline `conversational`).
- Razonamiento multimodal imagen-texto: el modelo incluye codificador de visión y la pipeline declarada es `image-text-to-text`.
- Decodificación especulativa mediante el drafter MTP `s125` embebido, orientada a reducir la latencia de generación.
- Capacidades multilingües en inglés, francés, alemán y chino.
- Soporte de cuantización mixta con decodificación EXL3 en exllamav3, TensorFold CUDA (Basalt v8) y ROCm para AMD.
- Código, matemáticas, tool calling y razonamiento agéntico: no disponible en la información proporcionada (las evaluaciones de código y tool-calling están pendientes).

## Casos de uso

- Despliegue local en GPUs de consumo de 24 GiB (RTX 3090, RTX 4090): el checkpoint de 25,87 GiB está diseñado para caber con la gestión de expertos fríos en RAM del host; es el escenario principal declarado por el autor.
- Investigación sobre cuantización extrema de MoE: permite estudiar el impacto de bajar del 50 % de expertos fríos a 1,5 bpw comparando con las variantes de 2,18 y 3,16 bpw del mismo autor.
- Asistentes conversacionales multimodales en local: la combinación de pipeline image-text-to-text y drafter MTP permite respuestas con entrada de imagen en hardware consumer.
- Evaluación de decodificación especulativa: el MTP `s125` embebido facilita construir pipelines de generación acelerada sin un modelo drafter externo separado.
- Despliegue sobre AMD ROCm: la etiqueta `amd-rocm` indica compatibilidad con GPUs de AMD mediante los runtimes soportados.
- Fine-tuning y servirví de chat multilingüe europeo: las capacidades en inglés, francés y alemán cubren casos de atención al cliente y documentación técnica en esos idiomas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente el estado `STAGED_UNEVALUATED`: las pruebas de perplejidad en vivo, KLD de logits, código, tool-calling y throughput frente a la variante de 2,18 bpw están pendientes.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el checkpoint total es de 25,87 GiB. El autor indica que el objetivo son GPUs de 16–24 GiB (etiquetas `24gb-vram`, `16gb-vram`) usando la gestión de expertos fríos en RAM del host.
- GPUs recomendadas: no disponible en detalle; las etiquetas apuntan a GPUs consumer de 16–24 GiB y a AMD ROCm.
- Cabe en consumer GPU: sí, según el diseño del autor, en GPUs de 24 GiB (RTX 3090/4090) y potencialmente en 16 GiB con expertos fríos en RAM.
- Opciones de despliegue: exllamav3 (librería declarada), TensorFold CUDA (Basalt v8) y AMD ROCm. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | bpw | Tamaño checkpoint | Licencia | Estado |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-GSQ-RCO-EXL3-1.94bpw (este) | 95B/7B | 1,9422 | 25,87 GiB | Mistral 5 Open Weight | Staged, sin evaluar |
| NemoChonk-Nano-95B-A7B-GSQ-RCO-EXL3-2.18bpw | 95B/7B | 2,18 | 28,384 GiB | Mistral 5 Open Weight | Benchmarkeado (según la model card) |
| NemoChonk-Nano-95B-A7B-GSQ-RCO-EXL3-3.16bpw | 95B/7B | 3,16 | no disponible | Mistral 5 Open Weight | Disponible |
| NemoChonk-Nano-95B-A7B-Preview-HF (modelo base BF16/MXFP4) | 95B/7B | BF16/MXFP4 | no disponible | Mistral 5 Open Weight | Disponible |

## Limitaciones y advertencias

- Estado `STAGED_UNEVALUATED`: no hay resultados públicos de perplejidad, KLD ni pruebas funcionales; el uso en producción conlleva riesgo no cuantificado de degradación.
- Los expertos fríos a 1,5 bpw pueden degradar tareas que dependan de conocimiento raro o específico, al residir en los expertos menos consultados.
- Riesgo de alucinación: no disponible en la información proporcionada; aplica la advertencia general de modelos cuantizados a 2 bits.
- Licencia Mistral 5 Open Weight: restricciones de uso comercial no detalladas en la información disponible; es obligatorio revisar `LICENSE.md` antes de desplegar.
- Idiomas limitados a en, fr, de y zh; el castellano no figura como idioma soportado (la etiqueta `ar` del repositorio no coincide con la lista de la model card).
- Dependencias de runtime: requiere exllamav3, TensorFold CUDA (Basalt v8) o ROCm; no se ofrece GGUF ni otros formatos portables.
- Recuento de parámetros no verificado: no se puede inferir tamaño de pesos ni VRAM a partir de él.
- Longitud de contexto no documentada: no se puede planificar su uso para escenarios de contexto largo sin verificarlo.

## Enlaces

- Hugging Face: https://huggingface.co/abliter8-ai/NemoChonk-Nano-95B-A7B-GSQ-RCO-EXL3-1.94bpw
- Variante 2.18bpw: https://huggingface.co/abliter8-ai/NemoChonk-Nano-95B-A7B-GSQ-RCO-EXL3-2.18bpw
- Variante 3.16bpw: https://huggingface.co/abliter8-ai/NemoChonk-Nano-95B-A7B-GSQ-RCO-EXL3-3.16bpw
- Modelo base HF: https://huggingface.co/mrfakename/NemoChonk-Nano-95B-A7B-Preview-HF
- Modelo base original: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Perfil del autor: https://huggingface.co/abliter8-ai
- Organización TensorFold: https://huggingface.co/TensorFold
- Papers referenciados (etiquetas arXiv): arxiv:2604.18556 y arxiv:2605.00649
