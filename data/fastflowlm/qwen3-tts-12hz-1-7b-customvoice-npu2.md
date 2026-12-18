# FastFlowLM/Qwen3-TTS-12Hz-1.7B-CustomVoice-NPU2

## Resumen

Qwen3-TTS-12Hz-1.7B-CustomVoice-NPU2 es una variante del modelo de texto a voz Qwen3-TTS-12Hz-1.7B-CustomVoice, publicada por el usuario FastFlowLM en Hugging Face. El modelo original lo desarrolla Qwen (Alibaba) y esta variante se distribuye con el sufijo NPU2, lo que sugiere un empaquetado orientado a aceleradores NPU, aunque la model card no detalla cambios respecto al modelo base. El repositorio ocupa 2,7 GB y se distribuye en formato safetensors con licencia Apache 2.0.

El modelo resuelve la sintesis de voz controlable mediante instrucciones en lenguaje natural: permite ajustar timbre, emocion, prosodia y velocidad, y ofrece nueve timbres predefinidos que cubren combinaciones de genero, edad, idioma y dialecto. Su relevancia actual radica en la arquitectura de generacion en streaming de doble pista, que reduce la latencia extremo a extremo hasta 97 ms, y en el tokenizador acustico Qwen3-TTS-Tokenizer-12Hz, que comprime la senal de voz a 12 Hz manteniendo informacion paralinguistica.

La arquitectura es un modelo de lenguaje discreto con multiples codebooks (multi-codebook LM) de extremo a extremo, con 1,7B de parametros, que evita el esquema clasico LM+DiT y sus cuellos de botella de informacion. El modelo cubre diez idiomas principales: chino, ingles, japones, coreano, aleman, frances, ruso, portugues, espanol e italiano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LM discreto multi-codebook de extremo a extremo (Qwen3-TTS) |
| Parametros totales | 1,7B |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Chino, ingles, japones, coreano, aleman, frances, ruso, portugues, espanol e italiano |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Tamano del repositorio | 2,7 GB |
| Tokenizador acustico | Qwen3-TTS-Tokenizer-12Hz (12 Hz) |
| Tarea (pipeline) | text-to-speech |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura de LM discreto con multiples codebooks que modela la voz de extremo a extremo, prescindiendo del esquema tradicional de LM mas difusion (DiT). Segun la model card, esto elimina los cuellos de botella de informacion y los errores en cascada propios de los pipelines LM+DiT, y mejora la eficiencia de generacion. La representacion acustica se apoya en el tokenizador Qwen3-TTS-Tokenizer-12Hz, que codifica la voz en codigos a 12 Hz y los decodifica de vuelta mediante una arquitectura ligera no-DiT, preservando informacion paralinguistica y caracteristicas del entorno acustico.

