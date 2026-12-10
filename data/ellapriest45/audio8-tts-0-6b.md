# EllaPriest45/Audio8-TTS-0.6B

## Resumen

Audio8 TTS Preview 0.6B es un modelo de síntesis de voz (text-to-speech) multilingüe con clonación de voz zero-shot, desarrollado por Audio8 AI. Con 601.159.424 parámetros (excluyendo el códec), se posiciona como una alternativa compacta a sistemas TTS de mayor tamaño, manteniendo calidad de audio a 44,1 kHz gracias a un códec neuronal propio incluido en el repositorio.

El modelo emplea una arquitectura DualAR inspirada en Fish Audio S2 Pro: un transformer autorregresivo lento que predice un token semántico por trama de audio y un transformer autorregresivo rápido que predice los codebooks del códec condicionado al estado oculto del modelo lento. Esta separación permite generar audio de alta fidelidad con un coste computacional reducido.

Es relevante ahora porque ofrece clonación de voz zero-shot y cobertura en 11 idiomas (incluido español) bajo licencia Apache 2.0, con una variante ONNX INT4 que funciona en CPU con aproximadamente 1 GiB de memoria tras la carga. El repositorio de Hugging Face consultado es un espejo no oficial (EllaPriest45) del modelo original de Audio8; los enlaces canónicos apuntan a la organización Audio8 y al repositorio GitHub Edge0-AI/Audio8_TTS.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DualAR (transformer autorregresivo lento + autorregresivo rápido) con códec neuronal |
| Parametros totales | 601.159.424 (excluyendo el códec) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | hasta 2.048 posiciones empaquetadas de texto/audio |
| Tipos de cuantizacion | FP16/BF16 (pesos originales); INT4 weight-only en la variante ONNX (activaciones, KV cache y códec en FP16) |
| Idiomas soportados | yue, zh, nl, en, fr, de, it, ja, ko, pl, es |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers); ONNX INT4 en repositorio separado |

## Arquitectura y entrenamiento

La arquitectura DualAR consta de dos componentes principales. El Slow AR tiene 24 capas, anchura 896, 14 cabezas de atención y 2 cabezas KV; predice un token semántico por cada trama de audio. El Fast AR tiene 4 capas con la misma anchura y configuración de atención; predice los codebooks del códec para cada trama, condicionado al estado oculto del Slow AR y a los codebooks precedentes. El códec acústico opera a 44,1 kHz con 2.048 muestras por trama del modelo (aproximadamente 21,5 tramas por segundo) y utiliza 10 codebooks de 4.096 entradas cada uno.

El repositorio incluye el checkpoint completo, el códec neuronal a 44,1 kHz, el tokenizer, el processor y código remoto de Hugging Face, de modo que no se requiere un checkpoint de códec adicional. El modelo usa código personalizado de Transformers y debe cargarse con `trust_remote_code=True`. La model card no detalla el volumen de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO; estos datos figuran como no disponibles. La versión publicada es una preview con cobertura lingüística intencionadamente limitada; se prevé ampliar idiomas y dialectos del chino en futuras versiones.

## Capacidades

- Generación de voz multilingüe en 11 idiomas: cantonés, chino, neerlandés, inglés, francés, alemán, italiano, japonés, coreano, polaco y español.
- Clonación de voz zero-shot a partir de audio de referencia y su transcripción exacta, que debe coincidir con el contenido hablado.
- Generación sin referencia de voz, omitiendo los campos de audio y texto de referencia.
- Salida de audio a 44,1 kHz mediante el códec neuronal incluido.
- Control de generación mediante parámetros de muestreo (temperatura, top-p, top-k) y `max_new_tokens` hasta 1.024.
- Despliegue en CPU mediante ONNX Runtime con cuantización INT4, incluida salida PCM en streaming y registro de voces.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión ni audio de entrada más allá de la referencia para clonación.

## Casos de uso

