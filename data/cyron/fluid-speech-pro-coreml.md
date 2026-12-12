# cyron/fluid-speech-pro-coreml

## Resumen

Fluid Speech Pro (Core ML, 16 bits) es una conversión no oficial del modelo de reconocimiento automático del habla Fluid Speech Pro de FluidVoice al formato Core ML, empaquetada para su uso en la aplicación VoiceiQ para macOS. El modelo original se construye sobre NVIDIA Parakeet TDT 0.6B v3 y Moondream Parakeet Ultra, y esta conversión mantiene los pesos y el cómputo en flotantes de 16 bits sin aplicar cuantización alguna, de modo que el resultado es funcionalmente equivalente al modelo NeMo de origen.

La relevancia de este artefacto es de índole práctica: permite ejecutar un sistema ASR multilingüe de tipo Parakeet TDT directamente en hardware Apple mediante Core ML, con las mismas entradas, salidas y vocabulario que `parakeet-tdt-0.6b-v3-coreml` y `fluid-speech-mini-coreml` (audio a 16 kHz, ventanas de 15 segundos, vocabulario de 8192 piezas y blank = 8192). Esto facilita que FluidAudio cargue el paquete como un modelo Parakeet v3 sin cambios en la integración.

El paquete ocupa 1,3 GB e incluye un bloque de encoder adicional (`fv_insert`, situado después del subsampling) que reproduce la arquitectura del modelo NeMo original. No incorpora el modo "clean" del modelo de referencia y no es una release oficial de FluidVoice.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Parakeet TDT (Token-and-Duration Transducer) con encoder adicional `fv_insert` tras el subsampling; conversión a Core ML |
| Parametros totales | 0,6 mil millones (heredados de Parakeet TDT 0.6B v3) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Ventanas de audio de 15 segundos por inferencia |
| Tipos de cuantizacion | Ninguna; pesos y cómputo en float de 16 bits |
| Idiomas soportados | bg, hr, cs, da, nl, en, et, fi, fr, de, el, hu, it, lv, lt, mt, pl, pt, ro, sk, sl, es, sv, ru, uk (26 idiomas) |
| Licencia | CC BY 4.0 |
| Formato de pesos | Core ML (`.mlmodelc`), con el joint almacenado como `JointDecisionv3.mlmodelc` |

## Arquitectura y entrenamiento

El modelo subyacente es un transducer de tipo TDT (Token-and-Duration Transducer), la arquitectura de la familia NVIDIA Parakeet, que combina un encoder convolucional y de atención con un decoder y un joint network que predice simultáneamente tokens y duraciones. Fluid Speech Pro añade un bloque de encoder extra (`fv_insert`) inmediatamente después de la etapa de subsampling, y la conversión a Core ML incorpora ese bloque en el grafo trazado para que la salida coincida con la del modelo NeMo original.

La información disponible no detalla el volumen de datos de entrenamiento, la composición del corpus ni si se aplicaron etapas de RLHF o DPO; estos datos corresponden al modelo original de FluidVoice y no se reproducen en la model card de esta conversión. La conversión en sí solo modifica el formato de fichero y la precisión numérica (de los pesos originales a float16), sin reentrenamiento ni ajuste fino adicional. El paquete se generó a partir de la revisión `36481f6c9d353a301df1524dd0124eaf9212713e` del modelo upstream, en la que FluidVoice actualizó los pesos del decoder y del joint (el encoder permaneció sin cambios). Una primera conversión previa partió de la revisión `53f490b`.

## Capacidades

- Reconocimiento automático del habla (ASR) en 26 idiomas europeos, entre ellos español, inglés, francés, alemán, italiano, portugués, neerlandés, polaco, rumano, sueco, danés, finés, checo, griego y las tres lenguas bálticas.
- Transcripción de audio a 16 kHz procesada en ventanas de 15 segundos.
- Predicción conjunta de tokens y duraciones mediante el mecanismo TDT, lo que permite alineamientos temporales implícitos.
- Vocabulario de 8192 piezas con token blank en la posición 8192, compatible con la interfaz de Parakeet v3 en FluidAudio.
- Integración directa con FluidAudio 0.17.7, que reconoce el paquete por el nombre `JointDecisionv3.mlmodelc`.
- Ejecución nativa en macOS mediante Core ML, sin dependencias de CUDA ni de frameworks de servidor.
- No incluye modo "clean" ni capacidades de visión, audio generativo, tool calling o razonamiento multi-paso; es exclusivamente un modelo ASR.

## Casos de uso

