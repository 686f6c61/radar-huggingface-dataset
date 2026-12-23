# blackorbs/sravaani-1.5-sherpa-onnx

## Resumen

SraVaani 1.5 para sherpa-onnx es una redistribución en formato ONNX con cuantización int8 del modelo de reconocimiento automático del habla SraVaani-1.5, desarrollado originalmente por ARTPARK-IISc. Se trata de un modelo FastConformer con decodificación TDT (Token-and-Duration Transducer) orientado a lenguas de la India, empaquetado como transducer NeMo para su uso con la librería sherpa-onnx. El repositorio lo publica el usuario blackorbs como copia sin modificaciones de una conversión previa de SumanthBolle.

La relevancia de esta ficha radica en que ofrece una alternativa ligera (unos 0,5 GB en disco) para transcripción en tamil, telugu, marathi, kannada, malayalam y punjabi, idiomas donde los modelos multilingües generalistas como Whisper Small obtienen tasas de error muy elevadas. Según las mediciones publicadas por el autor, reduce el WER de forma drástica frente a Whisper Small en esas lenguas, a costa de requerir que el idioma se indique explícitamente y de un procesamiento por fragmentos cortos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastConformer con decodificador TDT (transducer NeMo) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (el autor recomienda fragmentos de hasta 10 segundos; en fragmentos de hasta 30 segundos se pierden frases completas) |
| Tipos de cuantizacion | int8 (cuantización dinámica, sin reentrenamiento posterior) |
| Idiomas soportados | tamil (ta), telugu (te), marathi (mr), kannada (kn), malayalam (ml), punjabi (pa); el autor reporta resultados también en hindi |
| Licencia | MIT |
| Formato de pesos | ONNX (encoder.int8.onnx, decoder.int8.onnx, joiner.int8.onnx) más tokens.txt |
| Tamano del repositorio | 0,5 GB |
| Entrada de audio | 128 características a 16 kHz |
| Decodificacion | greedy search |

## Arquitectura y entrenamiento

El modelo subyacente es SraVaani-1.5 de ARTPARK-IISc, un FastConformer con decodificación TDT, una variante de transducer que predice conjuntamente tokens y duraciones. Esta conversión concreta no introduce entrenamiento adicional: los pesos se convierten a ONNX y se cuantizan dinámicamente a int8, manteniendo los checksums publicados por el repositorio de origen. Los ficheros incluidos son el encoder (476.457.212 bytes), el decoder (13.785.942 bytes), el joiner (11.630.107 bytes) y el vocabulario tokens.txt (294.083 bytes).

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de ajuste como RLHF o DPO. La única información de entrenamiento disponible es la del modelo base, que no se detalla en la documentación proporcionada.

## Capacidades

- Reconocimiento automático del habla (ASR) en tamil, telugu, marathi, kannada, malayalam y punjabi, con resultados reportados también en hindi.
- Funcionamiento como transducer NeMo dentro de sherpa-onnx con `model_type = nemo_transducer`.
- Procesamiento de audio a 16 kHz con extracción de 128 características.
- Decodificación greedy, adecuada para inferencia de baja latencia en dispositivos con recursos limitados.
- Integración con detección de actividad de voz (Silero VAD) para trocear audio en pausas, tal como se emplea en el reproductor de subtítulos que motivó la publicación.
- No se documentan capacidades de traducción, diarización de hablantes, puntuación automática ni tool calling.

## Casos de uso

- Subtitulado automático de vídeo en lenguas de la India: el modelo está pensado para el reproductor AI Subtitle Video Player, que genera subtítulos en tamil, telugu, marathi, kannada, malayalam y punjabi. Su tamaño reducido (0,5 GB) y su formato ONNX permiten ejecutarlo localmente junto al reproductor.
- Transcripción de reuniones o entrevistas en lenguas indias: con fragmentos de hasta 10 segundos cortados en pausas mediante Silero VAD, el modelo ofrece tasas de error muy inferiores a Whisper Small en estas lenguas, lo que lo hace viable para actas y notas.
- Generación de subtítulos para contenidos educativos o institucionales: el MIT de la licencia permite uso comercial y redistribución, algo relevante para plataformas que necesiten procesar material en varios idiomas regionales.
- Procesamiento por lotes de archivos de audio en servidores sin GPU: al ser int8 y ONNX, puede ejecutarse en CPU con sherpa-onnx, lo que reduce costes de infraestructura para volúmenes moderados.
- Aplicaciones de accesibilidad en tiempo real: la decodificación greedy y el tamaño del modelo permiten integrarlo en aplicaciones de escritorio o móviles que transcriban voz en directo en alguna de las seis lenguas cubiertas.
- Análisis de archivos de audio históricos o de archivo: el modelo puede transcribir grabaciones en lenguas regionales para su indexación y búsqueda, siempre que se indique el idioma y se trocee en fragmentos cortos.

