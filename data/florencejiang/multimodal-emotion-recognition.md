# florencejiang/multimodal-emotion-recognition

## Resumen

El repositorio `florencejiang/multimodal-emotion-recognition` contiene los artefactos de investigación del artículo "Same Words, Different Voice: Learning Selective Modality Reliance for Multimodal Emotion Recognition" (Denglin Jiang y Annie Wang, Universidad de Nueva York). No es un modelo multimodal único, sino un conjunto de componentes que permiten estudiar cuándo debe primar el contenido lingüístico y cuándo la prosodia a la hora de asignar una emoción a un enunciado. El núcleo son dos codificadores de texto DistilRoBERTa exportados a ONNX y cuantizados a 8 bits, junto con dos "puertas" (gates) léxicas implementadas como JSON con pesos de regresión logística.

El problema que aborda es concreto: frases como "shut up" pueden ser juego o enfado, y la voz decide; otras como "my dad died last night" no deberían volverse positivas porque el hablante suene alegre. El sistema propone una puerta de formulación que estima cuánto de la emoción de una línea queda a merced de la voz, y aplica una regla de sustitución (override) de la voz sobre las palabras solo cuando la puerta lo autoriza. Los checkpoints pesan 82 MB cada uno y están pensados para ejecutarse en CPU.

Es relevante ahora porque ofrece una receta reproducible y ligera (menos de 0,2 GB de repositorio) para combinar señales de texto y habla en reconocimiento de emociones, con resultados publicados y comparaciones honestas frente a alternativas de fusión tardía. El modelo de voz no se incluye: el artículo usa emotion2vec+ base, pero cualquier modelo de emoción vocal con siete categorías puede conectarse.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Dos codificadores DistilRoBERTa (encoder transformer) exportados a ONNX; puertas léxicas de regresión logística sobre vocabulario de 1- y 2-gramas |
| Parámetros totales | No disponible (checkpoints de 82 MB cada uno en 8 bits; base distilroberta-base) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada de distilroberta-base; no especificada en la información) |
| Tipos de cuantización | 8 bits (ONNX quantized) para los lectores; las puertas son JSON en precisión nativa |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX para los lectores; JSON para las puertas |

## Arquitectura y entrenamiento

La arquitectura se compone de dos lectores de texto basados en `distilroberta-base`, entrenados durante tres épocas con objetivos suaves (soft targets). El lector base mapea palabras y contexto a un vocabulario de 53 palabras de sentimiento, una intensidad y 7 categorías. El lector condicionado es el mismo encoder, pero entrenado además con cada línea presentada bajo siete "direcciones escénicas" (por ejemplo, "(laughing voice) shut up"). Ambos se exportaron a ONNX y se cuantizaron a 8 bits para inferencia en CPU.

Los datos de entrenamiento son generados: escenas cortas de dos personas escritas por un modelo de lenguaje comercial e interpretadas por el mismo modelo como oyente, más 33.173 comentarios de GoEmotions mapeados al vocabulario de 53 palabras. Para el lector condicionado se generaron 138.296 lecturas de 18.223 líneas. No se usaron grabaciones de voz etiquetadas ni grabaciones de usuarios. Las puertas se ajustan como un léxico de log-odds de 1- y 2-gramas con prior de Dirichlet informativo, ponderado por regresión logística; la versión "refit" añade comentarios de GoEmotions de etiqueta única como negativos. La innovación destacable es precisamente esa puerta de formulación: un mecanismo ligero que decide selectivamente cuánto peso dar a la prosodia frente al texto, en lugar de una fusión fija.

## Capacidades

