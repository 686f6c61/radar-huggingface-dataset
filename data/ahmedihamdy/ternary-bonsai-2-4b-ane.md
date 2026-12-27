# ahmedihamdy/Ternary-Bonsai-2-4B-ANE

## Resumen

Ternary-Bonsai-2-4B-ANE es una conversión a Core ML del modelo Ternary-Bonsai-2-4B (2 bits ternarios) de Prism ML, derivado a su vez de Qwen/Qwen3.5-4B, realizada por el usuario ahmedihamdy. El objetivo es ejecutar el modelo íntegramente en el Apple Neural Engine (ANE) de los chips Apple Silicon, con 0 GB de memoria GPU y 0 operaciones delegadas fuera del ANE según MLComputePlan, de modo que el conjunto de la GPU quede libre para otras cargas.

El modelo conserva la estructura híbrida de Qwen3.5: 32 capas de decodificación, de las cuales 24 son Gated DeltaNet agrupadas y 8 son Grouped-Query Attention, con una ventana de contexto nativa de 131.072 tokens y capacidades de visión (torre ViT de 24 bloques). La conversión añade decodificación especulativa DFlash2 con bloques de 16 tokens en un borrador de 6 capas, además de una cabecera multiforma de 248.320 tokens repartida en las funciones `main`, `verify_16` y `draft_15`. Son 88 funciones compiladas como ML Program multifunción con MLState persistente e IOSurface cero-copia.

La relevancia actual es que permite inferencia multimodal y de razonamiento con contexto largo sobre macOS en hardware Apple Silicon sin tocar la GPU, lo que posibilita convivir con otros procesos gráficos o de cómputo. El repositorio ocupa 10,7 GB, tiene licencia Apache 2.0 y registra 91 descargas desde su publicación el 24 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida Qwen3.5: 32 capas (24 Gated DeltaNet agrupadas + 8 Grouped-Query Attention), más torre ViT de 24 bloques para visión y borrador DFlash2 de 6 capas |
| Parametros totales | 4B (modelo base Qwen3.5-4B, cuantizado a ternario/2 bits) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 131.072 tokens (128K), con niveles de contexto 8K, 16K, 32K, 64K y 128K |
| Tipos de cuantizacion | Ternaria / 2 bits (LUT expandido a FP16 en ANE); repo derivado de `Ternary-Bonsai-2-4B-mlx-2bit` |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Core ML ML Program multifunción (`mlmodelc`, `.mlpackage`) con MLState y IOSurface; no se publican safetensors ni GGUF |

## Arquitectura y entrenamiento

La arquitectura procede de Qwen/Qwen3.5-4B y fue cuantizada a ternaria (2 bits) por Prism ML como Ternary-Bonsai-2-4B (repo `prism-ml/Ternary-Bonsai-2-4B-mlx-2bit` en formato MLX). Sobre esa base, ahmedihamdy ha compilado el modelo completo a Core ML: 32 capas de decodificación (24 Gated DeltaNet + 8 GQA), cabecera multiforma de 248.320 tokens dividida en tres funciones (`main`, `verify_16`, `draft_15`), torre de visión de 24 bloques y un borrador especulativo DFlash2 de 6 capas con ventana deslizante de 4.096 tokens y funciones `draft_round_16` e `ingest_context_64`.

El despliegue usa ML Program multifunción (`ModelDescription.functions`) con MLState persistente e IOSurface cero-copia, y se verificó con MLComputePlan que 0 operaciones quedan fuera del ANE entre las 88 funciones compiladas. No se dispone de información sobre el dataset de entrenamiento, número de tokens, composición, ni sobre procesos de RLHF o DPO. La innovación técnica destacable es doble: por un lado, el paso a ternario/2 bits (expansión a FP16 en las bancos del ANE durante la ejecución); por otro, la decodificación especulativa DFlash2 con bloques de 16 tokens, que multiplica el throughput whenever los tokens draft son aceptados, ya que una pasada paralela de verify 8/16 tokens reutiliza los mismos pesos FP16 con latencia casi idéntica a un paso de 1 token.

## Capacidades

- Generación de texto conversacional y de razonamiento, con modo `thinking` activado mediante etiquetas think y desactivable con `/no_think`.
- Generación de código (Python) y tareas de programación en un paso con `temperature = 0.7` medido en el repo.
- Capacidades multimodales de visión: pipeline `image-text-to-text`, torre ViT de 24 bloques compilada al ANE.
- Contexto largo de 128K tokens con niveles progresivos 8K→16K→32K→64K→128K y warmup en segundo plano del siguiente nivel.
- Decodificación especulativa DFlash2 de bloques de 16 tokens con rewind exacto del drafter en conversaciones multi-turno.
- Soporte de prompt cache en SSD (`astro_ssd_prompt_cache`) para reanudar prefijos largos en follow-ups.
- Capacidades de agente y tool calling: no se detalla en la información disponible; el modelo base Qwen3.5-4B es multimodal y compatible con agentes, pero el repo no documenta el soporte de function calling en el port Core ML.
- Multilingüe: no disponible.

