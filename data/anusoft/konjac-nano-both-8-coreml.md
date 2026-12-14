# anusoft/konjac-nano-both-8-coreml

## Resumen

Konjac Nano both-8 es un modelo de reconocimiento automático del habla (ASR) derivado de CohereLabs/cohere-transcribe-2.0-nano y convertido al formato Core ML para su ejecución nativa en dispositivos Apple. Lo publica el usuario anusoft en Hugging Face y está pensado para transcripción local de audio en inglés y mandarín sin depender de servicios en la nube. La variante "both-8" cubre ambos idiomas en un único paquete, a diferencia de otras variantes del proyecto que se especializan por sistema de escritura.

El modelo no ha sido reentrenado: se trata de una cuantización del checkpoint original de Cohere, con encoder denso en INT4, convoluciones y decoder en INT8. El paquete ocupa unos 0,3 GB y el vocabulario completo se mantiene con 13.110 tokens. Está diseñado para compilarse en el dispositivo Apple de destino y ejecutarse con un decoder greedy cacheado sobre audio de 16 kHz mono.

Su relevancia radica en ofrecer ASR bilingüe inglés/mandarín con un consumo de memoria moderado (unos 730 MB de huella pico según las pruebas del autor) y latencias compatibles con uso interactivo en Mac, lo que lo hace adecuado para aplicaciones de transcripción on-device con requisitos de privacidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder para ASR (derivado de Cohere transcribe 2.0 nano), convertido a Core ML |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Encoder denso INT4, convoluciones INT8, decoder INT8 |
| Idiomas soportados | Inglés (en), mandarín (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | Core ML (paquetes .mlpackage compilados en el dispositivo) |

## Arquitectura y entrenamiento

El modelo es una conversión a Core ML del checkpoint CohereLabs/cohere-transcribe-2.0-nano, a su vez derivado de la variante Q8 publicada por FluidInference. La arquitectura subyacente es un sistema ASR de tipo encoder-decoder con frontend mel upstream, decoder greedy con caché y prompt local. La cuantización mezcla precisión: el encoder denso se comprime a INT4, mientras que las convoluciones y el decoder se mantienen en INT8, lo que reduce el tamaño del paquete a unos 0,3 GB.

No hay entrenamiento adicional ni ajuste fino: la model card indica explícitamente "No additional training". El vocabulario original se conserva íntegro con 13.110 tokens, y el pipeline requiere usar el frontend mel del modelo original junto con los identificadores de token, el ancho de logits y el prompt local definidos en los ficheros routing.json y vocab.json. La compilación debe realizarse en el dispositivo Apple de destino y no se deben mezclar paquetes de distintas variantes.

## Capacidades

- Transcripción de voz a texto en inglés y mandarín con un único paquete bilingüe.
- Procesamiento de audio de 16 kHz mono con el frontend mel upstream.
- Decodificación greedy con caché para reducir latencia en clips completos.
- Conservación del vocabulario completo del modelo base (13.110 tokens).
- Ejecución local en dispositivos Apple mediante Core ML, sin llamadas a red.
- Capacidad de emitir otros idiomas distintos del inglés y el mandarín, aunque sin especialización por sistema de escritura en esta variante.

## Casos de uso

- Transcripción de reuniones en local: el modelo procesa clips de audio completos en un Mac con una latencia mediana de aproximadamente 1,1 segundos por clip, lo que permite transcribir actas y notas de voz sin enviar datos a servidores externos.
- Subtitulado de contenido audiovisual bilingüe: al cubrir inglés y mandarín en un solo paquete, resulta adecuado para generar subtítulos de vídeos que alternan ambos idiomas sin cambiar de modelo.
- Dictado en aplicaciones macOS: con un RTF de 0,118 en inglés, la transcripción es más rápida que el tiempo real, lo que habilita dictado interactivo integrado en apps nativas.
- Asistentes de voz para atención al cliente: la ejecución on-device con una huella pico de unos 730 MB permite desplegar transcripción en entornos con requisitos estrictos de privacidad, como sanidad o banca.
- Investigación en ASR multilingüe: sirve como referencia cuantizada para comparar WER y CER en inglés y mandarín sobre hardware Apple, con métricas reproducibles sobre el split de prueba del autor.
- Herramientas de accesibilidad: transcripción en tiempo real de conversaciones para personas con discapacidad auditiva, aprovechando que el modelo funciona sin conexión y con latencias p95 inferiores a 2,7 segundos.
- Procesamiento por lotes de archivos de audio: el bajo consumo de memoria permite ejecutar varias instancias o encadenar transcripciones en un mismo Mac sin agotar la memoria unificada.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre el split de prueba Konjac Mac (40 utterances por idioma, 14 de diciembre de 2026). Los tiempos miden la transcripción de un clip ya completado; iPhone e iPad no se midieron.

| Metrica | Error | Mediana (ms) | p95 (ms) | RTF | Huella pico (bytes) |
|---|---:|---:|---:|---:|---:|
| WER inglés | 4,9% | 1121,3 | 2607,5 | 0,1182 | 730.778.648 |
| CER mandarín | 8,73% | 1258,0 | 2466,8 | 0,1252 | 730.778.648 |

No se han publicado comparaciones con otros modelos en la información disponible.

## Requisitos de hardware

- Huella de memoria pico medida: aproximadamente 730 MB (730.778.648 bytes) durante la inferencia.
- Tamaño del repositorio: 0,3 GB, lo que facilita el almacenamiento en dispositivos con poco espacio.
- Diseñado para chips Apple (Mac medido; iPhone e iPad sin medir según el autor).
- No requiere GPU dedicada: se ejecuta sobre la GPU y Neural Engine de Apple a través de Core ML.
- Despliegue mediante Core ML compilando los paquetes en el dispositivo de destino; no se indica soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia medida en Mac: mediana de 1121 ms en inglés y 1258 ms en mandarín; p95 de 2607 y 2467 ms respectivamente.
- Throughput: RTF de 0,118 en inglés y 0,125 en mandarín, es decir, aproximadamente 8 veces más rápido que el tiempo real en el hardware de prueba.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Rendimiento |
|---|---|---|---|---|---|---|
| Konjac Nano both-8 | no disponible | no disponible | en, zh | Apache 2.0 | Core ML | WER 4,9% (en), CER 8,73% (zh) |
| CohereLabs/cohere-transcribe-2.0-nano | no disponible | no disponible | no disponible | no disponible | safetensors (presumible) | no disponible |
| FluidInference cohere-transcribe-2.0-nano-coreml (Q8) | no disponible | no disponible | no disponible | no disponible | Core ML | no disponible |

La información disponible no permite una comparación cuantitativa con alternativas de la misma categoría más allá de la relación de derivación con el modelo base y la variante Q8 de FluidInference.

## Limitaciones y advertencias

- Solo cubre con especialización inglés y mandarín; otros idiomas pueden emitirse pero sin garantías de calidad.
- El CER en mandarín (8,73%) es notablemente superior al WER en inglés (4,9%), lo que indica mayor tasa de error en caracteres chinos.
- Las métricas provienen de un conjunto de prueba pequeño (40 utterances por idioma) y de un único hardware Mac; iPhone e iPad no se han medido.
- No se debe mezclar este paquete con otras variantes del proyecto: la model card advierte explícitamente contra ello.
- Requiere compilar los paquetes en el dispositivo de destino y usar el frontend mel upstream, el prompt local y los identificadores de routing.json y vocab.json; un uso incorrecto puede degradar la transcripción.
- Es una cuantización sin reentrenamiento, por lo que hereda los sesgos y errores del modelo base Cohere.
- Riesgo de alucinación en audio con ruido, solapamiento de hablantes o acentos no representados en la evaluación.
- Aunque la licencia es Apache 2.0, conviene revisar NOTICE.txt y LICENSE.txt del repositorio para confirmar obligaciones de atribución.
- No hay datos publicados sobre latencia en dispositivos móviles ni sobre consumo energético.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/anusoft/konjac-nano-both-8-coreml
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
- Variante Q8 de FluidInference: https://huggingface.co/FluidInference/cohere-transcribe-2.0-nano-coreml/tree/79acae34e5ca9a7f6c21615788db8fd67305423e/q8
