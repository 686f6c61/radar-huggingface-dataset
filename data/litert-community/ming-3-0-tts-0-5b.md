# litert-community/Ming-3.0-tts-0.5B

## Resumen

Ming-3.0-tts-0.5B en LiteRT es una conversión optimizada para dispositivos móviles del modelo de síntesis de voz inclusionAI/Ming-3.0-tts-0.5B, publicada por la comunidad litert-community. El paquete incluye grafos TFLite generados con litert-torch que se ejecutan mediante la API CompiledModel de LiteRT en Android, con reparto de cargas entre GPU y NPU. El modelo base es un sistema de texto a voz de 0,5B parámetros basado en Qwen2.5-0.5B (24 capas) que genera audio a 44,1 kHz de forma completamente local, sin conexión de red.

La relevancia de este paquete es su enfoque en inferencia totalmente on-device: en un Galaxy S26 con LiteRT 2.2.0 alcanza un factor de tiempo real de 0,93× (8,9 s de audio generados en 9,6 s) con la primera muestra de audio a los 1,87 s, y en modo "todo NPU" logra 1,35× con la primera muestra a los 1,10 s a menor precisión. En un Pixel 8a (sin NPU Qualcomm) el rendimiento baja a 0,31× y la primera muestra llega a los 5,2 s.

Es relevante ahora porque demuestra que un TTS neurálgico de calidad de 0,5B parámetros puede ejecutarse en teléfonos modernos con latencias interactivas, habilitando aplicaciones de accesibilidad, asistentes offline y lectura de texto sin depender de servicios en la nube. El repositorio ocupa 3,6 GB e incluye los grafos float16, el contrato de entrada/salida y una demo con audio.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer causal para LM (Qwen2.5-0.5B, 24 capas) + flow head + aggregator + decoder causal de 24 capas (arquitectura completa del modelo base) |
| Parámetros totales | 0,5B (aproximado, según nombre del modelo base) |
| Parámetros activos | no disponible |
| Longitud de contexto | 64 posiciones de prompt (prefill de 64 filas) y caché KV por capa; caché de 64 posiciones por capa en el decoder |
| Tipos de cuantización | Pesos en float16; entradas y salidas en float32; modo "todo NPU" a menor precisión (no especificada) |
| Idiomas soportados | en, zh, ja, ko, de, fr, es |
| Licencia | MIT |
| Formato de pesos | TFLite (grafos `lm2_wfp16.tflite`, `flow_r4b_s10_wfp16.tflite`, `agg_r4b_wfp16.tflite`, `dec_c16_wfp16.tflite`, y variantes `lm2_epsdiv_*` para NPU) |

## Arquitectura y entrenamiento

El modelo base Ming-3.0-tts-0.5B genera voz como una secuencia de latentes de 64 números, cada uno equivalente a 80 ms de audio. El proceso se divide en varios componentes encadenados: el language model (Qwen2.5-0.5B, 24 capas) procesa una fila de entrada y devuelve un estado oculto; el flow head transforma ese estado, el latente anterior y ruido gaussiano en el siguiente latente mediante 10 pasos de solver con classifier-free guidance; el aggregator convierte el latente en la siguiente fila de entrada; y un stop head sobre el estado oculto determina el fin de la frase. El decoder, un transformer causal de 24 capas, convierte 16 latentes por llamada en un espectro ISTFT que el host transforma en audio a 44,1 kHz.

La conversión a LiteRT mantiene el tokenizador, el prompt, la búsqueda de embeddings, las tablas RoPE, las máscaras de atención, las dos cachés KV, la decisión de parada, el ruido y el ISTFT en el host. Los grafos TFLite se almacenan con pesos en float16 y E/S en float32. El paquete ofrece dos colocaciones de ejecución: la predeterminada (LM y aggregator en GPU FP32, flow en NPU, decoder en GPU) y la "faster placement" (todos los grafos en la NPU, a menor precisión). El archivo `contract.json` documenta todas las entradas y salidas y la secuencia de pasos del host.

No se dispone de información sobre los datos de entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF o DPO) en la información proporcionada.

## Capacidades