- Audiolibros y narración automatizada: el modelo genera voz a 44,1 kHz con clonación zero-shot, lo que permite mantener una voz consistente a lo largo de capítulos usando una única muestra de referencia.
- Doblaje y localización de contenidos: con cobertura en 11 idiomas, incluido el español, se puede generar la pista de voz en el idioma destino conservando el timbre del locutor original mediante clonación.
- Asistentes de voz para aplicaciones: la variante ONNX INT4 funciona en CPU con aproximadamente 1 GiB de memoria tras la carga, lo que permite integrar síntesis de voz en entornos sin GPU.
- Accesibilidad y lectura de texto: generación de voz sin referencia para convertir artículos, documentos o notificaciones en audio, con control de muestreo para ajustar expresividad.
- Prototipado de personajes y videojuegos: creación rápida de voces de personaje mediante clonación zero-shot a partir de muestras cortas, útil en fases de preproducción.
- Servicios HTTP de síntesis con streaming: el paquete ONNX incluye servicio HTTP y salida PCM en streaming, adecuado para backends de baja latencia en CPU.
- Investigación en TTS: al ser Apache 2.0 y estar disponible con código remoto y guías de fine-tuning supervisado, sirve como base para experimentos de adaptación a dominios o acentos específicos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas objetivas (MOS, WER, similitud de hablante) ni comparaciones numéricas con otros sistemas TTS.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16/FP16: el checkpoint ocupa 2,6 GB en el repositorio, por lo que se requiere aproximadamente 3-4 GB de VRAM considerando pesos, KV cache y códec; no se dispone de cifras oficiales.
- GPU recomendadas: cualquier GPU CUDA con al menos 4 GB de VRAM para la versión original; el autor recomienda Python 3.10 o superior y GPU con soporte CUDA.
- Cabe en GPU de consumo: sí, previsiblemente en RTX 3060, RTX 4060, RTX 4090 y similares; no se han publicado mediciones oficiales por modelo.
- Despliegue en CPU: variante ONNX INT4 con ONNX Runtime `CPUExecutionProvider`, aproximadamente 1 GiB de memoria tras la carga en una configuración Apple M2 probada; no requiere PyTorch ni Transformers tras la descarga.
- Opciones de despliegue: transformers con `trust_remote_code=True`, ONNX Runtime (INT4), CLI, servicio web y HTTP del paquete ONNX; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| Audio8 TTS Preview 0.6B | 601 M (sin códec) | 2.048 posiciones | 11 | Apache 2.0 | DualAR, códec 44,1 kHz, ONNX INT4 para CPU |
| Fish Audio S2 Pro | no disponible | no disponible | no disponible | no disponible | Arquitectura de referencia del diseño DualAR |
| Audio8 TTS 0.1B hybrid | no disponible | no disponible | no disponible | no disponible | Variante menor de la misma familia, citada en el repositorio GitHub |

No se dispone de datos de benchmarks ni de especificaciones completas de los modelos alternativos en la información proporcionada, por lo que no es posible una comparación cuantitativa de rendimiento.

## Limitaciones y advertencias

- Estado preview: la cobertura lingüística está limitada intencionadamente a 11 idiomas; la ampliación a más idiomas y dialectos del chino está prevista para versiones futuras.
- La clonación zero-shot exige que la transcripción de referencia coincida exactamente con el audio hablado; discrepancias degradan la calidad.
- El modelo requiere `trust_remote_code=True`, lo que implica ejecutar código del repositorio; conviene revisar los archivos antes de cargarlo.
- El repositorio consultado (EllaPriest45/Audio8-TTS-0.6B) es un espejo con 16 descargas y 0 likes; los enlaces de la model card apuntan a la organización Audio8 y a GitHub Edge0-AI/Audio8_TTS, por lo que se recomienda verificar el origen canónico antes de uso en producción.
- No se documentan sesgos conocidos, tasas de alucinación ni evaluaciones de robustez; al ser un modelo de audio, el riesgo principal es la generación de voz sintética con posibles usos fraudulentos (suplantación de identidad), que debe mitigarse con consentimiento y marcas de agua.
- No se detallan restricciones adicionales de licencia más allá de Apache 2.0, que permite uso comercial con atribución y sin garantías.
- No se publican métricas objetivas de calidad ni latencia, lo que dificulta estimar el rendimiento en producción.
- El contexto de 2.048 posiciones empaquetadas limita la duración de las síntesis largas en una sola pasada; no se especifica el comportamiento con textos extensos.

## Enlaces

- Hugging Face (espejo consultado): https://huggingface.co/EllaPriest45/Audio8-TTS-0.6B
- Árbol de archivos del espejo: https://huggingface.co/EllaPriest45/Audio8-TTS-0.6B/tree/main
- Repositorio GitHub: https://github.com/Edge0-AI/Audio8_TTS
- Guía del modelo preview 0.6B: https://github.com/Edge0-AI/Audio8_TTS/blob/master/guides/models/preview-0.6b.md
- Demo de audio: https://edge0-ai.github.io/Audio8_TTS/realistic-0.6b/
- Variante ONNX INT4: https://huggingface.co/Audio8/Audio8-TTS-Preview-0.6B-ONNX-INT4
- Fish Audio S2 Pro (arquitectura de referencia): https://github.com/fishaudio/fish-speech
