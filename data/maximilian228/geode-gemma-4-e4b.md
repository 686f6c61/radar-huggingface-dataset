# Maximilian228/Geode-Gemma-4-E4B

## Resumen

Geode-Gemma-4-E4B es un paquete de pesos cuantizados del modelo multimodal Gemma 4 E4B de Google, adaptado y empaquetado por Maximilian228 para su uso en Geode, una aplicación Android que ejecuta modelos de lenguaje íntegramente en el teléfono, sin nube ni cuenta de usuario. El modelo base es `google/gemma-4-E4B-it-qat-q4_0-unquantized`, la variante de Gemma 4 E4B entrenada con quantización-aware training (QAT) y publicada por Google. Se trata del modelo pequeño multimodal más grande de la familia E de Gemma 4: procesa imágenes, vídeo, voz y sonido, y es capaz de invocar herramientas del agente.

La relevancia de este paquete es fundamentalmente práctica: demuestra que un modelo any-to-any de 17.920 millones de parámetros totales puede ejecutarse en un teléfono de gama alta con 8 GB de RAM, combinando la NPU Hexagon y la GPU Adreno para repartir la carga. El autor reporta unas 940 tokens/s de lectura de prompt en NPU y 29-40 tokens/s de generación en GPU con decodificación especulativa mediante un drafter MTP.

El paquete no usa GGUF ni es compatible con otros runtimes: emplea el formato propio de Geode (`geode.json`) y su motor de inferencia propietario. Incluye además un complemento opcional de reducción de rechazos que actúa sobre las activaciones mediante un vector de dirección por capa, en formato control-vector de llama.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (any-to-any) con encoder de visión, encoder de audio y drafter MTP; detalles de capas y atención no disponibles |
| Parametros totales | 17.920 millones (dato real de safetensors) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_0 QAT de Google (4 bits con escala buscada por cada 16 valores); encoders de visión y audio en 8 bits; drafter MTP en 8 bits |
| Idiomas soportados | no disponible (la model card menciona pruebas en inglés y ucraniano) |
| Licencia | Apache-2.0 (con enlace a la licencia de Gemma 4 de Google) |
| Formato de pesos | Propietario de Geode (`dense.bin`, `ple.bin`, `vision.bin`, `audio.bin`, `drafter.bin`); no es GGUF y no carga en otros runtimes; complemento de rechazos en GGUF (control-vector de llama.cpp) |

## Arquitectura y entrenamiento

El modelo base Gemma 4 E4B es un transformer multimodal de la familia Gemma 4 de Google, entrenado con quantización-aware training (QAT) para que sus pesos de 4 bits mantengan la calidad del modelo en BF16. El paquete Geode conserva esa cuantización Q4_0 con una escala buscada por cada grupo de 16 valores, y eleva a 8 bits los encoders de visión y audio y el drafter de multi-token prediction. La arquitectura interna concreta (número de capas, dimensión de atención, tipo de atención) no se detalla en la información disponible.

El paquete separa los componentes en ficheros: el modelo de lenguaje (`dense.bin`), los embeddings por capa (`ple.bin`, leídos desde flash a demanda), el encoder de visión (`vision.bin`, fotos y fotogramas de vídeo a 70 tokens cada uno), el encoder de audio (`audio.bin`, hasta 30 s de sonido a un token por 40 ms), el drafter MTP (`drafter.bin`, procedente del modelo asistente QAT de Google, con verificación de cada borrador) y el tokenizador. La innovación técnica destacable es la decodificación especulativa con drafter MTP verificada, que permite generar a 29-40 tokens/s en la GPU Adreno de un Snapdragon 8 Elite. No se especifican en la información disponible los datos de entrenamiento (número de tokens, composición del dataset) ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto y razonamiento conversacional multi-turno.
- Comprensión de imágenes: análisis de fotos mediante el encoder de visión.
- Comprensión de vídeo: procesamiento de fotogramas a 70 tokens por fotograma.
- Comprensión de audio y voz: hasta 30 s de sonido, con un token por cada 40 ms.
- Entrada any-to-any: acepta texto, imagen, vídeo y audio en la misma interfaz.
- Tool calling / function calling: el modelo puede invocar las herramientas del agente de Geode.
- Modo de razonamiento (thinking): la model card menciona que el modelo tiene pensamiento y que el complemento de rechazos lo acorta ligeramente.
- Capacidades multilingües: la model card reporta pruebas en inglés y ucraniano, pero no se publica la lista completa de idiomas.
- Ejecución totalmente local en el dispositivo, sin nube ni cuenta.

## Casos de uso

- Asistente personal offline en Android: el modelo se ejecuta íntegramente en el teléfono, de modo que conversaciones, fotos y notas de voz no salen del dispositivo; adecuado para usuarios preocupados por la privacidad.
- Análisis de fotos en movilidad: con el encoder de visión, el usuario adjunta una foto y pregunta por su contenido; el encoder tarda aproximadamente 0,9 s en NPU en un Snapdragon 8 Elite.
- Transcripción y análisis de notas de voz: el encoder de audio procesa hasta 30 s de sonido en unos 0,3 s en NPU, lo que permite dictar y consultar grabaciones sin conexión.
- Agente con herramientas en el teléfono: el soporte de tool calling permite que el modelo llame a funciones del agente de Geode para tareas multi-paso, como consultar datos locales o encadenar acciones.
- Asistencia en entornos sin conectividad: al no requerir red, resulta útil en aviones, zonas rurales o situaciones de red restringida donde un asistente en la nube no estaría disponible.
- Evaluación e investigación de inferencia on-device: el paquete sirve como referencia para medir latencia y throughput de un modelo multimodal de 17.920 millones de parámetros en hardware móvil, con reparto entre NPU y GPU.
- Prototipado de aplicaciones Android con IA local: los desarrolladores pueden integrar el modelo mediante la API local de Geode y probar flujos any-to-any sin depender de servicios externos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. La model card sí reporta métricas de velocidad y de fidelidad del complemento de rechazos:

