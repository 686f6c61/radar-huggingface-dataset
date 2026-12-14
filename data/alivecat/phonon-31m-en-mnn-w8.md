# alivecat/phonon-31m-en-mnn-w8

## Resumen

Phonon 31M English · MNN W8 es una conversión comunitaria del modelo de síntesis de voz Gradium Phonon 31M, publicada por el usuario alivecat. Se trata de un modelo text-to-speech de 31 millones de parámetros optimizado para inferencia en dispositivo (on-device), cuantizado en pesos de 8 bits mediante el formato MNN de Alibaba. El objetivo es ofrecer síntesis de voz en inglés con una huella de memoria reducida y sin dependencia de infraestructura en la nube.

El modelo base, gradium/phonon-31m-en, es un sistema TTS de Gradium que emplea un generador acústico y un decodificador neural Mimi (el códec neuronal de Kyutai) para producir audio a partir de texto. Esta versión concreta aplica cuantización de pesos en bloques de 64 sobre los dos grafos del generador, mientras que el decodificador Mimi se mantiene en tres etapas FP32 para preservar la calidad de reconstrucción de audio.

La relevancia de esta ficha radica en que ejemplifica el patrón de despliegue de TTS en el borde: un modelo pequeño, con licencia Apache 2.0, empaquetado en un repositorio de solo 0,1 GB y pensado para adaptadores MNN específicos. No obstante, la información pública disponible es muy limitada: no se han publicado benchmarks, detalles de entrenamiento ni especificaciones completas de contexto o latencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Generador acústico + decodificador neural Mimi (códec neuronal); grafos MNN |
| Parametros totales | 31 millones (según nombre del modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | W8 (pesos de 8 bits en bloques de 64) en los dos grafos del generador; decodificador Mimi en FP32 (tres etapas) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | MNN (grafos MNN cuantizados); no se indica safetensors ni GGUF |
| Tamano del repositorio | 0,1 GB |
| Pipeline | text-to-speech |
| Modelo base | gradium/phonon-31m-en |
| Voces | 102 prompts con nombre en voices.json, más prompt por defecto |

## Arquitectura y entrenamiento

La arquitectura sigue el esquema de dos componentes típico de los sistemas TTS neuronales modernos: un generador que transforma la secuencia de texto (tokenizada) en representaciones acústicas latentes, y un decodificador Mimi que convierte esas representaciones en forma de onda de audio. El decodificador Mimi es un códec neuronal desarrollado por Kyutai, diseñado originalmente para compresión y reconstrucción de audio de alta fidelidad. En esta conversión, el generador se ha cuantizado a 8 bits en bloques de 64, mientras que el decodificador se mantiene en FP32 en tres etapas, lo que sugiere un compromiso entre tamaño y calidad de audio.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO. El modelo base es un TTS, por lo que su entrenamiento se orienta a la síntesis de voz y no a tareas de razonamiento o generación de texto general. La innovación técnica destacable es el empaquetado MNN con cuantización por bloques y la separación de precisión entre generador y decodificador, que permite reducir el peso del modelo sin degradar en exceso la reconstrucción de audio.

## Capacidades

- Síntesis de voz en inglés a partir de texto (text-to-speech).
- Selección de voz entre 102 prompts con nombre en voices.json, más un prompt por defecto.
- Ejecución en dispositivo (on-device) mediante adaptadores MNN compatibles con Phonon.
- Pipeline multi-grafo: requiere cargar conjuntamente grafos de generador y decodificador, tablas de proyección, tokenizador, configuración e índice de voces.
- No soporta tool calling ni function calling (no es un modelo de lenguaje general).
- No soporta agentes ni razonamiento multi-paso.
- Capacidad multilingüe limitada al inglés.
- No se indica soporte de clonación de voz, control de emoción ni otras capacidades especiales.

## Casos de uso

- Lectura de notificaciones y accesibilidad en aplicaciones móviles: el modelo puede sintetizar texto en inglés directamente en el dispositivo, sin enviar datos a la nube, lo que reduce latencia y preserva la privacidad del usuario.
- Asistentes de voz embebidos en dispositivos IoT: con solo 0,1 GB de repositorio y cuantización W8, cabe en hardware con recursos limitados y permite respuestas habladas locales.
- Audiolibros y lectura de documentos offline: la selección entre 102 voces permite variar el timbre del narrador, y el procesamiento local evita costes de API.
- Sistemas de navegación y avisos en vehículo: la inferencia on-device garantiza funcionamiento sin conectividad y con latencia controlada.
- Prototipado de interfaces conversacionales: integración en pipelines MNN para pruebas de concepto de TTS en inglés sin infraestructura de servidor.
- Traducción asistida por voz en kioscos o terminales: combinado con un motor de traducción local, el modelo puede leer en inglés el resultado de una traducción en tiempo real.
- Educación y aprendizaje de idiomas: reproducción de frases en inglés con distintas voces para ejercicios de escucha, ejecutándose en portátiles o dispositivos de bajo consumo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio ocupa 0,1 GB, por lo que la huella de pesos es reducida, pero el decodificador Mimi en FP32 y los buffers de audio añaden consumo adicional no cuantificado.
- GPU recomendadas: no disponible; el modelo está orientado a inferencia on-device mediante MNN, no a GPUs de servidor.
- Cabe en GPU consumer: previsiblemente sí, dado el tamaño del repositorio y la cuantización W8, aunque no se especifican requisitos mínimos.
- Opciones de despliegue: adaptador MNN compatible con Phonon; no se indica soporte para vLLM, llama.cpp, Ollama ni TGI (no aplicables a TTS).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Phonon 31M English · MNN W8 (este) | 31 M | no disponible | Apache 2.0 | MNN W8 | Conversión comunitaria on-device, 102 voces |
| gradium/phonon-31m-en (base) | 31 M | no disponible | Apache 2.0 | no disponible | Modelo original sin cuantizar |
| Mimi (Kyutai) | no disponible | no disponible | no disponible | no disponible | Códec neuronal usado como decodificador, no es un TTS completo |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Solo soporta inglés; no hay capacidades multilingües.
- No es un modelo de lenguaje: no genera texto, no razona ni soporta tool calling.
- Requiere un adaptador MNN específico para Phonon; un cargador genérico de un solo grafo no puede ejecutar el pipeline.
- Es necesario descargar el snapshot completo y mantener las rutas relativas; la carga parcial no funciona.
- Riesgo de alucinación no aplicable en el sentido textual, pero sí posible degradación de la pronunciación o prosodia en textos fuera del dominio de entrenamiento.
- La cuantización W8 en bloques de 64 puede introducir artefactos de audio respecto al modelo base en FP32; no se han publicado métricas de calidad (MOS) que lo cuantifiquen.
- Licencia Apache 2.0 permite uso comercial, pero se debe consultar NOTICE.md y provenance.json para conocer las revisiones de origen y posibles obligaciones de atribución.
- No se han publicado benchmarks ni especificaciones de latencia, lo que dificulta la planificación de producción.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria documentada.

## Enlaces

- Hugging Face: https://huggingface.co/alivecat/phonon-31m-en-mnn-w8
- Modelo base: https://huggingface.co/gradium/phonon-31m-en
- Catálogo de voces de Gradium: https://huggingface.co/gradium/phonon-voices
- NOTICE.md y provenance.json: disponibles dentro del repositorio del modelo
