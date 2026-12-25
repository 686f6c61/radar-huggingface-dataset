# l0c4lh0s7/hindi-conversational-ctc

## Resumen

hindi-conversational-ctc es un modelo de reconocimiento automático del habla (ASR) y alineamiento forzado de palabras para hindi conversacional, desarrollado por el usuario l0c4lh0s7 sobre el modelo base Harveenchadha/vakyansh-wav2vec2-hindi-him-4200. Se trata de un `Wav2Vec2ForCTC` de 94 millones de parámetros, afinado con unas 15 horas de hindi conversacional privado en el que las muletillas se transcriben como palabras en devanagari. Su propósito es servir como votante CTC a nivel de letra dentro de VerbaAlign-Hindi, un alineador forzado a nivel de palabra que asigna a cada palabra de una transcripción literal un tiempo de inicio y fin.

La relevancia del modelo reside en que los alineadores habituales fallan con habla conversacional real: repeticiones, tartamudeos, fragmentos y muletillas (अह, उम्म), además de palabras en inglés escritas en devanagari. Este modelo aporta evidencia acústica de letras para esos casos y, combinado con otros votantes (indicwav2vec, Whisper con marcas temporales y Silero VAD), consigue un error medio de frontera de 25,11 ms sobre 100 clips cronometrados manualmente, por debajo de la discrepancia entre dos anotadores humanos (27,0 ms).

Un dato crítico: el repositorio solo publica código de entrenamiento y esta ficha, no los pesos. Cualquier fragmento de código que cargue el modelo requiere unos pesos que no son públicos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Wav2Vec2ForCTC sobre wav2vec2-base (codificador convolucional de 7 capas, 12 capas transformer, tamaño oculto 768, 12 cabezas de atención) |
| Parámetros totales | 94.423.235 |
| Parámetros activos | No es MoE, no aplica |
| Longitud de contexto | No disponible como ventana de contexto fija; la inferencia es sobre audio a 16 kHz y una trama de salida cada 20 ms. Los clips de más de 30 s, 67 palabras o 440 tokens de Scicom se trocean en el alineador |
| Tipos de cuantización | No se han publicado variantes cuantizadas; los pesos publicados en la documentación están en float32 (378 MB) |
| Idiomas soportados | Hindi (hi) |
| Licencia | MIT |
| Formato de pesos | No disponible: los pesos no están publicados en el repositorio. Se indica formato transformers/Safetensors como biblioteca (`transformers`), pero no hay archivos de pesos |

Otros datos de la model card: vocabulario de 67 símbolos (letras devanagari, separador de palabra `|` y el token blank `<s>` con id 0); audio de entrada de 16 kHz mono; las partes afinadas son las 4 capas superiores del transformer (8 a 11), la normalización final y la cabeza CTC, mientras el codificador convolucional y las capas 0 a 7 permanecen congelados.

## Arquitectura y entrenamiento

El modelo es un `Wav2Vec2ForCTC` estándar: un codificador convolucional de 7 capas extrae representaciones del audio a 16 kHz, seguido de 12 capas transformer (768 de dimensión y 12 cabezas) y una cabeza de clasificación CTC sobre un vocabulario de 67 símbolos. La salida es una distribución de probabilidad por palabra CTC, con una trama cada 20 ms de audio, lo que permite derivar probabilidades de letra y fronteras de palabra.

El entrenamiento parte de Harveenchadha/vakyansh-wav2vec2-hindi-him-4200 y consiste en un ajuste fino sobre unas 15 horas de hindi conversacional privado, con las muletillas escritas como palabras en devanagari. Solo se desbloquean las capas transformer 8 a 11, la normalización final y la cabeza CTC; el resto queda congelado. No se indica en la información disponible si hubo RLHF o DPO, ni la composición detallada del dataset, ni el número de tokens procesados. Dentro del alineador VerbaAlign-Hindi, las probabilidades CTC de este modelo se combinan con las de ai4bharat/indicwav2vec-hindi (peso 0.25), un modelo Whisper-Large-V3 de marcas temporales de Scicom y un detector de voz Silero VAD.

## Capacidades

