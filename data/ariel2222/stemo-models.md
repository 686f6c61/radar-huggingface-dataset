# Ariel2222/stemo-models

## Resumen

`Ariel2222/stemo-models` es un repositorio de Hugging Face que no contiene un modelo de lenguaje, sino un paquete de cuatro redes neuronales exportadas a ONNX/ORT para el procesamiento de audio musical dentro de una aplicación (aparentemente móvil, escrita en Dart/Flutter). Las cuatro redes son: HTDemucs (separación de fuentes musicales, Meta AI, ICASSP 2023), Beat This! (detección de pulsos y tiempos fuertes, CPJKU, ISMIR 2024) y Whisper small (transcripción de voz, OpenAI, 2022), más una variante de seis fuentes de HTDemucs.

El repositorio es fundamentalmente un artefacto de distribución: los pesos originales han sido convertidos, cuantizados y reempaquetados para su uso con el runtime ONNX/ORT en dispositivos de gama media-alta. El tamaño total del repo es de 0,3 GB, coherente con la suma de las variantes descritas (91,5 MB + 81,6 MB + 43 MB + 62,4 MB + 190 MB).

No se trata de un modelo generativo de propósito general ni de un LLM: no hay pipeline declarado, ni idiomas, ni licencia explícita a nivel de repositorio. Cada componente conserva su licencia de origen (MIT en los tres casos), pero la ficha del repositorio no la declara formalmente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida: HTDemucs (transformer + U-Net con rama espectral y temporal), Beat This! (CNN sobre log-mel), Whisper small (transformer encoder-decoder) |
| Parametros totales | HTDemucs: no disponible; Beat This!: 20,3 M; Whisper small: ~244 M (no declarado en la ficha) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (audio: HTDemucs procesa segmentos de 7,8 s a 44,1 kHz; Beat This! fragmentos de 1500 cuadros; Whisper small ventana estándar de 30 s) |
| Tipos de cuantizacion | fp32, fp16 con pesos en fp16 y cálculo fp32 (`fp16w`), int8 en matmul (`int8_matmul`), q5_1 (Whisper, vía whisper.cpp) |
| Idiomas soportados | Whisper small: multilingüe (idioma detectado automáticamente); HTDemucs y Beat This!: no aplica (audio) |
| Licencia | MIT para los tres componentes según la model card; no declarada a nivel de repositorio |
| Formato de pesos | ONNX (`.onnx`), ORT (`.ort`), ggml (`.bin` para Whisper) |

## Arquitectura y entrenamiento

HTDemucs es una arquitectura híbrida que combina un transformer con una U-Net de dos ramas: una rama espectral que opera sobre la STFT (forma `[1, 4, 2048, 336]` para entrada y `[1, 4, 4, 2048, 336]` para salida) y una rama temporal que opera directamente sobre la forma de onda (`[1, 4, 2, 343980]`). La salida final se obtiene como iSTFT de la rama espectral más la contribución de la rama temporal. Fue entrenado por Meta AI con MUSDB18-HQ más 800 canciones adicionales. La conversión a ONNX solo incluye la red: la STFT e iSTFT las realiza el motor nativo de la aplicación. Para reducir la RAM pico de 2,6 GB a ~1,55 GB, la atención, las Conv2d 3×3 y las DConv se calculan por bloques, con una SNR de 90,6 dB respecto a PyTorch.

Beat This! es una red convolucional de 20,3 M de parámetros que recibe un log-mel mono a 22 050 Hz y 50 cuadros/s (forma `[1, T, 128]`) y produce logits de pulso y de tiempo fuerte por cuadro. El motor externo realiza el log-mel, el troceo en fragmentos de 1500 cuadros con borde 6 y el posproceso «minimal» (máximos locales ±70 ms con logit > 0, fusión de picos vecinos, asignación del tiempo fuerte al pulso más cercano), sin el DBN de madmom. Whisper small se usa en su conversión ggml q5_1 de whisper.cpp, con DTW sobre las cabezas de alineación para obtener tiempos por palabra, sin flash attention.

## Capacidades

- Separación de fuentes musicales en cuatro pistas (batería, bajo, otros, voz) con HTDemucs, y en seis pistas con la variante `htdemucs_6s`.
- Procesamiento de audio estéreo a 44,1 kHz con remuestreo automático desde otras frecuencias.
- Detección de pulsos y tiempos fuertes con Beat This!, con tempo variable (sin DBN) y compás deducido de los tiempos fuertes.
- Transcripción de voz cantada o hablada con Whisper small, con detección automática de idioma.
- Alineación temporal a nivel de palabra mediante DTW en Whisper small.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: no es un LLM.
- No soporta visión ni audio de entrada más allá del procesamiento específico descrito.

## Casos de uso

- Separación de pistas para karaoke o remezclas: HTDemucs aísla la voz del resto de instrumentos en segmentos de 7,8 s, lo que permite generar versiones instrumentales o a capela de canciones de las que el usuario tenga derechos.
- Extracción de la línea de bajo o de la batería para sampleo o estudio: la salida por fuente permite reutilizar una pista concreta en producción musical sin necesidad de un DAW con separación nativa.
- Análisis rítmico y sincronización: Beat This! produce pulsos y tiempos fuertes que permiten alinear visualizaciones, letras sincronizadas o bucles a tempo sobre una canción.
- Transcripción y subtitulado de canciones: Whisper small sobre la voz separada genera texto por segmentos con tiempos por palabra, útil para letras sincronizadas o accesibilidad.
- Detección de tempo y compás para DJ o herramientas de mezcla: los tiempos fuertes permiten inferir el compás y ajustar bucles o transiciones.
- Distribución en dispositivos móviles: las variantes `.ort` con XNNPACK están pensadas para ejecutarse en teléfonos de gama media-alta, con un consumo medido de 1,38 s por segmento en PC de 4 hilos y 7,8 s por canción de 3:26 en un Snapdragon 8 Elite para Beat This!.
- Verificación de integridad de modelos descargados: los hashes SHA-256 publicados permiten validar los archivos `.ort` antes de cargarlos en la aplicación.

