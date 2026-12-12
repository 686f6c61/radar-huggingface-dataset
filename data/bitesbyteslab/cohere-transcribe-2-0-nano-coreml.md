# BitesBytesLab/cohere-transcribe-2.0-nano-CoreML

## Resumen

Cohere Transcribe 2.0 Nano CoreML es una conversión optimizada para el Neural Engine (ANE) de Apple del modelo de reconocimiento automático de voz `CohereLabs/cohere-transcribe-2.0-nano`, publicado por el usuario BitesBytesLab. El modelo base, de 456 millones de parámetros, transcribe voz en 14 idiomas con marcas de tiempo a nivel de palabra de 10 ms y está diseñado para ejecutarse íntegramente en dispositivo. Esta versión CoreML lo empaqueta como cuatro subgrafos `MLProgram` precompilados para iOS 18+ y macOS 15+, con un peso total de 465,5 MB, un 49 % menos que el checkpoint BF16 original de 912 MB.

La relevancia de esta conversión radica en su estrategia de cuantización heterogénea: paletización LUT8 con agrupación de 32 en capas lineales 2D, W8A16 por canal en convoluciones 1×1, FP16 en convoluciones espaciales 3×3 y k=9, y FP32 aislado en la cabeza de límites de palabra. El autor documenta una verificación end-to-end en un iPhone 17 Pro físico (A19 Pro) con coincidencia exacta de tokens del 100 % frente a PyTorch FP32 en pruebas en inglés, chino, japonés y alemán, además de un uso de memoria pico de 230,8 MB con residencia del 100 % en ANE para los dos bloques del codificador.

El modelo resuelve el problema de desplegar ASR de calidad en hardware Apple sin conexión a la nube, con latencia baja (87,8 ms para un codificador de 35 s en caliente, 4,29 ms por token en el decodificador) y sin necesidad de GPU dedicada. Es una opción relevante para desarrolladores de apps iOS y macOS que necesitan transcripción privada, alineación forzada de palabras y funcionamiento offline en dispositivos de gama alta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastConformer (24 capas) con decodificador autorregresivo GQA de 4 capas y cabeza CTC de alineación; convertido a CoreML `MLProgram` |
| Parametros totales | 456 M (modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrada de audio de 35 s en las pruebas; submuestreo 8×, 3501 → 438 frames) |
| Tipos de cuantizacion | LUT8 (kmeans, g=32) en lineales 2D; W8A16 per_channel en conv 1×1; FP16 en conv espaciales 3×3 y k=9; FP16 deduplicado en embed_tokens/lm_head; W8A16 en cabeza CTC; FP32 en word_boundary_head |
| Idiomas soportados | ar, de, el, en, es, fr, it, ja, ko, nl, pl, pt, vi, zh (14 idiomas) |
| Licencia | apache-2.0 |
| Formato de pesos | `.mlmodelc` precompilado (CoreML MLProgram); tokenizer en JSON/Jinja |

## Arquitectura y entrenamiento

El modelo base es un FastConformer de 24 capas con submuestreo 8× (de 3501 a 438 frames para 35 s de audio), seguido de un proyector y un decodificador autorregresivo de 4 capas con atención GQA (8 cabezas de consulta, 4 de clave/valor) y un estado `MLState` empaquetado para la caché KV. Incluye una cabeza CTC de 11,51 M de parámetros para alineación a nivel de palabra y una cabeza de límites de palabra de 1,94 M con `MaskedGroupNorm`. La conversión divide el codificador en dos bloques (capas 0–11 y 12–23) para respetar el límite de memoria de compilación ANE de iOS, y precalcula las Cross-KV del decodificador de 4 capas.

El autor no documenta en la model card el proceso de entrenamiento del modelo base (número de tokens, composición del dataset, RLHF/DPO). La información disponible se centra en las optimizaciones numéricas de la conversión: reescritura de la atención del codificador como `matmul + softmax + matmul` con máscara estática para evitar la corrupción de `scaled_dot_product_attention` en ANE (mejora de +48,25 dB, hasta 52,88 dB y cos = 0,999998); `RMSNorm` espejado bidireccional para manejar 10 órdenes de magnitud de varianza de activaciones; `SiLU` sin desbordamiento implementado como `(relu(x) - relu(-x)·exp(-|x|)) / (1 + exp(-|x|))`; y plegado en FP64 de 24 capas `BatchNorm1d` en convoluciones depthwise 4D.

## Capacidades

- Reconocimiento automático de voz en 14 idiomas (árabe, alemán, griego, inglés, español, francés, italiano, japonés, coreano, neerlandés, polaco, portugués, vietnamita y chino).
- Transcripción verbatim y modo limpio (sin muletillas ni puntuación espuria, según la model card del modelo base).
- Marcas de tiempo a nivel de palabra con resolución de 10 ms mediante alineación forzada (CTC de 80 ms más refinamiento de límites de palabra).
- Decodificación autorregresiva greedy con coincidencia exacta de tokens frente a PyTorch FP32 en las pruebas del autor.
- Ejecución íntegra en dispositivo con residencia del 100 % en ANE para el codificador y el 94,7 % para el decodificador.
- Soporte de tokenizer oficial con `alignment_tokenizer`, `processor_config.json`, `generation_config.json` y `chat_template.jinja`.
- No se documenta soporte de tool calling, agentes, visión ni audio más allá del ASR.

## Casos de uso