- Síntesis de voz (text-to-speech) a 44,1 kHz directamente en dispositivo, sin conexión de red.
- Generación de audio en streaming: cada latente representa 80 ms de audio y se genera de forma incremental.
- Soporte multilingüe: inglés, chino, japonés, coreano, alemán, francés y español.
- Inferencia on-device en Android mediante la API CompiledModel de LiteRT.
- Ejecución híbrida GPU/NPU con dos configuraciones de colocación (predeterminada y "todo NPU").
- Aceleración por NPU Qualcomm para el flow head y, en modo "todo NPU", para todos los grafos.
- Caché del grafo compilado para NPU (213 MB, carga en 0,35 s en lanzamientos posteriores).
- No se mencionan capacidades de tool calling, agentes, visión ni razonamiento multi-paso en la información disponible.

## Casos de uso

- Lectura de texto en voz alta en aplicaciones de accesibilidad: el modelo puede convertir texto en audio a 44,1 kHz íntegramente en el teléfono, sin red, lo que permite su uso por personas con discapacidad visual en cualquier lugar.
- Asistentes de voz offline: al ejecutarse on-device con latencias de primera muestra de 1,1-1,9 s en un Galaxy S26, puede integrarse en asistentes que deban funcionar en modo avión o sin conectividad.
- Aplicaciones de navegación y conducción: la generación local evita la dependencia de la cobertura de red y permite anuncios de indicaciones con tiempos de respuesta interactivos.
- Lectura de notificaciones y correos: el modelo puede sintetizar mensajes entrantes en el propio dispositivo, protegiendo la privacidad al no enviar contenido a servidores externos.
- Aprendizaje de idiomas: con soporte para siete idiomas (en, zh, ja, ko, de, fr, es), puede generar pronunciación de texto en la lengua de estudio sin conexión.
- Audiolibros y contenido educativo en dispositivos de gama alta: el modo "todo NPU" alcanza 1,35× tiempo real, adecuado para leer historias o artículos largos en un Galaxy S26.
- Aplicaciones industriales o de campo sin cobertura: dispositivos Android con NPU Qualcomm pueden sintetizar instrucciones o alertas localmente, sin latencia de red ni coste de servidor.

## Benchmarks y rendimiento

Los datos de rendimiento disponibles son mediciones de velocidad en dispositivos, no benchmarks de calidad de síntesis:

| Dispositivo | Colocación de grafos | Factor de tiempo real | Primera muestra de audio | Un frame de 80 ms | Llamada al decoder (16 latentes) | Undérruns de reproducción |
|---|---|---|---|---|---|---|
| Galaxy S26 (Snapdragon SM8850, 12 GB) | LM y aggregator GPU FP32 · flow NPU · decoder GPU | 0,93 (0,928 / 0,931 / 0,917) | 1,87 s | 78 ms (LM 31 + flow 37 + aggregator 10) | 111 ms | 6/6/6 |
| Pixel 8a (Tensor G3, Mali-G715, 8 GB) | Sin NPU Qualcomm: flow en GPU | 0,31 (0,312 / 0,307 / 0,308) | 5,2 s | 244 ms (94 + 127 + 23) | 264 ms | 7/7/7 |
| Galaxy S26 (modo "todo NPU") | Todos los grafos en NPU | 1,35 | 1,10 s | no disponible | no disponible | no disponible |

Notas de las mediciones: frase en inglés de 8,9 s de audio en el S26 (8,8 s en el Pixel 8a), un calentamiento y tres ejecuciones, mediana. En el S26 las ejecuciones se hicieron a estado térmico 1 con la GPU limitada a 902 MHz. El prefill del prompt consumió 386-396 ms del tiempo de primera muestra. La compilación inicial del grafo flow para NPU tarda 49-63 s (pico de 1,6 GiB de memoria); la forma compilada se cachea (213 MB) y carga en 0,35 s. Los grafos GPU cargaron en 5,3 s (LM), 1,5 s (aggregator) y 4,4 s (decoder); el pico de memoria de la app (VmHWM) fue de 4,6 GB.

Verificación de salidas: todos los nodos de los grafos GPU se ejecutaron en GPU (LM prefill 2060/2060, LM step 1841/1841, aggregator 319/319, decoder 2054/2054) y el flow en NPU como una sola partición (2834 de 2834 operaciones).

