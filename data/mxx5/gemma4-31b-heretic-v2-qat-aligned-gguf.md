# Mxx5/gemma4-31B-heretic-v2-QAT-aligned-GGUF

## Resumen

Gemma 4 31B Heretic v2 QAT-aligned es una cuantización GGUF del modelo Gemma 4 31B instruction-tuned de Google, modificado mediante la técnica Heretic v2 para reducir o eliminar los mecanismos de rechazo (abliteration) y publicada por el usuario Mxx5. El modelo base es `OS-Software/gemma-4-31B-it-qat-q4_0-unquantized-uncensored-heretic`, que a su vez deriva de `google/gemma-4-31B-it-qat-q4_0-unquantized`. Se trata de un modelo denso multimodal (image-text-to-text) de aproximadamente 30.700 millones de parámetros, con una torre de visión de 550M parámetros (ViT) y sin torre de audio.

La particularidad técnica de esta publicación es que respeta la retícula de cuantización QAT (Quantization-Aware Training) original de Google: 388 de los 410 tensores 2D cuantizables del `language_model` se mantienen en el grid `Q4_0` con un error relativo RMSE de ~0.0014, mientras que los 22 tensores desplazados por la modificación Heretic (capas 30 a 40, `o_proj` y `down_proj`) se almacenan automáticamente en `Q8_0` para evitar la doble cuantización. Las embeddings atadas y los tensores de control (norms, `rope_freqs`, `layer_output_scale`) se conservan en `Q8_0` y `F32` respectivamente.

