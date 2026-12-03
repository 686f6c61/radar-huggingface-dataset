# ilmara99/whisper-base-ar-quran-onnx

## Resumen

`ilmara99/whisper-base-ar-quran-onnx` es una exportación a ONNX con cuantización de pesos a 8 bits del modelo `tarteel-ai/whisper-base-ar-quran`, un ajuste fino de OpenAI Whisper base (74 millones de parámetros) especializado en reconocimiento de recitación del Corán en árabe. Lo desarrolla el usuario ilmara99 para su uso dentro de Ilmara Hifz trainer, una aplicación de entrenamiento de memorización coránica que ejecuta la inferencia directamente en el navegador mediante transformers.js. No se ha reentrenado el modelo: solo se ha convertido el grafo a ONNX y se ha aplicado cuantización dinámica int8.

La relevancia de esta ficha es doble. Por un lado, ilustra el patrón de distribución de modelos de voz para entornos web sin servidor: un repositorio de apenas 0,1 GB, formato ONNX y licencia Apache-2.0 que permite integrar ASR en una página estática. Por otro, muestra cómo un modelo de nicho (árabe coránico, dominio muy restringido) se puede empaquetar para consumo en el cliente con un coste de infraestructura nulo.

Conviene subrayar que la información pública es escasa: el repositorio tiene 35 descargas, ninguna valoración y la model card es mínima. Los datos de arquitectura y entrenamiento que se detallan a continuación proceden del modelo base de Tarteel AI y de la familia Whisper, no de una documentación propia del autor de la exportación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper base), exportado a ONNX |
| Parametros totales | 74 millones (heredados de Whisper base) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | Ventana de audio de 30 segundos por segmento (característica de Whisper); contexto textual de 448 tokens |
| Tipos de cuantizacion | int8 dinámica (`onnx/*_quantized.onnx`); el repositorio también incluye los pesos ONNX sin cuantizar |
| Idiomas soportados | Árabe (modelo ajustado específicamente a recitación coránica) |
| Licencia | Apache-2.0 (modelo base Whisper original bajo MIT) |
| Formato de pesos | ONNX (con variantes cuantizadas int8); no se distribuyen safetensors ni GGUF |
| Tamano del repositorio | 0,1 GB |
| Libreria de despliegue | transformers.js |
| Pipeline | automatic-speech-recognition |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Whisper base: un transformer encoder-decoder con 74 millones de parámetros que procesa espectrogramas mel de 80 canales sobre ventanas de 30 segundos y genera tokens de texto de forma autorregresiva. El modelo original de OpenAI se entrenó con 680 000 horas de audio débilmente supervisado y multilingüe. Sobre esa base, Tarteel AI realizó un ajuste fino supervisado con audio de recitación coránica y sus transcripciones, lo que especializa el modelo en el léxico, la fonética y las particularidades de tartil del Corán.

La contribución de esta ficha es puramente de empaquetado. Según la model card, la conversión se hizo con optimum 1.19.2 y transformers 4.40.2, aplicando cuantización dinámica int8 sobre los pesos ONNX. No hubo reentrenamiento ni modificación de los datos. La cuantización dinámica int8 reduce el tamaño del grafo y acelera la inferencia en CPU y WebAssembly, a costa de una posible pérdida menor de precisión en la transcripción que el autor no documenta. No se dispone de información sobre el dataset exacto de ajuste fino, el número de horas de audio ni si se aplicaron técnicas de aumento de datos o corrección de errores.

## Capacidades

- Reconocimiento automático de voz (ASR) en árabe, orientado a recitación del Corán.
- Transcripción de audio de hasta 30 segundos por segmento, con la posibilidad de encadenar segmentos para grabaciones más largas.
- Ejecución en navegador mediante transformers.js y WebAssembly/WebGPU, sin necesidad de backend.
- Inferencia offline una vez descargados los pesos, útil para aplicaciones de privacidad estricta.
- No soporta tool calling, function calling ni razonamiento multi-paso: es un modelo puramente acústico-a-texto.
- No dispone de modo de razonamiento (thinking), visión, audio generation ni capacidades multimodales más allá de la entrada de audio.
- Capacidad multilingüe limitada: aunque Whisper base es multilingüe, este ajuste fino está especializado en árabe coránico y no se ha validado su rendimiento en otros idiomas o en árabe conversacional.

## Casos de uso