## Casos de uso

- Asistente de código local en macOS: el modelo mantiene 34,3–40,6 tok/s con razonamiento activado en prompts de 1.3K–5K tokens, por lo que sirve para autocompletado y explicación de código en editores como VS Code o Cursor sin ocupar la GPU del Mac.
- Chat conversacional multiturno con contexto largo: los 131.072 tokens de ventana permiten arrastrar conversaciones extensas; el rewind exacto del drafter DFlash2 mantiene 34,3–38,5 tok/s en multi-turno con etiquetas think activadas.
- Aplicación multimodal de análisis de documentos y capturas: la torre ViT y el pipeline `image-text-to-text` permiten extraer información de imágenes o capturas de pantalla y responder preguntas sobre ellas en local.
- Búsqueda y razonamiento sobre repositorios largos: 607 tok/s de prefill a 5K tokens y `astro_ssd_prompt_cache` hacen viable reanudar sesiones sobre el mismo prefijo de código sin re-procesar el contexto.
- Agente autónomo multi-paso con razonamiento: el modo think permite encadenar pasos de chain-of-thought en un modelo de 4B ejecutado íntegramente en ANE, útil para scripts de automatización local.
- Entorno de privacidad estricta: al no usar GPU ni servicios externos, encaja en flujos con datos sensibles donde no se puede enviar información a la nube; el 0 GB de memoria GPU libera el chip gráfico para vídeo, edición o entrenamiento.
- Benchmarking y prototipado de inferencia en Apple Silicon: los 88 kernels compilados al ANE y el `MLComputePlan` sin operaciones fuera del ANE lo convierten en una plataforma de referencia para comparar cuantización ternaria frente a MLX 2 bits en la misma máquina.

## Benchmarks y rendimiento

Métricas publicadas por el autor (Apple M5 Pro, 48 GB de memoria unificada, `temperature = 0.7`, `top_p = 0.95`, `top_k = 20`, 0 GB de memoria GPU):

| Carga | Apple Neural Engine plano (`reply_1`) | Con DFlash2 (`block_size = 16`) | Notas |
| --- | ---: | ---: | --- |
| Programación Python y razonamiento (etiquetas think, prompt 1.3K–5K) | 18.5–19.3 tok/s | 36.8–40.6 tok/s | 1.9x–2.2x |
| Chat multiturno y relato creativo (etiquetas think) | 18.5 tok/s | 34.3–38.5 tok/s | 1.85x–2.08x con rewind del drafter |
| Follow-up de código multiturno de 4K (etiquetas think, con `astro_ssd_prompt_cache`) | 18.5 tok/s | 35.1 tok/s | 1.90x, prefijo restaurado |
| Respuesta directa sin thinking (`/no_think`) | 18.5 tok/s | 52.0–60.4 tok/s | Sin prosa de razonamiento |

Prefill y paridad:
- Prefill de texto: 502–524 tok/s a 1.5K tokens; 607 tok/s a 5K tokens (`prompt_128`, nivel base de 8K); escalado progresivo 8K→16K→32K→64K→128K.
- TTFT tras pausa idle en Astronomical (con prompt cache SSD): 1.40 s, 0 recompilaciones.
- Paridad de logits al final del prompt frente a referencia GPU: coseno 0.999945 y 0 valores no finitos.
- Speedup frente a 18.5 tok/s de decodificación plana en ANE: 1.8x–2.2x.

No se han publicado resultados de benchmarks clásicos (MMLU, HumanEval, GSM8K) en la información disponible. Tampoco hay número de operaciones fuera del ANE distinto de 0, ni más cifras que las del cuadro.

## Requisitos de hardware