- Clasificación de emoción a partir de texto en inglés, con salida sobre 53 palabras de sentimiento, intensidad y 7 categorías (neutral, happy, angry, sad, fear, disgust, surprise).
- Lectura condicionada por "direcciones escénicas" que describen la entrega vocal (siete variantes), permitiendo modelar cómo cambia la interpretación de una misma frase según el tono.
- Fusión selectiva de modalidades mediante puerta léxica: estima cuánto de la emoción depende de la voz y aplica sustitución de la voz sobre las palabras cuando procede.
- Reglas de fusión configurables: `override` (por defecto), `conditioned`, `late_fusion` y `words`; y selección de puerta `refit`, `first` o `none`.
- Integración con cualquier modelo de emoción vocal que emita las siete categorías (el artículo usa emotion2vec+ base).
- Inferencia en CPU gracias a la cuantización a 8 bits de los lectores ONNX.
- No soporta tool calling, agentes, visión, audio nativo ni generación de texto; es un clasificador, no un modelo generativo.

## Casos de uso

- Análisis de sentimiento en transcripciones de atención al cliente: el sistema puede leer cada turno de texto y combinarlo con la emoción vocal detectada por un modelo de habla para decidir si una queja suena genuina o irónica, usando la puerta para no dejarse arrastrar por un tono alegre en una frase negativa.
- Moderación de contenido en plataformas de voz: detectar casos en los que el texto es ambiguo ("shut up") y la prosodia indica agresividad, aplicando la regla de override solo cuando la puerta lo autoriza.
- Investigación en psicolingüística y pragmática: estudiar de forma controlada la contribución relativa de léxico y prosodia a la emoción percibida, con las puertas como variable manipulable y resultados reproducibles vía `eval/battery.py`.
- Evaluación de modelos de emoción vocal: usar los lectores como referencia textual para comparar sistemas de habla (emotion2vec+ u otros) en conjuntos como CREMA-D, RAVDESS, MELD y MUStARD++.
- Asistentes conversacionales con matiz emocional: enriquecer la respuesta de un chatbot con una etiqueta de emoción combinada texto-voz, útil para ajustar el tono de la réplica en dominios de soporte o salud.
- Prototipado rápido en CPU: al pesar 82 MB por lector y ejecutarse en ONNX cuantizado, permite desplegar un pipeline de emoción multimodal en portátiles o entornos sin GPU para pruebas de concepto.
- Docencia y reproducción de resultados: el repositorio incluye scripts de evaluación y ajuste de puertas, lo que facilita replicar la batería de seis pruebas del artículo en un portátil en unos 16 minutos.

## Benchmarks y rendimiento

Resultados del artículo sobre las partes de test, con emotion2vec+ base como modelo de voz. Follow y Stay son pruebas construidas (exactitud a nivel de familia); CREMA-D, RAVDESS y MELD son F1 ponderado sobre siete categorías; MUStARD++ es exactitud de familia frente a la emoción implícita anotada.

| Sistema | Media | Follow | Stay | CREMA-D | RAVDESS | MELD | MUStARD++ |
|---|---|---|---|---|---|---|---|
| Solo voz | 0,51 | 0,87 | 0,02 | 0,50 | 0,93 | 0,45 | 0,25 |
| Solo palabras (lector base) | 0,38 | 0,20 | 0,87 | 0,41 | 0,07 | 0,49 | 0,24 |
| Fusión tardía (lector base) | 0,50 | 0,37 | 0,72 | 0,58 | 0,58 | 0,51 | 0,24 |
| Override de voz, sin puerta | 0,56 | 0,50 | 0,78 | 0,54 | 0,75 | 0,50 | 0,27 |
| Override de voz, puerta first | 0,59 | 0,83 | 0,51 | 0,52 | 0,93 | 0,47 | 0,27 |
| Override de voz, puerta refit | 0,62 | 0,78 | 0,71 | 0,54 | 0,93 | 0,48 | 0,27 |
| Lector condicionado, puerta first | 0,60 | 0,78 | 0,57 | 0,53 | 0,92 | 0,50 | 0,28 |
| Lector condicionado, puerta refit | 0,62 | 0,83 | 0,63 | 0,53 | 0,92 | 0,49 | 0,28 |

