# junmo-k/gemma-4-26B-A4B-it-qat-q4_0-mlx-aligned-vlm-mtp

## Resumen

`gemma-4-26B-A4B-it-qat-q4_0-mlx-aligned-vlm-mtp` es una conversión a MLX en 4 bits del modelo `google/gemma-4-26B-A4B-it-qat-q4_0-unquantized`, publicada por el usuario junmo-k. El modelo parte de la arquitectura Gemma 4 en configuración MoE (26 225 647 442 parámetros totales según los safetensors), con cuantización QAT q4_0 de Google aplicada sobre el backbone de texto, torre de visión en bf16 y una cabeza de predicción multi-token (MTP) añadida para decodificación especulativa en el runtime oMLX.

La relevancia de esta ficha está en que combina tres piezas que rara vez aparecen juntas en un solo checkpoint MLX: pesos de texto ajustados exactamente a la retícula QAT q4_0 de Google, torre de visión sin cuantizar y cabeza MTP fusionada como `language_model.mtp.*` en `model-mtp.safetensors`. El resultado es un modelo multimodal image-text-to-text que puede servirse con decodificación especulativa integrada, sin necesidad de un drafter externo.

El autor verifica que los 1 279 tensores de texto son idénticos byte a byte a los del repo `mlx-community/gemma-4-26B-A4B-it-qat-q4_0-mlx-aligned` (revisión `745a97a7`), y que los 404 tensores adicionales corresponden a la torre de visión, `embed_vision` y la cabeza MTP. Es, por tanto, una extensión multimodal de esa conversión, no una cuantización nueva. El repo ocupa 17,8 GB y la licencia declarada es Apache-2.0, con enlace a la licencia específica de Gemma 4 de Google.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Gemma 4) con torre de visión y cabeza MTP para decodificación especulativa |
| Parámetros totales | 26 225 647 442 |
| Parámetros activos | no disponible (el nombre A4B sugiere ~4B activos, no confirmado en la información) |
| Longitud de contexto | no disponible (se han medido pruebas a 30K tokens) |
| Tipos de cuantización | 4-bit affine, group size 32, retícula QAT q4_0 (`code ∈ [-8, 7]`); router MoE en bf16; torre de visión en bf16; cabeza MTP en bf16 |
| Idiomas soportados | no disponible (verificados coreano e inglés en las pruebas del autor) |
| Licencia | Apache-2.0 (con enlace a la licencia Gemma 4 de Google) |
| Formato de pesos | safetensors (MLX affine: `scale = s`, `bias = -8·s`) |

## Arquitectura y entrenamiento

El modelo es una conversión, no un entrenamiento nuevo. El backbone de texto es un transformer MoE de Gemma 4 cuantizado con QAT q4_0 por Google: cada bloque lineal de 32 elementos se recupera exactamente de la retícula (`w = code · s`, `code ∈ [-8, 7]`) y se almacena como parámetros affine de MLX. La excepción es `router.proj`, que permanece en bf16 para preservar la precisión del enrutado entre expertos. La torre de visión se mantiene en bf16 sin cuantizar, y la cabeza MTP se fusiona desde `google/gemma-4-26B-A4B-it-assistant` en bf16, con `text_config.mtp_assistant_config` y `mtp_num_hidden_layers` en `config.json`.

El método de conversión procede de `mlx-community/gemma-4-26B-A4B-it-qat-q4_0-mlx-aligned` (Apache-2.0), que descarta la torre de visión; este repo aplica la misma conversión y la conserva. El script `conversion/convert_vlm_mtp.py` carga el checkpoint QAT bf16 con mlx-vlm y recupera la retícula mediante `recover_grid_step`: barrido de `k` por bloque de 32 (`absmax/k`) con tolerancia de residuo 0,075 y tres refits por mínimos cuadrados del paso. La fidelidad de la retícula se mide como RMSE relativo de los pesos desquantizados frente al checkpoint bf16 QAT: 0,178–0,184 % en expertos MoE, 0,178–0,186 % en MLP denso, 0,175–0,190 % en atención q/k/v/o y 0,201 % en `embed_tokens`, todo con desquantización en fp32.

## Capacidades