- Entrenador de memorización coránica en el navegador: el modelo transcribe la recitación del usuario en tiempo real y la compara con el texto esperado, señalando errores de pronunciación o de secuencia. Es el caso para el que se creó y el que justifica la cuantización int8 y el formato ONNX.
- Aplicaciones web educativas sin backend: cualquier plataforma de enseñanza del árabe o del Corán puede integrar el modelo en una página estática, eliminando costes de servidor y latencia de red.
- Verificación de recitación en dispositivos de bajo consumo: al caber en unos 100 MB y ejecutarse en WebAssembly, puede correr en portátiles modestos, tablets y navegadores móviles modernos.
- Herramientas de accesibilidad para comunidades musulmanas: transcripción de recitaciones grabadas para generar subtítulos o textos buscables en archivos de audio.
- Investigación en ASR de dominio restringido: sirve como línea base para estudiar el efecto de la cuantización int8 en la precisión de transcripción de árabe coránico frente al modelo original en fp32.
- Prototipado rápido de interfaces de voz: al no requerir infraestructura, permite validar ideas de producto de ASR en árabe en horas en lugar de días.
- Archivado y etiquetado de audio religioso: transcripción por lotes de grabaciones de recitadores para construir índices o bases de datos consultables.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye métricas de WER (word error rate) ni comparaciones con el modelo base en fp32, por lo que no es posible cuantificar la pérdida de precisión introducida por la cuantización int8.

## Requisitos de hardware

- VRAM estimada: no aplica en el caso principal, ya que el modelo está pensado para ejecutarse en el navegador sobre CPU mediante WebAssembly. En GPU, el modelo int8 ocupa del orden de 80-100 MB de memoria, por lo que cabe en cualquier GPU consumer con más de 1 GB de VRAM.
- GPU recomendadas: no se requieren. Cualquier GPU integrada o dedicada moderna (Intel Iris Xe, Apple Silicon, NVIDIA GTX 1050 o superior) puede acelerar la inferencia vía WebGPU.
- Cabe en GPU consumer: sí, en todas las GPU consumer de los últimos diez años, dado su tamaño inferior a 0,1 GB.
- Opciones de despliegue: transformers.js (navegador y Node.js), ONNX Runtime (Web, CPU, CUDA, DirectML), y cualquier runtime compatible con ONNX. No se distribuyen pesos GGUF, por lo que llama.cpp y Ollama no son opciones directas sin conversión adicional.
- Latencia y throughput: no disponibles. La cuantización int8 dinámica suele reducir la latencia frente a fp32 en CPU, pero el autor no publica mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto de audio | Idiomas | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|---|
| ilmara99/whisper-base-ar-quran-onnx | 74 M | 30 s por segmento | Árabe coránico | Apache-2.0 | ONNX int8 | Hugging Face, 35 descargas |
| tarteel-ai/whisper-base-ar-quran | 74 M | 30 s por segmento | Árabe coránico | Apache-2.0 | Safetensors / PyTorch | Hugging Face, modelo base |
| openai/whisper-base | 74 M | 30 s por segmento | Multilingüe (99 idiomas) | MIT | Safetensors / PyTorch | Hugging Face, ampliamente usado |
| openai/whisper-small | 244 M | 30 s por segmento | Multilingüe (99 idiomas) | MIT | Safetensors / PyTorch | Hugging Face |

La comparación relevante es con el modelo base de Tarteel AI: esta exportación ofrece el mismo comportamiento esperado con un tamaño menor y portabilidad al navegador, a cambio de una posible degradación por cuantización no documentada. Frente a Whisper base original, el ajuste fino gana precisión en árabe coránico pero pierde cobertura multilingüe.

## Limitaciones y advertencias

- La model card es mínima: no documenta el proceso de cuantización más allá de la mención a optimum y transformers, ni evalúa la pérdida de precisión respecto al modelo original.
- El modelo está especializado en recitación coránica; su rendimiento en árabe conversacional, dialectal o en otros idiomas no está validado y probablemente sea deficiente.
- Riesgo de alucinación: como todo modelo Whisper, puede generar texto plausible que no corresponde al audio, especialmente con ruido de fondo o recitación poco clara.
- Sesgos: al entrenarse sobre recitación coránica, puede tener dificultades con voces femeninas, acentos no nativos o recitadores con estilos poco representados en el corpus de ajuste.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el modelo base Whisper original es MIT y el ajuste fino de Tarteel AI es Apache-2.0; conviene conservar los avisos de licencia de ambos.
- En producción, la inferencia en navegador depende del soporte de WebAssembly y WebGPU del cliente; en navegadores antiguos o dispositivos de gama baja el rendimiento puede ser insuficiente.
- El repositorio tiene un mantenimiento incierto (35 descargas, sin actualizaciones documentadas más allá de la fecha de creación) y no hay garantías de soporte.
- No se distribuyen pesos en otros formatos (GGUF, safetensors), lo que limita su uso fuera del ecosistema ONNX/transformers.js sin conversión manual.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ilmara99/whisper-base-ar-quran-onnx
- Modelo base: https://huggingface.co/tarteel-ai/whisper-base-ar-quran
- Modelo original de OpenAI: https://huggingface.co/openai/whisper-base
- Repositorio de transformers.js: https://github.com/huggingface/transformers.js
- Documentación de optimum para exportación ONNX: https://huggingface.co/docs/optimum
- Papel de Whisper (Radford et al., 2022): https://arxiv.org/abs/2212.04356
