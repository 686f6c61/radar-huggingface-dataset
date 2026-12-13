# Hanish/ullim-50m

## Resumen

Ullim-50m es un modelo de síntesis de voz (text-to-speech) de pequeno tamano desarrollado por el usuario Hanish, obtenido mediante ajuste fino (finetune) del modelo base kyutai/pocket-tts. Con 49,4 millones de parametros, esta disenado para inferencia en dispositivo (on-device) y en CPU, lo que lo situa en la categoria de modelos TTS ligeros orientados a despliegues con recursos limitados. Soporta coreano e ingles y anade capacidades de clonacion de voz y streaming.

El modelo se distribuye bajo licencia CC-BY-4.0 y formato de pesos safetensors, con un tamano de repositorio de 0,2 GB. El acceso es restringido (gated): requiere aceptar las condiciones en Hugging Face antes de la descarga. La libreria asociada es pocket-tts, lo que implica una integracion especifica con el ecosistema de ese framework.

Su relevancia actual radica en la demanda de soluciones TTS que funcionen sin GPU y con baja latencia en entornos de borde, aunque la ausencia de benchmarks publicados y el escaso numero de descargas hacen necesaria una evaluacion empirica antes de considerarlo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo TTS derivado de kyutai/pocket-tts) |
| Parametros totales | 49.385.394 (~49,4 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | coreano (ko), ingles (en) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | safetensors |
| Libreria | pocket-tts |
| Tamano del repositorio | 0,2 GB |
| Acceso | restringido (gated) |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna en la informacion proporcionada. El modelo es un ajuste fino de kyutai/pocket-tts, un modelo TTS de tipo pocket orientado a inferencia ligera. Con 49,4 millones de parametros, la arquitectura es necesariamente compacta y compatible con ejecucion en CPU.

El entrenamiento se realizo mediante finetune sobre el modelo base, utilizando dos conjuntos de datos: seastar105/emilia-yodas-ko-filtered-pocket-tts (datos de habla en coreano filtrados) y nvidia/hifitts-2 (dataset de habla de alta calidad). No se especifican el numero de tokens, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO. El modelo referencia el paper arXiv:2509.06926, que presumiblemente documenta el enfoque de pocket-tts, aunque su contenido no se detalla en la informacion disponible.

## Capacidades

- Sintesis de voz (text-to-speech) en coreano e ingles.
- Clonacion de voz (voice cloning), segun los tags del modelo.
- Inferencia en streaming, adecuada para sintesis de baja latencia.
- Ejecucion en dispositivo (on-device) y en CPU, gracias a su tamano reducido.
- Modelo ligero (small) disenado para entornos con recursos limitados.
- No se documentan capacidades de tool calling, agentes, vision ni audio de entrada.

## Casos de uso

- Sintesis de voz en aplicaciones moviles: al ejecutarse en CPU y con solo 49,4 M de parametros, puede integrarse en apps Android o iOS para leer texto sin depender de servicios en la nube.
- Asistentes de voz embebidos en dispositivos IoT: el modelo cabe en repositorios de 0,2 GB y puede desplegarse en hardware de bajo consumo para respuestas habladas en coreano o ingles.
- Lectura de contenido accesible: conversion de texto a voz para lectores de pantalla o audiolibros ligeros, con clonacion de voz para personalizar la locucion.
- Generacion de voz en streaming para chatbots: la capacidad de streaming permite emitir audio de forma incremental mientras se genera la respuesta de texto.
- Prototipado rapido de interfaces de voz: el acceso via libreria pocket-tts facilita integraciones experimentales en entornos de desarrollo sin GPU.
- Localizacion de contenido en coreano e ingles: doblaje o narracion automatica de material textual en ambos idiomas con un unico modelo.
- Sistemas de atencion telefónica automatizada de bajo coste: al no requerir GPU, reduce el coste de infraestructura para sintesis de respuestas pregrabadas o dinamicas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; por el tamano (49,4 M de parametros, ~0,2 GB en safetensors), es plausible su ejecucion en CPU sin GPU, aunque no se confirma en la informacion.
- GPU recomendadas: no disponible; el modelo esta orientado a CPU y on-device, por lo que no requiere GPU dedicada.
- Compatibilidad con GPU de consumo: previsiblemente si, dado el tamano, aunque no se documenta.
- Opciones de despliegue: libreria pocket-tts; no se confirman integraciones con vLLM, llama.cpp, Ollama o TGI (herramientas orientadas a LLM, no a TTS).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se han proporcionado datos de modelos comparables de la misma categoria (TTS ligero coreano/ingles) en la informacion disponible.

## Limitaciones y advertencias

- Acceso restringido (gated): es necesario aceptar las condiciones en Hugging Face antes de descargar el modelo.
- Solo soporta coreano e ingles; no hay soporte documentado de otros idiomas.
- No se han publicado benchmarks, por lo que el rendimiento real (naturalidad, inteligibilidad, latencia) es desconocido.
- El modelo tiene 0 descargas y 0 likes en el momento de la ficha, lo que indica ausencia de validacion por parte de la comunidad.
- Riesgo de alucinacion o artefactos en la sintesis de voz no evaluado; no hay datos sobre sesgos acusticos o de hablantes.
- La licencia CC-BY-4.0 permite uso comercial con atribucion, pero conviene verificar las condiciones del modelo base kyutai/pocket-tts, que podrian imponer restricciones adicionales.
- No se documentan limitaciones de contexto ni de longitud de texto de entrada.
- La dependencia de la libreria pocket-tts limita la portabilidad a otros frameworks.

## Enlaces

- Hugging Face: https://huggingface.co/Hanish/ullim-50m
- Modelo base: https://huggingface.co/kyutai/pocket-tts
- Paper: https://arxiv.org/abs/2509.06926
- Dataset coreano: https://huggingface.co/datasets/seastar105/emilia-yodas-ko-filtered-pocket-tts
- Dataset HiFiTTS-2: https://huggingface.co/datasets/nvidia/hifitts-2
