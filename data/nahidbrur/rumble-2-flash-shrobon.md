# nahidbrur/Rumble-2-Flash-Shrobon

## Resumen

Rumble-2-Flash-Shrobon es un modelo de reconocimiento automático del habla (ASR) especializado en bengalí, desarrollado por el usuario nahidbrur como un ajuste fino (fine-tune) del modelo base Reson8/Rumble-2-Flash. Su nombre proviene de la palabra bengalí "শ্রবণ" (shrobon), que significa "audición" o "el acto de escuchar", y forma parte de la familia Shrobon de modelos de reconocimiento del habla en bengalí. El modelo convierte audio en bengalí a texto en escritura bengalí, sin puntuación y con los números escritos como palabras.

El modelo resuelve un problema específico: la transcripción precisa de habla bengalí, incluyendo variedades regionales y condiciones de ruido, un ámbito donde los modelos multilingües genéricos tienen tasas de error elevadas. Con 407 millones de parámetros y un tamaño de descarga de 814 MB en bfloat16, es un modelo compacto que puede ejecutarse en GPU de consumo y también en CPU mediante Transformers. Destaca por su mejora sustancial sobre el modelo base: la tasa de error por palabra (WER) baja del 22,9 % al 12,8 % en FLEURS y del 30,5 % al 7,3 % en SUBAK.KO.

Se publica con licencia Apache 2.0, lo que permite uso comercial, y utiliza la librería transformers con arquitectura qwen3_asr. Es relevante ahora porque demuestra que un ajuste fino dirigido a un solo idioma sobre un modelo base multilingüe puede reducir drásticamente los errores en ese idioma con un coste computacional muy bajo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen3_asr (transformer de reconocimiento del habla) |
| Parametros totales | 407.075.328 (407 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en bfloat16) |
| Idiomas soportados | bengali (bn) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura qwen3_asr, un transformer de reconocimiento automático del habla, y parte del modelo base Reson8/Rumble-2-Flash, que es un modelo multilingüe de reconocimiento del habla. Rumble-2-Flash-Shrobon es un ajuste fino de ese modelo restringido únicamente al bengalí.

Los datos de entrenamiento declarados incluyen los conjuntos ai4bharat/IndicVoices, SUST-CSE-Speech/SUBAK.KO, bengaliAI/Ben-10, google/fleurs y ARTPARK-IISc/Vaani. La model card menciona una fase de procesamiento de datos, pero no se detallan el número total de tokens, la composición exacta del dataset ni si se utilizaron técnicas de RLHF o DPO. Tampoco se especifican innovaciones técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Reconocimiento automático del habla en bengalí: convierte audio en texto en escritura bengalí, sin puntuación y con los números escritos como palabras.
- Entrada de audio a cualquier frecuencia de muestreo, mono o estéreo, que se convierte automáticamente a 16 kHz mono.
- Modo de archivos completos: los archivos largos se dividen automáticamente; no soporta streaming en directo.
- Manejo de habla con ruido: los resultados de benchmark cubren ruido de fondo de conversación, ruido de medios (televisión o música) y ruido de tráfico.
- Reconocimiento de habla casual y conversacional (IndicVoices).
- Variedades dialectales regionales: la model card reporta resultados sobre 12 dialectos regionales y un conjunto propio de 18 distritos de Bangladés.
- Soporte de despliegue con vLLM y Transformers, tanto en GPU NVIDIA como en CPU (con Transformers).
- No se menciona soporte de tool calling, agentes, visión, audio de salida ni modo de razonamiento.

## Casos de uso

- Transcripción de grabaciones de audio en bengalí: el modelo procesa archivos completos y divide automáticamente las grabaciones largas, lo que lo hace adecuado para transcribir entrevistas y conferencias sin necesidad de segmentación manual.
- Servicio de transcripción con vLLM a gran volumen: con aproximadamente 1.370× tiempo real en una RTX 5090 procesando muchos clips a la vez, puede usarse en un servidor para transcribir lotes de audio de forma masiva.
- Atención al cliente en bengalí: la baja tasa de error en habla conversacional (WER del 12,76 % en IndicVoices) permite transcribir llamadas o mensajes de voz de usuarios para backend de chat o análisis.
- Análisis de contenido de medios: los resultados con ruido de medios (WER del 14,20 %) facilitan la transcripción de audio procedente de televisión o música.
- Investigación lingüística sobre dialectos: el modelo cubre 12 dialectos regionales (aunque con WER del 61,74 % en RegSpeech12), lo que permite estudios comparativos sobre variación dialectal.
- Accesibilidad y subtitulado: transcripción de audio bengalí a texto para generar subtítulos en aplicaciones accesibles, con la limitación de que no genera puntuación.
- Despliegue en entornos sin GPU: al poder ejecutarse en CPU con Transformers, es viable en dispositivos modestos para transcripciones puntuales.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card, con normalización de texto común (Unicode NFC, puntuación eliminada, dígitos escritos como palabras bengalíes) y decodificación greedy. Valores en porcentaje; menor es mejor.

