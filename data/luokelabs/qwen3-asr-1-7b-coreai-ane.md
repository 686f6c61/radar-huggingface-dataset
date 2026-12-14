# luokelabs/Qwen3-ASR-1.7B-CoreAI-ANE

## Resumen

Qwen3-ASR-1.7B-CoreAI-ANE es una conversión experimental del modelo de reconocimiento automático de voz Qwen3-ASR-1.7B (desarrollado originalmente por el equipo Qwen de Alibaba) para ejecutarse de extremo a extremo sobre la Apple Neural Engine (ANE) en macOS 27 e iOS 27. Lo publica Luoke Labs como release de investigación, no como producto soportado, con el objetivo de demostrar que un pipeline ASR completo de 1.700 millones de parámetros puede residir en el motor neuronal de Apple con latencias y consumos energéticos competitivos frente a la GPU.

El paquete combina un codificador de audio Core ML en FP16 con ventana de 8 segundos y un decodificador de texto Core AI con KV cache gestionada por el host, cuantizado a 4 bits mediante GPTQ por bloques de 8 filas y con `down_proj` en INT8 por canal. El resultado ocupa unos 2,1 GB en memoria residente y mantiene una precisión del 95,35% sobre 300 muestras de habla real en un Mac mini M6.

Su relevancia actual radica en que demuestra ASR en dispositivo (on-device) con consumo energético muy bajo (unos 3,0 J por grabación en iPhone 17 Pro Max) y funcionamiento en segundo plano con pantalla bloqueada, algo que las alternativas basadas en GPU no consiguen por las políticas de iOS. Está pensado para investigadores y desarrolladores que quieran evaluar ASR local en el ecosistema Apple, no para producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder para ASR (codificador de audio Core ML + decodificador de texto Core AI) |
| Parámetros totales | 1.700 millones (modelo base Qwen3-ASR-1.7B) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | KV cache fija de 512 tokens (equivalente a unos 25-30 s de audio con contexto moderado) |
| Tipos de cuantización | Codificador FP16; decodificador GPTQ 4-bit por 8 filas (LUT) + `down_proj` INT8 por canal; embeddings FP16 |
| Idiomas soportados | chino (zh) e inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.mlmodelc` (Core ML compilado), `.aimodel` (Core AI), `embed.f16` (tabla de embeddings FP16 cruda), JSON de tokenizer y configuración |

## Arquitectura y entrenamiento

El modelo es una conversión de inferencia, no un reentrenamiento: parte de los pesos de Qwen3-ASR-1.7B y los recompila para el stack de Apple. El codificador de audio es un Core ML de 24 capas en FP16 con ventana fija de 8 segundos (104 tokens, enmascarado); para eliminar el error numérico de la GELU en la ANE, esta se reescribe como una aproximación sigmoidea. El decodificador Core AI se divide en cuatro chunks de 7 capas cada uno (`chunk0`-`chunk3`), más una cabeza LM en cuatro partes (`head.aimodel`), con KV cache propiedad del host y capacidad fija de 512 tokens. Los pesos del decodificador usan GPTQ 4-bit con LUT por bloques de 8 filas, calibrado sobre 128 enunciados sintéticos en chino fuera del conjunto de evaluación; `down_proj` se mantiene en INT8 por canal con escalado estático `/128`-`*128` para preservar las activaciones de gran magnitud típicas de Qwen3 y la precisión en code-switching.

La decodificación incorpora decodificación especulativa con verificación de draft y reutilización entre drafts (cross-draft reuse), lo que en Mac mini M6 reduce la latencia final p50 de 146 ms (MLX GPU 8-bit + draft) a 79 ms (ANE INT8 + draft) y a 70 ms en la variante 4-bit de esta release. La tabla de embeddings se entrega como fichero FP16 crudo (`151936 × 2048`) pensado para `mmap` sin consumo de RAM. No se documentan en la información disponible detalles sobre el dataset de entrenamiento original ni sobre fases de RLHF o DPO del modelo base.

## Capacidades

- Reconocimiento automático de voz (speech-to-text) en chino e inglés, incluyendo code-switching entre ambos.
- Procesamiento de audio en ventanas de 8 segundos con enmascarado y agregación por utterance.
- Decodificación autorregresiva con decodificación especulativa (draft + verificación + reutilización de drafts).
- Ejecución en segundo plano en iOS con pantalla bloqueada y audio silencioso (21/21 clips exactos en la prueba del autor).
- Inferencia en dispositivo sin conexión de red, con KV cache gestionada por el host.
- No se documentan en la información disponible capacidades de tool calling, function calling, agentes, visión ni audio más allá del ASR.

## Casos de uso

- Dictado en streaming en macOS: el modelo mantiene latencias finales p50 de 70-79 ms en Mac mini M6, adecuadas para inserción de texto en tiempo real mientras el usuario habla, con reutilización de drafts para no repetir cómputo.
- Transcripción en segundo plano en iOS: al seguir ejecutándose con pantalla bloqueada (a diferencia de la GPU, terminada por iOS a los ~15 s), permite grabar y transcribir reuniones o notas de voz sin mantener la app en primer plano.
- Subtitulado local de reuniones y clases: con ventanas de 8 s y KV de 512 tokens cubre utterances de 25-30 s, suficiente para frases completas en entornos de dictado y transcripción de voz cercana.
- Asistentes de voz en dispositivo con requisitos de privacidad: al no requerir red, el audio no sale del dispositivo, lo que encaja en aplicaciones sanitarias, jurídicas o corporativas con datos sensibles.
- Aplicaciones de accesibilidad: dictado y transcripción de bajo consumo (unos 3,0 J por grabación en iPhone 17 Pro Max) para usuarios que dependen de entrada por voz durante sesiones prolongadas.
- Evaluación e investigación en eficiencia energética: el paquete sirve como banco de pruebas para comparar ANE frente a GPU MLX y MPSGraph en latencia, TTFT y vatios por transcripción en hardware Apple.
- Integración en apps de notas y productividad: el layout del directorio encaja directamente en `Models/asr/` del runtime de referencia `roundtable-demo`, lo que facilita prototipos Swift en macOS e iOS.

## Benchmarks y rendimiento

Resultados publicados por el autor en la model card.

Mac mini (M6, 32 GB, macOS 27.0.1), 300 ítems de habla real:

| Configuración | Memoria residente | Precisión 300 ítems | AISHELL / CV / ASCEND | p50 / p90 final |
|---|---:|---:|---|---:|
| GPU MLX 8-bit (+ draft) | 3,0-3,5 GB | 95,57% | 98,86 / 92,64 / 92,20% | 146 / 193 ms (AISHELL silencioso) |
| ANE Core AI INT8 (+ draft + reuse) | ≈2,7 GB | 95,46% | 98,77 / 92,45 / 92,20% | 79 / 107 ms (AISHELL silencioso) |
| ANE Core AI 4-bit + `down_proj` INT8 (esta release) | ≈2,1 GB | 95,35% | 98,82 / 92,38 / 91,56% | 70 / 131 ms (300 ítems) |

iPhone 17 Pro Max (A19 Pro, 12 GB, iOS 27.2.1), 21 clips, sin draft:

| Métrica (mediana) | ANE (Core AI) | GPU (MLX Swift) | GPU (Core AI / MPSGraph) |
|---|---:|---:|---:|
| Codificador 8 s / prefill | 20 ms / 54 ms | 30 ms / 134 ms | 57 ms / 435 ms |
| TTFT | 75 ms | ≈165 ms | 490 ms |
| Velocidad de decodificación | 32 tok/s | 36 tok/s | 3,7 tok/s |
| Total por grabación (sin draft) | 378 ms | ≈530 ms | 3,2 s |
| Throttling sostenido | 33 → 36 ms (+9-10%, 3 min) | 27 → 35 ms (+28%, 1,5 min) | térmico grave en 1,5 min |
| Memoria app / CPU | 1,8 GB / 0,05 cores | 1,6 GB / 0,40 cores | 2,8 GB / 0,45 cores |
| Energía neta por grabación | ≈3,0 J (6,7 W) | ≈5,1 J (9,0 W) | ≈26 J (5,8 W) |
| Recarga en caliente del decodificador | 0,36 s (26 s primera compilación) | 0,96 s | 15 s |

En Mac mini M6, el autor reporta que la ANE es ~1,8× más rápida que MLX GPU + draft en dictado AISHELL (79 vs 146 ms p50) y reduce la energía por dictado un 63% en utterances de 5 s (10,8 vs 29,2 J) y un 56% en utterances de 24 s (93 vs 210 J), con el rail de GPU cerca de 0 W.

## Requisitos de hardware

- Memoria residente: ≈2,1 GB en Mac mini M6 con la configuración 4-bit; 1,8 GB de memoria de app en iPhone 17 Pro Max.
- Hardware Apple Silicon: macOS 27 en Apple Silicon; iOS 27 en A17 Pro o superior.
- No cabe en GPU consumer NVIDIA ni en hardware x86: el paquete es específico de Core ML / Core AI / ANE.
- Despliegue: framework Core AI de Apple; runtime de referencia en Swift compartido macOS/iOS en `luokelabs/roundtable-demo`; descarga vía `hf download luokelabs/Qwen3-ASR-1.7B-CoreAI-ANE --local-dir Models/asr`.
- Compilación en dispositivo: primera carga de 26-46 s; cargas posteriores ≈0,36 s desde caché.
- Latencia y throughput: ver tablas de benchmarks (TTFT 75 ms, 32 tok/s de decodificación, 70 ms p50 final en Mac mini M6).
- Almacenamiento: repositorio de 2,3 GB; se recomienda al menos 15 GB libres para evitar invalidez de caché.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Precisión (300 ítems) | Latencia p50 | Licencia | Disponibilidad |
|---|---|---:|---:|---:|---|---|
| Qwen3-ASR-1.7B-CoreAI-ANE (4-bit) | 1,7 B | 512 tokens KV | 95,35% | 70 ms | Apache 2.0 | Hugging Face |
| Qwen3-ASR-1.7B (base, sin cuantizar) | 1,7 B | no disponible | no disponible | no disponible | Apache 2.0 | Hugging Face |
| GPU MLX 8-bit (+ draft) | 1,7 B | no disponible | 95,57% | 146 ms | Apache 2.0 | MLX |
| GPU Core AI / MPSGraph | 1,7 B | no disponible | no disponible | 3,2 s por grabación | Apache 2.0 | Core AI |

No se dispone en la información proporcionada de comparaciones con otros modelos ASR de la misma categoría (Whisper, Parakeet u otros) en este hardware.

## Limitaciones y advertencias

- Release de investigación: no está integrada en productos del autor y no hay garantía de soporte ni de actualizaciones.
- Capacidad de KV fija de 512 tokens: suficiente para utterances de 25-30 s con contexto moderado; no apta para transcripciones largas en una sola pasada.
- Calibración GPTQ realizada sobre 128 enunciados sintéticos en chino fuera del conjunto de evaluación, lo que puede sesgar el comportamiento en otros dominios o acentos.
- Solo chino e inglés; no se documenta soporte de otros idiomas.
- Riesgo de alucinación y errores en audio ruidoso o con solapamiento de hablantes no cuantificado en la información disponible.
- Dependencia estricta de macOS 27 / iOS 27 y del framework Core AI, con compilación inicial de 26-46 s.
- Posible `nilError` al cargar si una reinstalación o falta de espacio (<15 GB) invalida la caché; requiere borrar `coreai-cache` y recompilar.
- Licencia Apache 2.0 heredada del modelo base; conviene revisar los términos del modelo original Qwen3-ASR-1.7B para uso comercial.
- No hay datos publicados sobre sesgos demográficos o lingüísticos específicos de esta conversión.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/luokelabs/Qwen3-ASR-1.7B-CoreAI-ANE
- Modelo base: https://huggingface.co/Qwen/Qwen3-ASR-1.7B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen3-ASR-1.7B/blob/main/LICENSE
- Write-up y benchmarks completos (LN-0008): https://github.com/luokelabs/luoke-research
- Runtime Swift de referencia macOS/iOS: https://github.com/luokelabs/roundtable-demo
