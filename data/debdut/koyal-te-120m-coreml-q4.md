# debdut/koyal-te-120m-coreml-q4

## Resumen

koyal-te-120m-coreml-q4 es una version convertida y cuantizada a CoreML en precision Q4 del modelo de reconocimiento automatico del habla (ASR) adalat-ai/koyal-te-120m-1.0, publicada por el usuario debdut. Se trata de un modelo especializado en transcripcion de audio en telugu (escritura telugu), disenado para ejecucion local en dispositivos Apple mediante CoreML. El repositorio ocupa aproximadamente 0,1 GB y el artefacto cuantizado pesa 79,1 MB en disco.

El modelo emplea una arquitectura hibrida Conformer con decodificacion TDT-CTC (Token-and-Duration Transducer combinada con CTC), con 17 capas, dimension de modelo d_model=512, 80 bandas mel como entrada, factor de estride x4 y duraciones de 0 a 4. Procesa audio offline de 16 kHz mono y conserva decodificacion TDT voraz (greedy) con ortografia enriquecida (puntuacion y numerales). Su relevancia radica en que ofrece una huella muy reducida (79,1 MB) con un RTFx de 75,8x y un WER/CER de 9,57 % / 1,82 %, lo que lo hace apto para transcripcion en el dispositivo sin conexion en ecosistemas Apple.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conformer Hybrid TDT-CTC (17 capas, d_model=512, 80 mels, striding x4, duraciones 0-4) |
| Parametros totales | 120M (segun el nombre del modelo; no se detalla el desglose) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo ASR; audio offline de 16 kHz mono) |
| Tipos de cuantizacion | Q4 (CoreML) |
| Idiomas soportados | Telugu (escritura telugu) |
| Licencia | no disponible |
| Formato de pesos | CoreML (.mlmodelc) para pre_encode y encoder_ane_*; rnnt_decoder.safetensors |

## Arquitectura y entrenamiento

La arquitectura es un Conformer hibrido con decodificacion TDT-CTC. Consta de 17 capas con d_model=512, extraccion de caracteristicas con 80 bandas mel, estride x4 y un rango de duraciones de 0 a 4 para el decodificador TDT. El modelo procesa audio offline de 16 kHz mono y realiza decodificacion TDT voraz (greedy). La combinacion TDT-CTC permite emitir tokens y duraciones de forma conjunta, lo que resulta adecuado para transcripcion eficiente en el dispositivo.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. La model card tampoco detalla innovaciones adicionales de entrenamiento. El modelo original es adalat-ai/koyal-te-120m-1.0; esta version es una conversion y cuantizacion a CoreML Q4 realizada por debdut, con preservacion de las caracteristicas de decodificacion TDT voraz y ortografia enriquecida (puntuacion y numerales).

## Capacidades

- Reconocimiento automatico del habla (ASR) en telugu, con escritura telugu.
- Transcripcion de audio offline de 16 kHz mono.
- Decodificacion TDT voraz (greedy) con emision conjunta de tokens y duraciones.
- Ortografia enriquecida: preserva puntuacion y numerales en la salida.
- Ejecucion local en dispositivos Apple mediante CoreML (MLComputeUnits.all), con uso de la Neural Engine (encoder_ane_*).
- No se documentan capacidades de generacion de texto general, razonamiento, codigo, matematicas, vision, tool calling ni agentes.

## Casos de uso

- Transcripcion de voz en el dispositivo en aplicaciones iOS/macOS: el modelo puede integrarse mediante CoreML para convertir audio de 16 kHz mono en texto telugu sin conexion, gracias a su huella de 79,1 MB y a su ejecucion en la Neural Engine.
- Dictado offline en apps de notas: al procesar audio localmente con decodificacion TDT voraz y un RTFx de 75,8x, permite dictado en tiempo real o casi real sin enviar audio a la nube.
- Subtitulado de grabaciones en telugu: la preservacion de puntuacion y numerales facilita generar subtitulos legibles a partir de audio pregrabado.
- Procesamiento por lotes de archivos de audio en macOS: el bajo consumo de memoria (79,1 MB en pico) permite transcribir grandes volumenes de audio en equipos Apple sin GPU dedicada.
- Accesibilidad para hablantes de telugu: conversion de voz a texto en aplicaciones de accesibilidad que requieren funcionamiento sin red.
- Integracion en pipelines de transcripcion con requisitos de privacidad: al ejecutarse localmente, evita el envio de datos de audio a servicios externos, adecuado para entornos con datos sensibles.
- Prototipado rapido de ASR en telugu: el tiempo de carga de 2,02 s y el formato CoreML facilitan pruebas en aplicaciones de demostracion.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| WER global | 9,57 % |
| CER global | 1,82 % |
| RTFx | 75,8x |
| Tamano en disco | 79,1 MB |
| Tiempo de carga | 2,02 s |
| Memoria pico | 79,1 MB |

No se han publicado resultados de benchmarks comparativos con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria: memoria pico de 79,1 MB segun la model card; el artefacto en disco ocupa 79,1 MB.
- GPU recomendadas: no se especifican; el modelo esta orientado a CoreML con MLComputeUnits.all y uso de la Neural Engine (encoder_ane_*), por lo que el hardware objetivo son dispositivos Apple con Neural Engine.
- Compatibilidad con GPU consumer: no hay datos para GPU NVIDIA/AMD; el formato CoreML no es directamente ejecutable en esas plataformas.
- Opciones de despliegue: CoreML (carga de pre_encode.mlmodelc + encoder_ane_*.mlmodelc con MLComputeUnits.all y rnnt_decoder.safetensors). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: RTFx de 75,8x y tiempo de carga de 2,02 s segun la model card; no se detallan latencias absolutas por fragmento.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables en la informacion proporcionada.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| koyal-te-120m-coreml-q4 | 120M | no disponible | WER 9,57 %, CER 1,82 %, RTFx 75,8x | no disponible | Hugging Face (CoreML Q4) |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Solo soporta telugu (escritura telugu); no se documentan otros idiomas.
- Entrada restringida a audio offline de 16 kHz mono; no se especifica manejo de otras frecuencias o formatos.
- La licencia no esta disponible, por lo que no se puede confirmar el uso comercial sin consultar el modelo original adalat-ai/koyal-te-120m-1.0.
- El formato CoreML limita el despliegue a ecosistemas Apple; no hay pesos GGUF ni safetensors completos para otros runtimes.
- No se documentan sesgos conocidos ni tasas de alucinacion especificas; al ser un modelo ASR, los errores se manifiestan como sustituciones, inserciones o eliminaciones en la transcripcion (WER 9,57 %).
- No se dispone de informacion sobre el dataset de entrenamiento, lo que impide evaluar cobertura de acentos, ruido o dominios especificos.
- El repositorio tiene 0 descargas y 0 likes, y no se indica pipeline en los metadatos; la madurez y el soporte comunitario son limitados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/debdut/koyal-te-120m-coreml-q4
- Modelo original: https://huggingface.co/adalat-ai/koyal-te-120m-1.0