La generacion en streaming se basa en una arquitectura hibrida de doble pista (Dual-Track) que permite, con un unico modelo, tanto generacion en streaming como no streaming. La model card indica que puede emitir el primer paquete de audio tras introducir un solo caracter, con una latencia extremo a extremo de hasta 97 ms. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Sintesis de voz (text-to-speech) en diez idiomas: chino, ingles, japones, coreano, aleman, frances, ruso, portugues, espanol e italiano.
- Control de estilo mediante instrucciones en lenguaje natural: timbre, emocion, prosodia y velocidad de habla.
- Nueve timbres predefinidos (premium timbres) con combinaciones de genero, edad, idioma y dialecto.
- Generacion en streaming y no streaming con el mismo modelo.
- Baja latencia: primer paquete de audio tras un solo caracter, hasta 97 ms extremo a extremo.
- Comprension contextual del texto para adaptar tono, ritmo y expresion emocional segun la semantica.
- Robustez mejorada frente a texto de entrada ruidoso.
- Perfiles de voz dialectales adicionales.
- No se menciona soporte de tool calling, agentes ni vision en la informacion disponible.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede generar respuestas habladas con tono y emocion ajustados mediante instrucciones, y su generacion en streaming con latencia de hasta 97 ms permite conversaciones en tiempo real por telefonia o chat de voz.
- Audiolibros y narracion: con nueve timbres predefinidos y control de prosodia y velocidad, se puede asignar una voz distinta a cada personaje y ajustar el ritmo de lectura por capitulo.
- Asistentes de voz en dispositivos: la variante NPU2 apunta a despliegue en aceleradores NPU, adecuada para asistentes embebidos que requieren baja latencia y consumo reducido.
- Localizacion de contenido audiovisual: el soporte de diez idiomas permite doblar videos o tutoriales manteniendo el estilo de voz original mediante instrucciones de timbre y emocion.
- Sistemas de anuncios y avisos dinamicos: la generacion en streaming permite sintetizar mensajes largos por fragmentos sin esperar a la sintesis completa, util en megafonia, transporte publico o interfaces de voz.
- Prototipado de interfaces conversacionales: los desarrolladores pueden generar voces con caracteristicas concretas (edad, genero, dialecto) sin grabar locuciones, acelerando pruebas de UX de voz.
- Accesibilidad: conversion de texto a voz con control de velocidad y tono para lectores de pantalla y contenido educativo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Con 1,7B de parametros y pesos en safetensors de 2,7 GB en el repositorio, la inferencia en precision completa requeriria del orden de 3,4 GB solo para pesos (estimacion a partir del tamano, no confirmada por el autor).
- GPU recomendadas: no disponible. La variante NPU2 sugiere despliegue en aceleradores NPU, pero la model card no especifica modelos de hardware compatibles.
- Cabe en GPU de consumo: no confirmado. Por tamano de pesos (2,7 GB en el repositorio), es plausible en GPUs de consumo con 8 GB o mas, pero no hay datos oficiales.
- Opciones de despliegue: la model card menciona el paquete qwen-tts y vLLM para la carga de pesos; tambien se ofrecen comandos de descarga via ModelScope y huggingface-cli.
- Latencia y throughput: latencia extremo a extremo de hasta 97 ms en streaming (dato del autor). Throughput no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Streaming | Control por instrucciones | Licencia |
|---|---|---|---|---|---|
| Qwen3-TTS-12Hz-1.7B-CustomVoice (esta variante NPU2) | 1,7B | 10 | Si | Si | Apache 2.0 |
| Qwen3-TTS-12Hz-1.7B-VoiceDesign | 1,7B | 10 | Si | Si (diseno de voz por descripcion) | Apache 2.0 |
| Qwen3-TTS-12Hz-1.7B-Base | 1,7B | 10 | Si | No (clonacion de voz en 3 s) | Apache 2.0 |
| Qwen3-TTS-12Hz-0.6B-CustomVoice | 0,6B | 10 | Si | No | Apache 2.0 |

La comparativa se limita a la familia Qwen3-TTS porque la informacion proporcionada no incluye datos de modelos de terceros. Frente a VoiceDesign, esta variante se centra en control de estilo sobre timbres predefinidos en lugar de diseno de voz por descripcion; frente a Base, anade control por instrucciones pero no clonacion de voz; frente a la variante de 0,6B, duplica parametros y anade control por instrucciones.

## Limitaciones y advertencias

- La model card no detalla las diferencias de esta variante NPU2 respecto al modelo Qwen3-TTS-12Hz-1.7B-CustomVoice original; conviene verificar compatibilidad de hardware antes de usarla en produccion.
- No hay informacion sobre sesgos de voz, acentos o calidad por idioma; el espanol esta soportado pero no se ofrecen metricas especificas.
- Riesgo de alucinacion o artefactos acusticos en texto ruidoso: el autor afirma robustez mejorada, pero no publica evaluaciones al respecto.
- No se especifica la longitud maxima de texto por peticion ni el contexto del modelo.
- La licencia Apache 2.0 permite uso comercial, pero no se detallan restricciones adicionales sobre clonacion o uso de voces.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de calidad ni mantenimiento.
- No se han publicado benchmarks en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/FastFlowLM/Qwen3-TTS-12Hz-1.7B-CustomVoice-NPU2
- Modelo original (referenciado en la model card): https://huggingface.co/Qwen/Qwen3-TTS-12Hz-1.7B-CustomVoice
- Tokenizador: https://huggingface.co/Qwen/Qwen3-TTS-Tokenizer-12Hz
- Paper referenciado en tags: arxiv:2601.15621 (https://arxiv.org/abs/2601.15621)
- Imagen de introduccion: https://qianwen-res.oss-cn-beijing.aliyuncs.com/Qwen3-TTS-Repo/qwen3_tts_introduction.png
- Diagrama de arquitectura: https://qianwen-res.oss-cn-beijing.aliyuncs.com/Qwen3-TTS-Repo/overview.png
