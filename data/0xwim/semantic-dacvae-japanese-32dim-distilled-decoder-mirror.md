# 0xwim/Semantic-DACVAE-Japanese-32dim-Distilled-Decoder-mirror

## Resumen

Semantic-DACVAE-Japanese-32dim - distilled decoders es un conjunto de decodificadores destilados a partir del decodificador del códec de audio Aratako/Semantic-DACVAE-Japanese-32dim, el códec empleado en el sistema de síntesis de voz Irodori-TTS. El modelo lo publica el usuario 0xwim como espejo (mirror) de los pesos de dena-ai y convierte latentes de 32 dimensiones a 25 fotogramas por segundo en formas de onda de audio, reduciendo el coste computacional entre 4 y 24 veces respecto al decodificador original.

La relevancia práctica del modelo radica en que permite sustituir el decodificador del códec original dentro del runtime de Irodori-TTS sin reentrenar el resto del pipeline: el codificador (encoder) se mantiene y solo cambia la etapa de reconstrucción de la onda. Se ofrecen cuatro variantes según el ancho de red (768 o 384 canales) y la frecuencia de muestreo de salida (48 kHz o 24 kHz), con recuentos de parámetros que van de 6,1 M a 19,1 M y costes de 2,3 a 13,8 GMAC por segundo de audio, frente a los 65,3 M de parámetros y 54,8 GMAC del decodificador original.

El proyecto está orientado a la síntesis de voz en japonés (idioma `ja`) y se distribuye con licencia MIT en formato safetensors, con un tamaño de repositorio de aproximadamente 0,2 GB.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decodificador convolucional 1D con bloques de sobremuestreo (ConvTranspose1d), activaciones Snake y bloques residuales dilatados; destilado del decodificador de un DACVAE (códec neuronal) |
| Parametros totales | 19,1 M (`w768-48k`), 19,0 M (`w768-24k`), 6,2 M (`w384-48k`), 6,1 M (`w384-24k`); el decodificador original tiene 65,3 M (sin contar el módulo de watermarking, desactivado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no es un modelo de lenguaje; procesa latentes de 32 dimensiones a 25 fotogramas por segundo) |
| Tipos de cuantizacion | No disponible (pesos en safetensors; no se documentan cuantizaciones) |
| Idiomas soportados | Japonés (`ja`) |
| Licencia | MIT |
| Formato de pesos | safetensors (cada variante en su propia carpeta con `config.json` y `model.safetensors`) |

## Arquitectura y entrenamiento

Cada decodificador es un módulo PyTorch plano compuesto por una proyección inicial `Conv1d(32, 1024, kernel=1)`, una capa introductoria `Conv1d(1024, width, kernel=7)` y cuatro bloques de sobremuestreo. Cada bloque aplica una activación Snake, una convolución transpuesta 1D con un factor de stride concreto y tres bloques residuales con dilataciones 1, 3 y 9. Los factores de stride dependen de la frecuencia de muestreo: `(12, 10, 8, 2)` para 48 kHz y `(12, 10, 4, 2)` para 24 kHz, de modo que el producto de strides equivale al número de muestras por fotograma latente. La salida pasa por una activación Snake final, una convolución `Conv1d(width/16, 1, kernel=7)` y una tangente hiperbólica.

El entrenamiento es de destilación a partir del decodificador original de Aratako/Semantic-DACVAE-Japanese-32dim: no se documenta el número de tokens, la composición del dataset ni si hubo etapas de RLHF o DPO (no aplica a un vocoder). La innovación técnica principal es la reducción del ancho de red (de 768 a 384 canales según variante) y del coste computacional (de 54,8 GMAC/s a 13,8, 9,1, 3,5 o 2,3 GMAC/s) manteniendo la calidad perceptual medida con UTMOS. Los decodificadores incluyen la proyección del latente (equivalente a `quantizer.out_proj` del códec original), por lo que al integrarlos en Irodori-TTS hay que sustituir esa proyección por `nn.Identity()`.

## Capacidades