- Generación de texto conversacional con plantilla de chat (`-it`).
- Razonamiento y generación de código, con soporte medido para copia de funciones y emisión de llamadas `edit_file` en flujos de agente.
- Comprensión de imágenes (image-text-to-text): la torre de visión en bf16 describe correctamente imágenes sintéticas con texto y formas.
- Tool calling / function calling: el autor prueba células de agente con definiciones de herramientas y resultados de `read_file`.
- Decodificación especulativa mediante cabeza MTP fusionada, con aceptación medida del 64,7 % (3 549 de 5 482 tokens borrador, 2,18 tokens por ciclo de verificación en 44 peticiones).
- Capacidades multilingües: verificación cualitativa en coreano (10 prompts, 512 tokens, sin respuestas vacías ni fuga de hanja o kana) e inglés; el resto de idiomas no está documentado.
- Modo de generación con muestreo (temperatura 1.0, top_p 0.95, top_k 64) y decodificación greedy.

## Casos de uso

- Agentes de edición de código: con MTP activado, el modelo alcanza 222,9 tok/s en `Gtool16K` frente a 118,0 tok/s sin MTP (+89,0 %), lo que lo hace adecuado para bucles de agente que emiten llamadas `edit_file` sobre archivos de 16K tokens.
- Copia y refactorización de funciones: en `Gcopy16K` pasa de 118,7 a 176,1 tok/s con MTP (+48,3 %), útil en tareas de reescritura de código donde el modelo reproduce fragmentos largos.
- Asistente conversacional multimodal: la torre de visión en bf16 permite describir imágenes y responder preguntas sobre ellas con el mismo checkpoint, servido por `VLMBatchedEngine` de oMLX.
- Procesamiento de documentos largos en local: las pruebas a 30K tokens (102,9 tok/s sin MTP) indican viabilidad para resumir o extraer información de documentos extensos en hardware Apple Silicon.
- Despliegue en estación de trabajo Mac: con 16,9 GB de shards de backbone y visión más 0,84 GB de cabeza MTP, cabe en equipos con memoria unificada amplia (medido en Mac Studio M5 Ultra de 256 GB).
- Generación de prosa y chat: con MTP desactivado mantiene 159,2 tok/s en prompts de 128 tokens y 145,4 tok/s en 4K, por lo que conviene dejar MTP apagado en conversación libre.
- Experimentación con decodificación especulativa: la cabeza MTP fusionada y el script de conversión permiten reproducir y medir aceptación de borrador en distintos regímenes de contexto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. El autor publica métricas propias de fidelidad y velocidad:

| Métrica | Resultado |
|---|---|
| RMSE relativo de pesos 4-bit vs bf16 QAT (expertos MoE) | 0,178–0,184 % |
| RMSE relativo de pesos 4-bit vs bf16 QAT (atención q/k/v/o) | 0,175–0,190 % |
| Cambio de NLL medio vs bf16 QAT (48 ventanas de 1 024 tokens, coreano e inglés) | −0,13 % (IC 95 % bootstrap: −0,77 % a +0,35 %) |
| Coincidencia top-1 con checkpoint bf16 | 82,7 % |
| Aceptación MTP (profundidad adaptativa) | 64,7 % (3 549/5 482 tokens; 2,18 tokens por ciclo) |
| Decode P128 (MTP off / on) | 159,2 / 119,9 tok/s (−24,7 %) |
| Decode P4K (MTP off / on) | 145,4 / 126,1 tok/s (−13,3 %) |
| Decode P16K (MTP off / on) | 118,2 / 108,9 tok/s (−7,8 %) |
| Decode P30K (MTP off / on) | 102,9 / 94,0 tok/s (−8,6 %) |
| Decode Gcopy16K (MTP off / on) | 118,7 / 176,1 tok/s (+48,3 %) |
| Decode Gtool16K (MTP off / on) | 118,0 / 222,9 tok/s (+89,0 %) |
| Decode Gcopy30K (MTP off / on) | 102,4 / 105,2 tok/s (+2,8 %) |
| Decode Gtool30K (MTP off / on) | 101,2 / 101,4 tok/s (+0,1 %) |

Medido en Mac Studio (Apple M5 Ultra, 256 GB) con oMLX v0.8.5, mlx 0.32.5 y mlx-vlm 0.8.1. En decodificación greedy (temperatura 0, 128 tokens, MTP a profundidad fija 3), 6 de 10 prompts coinciden exactamente con MTP off; los otros 4 divergen tras 118–337 caracteres por elecciones de palabras casi empatadas.

