# l0c4lh0s7/hindi-conversational-ctc

## Resumen

hindi-conversational-ctc es un modelo de reconocimiento automático del habla (ASR) basado en wav2vec2 y con cabecera CTC, desarrollado por el usuario de Hugging Face l0c4lh0s7. Se trata de un ajuste fino del modelo Harveenchadha/vakyansh-wav2vec2-hindi-him-4200 sobre aproximadamente 15 horas de hindi conversacional en el que las muletillas se transcriben como palabras en escritura devanagari, lo que proporciona evidencias a nivel de letra para vacilaciones, repeticiones y falsos arranques.

El modelo no está pensado para transcripción libre, sino como componente dentro de VerbaAlign-Hindi, un alineador forzado a nivel de palabra que asigna a cada palabra de una transcripción devanagari literal una marca de inicio y otra de fin. Dentro de ese sistema actúa como segundo votante CTC (peso 1.0) junto a indicwav2vec (peso 0.25), un modelo Whisper de marcas temporales y un detector de voz Silero VAD, combinando todas las evidencias en una decodificación conjunta de fronteras mediante programación dinámica.

Su relevancia radica en la precisión de las fronteras: con 94 millones de parámetros y licencia MIT, alcanza un error medio de frontera de 25,11 ms en 100 clips cronometrados manualmente, frente a los 27,0 ms de desacuerdo entre dos anotadores humanos, y supera a siete alineadores comparados, incluido Scicom Whisper-Large-V3 (37,81 ms). Es importante señalar que el repositorio publica únicamente código y documentación: los pesos no están publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Wav2Vec2ForCTC sobre wav2vec2-base (codificador CNN de 7 capas, 12 capas transformer, tamaño oculto 768, 12 cabezas de atención) |
| Parametros totales | 94.423.235 (94 M) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible; la entrada es audio de 16 kHz mono con un fotograma de salida cada 20 ms |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | hindi (hi) |
| Licencia | MIT |
| Formato de pesos | float32 (378 MB); los pesos no están publicados en el repositorio |

Otros datos de interés: vocabulario de 67 símbolos (letras devanagari, separador de palabra `|` y token en blanco `<s>` con id 0); modelo base Harveenchadha/vakyansh-wav2vec2-hindi-him-4200; partes ajustadas: las 4 capas superiores del transformer (8 a 11), la normalización de capa final y la cabecera CTC, quedando congelados el codificador de características y las capas 0 a 7.

## Arquitectura y entrenamiento

El modelo sigue la arquitectura clásica de Wav2Vec2 para CTC: un codificador convolucional de 7 capas extrae características del audio de entrada, que posteriormente procesa un bloque de 12 capas de transformer con tamaño oculto 768 y 12 cabezas de atención. La salida es una distribución CTC sobre un vocabulario de 67 símbolos con un fotograma cada 20 ms.

El ajuste fino se realizó sobre el modelo preentrenado vakyansh-wav2vec2-hindi-him-4200 durante unas 15 horas de hindi conversacional de carácter privado, con las muletillas transcritas como palabras en devanagari. Solo se actualizaron las cuatro capas superiores del transformer, la normalización final y la cabecera CTC; el resto del modelo permaneció congelado. No se dispone de información sobre número total de tokens de audio, composición detallada del conjunto de datos ni sobre si se emplearon técnicas de optimización como RLHF o DPO.

Como innovación destacable, el modelo forma parte de un alineador que decodifica conjuntamente todas las fronteras del clip mediante un programa dinámico exacto de izquierda a derecha sobre la secuencia `[pausa] palabra [pausa] palabra ...`, lo que impide por construcción solapamientos, reordenaciones o cajas de longitud cero. Cada token de la transcripción se clasifica como palabra, muletilla, fragmento o repetición, con una prior de duración log-normal propia. Los clips largos (más de 30 s, 67 palabras o 440 tokens de Scicom) se cortan en silencios de al menos 200 ms y se alinean por piezas con 20 tokens de contexto solapado. Una segunda etapa de refinado desplaza cada frontera sobre 41 candidatos cada 5 ms en un rango de 100 ms mediante un modelo de logits condicional con 15 características y cinco tipos de frontera.

