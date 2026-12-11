# FluidInference/cohere-transcribe-2.0-coreml

## Resumen

Cohere Transcribe 2.0 Core ML es la conversión a Core ML del modelo de reconocimiento automático del habla Cohere Transcribe 2.0, desarrollado originalmente por Cohere Labs y publicado bajo licencia Apache-2.0 el 7 de diciembre de 2026. Esta versión la mantiene FluidInference para integrarla en FluidAudio, su stack de audio para el ecosistema Apple, de modo que el modelo se ejecuta de forma nativa sobre los frameworks Core ML, Metal y Neural Engine en iOS 17 y macOS 14 o superiores.

El modelo resuelve transcripción de voz a texto multilingüe en 14 idiomas (árabe, alemán, griego, inglés, español, francés, italiano, japonés, coreano, neerlandés, polaco, portugués, vietnamita y chino), con detección automática de idioma y elección entre transcripción literal o limpia. La arquitectura combina un encoder FastConformer de 48 capas con un decoder autorregresivo de 8 capas con atención de grupo (GQA) y una caché KV estática de 256 posiciones; procesa ventanas de audio de 35 segundos.

La relevancia de esta ficha está en que es la variante de tamaño completo (su hermano Nano tiene 450M de parámetros) empaquetada para inferencia local en dispositivos Apple sin dependencias de Python ni de servidores. El repositorio ocupa 4,3 GB y los pesos están en FP16 exclusivamente: el autor explica en la model card que no ofrece INT8 por motivos de precisión. Incluye además cabezas de alineación para marcas de tiempo a nivel de palabra, lo que habilita subtitulado y sincronización fina.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder FastConformer (48 capas) + decoder autorregresivo GQA (8 capas) con caché KV estática de 256 posiciones |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | ventanas de audio de 35 s; 438 frames de encoder; caché KV de 256 posiciones en el decoder |
| Tipos de cuantizacion | FP16 exclusivamente (encoder, decoder); FP32 en las cabezas de alineación; sin INT8 |
| Idiomas soportados | ar, de, el, en, es, fr, it, ja, ko, nl, pl, pt, vi, zh (14 idiomas) |
| Licencia | Apache-2.0 |
| Formato de pesos | Core ML (`.mlmodelc` y `.mlpackage`); tokenizador en `vocab.json` (SentencePiece, 16.384 entradas) y `alignment_tokenizer.json` (BPE) |

## Arquitectura y entrenamiento

El modelo sigue un esquema encoder-decoder para ASR. El encoder es un FastConformer de 48 capas que recibe log-mel de 128 bins (ventana de 25 ms, salto de 10 ms, preénfasis 0.97, normalización por media y varianza sobre los frames válidos) en una entrada de forma `[1, 128, 3500]` con relleno de ceros hasta 35 segundos. La salida `hidden_states` tiene forma `[1, 438, 1024]`, proyectada al ancho del decoder, con el número de frames válidos calculado aplicando tres veces `floor((n-1)/2)+1` a la longitud de mel. El decoder es autorregresivo, de 8 capas con GQA, y consume un token y una posición por paso junto con los estados del encoder y máscaras aditivas de atención.

La conversión a Core ML mantiene los pesos de Cohere sin cambios salvo en precisión. Una innovación destacable del paquete es el subsistema de marcas de tiempo: expone los estados de los bloques 8 y 24 del encoder a una cabeza de alineación FP32 que produce logits CTC (14.965 clases, resolución de 80 ms) y logits de frontera de palabra (resolución de 10 ms). El host aplica después `forced_align` de torchaudio y una programación dinámica de fronteras (ventana de 48 frames, penalización 0.05, mínimo 6 frames) para obtener tiempos por palabra. La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

Existe una nota relevante de compatibilidad: los ficheros `cohere_encoder`, `cohere_encoder_v2` y `cohere_decoder_cache_external_v3` elevan al cuadrado la entrada de RMSNorm con la operación `pow` de Core ML en FP16, que en algunas Neural Engines (reportado en un M2 Pro con macOS 15.6) devuelve 1.0 para entradas pequeñas y produce decodificación basura en la ANE. Las variantes `v3` del encoder y `v4` del decoder sustituyen `pow` por `mul` y usan recuentos de frames enteros; FluidAudio las carga por defecto.

## Capacidades

- Transcripción de voz a texto en 14 idiomas con detección automática de idioma.
- Dos modos de salida: transcripción literal (verbatim) o transcripción limpia (clean).
- Marcas de tiempo a nivel de palabra mediante cabeza CTC y cabeza de fronteras de palabra.
- Procesamiento de audio en ventanas de 35 segundos con relleno y máscara de frames válidos.
- Ejecución local en dispositivos Apple sobre CPU, GPU y Neural Engine vía Core ML.
- Integración con FluidAudio mediante `CoherePipeline` con `model: .transcribe2`.
- Compatibilidad de nombres de fichero con los checkpoints `cohere-transcribe-03-2026-coreml` y `cohere-transcribe-2.0-nano-coreml`, de modo que un mismo host carga los tres.
- No se documentan capacidades de tool calling, agentes, visión ni audio más allá de la transcripción.

