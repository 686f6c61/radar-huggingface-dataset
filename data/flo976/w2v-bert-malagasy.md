# Flo976/w2v-bert-malagasy

## Resumen

w2v-bert-malagasy es un modelo de reconocimiento automático del habla (ASR) para malgache, publicado por el usuario Flo976 en Hugging Face. Se trata de un ajuste fino de w2v-bert-2.0 (la arquitectura W2v-BERT 2.0 de Meta, un transformer con cabezal CTC) sobre el checkpoint intermedio `badrex/w2v-bert-2.0-malagasy-asr`, orientado a un idioma de bajos recursos como el malgache y sus variedades regionales.

La versión 3 del modelo (actualizada en diciembre de 2026) incorpora diez variedades regionales del malgache (antankarana, tsimihety, betsimesaraka septentrional y meridional, sakalava, masikoro, bara, tesaka, tandroy y tanosy) además del malgache oficial. El modelo tiene 605,7 millones de parámetros y se distribuye en formato safetensors con licencia CC-BY-4.0, lo que permite uso comercial con atribución.

Su relevancia radica en que ofrece transcripción utilizable en malgache oficial (11,48 % de WER en frases cortas con modelo de lenguaje) y una mejora sustancial en variedades regionales (de 69,99 % a 53,66 % de WER), un ámbito prácticamente sin cobertura en modelos ASR multilingües generalistas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | W2v-BERT 2.0 (transformer con cabezal CTC) |
| Parametros totales | 605.722.475 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrada de audio; el modelo se evalua con frases de 2-8 s y clips completos) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada (existe una version ONNX INT8 para CPU enlazada en la model card) |
| Idiomas soportados | mg (malgache oficial), bhr, bmm, bzc, msh, skg, tdx, tkg, txy, xmv, xmw (diez variedades regionales) |
| Licencia | cc-by-4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de W2v-BERT 2.0, una arquitectura de preentrenamiento auto-supervisado para voz basada en transformer con predicción contrastiva y enmascaramiento, adaptada aquí a una tarea de reconocimiento con cabezal CTC (Connectionist Temporal Classification). El checkpoint de partida es `badrex/w2v-bert-2.0-malagasy-asr`, sobre el que se ha realizado un ajuste fino adicional.

Los datos de entrenamiento citados en la model card incluyen el corpus `badrex/malagasy-speech-full`, el `facebook/omnilingual-asr-corpus` y el conjunto `assomaidi/ENGBENCHMARK_MLG_1_1993`. La versión 3 incorpora además 358 horas de habla leída publicadas por la asociación MAIDI y datos de diez variedades regionales. No se detalla en la información disponible el número total de tokens ni si se aplicaron técnicas de RLHF o DPO (en un modelo ASR con cabezal CTC no es el procedimiento habitual). La decodificación se complementa con un modelo de lenguaje KenLM de 4-gramas (`Flo976/malagasy-kenlm-4gram-v2`) y una regla de apóstrofos, que reduce el WER respecto a la decodificación greedy.

## Capacidades

- Transcripción de voz a texto en malgache oficial con salida en minúsculas y sin puntuación.
- Reconocimiento de diez variedades regionales del malgache (antankarana, tsimihety, betsimesaraka septentrional y meridional, sakalava, masikoro, bara, tesaka, tandroy y tanosy).
- Robustez declarada ante frases cortas (2-8 s), ruido y eco.
- Decodificación CTC greedy o con modelo de lenguaje externo KenLM de 4-gramas opcional.
- Integración con la librería `transformers` (pipeline `automatic-speech-recognition`) y compatibilidad con endpoints de Hugging Face.
- No dispone de soporte de tool calling, agentes, visión, audio generativo ni modo de razonamiento: es un modelo puramente discriminativo de ASR.

## Casos de uso

- Transcripción de archivos de audio en malgache oficial para archivo y documentación: con un WER de 8,93 % en clips completos usando el modelo de lenguaje, es adecuado para generar transcripciones base que luego se revisan, por ejemplo en radios comunitarias o programas de televisión.
- Indexación y búsqueda de contenido hablado: transcribir grabaciones para habilitar búsqueda por palabras clave en archivos históricos o periodísticos en malgache.
- Subtitulado asistido de vídeo en malgache oficial: la latencia declarada de 52 ms en GPU permite procesar audio en tiempo casi real y generar subtítulos que un revisor humano corrige.
- Preclasificación de grabaciones en variedades regionales: aunque el WER regional es del 53,66 % (aproximadamente una palabra de cada dos incorrecta), el modelo sirve para etiquetar, ordenar o filtrar grabaciones antes de una transcripción humana, tal como recomienda el propio autor.
- Sistemas de atención ciudadana o servicios públicos en Madagascar: transcripción de llamadas o mensajes de voz para su enrutamiento y registro, con revisión posterior.
- Investigación lingüística y sociolingüística: análisis de corpus orales en variedades regionales, donde el modelo permite obtener transcripciones aproximadas a gran escala que antes no eran viables.
- Pipelines de evaluación de ASR en idiomas de bajos recursos: el modelo sirve como línea base reproducible (con decodificación greedy y con KenLM) para comparar futuros sistemas en malgache.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index (no verificados):

