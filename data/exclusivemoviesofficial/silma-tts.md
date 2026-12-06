# ExclusiveMoviesOfficial/silma-tts

## Resumen

SILMA TTS v1 es un modelo de síntesis de voz (text-to-speech) bilingüe arabe-ingles de 150 millones de parametros, desarrollado por SILMA AI. Se construye sobre la arquitectura de difusion F5-TTS y fue preentrenado desde cero con decenas de miles de horas de datos publicos y propietarios. Su proposito es ofrecer sintesis de voz de alta fidelidad con clonacion de voz instantanea en un paquete ligero, pensado para entornos con recursos limitados y para uso tanto de investigacion como comercial.

El modelo destaca por su reducido tamano (150M parametros), su soporte nativo de arabe fusha/MSA con diacritizacion completa (tashkeel) y su licencia Apache 2.0, poco habitual en el espacio de TTS de calidad. Con un factor de tiempo real (RTF) de aproximadamente 0,12 en una RTX 4090, esta orientado a aplicaciones de baja latencia y despliegue en produccion.

La relevancia actual radica en la escasez de modelos TTS abiertos con buen rendimiento en arabe y en la posibilidad de clonar una voz con menos de 8 segundos de audio de referencia, todo ello sin restricciones comerciales derivadas de la licencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | F5-TTS (difusion, compatible con F5-TTS v1.1.7) |
| Parametros totales | 150M |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles (en), arabe (ar) |
| Licencia | Apache 2.0 |
| Formato de pesos | checkpoint PyTorch (model.pt), config.yaml, vocab.txt |

## Arquitectura y entrenamiento

SILMA TTS se basa en la arquitectura de difusion de F5-TTS, un enfoque de sintesis de voz no autorregresivo que genera audio mediante un proceso de difusion condicionado por texto. El modelo es 100% compatible con F5-TTS v1.1.7, lo que permite reutilizar el codigo de entrenamiento, las herramientas y el ecosistema de la comunidad de F5-TTS. Fue preentrenado desde cero con decenas de miles de horas de datos publicos y propietarios de alta calidad.

El modelo incorpora normalizacion de texto mediante NeMo Text Processing y soporte completo de diacritizacion arabe (tashkeel), lo que mejora la precision de pronunciacion en contextos ambiguos. La clonacion de voz se realiza con audio de referencia de menos de 8 segundos, y el texto de referencia puede proporcionarse o transcribirse automaticamente en el momento de la inferencia. No se detallan en la informacion disponible el numero exacto de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Sintesis de voz de alta fidelidad en arabe e ingles.
- Clonacion de voz instantanea con menos de 8 segundos de audio de referencia.
- Soporte nativo de arabe fusha/MSA con y sin diacriticos (tashkeel).
- Normalizacion de texto mediante NeMo Text Processing.
- Baja latencia, con RTF aproximado de 0,12 en GPU RTX 4090.
- Generacion de audio a partir de texto con control de velocidad (parametro speed).
- Posibilidad de transcribir automaticamente el audio de referencia si no se proporciona el texto.
- No se documentan capacidades de tool calling, agentes, vision ni audio de entrada mas alla de la referencia de voz.

## Casos de uso

