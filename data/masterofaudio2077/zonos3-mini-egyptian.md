# masterofaudio2077/zonos3-mini-egyptian

## Resumen

ZONOS3-Mini Egyptian es un ajuste fino (fine-tune) del modelo de texto a voz ZONOS3-Mini de Zyphra, especializado en arabe egipcio coloquial (masri). Lo publica el usuario independiente masterofaudio2077 bajo licencia Apache 2.0 y esta pensado para sintetizar habla natural en dialecto egipcio, una variedad del arabe con escasisima representacion en los sistemas TTS comerciales y academicos. El modelo parte de la arquitectura ZONOS3-Mini-transformers y cuenta con 897.459.432 parametros (unos 0,9 mil millones).

La relevancia del modelo reside en su especializacion: frente a los TTS multilingues genericos que tratan el arabe como un bloque uniforme, este checkpoint se entrena exclusivamente con corpus egipcios (podcasts, material TTS mejorado y preparaciones para narracion de terror) y anade una fase piloto de DPO con preferencias humanas de escucha. Incorpora clonacion de voz mediante clips de referencia (VoiceTut) y se distribuye en formato safetensors compatible con la libreria transformers.

El lanzamiento corresponde al checkpoint guardado en el paso 3600 de un entrenamiento que el autor describe como detenido ("halted"), por lo que debe considerarse una version intermedia y no un modelo final pulido. El repositorio ocupa 25,6 GB e incluye muestras de audio comparativas entre el modelo base, el fine-tune y el checkpoint tras DPO.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ZONOS3-Mini-transformers (transformer para TTS, fine-tune) |
| Parametros totales | 897.459.432 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ar (arabe, con especializacion en dialecto egipcio) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Libreria | transformers |
| Pipeline | text-to-speech |
| Modelo base | Zyphra/ZONOS3-Mini-transformers |
| Checkpoint publicado | paso 3600 de un entrenamiento detenido |
| Tamano del repositorio | 25,6 GB |
| Descargas / likes | 76 / 2 |
| Fecha de creacion | 2026-11-29 |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura ZONOS3-Mini de Zyphra, un sistema de texto a voz basado en transformer con capacidad de clonacion de voz a partir de un clip de referencia (denominado VoiceTut en la model card). Sobre esa base, el autor aplica un ajuste fino orientado al dialecto egipcio utilizando tres conjuntos de datos: masri-podcast-300h-egyptian-only (300 horas de podcast en egipcio), ehabnegm/masri-100h-egyptian-tts-enhanced (100 horas de TTS egipcio mejorado) y egyptian-horror-tts-prep (preparacion de material TTS de terror). No se detalla en la informacion disponible el numero total de tokens, la composicion exacta del dataset ni los hiperparametros del entrenamiento.

Como innovacion destacable, la model card documenta una fase piloto de Direct Preference Optimization (DPO) realizada con preferencias de escucha humana, cuyo checkpoint se publica en una rama separada (dpo-pilot) junto con resultados y comparativas de audio. El checkpoint principal corresponde al paso 3600 de un entrenamiento que el autor califica como detenido, lo que sugiere que el proceso no se completo hasta convergencia.

## Capacidades

- Sintesis de voz (text-to-speech) en arabe egipcio coloquial a partir de texto en escritura arabe.
- Clonacion de voz mediante clips de referencia (VoiceTut): el modelo condiciona la salida al timbre y estilo de una muestra de audio proporcionada.
- Generacion controlada por semilla aleatoria y ajustes de decodificacion, lo que permite reproducibilidad entre ejecuciones.
- Variante con preferencia humana (DPO) que mejora la calidad percibida segun las comparativas de audio publicadas.
- Soporte de texto con signos de puntuacion y frases conversacionales propias del registro oral egipcio.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, vision ni audio de entrada mas alla de la referencia de voz.

## Casos de uso