## Capacidades

- Reconocimiento automático del habla en hindi con salida CTC a nivel de letra (67 símbolos devanagari, separador de palabra y token en blanco).
- Evidencia fonética para alineación forzada a nivel de palabra: asignación de inicio y fin a cada palabra de una transcripción literal en devanagari.
- Manejo específico de habla conversacional: muletillas (16 grafías, con अह y उम्म en primer lugar), repeticiones de palabras y fragmentos de tartamudeo (3 caracteres o menos al inicio de la palabra siguiente, con tope de 500 ms).
- Evidencia para palabras repetidas y arranques falsos gracias al ajuste fino con muletillas escritas como palabras.
- Participación en decodificación conjunta de fronteras con otros modelos CTC, Whisper y un detector de voz, incluyendo procesamiento de clips largos por segmentación y costura.
- Soporte para palabras en inglés escritas en devanagari dentro de transcripciones conversacionales.
- No dispone de tool calling, capacidades de agente, visión ni modos de razonamiento; su alcance es exclusivamente ASR y alineación.

## Casos de uso

- Subtitulado y transcripción con marcas temporales a nivel de palabra: el modelo aporta log-probabilidades por letra para que el alineador asigne a cada palabra de una transcripción literal devanagari su inicio y fin con un error medio en torno a 25 ms.
- Anonimización y edición quirúrgica de audio: con fronteras de palabra precisas se pueden silenciar, recortar o reemplazar palabras concretas (por ejemplo, nombres propios) sin cortar sílabas, algo crítico en grabaciones conversacionales.
- Generación de conjuntos de datos para TTS y ASR: alineaciones a nivel de palabra sobre conversaciones reales permiten construir corpus con marcas temporales para entrenar modelos de síntesis o reconocimiento en hindi.
- Control de calidad en corregir transcripciones humanas: las marcas de inicio y fin permiten que un revisor verifique cada palabra sobre la onda de audio y detecte omisiones o sustituciones en transcripciones literales.
- Análisis de fluidez y habla espontánea: la clasificación de muletillas, repeticiones y fragmentos con sus duraciones permite medir tartamudeo, vacilaciones y falsos arranques en estudios de lingüística o de evaluación de locutores.
- Búsqueda y navegación por contenido de audio: indexar conversaciones largas por palabra con marcas temporales permite saltar a la frase o término buscado en grabaciones de horas (el pipeline procesa clips de 15 y 12 horas).
- Integración en un pipeline de generación de datos: el propio autor lo usa como componente del pipeline de datos de Syrinx-3B (`data_pipeline/models/`), de modo que sirve como ejemplo reproducible de alineación masiva.

## Benchmarks y rendimiento

Los datos publicados se refieren al alineador completo (VerbaAlign-Hindi), del que este modelo es un componente, no a métricas aisladas de ASR.

| Metrica | Resultado |
|---|---|
| Error medio de frontera en 100 clips cronometrados por humanos (1.423 palabras) | 25,11 ms |
| Desacuerdo entre los dos anotadores humanos | 27,0 ms |
| Fronteras dentro de 50 ms | 88,1 % |
| Error en 50 clips gold reservados (frente a un anotador) | 27,0 a 27,6 ms |
| Desacuerdo entre anotadores en los clips reservados | 28,6 ms |
| Sustituir el votante base vakyansh por este modelo (error reservado) | 24,91 ms a 24,40 ms (diferencia emparejada de -1,03 ms, intervalo del 95 %: -1,81 a -0,37) |
| Comparación con siete alineadores en datos cronometrados por humanos | Menor error; el siguiente mejor, Scicom Whisper-Large-V3, 37,81 ms |
| Evaluacion sin referencias en 5.117 clips conversacionales (15 horas) | Nunca más de un 6 % por detrás del mejor modelo en ninguna metrica sin referencias; los demás modelos quedan entre un 7,6 % y un 22,7 % por detrás en al menos una |