## Casos de uso

- Subtitulado automático en apps de vídeo para iOS y macOS: la cabeza de alineación produce tiempos por palabra con resolución de 10 ms en las fronteras y 80 ms en los logits CTC, suficiente para generar subtítulos sincronizados sin servicio externo.
- Transcripción de reuniones en local: ventanas de 35 segundos y detección de idioma permiten procesar conversaciones multilingües sin enviar audio a la nube, algo crítico en entornos corporativos con requisitos de privacidad.
- Dictado por voz en aplicaciones de productividad: el decoder autorregresivo con caché KV de 256 posiciones mantiene coherencia en transcripciones largas y el modo limpio elimina muletillas para texto de salida directo.
- Indexación y búsqueda de archivos de audio: las marcas de tiempo por palabra permiten construir índices alineados que enlazan cada término con su posición exacta en el audio.
- Atención al cliente y análisis de llamadas: la transcripción literal preserva el habla real para auditoría y análisis de calidad, mientras que el modo limpio sirve para resúmenes posteriores.
- Accesibilidad: subtitulado en tiempo real de contenido hablado en dispositivos Apple sin conexión, útil en aulas, eventos y contenido pregrabado.
- Procesamiento por lotes en macOS: el paquete Core ML puede ejecutarse en servidores macOS con GPU o ANE para transcribir archivos en pipelines de datos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM o memoria unificada estimada: el encoder FP16 ocupa 3,7 GB y el decoder 289 MB; la cabeza de alineación añade 81 MB. En total, el conjunto ronda los 4,1 GB de pesos, más el estado de activación y la caché KV.
- GPU y chips recomendados: Apple Silicon (M1 y posteriores) con ejecución en GPU o Neural Engine; el autor reporta un problema específico en la ANE de un M2 Pro con macOS 15.6 que las variantes v3 y v4 corrigen.
- Compatibilidad con GPU de consumo: el modelo está empaquetado para Core ML y no para CUDA; no se documenta despliegue en RTX 4090, A100 o H100.
- Cabe en dispositivos Apple consumer: sí, en equipos con al menos unos 4-5 GB de memoria disponible para los pesos, aunque el rendimiento depende del chip y del backend elegido.
- Opciones de despliegue: FluidAudio con `CoherePipeline` (`model: .transcribe2`), o carga directa de los `.mlmodelc` respetando el contrato de entradas y salidas. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a Core ML.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto o ventana | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Cohere Transcribe 2.0 Core ML (esta ficha) | no disponible | 35 s por ventana | 14 | Apache-2.0 | Core ML (FP16) |
| Cohere Transcribe 2.0 Nano Core ML | 450M | 35 s por ventana | no disponible en la información | Apache-2.0 | Core ML |
| Cohere Transcribe 03-2026 Core ML | no disponible | no disponible | no disponible | no disponible | Core ML |

No se dispone de datos de benchmarks ni de otros modelos comparables de la misma categoría en la información proporcionada, por lo que no es posible comparar rendimiento.

## Limitaciones y advertencias

- El paquete solo ofrece FP16; el autor descarta INT8 por motivos de precisión, lo que limita la reducción de memoria.
- En algunas Neural Engines, los ficheros con `pow` en RMSNorm producen salida incorrecta; es obligatorio usar las variantes v3 y v4 o forzar GPU o CPU.
- El modelo procesa ventanas de 35 segundos: audios más largos requieren segmentación por parte del host y pueden perder contexto entre segmentos.
- No se documentan sesgos conocidos, tasas de alucinación ni evaluación de robustez por idioma; la model card no incluye métricas de calidad.
- La licencia Apache-2.0 permite uso comercial, pero se heredan las condiciones del modelo base CohereLabs/cohere-transcribe-2.0.
- La dependencia de Core ML restringe el despliegue a plataformas Apple; no hay pesos GGUF ni safetensors en este repositorio.
- El contrato de entrada y salida es rígido (formas fijas de 3500 frames de mel y 438 frames de encoder), lo que exige relleno y enmascarado correctos para evitar transcripciones erróneas.
- El repositorio tiene pocas descargas y un solo like en el momento de la consulta, señal de adopción temprana y validación comunitaria limitada.

## Enlaces

- Hugging Face: https://huggingface.co/FluidInference/cohere-transcribe-2.0-coreml
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0
- Variante Nano: https://huggingface.co/FluidInference/cohere-transcribe-2.0-nano-coreml
- Checkpoint previo: https://huggingface.co/FluidInference/cohere-transcribe-03-2026-coreml
- Repositorio FluidAudio: https://github.com/FluidInference/FluidAudio
