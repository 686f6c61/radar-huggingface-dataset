# abishek-aiml/ada-stt-tamil-base

## Resumen

ADA-STT Tamil v0.1 es un modelo de reconocimiento automatico del habla (ASR) especializado en tamil, desarrollado por el usuario abishek-aiml. Se trata de un fine-tuning de OpenAI Whisper base (74 millones de parametros) convertido a formato CTranslate2 para inferencia eficiente en CPU mediante faster-whisper. El modelo resuelve el problema de la transcripcion de tamil de calidad en hardware modesto: segun la model card, funciona en un portatil convencional sin GPU ni conexion a internet, con un factor de tiempo real de 0,13 sobre 4 hilos de CPU y un consumo de unos 256 MB de RAM en cuantizacion int8.

La propuesta principal es que un modelo pequeno especializado supera a modelos mucho mayores en su dominio concreto. El autor reporta que ADA-STT v0.1 obtiene tasas de error de caracter (CER) de entre el 3,13% y el 10,68% en distintos conjuntos de prueba en tamil, superando a Whisper large-v3 (1.550 millones de parametros) en todos ellos. Esto lo hace relevante para despliegues en produccion con restricciones de latencia, coste o privacidad (procesamiento local), especialmente en contextos de telefonia, entornos con ruido y aplicaciones sin conectividad.

El modelo se entreno sobre 354 horas de audio abierto en tamil procedente de 766 hablantes, combinando Mozilla Common Voice, AI4Bharat Kathbath e IISc-MILE, con aumento de datos que simula canal telefonico de 8 kHz y ruido de fondo de 10 a 15 dB. La licencia es MIT, lo que facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper base), convertido a CTranslate2 |
| Parametros totales | 74 millones |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Ventanas de audio de 30 s nativas; recomendado fragmentar en trozos de 15 s o menos |
| Tipos de cuantizacion | int8 (CTranslate2); el repo ocupa 0,1 GB |
| Idiomas soportados | Tamil (ta) |
| Licencia | MIT |
| Formato de pesos | CTranslate2 (compatible con faster-whisper) |

## Arquitectura y entrenamiento

El modelo parte de la arquitectura Whisper base de OpenAI: un transformer encoder-decoder con 74 millones de parametros disenado originalmente para ASR multilingue. El fine-tuning se realizo sobre 354 horas de audio en tamil de 766 hablantes, usando Mozilla Common Voice Tamil (CC0 1.0), AI4Bharat Kathbath Tamil (CC BY 4.0) e IISc-MILE Tamil ASR corpus (OpenSLR 127, CC BY 2.0). Ademas se incorporaron 22.000 clips de LibriSpeech train-clean-100 en ingles, presumiblemente para preservar cierta robustez acustica. No se menciona el uso de RLHF ni DPO; se trata de un ajuste supervisado clasico con seleccion de checkpoints sobre el conjunto de desarrollo.

Una innovacion destacable es el aumento de datos orientado a condiciones reales de despliegue: durante el entrenamiento, el 30% de los clips se transformaron en audio de linea telefonica (canal de 8 kHz) y otro 30% recibieron ruido de fondo. El autor declara que ningun hablante ni frase de test aparece en entrenamiento, y que los checkpoints se eligieron solo con el conjunto de desarrollo. La conversion a CTranslate2 con cuantizacion int8 es la clave de la eficiencia en CPU, habilitando inferencia con faster-whisper en pipelines por lotes con VAD activo.

## Capacidades

- Transcripcion de voz a texto en tamil, incluyendo hablantes no vistos en entrenamiento.
- Robustez frente a audio de linea telefonica simulada (8 kHz) y ruido de fondo de 10 a 15 dB.
- Deteccion de silencio y ruido sin habla: segun la model card, el 0% de los clips sin voz generaron texto.
- Procesamiento por lotes con faster-whisper (BatchedInferencePipeline) y VAD integrado.
- Ejecucion en CPU sin GPU y sin conexion a internet.
- Manejo de grabaciones de varios minutos mediante fragmentacion en trozos de 15 s.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso (es un modelo puramente ASR).
- Capacidad multilingue limitada al tamil; para ingles el autor recomienda usar Whisper base original.
- No incluye modo thinking, vision ni audio generativo.