| Conjunto de prueba | Clips | Horas | Tarea | Rumble-2-Flash (WER/CER) | Rumble-2-Flash-Shrobon (WER/CER) |
|---|---:|---:|---|---:|---:|
| SUBAK.KO, no visto | 3.120 | 9,9 | habla leída, frases no en entrenamiento | 30,45 / 9,46 | 7,28 / 2,26 |
| Bengali.AI MaCro valid | 2.190 | 3,9 | habla leída, frases no en entrenamiento | 24,08 / 7,67 | 8,61 / 1,87 |
| FLEURS bn_in | 920 | 3,4 | frases leídas de Wikipedia | 22,92 / 6,95 | 12,79 / 3,18 |
| IndicVoices valid | 3.291 | 6,5 | habla espontánea y conversacional | 30,93 / 12,69 | 12,76 / 4,51 |
| SVQ clean | 1.183 | 1,7 | preguntas cortas, Bangladés | 28,52 / 7,98 | 11,59 / 2,55 |
| SVQ background speech | 1.202 | — | mismas, con otras personas hablando | 29,79 / 8,90 | 13,36 / 3,46 |
| SVQ media noise | 841 | — | mismas, con televisión o música | 33,97 / 10,60 | 14,20 / 3,83 |
| SVQ traffic noise | 893 | — | mismas, con tráfico | 32,39 / 10,05 | 13,13 / 3,13 |
| RegSpeech12 test | 2.132 | 10,1 | habla casual en 12 dialectos regionales | 84,76 / 49,43 | 61,74 / 35,16 |
| Conjunto regional propio (18 distritos) | 806 | 0,5 | frases regionales cortas | 62,60 / 28,84 | 15,94 / 5,92 |

Nota: en IndicVoices se utilizó el split de entrenamiento y comparte hablantes con el conjunto de validación, por lo que debe tratarse como un resultado in-domain. Los resultados están marcados como no verificados en el model-index.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 407 M de parámetros y pesos en bfloat16 (814 MB), la inferencia requiere aproximadamente 1-2 GB de VRAM según el lote y la sobrecarga de la librería.
- GPU recomendadas: NVIDIA con soporte para Transformers o vLLM; el autor reporta rendimiento con una RTX 5090.
- GPU de consumo: cabe en GPU de consumo como la RTX 5090 reportada; por tamaño de pesos, es probable que quepa en GPUs de consumo con al menos 4 GB de VRAM, aunque no se detallan modelos concretos.
- Opciones de despliegue: vLLM (recomendado para procesamiento por lotes) y Transformers, tanto en GPU como en CPU.
- Latencia y throughput: aproximadamente 1.370× tiempo real con vLLM en una RTX 5090 procesando muchos clips a la vez. No se reportan latencias individuales.
- No soporta streaming en directo.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de modelos alternativos en la información proporcionada, por lo que la comparación se limita a los datos del modelo base disponible en la model card.

| Modelo | Parametros | Contexto | WER FLEURS bn_in | WER SUBAK.KO | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Rumble-2-Flash-Shrobon | 407 M | no disponible | 12,79 % | 7,28 % | apache-2.0 | Hugging Face (nahidbrur) |
| Reson8/Rumble-2-Flash (base) | no disponible | no disponible | 22,92 % | 30,45 % | no disponible | Hugging Face (Reson8) |
| Otras alternativas ASR bengalí | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

No se han proporcionado datos de benchmarks de otros modelos ASR en bengalí para esta comparativa.

## Limitaciones y advertencias

- El modelo no genera puntuación y escribe los números como palabras en bengalí, lo que puede requerir postprocesado para muchos casos de uso.
- No soporta streaming en directo; solo procesa archivos completos, aunque divide automáticamente las grabaciones largas.
- El rendimiento en dialectos regionales es notablemente peor: WER del 61,74 % en RegSpeech12, frente a valores por debajo del 15 % en otros conjuntos.
- El resultado en IndicVoices es in-domain (los hablantes del split de entrenamiento se comparten con validación), por lo que no debe interpretarse como rendimiento fuera de dominio.
- Solo soporta bengalí; no es un modelo multilingüe.
- Los resultados de benchmark están marcados como no verificados en el model-index y son declarados por el autor.
- Existe riesgo de alucinación y de errores de transcripción en audio con ruido extremo o habla muy informal; se observa un aumento del WER en condiciones de ruido de medios (14,20 %) y de tráfico (13,13 %).
- No se ha documentado la composición exacta del dataset de entrenamiento ni si existen sesgos conocidos.
- El modelo se publica con licencia Apache 2.0, que permite uso comercial, pero conviene revisar la licencia del modelo base Reson8/Rumble-2-Flash antes de producción.
- El repositorio se creó el 30 de diciembre de 2026 y no tiene descargas ni likes en el momento de la consulta, por lo que su madurez en producción no está contrastada.

## Enlaces

- [Hugging Face: nahidbrur/Rumble-2-Flash-Shrobon](https://huggingface.co/nahidbrur/Rumble-2-Flash-Shrobon)
- [Modelo base: Reson8/Rumble-2-Flash](https://huggingface.co/Reson8/Rumble-2-Flash)
- Datasets de entrenamiento mencionados: ai4bharat/IndicVoices, SUST-CSE-Speech/SUBAK.KO, bengaliAI/Ben-10, google/fleurs y ARTPARK-IISc/Vaani (en Hugging Face)
- No se han encontrado papers, blogs, repositorios adicionales ni demos en la información proporcionada.
