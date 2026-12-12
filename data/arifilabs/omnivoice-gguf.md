# ArifiLabs/OmniVoice-GGUF

## Resumen

OmniVoice-GGUF es la conversión a formato GGUF del modelo de síntesis de voz k2-fsa/OmniVoice, publicada por ArifiLabs para su motor de inferencia nativo en C++ denominado llama-voice.cpp (versión 0.6.0 o superior). El modelo original lo desarrolla el equipo k2-fsa y se distribuye bajo licencia Apache-2.0. Esta conversión permite ejecutar síntesis de voz, clonación de voz zero-shot y diseño de voz sin referencia en local, sin dependencia de Python y sobre backend ggml-Vulkan.

El modelo cuenta con 612.577.280 parámetros (aproximadamente 613M) y está orientado a text-to-speech multilingüe. Su propuesta principal es la clonación de voz cross-lingual zero-shot en más de 600 idiomas, además de una funcionalidad de diseño de voz sin audio de referencia que permite controlar género, edad, tono, acento y modo susurro mediante instrucciones textuales. Incorpora también etiquetas nativas en línea para efectos como suspiros y un modo de voz automática por idioma.

La relevancia actual de esta ficha reside en que empaqueta un modelo TTS de tamaño medio en cuantizaciones Q5_0 y Q8_0 que caben en tarjetas gráficas de consumo e incluso en iGPU integradas, con un coste de VRAM activa de aproximadamente 308 MiB en la variante Q5_0. El repositorio ocupa 1,1 GB e incluye dos ficheros GGUF. Está pensado para despliegues de voz offline en hardware modesto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo TTS neuronal (arquitectura interna del modelo base k2-fsa/OmniVoice, no detallada en la información disponible); vocoder HiggsDAC compartido |
| Parametros totales | 612.577.280 (613M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q5_0 y Q8_0 |
| Idiomas soportados | en, ar, ro, bs, hr, sr, fr, de, es, it, pl, pt, zh, ja, ko (la model card menciona cobertura de 600+ idiomas) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (ficheros omnivoice-q5_0.gguf y omnivoice-q8_0.gguf) |

## Arquitectura y entrenamiento

No se dispone de detalles sobre la arquitectura interna del modelo base k2-fsa/OmniVoice en la información proporcionada. La model card de esta conversión describe únicamente el proceso de cuantización a GGUF y las optimizaciones de inferencia implementadas en llama-voice.cpp: caché KV de prefijo diferido (dKV-Cache), atención FlashAttn empaquetada para los estados condicional e incondicional, operaciones fusionadas como MUL_MAT_GATE_UP_SWIGLU con INT8-CM1 y RMS_NORM_MUL_ROPE_VIEW_SET_ROWS, y un ARGMAX en GPU sin LogSoftmax. Estas optimizaciones se orientan a reducir latencia y memoria en el backend Vulkan.

El modelo utiliza un vocoder HiggsDAC compartido con otros modelos del mismo motor, de modo que no añade VRAM adicional para el vocoder (0 MiB extra). No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO. La conversión a GGUF la realiza ArifiLabs; el modelo original procede de k2-fsa.

## Capacidades

- Síntesis de voz (text-to-speech) multilingüe con salida de audio.
- Clonación de voz cross-lingual zero-shot en más de 600 idiomas según la model card.
- Diseño de voz sin referencia (Voice Design) controlable mediante instrucciones textuales: género, edad, tono, acento y modo susurro.
- Inserción de efectos vocales nativos en línea, como la etiqueta de suspiro.
- Modo de voz automática (--voice auto) que selecciona un hablante nativo del idioma indicado.
- Soporte de idiomas verificados en la ficha: inglés, árabe, rumano, bosnio, croata, serbio (cirílico y latino), francés, alemán, español, italiano, polaco, portugués, chino, japonés y coreano.
- Ejecución local sin Python mediante la CLI y el servidor de llama-voice.cpp.
- Servidor con enrutado automático y modo lazy (0 MiB en reposo, despertar en 178 ms).

## Casos de uso

- Generación de audiolibros y narración: el modelo permite narrar texto largo con una voz consistente y controlar tono y edad del hablante mediante Voice Design, sin necesidad de grabar referencia.
- Doblaje y localización multilingüe: con clonación cross-lingual zero-shot se puede mantener la identidad vocal de un hablante entre idiomas, útil para doblar contenido a árabe, rumano, bosnio o serbio.
- Asistentes de voz offline en dispositivos: el consumo de aproximadamente 308 MiB de VRAM activa en Q5_0 y el despertar en 178 ms permiten integrar TTS en equipos con iGPU o sin conexión a internet.
- Accesibilidad y lectores de pantalla: la síntesis local con latencia de primer fragmento de 436 a 490 ms facilita la lectura en tiempo real de texto en pantalla con voces nativas por idioma.
- Atención al cliente automatizada con voz: el servidor HTTP con enrutado automático y modo lazy permite servir respuestas habladas en varios idiomas desde un único proceso.
- Creación de contenido y podcasts: el modo susurro y los efectos nativos como el suspiro permiten generar locuciones expresivas para piezas de audio sin estudio de grabación.
- Pruebas de voz en desarrollo de videojuegos: la generación de voces sintéticas variadas por edad, género y acento agiliza la producción de diálogos provisionales.

## Benchmarks y rendimiento

Resultados medidos en una iGPU de consumo AMD Radeon 780M (SER7) con cuantización Q5_0:

| Metrica | Resultado |
|---|---|
| Throughput Vulkan0 | 4,52x tiempo real (787,9 ms para 3,56 s de audio) |
| TTFA primer fragmento (streaming) | 436 ms (árabe) / 490 ms (rumano) |
| VRAM en reposo / despertar | 0 MiB en reposo / 178 ms de despertar |
| VRAM activa | ~308 MiB |
| WER round-trip | 0,0% en árabe y rumano |
| DNSMOS | 3,15 a 3,46 |
| Mejora por dKV-Cache | 1,62x más rápido |

Los valores de WER se verificaron con Cohere Transcribe 2.0 y Whisper Large-v3-Turbo, y los de DNSMOS con Microsoft DNSMOS P.835. No se han publicado otros resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM activa estimada: ~308 MiB con Q5_0; la variante Q8_0 ocupa 626,56 MiB en disco y requiere algo más de memoria.
- VRAM en reposo: 0 MiB con el modo lazy del servidor; despertar en 178 ms.
- GPU recomendadas: funciona en iGPU de consumo como la AMD Radeon 780M; cabe en tarjetas de consumo con pocos gigabytes de VRAM. No se especifican requisitos para A100 o H100.
- Cabe en GPU de consumo: sí, incluso en gráficas integradas, según las mediciones del autor.
- Opciones de despliegue: llama-voice.cpp (CLI llama-voice-cli y servidor llama-voice-server) con backend ggml-Vulkan. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 4,52x tiempo real en Vulkan0 con Q5_0; TTFA de 436 a 490 ms en el primer fragmento.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OmniVoice-GGUF (esta ficha) | 613M | No disponible | 4,52x RT en Radeon 780M; DNSMOS 3,15-3,46 | Apache-2.0 | GGUF en Hugging Face |
| k2-fsa/OmniVoice (base) | 613M | No disponible | No disponible | Apache-2.0 | Pesos originales en Hugging Face |
| Reverb-TTS 297M (mencionado en la model card) | 297M | No disponible | TTFA comparable en primer fragmento | No disponible | No disponible |

La model card únicamente compara la latencia del primer fragmento con Reverb-TTS 297M. No se dispone de datos de otros modelos TTS comparables en la información proporcionada.

## Limitaciones y advertencias

- No se dispone de información sobre sesgos de género, acento o idioma del modelo base.
- Riesgo de alucinación en la pronunciación o en la prosodia no cuantificado en la información disponible.
- La cobertura de 600+ idiomas procede de la model card; solo se han verificado muestras de audio en un subconjunto (árabe, rumano, bosnio, serbio, francés).
- El uso comercial está permitido por la licencia Apache-2.0, pero conviene revisar las condiciones del modelo base k2-fsa/OmniVoice.
- La clonación de voz plantea riesgos de suplantación de identidad; se recomienda obtener consentimiento y aplicar medidas de verificación en producción.
- El motor llama-voice.cpp requiere la versión 0.6.0 o superior y el vocoder HiggsDAC en formato GGUF aparte.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria adicional.

## Enlaces

- Hugging Face: https://huggingface.co/ArifiLabs/OmniVoice-GGUF
- Modelo base: https://huggingface.co/k2-fsa/OmniVoice
- Motor llama-voice.cpp: https://github.com/ArifiLabs/llama-voice.cpp
- Colección de GGUF: https://huggingface.co/collections/ArifiLabs/local-voice-ai-gguf-6b1a2267c1ca6f3c94fb4723
- Demo interactiva: https://huggingface.co/spaces/ArifiLabs/llama-voice-showcase
- Product hub: https://arifilabs.com/llama-voice-cpp/