| Conjunto de evaluacion | Metrica | Valor |
|---|---|---|
| Malagasy Speech Full — test, frases cortas (2-8 s) | WER (KenLM 4-gram v2 + regla de apóstrofo) | 11,48 % |
| Malagasy Speech Full — test, frases cortas (2-8 s) | WER (greedy) | 12,34 % |
| Malagasy Speech Full — test, frases cortas (2-8 s) | CER (greedy) | 3,24 % |
| Malagasy Speech Full — test, clips completos | WER (KenLM 4-gram v2 + regla de apóstrofo) | 8,93 % |
| Malagasy Speech Full — test, clips completos | WER (greedy) | 10,70 % |
| Malagasy Speech Full — test, clips completos | CER (greedy) | 2,57 % |
| Omnilingual ASR Corpus — diez variedades regionales, hablantes no vistos | WER (greedy) | 53,66 % |
| Omnilingual ASR Corpus — diez variedades regionales, hablantes no vistos | CER (greedy) | 16,74 % |

La model card compara además la versión 3 con la versión 2: el WER en variedades regionales pasa de 69,99 % a 53,66 %, una reducción de 16,3 puntos con intervalo de confianza del 95 % [−18,4, −14,1]. En habla leída de una fuente nueva (MAIDI) el WER baja de 11,96 % a 9,29 %. No se han publicado resultados de benchmarks en la información disponible para comparar con modelos similares fuera de estas cifras; por tanto, la comparativa cuantitativa con otros sistemas no está disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Con 605,7 millones de parámetros en precisión FP16, la estimación teórica ronda 1,2-1,5 GB de pesos, aunque el autor no publica cifras de VRAM.
- GPU recomendadas: el autor indica una latencia de 52 ms en GPU, sin especificar el modelo de GPU empleado; no disponible la lista concreta de GPU recomendadas.
- Cabe en GPU de consumo: no disponible la confirmación explícita por parte del autor; dado el tamaño del modelo es esperable que sí en GPUs con 4 GB o más, pero no es un dato confirmado en la información disponible. Existe una versión ONNX INT8 para CPU: `Flo976/w2v-bert-malagasy-onnx-int8`.
- Opciones de despliegue: `transformers` (pipeline `automatic-speech-recognition`), endpoints de Hugging Face, ONNX Runtime (versión INT8 enlazada) y despliegue con llama.cpp/Ollama/TGI: no disponible (no consta soporte declarado en la información proporcionada).
- Latencia y throughput: 52 ms de latencia en GPU según la model card; el throughput no está disponible.

## Comparativa con modelos similares

No se han encontrado datos de comparación con modelos similares en la información disponible. La única comparación ofrecida por el autor es contra la versión anterior del mismo modelo (v2 → v3):

| Aspecto | w2v-bert-malagasy v2 | w2v-bert-malagasy v3 |
|---|---|---|
| WER malgache oficial, frases cortas | 11,78 % | 11,48 % |
| WER malgache oficial, clips completos | 9,18 % | 8,93 % |
| WER habla leída MAIDI | 11,96 % | 9,29 % |
| WER diez variedades regionales | 69,99 % | 53,66 % |

En cuanto a alternativas externas (otros modelos ASR para malgache o modelos ASR multilingües de la misma arquitectura como w2v-bert-2.0 base), no hay datos de rendimiento disponibles en la información proporcionada que permitan una comparativa rigurosa.

## Limitaciones y advertencias

- En las diez variedades regionales el WER es del 53,66 %: aproximadamente una palabra de cada dos es incorrecta. El propio autor advierte de que es un primer paso y no debe publicarse una transcripción regional sin revisión humana; úsese para búsqueda, ordenación o pretranscripción.
- El rendimiento empeora en géneros o dominios no seen en entrenamiento (por ejemplo, habla coloquial frente a habla leída); la mejora en MAIDI sugiere sensibilidad al dominio.
- La salida es en minúsculas y sin puntuación; para puntuación se ofrece un modelo separado (`Flo976/malagasy-punctuation`).
- No se detallan sesgos concretos en la información disponible; al ser un modelo entrenado en corpus limitados de un idioma de bajos recursos, es probable un sesgo hacia el malgache oficial y hacia la locución de las fuentes de entrenamiento.
- Riesgo de alucinación típico de los modelos CTC en segmentos de silencio o ruido: pueden emitir texto espurio; no hay datos específicos publicados al respecto.
- Licencia CC-BY-4.0: uso comercial permitido con atribución al autor y licencia; es necesario incluir el crédito correspondiente.
- Los resultados con KenLM requieren desplegar también el modelo de lenguaje de 4-gramas; la decodificación greedy es inferior en todas las métricas declaradas.
- No consta soporte oficial de despliegue en motores de inferencia como vLLM, llama.cpp, Ollama o TGI.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Flo976/w2v-bert-malagasy
- Demo en el navegador (Space): https://huggingface.co/spaces/Flo976/malagasy-asr-demo
- Modelo de lenguaje KenLM 4-gramas: https://huggingface.co/Flo976/malagasy-kenlm-4gram-v2
- Modelo de puntuación: https://huggingface.co/Flo976/malagasy-punctuation
- Versión ONNX INT8 para CPU: https://huggingface.co/Flo976/w2v-bert-malagasy-onnx-int8
- Modelo base: https://huggingface.co/badrex/w2v-bert-2.0-malagasy-asr
- Dataset de voz malgache: https://huggingface.co/datasets/badrex/malagasy-speech-full
- Corpus Omnilingual ASR: https://huggingface.co/datasets/facebook/omnilingual-asr-corpus
- Benchmark MLG: https://huggingface.co/datasets/assomaidi/ENGBENCHMARK_MLG_1_1993
