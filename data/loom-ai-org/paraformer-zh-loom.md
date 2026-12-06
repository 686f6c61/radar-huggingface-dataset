# loom-ai-org/paraformer-zh-loom

## Resumen

Paraformer-zh-loom es un empaquetado del modelo de reconocimiento automatico del habla (ASR) Paraformer-large de Alibaba, exportado al formato GGUF propio del motor loom.cpp. El modelo original, `funasr/paraformer-zh`, es un sistema ASR no autorregresivo entrenado para chino y con soporte parcial de ingles, y este repositorio conserva los pesos sin modificar, limitandose a reempaquetarlos en un unico fichero GGUF autodescriptivo que incluye topologias de grafo, tokenizador y script de controlador.

El modelo cuenta con 216.275.538 parametros (aproximadamente 216 millones) y un tamano de repositorio de 2,6 GB. Su relevancia radica en que permite ejecutar un ASR de calidad para chino dentro del ecosistema loom.cpp, con una API de alto nivel en Python (`loom-py`) que abstrae el preprocesado de audio, el muestreo y el ensamblado de resultados. Es una opcion interesante para desarrolladores que ya trabajan con loom.cpp y necesitan transcripcion de audio sin depender de frameworks externos.

La licencia Apache 2.0, heredada del modelo base, facilita su uso comercial. No obstante, la informacion publica disponible es limitada: no se han publicado resultados de benchmarks en este repositorio ni detalles sobre el proceso de entrenamiento original mas alla de lo que indica el modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer no autorregresivo (Paraformer), segun el modelo base |
| Parametros totales | 216.275.538 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el repo distribuye un GGUF; no se detallan variantes) |
| Idiomas soportados | zh, en |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (`paraformer-zh.gguf`) |

## Arquitectura y entrenamiento

El modelo base es Paraformer-large de Alibaba, un sistema ASR no autorregresivo. A diferencia de los modelos encoder-decoder autorregresivos clasicos, Paraformer predice la secuencia de tokens de forma paralela, lo que reduce la latencia de decodificacion. La model card de este repositorio no aporta detalles adicionales sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO; esos datos corresponden al modelo original `funasr/paraformer-zh` y no se reproducen aqui.

La innovacion de este repositorio es el formato de empaquetado: un unico GGUF autodescriptivo generado con loom-exporter que transporta sus propias topologias de grafo, tokenizador y driver. El modelo no emite tokens de timestamps, por lo que los segmentos devueltos cubren el clip completo y el campo `result.timestamped` es `False`. Para streaming, el fichero no tiene ruta en vivo propia: loom.cpp corta el audio en lineas mediante Silero VAD y re-ejecuta una pasada sobre cada linea afectada por cada push (ADR-127).

## Capacidades

- Reconocimiento automatico del habla para chino, con soporte de ingles segun los idiomas declarados.
- Transcripcion de audio mono en formato float a 16 kHz.
- Decodificacion en una sola pasada no autorregresiva, con menor latencia que los modelos autorregresivos.
- Streaming por lineas de habla mediante integracion con Silero VAD (modelo separado `loom-ai-org/silero-vad-loom`).
- API de alto nivel `model.speech2text.infer(audio, timestamps=True)` y acceso al driver embebido mediante `model.infer(...)`.
- No acepta argumento `language=`: el modelo decodifica en el idioma para el que fue entrenado y cualquier valor pasado se ignora con una advertencia.
- No genera timestamps a nivel de token; los segmentos son un unico span que cubre el clip completo.

## Casos de uso

- Transcripcion de reuniones y notas de voz en chino: el modelo convierte audio mono a 16 kHz en texto con una sola pasada, adecuado para resumenes posteriores en pipelines de productividad.
- Subtitulado de contenido audiovisual en chino: aunque no emite timestamps por token, el modo streaming con Silero VAD permite generar lineas de subtitulo alineadas con las pausas del habla.
- Atencion al cliente automatizada en mandarin: integrado en un pipeline de ASR + LLM, permite transcribir llamadas o mensajes de voz para su clasificacion y respuesta.
- Dictado y accesibilidad: transcripcion en tiempo real de audio capturado por microfono, usando el modo `stream` con pushes de un segundo.
- Indexacion y busqueda de archivos de audio: transcripcion por lotes de grabaciones para construir indices de texto buscables en sistemas de gestion documental.
- Analisis de llamadas en centros de contacto: extraccion de texto para analitica de sentimiento, cumplimiento normativo y control de calidad, aprovechando la licencia Apache 2.0 para uso comercial.
- Prototipado rapido en Python: la instalacion via `pip install -U "loom-py-rt[hub]>=1.0.0"` y la API `loom.Model.from_pretrained` permiten integrar ASR en pocas lineas de codigo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 216 millones de parametros, el modelo es ligero y cabe holgadamente en GPUs de consumo, aunque no se especifica el consumo exacto por cuantizacion.
- GPU recomendadas: no disponibles en la informacion proporcionada; por tamano, cualquier GPU con varios GB de VRAM deberia ser suficiente.
- Cabe en GPU de consumo: previsiblemente si, dado el tamano del modelo (216 M de parametros), aunque no se confirma en la model card.
- Opciones de despliegue: motor loom.cpp con la libreria Python `loom-py-rt` (PyPI); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de rendimiento ni comparaciones con otros modelos ASR, por lo que no es posible establecer una comparativa rigurosa.

## Limitaciones y advertencias

- El modelo decodifica en un unico idioma de entrenamiento; pasar `language=` genera una advertencia y se ignora.
- No emite tokens de timestamps: `result.timestamped` es `False` y los segmentos cubren el clip completo, por lo que no deben interpretarse como fronteras elegidas por el modelo.
- El streaming no es nativo: depende de Silero VAD para segmentar y re-ejecuta la pasada sobre cada linea afectada, lo que puede afectar al rendimiento en audio largo.
- No se han publicado benchmarks ni metricas de calidad (WER) en este repositorio.
- Riesgo de alucinacion y sesgos: no documentado en la informacion disponible.
- Licencia Apache 2.0: permite uso comercial, pero se hereda del modelo base y conviene verificar las condiciones del modelo original `funasr/paraformer-zh`.
- El repositorio tiene un numero muy bajo de descargas (68) y cero likes, lo que sugiere poca validacion por parte de la comunidad.
- La documentacion de la API remite al driver embebido (`model.driver_source`) como autoridad sobre los argumentos aceptados; la model card no los enumera.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/loom-ai-org/paraformer-zh-loom
- Modelo base: https://huggingface.co/funasr/paraformer-zh
- loom.cpp: https://github.com/loom-ai-org/loom.cpp
- loom-exporter: https://github.com/loom-ai-org/loom-exporter
- loom-py: https://github.com/loom-ai-org/loom-py
- Modelo VAD para streaming: https://huggingface.co/loom-ai-org/silero-vad-loom
