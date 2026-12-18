# debdut/koyal-te-120m-gguf-q8

## Resumen

koyal-te-120m-gguf-q8 es una version cuantizada en formato GGUF de un modelo de reconocimiento automatico del habla (ASR) en telugu, derivada de `adalat-ai/koyal-te-120m-1.0` y publicada por el usuario debdut. No es un modelo de lenguaje generativo, sino un sistema de transcripcion de audio a texto con arquitectura hibrida Conformer y decodificacion TDT-CTC, disenado para audio mono a 16 kHz en modo offline.

El modelo cuenta con 119,8 millones de parametros, 17 capas y una dimension de modelo de 512, con 80 filtros mel como representacion de entrada y un factor de stride x4. Su relevancia radica en el despliegue ligero: el archivo GGUF cuantizado a 8 bits ocupa 148,5 MB, lo que permite ejecutar transcripcion de telugu en entornos con recursos limitados mediante runtimes que soporten la arquitectura parakeet, como transcribe-cpp.

El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y no dispone de licencia ni de informacion de idiomas declarada en los metadatos del Hub, aunque la model card indica que soporta telugu con escritura telugu.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conformer Hybrid TDT-CTC (17 capas, d_model=512, 80 mels, stride x4, duraciones 0-4) |
| Parametros totales | 119.807.110 (~120 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo ASR; ventana de audio no especificada) |
| Tipos de cuantizacion | Q8 (unica variante publicada en este repo) |
| Idiomas soportados | Telugu (escritura telugu) |
| Licencia | no disponible |
| Formato de pesos | GGUF (arquitectura parakeet) |

## Arquitectura y entrenamiento

La arquitectura es un Conformer hibrido con cabezas de decodificacion TDT (Token-and-Duration Transducer) y CTC. El Conformer combina capas de atencion (self-attention) con convoluciones, lo que le permite modelar tanto dependencias globales como patrones locales en la senal acustica. La decodificacion TDT predice simultaneamente el token y su duracion (rango 0-4), lo que acelera la inferencia frente a un transducer convencional al saltar frames redundantes. La representacion de entrada usa 80 bandas mel con un stride de x4, y el modo de decodificacion preservado es TDT greedy.

La model card indica que el modelo se convirtio y cuantizo a partir de `adalat-ai/koyal-te-120m-1.0`, pero no se proporcionan datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo etapas de ajuste fino o RLHF. Tampoco se documenta ninguna innovacion adicional mas alla de la propia arquitectura TDT-CTC y la preservacion de ortografia enriquecida (puntuacion y numerales).

## Capacidades

- Transcripcion de voz a texto en telugu, en modo offline y con audio mono a 16 kHz.
- Decodificacion TDT greedy con prediccion de duraciones en el rango 0-4.
- Preservacion de ortografia enriquecida: puntuacion y numerales en la salida.
- Soporte de la arquitectura parakeet en formato GGUF, compatible con runtimes como transcribe-cpp.
- No dispone de generacion de texto, razonamiento, codigo, matematicas, vision, tool calling, agentes ni modo de pensamiento (no es un LLM).
- Capacidad multilingue: no disponible; solo telugu segun la model card.

## Casos de uso

- Transcripcion de reuniones y llamadas en telugu: el modelo procesa audio mono a 16 kHz de forma offline y devuelve texto con puntuacion, adecuado para actas o resumenes posteriores en entornos sin conexion.
- Subtitulado de video en telugu: al ser un modelo de 120 M de parametros y 148,5 MB en Q8, se puede integrar en pipelines de postproduccion para generar subtitulos con marcas de duracion gracias a la decodificacion TDT.
- Atencion al cliente en centros de llamadas: permite transcribir grabaciones de llamadas en telugu para analitica, control de calidad o busqueda en archivos, ejecutandose en CPU o GPU de gama baja.
- Aplicaciones moviles o embebidas: el tamano reducido del GGUF Q8 facilita el despliegue en dispositivos con poca memoria, sin depender de servicios en la nube.
- Accesibilidad para personas con discapacidad auditiva: conversion de audio en telugu a texto en tiempo casi real en entornos locales.
- Archivado y digitalizacion de contenido oral: transcripcion masiva de grabaciones historicas o entrevistas en telugu para indexacion y busqueda textual.
- Integracion en pipelines de datos: generacion de transcripciones para entrenamiento de modelos de lenguaje o sistemas de recuperacion en telugu.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo Q8 ocupa 148,5 MB en disco; la huella en memoria es del orden de unos cientos de MB incluyendo buffers de audio y runtime, aunque no se proporciona una cifra oficial.
- GPU recomendadas: no disponible; por el tamano del modelo, cualquier GPU consumer moderna (por ejemplo, RTX 3060 o superior) es mas que suficiente, y tambien puede ejecutarse en CPU.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer con al menos 1 GB de VRAM libre.
- Opciones de despliegue: transcribe-cpp y runtimes GGUF que soporten la arquitectura parakeet. No se menciona soporte de vLLM, llama.cpp, Ollama ni TGI (son runtimes orientados a LLM, no a ASR).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos comparativos en la informacion proporcionada. Como referencia estructural, el modelo deriva de `adalat-ai/koyal-te-120m-1.0`, pero no se ofrecen cifras de rendimiento de ninguno de los dos.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| koyal-te-120m-gguf-q8 | 119,8 M | no disponible | no disponible | GGUF, repo de 0,1 GB |
| adalat-ai/koyal-te-120m-1.0 | no disponible | no disponible | no disponible | modelo base original |
| Alternativas ASR en telugu | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Solo soporta telugu; no hay informacion sobre otros idiomas.
- No hay licencia declarada en el Hub, lo que impide determinar si el uso comercial esta permitido.
- Al ser una cuantizacion Q8, puede existir una perdida menor de precision frente al modelo original, aunque no se documenta su impacto.
- El modelo es ASR, no un LLM: no genera texto libre, no razona ni soporta tool calling.
- No se publican benchmarks, por lo que no hay evidencia cuantitativa de calidad de transcripcion.
- El repositorio tiene 0 descargas y 0 likes, sin senales de validacion por parte de la comunidad.
- Requiere un runtime que soporte la arquitectura parakeet en GGUF; no funciona en runtimes genericos de LLM.
- Riesgo de alucinacion en transcripcion: no disponible (no hay datos sobre tasas de error).
- Sesgos conocidos: no disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/debdut/koyal-te-120m-gguf-q8
- Modelo base: https://huggingface.co/adalat-ai/koyal-te-120m-1.0
