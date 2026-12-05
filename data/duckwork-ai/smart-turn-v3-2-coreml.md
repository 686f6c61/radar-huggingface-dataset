# duckwork-ai/smart-turn-v3.2-coreml

## Resumen

Smart Turn v3.2 Core ML es la conversión a formato Core ML del modelo Smart Turn v3.2 desarrollado por Daily (Pipecat), un clasificador de audio especializado en detección de fin de turno (end-of-turn detection) para sistemas de voz conversacionales. El modelo original ha sido convertido por Duckwork, un asistente de voz para Mac que se ejecuta localmente, para determinar cuándo el usuario ha terminado de hablar antes de que el sistema responda.

El modelo resuelve un problema concreto en los pipelines de voz: distinguir entre una pausa natural en el habla y el final real de un turno conversacional. En lugar de usar temporizadores fijos o detección de silencio simple, clasifica los últimos 8 segundos de audio y devuelve una probabilidad de que el hablante haya terminado. Está construido sobre el encoder de Whisper Tiny y se distribuye como un modelo Core ML de 8 MB con pesos en 8 bits y aritmética de 32 bits.

La relevancia de esta versión concreta radica en su empaquetado: incorpora la normalización y el espectrograma log-mel de Whisper dentro del propio modelo, de modo que acepta muestras de audio en bruto y está optimizado para ejecutarse en CPU de Mac (aproximadamente 9 ms por comprobación en un M4). Es una pieza de infraestructura para asistentes de voz locales, no un modelo generativo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder de Whisper Tiny con cabecera de clasificación binaria, convertido a Core ML |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 8 segundos de audio (128000 muestras a 16 kHz) |
| Tipos de cuantizacion | Pesos en 8 bits, aritmetica en 32 bits (el autor indica que en 16 bits el espectro desborda y cambian las decisiones) |
| Idiomas soportados | no disponible (el modelo original se entrena sobre audio, no se documentan idiomas) |
| Licencia | BSD 2-Clause |
| Formato de pesos | Core ML (paquete .mlpackage/.mlmodel) |
| Entrada | `samples`: float32 `[1, 128000]`, 16 kHz mono, con ceros al inicio si el turno es mas corto |
| Salida | `probability`: float32, probabilidad de que el hablante haya terminado |
| Tamano | 8 MB |
| Plataforma | macOS 14 o posterior |

## Arquitectura y entrenamiento

El modelo es un clasificador de audio derivado del encoder de Whisper Tiny de OpenAI, afinado por Daily (Pipecat) sobre los datasets Smart Turn (pipecat-ai/smart-turn-data-v3.2-train, CC BY 4.0) para la tarea de detección de fin de turno. La conversión a Core ML, realizada por Duckwork, integra en el grafo del modelo la normalización y el cálculo del espectrograma log-mel de Whisper que en el pipeline original de Pipecat se realizan externamente con `WhisperFeatureExtractor`; por eso el modelo Core ML acepta directamente muestras de audio en bruto.

La innovación práctica de esta conversión está en el empaquetado y la precisión: pesos en 8 bits con aritmética en 32 bits para evitar el desbordamiento del espectro que el autor observó a 16 bits. Según la model card, comparado con el modelo ONNX de Pipecat (`smart-turn-v3.2-gpu.onnx` alimentado por `inference.py`), la probabilidad difiere como máximo en 0,02 y ninguna decisión cambió en los clips comprobados. No se documentan en la información disponible detalles sobre número de tokens de entrenamiento, composición exacta del dataset ni uso de RLHF/DPO.

## Capacidades

- Clasificación binaria de fin de turno: devuelve una probabilidad de que el hablante haya terminado de hablar.
- Procesamiento de audio en bruto: acepta muestras float32 de 16 kHz mono sin preprocesado externo, al incorporar normalización y espectrograma log-mel.
- Ventana de 8 segundos: analiza el final del turno con relleno de ceros al inicio si el turno es más corto.
- Inferencia en CPU: pensado para ejecutarse localmente en Mac sin GPU, con aproximadamente 9 ms por comprobación en un M4.
- Integración en pipelines de voz: sustituye temporizadores de silencio o heurísticas de VAD en sistemas conversacionales.
- No soporta generación de texto, tool calling, agentes, visión ni audio generativo; es exclusivamente un clasificador.

## Casos de uso

