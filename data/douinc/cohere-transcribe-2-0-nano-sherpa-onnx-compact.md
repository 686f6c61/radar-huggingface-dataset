# douinc/cohere-transcribe-2.0-nano-sherpa-onnx-compact

## Resumen

`douinc/cohere-transcribe-2.0-nano-sherpa-onnx-compact` es un paquete de reconocimiento automático del habla (ASR) multilingüe derivado de `CohereLabs/cohere-transcribe-2.0-nano`. Lo publica el usuario `douinc` como una exportación a ONNX pensada para el runtime `sherpa-onnx`, con cuantización int4 y un empaquetado "compacto" que reduce el tamaño de descarga de los cinco ficheros originales de 687.670.229 bytes a 479.945.423 bytes, un 30,2 % menos.

El paquete no implica entrenamiento ni ajuste fino: conserva los 14 idiomas, la cuantización y los valores de los tensores de la exportación de origen. La optimización se centra en deduplicar tensores idénticos dentro de `decoder.onnx.data` y en mantener las declaraciones locales de tensores en ambas ramas `If` de los grafos ONNX, de modo que el resultado es equivalente bit a bit al modelo de partida.

Es relevante porque permite ejecutar un modelo ASR multilingüe cuantizado en entornos con poco espacio de almacenamiento, incluidos dispositivos móviles Android, usando una pila ligera (`sherpa-onnx` + NumPy + SoundFile) sin GPU ni infraestructura de servidor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo ASR exportado a ONNX; encoder y decoder separados) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int4 |
| Idiomas soportados | ar, de, el, en, es, fr, it, ja, ko, nl, pl, pt, vi, zh (14 idiomas) |
| Licencia | apache-2.0 |
| Formato de pesos | ONNX (encoder.onnx, encoder.onnx.data, decoder.onnx, decoder.onnx.data, tokens.txt) |

## Arquitectura y entrenamiento

No se dispone de detalles de la arquitectura interna del modelo base `CohereLabs/cohere-transcribe-2.0-nano` en la información proporcionada. El paquete publicado es una exportación a ONNX con cuantización int4, compuesta por un encoder y un decoder, más un fichero `tokens.txt` con el vocabulario. El decoder conserva declaraciones locales de tensores dentro de ambas ramas `If` del grafo, y los tensores idénticos apuntan a los mismos bytes en `decoder.onnx.data`, lo que explica la reducción del 30,2 % en tamaño de descarga.

No se realizó entrenamiento ni ajuste fino. Según la model card, con los tensores externos resueltos, ambos grafos ONNX son iguales a sus versiones upstream. La verificación se hizo con `sherpa-onnx` 2.0.4 sobre CPU Linux: 240 transcripciones coincidieron con la exportación de origen en 120 clips muestreados del dataset HiKE, decodificados con prompts en inglés y coreano. En un Samsung SM-F946N con Android 16, las 14 combinaciones sintéticas de clip y prompt coincidieron con el original en tres ejecuciones, con un RSS máximo de proceso de 858 MiB frente a 857 MiB del original.

## Capacidades

- Reconocimiento automático del habla (ASR) offline para audio de 16 kHz mono en formato WAV.
- Soporte multilingüe en 14 idiomas: árabe, alemán, griego, inglés, español, francés, italiano, japonés, coreano, neerlandés, polaco, portugués, vietnamita y chino.
- Selección de idioma mediante el parámetro `language` del reconocedor (por ejemplo, `language="en"` o `language="ko"`).
- Puntuación automática opcional (`use_punct=True`).
- Normalización inversa de texto opcional (`use_itn=True`).
- Decodificación por streaming de audio mediante `create_stream()` y `accept_waveform()`.
- Ejecución local en CPU con `sherpa-onnx`, sin dependencia de GPU.
- No se documentan capacidades de visión, audio generativo, tool calling ni razonamiento multi-paso.

## Casos de uso

- Transcripción local en dispositivos móviles: el paquete ocupa 479.945.423 bytes y se ejecutó en un Samsung SM-F946N con Android 16 con un RSS máximo de 858 MiB, por lo que es adecuado para aplicaciones de dictado o notas de voz en el propio teléfono sin conexión.
- Subtitulado y transcripción de reuniones multilingües: con 14 idiomas y selección explícita de `language`, se puede transcribir audio en inglés, español, coreano u otros idiomas con un único paquete y sin cambiar de modelo.
- Integración en pipelines de servidor ligeros: al usar ONNX y `sherpa-onnx`, se puede desplegar en contenedores CPU sin GPU para procesar lotes de audio de 16 kHz mono.
- Aplicaciones de accesibilidad: transcripción de voz a texto en tiempo real mediante el modo de streaming (`create_stream` + `accept_waveform`), útil para personas con discapacidad auditiva o para comandos por voz.
- Procesamiento de archivos de audio en lote: la API offline (`OfflineRecognizer`) permite recorrer directorios de WAV y generar transcripciones con puntuación y normalización de texto activadas.
- Evaluación y prototipado de ASR: al ser equivalente al modelo base con un 30,2 % menos de descarga, sirve para reproducir resultados de `CohereLabs/cohere-transcribe-2.0-nano` en entornos con espacio de almacenamiento limitado.
- Transcripción de contenido en coreano y otros idiomas asiáticos: la model card verifica explícitamente el comportamiento con `language="ko"` sobre clips de HiKE, lo que respalda su uso en flujos específicos para coreano.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo reporta verificaciones de equivalencia con el modelo de origen:

