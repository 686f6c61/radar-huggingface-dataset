# algoscienceacademy/Qwen3-TTS-12Hz-0.6B-Base

## Resumen

Qwen3-TTS-12Hz-0.6B-Base es un modelo de sintesis de voz (text-to-speech) de la familia Qwen3-TTS, desarrollado originalmente por el equipo Qwen (Alibaba) y distribuido en este repositorio por el usuario algoscienceacademy. Resuelve el problema de la generacion de habla natural multilingue con clonacion de voz rapida y controlable, y resulta relevante porque combina una latencia de streaming muy baja (hasta 97 ms) con clonacion de voz a partir de tan solo 3 segundos de audio de referencia.

El checkpoint Base esta pensado para clonacion de voz rapida a partir de un audio proporcionado por el usuario. El modelo se apoya en un tokenizador acustico propio (Qwen3-TTS-Tokenizer-12Hz) que logra compresion acustica eficiente y modelado semantico de alta dimension, sobre una arquitectura end-to-end de LM discreto con multiples codebooks.

Con 914.643.008 parametros reales (el nombre comercial indica 0.6B) y un tamano de repositorio de 2,5 GB, es un modelo relativamente ligero para TTS de calidad, lo que facilita su despliegue en infraestructura moderada. Cubre 10 idiomas y se publica bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LM discreto end-to-end con multiples codebooks (discrete multi-codebook LM) sobre tokenizador Qwen3-TTS-Tokenizer-12Hz |
| Parametros totales | 914.643.008 (segun safetensors) |
| Parametros activos | no disponible (no es MoE segun la informacion) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | chino, ingles, japones, coreano, aleman, frances, ruso, portugues, espanol, italiano (mas perfiles dialectales) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura end-to-end de modelo de lenguaje discreto con multiples codebooks, que modela el habla como una secuencia de tokens acusticos discretos generados por el tokenizador propio Qwen3-TTS-Tokenizer-12Hz. Este tokenizador realiza compresion acustica eficiente y modelado semantico de alta dimension, lo que permite representar el audio de forma compacta y reconstruirlo con fidelidad. El enfoque end-to-end evita pipelines separados de texto a fonema y de fonema a audio.

Segun la model card, la familia Qwen3-TTS se entreno sobre mas de 5 millones de horas de datos de habla en 10 idiomas. El checkpoint Base esta orientado a clonacion de voz a partir de audio de referencia. No se detalla en la informacion disponible la composicion exacta del dataset, el numero de tokens de entrenamiento ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se especifican innovaciones adicionales como decodificacion especulativa o atencion lineal; la innovacion destacada es la generacion en streaming de muy baja latencia (97 ms) y el control por instrucciones en lenguaje natural.

## Capacidades

- Sintesis de voz multilingue en 10 idiomas (chino, ingles, japones, coreano, aleman, frances, ruso, portugues, espanol, italiano) con perfiles dialectales.
- Clonacion de voz rapida a partir de unos 3 segundos de audio de referencia.
- Control de atributos acusticos multidimensionales mediante instrucciones en lenguaje natural (description-based control).
- Generacion en streaming con latencia end-to-end de hasta 97 ms, apta para interaccion en tiempo real.
- Representacion acustica eficiente mediante el tokenizador Qwen3-TTS-Tokenizer-12Hz.
- Manejo de texto complejo, incluyendo formulas matematicas y simbolos especiales en la sintesis.
- No se documenta soporte de tool calling, function calling ni razonamiento multi-paso (no aplica a un modelo TTS).
- No se documenta capacidad de vision ni de audio de entrada mas alla del audio de referencia para clonacion.

## Casos de uso

- Clonacion de voz para locucion personalizada: el modelo genera habla con la voz del usuario a partir de 3 segundos de referencia, util para audiolibros, narracion o contenido de marca con identidad vocal consistente.
- Asistentes de voz en tiempo real: gracias a la latencia de streaming de 97 ms, encaja en agentes conversacionales donde la respuesta hablada debe ser inmediata.
- Atencion al cliente automatizada: sintesis multilingue para IVR y respuestas habladas en 10 idiomas, con control de tono y estilo mediante instrucciones.
- Doblaje y localizacion de contenido: generacion de pistas de audio en varios idiomas manteniendo perfiles de voz, adecuado para video y e-learning.
- Accesibilidad: conversion de texto a voz natural para lectores de pantalla y aplicaciones de asistencia a personas con discapacidad visual.
- Produccion de contenido educativo: narracion de materiales con control de atributos acusticos (velocidad, enfasis, estilo) mediante descripciones en lenguaje natural.
- Prototipado de interfaces de voz: integracion rapida en demos y productos mediante la libreria qwen-tts y el espacio de Hugging Face.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente reporta la latencia de streaming end-to-end de 97 ms y el entrenamiento sobre mas de 5 millones de horas de audio, sin cifras comparativas de metricas como MOS, WER o similares.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 914 millones de parametros en bfloat16 el peso de los pesos ronda los 1,8 GB, por lo que la VRAM necesaria sera moderada pero depende del codigo de inferencia y del tokenizador.
- GPU recomendadas: no especificadas; el ejemplo oficial usa `device_map="cuda:0"` con `torch.bfloat16` y `flash_attention_2`.
- Compatibilidad con GPU de consumo: no confirmada en la informacion; por tamano de parametros es plausible en GPUs consumer con VRAM suficiente, pero no se aporta dato oficial.
- Opciones de despliegue: libreria oficial `qwen-tts` (con soporte opcional de flash-attn); no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: latencia end-to-end de streaming de hasta 97 ms segun la model card; throughput no disponible.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de rendimiento ni especificaciones de modelos alternativos de TTS que permitan una comparacion rigurosa de parametros, contexto, rendimiento y licencia.

## Limitaciones y advertencias

- Riesgo de uso indebido de la clonacion de voz: la capacidad de clonar con 3 segundos de audio exige consentimiento explicito y controles eticos y legales en produccion.
- Sesgos potenciales derivados de los datos de entrenamiento (5 millones de horas) no documentados en la informacion disponible.
- Riesgo de alucinacion o artefactos en la sintesis ante texto anomalo, idiomas poco representados o referencias de audio de baja calidad.
- Cobertura limitada a 10 idiomas; otros idiomas no estan soportados oficialmente.
- Longitud de contexto y limites de texto de entrada no documentados.
- Licencia Apache 2.0 permite uso comercial, pero no se detallan restricciones adicionales especificas del modelo.
- Repositorio redistribuido por un tercero (algoscienceacademy) con 0 descargas y 0 likes; conviene verificar la integridad frente al repositorio oficial Qwen.
- No se documentan cuantizaciones oficiales ni soporte en motores de inferencia alternativos, lo que limita opciones de optimizacion.

## Enlaces

- Hugging Face (este repositorio): https://huggingface.co/algoscienceacademy/Qwen3-TTS-12Hz-0.6B-Base
- Informe tecnico (arXiv): https://huggingface.co/papers/2601.15621
- Repositorio GitHub: https://github.com/QwenLM/Qwen3-TTS
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/Qwen/Qwen3-TTS
- Repositorio oficial del checkpoint: https://huggingface.co/Qwen/Qwen3-TTS-12Hz-0.6B-Base
