# ExclusiveMoviesOfficial/silma-tts

## Resumen
SILMA TTS v1 es un modelo de conversion de texto a voz (TTS) bilingue (arabe e ingles) de 150 millones de parametros desarrollado por SILMA AI. Construido sobre la arquitectura de difusion F5-TTS y entrenado desde cero con decenas de miles de horas de datos publicos y propietarios, el modelo destaca por su baja latencia (RTF aproximado de 0,12 en una RTX 4090) y por el soporte nativo de clonacion de voz instantanea con menos de 8 segundos de audio de referencia.

El modelo se distribuye bajo licencia Apache 2.0 para los pesos, lo que permite uso comercial y de investigacion. Su relevancia actual reside en que cubre un nicho poco atendido: sintesis de voz arabe de alta calidad con soporte completo de diacritizacion (Tashkeel) y normalizacion de texto mediante NeMo Text Processing, manteniendo un tamano lo suficientemente reducido para despliegue en recursos limitados.

El repositorio analizado (ExclusiveMoviesOfficial/silma-tts) es un espejo no modificado de los pesos originales de silma-ai/silma-tts, republicado por EXCLUSIVE MOVIES LTD. La informacion tecnica, benchmarks y afirmaciones de entrenamiento proceden de la model card del autor original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | F5-TTS v1.1.7 (difusion, compatible con el proyecto F5-TTS) |
| Parametros totales | 150M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo TTS, no aplica ventana de contexto de texto) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles y arabe (arabe estandar moderno / Fusha) |
| Licencia | Apache 2.0 (pesos) y MIT (codigo) segun el autor original; el repositorio espejo declara proprietary-exclusive-movies-ltd, que no aplica a los pesos |
| Formato de pesos | No disponible en la informacion proporcionada (repo de 2,6 GB con shards en LFS) |

## Arquitectura y entrenamiento
SILMA TTS v1 se basa en la arquitectura F5-TTS de difusion para sintesis de voz, con 150 millones de parametros. Segun la model card, fue preentrenado desde cero con decenas de miles de horas de datos publicos y propietarios de alta calidad, y mantiene compatibilidad total con F5-TTS v1.1.7, lo que permite reutilizar las herramientas y la infraestructura de la comunidad F5-TTS.

El modelo incorpora normalizacion de texto mediante NeMo Text Processing y soporte completo de diacritizacion arabe (Tashkeel). No se detallan en la informacion disponible datos sobre composicion del dataset, tecnicas de RLHF/DPO ni innovaciones adicionales como decodificacion especulativa.

## Capacidades
- Sintesis de voz de alta fidelidad en ingles y arabe.
- Clonacion de voz instantanea con menos de 8 segundos de audio de referencia.
- Soporte de arabe Fusha/MSA con y sin marcas de diacritizacion (Tashkeel).
- Normalizacion de texto mediante NeMo Text Processing.
- Inferencia de baja latencia (RTF aproximado de 0,12 en RTX 4090), adecuada para aplicaciones en tiempo real.
- Interfaz Gradio lista para usar (`silma-tts-app`) y API de Python (`SilmaTTS`).
- Compatibilidad con el ecosistema F5-TTS v1.1.7 para entrenamiento y herramientas.
- No se han documentado capacidades de tool calling, agentes, vision ni audio entrante mas alla de la referencia de clonacion.

