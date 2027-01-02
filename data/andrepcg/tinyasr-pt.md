# andrepcg/tinyasr-pt

## Resumen

TinyASR-PT es un modelo de reconocimiento automático del habla (ASR) especializado en portugués europeo (pt-PT), desarrollado por andrepcg como un ajuste fino del modelo TinyASR de TelegramMessenger. Su característica principal es su tamaño reducido: 46 MB en cuantización de 6 bits por peso, lo que permite ejecutarlo directamente en un navegador web mediante WebAssembly, sin enviar el audio a servidores externos.

El modelo está orientado a dictado en tiempo real y a dominios sanitarios, incorporando una lista de nombres de medicamentos y marcas en palabras dudosas. Resuelve el problema de la transcripción de portugués europeo con privacidad y baja latencia, un nicho poco cubierto por los grandes modelos multilingües como Whisper.

Su relevancia radica en la combinación de tamaño extremadamente pequeño con una precisión competitiva frente a modelos decenas de veces más grandes en algunos conjuntos de evaluación, además de su licencia permisiva CC BY 4.0 que permite uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base TinyASR; no se especifica en la documentación) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 6 bits por peso (versión publicada); formato nativo TinyASR (.tzf.gz) |
| Idiomas soportados | Portugués europeo (pt-PT) |
| Licencia | CC BY 4.0 (partes derivadas de TinyASR bajo Apache-2.0) |
| Formato de pesos | .tzf.gz (formato propio de TinyASR) |

## Arquitectura y entrenamiento

TinyASR-PT es un ajuste fino del modelo TinyASR de TelegramMessenger (licencia Apache-2.0). La arquitectura concreta no se detalla en la model card, pero el hecho de que el modelo pese 46 MB y pueda ejecutarse en WebAssembly sugiere una red compacta tipo transformer o híbrida de baja capacidad, sin que se confirmen detalles específicos.

El entrenamiento utilizó aproximadamente 250 horas de audio en portugués europeo procedente de datos recopilados personalmente y de dos colecciones públicas: FalAR de INESC-ID (CC BY 4.0) y la parte europea de TAGARELA (CC BY-NC-SA 4.0). Los clips se cortaron y se les añadió ruido, eco y sonido de micrófonos de baja calidad en copias. Salvo las transcripciones del parlamento, el resto de transcripciones fueron generadas por otros modelos de voz y contrastadas entre sí. El modelo final es el promedio de varias ejecuciones de entrenamiento mezclado con una pequeña proporción del modelo original, cuantizado a 6 bits por peso.

## Capacidades

- Reconocimiento automático del habla en portugués europeo (pt-PT).
- Dictado en tiempo real mediante WebAssembly en el navegador, sin procesamiento en servidor.
- Reconocimiento de nombres de medicamentos y dosis, con lista integrada de nombres en el paquete npm.
- Marcado de palabras dudosas para revisión posterior (información incluida en el paquete npm).
- Compatible con el motor TinyASR nativo (configuración de idioma `pt`).
- Integración en aplicaciones web mediante la API `Dictation` del paquete npm `tinyasr-pt`.
- No se documentan capacidades de traducción, razonamiento, tool calling ni otros idiomas.

## Casos de uso

- Dictado clínico en navegador: profesionales sanitarios pueden dictar notas con nombres de medicamentos y dosis directamente en una página web, con privacidad total al ejecutarse en el dispositivo del usuario (46 MB en WebAssembly).
- Aplicaciones sanitarias con requisito de privacidad: el procesamiento local evita el envío de datos sensibles de pacientes a servidores externos, cumpliendo requisitos de protección de datos.
- Formularios web con entrada de voz en portugués europeo: la API `Dictation` permite añadir dictado a cualquier página con unas pocas líneas de JavaScript, sin dependencia de servicios en la nube.
- Prototipado y demos de ASR en portugués europeo: el reducido tamaño y la licencia CC BY 4.0 facilitan la integración en proyectos de investigación y demos.
- Subtitulado o transcripción de grabaciones con audio de baja calidad: el entrenamiento con ruido, eco y micrófonos pobres mejora la robustez en grabaciones reales.
- Aplicaciones offline y PWA: al ejecutarse en WebAssembly y pesar 46 MB, puede incluirse en aplicaciones progresivas que funcionen sin conexión.
- Evaluación comparativa de ASR de bajo recurso: útil como referencia para estudiar la relación entre tamaño de modelo y precisión en portugués europeo.

## Benchmarks y rendimiento

La model card proporciona resultados en tasa de palabras erróneas por cada cien (WER en porcentaje), menor es mejor:

| Modelo | Tamano | Entrevistas | Parlamento | Videos |
|---|---|---|---|---|
| Cohere Transcribe 2 | 4.3 GB | 26.4 | 5.2 | 2.7 |
| Whisper EP-X | 3.1 GB | 26.4 | 6.8 | 5.2 |
| Cohere 2 nano | 912 MB | 35.5 | 5.9 | 3.7 |
| TinyASR-PT | 46 MB | 35.5 | 7.2 | 5.1 |
| Parakeet v3 | 1.2 GB | 37.9 | 6.7 | 14.3 |
| Whisper large v3 | 3.1 GB | 38.9 | 5.9 | 2.4 |
| Whisper turbo | 1.6 GB | 40.6 | 6.0 | 3.4 |
| CAMOES-whisper-asr | 3.1 GB | 41.3 | 8.4 | 12.0 |
| Bem-te-vi v2 | 46 MB | 48.6 | 9.9 | 8.5 |
| TinyASR | 32 MB | 50.4 | 11.1 | 9.1 |
| Whisper small | 484 MB | 59.2 | 10.7 | 10.7 |
| Whisper base | 145 MB | 78.5 | 20.0 | 23.4 |
| Vosk small | 31 MB | 87.7 | 22.7 | 31.4 |
| Whisper tiny | 76 MB | 91.5 | 32.4 | 36.0 |
| Moonshine tiny pt | 28 MB | 93.1 | 68.6 | 75.0 |