## Benchmarks y rendimiento

| Modelo / variante | Plataforma | Medida | Resultado |
|---|---|---|---|
| HTDemucs fp16w | PC, CPU, 4 hilos | Tiempo por segmento de 7,8 s | 1,38 s (~43 s por canción de 4 min) |
| HTDemucs fp16w | Teléfonos | Rendimiento | Pendiente de medir |
| HTDemucs int8_matmul | PC, CPU | SNR frente a fp32 | 35–43 dB (diferencia apenas audible) |
| HTDemucs fp16w | PC, CPU | SNR frente a PyTorch | 90,6 dB |
| Beat This! fp16w | PC, 4 hilos | Canción «Jericó» (3:26) | 5,3 s |
| Beat This! fp16w | Xiaomi Snapdragon 8 Elite, 6 hilos | Canción «Jericó» (3:26) | 7,8 s (log-mel 0,8 s + red 6,9 s) |
| Beat This! fp16w | PyTorch | Coincidencia de pulsos | F = 1,000; Δ logit 7,5e-3 |
| Beat This! small0 fp32 | — | Pulsos en «Jericó» | Se salta 76 pulsos (huecos > 1 s); descartado |
| Whisper small q5_1 | PC, 4 hilos | «Gran Desfile de Jericó» (3:26) | 32 s |
| Whisper small q5_1 | Xiaomi SM8750, 6 hilos | «Gran Desfile de Jericó» (3:26) | 57 s (8 hilos: 64 s), RAM ~510 MB |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) porque no son modelos de lenguaje general.

## Requisitos de hardware

- VRAM/RAM estimada: HTDemucs fp16w requiere ~1,55 GB de RAM pico (frente a 2,6 GB del original); Whisper small q5_1 consume ~510 MB de RAM; Beat This! es la red más ligera (43 MB de pesos).
- GPU recomendadas: no se especifican; el diseño está orientado a CPU con ONNX Runtime y XNNPACK.
- Cabe en GPU de consumo: sí, cualquier GPU con al menos 2 GB de VRAM puede ejecutar HTDemucs; en CPU es funcional pero más lento.
- Despliegue: ONNX Runtime (`.onnx`/`.ort`), whisper.cpp para Whisper (`.bin` ggml), y el motor nativo de la aplicación para STFT/iSTFT, log-mel y posproceso.
- Latencia y throughput medidos: HTDemucs 1,38 s por segmento en PC de 4 hilos; Beat This! 5,3 s por canción de 3:26 en PC y 7,8 s en Snapdragon 8 Elite; Whisper small 32 s en PC y 57 s en Snapdragon SM8750.
- Advertencia: en gama baja el modelo puede ser muy lento o no funcionar por falta de RAM.

## Comparativa con modelos similares

| Modelo | Tarea | Parámetros | Contexto / entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HTDemucs (este repo) | Separación de fuentes | no disponible | Segmentos de 7,8 s a 44,1 kHz | MIT | ONNX/ORT |
| Demucs v4 original (Meta AI) | Separación de fuentes | no disponible | Segmentos de 7,8 s a 44,1 kHz | MIT | PyTorch |
| Beat This! (este repo) | Pulsos y tiempos fuertes | 20,3 M | Fragmentos de 1500 cuadros | MIT | ONNX/ORT |
| Whisper small (este repo) | Transcripción | ~244 M | Ventana de 30 s | MIT | ggml q5_1 |
| Whisper base (whisper.cpp) | Transcripción | ~74 M | Ventana de 30 s | MIT | ggml |

No se dispone de datos de benchmarks comparativos con otras alternativas de separación o transcripción en la información proporcionada.

## Limitaciones y advertencias

- Restos de un instrumento en otra pista, especialmente en la pista «otros», como en cualquier separador actual.
- Solo debe usarse para separar música sobre la que el usuario tenga derechos.
- En gama baja de dispositivos móviles puede ser muy lento o fallar por falta de RAM.
- Beat This! sin DBN no impone un tempo constante y puede saltarse pulsos en pasajes sin percusión clara; el compás se deduce de los tiempos fuertes, sin etiqueta explícita.
- Whisper small inventa frases en los silencios (por ejemplo, créditos de subtitulado); el motor descarta segmentos con voz por debajo de -20 dB respecto a la voz cantada y de -50 dBFS, pero el riesgo persiste.
- Whisper base es 2× más rápido pero junta versos y comete más errores; Whisper medium no se probó por tamaño.
- La licencia no está declarada a nivel de repositorio; cada componente remite a su licencia de origen (MIT), pero conviene verificar antes de un uso comercial.
- Los hashes SHA-256 de los archivos `.ort` cambian con cada build local, así que la verificación solo es válida para los artefactos publicados en la release.
- No es un modelo de lenguaje: no admite prompts, tool calling ni razonamiento multi-paso.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Ariel2222/stemo-models
- HTDemucs, paper «Hybrid Transformers for Music Source Separation» (ICASSP 2023): no disponible enlace directo en la información proporcionada
- Demucs (Meta AI): no disponible enlace directo en la información proporcionada
- Beat This! (CPJKU), repositorio `CPJKU/beat_this`, commit `b95c8ab`, checkpoint `final0`: no disponible enlace directo en la información proporcionada
- Whisper (OpenAI, Radford et al., 2022): no disponible enlace directo en la información proporcionada
- whisper.cpp: no disponible enlace directo en la información proporcionada
