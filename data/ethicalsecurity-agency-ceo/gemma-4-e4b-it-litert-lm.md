# EthicalSecurity-Agency-ceo/gemma-4-E4B-it-litert-lm

## Resumen

Gemma 4 E4B it-litert-lm es una redistribución del modelo Gemma 4 E4B instruct de Google, publicada por EthicalSecurity-Agency-ceo, empaquetada en el formato `.litertlm` para su uso con el framework LiteRT-LM. LiteRT-LM es una capa de orquestación construida sobre LiteRT, el runtime multiplataforma de Google que ofrece aceleración por hardware mediante XNNPack para CPU y ML Drift para GPU, e incluye gestión de KV-cache, plantillas de prompt y function calling. El objetivo es desplegar el modelo en Android, iOS, escritorio, IoT y web sin conexión a internet.

El archivo del modelo ocupa 3,66 GB e incluye un decodificador de texto con 2,24 GB de pesos y 0,67 GB de parámetros de embedding. Los pesos principales se mantienen siempre en memoria, mientras que los embeddings se mapean en memoria, lo que reduce el consumo de RAM en algunas plataformas. Los modelos de visión y audio se cargan bajo demanda. El modelo soporta hasta 32k tokens de contexto y está pensado para casos de uso en dispositivo con privacidad por diseño.