Conjuntos de prueba: Entrevistas con 798 clips de habla espontánea de 150 personas, mayoritariamente grabaciones de los años setenta (CAMÕES); Parlamento con 314 fragmentos de discursos del conjunto de desarrollo de FalAR; Videos con 24 minutos de diez vídeos de personas que el modelo nunca escuchó.

El autor advierte de que estas cifras pueden resultar algo favorable: los conjuntos se usaron repetidamente para elegir entre versiones, especialmente el de entrevistas, y el entrenamiento incluyó otros discursos parlamentarios. Además, el texto de referencia de los vídeos proviene de fragmentos donde Whisper y otro modelo coincidían, lo que favorece a Whisper.

En pruebas de medicamentos con 102 frases leídas por una persona, se obtuvieron 112 de 118 nombres y 63 de 63 dosis correctos usando la lista integrada de nombres, que incluye los del conjunto de prueba. Con ruido añadido se obtuvieron 98 nombres correctos.

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB; el modelo publicado ocupa 46 MB en cuantización de 6 bits, más el overhead del motor WebAssembly y el buffer de audio.
- GPU: no requiere GPU dedicada; puede ejecutarse en CPU de un navegador moderno.
- En GPU de consumo: cabe con margen en cualquier GPU, incluso en tarjetas integradas; no es un escenario relevante dada su ligereza.
- Opciones de despliegue: navegador con WebAssembly mediante el paquete npm `tinyasr-pt`, o el motor nativo TinyASR con el fichero `.tzf.gz`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Tamano | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|
| TinyASR-PT | 46 MB | pt-PT | CC BY 4.0 | npm, WebAssembly, GitHub |
| TinyASR | 32 MB | Multilingüe (base) | Apache-2.0 | Hugging Face, GitHub |
| Bem-te-vi v2 | 46 MB | Portugués | No disponible | No disponible en la información |
| Whisper large v3 | 3.1 GB | Multilingüe | MIT (según información pública) | Múltiple |
| Parakeet v3 | 1.2 GB | Multilingüe | No disponible | No disponible en la información |
| CAMOES-whisper-asr | 3.1 GB | Portugués | No disponible | Hugging Face |

TinyASR-PT destaca por ofrecer resultados comparables a modelos de 912 MB a 3.1 GB en videos (5.1 frente a 3.7 de Cohere 2 nano y 5.2 de Whisper EP-X) con un tamaño 20 a 65 veces menor. Sin embargo, en entrevistas queda por detrás de Cohere Transcribe 2, Whisper EP-X y Cohere 2 nano, y en parlamento es ligeramente inferior a varios de ellos.

## Limitaciones y advertencias

- Produce palabras incorrectas y en ocasiones dosis erróneas, sobre todo con ruido; el texto debe ser revisado por una persona antes de su uso.
- No verifica dosis ni interacciones farmacológicas; no está destinado a tomar decisiones de diagnóstico ni tratamiento.
- En conversación espontánea comete más de un error por cada tres palabras.
- Las pruebas de medicamentos y dosis se hicieron con un solo hablante.
- No se ha medido su rendimiento en teléfonos reales.
- La evaluación en entrevistas se realizó sobre grabaciones mayoritariamente de los años setenta, un dominio muy específico.
- Las cifras de los benchmarks pueden estar sesgadas a favor del modelo por el uso repetido de los conjuntos de prueba durante el desarrollo.
- El texto de referencia de los vídeos procede de coincidencias entre Whisper y otro modelo, lo que favorece a Whisper.
- La cuantización publicada a 6 bits por peso puede introducir pérdidas de precisión frente al modelo sin cuantizar.
- La licencia CC BY 4.0 exige atribución, enlace a la licencia y mención de cambios; las partes derivadas de TinyASR mantienen Apache-2.0.
- El modelo base está bajo Apache-2.0, pero los datos TAGARELA tienen licencia CC BY-NC-SA 4.0, lo que puede plantear dudas sobre el uso comercial de las partes derivadas.

## Enlaces

- Hugging Face: https://huggingface.co/andrepcg/tinyasr-pt
- Demo en navegador: https://tinyasr-pt.andrepcg.ovh/en
- Repositorio en GitHub: https://github.com/andrepcg/tinyasr-pt
- Paquete npm: https://www.npmjs.com/package/tinyasr-pt
- Artículo del autor: https://andrepcg.ovh/posts/tinyasr-pt/
- Motor TinyASR: https://github.com/dkaraush/tinyasr
- Modelo base: https://huggingface.co/TelegramMessenger/TinyASR
- Dataset FalAR: https://huggingface.co/datasets/inesc-id/FalAR
- Dataset TAGARELA: https://huggingface.co/datasets/freds0/TAGARELA
- Dataset CAMÕES: https://huggingface.co/datasets/inesc-id/camoes_SI
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
