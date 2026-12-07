# kevinhermawan/whisper-small.en-CoreAI

## Resumen

Whisper small.en es un modelo de reconocimiento automatico del habla (ASR) desarrollado originalmente por OpenAI y publicado en 2022 dentro del trabajo "Robust Speech Recognition via Large-Scale Weak Supervision". Esta ficha concreta corresponde a la version convertida por Kevin Hermawan al formato CoreAI de Apple, pensada para ejecucion en dispositivo (on-device) en el ecosistema Apple. El modelo original es un transformer encoder-decoder de aproximadamente 244 millones de parametros, especializado exclusivamente en ingles y entrenado sobre una gran cantidad de audio debilmente supervisado.

La conversion a CoreAI descompone el modelo en tres artefactos: un extractor de caracteristicas log-mel, un encoder y un decoder, con pesos en float16 (salvo el extractor, que calcula en float32). El objetivo es permitir la transcripcion de audio directamente en el dispositivo sin depender de servicios en la nube, lo que resulta relevante para aplicaciones de privacidad, latencia baja y funcionamiento offline. El repositorio ocupa aproximadamente 0,5 GB y se distribuye bajo licencia MIT.

Es relevante ahora porque el formato CoreAI permite aprovechar aceleracion hardware en plataformas Apple, y porque la version small.en de Whisper ofrece un equilibrio razonable entre calidad de transcripcion y coste computacional, adecuado para dispositivos de consumo. No obstante, conviene subrayar que este repositorio no es un modelo nuevo: es una reempaquetado de un modelo de 2022 para un runtime especifico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper) |
| Parametros totales | aproximadamente 244 millones (modelo base whisper-small) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | ventana de audio de 30 s por inferencia (16 kHz mono) |
| Tipos de cuantizacion | float16 en encoder y decoder; float32 en el extractor de caracteristicas |
| Idiomas soportados | ingles (en) |
| Licencia | MIT (Copyright (c) 2022 OpenAI) |
| Formato de pesos | CoreAI (`features.aimodel`, `encoder.aimodel`, `decoder.aimodel`), mas `tokens.json` y `manifest.json` |

## Arquitectura y entrenamiento

El modelo base sigue la arquitectura Whisper: un transformer encoder-decoder que recibe espectrogramas log-mel de 30 segundos y 16 kHz mono y genera tokens de texto autoregresivamente. El decoder emplea atencion cruzada sobre las claves y valores de cada capa del encoder, y el modelo incluye cabezas de alineacion (alignment heads) que permiten obtener marcas temporales a nivel de palabra. La variante small.en esta entrenada exclusivamente con audio en ingles y dispone de aproximadamente 244 millones de parametros.

En cuanto al entrenamiento, el trabajo original de OpenAI utilizo supervision debil a gran escala sobre cientos de miles de horas de audio con transcripciones ruidosas, sin un pipeline de RLHF especifico documentado en la informacion disponible. La conversion a CoreAI no reentrena el modelo: solo transforma los pesos y separa el grafo en tres modulos. Segun la model card, en la grabacion de prueba `jfk.flac` de OpenAI los tokens generados en modo greedy coinciden con los de `generate` de Transformers, lo que indica una conversion fiel en ese caso concreto. El extractor de caracteristicas calcula en float32 y entrega log-mel en float16; encoder y decoder operan en float16.

## Capacidades

- Reconocimiento automatico del habla en ingles sobre ventanas de 30 segundos.
- Transcripcion con marcas temporales a nivel de palabra gracias a las cabezas de alineacion expuestas por el decoder.
- Extraccion de caracteristicas log-mel integrada como modulo independiente (`features.aimodel`).
- Ejecucion on-device en el runtime CoreAI de Apple, sin dependencia de red.
- Generacion autoregresiva de tokens compatible con decodificacion greedy (verificada contra Transformers en `jfk.flac`).
- No soporta tool calling ni function calling.
- No incorpora modo de razonamiento extendido ni etiquetas think.
- No dispone de capacidades de vision ni de audio mas alla del propio ASR.
- Multilingue: no, unicamente ingles.

## Casos de uso

