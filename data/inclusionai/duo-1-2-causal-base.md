# inclusionAI/Duo-1.2-causal-base

## Resumen

Duo-1.2-causal-base es un modelo mundial (world model) multimodal y full-duplex desarrollado por inclusionAI, disenado para interaccion audiovisual en tiempo real. No es un modelo de lenguaje al uso: se trata de un sistema generativo que modela de forma reciproca video y audio, es decir, que puede generar y responder a flujos audiovisuales de manera simultanea en ambos sentidos, lo que la model card denomina "interaccion full-duplex". Esta variante "causal-base" es la version 1.2, con mejoras en la calidad de generacion respecto a iteraciones previas.

El modelo se distribuye como un paquete completo que incluye los pesos de "Realization" y su backbone, un modelo de "Intent" con su adaptador, codecs de video y audio, un reconocedor de voz y un alineador forzado. Esta composicion indica que el sistema cubre la cadena completa de un pipeline audiovisual conversacional: percepcion (reconocimiento y alineamiento) y generacion (video y audio). El repositorio ocupa 153,4 GB y los pesos se empaquetan en formato PyTorch Distributed Checkpoint (DCP).

Es relevante ahora porque aborda un problema emergente: la generacion audiovisual interactiva y bidireccional, no solo la sintesis offline. Los pesos se inicializaron a partir de MiniMax H3 y fueron entrenados posteriormente por el equipo de Duo, y se publican bajo la licencia comunitaria minimax-h3-community-license, lo que condiciona su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo mundial multimodal causal (backbone + Realization + Intent con adaptador); detalles de capas no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en PyTorch DCP) |
| Idiomas soportados | no disponible |
| Licencia | minimax-h3-community-license (license: other) |
| Formato de pesos | PyTorch Distributed Checkpoint (DCP); repo con safetensors y diffusers como tags |
| Tamano del repositorio | 153,4 GB |
| Sampler por defecto | Euler, 50 pasos, flow shift 1,0 |
| Version / variante | Duo 1.2, causal base |
| Pipeline | any-to-any |

## Arquitectura y entrenamiento

La informacion disponible describe Duo como un modelo mundial causal para interaccion audiovisual full-duplex, con un backbone y un modulo de "Realization" que produce las salidas generativas. El paquete incorpora ademas un modelo de "Intent" con adaptador, codecs de video y audio, un reconocedor de voz y un alineador forzado, lo que sugiere una arquitectura compuesta donde la intencion del usuario se modela y se traduce en generacion audiovisual sincronizada. El caracter "causal" implica generacion autoregresiva o dependiente del pasado, adecuada para streaming en tiempo real.

No se especifican en la informacion proporcionada el numero de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de RLHF o DPO. Si se indica que los pesos se inicializaron desde MiniMax H3 y se entrenaron despues por el equipo de Duo, y que la version 1.2 incorpora mejoras de calidad de generacion. El sampler por defecto (Euler, 50 pasos, flow shift 1,0) apunta a un esquema de generacion basado en flow matching o difusion, coherente con los tags de diffusers.

## Capacidades

- Generacion de video y audio de forma conjunta y sincronizada.
- Interaccion full-duplex: el modelo puede responder a entradas audiovisuales mientras genera salida, en lugar de un esquema por turnos.
- Modelado de "intencion" mediante un modulo Intent dedicado y un adaptador.
- Reconocimiento de voz integrado (speech recognizer incluido en el paquete).
- Alineamiento forzado (forced aligner) para sincronizar audio y video o transcripciones.
- Procesamiento any-to-any segun el pipeline declarado.
- Capacidades multilingues: no disponible.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.

## Casos de uso

- Avatares conversacionales en tiempo real: el modelo puede generar video y audio sincronizados de un personaje que responde a la entrada del usuario, aprovechando su naturaleza full-duplex para reducir la latencia percibida en la conversacion.
- Asistentes audiovisuales interactivos: integrado con el reconocedor de voz incluido, permite construir asistentes que ven y escuchan al usuario y responden con video y audio generados.
- Prototipado de entornos simulados: como world model, sirve para generar respuestas audiovisuales coherentes a acciones del usuario en entornos virtuales o de entrenamiento.
- Investigacion en interaccion multimodal: el paquete completo (Intent, codecs, alineador) facilita experimentos sobre sincronizacion audio-video y modelado de intencion sin tener que ensamblar cada componente.
- Generacion de contenido audiovisual condicionada: util para producir clips con audio coherente a partir de una intencion o contexto, con el sampler Euler de 50 pasos como configuracion por defecto.
- Doblaje y alineamiento audiovisual: el alineador forzado y el codec de audio permiten experimentar con sincronizacion de voz y video en pipelines de postproduccion.
- Evaluacion de modelos mundiales: como base causal, sirve de referencia para comparar tecnicas de generacion full-duplex en investigacion academica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El repositorio completo ocupa 153,4 GB, por lo que el almacenamiento necesario para los pesos en disco es de al menos ese tamano.
- VRAM estimada para inferencia: no disponible; depende del numero de parametros, que no se especifica.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Compatibilidad con GPU de consumo: no disponible; el tamano del bundle y el uso de PyTorch DCP sugieren despliegues en hardware de datacenter, pero no se confirma.
- Opciones de despliegue: el paquete se carga mediante el repositorio de codigo inclusionAI/Duo; no se mencionan integraciones con vLLM, llama.cpp, Ollama o TGI (no aplicables a un modelo audiovisual de este tipo).
- Latencia y throughput: no disponibles; el sampler por defecto de 50 pasos Euler condiciona el coste computacional de la generacion.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones detalladas de modelos comparables en la informacion proporcionada. Como referencia cualitativa, los modelos mundiales audiovisuales interactivos son una categoria emergente y no se han facilitado alternativas concretas con las que comparar parametros, contexto o licencia.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Duo-1.2-causal-base | no disponible | no disponible | minimax-h3-community-license | Hugging Face, ModelScope |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La licencia minimax-h3-community-license es de tipo "other" y condiciona el uso comercial; es imprescindible revisar LICENSE y NOTICE antes de cualquier despliegue en produccion.
- Los pesos se inicializaron desde MiniMax H3, por lo que pueden heredar sesgos y comportamientos del modelo original.
- Riesgo de alucinacion y de generar contenido audiovisual no fiel a la intencion del usuario; no se han publicado evaluaciones al respecto.
- No se especifican los idiomas soportados, lo que limita la planificacion de despliegues multilingues.
- El formato PyTorch DCP y el tamano del bundle (153,4 GB) complican el despliegue en entornos con recursos limitados.
- No hay informacion sobre limites de contexto, cuantizacion o latencia, datos criticos para evaluar su viabilidad en tiempo real.
- Al ser una variante "base" causal, puede requerir ajuste o componentes adicionales para tareas concretas.

## Enlaces

- Hugging Face: https://huggingface.co/inclusionAI/Duo-1.2-causal-base
- Paper (arXiv): https://arxiv.org/abs/2611.15131
- Homepage: https://duo-v1.github.io/
- Coleccion de modelos: https://huggingface.co/collections/inclusionAI/duo-v1
- ModelScope: https://www.modelscope.cn/collections/inclusionAI/Duo-v1
- Codigo: https://github.com/inclusionAI/Duo