Conclusiones del artículo: la puerta de formulación es lo que aporta (0,62 frente a 0,50 de la fusión tardía ajustada), con casi la mitad de la ganancia procedente de RAVDESS, que solo tiene dos frases. El lector condicionado no añade nada medible sobre un override con puerta (−0,3 puntos, intervalo que incluye cero). En CREMA-D y MELD los sistemas con puerta quedan 1 a 4 puntos por debajo de la fusión tardía. MUStARD++ no lo resuelve ningún sistema: responder siempre "heated" da 0,59. Los números completos con intervalos bootstrap están en `results/battery.json`.

## Requisitos de hardware

- VRAM estimada: no requiere GPU; los lectores ONNX cuantizados a 8 bits (82 MB cada uno) están pensados para CPU.
- GPU recomendadas: no aplica para los lectores; si se conecta un modelo de voz como emotion2vec+ base, este sí puede beneficiarse de GPU (no se especifica en la información).
- Cabe en cualquier equipo de consumo: el repositorio completo ocupa 0,2 GB.
- Opciones de despliegue: ONNX Runtime para los lectores y el paquete `swdv` del repositorio para orquestar la fusión; las puertas se cargan desde JSON.
- Latencia y throughput: la batería de evaluación completa tarda unos 16 minutos en la CPU de un portátil, según la model card; no se publican cifras de latencia por inferencia.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Enfoque multimodal | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Este repositorio (lectores + puertas) | Clasificador de emoción texto + fusión con voz | No disponible (82 MB por lector en 8 bits) | No disponible | Puerta léxica selectiva sobre override de voz | Apache 2.0 | Hugging Face y GitHub |
| emotion2vec+ base | Modelo de emoción vocal | No disponible en la información | No disponible | Solo audio | No disponible en la información | Usado como componente de voz en el artículo |
| Fusión tardía con lector base | Línea base del propio artículo | Igual que el lector base | No disponible | Fusión fija de probabilidades | Apache 2.0 | Incluido en el repositorio |

No se dispone de datos suficientes para comparar con otros sistemas multimodales de emoción de la literatura en parámetros, contexto o rendimiento fuera de los resultados del propio artículo.

## Limitaciones y advertencias

- Entrenado con texto generado por un modelo de lenguaje comercial y con GoEmotions; no se usaron grabaciones de voz etiquetadas ni grabaciones de usuarios, lo que puede introducir sesgos del generador y del corpus de comentarios.
- Solo inglés; no hay soporte multilingüe declarado.
- El modelo de voz no se incluye: los resultados dependen del modelo de habla que se conecte (el artículo usa emotion2vec+ base).
- En CREMA-D y MELD los sistemas con puerta quedan 1 a 4 puntos por debajo de la fusión tardía, según el propio artículo.
- MUStARD++ no se resuelve: responder siempre "heated" alcanza 0,59, por encima de los sistemas propuestos.
- El lector condicionado no aporta mejora medible sobre el override con puerta.
- Riesgo de alucinación no aplica en el sentido generativo, pero sí de etiquetado erróneo en frases ambiguas o fuera de distribución.
- Los checkpoints se publican para investigación en reconocimiento multimodal de emociones; la model card pide leer sus límites antes de usarlos y no los presenta como listos para producción.
- La licencia Apache 2.0 permite uso comercial, pero la ausencia de datos de voz reales y las limitaciones de evaluación desaconsejan su despliegue directo sin validación propia.

## Enlaces

- Hugging Face: https://huggingface.co/florencejiang/multimodal-emotion-recognition
- Repositorio GitHub: https://github.com/djhardcore007/multimodal-emotion-recognition
- Artículo (PDF en el repositorio): `paper/same_words_different_voice.pdf`
- Dataset GoEmotions: https://huggingface.co/datasets/google-research-datasets/go_emotions
- Modelo base: https://huggingface.co/distilbert/distilroberta-base
- Resultados completos: `results/battery.json` (en el repositorio)
- Script de evaluación: `eval/battery.py` y `eval/README.md` (en el repositorio)
