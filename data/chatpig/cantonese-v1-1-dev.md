# chatpig/cantonese-v1.1-dev

## Resumen

cantonese-v1.1-dev es un modelo de síntesis de voz (text-to-speech) especializado en cantonés, publicado por el usuario chatpig en Hugging Face bajo licencia Apache 2.0. El modelo resuelve la generación de audio hablado en cantonés a partir de texto, un idioma con escasa representación en los sistemas TTS comerciales y abiertos, que suelen centrarse en mandarín o en inglés. Su relevancia radica en que incorpora dos mecanismos de control de la voz: instrucciones en lenguaje natural mediante el parámetro `--instruction` y clonación de voz, lo que permite adaptar el timbre y el estilo sin necesidad de altavoces predefinidos.

La versión v1.1-dev sustituye el esquema anterior de hablantes codificados (`--speaker`) por un diseño de voz basado en instrucciones, además de añadir la funcionalidad de clonación. El repositorio ocupa 3,9 GB y los pesos en safetensors suman 1.928.677.440 parámetros (aproximadamente 1,93 mil millones), un tamaño coherente con arquitecturas TTS neuronales de tipo difusión o autoregresivas con decodificador vocacional.

La información pública disponible es muy limitada: la model card es prácticamente un titular y no detalla arquitectura, datos de entrenamiento ni evaluación. Esta ficha recoge lo verificable y marca explícitamente como no disponible todo lo que el autor no ha publicado.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de text-to-speech; no se especifica la familia) |
| Parámetros totales | 1.928.677.440 (≈1,93 mil millones) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | cantonés (según el nombre y los tags del repositorio); resto no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

No se ha publicado información sobre la arquitectura interna del modelo. El pipeline declarado es text-to-speech y los pesos están en safetensors con 1.928.677.440 parámetros, pero la model card no especifica si se trata de un transformer autoregresivo, un modelo de difusión, un modelo híbrido con vocoder acoplado o una variante de flow matching. Tampoco se detalla la composición del dataset, el número de horas de audio en cantonés empleadas, ni si hubo etapas de ajuste fino con preferencias humanas (RLHF/DPO).

La única información técnica funcional que aporta la model card es la relativa al control de la voz: la versión 1.1-dev abandona el esquema de hablantes fijos (`--speaker`) y pasa a un diseño de voz guiado por instrucciones (`--instruction`), al que se suma una función de clonación de voz. Estos dos mecanismos sugieren un condicionamiento adicional sobre el modelo (probablemente mediante embeddings de estilo o de referencia de audio), pero el autor no documenta cómo se implementan ni qué datos se usaron para entrenarlos.

## Capacidades

- Síntesis de voz en cantonés a partir de texto (pipeline text-to-speech).
- Diseño de voz mediante instrucciones en lenguaje natural con el parámetro `--instruction`, en lugar de seleccionar hablantes predefinidos.
- Clonación de voz: permite generar habla imitando el timbre de una muestra de referencia.
- Control de estilo y características de la voz a través de las instrucciones, según la descripción del autor.
- No se documenta soporte de tool calling, razonamiento multi-paso, visión, audio de entrada distinto de la clonación ni capacidades multilingües más allá del cantonés.
- No se documenta modo de razonamiento (thinking mode) ni etiquetas think.

## Casos de uso

- Doblaje y localización de contenido al cantonés: el modelo puede generar pistas de voz para vídeos, cursos o audiolibros dirigidos a audiencias de Hong Kong y Guangdong, un mercado poco cubierto por los TTS convencionales centrados en mandarín.
- Asistentes de voz para atención al cliente en cantonés: integrado en un pipeline de ASR + LLM + TTS, permite responder por voz a usuarios que hablan cantonés, con la clonación de voz para mantener una identidad de marca consistente.
- Accesibilidad para personas con discapacidad visual: lectura en voz alta de textos en cantonés con una voz ajustable mediante instrucciones (tono, velocidad percibida, estilo), adaptándose a preferencias individuales.
- Generación de voces para personajes en videojuegos y animación: el diseño de voz por instrucciones permite crear variantes de timbre y estilo sin entrenar un modelo por personaje, y la clonación facilita replicar una voz actoral concreta.
- Prototipado rápido de interfaces de voz: desarrolladores que necesitan validar un producto conversacional en cantonés pueden usar el modelo para generar muestras de audio sin contratar locutores.
- Investigación en TTS de lenguas de bajos recursos: el modelo sirve como base para experimentos de ajuste fino, evaluación de naturalidad o comparación de técnicas de clonación en cantonés, gracias a su licencia Apache 2.0 y a sus pesos abiertos en safetensors.
- Contenido educativo y divulgativo: generación de material audio en cantonés para escuelas o plataformas de aprendizaje de la lengua, con voces clonadas de profesores autorizados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye métricas de naturalidad (MOS), inteligibilidad (WER/CER), similitud de hablante en clonación ni comparaciones objetivas con otros sistemas TTS.

