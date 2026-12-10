# Margret88o888/dialogue-to-duplex

## Resumen

Dialogue-to-Duplex (D2) es un adaptador de ajuste fino que convierte modelos de voz preentrenados en modelos de lenguaje hablado full-duplex, capaces de escuchar y hablar simultaneamente. Lo desarrolla el autor identificado en Hugging Face como Margret88o888 (repositorio de codigo bajo el usuario penguinfish1688) y se publica como adaptador sobre Qwen3-Omni-30B-A3B-Instruct, un modelo omni de Qwen con arquitectura MoE de 30.000 millones de parametros totales y 3.000 millones activos.

El problema que aborda es el del turn-taking en conversacion hablada: los modelos de voz tradicionales funcionan por turnos estrictos (escuchar, transcribir, generar, sintetizar), lo que introduce latencia y no permite interrupciones ni solapamiento. D2 introduce un encoder audio causal destilado y un ajuste fino conversacional que ensena al modelo cuando responder, cuando seguir escuchando y cuando ceder ante una interrupcion, manteniendo el generador de voz nativo del modelo base.

La relevancia actual esta en que permite desplegar interaccion de voz en tiempo real sobre un backbone ya entrenado, sin reentrenar desde cero. El checkpoint por defecto procesa audio en tramas de 80 ms y genera texto y habla de forma simultanea; se publican nueve variantes con tramas de 80 a 1040 ms para Qwen y de 100 a 800 ms para LLaMA-Omni 2. El modelo solo declara soporte de ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador sobre Qwen3-Omni-30B-A3B-Instruct (MoE transformer omni con encoder audio causal destilado) |
| Parametros totales | 30.000 millones (heredados del modelo base) |
| Parametros activos | 3.000 millones (MoE, heredado del modelo base) |
| Longitud de contexto | Contexto de audio por defecto de aproximadamente 54 segundos (ampliable con `--kv-budget`) |
| Tipos de cuantizacion | No disponible (la documentacion describe inferencia en BF16) |
| Idiomas soportados | Ingles (en) |
| Licencia | No disponible |
| Formato de pesos | No disponible (repo de 2,0 GB; pesos completos del backbone citados en aproximadamente 73 GB) |

## Arquitectura y entrenamiento

D2 parte de Qwen3-Omni-30B-A3B-Instruct, un transformer con mezcla de expertos (30B totales, 3B activos) que procesa audio y genera texto y habla. Sobre ese backbone, D2 anade un encoder audio causal destilado que sustituye al encoder original no causal, de modo que el modelo puede procesar el flujo de audio entrante en tramas fijas sin mirar al futuro. El generador de voz nativo del modelo base se conserva intacto.

El entrenamiento consiste en un ajuste fino conversacional orientado a full-duplex: el modelo aprende a decidir cuando responder, cuando continuar escuchando y cuando ceder el turno ante una interrupcion. La model card cita un checkpoint de referencia en la actualizacion 10.000 pasos para cada variante, junto con su encoder de streaming correspondiente. Se publican nueve variantes: cinco para Qwen con tramas de 80, 160, 320, 640 y 1040 ms, y cuatro para LLaMA-Omni 2 con tramas de 100, 200, 400 y 800 ms. El intervalo de trama es el paso de procesamiento de audio; la latencia de respuesta depende ademas de la generacion y del computo. No se detalla en la informacion disponible la composicion del dataset de dialogo ni si se empleo RLHF o DPO.

## Capacidades

- Interaccion de voz full-duplex: escucha y habla de forma simultanea sobre un reloj de audio de 80 ms en el checkpoint por defecto.
- Generacion conjunta de texto y habla a partir de audio de entrada (pipeline audio-to-audio).
- Gestion de turnos: decide cuando responder, cuando seguir escuchando y cuando ceder ante interrupciones.
- Encoder de streaming causal con latencias configurables mediante la duracion de trama (80 a 1040 ms en Qwen).
- Interfaz de navegador con microfono para conversacion en vivo, ademas de inferencia sobre ficheros WAV.
- Traza de eventos y transcripcion de salida en formato JSON junto al audio generado.
- Capacidades multimodales y de razonamiento heredadas del backbone Qwen3-Omni (no detalladas en la informacion disponible).
- Soporte de tool calling y de agentes: no disponible en la informacion proporcionada.
- Capacidades multilingues: solo ingles declarado.

## Casos de uso