## Casos de uso
- Doblatage y locucion en arabe para produccion audiovisual: el modelo sintetiza voz natural en arabe Fusha con diacritizacion opcional, adecuado para narracion y doblaje.
- Clonacion de voz para contenido personalizado: con menos de 8 segundos de audio de referencia se puede reproducir una voz concreta, util en audiolibros y podcasts.
- Asistentes de voz bilingues arabe-ingles: el soporte nativo de ambos idiomas y la baja latencia permiten construir interfaces conversacionales en tiempo real.
- Accesibilidad y lectura de textos: conversion de articulos o documentos en ingles y arabe a audio para usuarios con discapacidad visual.
- Generacion de audios para e-learning en arabe: la normalizacion de texto y el soporte de Tashkeel facilitan la lectura correcta de material educativo.
- Integracion en pipelines de produccion de contenido: la API de Python y la compatibilidad con F5-TTS permiten automatizar la generacion de locuciones en lote.
- Prototipado rapido con Gradio: la aplicacion incluida permite probar voces y estilos sin escribir codigo.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. El unico dato de rendimiento citado en la model card es el factor de tiempo real (RTF) aproximado de 0,12 en una GPU RTX 4090. No se proporcionan resultados de MMLU, WER/MOS ni comparativas cuantitativas con otros sistemas TTS.

## Requisitos de hardware
- VRAM estimada: no disponible de forma explicita; con 150M de parametros el modelo es ligero y cabe en GPUs de consumo.
- GPU recomendadas: RTX 4090 para el rendimiento RTF de 0,12 citado; no se especifican otras GPU en la informacion.
- Cabe en GPU de consumo: si, por su tamano de 150M de parametros (aunque no se detallan modelos concretos).
- Opciones de despliegue: aplicacion Gradio (`silma-tts-app`), API de Python (`SilmaTTS`), instalacion via pip (`pip install silma-tts`) o desde el repositorio GitHub. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: RTF aproximado de 0,12 en RTX 4090; no se proporcionan mas cifras.

## Comparativa con modelos similares
No se dispone de datos de benchmarks ni de comparativas en la informacion proporcionada que permitan contrastar SILMA TTS con alternativas como XTTS, F5-TTS original u otros sistemas TTS bilingues. La model card solo indica compatibilidad con F5-TTS v1.1.7, sin tabla comparativa.

| Modelo | Parametros | Idiomas | Licencia | Datos comparativos |
|---|---|---|---|---|
| SILMA TTS v1 | 150M | Arabe, ingles | Apache 2.0 (pesos) / MIT (codigo) | RTF ~0,12 en RTX 4090 |
| F5-TTS v1.1.7 | No disponible | No disponible | No disponible | Compatible; sin datos comparativos |
| Otras alternativas TTS | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias
- El repositorio analizado es un espejo no oficial; las afirmaciones de entrenamiento, evaluacion y benchmarks pertenecen al autor original (SILMA AI) y no han sido verificadas por el republicador.
- La licencia declarada en el repositorio espejo (proprietary-exclusive-movies-ltd) no se aplica a los pesos; segun la model card original, los pesos son Apache 2.0 y el codigo MIT. Conviene verificar la licencia en el repositorio fuente antes de uso comercial.
- No hay datos publicados sobre sesgos, tasas de alucinacion o calidad percibida (MOS) en la informacion disponible.
- El soporte linguistico se limita a ingles y arabe; no se garantiza cobertura de otros idiomas ni de dialectos arabes distintos del Fusha/MSA.
- No se especifican formatos de cuantizacion ni opciones de despliegue en motores de inferencia estandar (vLLM, llama.cpp, etc.), lo que puede limitar la optimizacion en produccion.
- No se dispone de resultados de benchmarks objetivos, por lo que la comparacion de calidad frente a otros sistemas TTS no puede realizarse con los datos proporcionados.

## Enlaces
- Repositorio Hugging Face (espejo): https://huggingface.co/ExclusiveMoviesOfficial/silma-tts
- Repositorio fuente original: https://huggingface.co/silma-ai/silma-tts
- Repositorio GitHub: https://github.com/SILMA-AI/silma-tts
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/silma-ai/silma-tts-v1-demo
- Pagina comercial de SILMA AI (TTS arabe): https://silma.ai/arabic-text-to-speech
- Nota de procedencia del espejo: https://huggingface.co/ExclusiveMoviesOfficial/silma-tts/blob/main/MODEL_CARD_EXCLUSIVE_MOVIES.md
- Proyecto F5-TTS (referencia de arquitectura): https://github.com/SWivid/F5-TTS/releases/tag/1.1.7
