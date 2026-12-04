# ilsvls/parakeet-ultra-adaptive-coreml

## Resumen

Parakeet Ultra Adaptive Core ML es una conversión optimizada para Apple Silicon del modelo de reconocimiento automático del habla Parakeet Ultra, desarrollado originalmente por Moondream sobre la arquitectura NVIDIA Parakeet TDT 0.6B v3. Esta versión, publicada por ilsvls, empaqueta el modelo en formato Core ML con cuantización INT8 y añade tres funciones estáticamente especializadas del encoder (short, medium y main) que comparten los mismos pesos cuantizados, lo que permite enrutar el audio según su duración sin duplicar el coste de almacenamiento.

El paquete ocupa aproximadamente 643 MB, apenas 11 MB más que la conversión original de 632 MB, gracias a que las tres funciones reutilizan los pesos del encoder en lugar de replicarlos. La arquitectura subyacente es un modelo TDT (Token-and-Duration Transducer) con encoder, decoder, joint y preprocesador sin cambios respecto al original; no hay reentrenamiento, solo una reespecialización de formas de entrada para reducir la latencia en audios cortos.

La relevancia de esta ficha radica en que ofrece inferencia local de ASR en el Neural Engine de los chips Apple M-series con una ganancia medible de aproximadamente el 27 % en latencia mediana para peticiones cortas, manteniendo paridad de texto y marcas temporales con el modelo original en las pruebas realizadas. Está pensado para desarrolladores que despliegan transcripción en macOS sin depender de servicios en la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TDT (Token-and-Duration Transducer) basada en NVIDIA Parakeet TDT 0.6B v3, convertida a Core ML con encoder multi-función |
| Parametros totales | aproximadamente 0.6 B (heredados de Parakeet TDT 0.6B v3); no se detalla el desglose exacto por componente |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | ventana de audio de hasta 15 s por función main; short 4,96 s y medium 10,08 s; audios más largos usan chunking de FluidAudio |
| Tipos de cuantizacion | INT8 simétrica por canal, data-free, sobre los pesos del encoder |
| Idiomas soportados | 25: en, de, fr, es, it, pt, ru, uk, hr, sl, lv, lt, et, fi, sv, da, nl, pl, cs, sk, hu, ro, bg, el, mt |
| Licencia | CC BY 4.0 |
| Formato de pesos | Core ML (paquete .mlpackage con funciones múltiples), no safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo es un transducer TDT con encoder, decoder, joint y preprocesador de mel. La conversión a Core ML mantiene intactos el tokenizador, el decoder, el joint y el preprocesador; únicamente se reexporta el encoder en tres funciones estáticamente especializadas que comparten los pesos cuantizados en INT8. Las tres funciones aceptan el mismo contrato de entrada original (`mel [1,128,1501]` y `mel_length [1]`), pero internamente recortan el ancho de mel a 513, 1025 y 1501 respectivamente, con límites de muestras PCM alineadas de 79.360, 161.280 y 240.000.

No hay reentrenamiento ni ajuste fino: el trabajo es exclusivamente de conversión y especialización de formas. La cuantización es simétrica por canal, sin datos de calibración, aplicada con CoreMLTools 9.0b1 sobre NeMo 2.3.1 y Torch 2.7.0. El enrutamiento adaptativo entre funciones debe implementarlo el llamador según el número de muestras tras remuestrear a 16 kHz mono y redondear a múltiplos de 1.280; los límites de short y medium preservan margen de contexto derecho deliberadamente.

## Capacidades

- Reconocimiento automático del habla en 25 idiomas europeos, con especial idoneidad declarada para inglés y español.
- Transcripción con marcas temporales a nivel de token, mantenidas idénticas al modelo original en las pruebas de paridad.
- Decodificación TDT con predicción conjunta de tokens y duraciones.
- Ejecución local en Apple Silicon usando el Neural Engine mediante `.cpuAndNeuralEngine` para encoder, decoder y joint, y CPU para el preprocesador.
- Enrutamiento adaptativo por duración de audio (short, medium, main) para reducir latencia en clips cortos.
- Compatibilidad con el contrato de componentes y vocabulario de FluidAudio Ultra TDT.
- Soporte de audio remuestreado desde 44,1 y 48 kHz (validado en ocho casos).
- No incluye tool calling, agentes, visión ni audio más allá de ASR.

## Casos de uso

- Transcripción de notas de voz cortas en macOS: el enrutamiento a la función short reduce la latencia mediana de la petición completa de 68,7 ms a 50,4 ms, lo que resulta adecuado para dictado interactivo y asistentes de voz locales.
- Reuniones y entrevistas: con la función main y el chunking estándar de FluidAudio se pueden procesar grabaciones largas por tramos de hasta 15 s, manteniendo marcas temporales para la generación de actas.
- Subtitulado de vídeo en edición local: las marcas temporales por token permiten alinear subtítulos automáticos sin salir del Mac y sin enviar audio a la nube.
- Aplicaciones de accesibilidad: dictado por voz en el sistema con ejecución en el Neural Engine, lo que preserva la privacidad del audio y evita costes de API.
- Análisis de llamadas de atención al cliente: transcripción por lotes de grabaciones en varios idiomas europeos (hasta 25) para extracción posterior de métricas y palabras clave.
- Investigación lingüística y corpus multilingües: procesamiento de colecciones FLEURS u otras grabaciones en diez idiomas con paridad verificada frente al modelo original.
- Integración en pipelines de macOS mediante Swift y Core ML: el paquete se puede precargar y precalentar por perfil para evitar la preparación inicial del grafo, que puede ser lenta.