- Clonacion de voz para doblaje y localizacion: con menos de 8 segundos de audio de referencia se puede replicar una voz concreta para generar versiones en arabe e ingles de un mismo contenido, manteniendo el timbre del hablante original.
- Lectura de textos largos en arabe con diacriticos: el soporte de tashkeel permite generar pronunciaciones precisas en contenido religioso, educativo o literario donde la vocalizacion es critica.
- Asistentes de voz de baja latencia: con un RTF de 0,12 en RTX 4090, el modelo es adecuado para respuestas habladas en tiempo casi real dentro de aplicaciones conversacionales.
- Accesibilidad y lectura de pantalla: sintesis de voz natural para convertir articulos, documentos o notificaciones en audio en ingles y arabe, con un modelo ligero que puede ejecutarse en entornos con recursos limitados.
- Generacion de audiolibros y podcasts: produccion de narraciones con una voz clonada consistente a lo largo de horas de contenido, usando el audio de referencia del narrador.
- Prototipado e investigacion en TTS: al ser compatible con F5-TTS v1.1.7, sirve como punto de partida para fine-tuning con datasets propios y para experimentacion academica sin restricciones de licencia.
- Sistemas de atencion al cliente con voz: generacion de respuestas habladas personalizadas con la voz de la marca en entornos de call center o IVR, en ingles y arabe.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato de rendimiento proporcionado es el RTF (factor de tiempo real) de aproximadamente 0,12 medido en una GPU RTX 4090, que indica que el modelo genera audio unas 8 veces mas rapido que el tiempo real en ese hardware.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 150M parametros el modelo es muy ligero y cabe holgadamente en GPUs de consumo.
- GPU recomendadas: RTX 4090 para el RTF reportado de 0,12; el reducido tamano permite su uso en GPUs de gama media y en CPU, aunque no se documentan latencias para estos casos.
- Cabe en GPU de consumo: si, por su tamano de 150M parametros y un repositorio de 2,6 GB.
- Opciones de despliegue: libreria propia `silma-tts` (pip), aplicacion Gradio (`silma-tts-app`), integracion con el pipeline de entrenamiento de F5-TTS v1.1.7. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, que no aplican a un modelo de difusion TTS.
- Latencia y throughput: RTF aproximado de 0,12 en RTX 4090; no se proporcionan mas cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Licencia | Clonacion de voz | Notas |
|---|---|---|---|---|---|
| SILMA TTS v1 | 150M | en, ar | Apache 2.0 | Si (<8 s) | Basado en F5-TTS, RTF 0,12 en RTX 4090 |
| F5-TTS | no disponible | en, zh (segun proyecto base) | no disponible | Si | Arquitectura base sobre la que se construye SILMA TTS |
| Alternativas TTS abiertas | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la informacion proporcionada |

No se dispone de datos de benchmarks ni de especificaciones detalladas de modelos alternativos en la informacion proporcionada para establecer una comparativa cuantitativa fiable.

## Limitaciones y advertencias

- Solo soporta dos idiomas (ingles y arabe); no hay soporte documentado para castellano ni otras lenguas.
- Riesgo de alucinacion y artefactos en la sintesis, habitual en modelos de difusion TTS, especialmente con textos largos o fuera de dominio.
- La clonacion de voz plantea riesgos de uso indebido (suplantacion de identidad, deepfakes); la licencia permisiva no exime de responsabilidad etica y legal en el uso del modelo.
- No se documentan sesgos especificos del dataset de entrenamiento, pero al usar datos publicos y propietarios puede heredar sesgos de acento, genero o registro.
- No se especifican limitaciones de longitud de contexto ni de texto de entrada; conviene validar el comportamiento con entradas largas.
- La licencia Apache 2.0 permite uso comercial, pero el autor remite a sus modelos comerciales para casos avanzados; conviene revisar los terminos del proyecto F5-TTS subyacente.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que la validacion por parte de la comunidad es practicamente inexistente.
- La fecha de creacion indicada (2026-12-06) resulta anomala y conviene verificarla antes de confiar en metadatos temporales.

## Enlaces

- Hugging Face: https://huggingface.co/ExclusiveMoviesOfficial/silma-tts
- Repositorio GitHub: https://github.com/SILMA-AI/silma-tts
- Demo en HF Space: https://huggingface.co/spaces/silma-ai/silma-tts-v1-demo
- Web del desarrollador: https://silma.ai
- Modelos comerciales: https://silma.ai/arabic-text-to-speech
- Proyecto base F5-TTS: https://github.com/SWivid/F5-TTS
- Release F5-TTS v1.1.7: https://github.com/SWivid/F5-TTS/releases/tag/1.1.7
- Guia de entrenamiento F5-TTS: https://github.com/SWivid/F5-TTS/tree/main/src/f5_tts/train
