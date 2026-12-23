# cryptic-mortal/hindi-conversational-ctc

## Resumen

`hindi-conversational-ctc` es un modelo de reconocimiento automático del habla (ASR) en hindi basado en `Wav2Vec2ForCTC`, desarrollado por el usuario de Hugging Face `cryptic-mortal` como componente del alineador forzado de palabras **VerbaAlign-Hindi** (nombre interno `figal_vak_mk_plain`), empleado en el pipeline de datos de Syrinx-3B (Inter IIT Tech Meet 15.0, Sarvam). Se obtiene por ajuste fino del modelo `Harveenchadha/vakyansh-wav2vec2-hindi-him-4200` sobre aproximadamente 15 horas de hindi conversacional en el que las muletillas se transcriben como palabras en devanagari.

Su función no es transcribir de forma generalista, sino aportar evidencia a nivel de letra para asignar a cada palabra de una transcripción literal (verbatim) un tiempo de inicio y de fin, incluyendo palabras repetidas, fragmentos de tartamudeo, muletillas (अह, उम्म) y palabras en inglés escritas en devanagari. Con 94,4 millones de parámetros y una salida de una trama cada 20 ms, se combina con otros modelos en una decodificación conjunta de fronteras.

Es relevante porque reporta un error medio de frontera de 25,11 ms sobre 100 clips cronometrados por humanos (1.423 palabras), por debajo de la discrepancia entre los propios anotadores humanos (27,0 ms), y mejora al votante base de vakyansh en el conjunto de validación (de 24,91 a 24,40 ms). Advertencia importante: **los pesos no están publicados en el repositorio**; solo se publican el código y esta model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `Wav2Vec2ForCTC` sobre wav2vec2-base (codificador convolucional de características de 7 capas, 12 capas transformer, dimensión oculta 768, 12 cabezas de atención) |
| Parametros totales | 94.423.235 (94 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible; entrada de audio a 16 kHz mono, una trama de salida cada 20 ms; clips de más de 30 s, 67 palabras o 440 tokens de Scicom se trocean en pausas de al menos 200 ms |
| Tipos de cuantizacion | no disponible (los pesos se describen en float32, 378 MB) |
| Idiomas soportados | hindi (`hi`) |
| Licencia | MIT |
| Formato de pesos | no disponible (los pesos no están publicados en el repositorio; tamaño del repo 0.0 GB) |

## Arquitectura y entrenamiento

El modelo es un `Wav2Vec2ForCTC` derivado de `Harveenchadha/vakyansh-wav2vec2-hindi-him-4200`. El vocabulario tiene 67 símbolos: letras devanagari, el separador de palabra `|` y el token en blanco `<s>` (id 0). La entrada es audio mono a 16 kHz y la salida es una trama por cada 20 ms. La capa CTC produce log-probabilidades por letra, que el alineador consume como evidencia.

El ajuste fino se realizó sobre unas 15 horas de hindi conversacional privado con las muletillas transcritas como palabras devanagari. Solo se actualizaron las cuatro capas transformer superiores (8 a 11), la normalización final y la cabeza CTC; el codificador de características y las capas 0 a 7 permanecieron congeladas. No se informa del número de tokens de entrenamiento ni de si hubo RLHF o DPO.

Dentro de VerbaAlign-Hindi, este modelo actúa como segundo votante CTC (peso 1,0) junto a `ai4bharat/indicwav2vec-hindi` (peso 0,25), el modelo de timestamps `Scicom-intl/Where-Words-Begin-and-End-Whisper-Large-V3` y Silero VAD. La decodificación conjunta es un programa dinámico exacto de izquierda a derecha sobre el patrón `[pausa] palabra [pausa] palabra ...`, de modo que las cajas no pueden solaparse, reordenarse ni tener longitud cero. Una segunda etapa de refinado mueve cada frontera sobre 41 candidatos cada 5 ms (dentro de un margen de 100 ms) mediante un modelo de logit condicional con 15 características y cinco tipos de frontera. Los tokens se clasifican por su texto en palabra, muletilla (16 grafías, con अह y उम्म en primer lugar), fragmento (3 caracteres o menos al inicio de la siguiente palabra distinta, limitado a 500 ms) y repetición (igual al token anterior, sin coste de pausa).

## Capacidades

- Reconocimiento de voz en hindi a nivel de letra mediante CTC, con salida de una trama cada 20 ms.
- Alineación forzada de palabras y marcas de tiempo por palabra sobre transcripciones literales en devanagari.
- Manejo explícito de muletillas (अह, उम्म), repeticiones, tartamudeos y palabras en inglés escritas en devanagari.
- Evidencia para decodificación conjunta de fronteras con otros modelos CTC y de timestamps.
- Clasificación de tokens por clase (palabra, muletilla, fragmento, repetición) con priors de duración log-normales por clase.
- Procesado de clips largos mediante troceado en pausas y costura con 20 tokens de contexto solapado.
- No dispone de tool calling, function calling, modo de razonamiento ni capacidades de visión o audio más allá del ASR.

## Casos de uso

- Subtitulado y sincronización de vídeo en hindi: el modelo aporta las log-probabilidades por letra necesarias para asignar a cada palabra de una transcripción un inicio y un fin, lo que permite generar subtítulos con marcas de tiempo ajustadas a nivel de palabra.
- Anotación de corpus conversacionales: al estar ajustado sobre hindi con muletillas transcritas como palabras, sirve para alinear grabaciones de entrevistas o llamadas donde aparecen repeticiones y falsos arranques, casos que los alineadores entrenados con texto limpio suelen desalinear.
- Evaluación de calidad de ASR: las marcas de tiempo por palabra permiten comparar transcripciones de distintos sistemas contra el audio y detectar palabras mal situadas o ausentes.
- Construcción de datasets para entrenamiento de modelos de voz: el pipeline de Syrinx-3B lo usa como parte del procesado de datos para etiquetar tiempos de palabra en horas de audio antes de entrenar modelos posteriores.
- Análisis de tartamudeo y disfluencias en logopedia o investigación lingüística: la clasificación de fragmentos y repeticiones con límites de duración (fragmentos limitados a 500 ms) facilita localizar y medir estos fenómenos en grabaciones reales.
- Segmentación de audio para búsqueda y recuperación: con fronteras por palabra se pueden indexar fragmentos de audio por término y recuperar el instante exacto en que se pronuncia una palabra en un archivo largo.
- Verificación de alineación en producción: el modelo se integra como votante CTC con peso 1,0 en la decodificación conjunta, de modo que su salida se usa para contrastar y refinar las fronteras propuestas por el modelo de timestamps de Whisper.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| Error medio de frontera (100 clips cronometrados por humanos, 1.423 palabras) | 25,11 ms |
| Discrepancia entre los dos anotadores humanos | 27,0 ms |
| Fronteras dentro de 50 ms | 88,1 % |
| Error en 50 clips gold de validación (alineador) | 27,0 a 27,6 ms, frente a 28,6 ms entre anotadores |
| Efecto de sustituir el votante base vakyansh por este modelo | de 24,91 a 24,40 ms (diferencia pareada -1,03 ms, intervalo del 95 % de -1,81 a -0,37) |
| Comparación con Scicom Whisper-Large-V3 | 37,81 ms para Scicom frente a 25,11 ms de este alineador |
| 5.117 clips conversacionales (15 horas), métricas sin referencia | nunca más de un 6 % por detrás del mejor modelo; el resto de modelos queda entre un 7,6 % y un 22,7 % por detrás en al menos una métrica |

No se han publicado resultados de benchmarks estándar de ASR (WER en Common Voice, FLEURS u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 94,4 M de parámetros en float32 (378 MB de pesos) el modelo cabe holgadamente en cualquier GPU de consumo.
- GPU recomendadas: no se especifican; por tamaño, cualquier GPU con al menos 1-2 GB de VRAM libre es suficiente para el modelo en solitario.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU consumer moderna; no se dan modelos concretos.
- Opciones de despliegue: la model card indica `transformers` como librería; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.
- Nota: los pesos no están publicados, por lo que no es posible ejecutar el modelo tal cual; solo se distribuye el código de entrenamiento en `code/`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento en alineación | Licencia | Disponibilidad de pesos |
|---|---|---|---|---|---|
| `cryptic-mortal/hindi-conversational-ctc` | 94 M | audio 16 kHz, trama de 20 ms | 25,11 ms de error medio de frontera (100 clips humanos) | MIT | No publicados |
| `Harveenchadha/vakyansh-wav2vec2-hindi-him-4200` | no disponible | audio 16 kHz | 24,91 ms como votante base en el conjunto de validación del alineador | no disponible | Públicos |
| `ai4bharat/indicwav2vec-hindi` | no disponible | audio 16 kHz | votante CTC con peso 0,25 en el alineador | no disponible | Públicos |
| `Scicom-intl/Where-Words-Begin-and-End-Whisper-Large-V3` | no disponible | 1.501 ranuras de 20 ms | 37,81 ms de error medio de frontera | no disponible | Públicos |

## Limitaciones y advertencias

- Los pesos no están publicados en el repositorio: el modelo no se puede cargar ni evaluar directamente, solo se ofrece el código de entrenamiento.
- El modelo está entrenado únicamente para hindi y sobre unas 15 horas de audio conversacional privado; su comportamiento fuera de ese dominio no está documentado.
- No se han publicado métricas estándar de ASR (WER), por lo que no se puede evaluar su calidad como transcriptor general.
- El ajuste fino congela el codificador de características y las capas 0 a 7, lo que limita la adaptación de las representaciones de bajo nivel.
- El rendimiento se reporta dentro de un pipeline complejo (VerbaAlign-Hindi) que combina varios modelos; las cifras de 25,11 ms corresponden al alineador completo, no al modelo aislado.
- Los clips largos se trocean en pausas de al menos 200 ms, lo que puede afectar a grabaciones sin silencios claros.
- La clasificación de fragmentos se limita a tokens de 3 caracteres o menos y a 500 ms de duración, por lo que tartamudeos más largos pueden no clasificarse correctamente.
- La licencia MIT permite uso comercial, pero al no haber pesos públicos la restricción práctica es la ausencia de artefactos descargables.
- No se documentan sesgos ni riesgos de alucinación específicos más allá de los propios de un modelo CTC de ASR.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cryptic-mortal/hindi-conversational-ctc
- Modelo base: https://huggingface.co/Harveenchadha/vakyansh-wav2vec2-hindi-him-4200
- Syrinx-3B: https://huggingface.co/cryptic-mortal/syrinx-3B
- Modelo de timestamps de Whisper: https://huggingface.co/Scicom-intl/Where-Words-Begin-and-End-Whisper-Large-V3
- indicwav2vec-hindi: https://huggingface.co/ai4bharat/indicwav2vec-hindi
- Silero VAD: https://github.com/snakers4/silero-vad