## Benchmarks y rendimiento

Datos de validación local publicados por el autor en un Apple M3 Pro de 18 GiB, con carga de fondo:

| Perfil de duracion | Encoder original p50 | Encoder adaptativo p50 | Peticion completa original p50 | Peticion completa adaptativa p50 |
|---|---:|---:|---:|---:|
| Short | 31,91 ms | 12,84 ms | 68,7 ms | 50,4 ms |
| Medium | 28,84 ms | 25,20 ms | 129,5 ms | 133,5 ms |
| Main | 28,81 ms | 28,84 ms | 161,4 ms | 163,6 ms |

Comparación de WER con GigaAM Multilingual-v2 en los mismos datos locales:

| Conjunto | WER Ultra adaptativo | WER GigaAM |
|---|---:|---:|
| FLEURS holdout, 160 grabaciones / diez idiomas | 5,23 % | 3,60 % |
| Ruso corto, 163 grabaciones | 20,50 % | 13,08 % |
| Cinco reuniones naturales en ruso | 20,73 % | 17,64 % |

Pruebas de paridad: 408 grabaciones (240 clips FLEURS en diez idiomas, 163 clips cortos en ruso y cinco reuniones naturales), 150 casos de estrés en fronteras y ocho casos de remuestreo, con coincidencia de texto y marcas temporales. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) por tratarse de un modelo ASR.

## Requisitos de hardware

- macOS 15 o superior obligatorio para la carga multi-función de Core ML; probado en Apple M3 Pro con 18 GiB.
- iOS 18 expone la API relevante, pero el paquete no ha sido validado en iOS, Macs Intel, Windows ni Linux.
- Tamaño del paquete de aproximadamente 643 MB; las cachés de ejecución de Core ML son adicionales.
- Unidades de cómputo recomendadas: `.cpuAndNeuralEngine` para encoder, decoder y joint; CPU para el preprocesador. También se probaron CPU sola y CPU+GPU en el M3 Pro con seis peticiones por backend.
- No requiere GPU dedicada; el Neural Engine de los chips M-series es el objetivo principal.
- Despliegue mediante Core ML y la librería FluidAudio; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este formato.
- Latencia mediana de petición completa entre 50,4 ms (short) y 163,6 ms (main) en el hardware de prueba; no se publican cifras de throughput agregado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto de audio | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Parakeet Ultra Adaptive Core ML (esta ficha) | aproximadamente 0,6 B | 15 s por función, chunking para más | 25 | CC BY 4.0 | Core ML, macOS 15+ |
| GigaAM Multilingual-v2 (adaptativo) | no disponible | no disponible | multilingüe (no detallado) | no disponible | comparado solo por WER en la model card |
| NVIDIA Parakeet TDT 0.6B v3 | 0,6 B | no disponible | no disponible en la información | no disponible en la información | referencia arquitectónica del encoder |

En WER sobre FLEURS holdout, GigaAM obtiene 3,60 % frente al 5,23 % de esta conversión; en ruso corto y reuniones, GigaAM también queda por delante (13,08 % frente a 20,50 % y 17,64 % frente a 20,73 %). No se dispone de comparación de latencia con GigaAM en la información proporcionada.

## Limitaciones y advertencias

- Solo validado en macOS 15+ sobre Apple M3 Pro; sin validación en iOS, Macs Intel, Windows ni Linux.
- El enrutamiento adaptativo no es automático: debe implementarlo el llamador según el número de muestras alineadas; un enrutamiento incorrecto puede degradar la decodificación.
- La preparación inicial del grafo de Core ML puede ser mucho más lenta que el arranque con caché; conviene precompilar y precalentar los perfiles.
- El WER en ruso corto (20,50 %) y en reuniones naturales (20,73 %) es notablemente alto; el modelo se declara especialmente atractivo para inglés y español, no para todos los idiomas soportados.
- Solo se validaron de forma independiente diez de los 25 idiomas declarados.
- La optimización de formas de entrada no aporta mejoras de precisión; la ganancia es únicamente de latencia en peticiones cortas.
- Las pruebas de paridad son finitas y no garantizan equivalencia para cualquier entrada de audio.
- Licencia CC BY 4.0: permite uso comercial con atribución; conviene revisar los términos de los modelos base y de FluidAudio.
- Riesgo de alucinación y errores en audio con ruido, acentos no cubiertos o solapamiento de hablantes, inherente a los modelos ASR; no se documentan sesgos específicos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ilsvls/parakeet-ultra-adaptive-coreml
- Modelo base original: https://huggingface.co/moondream/parakeet-ultra (revisión fijada 73175eb7aeb0d82f1e2a6b53b3aabc10a90bcd0b)
- Conversión Core ML original: https://huggingface.co/FluidInference/parakeet-ultra-coreml (revisión fijada 95eaa59a39d4394f047a4dc5cce480388a60d1b6)
- Arquitectura base NVIDIA Parakeet TDT 0.6B v3: https://huggingface.co/nvidia/parakeet-tdt-0.6b-v3
- Mapeo de conversión FluidInference/mobius: https://github.com/FluidInference/mobius/tree/1582afa3e67eca73240cf06df8aad1c63aa8d46c/models/stt/parakeet-ultra/coreml