- Reconocimiento automático del habla en hindi conversacional a nivel de letra mediante CTC.
- Evidencia acústica específica para muletillas transcritas como palabras (16 grafías, con अह y उम्म como principales).
- Manejo de palabras repetidas, fragmentos de tartamudeo (3 caracteres o menos, con límite de 500 ms) y palabras en inglés escritas en devanagari.
- Alimentación de un alineador forzado a nivel de palabra que asigna a cada palabra una caja de inicio y fin.
- Decodificación conjunta de fronteras dentro del alineador: se combina con otro modelo CTC, un modelo de marcas temporales Whisper y un detector de voz, y todas las fronteras de un clip se decodifican a la vez mediante programación dinámica exacta de izquierda a derecha.
- Restriciones estructurales por construcción: una ruta exacta de izquierda a derecha por el clip, de modo que las cajas no pueden solaparse, reordenarse ni tener longitud cero.
- No tiene capacidades de generación de texto, razonamiento, código, tool calling, agentes ni visión: es un modelo exclusivamente de ASR y alineamiento.

## Casos de uso

- Subtitulado con marcas de tiempo a nivel de palabra en vídeo conversacional en hindi: el modelo aporta la evidencia de letras al alineador para colocar cada palabra dentro de 25 ms de media, lo que permite karaokes, búsqueda por frase y resaltado sincronizado.
- Anotación de corpus para entrenamiento de ASR: dado un audio y su transcripción literal, se generan cajas por palabra que sirven de pseudoetiquetas para modelos de reconocimiento o de detección de habla.
- Auditoría de grabaciones de atención al cliente: con transcripciones verbatim de llamadas en hindi, se localizan muletillas, repeticiones y fragmentos para análisis de calidad y de carga cognitiva del agente.
- Investigación en disfluencias y tartamudeo: la model card describe pruebas con conjuntos sintéticos de muletillas, tartamudeo y ruido, y comprobaciones de escucha en Praat, lo que encaja con estudios fonéticos que requieren fronteras precisas en fragmentos de palabra.
- Alineamiento de audiolibros o locuciones en hindi: sobre clips largos se trocea en silencios de al menos 200 ms, se alinea en piezas con 20 tokens de contexto solapado y se vuelve a unir, útil para generar audiolibros con sincronía a nivel de palabra.
- Evaluación de modelos ASR sin referencias: el alineador se ha evaluado con métricas libres de referencia sobre 5.117 clips conversacionales (15 horas), por lo que puede usarse para comparar salidas de distintos ASR en hindi real.
- Preparación de datos para conjuntos de habla multiturno o diálogo: al clasificar cada token en palabra, muletilla, fragmento o repetición, se pueden filtrar o etiquetar disfluencias antes de entrenar otros modelos.

## Benchmarks y rendimiento

Resultados publicados en la model card (error medio de frontera, en milisegundos, sobre clips cronometrados manualmente):

| Evaluación | Resultado |
|---|---|
| Error medio de frontera en 100 clips humanos (1.423 palabras) | 25,11 ms |
| Discrepancia entre dos anotadores humanos | 27,0 ms |
| Fronteras a menos de 50 ms | 88,1 % |
| 50 clips gold reservados: distancia a un solo anotador | 27,0 a 27,6 ms (los anotadores entre sí: 28,6 ms) |
| Sustitución del votante base vakyansh por este modelo | 24,91 a 24,40 ms (diferencia pareada de -1,03 ms, intervalo del 95 % de -1,81 a -0,37) |
| Comparación con Scicom Whisper-Large-V3 (segundo mejor) | 37,81 ms frente a 25,11 ms |
| 5.117 clips conversacionales (15 horas), métricas sin referencia | Nunca más de un 6 % por detrás del mejor modelo; el resto de modelos queda entre un 7,6 % y un 22,7 % por debajo en al menos una métrica |