## Casos de uso

- Transcripcion local en portatiles sin GPU: el modelo permite dictado y transcripcion de reuniones en tamil directamente en el dispositivo, con un factor de tiempo real de 0,13 sobre 4 hilos de CPU y 256 MB de RAM, sin enviar audio a la nube.
- Atencion al cliente telefonica en tamil: gracias al entrenamiento con canal telefonico simulado de 8 kHz y ruido de 10 a 15 dB, es adecuado para transcribir llamadas de centros de contacto y alimentar sistemas de analitica o busqueda sobre conversaciones.
- Subtitulado y transcripcion de contenido audiovisual en tamil: con fragmentacion en trozos de 15 s y VAD activo, puede procesar grabaciones de varios minutos con un CER reportado del 4,1% en una grabacion de 3 minutos.
- Aplicaciones offline en zonas con conectividad limitada: al ejecutarse sin internet y con requisitos minimos de hardware, sirve para asistentes de voz o captura de notas en entornos rurales o dispositivos de bajo consumo.
- Investigacion en ASR para lenguas dravidicas: el modelo y sus resultados comparativos con Whisper large-v3 ofrecen una linea base reproducible para experimentos de fine-tuning en tamil y lenguas relacionadas.
- Preprocesamiento de corpus de voz: puede transcribir grandes volumenes de audio en tamil en servidores CPU sin GPU, reduciendo coste frente a alternativas de mayor tamano como Whisper large-v3, que segun el autor corre mas lento que tiempo real en la misma CPU.
- Accesibilidad: conversion de voz a texto en tamil para personas con discapacidad auditiva en aplicaciones de escritorio o moviles con recursos limitados.

## Benchmarks y rendimiento

Tasas de error de caracter (CER %, menor es mejor) reportadas por el autor sobre listas de prueba fijas, en CPU de portatil, int8, beam 5 y VAD activo. "Unseen" indica hablantes no vistos en entrenamiento.

| Conjunto de prueba | ADA-STT v0.1 (74M) | Whisper large-v3 (1.55B) | Whisper large-v3-turbo (809M) | Whisper small (244M) | Whisper base (74M) |
|---|---|---|---|---|---|
| Common Voice ta | 7,05 | 10,98 | 17,30 | 17,62 | 27,96 |
| Kathbath, hablantes no vistos | 5,12 | 11,33 | 15,92 | 19,05 | 32,02 |
| Kathbath, hablantes conocidos | 4,47 | 11,04 | 15,82 | 18,51 | 31,51 |
| IISc-MILE, hablantes no vistos | 4,54 | 13,79 | 16,58 | 19,66 | 30,62 |
| IISc-MILE, hablantes conocidos | 3,13 | 11,47 | 16,03 | 18,99 | 28,06 |
| FLEURS ta, clips sin digitos | 10,68 | 16,07 | 28,56 | 27,49 | 44,93 |
| Kathbath, linea telefonica | 6,53 | 13,00 | 18,32 | 20,86 | 35,86 |
| Kathbath, ruido 10 dB | 7,52 | 14,19 | 19,91 | 24,24 | 39,37 |
| Kathbath, linea telefonica y ruido | 7,18 | 13,99 | 19,64 | 23,40 | 39,08 |
| IISc-MILE, linea telefonica | 4,82 | 14,52 | 16,14 | 20,22 | 31,54 |

Rendimiento adicional reportado: factor de tiempo real (RTF) de 0,13 en CPU de portatil con 4 hilos e int8 (5 segundos de audio en unos 0,65 segundos); Whisper large-v3 presenta un RTF de 1,65 en la misma CPU. En una grabacion de 3 minutos, CER del 4,1%. Los clips de silencio y ruido sin habla no generaron texto (0%).

## Requisitos de hardware

