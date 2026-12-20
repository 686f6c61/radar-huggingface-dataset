# dk2325/whisper-tiny.en-indian-english

## Resumen

`dk2325/whisper-tiny.en-indian-english` es un ajuste fino de `openai/whisper-tiny.en` (37,76 millones de parametros) orientado a reconocimiento automatico del habla (ASR) en ingles con acento indio. Lo publica el usuario dk2325 bajo licencia Apache 2.0 y resuelve un problema concreto: el modelo base de Whisper, entrenado mayoritariamente con ingles estadounidense, degrada su precision cuando la locucion procede de hablantes del subcontinente indio. El ajuste busca reducir la tasa de error de palabras (WER) en ese dominio sin sacrificar el rendimiento en ingles general.

La relevancia practica del modelo reside en su tamano reducido: con menos de 40 millones de parametros y un repositorio de 0,3 GB, puede ejecutarse en GPU de consumo e incluso en CPU, lo que lo hace util para transcripcion en el borde o en entornos con recursos limitados. El autor aplica una tecnica de interpolacion de pesos: los pesos publicados son una media ponderada del 75 % del modelo ajustado y el 25 % del original, con el peso elegido sobre el conjunto de desarrollo de Svarah para limitar el olvido catastrofico.

El modelo se evalua en cuatro conjuntos: Svarah (ingles con acento indio), Common Voice South Asian English, LibriSpeech test-clean/test-other y conferencias NPTEL. La mejora es consistente en todos ellos, aunque el autor advierte de que la ganancia en Svarah, medida por remuestreo de hablantes, tiene un intervalo de confianza del 95 % de -1,7 a +0,1 puntos, por lo que es probable pero no estadisticamente segura.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper (encoder-decoder transformer con espectrograma log-Mel como entrada) |
| Parametros totales | 37.760.256 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Ventana de audio de 30 s por chunk (limite arquitectonico de Whisper); clips de mas de 30 s excluidos en evaluacion |
| Tipos de cuantizacion | no disponible en la model card (pesos en safetensors, compatibles con cuantizacion posterior via transformers/GGUF) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de `openai/whisper-tiny.en`: un transformer encoder-decoder que recibe espectrogramas log-Mel de 80 canales y genera tokens de texto. El ajuste es completo (encoder y decoder), con optimizador AdamW, warm-up y decaimiento lineal, aumento de datos mediante SpecAugment y decodificacion greedy en evaluacion.

El conjunto de entrenamiento combina tres fuentes: Common Voice 26.0 South Asian English (frases leidas verificadas por voluntarios, maximo 500 clips por hablante), conferencias NPTEL del dataset `swastik17/nptel_109106147` (un curso, con transcripciones generadas por Whisper large-v2, por lo que contienen errores de ese modelo) y clips de LibriSpeech equivalentes al 15 % del resto, con puntuacion de LibriSpeech-PC para preservar el ingles general. En total se procesaron 25.600 clips en 400 pasos, 9,3 minutos en una Tesla T4 en fp16, con tasa de aprendizaje 1e-05. El mejor checkpoint fue el paso 200, de modo que los pesos liberados se entrenaron sobre 12.800 clips.

Como innovacion destacable, los pesos publicados no son los del checkpoint ajustado sin mas, sino una media ponderada: 75 % modelo ajustado y 25 % modelo original, con la proporcion elegida sobre los hablantes de desarrollo de Svarah. El checkpoint final se selecciono por WER en esos mismos hablantes de desarrollo (Svarah dev: 16,98 % -> 16,12 %; LibriSpeech: 12,15 % -> 11,61 %).

## Capacidades

- Reconocimiento automatico del habla en ingles, con especial atencion a acentos del subcontinente indio (India, Pakistan, Sri Lanka segun la etiqueta de Common Voice).
- Transcripcion de audio en ventanas de hasta 30 s por chunk; el pipeline de transformers permite encadenar chunks con `chunk_length_s=30`.
- Mejora del WER en ingles general (LibriSpeech) respecto al modelo base, gracias a la mezcla con el modelo original y al 15 % de datos de LibriSpeech.
- No soporta traduccion, deteccion de idioma, vision, audio a parte de ASR ni tool calling: es un modelo exclusivamente de transcripcion en ingles.
- No dispone de modo de razonamiento ni de etiquetas think.
- Capacidad multilingue: no disponible; solo ingles.