No se han publicado resultados de benchmarks de ASR aislado (WER, MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa (float32): aproximadamente 0,4 GB para los pesos (378 MB), más memoria de activaciones en función de la duración del audio; para clips de decenas de segundos el consumo total permanece muy por debajo de 2 GB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de memoria libre es suficiente para el modelo; el cuello de botella real del pipeline es el modelo Whisper-Large-V3 empleado como otro votante, que sí requiere GPU de gama alta (A100, H100 o GPU consumer de 24 GB como la RTX 4090).
- Cabe holgadamente en GPU consumer de gama media y baja; incluso podría ejecutarse en CPU para clips cortos, aunque el coste de la programación dinámica sobre clips largos se beneficia de GPU.
- Opciones de despliegue: transformers (indicado en las etiquetas del repositorio), y en general los formatos compatibles con Wav2Vec2 CTC (ONNX, CTranslate2) o cuantizaciones GGUF vía llama.cpp; no se publican recetas específicas de despliegue.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento en alineación | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| l0c4lh0s7/hindi-conversational-ctc | 94 M | audio 16 kHz mono, fotograma cada 20 ms | 25,11 ms de error medio de frontera como parte del alineador (mejor de siete) | MIT | Código y model card publicados; pesos no publicados |
| Scicom-intl/Where-Words-Begin-and-End-Whisper-Large-V3 | no disponible | 1.501 ranuras de 20 ms | 37,81 ms como alineador | no disponible | Pesos en Hugging Face |
| Harveenchadha/vakyansh-wav2vec2-hindi-him-4200 (modelo base) | no disponible | audio 16 kHz mono | Votante base; error reservado de 24,91 ms frente a 24,40 ms al sustituirlo por este modelo | no disponible | Pesos en Hugging Face |
| ai4bharat/indicwav2vec-hindi | no disponible | audio 16 kHz mono | Segundo votante CTC del alineador con peso 0,25 | no disponible | Pesos en Hugging Face |

No se dispone de datos comparativos directos de WER ni de otros modelos ASR en hindi en la información proporcionada.

## Limitaciones y advertencias

- Los pesos no están publicados en el repositorio: el código y la model card sí lo están, pero los fragmentos que cargan el modelo necesitan pesos que no son públicos. No es utilizable directamente tal como está.
- Uso previsto: alineación forzada sobre transcripciones literales en devanagari, no transcripción libre ni reconocimiento de voz general. Fuera de ese contexto no hay garantías de calidad.
- Depende de una transcripción previa correcta; errores en la transcripción de entrada no se corrigen.
- Dominio restringido a unos 15 horas de hindi conversacional privado; el rendimiento en otros registros (hindi formal, acentos regionales u otros idiomas) no está documentado.
- Solo soporta hindi (hi) y no otras lenguas indias pese a estar construido sobre un modelo indic.
- Riesgo de sesgos asociado a los datos de entrenamiento privados, sin documentación en la información disponible.
- Riesgo de alucinación en el sentido de asignación errónea de fronteras en audio ruidoso, solapamiento de hablantes o transcripciones muy desalineadas; el alineador mitiga solapamientos por construcción, pero no errores de contenido.
- Licencia MIT, permisiva para uso comercial, pero su uso en producción requiere disponer de los pesos, que no son públicos en la información disponible.
- El error del sistema completo depende también de los otros componentes del pipeline (Whisper-Large-V3, Silero VAD, indicwav2vec) y de los umbrales de segmentación de clips largos (30 s, 67 palabras, 440 tokens de Scicom, silencios de 200 ms).

## Enlaces

- Repositorio del modelo: https://huggingface.co/l0c4lh0s7/hindi-conversational-ctc
- Modelo base: https://huggingface.co/Harveenchadha/vakyansh-wav2vec2-hindi-him-4200
- Proyecto asociado Syrinx-3B: https://huggingface.co/l0c4lh0s7/syrinx-3B
- Modelo Scicom Whisper-Large-V3 de fronteras: https://huggingface.co/Scicom-intl/Where-Words-Begin-and-End-Whisper-Large-V3
- Modelo ai4bharat/indicwav2vec-hindi: https://huggingface.co/ai4bharat/indicwav2vec-hindi
- Detector de voz Silero VAD: https://github.com/snakers4/silero-vad