## Requisitos de hardware

- VRAM/memoria estimada: 16,9 GB de shards de backbone y visión más 0,84 GB de cabeza MTP; el repo completo ocupa 17,8 GB. Requiere memoria unificada o VRAM suficiente para cargar el checkpoint completo en MLX.
- GPU recomendadas: Apple Silicon con memoria unificada amplia; el autor valida en Mac Studio con Apple M5 Ultra y 256 GB. No hay datos de despliegue en GPU NVIDIA o AMD en la información disponible.
- Cabe en GPU de consumo: no hay confirmación para RTX 4090 u otras GPU de consumo; el formato MLX está orientado a Apple Silicon.
- Opciones de despliegue: oMLX v0.8.5 (visión + MTP, con `mtp_enabled: true` y `vlm_mtp_enabled: false`) y mlx-vlm 0.8.1 (visión sin MTP, descargando con `--exclude "model-mtp.safetensors"`). No se documenta vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 159,2 tok/s en prosa corta (P128) sin MTP; 222,9 tok/s en agente con tool calling a 16K con MTP; 94,0 tok/s en prosa a 30K con MTP. A 30K el controlador adaptativo de oMLX aparca el drafter parte de la ejecución, por lo que la ganancia de MTP se diluye.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Visión | MTP | Licencia | Formato |
|---|---|---|---|---|---|---|
| Este modelo (junmo-k) | 26,2B | no disponible | Sí (bf16) | Sí (fusionada) | Apache-2.0 | safetensors MLX |
| `mlx-community/gemma-4-26B-A4B-it-qat-q4_0-mlx-aligned` | 26,2B | no disponible | No | No | Apache-2.0 | safetensors MLX |
| `google/gemma-4-26B-A4B-it-qat-q4_0-unquantized` | 26,2B | no disponible | No disponible | No | Gemma 4 (Google) | safetensors bf16 |
| `google/gemma-4-26B-A4B-it-assistant` | no disponible | no disponible | no disponible | Sí (drafter) | no disponible | safetensors bf16 |

La comparación se limita a los modelos citados en la información disponible; no se dispone de datos de benchmarks estándar para contrastar con alternativas de otros fabricantes.

## Limitaciones y advertencias

- Es una conversión de pesos, no un modelo entrenado: hereda sesgos y limitaciones del checkpoint base de Google, no documentados en esta ficha.
- Riesgo de alucinación inherente a los modelos generativos; no se han publicado evaluaciones de factualidad.
- La licencia declarada es Apache-2.0, pero el enlace apunta a la licencia Gemma 4 de Google; conviene revisar las condiciones de uso comercial de Gemma 4 antes de producción.
- Idiomas soportados no documentados: solo hay verificación cualitativa en coreano e inglés; el comportamiento en castellano u otros idiomas no está validado.
- Longitud de contexto máxima no especificada; las pruebas llegan a 30K tokens pero no confirman el límite real.
- MTP penaliza la prosa libre entre un 8 % y un 25 %; el autor recomienda desactivarlo en chat y activarlo en agentes de código.
- La decodificación greedy con MTP no es idéntica a la de sin MTP (4 de 10 prompts divergen), lo que afecta a la reproducibilidad exacta.
- mlx-vlm 0.8.1 no soporta MTP para Gemma 4: un carga estricta rechaza los tensores `language_model.mtp.*`, obligando a excluir `model-mtp.safetensors`.
- El despliegue está limitado al ecosistema MLX/oMLX; no hay soporte documentado para vLLM, llama.cpp, Ollama o TGI.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, sin validación comunitaria independiente.

## Enlaces

- Hugging Face: https://huggingface.co/junmo-k/gemma-4-26B-A4B-it-qat-q4_0-mlx-aligned-vlm-mtp
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it-qat-q4_0-unquantized
- Conversión de referencia sin visión: https://huggingface.co/mlx-community/gemma-4-26B-A4B-it-qat-q4_0-mlx-aligned
- Drafter MTP: https://huggingface.co/google/gemma-4-26B-A4B-it-assistant
- Runtime oMLX: https://github.com/jundot/omlx
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