- GPU/VRAM: no aplica como GPU, el modelo está compilado para Apple Neural Engine. El bundle residente ocupa 5,76 GB en disco (1 GB = 2^30 bytes) y usa memoria unificada del SoC; el repo completo, 10,7 GB.
- Memoria unificada recomendada: en pruebas con Apple M5 Pro de 48 GB; no se publican requisitos mínimos para chips menores.
- GPU Apple Silicon compatibles: cualquier chip con Neural Engine bajo macOS; el autor ha verificado específicamente Apple M5 Pro. No se indica compatibilidad con M1/M2/M3/M4 en la información disponible.
- Cabe en GPU consumer: sí, porque no usa GPU; se ejecuta en el Neural Engine del propio SoC. No hay driver CUDA/ROCm ni soporte para GPUs NVIDIA/AMD en esta variante Core ML.
- Opciones de despliegue: Astronomical (app macOS del autor, con Local API), directamente vía Core ML en macOS, con `astro_ssd_prompt_cache` para prompt cache en SSD. No hay soporte documentado para vLLM, llama.cpp, Ollama o TGI en esta variante.
- Throughput estimado: 34–41 tok/s en uso diario con DFlash2, 52–60 tok/s sin thinking, 607 tok/s de prefill a 5K, TTFT de 1.40 s tras pausa idle.
- Referencia comparativa: los modelos 2B (43–48 tok/s) y 9B (17–29 tok/s) de la misma colección ANE; el 9B es el tier superior para razonamiento multimodal con 0 GB GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento ANE/GPU | Licencia | Disponibilidad |
| --- | --- | --- | --- | --- | --- |
| Ternary-Bonsai-2-4B-ANE (este) | 4B (ternario/2 bits) | 131.072 tokens | 34,3–40,6 tok/s en ANE M5 Pro, 0 GB GPU | Apache 2.0 | Core ML en HF, 91 descargas |
| Ternary-Bonsai-2-2B-ANE | 2B (ternario/2 bits) | no disponible | 43–48 tok/s en ANE M5 Pro | Apache 2.0 | misma colección en HF |
| Ternary-Bonsai-2-9B-ANE | 9B (ternario/2 bits) | no disponible | 17–29 tok/s en ANE M5 Pro | Apache 2.0 | misma colección en HF |
| prism-ml/Ternary-Bonsai-2-4B-mlx-2bit | 4B (2 bits) | no disponible | Ejecución en GPU MLX | no disponible | MLX en HF (modelo base) |
| Qwen/Qwen3.5-4B | 4B (original) | no disponible | Referencia GPU | no disponible | HF |

Nota: la comparativa con modelos no-ANE (llama.cpp, vLLM) no está cubierta en la información disponible.

## Limitaciones y advertencias

- Fijado a hardware Apple Silicon y a macOS: el formato Core ML no es portable a Linux, Windows ni GPUs NVIDIA/AMD. Usar MLX o GGUF en otros entornos.
- La cuantización ternaria y la expansión a FP16 en ANE implica que el peso efectivo es mayor que el nominal de 2 bits; ya advierte el autor que el rendimiento es inferior a MLX 2-bit en GPU.
- Compatibilidad de chips no verificada fuera del M5 Pro: no se garantiza Neural Engine en M1–M4 en la información disponible.
- Repositorio de 10,7 GB para un modelo de 4B; conviene reservar al menos 12 GB de disco libre al descargar y ~6 GB en ejecución residente.
- Riesgo de alucinación: inherente a un modelo de 4B cuantizado a ternario; no se publican evaluaciones de factualidad.
- Idiomas: el repo no lista idiomas soportados; asumir multilingüismo del base Qwen3.5-4B es una inferencia, no un dato confirmado.
- Soporte de tool calling y agentes no documentado en el port Core ML; validar antes de integrar en pipelines de agentes.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones de los modelos base (Qwen3.5-4B y Ternary-Bonsai MLX) por si hubiera términos adicionales; no se indica en la información disponible.
- El port Core ML depende de APIs públicas de Apple y de la versión de macOS; las actualizaciones de Xcode/Core ML podrían requerir recompilación de los 88 kernels.
- No hay benchmarks estándar (MMLU/HumanEval/GSM8K): las cifras publicadas son de throughput y paridad numérica, no de calidad de tarea.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ahmedihamdy/Ternary-Bonsai-2-4B-ANE
- Modelo base MLX 2 bits: https://huggingface.co/prism-ml/Ternary-Bonsai-2-4B-mlx-2bit
- Modelo base original: https://huggingface.co/Qwen/Qwen3.5-4B
- Colección Apple Neural Engine: https://huggingface.co/collections/ahmedihamdy/ternary-bonsai-2-apple-neural-engine-vision-dflash2-6b2e9afc6769c17fe3c54969
- Astronomical (app): https://getastronomical.com/
- Documentación de la API local: https://getastronomical.com/local-api.html
- Repositorio GitHub: https://github.com/aosama/astronomical
- Releases macOS: https://github.com/aosama/astronomical/releases/latest
- Discord: https://discord.gg/E8a5qmhRhr