No se han publicado resultados de benchmarks de calidad de síntesis (MOS, WER, etc.) en la información disponible.

## Requisitos de hardware

- VRAM/memoria estimada: pico de memoria de la app de 4,6 GB (VmHWM) en Galaxy S26; compilación del grafo flow para NPU con pico de 1,6 GiB; paquete del repositorio de 3,6 GB.
- Dispositivos de referencia: Galaxy S26 (Snapdragon SM8850, 12 GB RAM) con NPU Qualcomm; Pixel 8a (Tensor G3, Mali-G715, 8 GB RAM) sin NPU Qualcomm compatible.
- No cabe en GPUs de escritorio estándar como opción primaria: el paquete está diseñado para Android con LiteRT; no se mencionan A100, H100 ni RTX 4090.
- Opciones de despliegue: LiteRT 2.2.0 en Android mediante la API CompiledModel; grafos TFLite; el modelo base se puede ejecutar con PyTorch de referencia (verificado en CPU de Mac).
- Latencia y throughput: según la tabla de benchmarks en dispositivos; el S26 genera ligeramente más despacio de lo que reproduce (undérruns de 6 por frase), por lo que el streaming espera audio varias veces por frase; el modo "todo NPU" supera el tiempo real (1,35×).

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la información proporcionada. El paquete es una conversión LiteRT del modelo base inclusionAI/Ming-3.0-tts-0.5B; no se incluyen comparativas con otros sistemas TTS on-device.

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ming-3.0-tts-0.5B (LiteRT) | 0,5B | 64 posiciones de prompt | 0,93× en Galaxy S26 (predeterminado), 1,35× en modo "todo NPU" | MIT | Hugging Face (litert-community) |
| inclusionAI/Ming-3.0-tts-0.5B (base) | 0,5B | no disponible | no disponible | no disponible | Hugging Face (inclusionAI) |
| Otros modelos comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no se han documentado en la información disponible; al ser un modelo TTS, puede heredar sesgos de los datos de entrenamiento del modelo base (no especificados).
- Riesgo de alucinación: no se han documentado tasas de error de síntesis; la verificación de salidas se limitó a comparar los grafos TFLite contra la exportación float32 en CPU de Mac y frases completas contra el código PyTorch original.
- Limitaciones de contexto: el prompt de prefill está limitado a 64 filas y la caché KV a 64 posiciones por capa; el decoder procesa 16 latentes por llamada con caché de 64 posiciones por capa.
- Rendimiento en dispositivos sin NPU Qualcomm: el Pixel 8a solo alcanza 0,31× tiempo real con la primera muestra a 5,2 s, lo que puede ser insuficiente para aplicaciones interactivas.
- La compilación inicial del grafo flow para NPU tarda 49-63 s y consume hasta 1,6 GiB de memoria; la forma compilada se cachea (213 MB) para lanzamientos posteriores.
- El paquete requiere LiteRT 2.2.0 y Android con soporte de la API CompiledModel; no es portable directamente a otros entornos sin reconversión.
- Los pesos están en float16 con E/S en float32; el modo "todo NPU" usa menor precisión, con posible impacto en calidad de audio (no cuantificado en la información disponible).
- Licencia MIT: permisiva para uso comercial, pero conviene verificar las condiciones de la licencia del modelo base inclusionAI/Ming-3.0-tts-0.5B (no disponible en la información proporcionada).
- En el S26 el modelo genera ligeramente más despacio de lo que reproduce (undérruns de 6 por frase), por lo que el streaming debe gestionar esperas.

## Enlaces

- Repositorio en Hugging Face (modelo LiteRT): https://huggingface.co/litert-community/Ming-3.0-tts-0.5B
- Modelo base en Hugging Face: https://huggingface.co/inclusionAI/Ming-3.0-tts-0.5B
- Demo de vídeo: https://huggingface.co/litert-community/Ming-3.0-tts-0.5B/resolve/main/assets/demo.mp4
- Contrato de entrada/salida: https://huggingface.co/litert-community/Ming-3.0-tts-0.5B/resolve/main/contract.json
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información proporcionada.