- Transcripcion de notas de voz en aplicaciones iOS o macOS: el modelo procesa fragmentos de hasta 30 segundos en el dispositivo, lo que evita enviar audio a servidores y preserva la privacidad del usuario.
- Subtitulado local de reuniones o clases grabadas en ingles: la salida con marcas temporales de las cabezas de alineacion permite generar subtitulos sincronizados sin conexion.
- Dictado por voz en editores de texto: la latencia baja del procesamiento on-device y el tamano contenido (0,5 GB de repositorio) lo hacen viable en portatiles y telefonos de gama alta.
- Busqueda sobre archivos de audio: transcribir previamente una biblioteca de grabaciones en ingles para indexar el texto y habilitar busqueda semantica local.
- Asistentes de accesibilidad: conversion de voz a texto en tiempo real para personas con dificultades auditivas, ejecutandose integramente en el dispositivo.
- Preprocesado de datasets de audio en pipelines de investigacion: usar el modelo como etiquetador automatico de grabaciones en ingles antes de un entrenamiento posterior, siempre que la licencia MIT y la calidad del modelo small sean suficientes.
- Prototipos de agentes de voz: combinar la transcripcion on-device con un LLM local para construir asistentes conversacionales que no salgan del dispositivo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente indica que los tokens greedy de la conversion coinciden con los de `generate` de Transformers sobre `jfk.flac`, lo que es una prueba de fidelidad de la conversion, no una medida de calidad ASR.

## Requisitos de hardware

- VRAM o memoria unificada estimada: el repositorio ocupa 0,5 GB; en ejecucion, con pesos float16 y activaciones, es razonable esperar un consumo en el rango de 1 a 2 GB, aunque no se proporciona una cifra oficial.
- GPU recomendadas: al tratarse de un formato CoreAI, el destino natural son los chips Apple (serie M y A) con aceleracion Neural Engine o GPU integrada; no se documenta soporte para A100, H100 ni RTX 4090 en este repositorio.
- Cabe en GPU de consumo: si, en el ecosistema Apple; en GPUs NVIDIA no hay soporte documentado para el formato CoreAI.
- Opciones de despliegue: runtime CoreAI de Apple; para el modelo original en otros entornos, Transformers, faster-whisper, whisper.cpp o llama.cpp no aplican directamente a estos pesos.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto de audio | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| whisper-small.en-CoreAI (esta ficha) | aprox. 244 M | 30 s | ingles | MIT | CoreAI |
| openai/whisper-small.en | aprox. 244 M | 30 s | ingles | MIT | safetensors / PyTorch |
| openai/whisper-small | aprox. 244 M | 30 s | multilingue | MIT | safetensors / PyTorch |
| openai/whisper-base.en | aprox. 74 M | 30 s | ingles | MIT | safetensors / PyTorch |

La comparativa se limita a variantes de la misma familia porque no se dispone de datos de benchmarks de esta conversion que permitan contrastarla con modelos ASR de otros autores.

## Limitaciones y advertencias

- Solo reconoce ingles; el audio en otros idiomas producira transcripciones incorrectas o traducciones no deseadas.
- Ventana fija de 30 segundos por inferencia: los audios mas largos requieren segmentacion externa.
- Riesgo de alucinacion tipico de Whisper en silencios, ruido o audio musical, con posibles repeticiones o frases inventadas.
- Sesgos heredados del entrenamiento con supervision debil: peor rendimiento en acentos no estandar, audio con ruido y dominios especializados (medico, legal, tecnico).
- La licencia MIT permite uso comercial, pero el aviso de la model card aclara que el repositorio no esta afiliado ni respaldado por Apple u OpenAI.
- El formato CoreAI limita la portabilidad: no es directamente utilizable en entornos fuera del ecosistema Apple sin reconversion.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso en produccion ni validacion comunitaria.
- No se documentan tasas de error (WER) para esta conversion concreta; la fidelidad verificada se limita a una unica grabacion de prueba.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/kevinhermawan/whisper-small.en-CoreAI
- Modelo base: https://huggingface.co/openai/whisper-small.en
- Paper original: https://arxiv.org/abs/2212.04356