- Doblaje y localizacion de contenido al arabe egipcio: el modelo permite generar voces para videos, series o anuncios dirigidos al publico de Egipto, un mercado con gran consumo audiovisual y poca oferta TTS de calidad en dialecto local.
- Audiolibros y narracion: con la preparacion especifica para material de terror incluida en el entrenamiento, resulta adecuado para narraciones dramaticas y ficcion en egipcio.
- Asistentes de voz y agentes conversacionales: integrable en pipelines de atencion al cliente o asistentes telefonicos que requieran respuestas habladas en dialecto egipcio en lugar de arabe estandar.
- Accesibilidad: conversion de texto a voz para lectores de pantalla y aplicaciones de accesibilidad orientadas a usuarios egipcios que prefieren su variedad dialectal.
- Creacion de contenido para redes sociales y podcast: generacion rapida de voces sinteticas clonadas a partir de una muestra del creador, util para produccion de episodios o clips sin locucion en directo.
- Prototipado de productos de voz: gracias a su tamano contenido (unos 0,9 mil millones de parametros) y licencia Apache 2.0, sirve para validar experiencias de voz en fase de desarrollo sin costes de licencia.
- Investigacion en TTS dialectal: como checkpoint abierto de un fine-tune en un dialecto poco representado, es util para estudiar tecnicas de adaptacion y DPO aplicadas a sintesis de voz.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card incluye unicamente comparativas de audio cualitativas (modelo base frente a fine-tune frente a checkpoint tras DPO) para varias frases de ejemplo, sin metricas numericas como MOS, WER ni similitud de hablante.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 897 millones de parametros, en precision completa (fp32) el modelo ronda los 3,6 GB de pesos, y en fp16/bf16 unos 1,8 GB, a lo que hay que sumar el coste del vocoder y del codificador de audio para la clonacion de voz.
- GPU recomendadas: no especificadas por el autor; por tamano, una GPU consumer moderna (RTX 3060/4060 o superior) deberia ser suficiente en fp16, y GPU de datacenter (A100, H100) quedan sobredimensionadas para inferencia individual.
- Cabe en GPU consumer: previsiblemente si, dado el tamano del modelo, aunque no hay confirmacion oficial ni requisitos publicados.
- Opciones de despliegue: la model card indica compatibilidad con transformers; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI (algunas de estas herramientas no estan orientadas a TTS).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| ZONOS3-Mini Egyptian (este modelo) | 897.459.432 | no disponible | ar (egipcio) | Apache 2.0 | Fine-tune dialectal con DPO piloto |
| Zyphra/ZONOS3-Mini-transformers | no disponible en la informacion | no disponible | no disponible | no disponible | Modelo base del que deriva |
| Otros TTS multilingues open source | no disponible | no disponible | varios | variable | No se dispone de datos comparativos en la informacion proporcionada |

No se dispone de datos de rendimiento comparativo con alternativas de la misma categoria en la informacion disponible.

## Limitaciones y advertencias

- El checkpoint publicado corresponde al paso 3600 de un entrenamiento detenido, por lo que la calidad puede ser inferior a la de un modelo entrenado hasta convergencia.
- El modelo esta especializado exclusivamente en arabe egipcio; su rendimiento en arabe estandar (fusha) u otros dialectos no esta documentado y probablemente sea deficiente.
- La clonacion de voz plantea riesgos de suplantacion de identidad y uso fraudulento; es responsabilidad del usuario obtener consentimiento y cumplir la normativa aplicable.
- Riesgo de artefactos, prosodia irregular o pronunciacion incorrecta en palabras no vistas durante el entrenamiento, dado el caracter intermedio del checkpoint.
- No se documentan sesgos especificos, pero al entrenarse con podcasts y material de terror puede reproducir estilos y registros limitados a esos dominios.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre la calidad ni sobre posibles reclamaciones derivadas del contenido de los datasets de entrenamiento.
- No hay informacion sobre cuantizaciones oficiales, requisitos de hardware ni latencia, lo que dificulta planificar un despliegue en produccion.
- El numero de descargas (76) y likes (2) es muy bajo, lo que indica escasa validacion por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/masterofaudio2077/zonos3-mini-egyptian
- Checkpoint DPO y resultados: https://huggingface.co/masterofaudio2077/zonos3-mini-egyptian/tree/dpo-pilot
- Checkpoint del paso 3600: https://huggingface.co/masterofaudio2077/zonos3-mini-egyptian/tree/5cf34d83f39e48b18f39755498175468d0763f32
- Modelo base: https://huggingface.co/Zyphra/ZONOS3-Mini-transformers
- Dataset masri-podcast-300h-egyptian-only: https://huggingface.co/datasets/masterofaudio2077/masri-podcast-300h-egyptian-only
- Dataset masri-100h-egyptian-tts-enhanced: https://huggingface.co/datasets/ehabnegm/masri-100h-egyptian-tts-enhanced
- Dataset egyptian-horror-tts-prep: https://huggingface.co/datasets/masterofaudio2077/egyptian-horror-tts-prep