## Requisitos de hardware

- VRAM estimada para inferencia: con 1,93 mil millones de parámetros, en precisión completa (fp32) los pesos ocuparían unos 7,7 GB; en fp16/bf16, unos 3,9 GB; en int8, unos 1,9 GB. Estas cifras son estimaciones a partir del recuento de parámetros, no datos publicados por el autor.
- GPU recomendadas: no disponible. Por tamaño, una GPU con 8-16 GB de VRAM debería ser suficiente para inferencia en fp16, pero el autor no especifica requisitos ni GPU validadas.
- Cabe en GPU de consumo: previsiblemente sí en tarjetas con 8 GB o más (RTX 3060 Ti, RTX 3070, RTX 4060 Ti, RTX 4070 en adelante) en fp16, aunque no está confirmado por el autor.
- Opciones de despliegue: no disponible. No se documenta compatibilidad con vLLM, llama.cpp, Ollama, TGI ni con frameworks TTS concretos. El uso de los parámetros `--instruction` y `--speaker` sugiere una interfaz de línea de comandos propia, pero no se detalla.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| chatpig/cantonese-v1.1-dev | TTS | ≈1,93 mil M | Cantonés | Apache 2.0 | Hugging Face |
| Modelos TTS multilingües abiertos (p. ej. familia XTTS) | TTS | no disponible en esta ficha | Multilingüe | varía según modelo | Hugging Face |
| Modelos TTS comerciales en la nube | TTS | no disponible | Cantonés limitado o ausente | propietaria | API de pago |

No se dispone de datos de rendimiento del modelo ni de comparaciones publicadas por el autor, por lo que la comparativa se limita a parámetros, licencia y disponibilidad. No se han identificado en la información proporcionada alternativas abiertas específicas para cantonés con las que contrastar métricas.

## Limitaciones y advertencias

- Información técnica muy escasa: la model card no documenta arquitectura, datos de entrenamiento, evaluación ni requisitos, lo que dificulta valorar su calidad antes de desplegarlo.
- Riesgo de alucinación acústica: como todo modelo generativo de audio, puede producir pronunciaciones incorrectas, artefactos o entonaciones inconsistentes, especialmente con texto fuera de dominio o con caracteres poco frecuentes.
- Sesgos desconocidos: al no publicarse la composición del dataset, no se puede evaluar el sesgo de género, edad, acento o registro de las voces generadas.
- Limitación idiomática: el modelo está orientado al cantonés; no se documenta soporte de mandarín, inglés ni otras lenguas, y mezclar idiomas en la entrada puede degradar la salida.
- Clonación de voz: la funcionalidad de clonación conlleva riesgos de suplantación y uso indebido; es responsabilidad del usuario obtener consentimiento y cumplir la normativa aplicable (por ejemplo, el Reglamento de IA de la UE en materia de transparencia).
- Licencia Apache 2.0: permite uso comercial y modificación, pero exige conservar los avisos de copyright y licencia; el autor no impone restricciones adicionales conocidas.
- Estado "dev": la etiqueta v1.1-dev indica una versión en desarrollo, con posible inestabilidad de la API (`--instruction`) y cambios entre versiones.
- Adopción muy baja: 84 descargas y 2 likes en el momento de la consulta, lo que reduce la probabilidad de encontrar soporte comunitario o casos de uso validados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/chatpig/cantonese-v1.1-dev
- DOI asociado: https://doi.org/10.57967/hf/11365