| Prueba | Resultado |
|---|---|
| Equivalencia de grafos ONNX | Iguales a las versiones upstream con tensores externos resueltos |
| Coincidencia de transcripciones (sherpa-onnx 2.0.4, CPU Linux) | 240 de 240 transcripciones coinciden con la exportación de origen en 120 clips de HiKE (prompts en inglés y coreano) |
| Prueba en dispositivo (Samsung SM-F946N, Android 16) | 14 de 14 combinaciones clip/prompt coinciden en tres ejecuciones |
| RSS máximo de proceso | 858 MiB (frente a 857 MiB del original) |
| Mejora de velocidad de decodificación | No se observó una mejora clara |

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en la configuración documentada, que se ejecuta en CPU. No se proporciona una estimación de VRAM para GPU.
- GPU recomendadas: no disponible.
- Cabe en GPU de consumo: no disponible; la model card solo documenta ejecución en CPU Linux y en un dispositivo Android.
- Opciones de despliegue: `sherpa-onnx` 2.0.4 con `huggingface_hub`, `numpy` y `soundfile`; el reconocedor se construye con `sherpa_onnx.OfflineRecognizer.from_cohere_transcribe`.
- Latencia y throughput: no se reportan valores concretos; la model card indica que la prueba en dispositivo no mostró una mejora clara de velocidad respecto al original.
- Memoria: RSS máximo de proceso de 858 MiB en el dispositivo probado.
- Almacenamiento: 479.945.423 bytes para los cinco ficheros del paquete.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| `douinc/cohere-transcribe-2.0-nano-sherpa-onnx-compact` | no disponible | no disponible | 14 | apache-2.0 | ONNX int4 | 479.945.423 bytes, 5 ficheros |
| `choppli/choppli-cohere-transcribe-2-nano-sherpa` (exportación de origen) | no disponible | no disponible | 14 | no disponible en la información | ONNX int4 | 687.670.229 bytes, 5 ficheros |
| `CohereLabs/cohere-transcribe-2.0-nano` (modelo base) | no disponible | no disponible | no disponible en la información | no disponible en la información | no disponible | Modelo base del que deriva la cuantización |

No se dispone de datos de benchmarks ni de otros modelos ASR comparables en la información proporcionada.

## Limitaciones y advertencias

- El paquete no mejora la precisión: reproduce exactamente los errores de transcripción de la exportación de origen, según la propia model card.
- No se observó una mejora clara de velocidad de decodificación; el beneficio es únicamente el tamaño de descarga.
- Los cinco ficheros (`encoder.onnx`, `encoder.onnx.data`, `decoder.onnx`, `decoder.onnx.data`, `tokens.txt`) deben descargarse de la misma revisión y mantenerse juntos; los dos ficheros del decoder deben proceder de la misma revisión.
- Para despliegues reproducibles se recomienda fijar el mismo commit SHA para los cinco ficheros y verificarlos contra `SHA256SUMS`.
- El prompt de idioma puede influir en la ortografía de enunciados multilingües.
- La verificación se realizó con audio de 16 kHz mono; no se documenta el comportamiento con otras frecuencias de muestreo o audio multicanal.
- No se documentan sesgos conocidos ni tasas de alucinación; la model card remite a la del modelo base para las limitaciones.
- La licencia es apache-2.0, lo que permite uso comercial, pero conviene revisar `NOTICE.md` para los créditos de conversión.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado el 2026-12-15; se trata de una publicación reciente y sin validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/douinc/cohere-transcribe-2.0-nano-sherpa-onnx-compact
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
- Exportación de origen: https://huggingface.co/choppli/choppli-cohere-transcribe-2-nano-sherpa/tree/9a7bd0840fd99dc24dd6191544b72938b94448f1
- Dataset HiKE: https://huggingface.co/datasets/thetaone-ai/HiKE
- Fichero de créditos de conversión: https://huggingface.co/douinc/cohere-transcribe-2.0-nano-sherpa-onnx-compact/blob/main/NOTICE.md
