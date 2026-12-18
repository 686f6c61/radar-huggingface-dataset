# debdut/koyal-kn-120m-gguf-q4

## Resumen

koyal-kn-120m-gguf-q4 es una conversion a cuantizacion Q4 en formato GGUF del modelo de reconocimiento automatico del habla (ASR) adalat-ai/koyal-kn-120m-1.0, publicada por el usuario debdut. Se trata de un modelo especializado en transcripcion de audio en idioma kannada (escritura kannada), construido sobre una arquitectura hibrida Conformer con decodificacion TDT-CTC (Token-and-Duration Transducer combinada con CTC). El modelo original tiene aproximadamente 120 millones de parametros (119.807.110 segun los metadatos del Hub) y este repositorio distribuye una version cuantizada a 4 bits que ocupa 97,0 MB en disco.

La relevancia de esta ficha radica en que ejemplifica el ecosistema emergente de modelos ASR ligeros y multilingues empaquetados en GGUF para su ejecucion en runtimes locales como transcribe-cpp, lo que permite desplegar transcripcion de voz sin GPU dedicada y con huella de memoria muy reducida. El modelo trabaja con audio offline de 16 kHz mono y preserva ortografia rica, incluyendo puntuacion y numerales en escritura kannada. La informacion publicada es muy escasa: no se detallan datos de entrenamiento, benchmarks ni licencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conformer Hybrid TDT-CTC (17 capas, d_model=512, 80 mels, striding x4, duraciones 0-4) |
| Parametros totales | 119.807.110 (aprox. 120M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo ASR, no de contexto textual) |
| Tipos de cuantizacion | Q4 (GGUF); el repo distribuye koyal-kn-120m-q4.gguf |
| Idiomas soportados | Kannada (escritura kannada) |
| Licencia | no disponible |
| Formato de pesos | GGUF (arquitectura parakeet en GGUF) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura Conformer hibrida combinada con decodificacion TDT-CTC. El Conformer integra bloques de atencion y convolucion para capturar dependencias locales y globales en la senal de audio, con 17 capas, dimension de modelo d_model=512, 80 canales mel como entrada, un factor de striding x4 y un rango de duraciones de 0 a 4 para el modulo TDT. La decodificacion TDT (Token-and-Duration Transducer) predice conjuntamente tokens y duraciones, lo que permite un reconocimiento mas eficiente que los transductores clasicos, mientras que la rama CTC aporta un mecanismo de alineamiento y decodificacion adicional.

No se dispone de informacion sobre el numero de horas de audio de entrenamiento, la composicion del dataset, el uso de tecnicas de aumento de datos o si se aplicaron procesos de ajuste fino o regularizacion especificos. Tampoco se detalla si el modelo original fue entrenado con datos propios de adalat-ai ni que innovaciones adicionales incorpora. La unica innovacion documentada en esta ficha es la conversion a GGUF con cuantizacion Q4 para ejecucion en runtimes ligeros compatibles con la arquitectura parakeet.

## Capacidades

- Reconocimiento automatico del habla (ASR) offline en idioma kannada con escritura kannada.
- Entrada de audio de 16 kHz mono, procesada en modo offline (no streaming documentado).
- Decodificacion TDT greedy, que permite transcripcion incremental paso a paso con prediccion de duraciones.
- Preservacion de ortografia rica: puntuacion y numerales en la transcripcion de salida.
- Ejecucion mediante transcribe-cpp y runtimes GGUF que soporten la arquitectura parakeet.
- No se documentan capacidades de traduccion, diarizacion de hablantes, deteccion de idioma, tool calling ni razonamiento multimodal.

## Casos de uso

- Transcripcion de reuniones y notas de voz en kannada: el modelo convierte audio de 16 kHz mono en texto con puntuacion y numerales, adecuado para entornos de productividad personal o empresarial en los que se graban conversaciones en kannada y se necesita un transcript legible.
- Subtitulado y accesibilidad de contenido audiovisual en kannada: al ser un modelo ligero de 97 MB en Q4, puede integrarse en pipelines de generacion de subtitulos para videos, podcasts o clases grabadas, ejecutandose en CPU sin requerir GPU.
- Procesamiento de llamadas de atencion al cliente: permite transcribir grabaciones de call centers en kannada para analisis de calidad, busqueda de palabras clave y cumplimiento normativo, con la ventaja de funcionar offline y sin enviar audio a servicios en la nube.
- Digitalizacion de archivos orales y patrimonio cultural: archivos historicos o entrevistas en kannada pueden transcribirse en lote con un runtime local, facilitando su indexacion y consulta posterior.
- Integracion en aplicaciones moviles o de borde: el tamano reducido y la cuantizacion Q4 permiten desplegar transcripcion en dispositivos con recursos limitados, como moviles o Raspberry Pi, para aplicaciones de dictado o asistencia por voz en kannada.
- Pipelines de investigacion linguistica: el modelo sirve como componente base para estudios de ASR en lenguas indias de bajos recursos, permitiendo experimentar con decodificacion TDT greedy y comparar resultados con otros sistemas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de 97 MB en Q4 con unos 120M de parametros, la huella de memoria es muy reducida; en CPU puede ejecutarse con menos de 1 GB de RAM, y en GPU la VRAM necesaria es inferior a 1 GB.
- GPU recomendadas: no se requieren GPU dedicadas; el modelo esta pensado para ejecucion en CPU. Cualquier GPU consumer (por ejemplo, RTX 3060 o superior) puede ejecutarlo sobradamente, aunque no aporta ventaja significativa frente a CPU.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer e incluso en dispositivos de borde.
- Opciones de despliegue: transcribe-cpp y runtimes GGUF que soporten la arquitectura parakeet; no se documenta soporte de vLLM, llama.cpp ni Ollama para este modelo concreto.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| koyal-kn-120m-gguf-q4 | ~120M | no disponible (ASR) | no disponible | no disponible | GGUF en Hugging Face |
| adalat-ai/koyal-kn-120m-1.0 | ~120M | no disponible (ASR) | no disponible | no disponible | Modelo original en Hugging Face |
| Whisper small (referencia general) | ~244M | no disponible (ASR, 30 s por ventana) | no disponible en esta ficha | MIT (segun informacion publica) | Disponible en multiples formatos |

La comparativa se limita al modelo original del que deriva esta cuantizacion y a una referencia generica de ASR; no se dispone de datos de rendimiento ni de licencia para establecer una comparacion cuantitativa rigurosa.

## Limitaciones y advertencias

- Solo soporta kannada; no se documenta soporte multilingue ni deteccion automatica de idioma.
- La licencia no esta disponible, por lo que no puede confirmarse el uso comercial sin consultar el repositorio original adalat-ai/koyal-kn-120m-1.0.
- No se han publicado benchmarks, por lo que el rendimiento real en condiciones de produccion es desconocido.
- El modelo es offline y de 16 kHz mono; no se documenta streaming ni robustez frente a ruido, acentos o audio de baja calidad.
- Riesgo de alucinacion en ASR: como todo modelo de transcripcion, puede generar texto plausible pero incorrecto en segmentos con ruido o habla solapada.
- La cuantizacion Q4 puede introducir una ligera degradacion de precision respecto al modelo original en fp32/fp16, aunque no se cuantifica.
- El repositorio tiene 0 descargas y 0 likes, sin evidencia de validacion comunitaria.
- La verificacion documentada se limita a la estructura y metadatos de tensores via gguf.GGUFReader; no se reportan pruebas de calidad de transcripcion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/debdut/koyal-kn-120m-gguf-q4
- Modelo original: https://huggingface.co/adalat-ai/koyal-kn-120m-1.0
