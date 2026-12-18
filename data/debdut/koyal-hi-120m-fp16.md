# debdut/koyal-hi-120m-fp16

## Resumen

koyal-hi-120m-fp16 es un modelo de reconocimiento automático del habla (ASR) en hindi (escritura devanagari) publicado por el usuario debdut en Hugging Face. Se trata de una conversión y cuantización a fp16 del modelo original `adalat-ai/koyal-hi-120m-1.0`, por lo que no es un modelo nuevo sino una variante optimizada para despliegue con menor huella de memoria. El modelo cuenta con 119.809.670 parámetros y un repositorio de 0,2 GB.

La arquitectura es un Conformer híbrido con decodificación TDT-CTC (Token-and-Duration Transducer combinado con Connectionist Temporal Classification), con 17 capas, dimensión de modelo de 512 y extracción de 80 características mel. Está pensado para audio offline de 16 kHz mono y conserva ortografía rica (puntuación y numerales) en la transcripción.

Su relevancia radica en su relación rendimiento/tamaño: con unos 120 millones de parámetros alcanza un RTFx de 124,5x, un WER del 7,69 % y un CER del 1,89 %, lo que lo hace apto para transcripción en tiempo real o casi real en hardware modesto, incluyendo GPUs de consumo y despliegues en CPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conformer Hybrid TDT-CTC (17 capas, d_model=512, 80 mels, striding x4, duraciones 0-4) |
| Parametros totales | 119.809.670 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo ASR, ventana dependiente del audio de entrada) |
| Tipos de cuantizacion | fp16 (variante cuantizada del modelo original) |
| Idiomas soportados | Hindi (devanagari) |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura Conformer, que combina bloques de atención multi-cabeza con convoluciones para capturar dependencias locales y globales en la señal de audio. La cabeza de salida es híbrida TDT-CTC: la decodificación TDT (Token-and-Duration Transducer) predice tanto el token como su duración (en el rango 0-4), lo que permite alineamientos más eficientes que un transducer clásico, mientras que la rama CTC aporta una señal de entrenamiento auxiliar y simplifica la decodificación greedy. El frontend utiliza 80 filtros mel con un factor de striding de 4 sobre audio de 16 kHz mono.

No se dispone de información sobre el número de tokens o horas de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de ajuste como RLHF o DPO. Tampoco se detalla el proceso de cuantización más allá de indicar que la variante fp16 deriva del modelo `adalat-ai/koyal-hi-120m-1.0`. Como innovación destacable, la decodificación TDT greedy reduce el coste computacional frente a beam search y explica el alto RTFx reportado.

## Capacidades

- Reconocimiento automático del habla en hindi (devanagari) sobre audio offline de 16 kHz mono.
- Decodificación TDT greedy con predicción de duraciones 0-4.
- Preservación de ortografía rica: puntuación y numerales en la transcripción.
- Rama CTC auxiliar para decodificación y entrenamiento.
- No se documenta soporte de tool calling, agentes, razonamiento multi-paso ni capacidades multimodales más allá del audio de entrada.
- Capacidad multilingüe limitada al hindi; no se reportan otros idiomas.

## Casos de uso

- Transcripción de audio en tiempo real: gracias a su RTFx de 124,5x y a un pico de memoria de 635,6 MB, el modelo puede procesar flujos de audio de 16 kHz mono con latencia muy baja en una GPU de consumo, apto para subtitulado o dictado.
- Atención al cliente en hindi: permite transcribir llamadas o mensajes de voz de usuarios hindi con un WER del 7,69 %, integrable en sistemas de análisis de conversaciones o generación de actas.
- Generación de subtítulos para contenido en hindi: la preservación de puntuación y numerales facilita subtítulos legibles sin postprocesado pesado.
- Sistemas de voz a texto en dispositivos edge: con 240 MB en disco y 0,10 s de tiempo de carga, cabe en entornos con recursos limitados (Raspberry Pi, mini-PC, móviles con aceleración).
- Indexación y búsqueda de archivos de audio: transcripción masiva de grabaciones en hindi para construir índices de búsqueda textual o resúmenes.
- Evaluación de calidad de audio o pipelines de ASR: el bajo CER (1,89 %) lo hace útil como componente base en benchmarks internos o como modelo de referencia en tareas de comparación.
- Accesibilidad: conversión de voz a texto para personas con discapacidad auditiva en contextos hindi, con despliegue local sin dependencia de la nube.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Overall WER | 7,69 % |
| Overall CER | 1,89 % |
| RTFx | 124,5x |
| Tamano en disco | 240,0 MB |
| Tiempo de carga | 0,10 s |
| Memoria pico | 635,6 MB |

No se han publicado resultados de benchmarks comparativos con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,6 GB en fp16 (pico de memoria reportado de 635,6 MB).
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM; funciona en RTX 4090, A100, H100 y GPUs de gama baja como GTX 1650 o integradas con suficiente memoria compartida.
- Cabe en GPU de consumo: sí, en cualquier GPU moderna con 1 GB o más de VRAM; también es viable en CPU para transcripción offline.
- Opciones de despliegue: el modelo se distribuye en safetensors y el autor proporciona un binario de evaluación `KoyalBench` (Swift). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a un modelo ASR de este tipo.
- Latencia y throughput: RTFx de 124,5x implica que procesa audio unas 124 veces más rápido que tiempo real en el entorno de evaluación del autor; tiempo de carga de 0,10 s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/audio | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| koyal-hi-120m-fp16 | 119,8 M | Audio 16 kHz mono, offline | WER 7,69 %, CER 1,89 %, RTFx 124,5x | no disponible | Hugging Face (safetensors) |
| Whisper small (referencia) | 244 M | Audio 16 kHz, multilingue | no disponible en esta ficha | MIT (segun fuente publica) | Hugging Face |
| Whisper base (referencia) | 74 M | Audio 16 kHz, multilingue | no disponible en esta ficha | MIT (segun fuente publica) | Hugging Face |

Nota: los datos de Whisper se incluyen como referencia de categoria (ASR de tamano similar); no se dispone de cifras comparativas directas en la informacion proporcionada, por lo que no se afirma superioridad ni inferioridad.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al estar entrenado solo en hindi, el rendimiento fuera de ese idioma será degradado.
- Riesgo de alucinación: como todo modelo ASR, puede generar transcripciones plausibles pero incorrectas en audio ruidoso o con acentos no vistos; el WER del 7,69 % implica errores frecuentes en condiciones reales.
- Limitaciones de contexto o idioma: solo hindi (devanagari); no soporta otros idiomas ni code-switching documentado. El audio debe ser 16 kHz mono offline.
- Restricciones de licencia: la licencia no está disponible en la información proporcionada; debe consultarse el repositorio original `adalat-ai/koyal-hi-120m-1.0` antes de uso comercial.
- Caveat para producción: el autor no publica detalles de entrenamiento, dataset ni evaluación independiente; los benchmarks son autoinformados. El repositorio tiene 0 descargas y 0 likes, lo que sugiere que no ha sido validado por la comunidad.
- La variante fp16 puede degradar ligeramente la precisión frente al modelo original en fp32, aunque no se reportan métricas comparativas.

## Enlaces

- Hugging Face: https://huggingface.co/debdut/koyal-hi-120m-fp16
- Modelo original: https://huggingface.co/adalat-ai/koyal-hi-120m-1.0
