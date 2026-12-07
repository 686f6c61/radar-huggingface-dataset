# loom-ai-org/audio8-tts-codec-loom

## Resumen

Audio8-TTS codec (decoder) es la mitad de decodificacion del codec neuronal de audio a 44,1 kHz que forma parte de la familia Audio8-TTS de Edge0. El modelo original es `Edge0/Audio8-TTS-Realistic-0.6b`, y este repositorio lo empaqueta en formato GGUF para el motor loom.cpp, manteniendo los pesos sin modificar. No es un modelo de lenguaje ni un TTS completo: recibe diez flujos de tokens de codec (frame-major) y devuelve audio mono, actuando como la etapa final de sintesis de voz dentro de un pipeline TTS.

La relevancia practica esta en su contrato autocontenido: el GGUF declara sus propios hiperparametros (`codec.n_codebooks`, `codec.codebook_size`, `codec.frame_rate`) y su script de driver, de modo que un consumidor puede operarlo sin consultar la documentacion del modelo original. Con 130.655.338 parametros y un repo de 1,0 GB, es un componente ligero que se ejecuta en CPU y se integra via la libreria `loom-py-rt`.

Su utilidad es acotada y bien definida: decodificar codigos generados por un modelo autorregresivo o por el encoder correspondiente. No genera texto, no razona y no tiene vocabulario; cualquier capacidad linguistica reside en el modelo que produce los codigos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codec neuronal de audio (pila de convoluciones) para decodificacion de tokens a audio |
| Parametros totales | 130.655.338 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; maximo 2048 frames por llamada (95 s de audio) |
| Tipos de cuantizacion | F32 (unico formato empaquetado en el repo) |
| Idiomas soportados | ninguno (es un codec, no un modelo de lenguaje; sin vocabulario) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (`audio8-tts-codec.gguf`), exportado con loom-exporter |

Parametros adicionales del contrato del codec:

| Parametro | Valor |
|---|---|
| Frecuencia de muestreo | 44.1 kHz, mono |
| Numero de codebooks | 10 |
| Tamano de codebook 0 | 4096 entradas (semantico) |
| Tamano de codebooks 1-9 | 1024 entradas cada uno |
| Frame rate | 21,5 frames por segundo |
| Muestras por frame | 2048 |
| Tamano del repo | 1,0 GB |
| Tamano de pesos F32 | 523 MB |

## Arquitectura y entrenamiento

El decoder es una pila de convoluciones grande que opera a 44,1 kHz, segun la model card. No se proporcionan detalles sobre el numero de capas, canales o el esquema de upsampling, ni sobre los datos de entrenamiento del modelo original (`Edge0/Audio8-TTS-Realistic-0.6b`): no disponible. Tampoco se documenta si hubo etapas de RLHF, DPO o ajuste fino perceptual.

La innovacion tecnica relevante no esta en la arquitectura sino en el empaquetado: el GGUF es autodescriptivo, incluye las topologias del grafo, el tokenizer (si lo hubiera) y el script de driver, generado por loom-exporter. Esto permite que `model.hparam(...)` y `model.contract` expongan la geometria del codec en tiempo de ejecucion. La fidelidad respecto al decoder original esta verificada con una diferencia absoluta maxima de 4,6e-06.

## Capacidades

- Decodificacion de tokens de codec a forma de onda de audio mono a 44,1 kHz.
- Entrada frame-major: todos los codigos de un frame (10) antes del siguiente; tambien acepta una lista plana que sea multiplo entero del numero de codebooks.
- Inferencia por llamada unica (`codes2speech.infer`) o en streaming (`codes2speech.stream`), con `push` y `finish` para ensamblar piezas.
- Descubrimiento de hiperparametros y contrato en tiempo de ejecucion a traves del propio archivo GGUF.
- Acceso al driver embebido mediante `model.driver_source` para ajustar parametros no expuestos por la API de alto nivel.
- No soporta tool calling, function calling, agentes, vision, audio de entrada ni capacidades multilingues.

## Casos de uso