## Casos de uso

- Transcripcion de reuniones y llamadas de equipos distribuidos en India: el modelo reduce el WER en acentos indios (15,90 % en Svarah frente a 16,79 % del base) y su tamano permite ejecutarlo en servidores modestos o en el borde para procesar audio sin enviarlo a la nube.
- Subtitulado de videos y podcasts con hablantes del subcontinente: la ventana de 30 s por chunk encaja con la segmentacion habitual de subtitulos y el modelo puede desplegarse en una GPU de consumo.
- Atencion al cliente con grabaciones de centros de contacto en India: el ajuste sobre Common Voice South Asian English (WER 17,62 % frente a 22,43 % del base) mejora la transcripcion de frases leidas y respuestas de agentes, aunque el autor advierte que el habla conversacional espontanea esta menos cubierta.
- Indexacion y busqueda de contenido educativo: el modelo se ajusto con conferencias NPTEL y reduce el WER frente a las pseudo-etiquetas de Whisper large-v2 (8,86 % frente a 9,95 %), lo que lo hace util para transcribir material docente y hacerlo buscable.
- Prototipado rapido de pipelines ASR en CPU o GPU pequenas: con 37,76 millones de parametros y 0,3 GB de repositorio, es viable en entornos de desarrollo sin GPU dedicada.
- Evaluacion comparativa de tecnicas de adaptacion de acento: el repositorio incluye scripts de entrenamiento y evaluacion, y el modelo sirve como referencia reproducible para investigar interpolacion de pesos y seleccion de checkpoint por hablante.
- Transcripcion offline en dispositivos con restricciones de privacidad: al ser un modelo pequeno y de licencia Apache 2.0, puede integrarse en aplicaciones locales que no pueden enviar audio a servicios externos.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index de la model card. WER sobre texto normalizado (normalizador ingles de Whisper aplicado a predicciones y referencias). `base` es `openai/whisper-tiny.en`; `final` es este modelo; mismos clips para ambos. Los clips de mas de 30 s se excluyen.

| Conjunto de prueba | Clips | base | final |
|---|---:|---:|---:|
| Svarah test (ingles con acento indio, transcripciones humanas, hablantes nunca usados en entrenamiento ni seleccion) | 4.403 | 16,79 % | 15,90 % |
| Common Voice South Asian English test (frases leidas, hablantes no vistos) | 3.864 | 22,43 % | 17,62 % |
| LibriSpeech test-clean (audiolibros, split oficial) | 2.611 | 5,52 % | 5,26 % |
| LibriSpeech test-other (audiolibros mas dificiles, split oficial) | 2.932 | 14,45 % | 12,93 % |
| NPTEL conferencias retenidas (acuerdo con pseudo-etiquetas de Whisper large-v2, no transcripciones humanas) | 712 | 9,95 % | 8,86 % |