## Benchmarks y rendimiento

El autor publica una comparativa de WER (CER entre paréntesis) sobre 30 frases de test de FLEURS por idioma, con el idioma indicado, fragmentos de hasta 10 segundos cortados en pausas por Silero y frente a Whisper Small (q8_0) ejecutado con whisper.cpp:

| Idioma | Whisper Small | SraVaani 1.5 (esta versión) |
|---|---|---|
| Tamil | 76,8 (34,7) | 34,0 (14,5) |
| Telugu | 100 (96,5) | 28,8 (11,3) |
| Marathi | 101 (90,4) | 19,0 (7,6) |
| Kannada | 100 (95,3) | 25,3 (14,3) |
| Malayalam | 99,6 | 37,9 (17,2) |
| Punjabi | 99,7 (99,9) | 34,2 (27,8) |
| Hindi | 76,5 (51,1) | 18,6 (16,8) |

El autor advierte de que en fragmentos de hasta 30 segundos el modelo pierde frases completas (en tamil el WER sube a 73,5 frente a 34,0), por lo que recomienda mantener los fragmentos cortos. No se han publicado resultados de benchmarks adicionales en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio ocupa 0,5 GB en disco en int8, por lo que la huella en memoria es del orden de cientos de MB.
- GPU recomendadas: no se especifican; al ser un modelo ONNX int8 de tamaño reducido, es adecuado para CPU y para GPUs de gama baja.
- Compatibilidad con GPU de consumo: previsiblemente sí en cualquier GPU de consumo moderna, aunque no se documentan pruebas concretas.
- Opciones de despliegue: sherpa-onnx (librería principal, con `model_type = nemo_transducer`), ejecución en CPU o GPU según el backend de ONNX Runtime.
- Latencia y throughput: no disponibles. El autor solo indica que la decodificación es greedy y que los fragmentos deben mantenerse en torno a 10 segundos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / fragmento | Idiomas | Licencia | Rendimiento (WER tamil) |
|---|---|---|---|---|---|
| SraVaani 1.5 sherpa-onnx int8 (esta versión) | no disponible | hasta 10 s recomendado | ta, te, mr, kn, ml, pa (+hi reportado) | MIT | 34,0 |
| Whisper Small (q8_0, whisper.cpp) | no disponible | 30 s | multilingüe | MIT | 76,8 |
| SraVaani-1.5 original (ARTPARK-IISc) | no disponible | no disponible | lenguas de la India | MIT | no disponible en esta ficha |
| SumanthBolle/SraVaani-1.5-sherpa-onnx-int8 | no disponible | no disponible | lenguas de la India | MIT | idéntico (mismos pesos y checksums) |

## Limitaciones y advertencias

- El modelo requiere que se indique el idioma; sin esa indicación, el autor reporta que escribe urdu en devanagari.
- En fragmentos de hasta 30 segundos pierde frases completas (tamil: WER 73,5 frente a 34,0 con fragmentos de 10 segundos). Es imprescindible trocear el audio en pausas.
- Escribe los préstamos del inglés en alfabeto latino, lo que penaliza las métricas de error de caracteres.
- No se dispone de información sobre sesgos, datos de entrenamiento ni composición del corpus, por lo que no puede evaluarse su comportamiento en dominios alejados de FLEURS.
- El repositorio es una copia sin modificaciones de otra conversión; no hay garantía de mantenimiento ni de soporte por parte del autor original.
- Aunque la licencia es MIT, conviene conservar el fichero LICENSE y la atribución a ARTPARK-IISc.
- No se documentan capacidades de puntuación, diarización ni traducción, por lo que no debe asumirse su disponibilidad en producción.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/blackorbs/sravaani-1.5-sherpa-onnx
- Modelo base: https://huggingface.co/ARTPARK-IISc/SraVaani-1.5
- Conversión de origen: https://huggingface.co/SumanthBolle/SraVaani-1.5-sherpa-onnx-int8