| Metrica | Valor |
|---|---|
| Lectura de prompt (1.300 tokens, NPU Hexagon, Snapdragon 8 Elite) | ~940 tokens/s |
| Generación con drafter (GPU Adreno) | ~29-40 tokens/s |
| Lectura de prompt en GPU Adreno 7xx o superior | ~200 tokens/s |
| Codificación de foto | ~0,9 s |
| Codificación de 10 s de audio | ~0,3 s |
| Calidad del pack Q4 | no medida todavía (KL frente a BF16 / top-1) |
| Complemento de rechazos: KL frente al modelo original | 0,013 (teacher-forced); 0,015 en el motor de Geode (CPU) |
| Complemento de rechazos: mismo token top-1 | 96,1 % (teacher-forced); 94,9 % en el motor de Geode |
| Rechazos en inglés, thinking off, sin/con complemento | 101/104 -> 1/104 (held-out); 9/10 -> 0/10 en el motor |
| Rechazos en ucraniano, thinking off, sin/con complemento | 28/30 -> 0/30 (held-out); 8/10 -> 0/10 en el motor |

## Requisitos de hardware

- RAM: 8 GB mínimo; el autor recomienda Gemma 4 E2B para teléfonos de 6 GB.
- Almacenamiento: 4,8 GB (4,43 GiB) para el pack Q4; 2,6 GB en memoria, con los embeddings por capa leídos desde flash.
- Procesador: ARM de 64 bits con instrucciones de producto escalar (ARMv8.2); Android 11 o superior.
- SoC de referencia: Snapdragon 8 Elite (RedMagic 10 Pro), con NPU Hexagon para prompt y GPU Adreno para generación.
- GPU: Adreno 7xx o superior recomendada para el prompt cuando no hay NPU (~200 tokens/s); Mali y Adreno 6xx también ejecutan el modelo.
- No cabe en GPU de escritorio de consumo como la RTX 4090 en su formato nativo, ya que el pack es específico de Geode y no carga en otros runtimes.
- Opciones de despliegue: exclusivamente la aplicación Geode (Google Play, versión 0.9.16 o superior); no es compatible con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: ver tabla de benchmarks; las velocidades varían según el modo de ejecución (CPU, GPU, NPU, APU) y el teléfono.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Despliegue |
|---|---|---|---|---|---|
| Geode-Gemma-4-E4B | 17.920 M | no disponible | Si (texto, imagen, vídeo, audio) | Apache-2.0 | Solo Geode (Android) |
| Gemma 4 E2B (Google) | no disponible (menor que E4B) | no disponible | Si | Apache-2.0 (Gemma 4) | LiteRT-LM, Geode |
| Qwen3.5-2B | no disponible | no disponible | no disponible | no disponible | Geode (según tabla pública) |
| Ternary Bonsai 2 9B | 9.000 M (aproximado por nombre) | no disponible | no disponible | no disponible | Geode (según tabla pública) |

La model card cita otros modelos ejecutados en Geode (Qwen3.5-2B, Ternary Bonsai 2 9B, Qwen3.6-35B-A3B, Qwen3.8-Flash-Next) únicamente en el contexto de la tabla pública de velocidades, no como comparativa de calidad. No se dispone de datos de benchmarks que permitan una comparación de rendimiento entre ellos.

## Limitaciones y advertencias

- El pack usa el formato propietario de Geode: no es GGUF y no carga en llama.cpp, Ollama, vLLM ni otros runtimes; queda atado a la aplicación Geode.
- La calidad del pack Q4 no se ha medido todavía (la model card indica "not measured yet" para KL frente a BF16 y top-1).
- El complemento de reducción de rechazos elimina un comportamiento de seguridad del modelo: con el interruptor activado, el usuario es responsable de lo que el modelo escriba. La reducción es parcial si el modo thinking está activo (en inglés, de 101/104 a 72/104 rechazos).
- Riesgo de alucinación inherente a los modelos de lenguaje; no se documentan tasas concretas.
- Sesgos conocidos: no se documentan en la información disponible.
- Idiomas: no se publica la lista completa; las pruebas del complemento se limitan a inglés y ucraniano.
- Longitud de contexto: no disponible, lo que impide planificar cargas de trabajo con ventanas largas.
- Requisitos estrictos de hardware: Android 11+, ARMv8.2 con dot-product, 8 GB de RAM; en 6 GB hay que usar el modelo E2B.
- La licencia Apache-2.0 se acompaña de un enlace a la licencia de Gemma 4 de Google, por lo que conviene revisar los términos de uso de Gemma antes de un despliegue comercial.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Maximilian228/Geode-Gemma-4-E4B
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Licencia de Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Sitio de Geode: https://geode.tifu.xyz
- Tabla pública de velocidades de Geode: https://geode.tifu.xyz/board
- Aplicación en Google Play: https://play.google.com/store/apps/details?id=xyz.tifu.geode
