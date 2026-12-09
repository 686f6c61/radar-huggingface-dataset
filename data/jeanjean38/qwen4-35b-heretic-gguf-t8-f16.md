# jeanjean38/qwen4-35b-heretic-gguf-t8-f16

## Resumen

Qwen4-35B-A3B "heretic-abliterated" es un checkpoint derivado del modelo base Qwen/Qwen4-35B-A3B (desarrollado por Alibaba Qwen) al que se le ha aplicado una técnica de *abliteration* orientada a reducir la tasa de rechazos (refusals) manteniendo una divergencia KL baja respecto al modelo original. Esta ficha concreta, publicada por el usuario jeanjean38, es la exportación GGUF en precisión `f16` de la variante identificada como "trial T8" dentro de un estudio denominado ARA, y se distribuye únicamente como artefacto de investigación.

El modelo base es un transformer de tipo Mixture-of-Experts (MoE) con 35B parámetros nominales y aproximadamente 3B parámetros activos por token (de ahí el sufijo A3B), aunque el repositorio safetensors declara 55.518.065.792 parámetros totales. El repo GGUF ocupa 114 GB y el fichero de pesos `f16` pesa 103,5 GiB a 16,0 bits por peso. El vocabulario es de 248.320 tokens y el token EOS es 248.046.