La relevancia de esta ficha radica en que se trata de una cuantización específica para edge computing de un modelo pequeño de la familia Gemma 4, con licencia Apache 2.0 y sin necesidad de infraestructura en la nube. No obstante, la información pública disponible sobre el modelo base es limitada y muchos datos técnicos no están confirmados en la documentación proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Gemma 4 E4B; familia Gemma de Google) |
| Parametros totales | no disponible (pesos del decodificador: 2,24 GB; embeddings: 0,67 GB) |
| Parametros activos | no disponible |
| Longitud de contexto | 32k tokens (soportado por LiteRT-LM) |
| Tipos de cuantizacion | formato `.litertlm` (cuantización específica de LiteRT-LM; no se detalla el esquema exacto) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.litertlm` (LiteRT-LM); tamano del archivo 3,66 GB |
| Modelo base | google/gemma-4-E4B-it |
| Libreria | litert-lm |
| Tamano del repo | 12,8 GB |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura interna del modelo base Gemma 4 E4B en la documentación proporcionada. La model card indica que Gemma es una familia de modelos ligeros de Google construidos con la misma investigación y tecnología que los modelos Gemini, y que esta variante E4B es pequeña y adecuada para casos de uso en dispositivo. No se especifica si emplea transformer denso, MoE, SSM o arquitectura híbrida, ni el número de tokens de entrenamiento, la composición del dataset o si hubo fases de RLHF o DPO.

La innovación técnica destacable de esta publicación es el empaquetado en `.litertlm` para LiteRT-LM, que integra aceleración por hardware (XNNPack en CPU, ML Drift en GPU), gestión de KV-cache, plantillas de prompt y function calling. El framework mantiene los pesos principales en memoria y mapea los embeddings, y carga los modelos de visión y audio bajo demanda para reducir el consumo de memoria. La model card menciona que el modelo soporta hasta 32k tokens de contexto y que las inferencias en CPU se aceleran con el delegado XNNPACK de LiteRT con 4 hilos.

## Capacidades

- Generación de texto en dispositivo, sin necesidad de conexión a internet.
- Capacidades multimodales: la model card menciona modelos de visión y audio que se cargan bajo demanda, lo que implica soporte de entrada de imagen y audio.
- Function calling y gestión de plantillas de prompt integrados en LiteRT-LM.
- Gestión de KV-cache para conversaciones multi-turno.
- Modo instruct (`-it`), orientado a seguir instrucciones.
- Contexto de hasta 32k tokens.
- Capacidades multilingües: no disponible en la información proporcionada.
- Razonamiento, código y matemáticas: no disponible en la información proporcionada.

## Casos de uso

- Asistentes privados en dispositivo móvil: el modelo puede ejecutarse en Android e iOS a través de Google AI Edge Gallery, gestionando conversaciones multi-turno con KV-cache y hasta 32k tokens de contexto sin enviar datos a la nube. Es adecuado por su tamaño reducido (3,66 GB) y su licencia Apache 2.0.
- Aplicaciones de accesibilidad en IoT: el despliegue en dispositivos IoT mediante LiteRT-LM permite ofrecer generación de texto y function calling en hardware con recursos limitados, con carga bajo demanda de los módulos de visión y audio para minimizar el consumo de memoria.
- Procesamiento de documentos con visión en escritorio: la carga bajo demanda del modelo de visión permite extraer información de imágenes o documentos escaneados en aplicaciones de escritorio, manteniendo los pesos de texto en memoria y los embeddings mapeados.
- Transcripción y análisis de audio local: el módulo de audio cargado bajo demanda permite transcribir o analizar audio en aplicaciones de escritorio o móviles sin conexión, útil en entornos con requisitos de privacidad.
- Automatización de flujos con function calling: LiteRT-LM incluye soporte de function calling, lo que permite integrar el modelo en agentes que invocan herramientas locales en aplicaciones móviles o de escritorio.
- Demostraciones web sin servidor: el modelo está disponible en un Space de Hugging Face, lo que permite probar la inferencia en navegador para prototipado rápido y evaluación antes de integrarlo en una aplicación.
- Evaluación de seguridad y privacidad: al ejecutarse en dispositivo, es adecuado para escenarios donde los datos no pueden salir del terminal, como aplicaciones sanitarias o financieras.

## Benchmarks y rendimiento

La model card indica que se realizaron benchmarks con 1024 tokens de prefill y 256 tokens de decode, con una longitud de contexto de 2048 tokens, mediante LiteRT-LM, con caches habilitadas y aceleración CPU vía XNNPACK con 4 hilos. Sin embargo, la información proporcionada se corta antes de incluir los resultados numéricos.

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: el archivo del modelo ocupa 3,66 GB (2,24 GB de pesos del decodificador y 0,67 GB de embeddings). Los embeddings se mapean en memoria, lo que reduce el consumo de RAM en algunas plataformas. Los módulos de visión y audio se cargan bajo demanda.
- GPU recomendadas: no disponible. La model card menciona aceleración GPU mediante ML Drift y CPU mediante XNNPack, pero no especifica modelos de GPU.
- Cabe en GPU de consumo: no disponible. El objetivo declarado es Android, iOS, escritorio, IoT y web, lo que sugiere hardware de consumo, pero no se detallan requisitos concretos.
- Opciones de despliegue: LiteRT-LM (framework principal), Google AI Edge Gallery (Android e iOS), CLI de LiteRT-LM para escritorio e IoT, y un Space de Hugging Face para web.
- Latencia y throughput estimados: no disponible. La model card indica que el time-to-first-token no incluye el tiempo de carga y que los benchmarks se ejecutaron con caches habilitadas, pero no se proporcionan cifras.

## Comparativa con modelos similares

No se dispone de datos suficientes en la información proporcionada para establecer una comparativa con alternativas concretas. El modelo base es google/gemma-4-E4B-it, pero no se han publicado en la documentación proporcionada las especificaciones detalladas de ese modelo ni de posibles alternativas de la misma categoría (modelos pequeños para edge computing). No disponible.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la información proporcionada.
- Riesgo de alucinación: no disponible en la información proporcionada; se trata de un modelo de lenguaje pequeño, por lo que cabe esperar una tasa de alucinación superior a la de modelos de mayor tamaño, aunque no se aportan datos.
- Limitaciones de contexto o idioma: el contexto máximo es de 32k tokens. Los idiomas soportados no están detallados en la documentación proporcionada.
- Restricciones de licencia: la licencia declarada es Apache 2.0, lo que permite uso comercial. No obstante, el modelo base es google/gemma-4-E4B-it y no se detalla en la información proporcionada si existen términos adicionales de Google aplicables al modelo base.
- Caveats para producción: el modelo está empaquetado en formato `.litertlm`, específico de LiteRT-LM, por lo que no es directamente utilizable con otros runtimes como vLLM, llama.cpp u Ollama. La publicación pertenece a un autor tercero (EthicalSecurity-Agency-ceo) y no a Google; la model card cita como referencia litert-community/gemma-4-E4B-it-litert-lm, lo que sugiere una redistribución. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y no se ha verificado su procedencia. La información sobre arquitectura, entrenamiento y benchmarks es escasa.
- La model card no detalla el esquema exacto de cuantización aplicado, solo el formato `.litertlm`.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/EthicalSecurity-Agency-ceo/gemma-4-E4B-it-litert-lm
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Documentación de LiteRT-LM: https://ai.google.dev/edge/litert-lm/overview
- CLI de LiteRT-LM: https://ai.google.dev/edge/litert-lm/cli
- Google AI Edge Gallery (Android): https://play.google.com/store/apps/details?id=com.google.ai.edge.gallery&pli=1
- Google AI Edge Gallery (iOS): https://apps.apple.com/us/app/google-ai-edge-gallery/id6749645337
- Space de demostración web: https://huggingface.co/spaces/tylermullen/Gemma4
