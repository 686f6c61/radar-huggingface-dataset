# bekhruzsuleyman/alethic-newborn-tts-30m

## Resumen

Alethic Newborn TTS es un modelo de síntesis de voz (text-to-speech) para uzbeko, desarrollado desde cero por Bekhruz Suleyman como parte del proyecto Alethic. El nombre del repositorio indica 30M, pero el modelo construido tiene 37.780.224 parámetros. Está diseñado como un sistema pequeño de conversión de texto a audio condicionado por un clip de referencia de voz y su transcripción, lo que lo sitúa en la categoría de modelos de clonación de voz ligera.

El modelo combina un codificador de texto con 4 capas bidireccionales, un decodificador de audio con 8 capas causales y atención cruzada, y el códec de audio Mimi a 24 kHz (12,5 frames/s, 16 codebooks de 2.048 entradas con patrón de retardo). El tokenizador de texto es SentencePiece Unigram con 8.192 piezas. Los límites operativos son de 256 tokens de texto, 512 frames de audio y hasta 10 segundos de clip de referencia.

Su relevancia actual es limitada: el repositorio no contiene pesos, el modelo no se ha publicado y, según el propio autor, se trata de una ejecución de investigación, no de una voz utilizable. Los resultados de validación están muy lejos de la calidad de voz natural (CER del 33,04 % frente al 1,54 % de grabaciones reales), y el autor ha señalado que ahora trabaja en el ajuste fino de Chatterbox para uzbeko.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Codificador de texto (4 capas bidireccionales) + decodificador de audio (8 capas causales con atención cruzada); ancho d = 384, 6 cabezas, 2 KV heads, SwiGLU 1.024, RoPE, RMSNorm |
| Parámetros totales | 37.780.224 |
| Parámetros activos | No disponible (no es MoE) |
| Longitud de contexto | 256 tokens de texto; 512 frames de audio; clip de referencia de hasta 10 s |
| Tipos de cuantización | No disponible |
| Idiomas soportados | Uzbeko (uz) únicamente |
| Licencia | MIT |
| Formato de pesos | No disponible (el repositorio no contiene pesos) |

## Arquitectura y entrenamiento

La arquitectura es un sistema seq2seq para TTS con codificador bidireccional de texto y decodificador causal de audio con atención cruzada. El codificador de texto usa 4 capas bidireccionales con ancho d = 384, 6 cabezas de atención y 2 KV heads, con SwiGLU de dimensión 1.024, RoPE y RMSNorm. El decodificador de audio tiene 8 capas causales con atención cruzada. El audio se representa mediante el códec Mimi a 24 kHz, con 12,5 frames por segundo, 16 codebooks de 2.048 entradas y patrón de retardo. El tokenizador de texto es SentencePiece Unigram con 8.192 piezas. El modelo siempre genera habla a partir de un clip de referencia de voz y su transcripción.

El entrenamiento se realizó con dos versiones: v0 partió de cero y v0.2 partió de los pesos de v0. Ambas se entrenaron 10.000 pasos (v0.2 con mejor resultado en el paso 9.000), con 555,05M y 560,03M tokens de audio objetivo respectivamente. Se usó AdamW (0,9, 0,95), weight decay 0,1, recorte de gradiente 1,0, bf16 y schedule coseno, con tasas de aprendizaje pico de 1e-3 y 6e-4. v0 se entrenó en 1× H200 durante 2.732 s y v0.2 en 1× H100 durante 2.099 s. Las ponderaciones de pérdida por codebook cambiaron de todas a 1 en v0 a 8, 3, 2, 2, 1×4 y 0,5×8 en v0.2. La pérdida de validación sumada de los 16 codebooks bajó de 85,0612 a 84,8512.

Los datos proceden de tres conjuntos públicos de voz en uzbeko filtrados de 931,28 horas a 269,40 horas: Uzbek Speech Corpus (CC BY 4.0, 104,91 h brutas, 64,64 h retenidas), Common Voice 22.0 uzbeko (CC0 1.0, 230,15 h brutas, 47,24 h retenidas) y UzbekVoice Filtered (Apache 2.0 en el espejo, 596,22 h brutas, 157,52 h retenidas). El filtrado incluyó normalización de texto, límites de longitud y velocidad de habla, corte de calidad de audio (25 % inferior por fuente), comprobación ASR (se descartó CER superior al 12 % con whisper-medium-uzbek), límite de 60 minutos por hablante y particiones sin hablantes ni frases compartidas. El conjunto de entrenamiento tiene 238.451 clips, 256,75 horas y 4.825 hablantes; validación tiene 5.967 clips y test 6.038 clips.

## Capacidades

- Generación de voz en uzbeko a partir de texto, condicionada por un clip de referencia y su transcripción.
- Salida de audio a 24 kHz mediante el códec Mimi.
- No se ha documentado soporte de tool calling, function calling ni comportamiento de agentes.
- No se ha documentado capacidad multilingüe: el modelo es exclusivamente para uzbeko.
- Las etiquetas de sonido como `[laugh]` tienen IDs de token, pero el limpiador de texto las elimina, por lo que no funcionan.
- No se ha documentado modo de razonamiento, visión, audio de entrada ni otras capacidades especiales.

## Casos de uso