Notas del autor: en Svarah, 51 de 76 perfiles de hablante mejoraron y 21 empeoraron; el remuestreo de hablantes da un intervalo del 95 % de -1,7 a +0,1 puntos para el cambio de WER, por lo que la ganancia en acentos indios es probable pero no segura. La fila de NPTEL mide acuerdo con pseudo-etiquetas, no precision real. La puntuacion de Svarah no es comparable con resultados publicados sobre el conjunto completo, porque un tercio de los clips se uso para elegir checkpoint y ajustes.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo tiene 37,76 millones de parametros; en fp16 ocupa aproximadamente 75 MB de pesos, mas el overhead de activaciones y del pipeline de transformers. En la practica cabe en cualquier GPU con 1-2 GB de VRAM libre.
- GPU recomendadas: cualquier GPU moderna sirve; el autor entreno en una Tesla T4 en fp16 durante 9,3 minutos para 400 pasos, lo que da una idea del coste. Para inferencia son suficientes una T4, una RTX 3060 o incluso una RTX 4090 sobrada.
- Cabe en GPU de consumo: si, en practicamente todas las GPU de consumo actuales, y tambien en CPU (el modelo es lo bastante pequeno para transcripcion en tiempo real o cercano en CPUs modernas, aunque no se han publicado cifras de latencia).
- Opciones de despliegue: pipeline de transformers (`pipeline("automatic-speech-recognition", ...)`), y por ser un modelo Whisper en safetensors es compatible con los formatos y herramientas habituales de la familia Whisper (conversion a GGUF para llama.cpp/whisper.cpp, servidores de inferencia basados en transformers). No se documentan integraciones especificas con vLLM, Ollama o TGI en la model card.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto de audio | WER Svarah / LibriSpeech test-clean | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `dk2325/whisper-tiny.en-indian-english` | 37,76 M | 30 s por chunk | 15,90 % / 5,26 % | Apache 2.0 | Hugging Face, 6 descargas, 0 likes |
| `openai/whisper-tiny.en` (base) | 37,76 M | 30 s por chunk | 16,79 % / 5,52 % | Apache 2.0 | Hugging Face |
| `openai/whisper-base.en` | ~74 M | 30 s por chunk | no disponible en la informacion | Apache 2.0 | Hugging Face |
| `openai/whisper-large-v2` | ~1.550 M | 30 s por chunk | no disponible en la informacion; usado para generar pseudo-etiquetas NPTEL | Apache 2.0 | Hugging Face |

La comparativa se limita a la familia Whisper porque la model card no cita otros modelos ASR. El autor senala que whisper-tiny es el modelo mas pequeno de Whisper y que los modelos mayores son considerablemente mas precisos, aunque no aporta cifras de esos modelos en los mismos conjuntos.

## Limitaciones y advertencias

- La mayor parte del audio de entrenamiento es habla leida en voz alta; la conversacion natural espontanea esta menos cubierta.
- La etiqueta de acento de Common Voice la eligen los propios hablantes y ademas incluye Pakistan y Sri Lanka, no solo India.
- whisper-tiny es el modelo mas pequeno de Whisper; modelos mayores son bastante mas precisos. Este ajuste mejora el base, pero no lo convierte en un ASR de alta precision.
- Solo ingles. No se ha evaluado en habla con ruido ni en code-switching (Hinglish).
- Las transcripciones de NPTEL se generaron con Whisper large-v2 y contienen errores de ese modelo, lo que introduce ruido en las etiquetas de entrenamiento.
- La ganancia en Svarah no es estadisticamente concluyente: el intervalo de confianza del 95 % del cambio de WER va de -1,7 a +0,1 puntos.
- Un tercio de los clips de Svarah se uso para seleccionar checkpoint y ajustes, por lo que la puntuacion de Svarah no es comparable con resultados publicados sobre el conjunto completo.
- El modelo tiene muy poca traccion (6 descargas, 0 likes) y no hay verificacion independiente de los resultados; el model-index marca las metricas como no verificadas.
- Riesgo de alucinacion y de transcripciones erroneas en audio fuera de dominio (ruido, musica, hablantes no nativos de otras regiones), como en cualquier modelo Whisper de este tamano.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero los datos de entrenamiento tienen sus propias condiciones (LibriSpeech y LibriSpeech-PC CC BY 4.0; Common Voice South Asian English CC0-1.0; Svarah CC BY 4.0 solo para seleccion y evaluacion; NPTEL segun la pagina del dataset), que conviene revisar antes de un despliegue comercial.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dk2325/whisper-tiny.en-indian-english
- Modelo base: https://huggingface.co/openai/whisper-tiny.en
- Codigo y scripts de evaluacion: https://github.com/DK2325/ASR_Finetuning_openai-whisper-tiny.en
- Dataset Common Voice 26.0 South Asian English: https://mozilladatacollective.com/datasets/cmrt70sar001umm07jwxzhw89
- Dataset NPTEL: https://huggingface.co/datasets/swastik17/nptel_109106147
- Dataset LibriSpeech: https://huggingface.co/datasets/openslr/librispeech_asr
- Dataset Svarah (AI4Bharat): https://huggingface.co/datasets/ai4bharat/Svarah