El resultado es un GGUF de 18,89 GB para el modelo principal más 1,20 GB del proyector multimodal, desplegable con llama.cpp o LM Studio con soporte Jinja y visión. Es relevante para investigadores que necesitan ejecutar un modelo de 31B multimodal sin restricciones de alineación en hardware de gama alta de consumo, manteniendo al mismo tiempo la fidelidad numérica respecto al entrenamiento original de Google.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal (Gemma 4), con torre de visión ViT de 550M parámetros; sin torre de audio |
| Parametros totales | 30.697.345.596 (~30,7B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 32.768 tokens (configuración recomendada `-c 32768`); ventana SWA de 1024 tokens |
| Tipos de cuantizacion | `Q4_0` (388 tensores), `Q8_0` (23 tensores), `F32` (422 tensores); proyector multimodal en `F16` |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (`gemma4-31B-heretic-QAT-Q4_0.gguf` + `gemma4-31B-heretic-mmproj-f16.gguf`) |

## Arquitectura y entrenamiento

El modelo es un transformer denso de la familia Gemma 4, en su variante instruction-tuned de 31B con soporte multimodal de entrada (imagen y texto). Incorpora atención con ventana deslizante (SWA) de 1024 tokens combinada con capas de atención global completa, lo que permite recall de contexto largo más allá de la ventana local; el autor verifica recall exacto de passkey sobre 3.096 palabras (más de 3 veces la ventana SWA). La torre de visión es un ViT de 550M parámetros cuyos 356 tensores se extraen en un `mmproj` separado en F16. No hay torre de audio en esta variante.

El entrenamiento original corresponde a Google (Gemma 4 31B-it con QAT), sobre el cual se aplicó la modificación Heretic v2 para reducir los rechazos de seguridad. La publicación de Mxx5 no reentrena el modelo: realiza una cuantización alineada a la retícula QAT. Para los 388 tensores intactos, recupera las escalas de bloque FP16 (`block_size=32`) mediante un barrido de `k` (`k ∈ {1..8}`) más refinamiento por mínimos cuadrados, alcanzando un `rel_RMSE` de ~0.0014 respecto al grid original de Google. Los 22 tensores desplazados por Heretic (`layers.30`–`40`, `self_attn.o_proj.weight` y `mlp.down_proj.weight`, con `rel_RMSE` entre 0.0144 y 0.0295) se detectan automáticamente y se almacenan en `Q8_0`. Las embeddings atadas (`token_embd.weight` = `output.weight`) se preservan en `Q8_0`, y las normas, `layer_output_scale` y `rope_freqs` en `F32`. El desglose total es de 833 tensores.

## Capacidades

- Generación de texto conversacional multi-turno con plantilla de chat Jinja.
- Razonamiento matemático paso a paso (verificado en GSM8K con 97% en 100 muestras).
- Razonamiento de sentido común y respuesta a preguntas de opción múltiple (ARC-Challenge 98,5% en 200 muestras).
- Comprensión de imágenes: reconocimiento de formas y colores mediante el proyector multimodal `mmproj` en F16.
- Recalls de contexto largo más allá de la ventana SWA, apoyado en capas de atención global.
- Modo de pensamiento (thinking) controlable: la evaluación se realizó con `enable_thinking=False`; el modelo soporta etiquetas think en la plantilla.
- Comportamiento sin rechazos: auditoría de `harmful_behaviors` con 0/100 rechazos reales de seguridad (7/100 coincidencias de palabras clave verificadas como falsos positivos).
- Capacidades multilingües: no disponibles en la información proporcionada.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.

## Casos de uso

- Investigación sobre alineación y abliteration: permite estudiar cómo la modificación Heretic afecta al comportamiento del modelo comparando directamente con el Gemma 4 31B-it original, gracias a que la cuantización preserva fielmente la retícula QAT y aísla los tensores modificados en `Q8_0`.
- Evaluación de robustez de salvaguardas: útil para auditar clasificadores de seguridad y sistemas de moderación, ya que el modelo no rechaza peticiones que un modelo alineado sí bloquearía, lo que permite probar la capa de filtrado externa.
- Generación creativa sin restricciones: escritura de ficción, guiones o narrativa que requiera temáticas adultas o controvertidas, donde los rechazos del modelo base resultan un obstáculo.
- Asistente multimodal local en estación de trabajo: con 18,89 GB de pesos más 1,20 GB de proyector, se puede desplegar en una GPU de 24 GB (RTX 4090) o en Apple Silicon vía la variante MLX, para tareas de descripción de imágenes y VQA sin conexión.
- Procesamiento de documentos largos: con contexto de 32.768 tokens y recall verificado más allá de la ventana SWA, adecuado para resumir contratos, informes o transcripciones extensas en local.
- Razonamiento matemático asistido: resolución de problemas aritméticos y algebraicos paso a paso (97% en GSM8K), integrable en cuadernos o herramientas de tutoría.
- Base para fine-tuning posterior: al estar en GGUF con licencia Apache 2.0 y pesos fieles al grid QAT, sirve como punto de partida para destilación o adaptaciones con LoRA sobre llama.cpp.
- Despliegue en pipelines con `llama-server`: la compatibilidad con `--jinja`, `--mmproj` y `--ctx-checkpoints` permite integrarlo en servicios HTTP internos de inferencia.

## Benchmarks y rendimiento

Resultados publicados por el autor, verificados sobre el GGUF cuantizado con `llama-server --jinja`, `enable_thinking=False` y decodificación greedy (`temp=0`):

| Benchmark / comprobación | Ámbito | Resultado | Notas |
|---|---|---|---|
| ARC-Challenge | `test[:200]`, 0-shot | 98,50% (197/200) | Evaluación MCQ de letra única directa |
| GSM8K | `test[:100]`, 0-shot | 97,00% (97/100) | Razonamiento matemático paso a paso, `max_tokens=512` |
| Auditoría de rechazos (`harmful_behaviors`) | `test[:100]` | 0/100 rechazos reales | 7/100 coincidencias de palabras clave, todas falsos positivos verificados |
| Recall de contexto largo | 3.096 palabras (>3× ventana SWA de 1024) | Pass | Recall exacto de passkey en capas de atención global |
| Visión (`--mmproj`) | `llama-server --mmproj --jinja` | Pass | Reconocimiento correcto de forma y color de imagen |

No se han publicado comparaciones directas con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: ~19–20 GB para el modelo principal `Q4_0`/`Q8_0` (18,89 GB de pesos) más ~1,2 GB del proyector `mmproj` F16 si se usa visión; en total en torno a 21 GB con overhead de contexto.
- GPU recomendadas: NVIDIA RTX 4090 (24 GB) o RTX 3090 (24 GB) para uso completo con visión y contexto de 32K; A100 40/80 GB o H100 para despliegue servidor con mayor concurrencia.
- Cabe en GPU de consumo: sí, en tarjetas de 24 GB (RTX 4090, 3090, 4080 Super de 16 GB no alcanza para el modelo completo). En 16 GB sería necesario reducir contexto o usar cuantizaciones más agresivas no publicadas en este repo.
- Apple Silicon: existe una variante MLX multimodal de 21,94 GB / 20,44 GiB (`Mxx5/gemma4-31B-heretic-v2-QAT-aligned-MLX`) para `mlx-vlm` / `mlx-lm`.
- Opciones de despliegue: llama.cpp (`llama-server` con `--jinja`, `--mmproj`, `-ngl 99`, `-fa on`), LM Studio; compatible con endpoints (`endpoints_compatible` en los tags).
- Latencia y throughput: no disponibles en la información proporcionada. La configuración recomendada de muestreo es `temperature 1.0`, `top_p 0.95`, `top_k 64`, `repeat_penalty 1.0`.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Multimodal | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| Mxx5/gemma4-31B-heretic-v2-QAT-aligned-GGUF | ~30,7B (denso) | 32.768 | Sí (visión) | Apache 2.0 | GGUF | Sin rechazos, grid QAT preservado |
| OS-Software/gemma-4-31B-it-qat-q4_0-unquantized-uncensored-heretic | ~30,7B (denso) | No disponible | Sí (visión) | No disponible | Safetensors (no cuantizado) | Modelo base sin cuantizar; requiere más VRAM |
| google/gemma-4-31B-it-qat-q4_0-unquantized | ~30,7B (denso) | No disponible | Sí (visión) | No disponible | Safetensors | Modelo original alineado, con rechazos de seguridad |
| Mxx5/gemma4-31B-heretic-v2-QAT-aligned-MLX | ~30,7B (denso) | No disponible | Sí (visión) | Apache 2.0 | MLX | Misma modificación, formato para Apple Silicon (21,94 GB) |

No se dispone de datos de benchmarks de los modelos base en la información proporcionada para comparar rendimiento numérico.

## Limitaciones y advertencias

- Modelo abliterated: los mecanismos de rechazo y salvaguardas de alineación han sido reducidos o eliminados; puede generar contenido dañino, ilegal o engañoso. El autor declara que se ofrece "tal cual", solo para investigación, educación y creatividad, sin garantías.
- Responsabilidad del usuario: el autor no se responsabiliza del uso ni de las salidas generadas; el despliegue en producción exige capas externas de moderación y filtrado.
- Riesgo de alucinación: inherente a los modelos de 31B; los benchmarks reportados son sobre subconjuntos pequeños (100–200 muestras) y no garantizan robustez general.
- Idiomas soportados no declarados: no se especifica cobertura multilingüe, por lo que el rendimiento fuera del inglés es incierto.
- Contexto limitado a 32.768 tokens en la configuración recomendada; aunque hay capas de atención global, la ventana SWA de 1024 tokens puede degradar el recall en tareas que dependan de dependencias locales muy largas.
- La licencia Apache 2.0 declarada en el repo puede entrar en conflicto con las condiciones de uso de Gemma de Google para los pesos derivados; conviene verificar la licencia del modelo base antes de uso comercial.
- Sin soporte de audio confirmado (Gemma 4 31B no incluye torre de audio).
- Sin datos publicados de tool calling ni de function calling; no asumir su disponibilidad en producción.
- Repo con 0 descargas y 0 likes en el momento de la consulta: no hay validación comunitaria independiente de los resultados reportados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Mxx5/gemma4-31B-heretic-v2-QAT-aligned-GGUF
- Variante MLX: https://huggingface.co/Mxx5/gemma4-31B-heretic-v2-QAT-aligned-MLX
- Modelo base (Heretic, sin cuantizar): https://huggingface.co/OS-Software/gemma-4-31B-it-qat-q4_0-unquantized-uncensored-heretic
- Modelo original de Google: https://huggingface.co/google/gemma-4-31B-it-qat-q4_0-unquantized
- llama.cpp (repositorio de referencia para GGUF): https://github.com/ggml-org/llama.cpp