- Sintesis de voz en pipelines TTS: un modelo autorregresivo emite los diez flujos de codigos y este decoder los convierte en audio a 44,1 kHz; es la etapa final de un sistema de texto a voz completo.
- Clonacion de voz: el encoder convierte una muestra de referencia en un archivo de voz en Python (una sola vez) y el decoder reproduce el timbre al sintetizar nuevos textos, siempre que se combine con el modelo AR correspondiente.
- Generacion de audiolibros y locuciones: clips de hasta 95 s por llamada (2048 frames), suficiente para parrafos completos sin trocear.
- Streaming de voz en asistentes: `codes2speech.stream()` permite reproducir audio a medida que llegan los codigos, reduciendo la latencia percibida en dialogos.
- Prototipado en CPU: al ejecutarse en CPU (aproximadamente 4 s por segundo de audio en 4 nucleos), sirve para validar pipelines sin GPU.
- Integracion en herramientas de accesibilidad: conversion de texto a voz en aplicaciones de lectura o interfaces habladas donde el modelo AR se ejecuta en servidor y el decoder en el cliente.
- Evaluacion comparativa de codecs: al ser un export fiel del decoder original, permite medir calidad de reconstruccion de los codigos sin depender del framework de Edge0.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica objetiva reportada es la fidelidad de la exportacion: diferencia absoluta maxima de 4,6e-06 frente al decoder original. En cuanto a rendimiento de ejecucion, la model card indica aproximadamente 4 segundos de computo por segundo de audio en una CPU de 4 nucleos.

## Requisitos de hardware

- VRAM: no aplica en la configuracion documentada; el modelo se ejecuta en CPU. Los pesos F32 ocupan 523 MB, por lo que en GPU requeriria al menos ese espacio mas overhead del runtime.
- GPU recomendadas: no disponible; no se documenta soporte GPU para este export.
- CPU: funciona en CPU; con 4 nucleos se obtiene aproximadamente 0,25x tiempo real (4 s de computo por segundo de audio).
- Cabe en GPU de consumo: si el runtime lo permite, los 523 MB de pesos F32 caben en cualquier GPU consumer moderna; no confirmado por el autor.
- Opciones de despliegue: `loom-py-rt` (PyPI, `pip install -U "loom-py-rt[hub]>=1.0.0"`) sobre el motor loom.cpp. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: aproximadamente 4 s por segundo de audio en CPU de 4 nucleos; el modo streaming reduce la latencia percibida al devolver piezas conforme llegan los codigos.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria (codecs neuronales de audio empaquetados para inferencia en CPU). Como referencia interna de la misma familia, el repositorio `loom-ai-org/audio8-tts-realistic-0.6b-loom` contiene el modelo TTS completo, del que este decoder es una mitad; no se dispone de sus especificaciones en la informacion facilitada.

## Limitaciones y advertencias

- Solo es la mitad de decodificacion: no incluye `encode` (audio a codigos), que es un contrato distinto y que el modelo TTS nunca invoca.
- Requiere alimentarlo con filas frame-major de 10 codigos a 21,5 frames por segundo; una lista plana que no sea multiplo entero de frames se rechaza en lugar de reinterpretarse.
- Los identificadores fuera del rango de un codebook se decodifican como su ultima entrada, replicando el comportamiento del decoder original; esto puede enmascarar errores del generador de codigos.
- Maximo de 2048 frames (95 s) por llamada, el limite de produccion del modelo TTS original.
- El rendimiento en CPU es limitado: aproximadamente 4 s de computo por segundo de audio en 4 nucleos, lo que lo hace inadecuado para tiempo real en ese hardware.
- No tiene capacidades de lenguaje, razonamiento ni multilingues; no puede usarse como TTS por si solo.
- No se documentan sesgos, tasas de alucinacion ni evaluaciones de calidad subjetiva (MOS) en la informacion disponible.
- Licencia Apache 2.0, heredada del modelo base, permite uso comercial; conviene verificar las condiciones del modelo original `Edge0/Audio8-TTS-Realistic-0.6b` antes de desplegar en produccion.
- La busqueda web no devolvio informacion tecnica relevante sobre este modelo: los resultados corresponden a servicios no relacionados (Loom.com, Loom.fr, Atlassian Loom).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/loom-ai-org/audio8-tts-codec-loom
- Modelo base: https://huggingface.co/Edge0/Audio8-TTS-Realistic-0.6b
- Modelo TTS completo empaquetado para loom.cpp: https://huggingface.co/loom-ai-org/audio8-tts-realistic-0.6b-loom
- Repositorio loom.cpp: https://github.com/loom-ai-org/loom.cpp
- Repositorio loom-exporter: https://github.com/loom-ai-org/loom-exporter
- Repositorio loom-py: https://github.com/loom-ai-org/loom-py
