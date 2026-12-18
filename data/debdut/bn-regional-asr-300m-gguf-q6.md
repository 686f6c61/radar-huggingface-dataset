# debdut/bn-regional-asr-300m-gguf-q6

## Resumen

bn-regional-asr-300m-gguf-q6 es una conversion a formato GGUF con cuantizacion Q6_K del modelo cykyy/bn-regional-asr-300m, un sistema de reconocimiento automatico del habla (ASR) basado en la arquitectura omniasr_ctc y orientado a bengali con cobertura de 12 dialectos regionales. Lo publica el usuario debdut en Hugging Face como artefacto listo para su uso con transcribe.cpp, una herramienta de inferencia local para modelos de transcripcion.

El modelo cuenta con 325.982.768 parametros (aproximadamente 326 millones), una arquitectura de 24 capas con d_model=1024 y un vocabulario de 10288 tokens. Su interes practico radica en que ofrece transcripcion de voz en bengali en un paquete de apenas 308,8 MB en disco, lo que permite ejecutarlo en equipos modestos sin GPU dedicada, algo poco habitual en modelos ASR multilingues de mayor tamano.

La relevancia actual del modelo es limitada pero especifica: cubre un nicho (ASR en bengali con variantes dialectales) con un formato de despliegue ligero y reproducible. No obstante, los datos publicados son escasos, la licencia no esta declarada y las metricas de calidad (WER del 40,79 %) indican un rendimiento moderado que conviene evaluar antes de usarlo en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | omniasr_ctc (24 capas, d_model=1024, vocab_size=10288) |
| Parametros totales | 325.982.768 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q6_K (GGUF) |
| Idiomas soportados | Bengali (bn), 12 dialectos regionales |
| Licencia | no disponible |
| Formato de pesos | GGUF (Q6_K) |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura omniasr_ctc, un diseno de tipo CTC (Connectionist Temporal Classification) para transcripcion de voz, con 24 capas, dimension de modelo de 1024 y un vocabulario de 10288 tokens. Esta pensado para ejecutarse mediante transcribe.cpp, lo que explica la conversion a GGUF y la cuantizacion Q6_K, que reduce el peso en disco a 308,8 MB.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de tecnicas de ajuste como RLHF o DPO, ni innovaciones tecnicas adicionales. La model card solo indica que el modelo original es cykyy/bn-regional-asr-300m y que esta version es una conversion Q6_K para transcribe.cpp.

## Capacidades

- Transcripcion automatica del habla (ASR) en bengali con soporte para 12 dialectos regionales.
- Salida en escritura bengali.
- Inferencia local mediante transcribe.cpp en formato GGUF.
- Ejecucion en CPU con requisitos de memoria reducidos gracias a la cuantizacion Q6_K.
- No se documenta soporte de tool calling, agentes, razonamiento multi-paso, vision, audio de entrada adicional ni modo de pensamiento.
- Capacidades multilingues limitadas al bengali; no se declaran otros idiomas.

## Casos de uso

- Transcripcion de audio en bengali en entornos sin GPU: el modelo cabe en 308,8 MB y puede ejecutarse con transcribe.cpp en CPU, lo que permite procesar grabaciones en equipos de bajos recursos.
- Procesamiento de contenido dialectal: al cubrir 12 dialectos regionales, resulta adecuado para transcribir entrevistas, llamadas o grabaciones donde el bengali estandar no sea la variedad dominante.
- Integracion en pipelines de subtitulado offline: su formato GGUF y su bajo peso facilitan incluirlo en flujos de generacion de subtitulos para video en bengali sin depender de servicios en la nube.
- Prototipado de aplicaciones de voz en bengali: sirve para validar rapidamente ideas de asistentes o interfaces de voz antes de invertir en modelos mayores.
- Archivado y busqueda de audio: permite indexar grabaciones historicas en bengali convirtiendolas a texto para busqueda posterior.
- Investigacion sobre ASR dialectal: util como linea base ligera para comparar mejoras en reconocimiento de variedades regionales del bengali.

## Benchmarks y rendimiento

Los datos publicados en la model card corresponden a una evaluacion con 8 clips y 101,94 s de audio en bengali:

| Metrica | Valor |
|---|---|
| Tamano en disco | 308,8 MB |
| Tiempo de carga | 0,18 s |
| RTFx | 1,68x |
| WER (bn) | 40,79 % |
| CER (bn) | 10,58 % |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; al ser un modelo de 326 millones de parametros en Q6_K (308,8 MB), es viable en CPU y en GPU con poca memoria.
- GPU recomendadas: no se especifican; cualquier GPU consumer (por ejemplo, RTX 3060 o superiores) deberia poder ejecutarlo, aunque no hay datos oficiales.
- Cabe en GPU consumer: si, previsiblemente en practicamente cualquier GPU consumer actual, dado el tamano del fichero.
- Opciones de despliegue: transcribe.cpp (formato GGUF); no se documentan otras opciones como vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: RTFx de 1,68x segun la evaluacion publicada; no hay mas datos.

## Comparativa con modelos similares

No se dispone de datos suficientes para establecer una comparativa rigurosa con alternativas de la misma categoria. El modelo original cykyy/bn-regional-asr-300m seria el comparable mas directo, pero no se han publicado sus metricas en la informacion disponible. Otros modelos ASR para bengali no se han documentado en esta ficha.

| Modelo | Parametros | Contexto | Licencia | Formato |
|---|---|---|---|---|
| bn-regional-asr-300m-gguf-q6 | 325.982.768 | no disponible | no disponible | GGUF Q6_K |
| cykyy/bn-regional-asr-300m | no disponible | no disponible | no disponible | no disponible |
| Alternativas ASR en bengali | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Calidad moderada: el WER del 40,79 % en bengali indica un margen de error alto para uso en produccion.
- Evaluacion muy limitada: solo 8 clips y 101,94 s de audio, insuficiente para extraer conclusiones robustas.
- Licencia no declarada: no se especifica la licencia, por lo que no se puede confirmar si el uso comercial esta permitido.
- Cobertura idiomatica restringida: solo bengali con 12 dialectos; no sirve para otros idiomas.
- Riesgo de alucinacion en transcripcion: como todo modelo ASR, puede generar texto incorrecto o inventado en audio ruidoso o con acentos no representados.
- Dependencia de transcribe.cpp: el formato GGUF Q6_K esta orientado a esa herramienta; su uso con otros motores no esta documentado.
- Sin datos de sesgos: no se ha publicado informacion sobre sesgos conocidos.

## Enlaces

- Hugging Face: https://huggingface.co/debdut/bn-regional-asr-300m-gguf-q6
- Modelo original: https://huggingface.co/cykyy/bn-regional-asr-300m