- Reconstrucción de forma de onda a partir de latentes de 32 dimensiones a 25 fotogramas por segundo (audio-to-audio / vocoder).
- Salida a 48 kHz en las variantes `w768-48k` y `w384-48k`, aptas para sustituir el decodificador del runtime de Irodori-TTS.
- Salida a 24 kHz en las variantes `w768-24k` y `w384-24k`, que solo generan frecuencias por debajo de 12 kHz.
- Integración directa con el codificador del códec original (Aratako/Semantic-DACVAE-Japanese-32dim), que no se incluye en este repositorio.
- Uso como módulo PyTorch independiente mediante una clase `DistilledDecoder` con carga desde `config.json` y `model.safetensors`.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües más allá del japonés.
- No dispone de modo de pensamiento (thinking), visión ni audio de entrada distinto del latente del códec.

## Casos de uso

- Síntesis de voz en japonés con Irodori-TTS: sustituir el decodificador original por `w384-48k` o `w768-48k` en el runtime para reducir el coste de la etapa de vocoder entre 4 y 15 veces manteniendo una calidad UTMOS cercana a la original.
- Despliegue en GPU de gama media o consumer: las variantes de 6,1-6,2 M de parámetros y 2,3-3,5 GMAC/s permiten generar audio en tiempo real en tarjetas con poca VRAM, algo inviable con el decodificador original de 65,3 M y 54,8 GMAC/s.
- Servicios de TTS de bajo coste con salida a 24 kHz: usar `w384-24k` o `w768-24k` en aplicaciones donde el ancho de banda hasta 12 kHz es suficiente (asistentes de voz, audiolibros, avisos), reduciendo el coste computacional y el tamaño de los ficheros.
- Re-codificación y reconstrucción de audio en pipelines de datos: codificar voz real con el encoder del códec original y decodificar con las variantes destiladas para generar datasets de audio aumentado o limpiar grabaciones.
- Investigación en códecs neuronales: comparar el impacto del ancho de red (768 frente a 384) y de la frecuencia de muestreo en métricas perceptuales como UTMOS, con una implementación de referencia de menos de 60 líneas.
- Prototipado rápido en CPU o entornos sin GPU: los decodificadores pequeños (6,1 M de parámetros) son lo bastante ligeros para ejecutarse en CPU con latencias aceptables en tareas offline de conversión de latentes a WAV.
- Evaluación de calidad de sistemas TTS: usar el decodificador destilado como referencia fija para aislar el efecto del modelo acústico (Irodori-TTS) del efecto del vocoder en comparativas internas.

## Benchmarks y rendimiento

Resultados publicados en la model card, evaluados sobre 266 clips reservados (latentes generados por Irodori-TTS y latentes codificados de voz real), con UTMOS22 strong calculado a 16 kHz (no refleja frecuencias por encima de 8 kHz):

| Decoder | Parámetros | GMAC por segundo de audio | UTMOS ↑ |
|---|---|---|---|
| Original decoder | 65,3 M | 54,8 | 3,071 |
| `w768-48k` | 19,1 M | 13,8 | 3,065 |
| `w768-24k` | 19,0 M | 9,1 | 3,074 |
| `w384-48k` | 6,2 M | 3,5 | 2,990 |
| `w384-24k` | 6,1 M | 2,3 | 3,007 |

A ancho 768, el UTMOS es equivalente al del decodificador original; a ancho 384, la caída es de aproximadamente 0,07 puntos. No se han publicado resultados de benchmarks adicionales (MOS subjetivo, MCD, FAD, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 6,1-19,1 M de parámetros en precisión de 32 bits, los pesos ocupan aproximadamente entre 24 MB y 76 MB, más el estado de activaciones intermedio (dependiente de la longitud del audio).
- GPU recomendadas: cualquier GPU con soporte CUDA es suficiente; no se requieren A100 ni H100. Una RTX 4090, RTX 3090 o incluso GPUs de gama de entrada pueden ejecutar las cuatro variantes con holgura.
- Cabe en GPU consumer: sí, en todas las variantes; el cuello de botella no es la memoria sino la velocidad de generación en tiempo real.
- Opciones de despliegue: módulo PyTorch nativo (clase `DistilledDecoder`), integración en el runtime de Irodori-TTS (`InferenceRuntime`), y uso junto con el codificador `DACVAECodec` del paquete `irodori-tts`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no son aplicables a un vocoder).
- Latencia y throughput estimados: no disponibles como cifras absolutas; el coste computacional por segundo de audio es de 2,3 a 13,8 GMAC/s según variante, frente a 54,8 GMAC/s del decodificador original, lo que implica una reducción de 4 a 24 veces en operaciones.