- VRAM estimada: no requiere GPU; en int8 consume aproximadamente 256 MB de RAM.
- GPU recomendadas: no son necesarias. El modelo esta pensado para CPU; en GPU podria ejecutarse con CUDA mediante CTranslate2, pero el autor no reporta cifras.
- Compatibilidad con GPU de consumo: irrelevante para el caso de uso principal; cualquier GPU moderna podria alojarlo sobradamente dado su tamano.
- Opciones de despliegue: faster-whisper (BatchedInferencePipeline con VAD), CTranslate2, y el paquete `ada-speech` con CLI `ada-stt` y API `ada.stt.Transcriber`. No se menciona soporte nativo en vLLM, TGI ni Ollama.
- Latencia y throughput: RTF de 0,13 con 4 hilos de CPU e int8, es decir, aproximadamente 7,7 veces mas rapido que tiempo real. El autor indica que Whisper large-v3 corre mas lento que tiempo real (RTF 1,65) en el mismo hardware.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto de audio | CER en tamil (rango reportado) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ADA-STT Tamil v0.1 | 74M | Ventanas de 30 s nativas; recomendado 15 s | 3,13% a 10,68% | MIT | Hugging Face, formato CTranslate2 |
| Whisper base (OpenAI) | 74M | Ventanas de 30 s | 27,96% a 44,93% | MIT | Hugging Face, multiples formatos |
| Whisper small (OpenAI) | 244M | Ventanas de 30 s | 17,62% a 27,49% | MIT | Hugging Face, multiples formatos |
| Whisper large-v3 (OpenAI) | 1.550M | Ventanas de 30 s | 10,98% a 16,07% | MIT | Hugging Face, multiples formatos |
| Whisper large-v3-turbo (OpenAI) | 809M | Ventanas de 30 s | 15,82% a 28,56% | MIT | Hugging Face, multiples formatos |

Los datos de CER proceden de la model card del autor y corresponden a los conjuntos de prueba listados en la seccion de benchmarks. No se dispone de comparaciones con otros modelos ASR especificos para tamil (por ejemplo, modelos de AI4Bharat) en la informacion proporcionada.

## Limitaciones y advertencias

- Los numeros se transcriben como palabras en tamil (இருபத்தி நான்கு en lugar de 24) y el modelo no genera puntuacion.
- Entrenado sobre habla leida; llamadas telefonicas reales, solapamiento de hablantes y dialectos marcados no estan probados. Los resultados en telefonia y ruido son simulados.
- No se ha evaluado en frases que mezclan tamil e ingles (code-switching).
- Con ventanas de 30 segundos sin fragmentar, el modelo omite frases completas; es necesario usar VAD y trozos de 15 s o menos.
- Audio largo probado solo en grabaciones de pocos minutos, no en horas.
- Capacidad limitada al tamil; para ingles es preferible Whisper base original.
- Riesgo de alucinacion no cuantificado en la informacion disponible; el autor reporta 0% de texto en clips sin habla, pero no se detallan pruebas de sesgo.
- Sesgos conocidos: no disponibles en la informacion proporcionada; el corpus de entrenamiento (habla leida de Common Voice, Kathbath e IISc-MILE) puede no representar toda la variacion dialectal del tamil.
- Licencia MIT para los pesos, pero se solicita atribucion de los datos de entrenamiento (Common Voice CC0, Kathbath CC BY 4.0, IISc-MILE CC BY 2.0, LibriSpeech CC BY 4.0, FLEURS CC BY 4.0).
- Modelo con muy poca adopcion (58 descargas y 2 likes en el momento de la consulta); conviene validar su comportamiento en el dominio concreto antes de usarlo en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/abishek-aiml/ada-stt-tamil-base
- Modelo base: https://huggingface.co/openai/whisper-base
- Paper de Whisper (Radford et al., 2022): https://arxiv.org/abs/2212.04356 (referencia general de la arquitectura; no citado explicitamente en la model card)
- IISc-MILE, Subword Dictionary Learning and Segmentation Techniques for ASR in Tamil and Kannada: https://arxiv.org/abs/2207.13331
- IISc-MILE, Knowledge-driven Subword Grammar Modeling for ASR in Tamil and Kannada: https://arxiv.org/abs/2207.13333
- AI4Bharat Kathbath / IndicSUPERB (Javed et al., AAAI 2023): no se proporciona URL en la informacion disponible
- Mozilla Common Voice: no se proporciona URL en la informacion disponible
- Google FLEURS: no se proporciona URL en la informacion disponible
- faster-whisper: no se proporciona URL en la informacion disponible
- Paquete `ada-speech`: no se proporciona URL en la informacion disponible
