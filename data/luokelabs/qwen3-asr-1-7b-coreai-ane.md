# luokelabs/Qwen3-ASR-1.7B-CoreAI-ANE

## Resumen

Qwen3-ASR-1.7B-CoreAI-ANE es una compilación experimental del modelo de reconocimiento automático de voz Qwen3-ASR-1.7B (desarrollado originalmente por Alibaba Cloud) para ejecutarse de extremo a extremo sobre la Apple Neural Engine (ANE) en macOS 27 e iOS 27. Lo publica Luoke Labs como release de investigación, no integrado en productos comerciales y sin garantías de soporte ni actualizaciones.

El paquete combina un codificador de audio Core ML de ventana de 8 segundos en FP16 (24 capas, 104 tokens, con GELU reescrita como aproximación sigmoidea para eliminar el error de GELU en ANE) con un decodificador de texto Core AI con KV gestionada por el host, dividido en 4 chunks de 7 capas más una LM head en 4 partes. El decodificador usa cuantización GPTQ de 4 bits por LUT cada 8 filas, con `down_proj` en INT8 por canal y escalado estático `/128`–`*128` para las activaciones masivas de Qwen3.

Su relevancia radica en que demuestra que un pipeline ASR de 1.700 millones de parámetros puede ejecutarse íntegramente en la NPU de un Mac mini M6 o un iPhone 17 Pro Max con una precisión de 95,35% en 300 ítems de voz real, hasta 1,8 veces más rápido que MLX en GPU y con una reducción del 63% en energía por dictado, además de seguir funcionando en segundo plano con la pantalla bloqueada, algo que iOS interrumpe en la ruta GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline ASR: codificador de audio Core ML (24 capas, ventana de 8 s, 104 tokens, enmascarado) + decodificador de texto Core AI (4 × 7 capas, KV de 512 tokens, LM head en 4 partes) |
| Parametros totales | 1.700 millones (modelo base Qwen3-ASR-1.7B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens de KV fija en el host (suficiente para locuciones de ~25–30 s con contexto moderado) |
| Tipos de cuantizacion | Codificador FP16; decodificador GPTQ 4 bits por LUT cada 8 filas con `down_proj` en INT8 por canal; embeddings en FP16; variante adicional INT8 del decodificador mencionada en benchmarks |
| Idiomas soportados | Chino (zh) e inglés (en) |
| Licencia | Apache 2.0 (heredada de Qwen/Qwen3-ASR-1.7B, Copyright 2026 Alibaba Cloud) |
| Formato de pesos | Core ML (`e17m.mlmodelc`), Core AI (`chunk0`–`chunk3.aimodel`, `head.aimodel`, `build.json`), embeddings FP16 (`embed.f16`), tokenizer y configs JSON |

## Arquitectura y entrenamiento

El modelo es una cuantización y recompilación del Qwen3-ASR-1.7B original, no un entrenamiento nuevo. El codificador de audio se exporta a Core ML en FP16 con una ventana fija de 8 segundos que produce 104 tokens enmascarados; para evitar el error numérico de GELU en la ANE, la activación se sustituye por una aproximación sigmoidea. El decodificador se reparte en cuatro chunks de siete capas cada uno con una única entrada `p64`, más una LM head en cuatro partes con variantes `v1` y `v64`.

La cuantización del decodificador emplea GPTQ de 4 bits con tablas LUT cada 8 filas, calibrado sobre 128 locuciones sintéticas en chino fuera del conjunto de evaluación. La proyección `down_proj` se mantiene en INT8 por canal con escalado estático `/128`–`*128` para preservar la precisión en cambio de idioma (code-switching). Los embeddings se exportan como tabla FP16 cruda de 151.936 × 2.048 pensada para búsqueda `mmap` con consumo de RAM nulo. El pipeline incluye decodificación especulativa con verificación de borrador y reutilización entre borradores en la configuración INT8. No se documentan en la información disponible detalles sobre el dataset de entrenamiento original, número de tokens ni si hubo RLHF o DPO.

## Capacidades

- Reconocimiento automático de voz (speech-to-text) en chino e inglés, con soporte de cambio de idioma dentro de una misma locución.
- Procesamiento de audio en ventanas de 8 segundos con codificador Core ML en FP16.
- Decodificación de texto con KV gestionada por el host y capacidad fija de 512 tokens.
- Decodificación especulativa con verificación de borrador y reutilización entre borradores (configuración INT8).
- Ejecución en segundo plano con pantalla bloqueada en iOS (21/21 transcripciones exactas en la prueba con audio silencioso).
- Ejecución íntegra en Apple Neural Engine con el riel de GPU prácticamente a 0 W.
- No se documentan en la información disponible capacidades de visión, audio generativo, tool calling ni razonamiento multi-paso.

## Casos de uso

- Dictado en streaming en macOS: el decodificador Core AI en ANE con borrador y reutilización logra un p50 de 79 ms frente a 146 ms en MLX GPU en AISHELL, lo que permite transcripción casi en tiempo real mientras el usuario habla.
- Transcripción en segundo plano en iOS: al no ser terminado por el sistema con la pantalla bloqueada (a diferencia de la ruta GPU, que iOS mata a los ~15 s), es adecuado para grabaciones largas o notas de voz que se procesan con el dispositivo bloqueado.
- Aplicaciones de accesibilidad en iPhone: el TTFT de 75 ms y el consumo de 0,05 núcleos de CPU permiten integrar dictado continuo sin agotar la batería (≈3,0 J por grabación frente a ≈5,1 J en GPU).
- Procesamiento local con privacidad: al ejecutarse completamente en el dispositivo sin salida a red, encaja en escenarios de transcripción de reuniones o notas clínicas donde el audio no puede salir del terminal.
- Transcripción de locuciones cortas en Mac mini: con 512 tokens de KV y ventana de 8 s, cubre audios de hasta ~25–30 s con contexto moderado, útil para comandos de voz, búsqueda por voz y dictado de correos.
- Evaluación e investigación de ASR en Apple Silicon: el release incluye benchmarks completos (300 ítems de voz real en M6, 21 clips en iPhone 17 Pro Max) y código de referencia, lo que lo convierte en base para experimentos de cuantización y despliegue en ANE.
- Integración en apps Swift multiplataforma: el layout de directorios encaja directamente en `Models/asr/` del runtime de referencia `roundtable-demo`, facilitando prototipos en macOS e iOS con el mismo código.

## Benchmarks y rendimiento

Mac mini (M6, 32 GB, macOS 27.0.1), 300 ítems de voz real:

| Config | Memoria residente | Precisión 300 ítems | AISHELL / CV / ASCEND | p50 / p90 final |
|---|---:|---:|---|---:|
| GPU MLX 8-bit (+ draft) | 3,0–3,5 GB | 95,57% | 98,86 / 92,64 / 92,20% | 146 / 193 ms (AISHELL silencioso) |
| ANE Core AI INT8 (+ draft + reuse) | ≈2,7 GB | 95,46% | 98,77 / 92,45 / 92,20% | 79 / 107 ms (AISHELL silencioso) |
| ANE Core AI 4-bit + `down_proj` INT8 (este release) | ≈2,1 GB | 95,35% | 98,82 / 92,38 / 91,56% | 70 / 131 ms (300 ítems) |

En M6 silencioso, la ruta ANE INT8 es ~1,8× más rápida que MLX GPU con borrador en dictado en streaming AISHELL (79 vs 146 ms p50) y reduce la energía por dictado un 63% en locuciones de 5 s (10,8 vs 29,2 J) y un 56% en locuciones de 24 s (93 vs 210 J), con el riel de GPU cerca de 0 W.

iPhone 17 Pro Max (A19 Pro, 12 GB, iOS 27.2.1), 21 clips de voz real sin borrador:

| Métrica (mediana, anchos de bits emparejados) | ANE (Core AI, este release) | GPU (MLX Swift) | GPU (Core AI / MPSGraph) |
|---|---:|---:|---:|
| Codificador (ventana 8 s) / Prefill | 20 ms / 54 ms | 30 ms / 134 ms | 57 ms / 435 ms |
| Time to first token (TTFT) | 75 ms | ≈165 ms | 490 ms |
| Velocidad de decodificación | 32 tok/s | 36 tok/s | 3,7 tok/s |
| Total por grabación (sin borrador) | 378 ms | ≈530 ms | 3,2 s |
| Throttling bajo carga sostenida | 33 → 36 ms (+9–10%, 3 min, normal) | 27 → 35 ms (+28%, 1,5 min) | térmico severo en 1,5 min |
| Memoria de app / CPU | 1,8 GB / 0,05 núcleos | 1,6 GB / 0,40 núcleos | 2,8 GB / 0,45 núcleos |
| Energía neta por grabación | ≈3,0 J (6,7 W en el teléfono) | ≈5,1 J (9,0 W) | ≈26 J (5,8 W) |
| Recarga en caliente del decodificador | 0,36 s (26 s primera compilación) | 0,96 s | 15 s |
| Pantalla bloqueada / segundo plano (audio silencioso) | Sigue funcionando (21/21 exactas) | Terminado por iOS (~15 s) | Terminado (inferido) |

## Requisitos de hardware

- Memoria residente: ≈2,1 GB con el decodificador 4 bits + `down_proj` INT8; ≈2,7 GB con el decodificador INT8; 1,8 GB de memoria de app en iPhone 17 Pro Max.
- Hardware requerido: Apple Silicon con macOS 27 o dispositivo con iOS 27 y chip A17 Pro o superior; el framework Core AI de Apple es obligatorio.
- No cabe en GPU consumer x86 ni en CUDA; no hay rutas de despliegue para NVIDIA, AMD o CPU genérica en esta release.
- Opciones de despliegue: runtime Swift de referencia `luokelabs/roundtable-demo` (layout `Models/asr/`), descarga con `hf download luokelabs/Qwen3-ASR-1.7B-CoreAI-ANE --local-dir Models/asr`. No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Tiempos de carga: primera compilación en dispositivo de ~26–46 s; cargas posteriores de ~0,36 s desde caché.
- Latencia y throughput: p50 de 70 ms y p90 de 131 ms en 300 ítems (M6); TTFT de 75 ms y 32 tok/s en iPhone 17 Pro Max; 378 ms totales por grabación sin borrador.
- Almacenamiento: repositorio de 2,3 GB; se recomienda al menos 15 GB libres para evitar `nilError` en la carga.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Precisión / rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-ASR-1.7B-CoreAI-ANE (este) | 1,7 B | 512 tokens KV | 95,35% en 300 ítems; p50 70 ms en M6; TTFT 75 ms en iPhone 17 Pro Max | Apache 2.0 | Hugging Face, release de investigación |
| Qwen3-ASR-1.7B (base) | 1,7 B | No disponible en la información proporcionada | No disponible en la información proporcionada | Apache 2.0 | Hugging Face |
| Configuración GPU MLX 8-bit (+ draft) del mismo pipeline | 1,7 B | 512 tokens KV | 95,57% en 300 ítems; p50 146 ms en M6; TTFT ≈165 ms en iPhone | Apache 2.0 | Incluida en el write-up de Luoke Labs |
| Configuración GPU Core AI / MPSGraph | 1,7 B | 512 tokens KV | 3,7 tok/s, TTFT 490 ms, 3,2 s por grabación en iPhone | Apache 2.0 | Incluida en el write-up de Luoke Labs |

No se dispone en la información proporcionada de comparativas con otros modelos ASR de terceros (por ejemplo, Whisper o Parakeet); los únicos puntos de comparación documentados son las variantes del mismo pipeline en GPU.

## Limitaciones y advertencias

- Release de investigación: no está integrado en productos comerciales y no hay garantía de soporte ni de actualizaciones.
- Capacidad de KV fija de 512 tokens: cubre locuciones de ~25–30 s con contexto moderado; audios más largos requieren segmentación.
- Solo chino e inglés; no se documenta soporte de otros idiomas.
- Calibración del decodificador 4 bits realizada sobre 128 locuciones sintéticas en chino fuera del conjunto de evaluación; el rendimiento en dominios acústicos muy distintos no está verificado.
- Dependencia estricta de macOS 27 o iOS 27 con el framework Core AI y de chips A17 Pro o superiores; no hay ruta para hardware anterior ni para otras plataformas.
- Primera compilación lenta (~26–46 s en dispositivo); si una reinstalación o menos de 15 GB libres provoca `nilError` en la carga, hay que borrar el directorio `coreai-cache` de la app y recargar.
- Riesgo de alucinación y errores de transcripción inherente a un modelo ASR de 1,7 B; la precisión reportada es del 95,35% en 300 ítems, lo que implica aproximadamente un 4,65% de error en ese conjunto.
- La licencia Apache 2.0 exige conservar `LICENSE` y `NOTICE` y marcar los cambios propios al redistribuir pesos o derivados (sección 4).
- No se documentan sesgos específicos del modelo base en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/luokelabs/Qwen3-ASR-1.7B-CoreAI-ANE
- Modelo base: https://huggingface.co/Qwen/Qwen3-ASR-1.7B
- Write-up y benchmarks completos (LN-0008): https://github.com/luokelabs/luoke-research
- Runtime Swift de referencia para macOS e iOS: https://github.com/luokelabs/roundtable-demo
- Repositorio Qwen3-ASR (licencia): https://github.com/QwenLM/Qwen3-ASR/blob/main/LICENSE