## Comparativa con modelos similares

| Modelo | Parámetros | Frecuencia de salida | Coste (GMAC/s) | UTMOS | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Original decoder (Aratako/Semantic-DACVAE-Japanese-32dim) | 65,3 M | 48 kHz | 54,8 | 3,071 | No disponible en la información | Hugging Face (modelo base) |
| `w768-48k` (este repo) | 19,1 M | 48 kHz | 13,8 | 3,065 | MIT | Hugging Face |
| `w384-48k` (este repo) | 6,2 M | 48 kHz | 3,5 | 2,990 | MIT | Hugging Face |
| `w384-24k` (este repo) | 6,1 M | 24 kHz | 2,3 | 3,007 | MIT | Hugging Face |

No se dispone de datos de otros vocoder o códecs neuronales comparables (por ejemplo, DAC, EnCodec o SoundStream) en la información proporcionada, por lo que la comparativa se limita a las variantes del propio proyecto frente al decodificador original.

## Limitaciones y advertencias

- El repositorio no incluye el codificador: es obligatorio usar el encoder de Aratako/Semantic-DACVAE-Japanese-32dim para codificar audio real antes de decodificar.
- Las variantes de 24 kHz solo generan frecuencias por debajo de 12 kHz; no son adecuadas para aplicaciones que requieran contenido hasta 20 kHz.
- La evaluación de calidad se basa únicamente en UTMOS calculado a 16 kHz, que no mide distorsión por encima de 8 kHz; no hay MOS subjetivo ni métricas de inteligibilidad publicadas.
- A ancho 384 la calidad perceptual cae aproximadamente 0,07 puntos de UTMOS respecto al original; en aplicaciones sensibles a la calidad conviene usar las variantes de ancho 768.
- El modelo está entrenado y evaluado únicamente para japonés (`ja`); no hay garantía de comportamiento correcto con otros idiomas.
- Al integrarlo en Irodori-TTS es necesario reemplazar `tts.codec.model.quantizer.out_proj` por `nn.Identity()`, porque el decodificador destilado ya incluye esa proyección; omitir este paso produce audio incorrecto.
- El repositorio es un espejo (mirror) publicado por 0xwim con 0 descargas y 0 likes en el momento de la consulta; conviene verificar la integridad de los pesos frente al repositorio original de dena-ai.
- La licencia MIT permite uso comercial, pero el modelo base tiene una licencia no especificada en la información disponible; conviene revisar los términos del modelo base antes de un despliegue comercial.
- No se documentan sesgos específicos, pero al ser un vocoder entrenado con voz japonesa puede heredar sesgos de los datos de entrenamiento del códec original (no detallados).

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/0xwim/Semantic-DACVAE-Japanese-32dim-Distilled-Decoder-mirror
- Modelo base (códec original): https://huggingface.co/Aratako/Semantic-DACVAE-Japanese-32dim
- Repositorio original de los decodificadores destilados: https://huggingface.co/dena-ai/Semantic-DACVAE-Japanese-32dim-Distilled-Decoder
- README en japonés: https://huggingface.co/dena-ai/Semantic-DACVAE-Japanese-32dim-Distilled-Decoder/blob/main/README_JA.md
- Proyecto Irodori-TTS: https://github.com/Aratako/Irodori-TTS
- Paquete Irodori-TTS (commit referenciado): https://github.com/Aratako/Irodori-TTS@671c62b078acc6477662488d12da8e5814029e45
- Checkpoint Irodori-TTS-v5-Small: https://huggingface.co/Aratako/Irodori-TTS-v5-Small
- UTMOS22 strong (SpeechMOS): https://github.com/tarepan/SpeechMOS