No se han publicado resultados de benchmarks estándar tipo MMLU, HumanEval o GSM8K, que no aplican a un modelo CTC de alineamiento.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Con 94.423.235 parámetros en float32 (378 MB de pesos), el modelo cabe holgadamente en cualquier GPU de consumo; en fp16 ocuparía aproximadamente la mitad.
- GPU recomendadas: no se especifican en la documentación. Por tamaño, cualquier GPU con 1 GB o más de VRAM debería servir; el modelo está pensado para ejecutarse en GPU dentro del pipeline del alineador (la etapa de evidencia está marcada como GPU).
- Cabe en GPU de consumo: sí, por tamaño de parámetros; no hay pruebas publicadas de latencia en modelos concretos como RTX 4090, A100 o H100.
- Opciones de despliegue: compatible con `transformers` (según la biblioteca declarada); no se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a un modelo CTC de ASR en su forma habitual.
- Latencia y rendimiento: no disponible. El modelo produce una trama de salida cada 20 ms de audio, lo que fija la granularidad temporal, pero no hay cifras de throughput (audio por segundo) publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Uso principal | Rendimiento relevante | Licencia | Disponibilidad de pesos |
|---|---|---|---|---|---|
| hindi-conversational-ctc | 94 M | Votante CTC para alineamiento en hindi conversacional | Error de frontera de 25,11 ms | MIT | No publicados en el repositorio |
| Harveenchadha/vakyansh-wav2vec2-hindi-him-4200 | No disponible en la información | Base ASR en hindi | Base del ajuste fino; reemplazarlo mejora el error de 24,91 a 24,40 ms | No disponible en la información | Disponible según la model card |
| ai4bharat/indicwav2vec-hindi | No disponible en la información | Votante CTC en el mismo alineador (peso 0.25) | Mejor modelo de la comparativa según la model card a partir de este modelo | No disponible en la información | Disponible según la model card |
| Scicom-intl/Where-Words-Begin-and-End-Whisper-Large-V3 | No disponible en la información | Modelo de marcas temporales de inicio y fin de palabra | 37,81 ms de error de frontera, segundo mejor | No disponible en la información | Disponible según la model card |

## Limitaciones y advertencias

- Pesos no públicos: el repositorio solo contiene código y model card. No se puede ejecutar el modelo sin una versión externa no publicada; los fragmentos de la card que cargan `cryptic-mortal/hindi-conversational-ctc` fallan por ausencia de pesos.
- Un solo idioma: hindi (hi). No hay soporte declarado para otras lenguas indias ni para inglés más allá de palabras inglesas escritas en devanagari dentro de transcripciones hindi.
- Datos de entrenamiento privados: las aproximadamente 15 horas de hindi conversacional no son públicas, por lo que no se pueden reproducir el entrenamiento ni auditar sesgos del dataset.
- No es un generador: no sirve para transcripción libre; necesita una transcripción previa para el alineamiento forzado y no produce texto por sí solo.
- Contexto de clip limitado en la práctica: los clips de más de 30 s, 67 palabras o 440 tokens de Scicom se trocean en silencios de al menos 200 ms, y silencios más cortos pueden degradar la alineación en discurso muy denso.
- Fragmentos de tartamudeo acotados a 500 ms y fragmentos de 3 caracteres o menos, lo que puede no cubrir repeticiones más largas.
- Riesgo de alucinación: no aplica al no generar texto, pero sí hay riesgo de mal alineamiento en audio con ruido o acento fuera de distribución; la card solo reporta pruebas con ruido sintético.
- Licencia MIT sin restricciones comerciales declaradas, pero sujeta a que los pesos existen en una versión no pública, lo que impide evaluar el cumplimiento de los términos de los modelos base (vakyansh, indicwav2vec, Whisper) en el pipeline.
- El rendimiento está medido integrado en el alineador; el número de 25,11 ms no es el de este modelo aislado, sino del alineador completo.

## Enlaces

- [Repositorio en Hugging Face](https://huggingface.co/l0c4lh0s7/hindi-conversational-ctc)
- [Modelo base Harveenchadha/vakyansh-wav2vec2-hindi-him-4200](https://huggingface.co/Harveenchadha/vakyansh-wav2vec2-hindi-him-4200)
- [Pipeline Syrinx-3B](https://huggingface.co/cryptic-mortal/syrinx-3B)
- [Modelo de marcas temporales Scicom Whisper-Large-V3](https://huggingface.co/Scicom-intl/Where-Words-Begin-and-End-Whisper-Large-V3)
- [ai4bharat/indicwav2vec-hindi](https://huggingface.co/ai4bharat/indicwav2vec-hindi)
- [Silero VAD](https://github.com/snakers4/silero-vad)