- Asistentes de voz locales en macOS: integrar el modelo en una app de escritorio para detectar cuándo el usuario ha terminado de hablar antes de lanzar la respuesta, aprovechando su ejecución en CPU y su tamaño de 8 MB.
- Turn-taking en pipelines de voz conversacionales: sustituir la detección de silencio por una clasificación basada en audio que distingue pausas naturales de finales de turno, reduciendo interrupciones prematuras.
- Agentes telefónicos y de atención al cliente: decidir el momento de respuesta en conversaciones multi-turno con latencia baja, ya que cada comprobación cuesta unos 9 ms en M4.
- Transcripción en tiempo real con diarización de turnos: segmentar el audio de entrada en turnos limpios antes de enviarlo a un motor ASR, mejorando la puntuación y la separación de interlocutores.
- Sistemas de voz embebidos en Mac: desplegar en apps nativas mediante Core ML sin dependencias de ONNX Runtime ni de GPU, con pesos de 8 bits y 8 MB de huella.
- Evaluación y prototipado de interfaces de voz: usar la probabilidad de salida como señal calibrada para ajustar umbrales de respuesta en un producto antes de pasar a producción.
- Sustitución del modelo ONNX de Pipecat en entornos Apple: migrar un pipeline existente a Core ML manteniendo decisiones equivalentes, con una diferencia máxima de probabilidad de 0,02 según el autor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente aporta una comparación cualitativa frente al modelo ONNX de Pipecat: diferencia máxima de probabilidad de 0,02 y ninguna decisión modificada en los clips comprobados, además de un tiempo de inferencia de aproximadamente 9 ms por comprobación en un M4 ejecutando en CPU.

## Requisitos de hardware

- VRAM: no aplica; el modelo se ejecuta en CPU y ocupa 8 MB en disco.
- GPU recomendadas: no requiere GPU; está diseñado para CPU de Apple Silicon.
- Compatibilidad con GPU de consumo: no aplica, al ser un modelo Core ML orientado a CPU en macOS.
- Plataforma: macOS 14 o posterior.
- Opciones de despliegue: Core ML nativo en apps macOS; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a este tipo de modelo.
- Latencia: aproximadamente 9 ms por comprobación en un M4 (CPU).
- Throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Entrada | Salida | Tamano | Plataforma | Licencia |
|---|---|---|---|---|---|---|
| duckwork-ai/smart-turn-v3.2-coreml | Clasificador de fin de turno (Core ML) | Audio float32 16 kHz, 8 s | Probabilidad float32 | 8 MB | macOS 14+, CPU | BSD 2-Clause |
| pipecat-ai/smart-turn-v3 (original) | Clasificador de fin de turno | Audio con preprocesado externo | Probabilidad | no disponible | Multiplataforma | BSD 2-Clause |
| smart-turn-v3.2-gpu.onnx (Pipecat) | Clasificador de fin de turno (ONNX) | Audio con `inference.py` | Probabilidad | no disponible | GPU/multiplataforma | BSD 2-Clause |

## Limitaciones y advertencias

- Es un clasificador de fin de turno, no un modelo generativo: no produce texto, código ni respuestas.
- La ventana de análisis está fijada en 8 segundos de audio a 16 kHz; turnos más largos requieren recortar y turnos más cortos se rellenan con ceros.
- La precisión está fijada en pesos de 8 bits y aritmética de 32 bits; el autor advierte que a 16 bits el espectro desborda y las decisiones cambian, por lo que no debe recuantizarse sin validación.
- Dependencia de plataforma: requiere macOS 14 o posterior y el runtime de Core ML; no es portable a Linux ni Windows sin reconversión.
- No se documentan idiomas soportados ni sesgos conocidos en la información disponible.
- Riesgo de error en la clasificación de turnos en audio con ruido, solapamiento de hablantes o pausas atípicas; la probabilidad de salida debe calibrarse con un umbral adecuado al caso de uso.
- La licencia BSD 2-Clause permite uso comercial, pero se mantiene la atribución a Daily (2024–2025) y a la conversión de Duckwork; el modelo base Whisper Tiny es Apache 2.0 y los datasets Smart Turn son CC BY 4.0.
- El repositorio muestra 0 descargas y 0 likes en el momento de la consulta, por lo que la validación comunitaria es inexistente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/duckwork-ai/smart-turn-v3.2-coreml
- Modelo base Smart Turn v3.2: https://huggingface.co/pipecat-ai/smart-turn-v3
- Datasets Smart Turn de Pipecat: https://huggingface.co/pipecat-ai/datasets
- Whisper Tiny de OpenAI: https://huggingface.co/openai/whisper-tiny
- Duckwork: https://duckwork.ai