- Asistentes de voz conversacionales en tiempo real: el modelo procesa audio entrante en tramas de 80 ms y puede responder mientras el usuario sigue hablando, lo que reduce la latencia percibida frente a pipelines por turnos.
- Atencion al cliente telefonica: la capacidad de ceder el turno ante interrupciones permite gestionar conversaciones donde el usuario corrige o interrumpe al agente sin cortar la respuesta.
- Demos interactivas en navegador: la aplicacion incluida (`d2-qwen app`) expone una interfaz web con microfono y auriculares, util para validar la experiencia full-duplex antes de integrar en producto.
- Investigacion en modelos de lenguaje hablado: las nueve variantes de trama permiten estudiar el compromiso entre latencia de procesamiento y calidad en benchmarks como VoiceBench y Full-Duplex-Bench.
- Evaluacion de estrategias de turn-taking: la traza de eventos en JSON permite analizar cuando el modelo decide responder o escuchar, util para depurar politicas de dialogo.
- Prototipado de agentes de voz con contexto medio: el contexto de audio por defecto de unos 54 segundos, ampliable con `--kv-budget`, cubre interacciones de varios turnos sin reentrenamiento.
- Transcripcion y respuesta hablada por lotes: la inferencia sobre ficheros WAV con `--tail-seconds` permite procesar grabaciones y obtener respuesta de audio y transcripcion en una sola pasada.

## Benchmarks y rendimiento

La model card indica que D2 obtiene resultados solidos en VoiceBench y Full-Duplex-Bench, pero no incluye las tablas numericas en la informacion proporcionada. No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el backbone es de 30B parametros con 3B activos y la documentacion recomienda BF16, lo que implica pesos en el orden de decenas de GB.
- GPU recomendada por el autor: RTX PRO 6000 Blackwell de 96 GB.
- Memoria de sistema recomendada: 96 GB de RAM.
- Espacio en disco: al menos 100 GB libres, de los cuales aproximadamente 73 GB son pesos del modelo.
- Entorno: Linux, Python 3.12, controlador NVIDIA 580 o superior (la build de PyTorch fijada usa CUDA 13), git, ffmpeg, libsndfile y compilador de C++.
- Cabe en GPU de consumo: no disponible; no se documenta soporte para GPUs de consumo ni cuantizacion.
- Opciones de despliegue: CLI propia (`d2-qwen infer`, `d2-llama infer`), aplicacion web integrada (`d2-qwen app`) y descarga anticipada de pesos (`download`). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Rendimiento: usa BF16, cache KV de tamano fijo y CUDA graphs para prefill y decodificacion serial; el autor remite a un script de comprobacion de rendimiento en tiempo real en el repositorio. Cifras de latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Dialogue-to-Duplex (Qwen3-Omni-D2) | 30B totales / 3B activos | Audio de aprox. 54 s por defecto | Full-duplex sobre Qwen3-Omni | No disponible | Hugging Face, 0 descargas |
| LLaMA-Omni 2-D2 | No disponible | No disponible | Full-duplex sobre LLaMA-Omni 2 | No disponible | Hugging Face (variantes llama-100ms a llama-800ms) |
| Qwen3-Omni-30B-A3B-Instruct (base) | 30B totales / 3B activos | No disponible | Omni por turnos | No disponible | Hugging Face (Qwen) |

No se dispone de datos de rendimiento comparado entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Solo declara soporte de ingles; no se documenta comportamiento en castellano ni en otros idiomas.
- La licencia no esta disponible, lo que impide confirmar si se permite uso comercial; debe verificarse antes de cualquier despliegue en produccion.
- El repositorio tiene 0 descargas y 0 likes, y fue creado y actualizado en la misma fecha: no hay evidencia de validacion por parte de la comunidad.
- El modelo es un adaptador sobre Qwen3-Omni-30B-A3B-Instruct; hereda los sesgos y riesgos de alucinacion del backbone, que no se detallan en la informacion disponible.
- El contexto de audio por defecto es de aproximadamente 54 segundos; conversaciones mas largas requieren aumentar `--kv-budget`, con el coste de memoria asociado.
- Los requisitos de hardware son elevados (96 GB de VRAM recomendados, 96 GB de RAM, 100 GB de disco) y no se documenta cuantizacion para reducir huella.
- La primera puesta en marcha compila kernels y puede tardar varios minutos; se recomienda usar auriculares para evitar realimentacion acustica en la demo.
- El intervalo de trama no equivale a la latencia de respuesta: esta depende tambien de la generacion y del computo, y no se publican cifras concretas.
- La documentacion remite a un paper en arXiv y a un repositorio de GitHub bajo un usuario distinto al del modelo en Hugging Face; conviene verificar la autoria y la procedencia antes de confiar en los resultados citados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Margret88o888/dialogue-to-duplex
- Paper: https://arxiv.org/html/2610.17124v1
- Demo: https://d2-duplex-demo.github.io/
- Repositorio GitHub: https://github.com/penguinfish1688/D2-dialogue-to-duplex
- Documentacion de rendimiento: https://github.com/penguinfish1688/D2-dialogue-to-duplex/blob/main/benchmarks/README.md
- Requisitos de controlador CUDA de NVIDIA: https://docs.nvidia.com/deploy/cuda-compatibility/minor-version-compatibility.html
- Modelo base: https://huggingface.co/Qwen/Qwen3-Omni-30B-A3B-Instruct
- Variantes Qwen: https://huggingface.co/penguinfish1688/dialogue-to-duplex/tree/qwen-80ms