- Transcripción de reuniones en macOS: la aplicación puede enviar fragmentos de 15 segundos al modelo y encadenar las salidas para generar actas completas, aprovechando la ejecución local en Core ML sin enviar audio a la nube.
- Subtitulado de vídeo en 26 idiomas: el modelo transcribe pistas de audio a 16 kHz y el resultado se alinea con la línea temporal para generar subtítulos en español, inglés, alemán u otros idiomas soportados.
- Dictado por voz en aplicaciones de escritorio: integrado en VoiceiQ, permite convertir voz a texto en campos de entrada con baja latencia al ejecutarse en el propio Mac.
- Indexación y búsqueda de archivos de audio: transcripción por lotes de grabaciones para construir índices de texto searchable, adecuada por el soporte multilingüe y la ejecución local sin coste por token.
- Accesibilidad: generación de transcripciones en tiempo real para personas con dificultades auditivas, con la ventaja de que el procesamiento no sale del dispositivo.
- Análisis de llamadas de atención al cliente: transcripción de conversaciones en varios idiomas europeos para su posterior análisis de calidad o cumplimiento, con la ventana de 15 segundos como unidad de segmentación.
- Investigación en ASR multilingüe: banco de pruebas para comparar el rendimiento de Parakeet TDT frente a otros sistemas en hardware Apple, gracias a la equivalencia numérica con el modelo NeMo de referencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM equivalente: el paquete pesa 1,3 GB en disco y los pesos se cargan en float16, por lo que el consumo de memoria unificada se sitúa en torno a 1,3-2 GB durante la inferencia, dependiendo del runtime y de los buffers intermedios.
- GPU recomendadas: cualquier Mac con Apple Silicon (series M1, M2, M3, M4 y posteriores), que ejecuta Core ML sobre la GPU integrada o la Neural Engine. No se contemplan GPU NVIDIA ni AMD discretas, ya que el formato es Core ML.
- Cabe en GPU de consumo: sí, en cualquier Mac con Apple Silicon; también en Macs Intel compatibles con Core ML, aunque con rendimiento inferior. No es ejecutable en GPU de consumo convencionales (RTX 4090, etc.) sin reconversión a otro formato.
- Opciones de despliegue: Core ML nativo en macOS; FluidAudio 0.17.7 como runtime de referencia; la aplicación VoiceiQ. No se distribuye en GGUF, ONNX ni safetensors, por lo que llama.cpp, Ollama, vLLM o TGI no son aplicables directamente.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| cyron/fluid-speech-pro-coreml | 0,6 B | Ventanas de 15 s | 26 | CC BY 4.0 | Core ML |
| parakeet-tdt-0.6b-v3-coreml | 0,6 B | Ventanas de 15 s | No disponible | No disponible | Core ML |
| fluid-speech-mini-coreml | No disponible (variante mini) | Ventanas de 15 s | No disponible | No disponible | Core ML |
| FluidVoice-Labs/fluid-speech-pro (original) | 0,6 B | Ventanas de 15 s | 26 | CC BY 4.0 | NeMo |

La comparación se limita a los modelos de la misma familia citados en la model card; no se dispone de datos de benchmarks que permitan contrastar la precisión frente a alternativas como Whisper.

## Limitaciones y advertencias

- Conversión no oficial: no es una release de FluidVoice y no cuenta con el respaldo del autor original del modelo.
- Solo ejecutable en Core ML; requiere macOS y no es portable a otros runtimes sin reconversión.
- No incluye el modo "clean" del modelo de referencia, por lo que no se dispone de la variante de transcripción con limpieza adicional.
- Procesa audio en ventanas de 15 segundos; audios más largos requieren segmentación y ensamblaje por parte de la aplicación.
- Solo audio a 16 kHz; otras frecuencias de muestreo deben remuestrearse antes de la inferencia.
- El modelo original se apoya en Parakeet TDT 0.6B v3 y Moondream Parakeet Ultra; los sesgos y limitaciones de esos modelos subyacentes se heredan y no se documentan en esta model card.
- Riesgo de alucinación en pasajes de audio con ruido, música o habla solapada: no se han publicado tasas de error por idioma.
- Licencia CC BY 4.0: permite uso comercial con atribución a FluidVoice y a los modelos base (NVIDIA Parakeet TDT 0.6B v3 y Moondream Parakeet Ultra); es obligatorio citar la autoría.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, lo que indica una validación comunitaria muy limitada.
- No se han publicado métricas de latencia ni de throughput, lo que dificulta estimar el rendimiento en producción.

## Enlaces

- [cyron/fluid-speech-pro-coreml en Hugging Face](https://huggingface.co/cyron/fluid-speech-pro-coreml)
- [FluidVoice-Labs/fluid-speech-pro (modelo original)](https://huggingface.co/FluidVoice-Labs/fluid-speech-pro)
- [Revisión upstream 36481f6c9d353a301df1524dd0124eaf9212713e](https://huggingface.co/FluidVoice-Labs/fluid-speech-pro/tree/36481f6c9d353a301df1524dd0124eaf9212713e)
- [parakeet-tdt-0.6b-v3-coreml (modelo compatible)](https://huggingface.co/parakeet-tdt-0.6b-v3-coreml)
- [fluid-speech-mini-coreml (modelo compatible)](https://huggingface.co/fluid-speech-mini-coreml)