- Investigación en TTS de bajos recursos: el modelo sirve como referencia experimental para entrenar codificadores de texto y decodificadores de audio pequeños sobre el códec Mimi en un idioma con pocos datos públicos.
- Estudio de pérdida ponderada por codebook: las versiones v0 y v0.2 permiten analizar el efecto de ponderar las pérdidas de los 16 codebooks con distintos pesos, aunque el autor indica que no puede aislar qué cambio ayudó más.
- Reproducción de experimentos de entrenamiento: la documentación detalla pasos, tokens objetivo, hiperparámetros y tiempos en H200/H100, lo que permite replicar el protocolo en un entorno de investigación con un solo GPU.
- Evaluación de metodologías de filtrado de datos: el pipeline de filtrado (normalización, límites de velocidad, corte de calidad, comprobación ASR con whisper-medium-uzbek, límite por hablante) puede reutilizarse para curar corpus de voz en otros idiomas de bajos recursos.
- Referencia de particionado sin fuga de datos: el esquema de splits sin hablantes ni frases compartidas entre entrenamiento, validación y test es directamente aplicable a proyectos de TTS con hablantes reales.
- Línea base negativa para comparativas: el CER del 33,04 % de v0.2 frente al 1,54 % de grabaciones reales sirve como cota inferior al evaluar modelos posteriores (como el ajuste de Chatterbox que el autor está explorando).
- No se recomienda su uso en aplicaciones de producción: el repositorio no contiene pesos y el propio autor lo describe como una ejecución de investigación, no una voz utilizable.

## Benchmarks y rendimiento

Evaluación con 100 hablantes retenidos, una frase por hablante y siempre con clip de referencia.

| Métrica | v0 | v0.2 |
|---|---|---|
| CER (micro) | 57,41 % | 33,04 % |
| CER de las grabaciones reales | 1,54 % | 1,54 % |
| Generaciones que no se detuvieron | 1 de 100 | 10 de 100 |

El autor señala que v0.2 es mucho más inteligible que v0 pero sigue lejos del habla real (33,04 % frente a 1,54 %). La mejora de v0 a v0.2 mezcla tres cambios (nuevas ponderaciones de codebook, menor temperatura del primer codebook y 10.000 pasos adicionales) y no se puede atribuir a uno en concreto. v0.2 también se ejecuta sin detenerse con más frecuencia. Se midió similitud de hablante, pero sin línea base de otro hablante, por lo que no se presenta como resultado. No se realizó prueba de escucha humana.

Además, se intentó una versión de 120M (119.600.640 parámetros): la primera ejecución sobreajustó, con pérdida de entrenamiento de 80,79 y de validación de 88,54 en el paso 10.000; las ejecuciones posteriores con dropout no tienen resultados.

## Requisitos de hardware

- El repositorio no contiene pesos, por lo que no hay inferencia posible con este modelo en su estado actual.
- Entrenamiento documentado: 1× H200 (v0, 2.732 s) y 1× H100 (v0.2, 2.099 s) para 10.000 pasos con bf16.
- VRAM estimada para inferencia: no disponible (sin pesos publicados).
- GPU recomendadas: no disponible; como referencia de entrenamiento se emplearon H200 y H100.
- Cabeza en GPU consumer: no disponible.
- Opciones de despliegue (vLLM, llama.cpp, Ollama, TGI): no disponibles para este modelo; no se documenta integración con ninguna.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de TTS para uzbeko ni datos de rendimiento de alternativas. El autor menciona que está trabajando en ajustar Chatterbox para uzbeko, pero sin resultados todavía.

## Limitaciones y advertencias

- El repositorio no contiene pesos: el modelo no se ha publicado y no es utilizable.
- El propio autor lo describe como una ejecución de investigación, no como una voz utilizable.
- CER de 33,04 % en v0.2 frente al 1,54 % de grabaciones reales: la calidad queda lejos del habla natural.
- 10 de 100 generaciones en v0.2 no se detuvieron, un problema de estabilidad.
- Solo uzbeko, y requiere clip de referencia y transcripción; el habla sin referencia no se probó.
- Las etiquetas de sonido como `[laugh]` no funcionan porque el limpiador de texto las elimina.
- Las etiquetas de hablante son parcialmente estimadas, por lo que "hablantes retenidos" significa retenidos según esas etiquetas.
- Una sola ejecución de entrenamiento por versión.
- No se realizó prueba de escucha humana ni se validó la similitud de hablante con línea base.
- Sesgos y riesgo de alucinación: no se han documentado específicamente; el riesgo principal es la baja inteligibilidad.
- Licencia MIT, sin restricciones de uso comercial indicadas en la información disponible, pero irrelevante mientras no existan pesos.

## Enlaces

- Hugging Face: https://huggingface.co/bekhruzsuleyman/alethic-newborn-tts-30m
- Uzbek Speech Corpus: https://huggingface.co/datasets/murodbek/uzbek-speech-corpus
- UzbekVoice Filtered: https://huggingface.co/datasets/DavronSherbaev/uzbekvoice-filtered
- Common Voice 22.0 (uzbeko): no disponible como enlace directo en la información proporcionada
- Paper, blog, repositorio y demo: no disponibles en la información proporcionada
