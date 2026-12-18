# debdut/koyal-te-120m-gguf-q4

## Resumen

koyal-te-120m-gguf-q4 es una version cuantizada a Q4 del modelo de reconocimiento automatico del habla (ASR) adalat-ai/koyal-te-120m-1.0, publicada por el usuario debdut en Hugging Face. Se trata de un modelo especializado en transcripcion de audio en telugu (escritura telugu), con arquitectura hibrida Conformer TDT-CTC de 17 capas, dimension de modelo 512 y 119,8 millones de parametros totales. No es un modelo de lenguaje generativo: su tarea es convertir audio de 16 kHz mono en texto con ortografia enriquecida (puntuacion y numerales).

El modelo se distribuye en formato GGUF con arquitectura `parakeet`, pensado para ejecutarse con runtimes compatibles como transcribe-cpp. El repositorio ocupa aproximadamente 0,1 GB y el fichero cuantizado `koyal-te-120m-q4.gguf` pesa 97,0 MB, lo que lo hace adecuado para entornos con recursos limitados o despliegue en CPU.

Su relevancia radica en ofrecer una alternativa ligera y cuantizada para transcripcion en un idioma de bajos recursos como el telugu, con decodificacion TDT greedy offline y soporte de puntuacion y numerales, aunque con informacion muy limitada sobre licencia, benchmarks y detalles de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conformer hibrido TDT-CTC (17 capas, d_model=512, 80 mels, striding x4, duraciones 0-4) |
| Parametros totales | 119.807.110 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo ASR, no de contexto textual) |
| Tipos de cuantizacion | Q4 (fichero `koyal-te-120m-q4.gguf`) |
| Idiomas soportados | Telugu (escritura telugu) |
| Licencia | no disponible |
| Formato de pesos | GGUF (arquitectura `parakeet`) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura Conformer hibrida que combina bloques de Conformer (convolucion + autoatencion) con un cabezal de decodificacion conjunto TDT-CTC (Token-and-Duration Transducer y Connectionist Temporal Classification). Cuenta con 17 capas, dimension de modelo 512, extraccion de 80 caracteristicas mel, reduccion temporal con striding x4 y prediccion de duraciones entre 0 y 4. La decodificacion es TDT greedy en modo offline sobre audio de 16 kHz mono.

No se dispone de informacion sobre el numero de tokens de audio utilizados en el entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de ajuste como RLHF o DPO. El modelo original es adalat-ai/koyal-te-120m-1.0, y esta ficha corresponde a una conversion y cuantizacion Q4 realizada por debdut, verificada estructuralmente mediante `gguf.GGUFReader`. No se documentan innovaciones adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Transcripcion automatica del habla (ASR) en telugu, en modo offline.
- Procesamiento de audio de 16 kHz mono.
- Decodificacion TDT greedy con prediccion de duraciones (0-4).
- Preservacion de ortografia enriquecida: puntuacion y numerales en escritura telugu.
- Soporte de la arquitectura `parakeet` en GGUF, compatible con transcribe-cpp.
- No es un modelo generativo: no realiza tool calling, razonamiento multi-paso, generacion de codigo ni matematicas.
- No dispone de capacidades de vision, audio generativo ni modo de razonamiento (thinking).

## Casos de uso

- Transcripcion de reuniones en telugu: el modelo convierte grabaciones de 16 kHz mono en texto con puntuacion, adecuado para actas y notas de reunion en entornos sin GPU.
- Subtitulado de contenido audiovisual en telugu: al preservar puntuacion y numerales, facilita la generacion de subtitulos legibles para videos y podcasts.
- Atencion al cliente en telugu: transcripcion de llamadas o mensajes de voz para su posterior analisis o indexacion, con un modelo de solo 97 MB desplegable en CPU.
- Archivado y busqueda de audio: conversion masiva de archivos de audio en telugu a texto para construir indices de busqueda sobre un corpus historico.
- Sistemas de dictado offline: integracion en aplicaciones de escritorio o moviles con recursos limitados gracias al formato GGUF Q4 y su reducido tamano.
- Pipelines de analisis de datos: extraccion de transcripciones en telugu para tareas posteriores de procesamiento de lenguaje natural, como clasificacion o extraccion de entidades.
- Prototipado e investigacion en ASR de bajos recursos: punto de partida ligero para experimentar con la arquitectura parakeet y el runtime transcribe-cpp en telugu.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el fichero Q4 ocupa 97,0 MB, por lo que la huella en memoria es muy reducida y puede ejecutarse en CPU.
- GPU recomendadas: no disponible; por tamano, cualquier GPU consumer moderna (por ejemplo, RTX 3060 o superior) es mas que suficiente, y tambien funciona en CPU.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer e incluso en CPU.
- Opciones de despliegue: transcribe-cpp u otro runtime GGUF que soporte la arquitectura `parakeet`; descarga mediante `hf download` (el README muestra un ejemplo con `HF_ENDPOINT`).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| koyal-te-120m-gguf-q4 | 119,8 M | no disponible | no disponible | no disponible | GGUF Q4, 97 MB |
| adalat-ai/koyal-te-120m-1.0 | 119,8 M (original) | no disponible | no disponible | no disponible | pesos originales en HF |
| Whisper small (referencia ASR multilingue) | ~244 M | no aplica (ASR) | no disponible en esta ficha | MIT (segun el modelo original de OpenAI) | amplia disponibilidad |

No se dispone de datos de rendimiento para establecer una comparativa cuantitativa fiable con alternativas. Los modelos comparables mas directos son el modelo original sin cuantizar y modelos ASR multilingues como Whisper, pero no hay cifras de benchmarks en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido; es un caveat critico para produccion.
- Solo soporta telugu; no es multilingue.
- No es un modelo de lenguaje: no genera texto libre, codigo ni razonamiento; solo transcribe audio.
- Riesgo de alucinacion en ASR: posible insercion de texto incorrecto en audio ruidoso o con acentos no vistos.
- Entrada restringida a audio de 16 kHz mono en modo offline; no se documenta soporte de streaming.
- Informacion de entrenamiento, sesgos y evaluacion muy limitada; el repositorio tiene 0 descargas y 0 likes, lo que reduce la validacion comunitaria.
- Requiere un runtime que soporte la arquitectura `parakeet` en GGUF; la compatibilidad con herramientas genericas no esta garantizada.
- La cuantizacion Q4 puede degradar la precision respecto al modelo original sin cuantizar.

## Enlaces

- Hugging Face (este repositorio): https://huggingface.co/debdut/koyal-te-120m-gguf-q4
- Modelo original: https://huggingface.co/adalat-ai/koyal-te-120m-1.0
- Runtime transcribe-cpp: no disponible (mencionado en la model card sin enlace)
- Paper, blog, repositorio o demo adicionales: no disponibles en la informacion proporcionada