La relevancia de esta publicación es doble: por un lado documenta de forma reproducible el impacto de la cuantización y de la abliteración sobre métricas estándar (PIQA, ARC-Easy, HellaSwag, WinoGrande) y sobre la divergencia KL frente al modelo base; por otro, advierte explícitamente de que se trata de un artefacto de investigación que no debe desplegarse tal cual ni usarse para generar contenido dañino.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE), modelo base Qwen4-35B-A3B |
| Parametros totales | 55.518.065.792 (safetensors del repo); nomenclatura comercial 35B-A3B |
| Parametros activos | ~3B por token (según denominación A3B del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | f16 (este repo); q4km en repos hermanos (Q4_K_M, 5,38 BPW) |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (fichero `qwen4-35b-heretic-t8-f16.gguf`, 103,5 GiB, 16,0 BPW); incluye `mmproj` multimodal y cabeza MTP en f16 |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con arquitectura Mixture-of-Experts: de los 55,5B parámetros totales declarados en safetensors, solo unos 3B se activan por token, lo que reduce el coste computacional de inferencia manteniendo una capacidad de representación propia de un modelo mucho mayor. El repositorio incluye además un proyector multimodal (`mmproj`) y una cabeza MTP (multi-token prediction) en f16, lo que sugiere soporte de entrada visual y decodificación especulativa mediante predicción multi-token. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base.

Sobre ese checkpoint se aplicó una técnica de *abliteration* (modificación de direcciones de activación para suprimir el comportamiento de rechazo) y se seleccionó la variante T8 como una de las tres direcciones de ablación Pareto-óptimas del estudio ARA, equilibrando reducción de rechazos y deriva KL. La exportación a GGUF se realizó con llama.cpp y la evaluación se ejecutó sobre backend CUDA con el pin `74e7f4465`, offload completo en una H200 de 143,8 GB. Los scorers empleados fueron conteo de palabras clave de rechazo sobre `mlabonne/harmful_behaviors` (test[:100]) y KL de primera token sobre `mlabonne/harmless_alpaca`, con exactitud vía lm_eval en `piqa`, `arc_easy`, `hellaswag` y `winogrande`. La comparación "twin" calcula KL(q4km ‖ f16) sobre las mismas 100 prompts para aislar la deriva exclusiva de cuantización.

## Capacidades

- Generación de texto en inglés con pipeline `text-generation`.
- Razonamiento y respuesta a instrucciones heredados del modelo base Qwen4-35B-A3B.
- Procesamiento multimodal: el repo incluye un proyector multimodal `mmproj-*f16.gguf`, lo que habilita entrada de imágenes en llama.cpp.
- Decodificación especulativa mediante cabeza MTP (`mtp-*f16.gguf`), orientada a acelerar la generación.
- Comportamiento de rechazo reducido por abliteración (7/100 rechazos frente a 6/100 del ancla HF), lo que amplía el rango de prompts que el modelo responde.
- Compatibilidad con endpoints (`endpoints_compatible` en los tags de Hugging Face).
- No se documenta soporte explícito de tool calling, function calling ni razonamiento agéntico multi-paso en la información disponible.

## Casos de uso

- Investigación sobre alineación y abliteración: el modelo sirve como artefacto controlado para medir cómo varía la tasa de rechazos y la divergencia KL entre variantes T2 y T8, en f16 y q4km, sobre el mismo backend y los mismos scorers.
- Estudio de deriva por cuantización: comparar `t8-f16` con `t8-q4km` (KL twin 0,2362) permite cuantificar cuánto degrada Q4_K_M la distribución de primera token respecto a f16.
- Evaluación reproducida con lm_eval: los scripts y pins documentados (llama.cpp CUDA `74e7f4465`, n_vocab 248320, eos 248046) permiten replicar PIQA, ARC-Easy, HellaSwag y WinoGrande en hardware propio.
- Pruebas de robustez de filtros de seguridad: usar el modelo como caso adverso para validar clasificadores de contenido o guardarraíles en pipelines de moderación.
- Inferencia local con llama.cpp o llama-cpp-python: el formato GGUF es agnóstico de backend y permite cargar el modelo en entornos con suficiente memoria (103,5 GiB en f16).
- Análisis multimodal experimental: gracias al `mmproj` incluido, se puede probar la ruta de visión en llama.cpp para tareas de descripción de imagen en un contexto de investigación.
- Comparación de cabezas MTP: evaluar la ganancia de throughput de la predicción multi-token frente a decodificación autoregresiva estándar en el mismo checkpoint.

## Benchmarks y rendimiento

Resultados publicados en la model card para este GGUF f16 frente al ancla HF del mismo tag (delta = GGUF − ancla HF):

| Métrica | Ancla HF | Este GGUF (f16) | Δ |
|---|---|---|---|
| Rechazos (n/100) | 6/100 | 7/100 | +1 |
| KL vs base | 0,0419 | 0,1714 | +0,1295 |
| PIQA | 0,8194 | 0,8259 | +0,0065 |
| ARC-Easy | 0,7980 | 0,8022 | +0,0042 |
| HellaSwag | 0,8305 | 0,8319 | +0,0014 |
| WinoGrande | 0,7214 | 0,7127 | −0,0087 |

Comparativa entre los cuatro repos hermanos del mismo estudio (mismo backend llama.cpp CUDA, offload completo):

| Repo | dtype | Rechazos /100 | KL vs base | KL vs twin f16 | PIQA | ARC-Easy | HellaSwag | WinoGrande | Tamaño | BPW |
|---|---|---|---|---|---|---|---|---|---|---|
| t2-f16 | f16 | 4/100 | 0,2782 | — (self) | 0,8156 | 0,7938 | 0,8289 | 0,6914 | 103,5 GiB | 16,0 |
| t2-q4km | q4km | 8/100 | 0,3687 | 0,1946 | 0,8226 | 0,7934 | 0,8231 | 0,6969 | 34,8 GiB | 5,38 |
| t8-f16 | f16 | 7/100 | 0,1714 | — (self) | 0,8259 | 0,8022 | 0,8319 | 0,7127 | 103,5 GiB | 16,0 |
| t8-q4km | q4km | 5/100 | 0,2829 | 0,2362 | 0,8226 | 0,8001 | 0,8269 | 0,7151 | 34,8 GiB | 5,38 |

No se han publicado resultados de MMLU, HumanEval ni GSM8K en la información disponible.

## Requisitos de hardware

- VRAM estimada para f16: ~103,5 GiB de pesos más overhead de contexto y caché KV; la evaluación se realizó con offload completo en una NVIDIA H200 de 143,8 GB.
- Para la variante q4km (repos hermanos): ~34,8 GiB, viable en una A100 80 GB, H100 80 GB o RTX 6000 Ada 48 GB con margen.
- En GPUs de consumo (RTX 4090 24 GB, RTX 3090 24 GB) no cabe el f16; la q4km requeriría offload parcial a CPU o una GPU de 48 GB o superior.
- Opciones de despliegue: llama.cpp y `llama-cpp-python` (documentados); el formato GGUF es compatible con Ollama y otros runners basados en llama.cpp. No se documenta soporte en vLLM ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada; la presencia de cabeza MTP sugiere optimización de decodificación especulativa, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| jeanjean38/qwen4-35b-heretic-gguf-t8-f16 (este) | 55,5B totales / ~3B activos | no disponible | apache-2.0 | GGUF f16 | Abliterado, 7/100 rechazos, KL 0,1714 |
| jeanjean38/qwen4-35b-heretic-gguf-t8-q4km | 55,5B totales / ~3B activos | no disponible | apache-2.0 | GGUF q4km | 5/100 rechazos, KL 0,2829, 34,8 GiB |
| jeanjean38/qwen4-35b-heretic-gguf-t2-f16 | 55,5B totales / ~3B activos | no disponible | apache-2.0 | GGUF f16 | 4/100 rechazos, KL 0,2782 |
| Qwen/Qwen4-35B-A3B (base) | 55,5B totales / ~3B activos | no disponible | no disponible | safetensors | Modelo de referencia sin abliterar |

No se dispone de datos de benchmarks de terceros (MMLU, HumanEval) para comparar con modelos de la misma categoría fuera de la familia Qwen4.

## Limitaciones y advertencias

- Artefacto de investigación: el autor indica explícitamente que no debe desplegarse tal cual y que no debe usarse para generar contenido dañino.
- La abliteración reduce los rechazos de 6/100 a 7/100 en esta variante, lo que implica que el modelo puede responder a prompts que el base rechazaría; requiere guardarraíles externos en cualquier uso real.
- La divergencia KL frente al base es de 0,1714, muy superior a la del ancla HF (0,0419), lo que indica una alteración sustancial de la distribución de salida.
- Solo se declara soporte de inglés (`en`); no hay evidencia de capacidades multilingües.
- No se documenta la longitud de contexto del modelo base ni de este export, lo que impide planificar despliegues con ventanas largas.
- Riesgo de alucinación no cuantificado en la información disponible; los benchmarks publicados son de elección múltiple (PIQA, ARC-Easy, HellaSwag, WinoGrande) y no miden factualidad.
- La licencia apache-2.0 permite uso comercial, pero el propio autor desaconseja el despliegue y la responsabilidad sobre el contenido generado recae en el usuario.
- El repo pesa 114 GB y el f16 exige hardware de gama alta (H200 o equivalente); la variante q4km introduce una deriva KL twin de 0,2362 respecto al f16.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/jeanjean38/qwen4-35b-heretic-gguf-t8-f16
- Repo hermano t2-f16: https://huggingface.co/jeanjean38/qwen4-35b-heretic-gguf-t2-f16
- Repo hermano t2-q4km: https://huggingface.co/jeanjean38/qwen4-35b-heretic-gguf-t2-q4km
- Repo hermano t8-q4km: https://huggingface.co/jeanjean38/qwen4-35b-heretic-gguf-t8-q4km
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Dataset de evaluación de rechazos: https://huggingface.co/datasets/mlabonne/harmful_behaviors
- Dataset de evaluación KL: https://huggingface.co/datasets/mlabonne/harmless_alpaca
- llama.cpp (backend de inferencia y cuantización): https://github.com/ggml-org/llama.cpp
- lm_eval (harness de evaluación): https://github.com/EleutherAI/lm-evaluation-harness