- Transcripción offline en apps iOS: el modelo se integra como `.mlmodelc` en una app iOS 18+ y transcribe audio sin enviar datos a la nube, con 230,8 MB de RAM pico y 87,8 ms por cada 35 s de audio en caliente en un A19 Pro.
- Subtitulado con marcas de tiempo: la cabeza `WordAligner` proporciona alineación forzada con resolución de 10 ms, adecuada para generar subtítulos sincronizados en vídeo o para karaoke y edición de audio.
- Dictado por voz en macOS: al ejecutarse en ANE y no en GPU, libera la GPU para otras tareas y permite dictado continuo con latencia de 4,29 ms por token en el decodificador.
- Reuniones y notas privadas: la ventana de audio de 35 s por pasada y el procesamiento local permiten transcribir conversaciones sensibles sin exposición de datos, cumpliendo requisitos de privacidad estrictos.
- Accesibilidad: transcripción en tiempo real para personas con discapacidad auditiva en dispositivos Apple, con soporte de 14 idiomas y funcionamiento sin conexión.
- Investigación en ASR multilingüe: el paquete incluye tokenizer, configuración de generación y plantilla de chat, lo que facilita la evaluación comparativa de precisión y latencia en dispositivos frente a implementaciones en servidor.
- Procesamiento por lotes en macOS: la división en dos bloques del codificador y la caché KV precalculada permiten encadenar segmentos de 35 s para transcribir archivos largos con memoria acotada.

## Benchmarks y rendimiento

Datos publicados por el autor en un iPhone 17 Pro físico (A19 Pro, iOS 26.2) con el paquete de 465,5 MB:

| Configuracion | Recarga en cache | Codificador 35 s (caliente) | Decodificador (T=1) | WordAligner | RAM pico | Coincidencia exacta 6 clips | Top-1 / KL |
|---|---|---|---|---|---|---|---|
| Full ANE (2 bloques, recomendada) | 137 ms | 87,8 ms (399× RT) | 4,29 ms/token (233 tok/s) | 13,6 ms | 230,8 MB | 6/6 (100 %) | 100,0 % / KL ≤ 0,00024 |
| Codificador GPU monolítico + decodificador/alineador ANE | 35 ms (primera compilación GPU 4,97 s) | 96,8 ms | 4,13 ms/token (242 tok/s) | 14,6 ms | 378,8 MB | 6/6 (100 %) | 100,0 % / KL ≤ 0,00005 |
| Todo en GPU Metal | 265 ms (primera compilación ~5,7 s) | 95,4 ms | 7,38 ms/token (136 tok/s) | 21,8 ms | 616,7 MB | 6/6 (100 %) | 100,0 % / KL ≤ 0,00005 |

El decodificador alcanza una tasa de acierto del 100 % (352/352) en `outputBackings` de copia cero sobre `logits [1, 16384]`. La primera compilación en frío en ANE tarda aproximadamente 10,9 s por bloque del codificador, 1,7 s para el decodificador y 0,16 s para el alineador. No se publican resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, WER por idioma) en la información disponible.

## Requisitos de hardware

- VRAM/RAM: 230,8 MB de memoria pico con la configuración Full ANE de dos bloques; 378,8 MB con codificador en GPU; 616,7 MB con todo en GPU Metal.
- GPU recomendadas: no aplica GPU dedicada; el modelo está diseñado para el Neural Engine de Apple. Verificado en iPhone 17 Pro (A19 Pro). Requiere iOS 18+ o macOS 15+ para `MLProgram` y `MLState`.
- Cabe en hardware de consumo Apple: sí, en dispositivos con ANE de gama alta (A19 Pro verificado); no se documenta compatibilidad con chips anteriores.
- Opciones de despliegue: CoreML (`MLProgram`, `.mlmodelc` precompilado) en apps iOS/macOS; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este formato.
- Latencia y throughput: 87,8 ms por 35 s de audio en el codificador (399× tiempo real), 233 tokens/s en el decodificador, 13,6 ms en el alineador; recarga en caché de 137 ms para todos los módulos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/audio | Idiomas | Licencia | Formato/plataforma |
|---|---|---|---|---|---|
| Cohere Transcribe 2.0 Nano CoreML (esta ficha) | 456 M | 35 s por pasada (pruebas) | 14 | apache-2.0 | CoreML ANE, iOS 18+/macOS 15+ |
| CohereLabs/cohere-transcribe-2.0-nano (base) | 456 M | no disponible | 14 | apache-2.0 | PyTorch BF16 (912 MB) |
| Whisper large-v3 | no disponible en la informacion | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks comparativos con otros modelos ASR en la información proporcionada; la comparación con Whisper large-v3 u otras alternativas no está documentada en la model card.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos del modelo base; al ser una conversión, hereda los del checkpoint original.
- Riesgo de alucinación en pasajes de audio con ruido, silencios largos o habla solapada; no se han publicado tasas de error (WER) por idioma.
- La ventana de audio verificada es de 35 s por pasada; no se documenta el comportamiento con entradas más largas ni el manejo de contextos extensos.
- Solo se ha verificado en un iPhone 17 Pro (A19 Pro); el rendimiento y la residencia ANE en otros chips Apple no están confirmados.
- El modelo está atado a iOS 18+/macOS 15+ por el uso de `MLProgram` y `MLState`; no es portable a otras plataformas sin reconversión.
- La licencia apache-2.0 permite uso comercial, pero el autor no ofrece garantías sobre la precisión en dominios específicos (médico, legal, acentos no estándar).
- El paquete incluye cuatro subgrafos con dependencias entre sí; sustituir o modificar un módulo puede romper la paridad numérica documentada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BitesBytesLab/cohere-transcribe-2.0-nano-CoreML
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
