# datahiveai/moshi-turn-taking-lora

## Resumen

`datahiveai/moshi-turn-taking-lora` es un adaptador LoRA publicado por DataHive AI sobre el modelo base `kyutai/moshiko-pytorch-bf16`, el modelo de dialogo hablado full-duplex desarrollado por Kyutai Labs. El adaptador esta disenado especificamente para mejorar la gestion de turnos (turn-taking) en conversaciones habladas, es decir, la capacidad del modelo de decidir cuando debe hablar, cuando debe callar y cuando debe ceder la palabra al interlocutor en un dialogo de voz en tiempo real.

La relevancia de este adaptador reside en que el turn-taking es uno de los problemas mas dificiles en sistemas de voz conversacionales full-duplex: a diferencia de los modelos por turnos clasicos (que esperan a que el usuario termine de hablar), Moshi procesa audio de entrada y salida simultaneamente, y un LoRA especializado permite afinar ese comportamiento sin reentrenar el modelo completo. El repositorio ocupa 0,8 GB y la licencia es CC-BY-4.0, aunque el acceso esta restringido (gated) y requiere aceptar condiciones en Hugging Face.

Se trata de un adaptador de bajo rango (LoRA) sobre un modelo de aproximadamente 7B parametros con arquitectura basada en un transformer temporal y un codec de audio neuronal (Mimi). No se dispone de informacion detallada sobre el dataset de entrenamiento del adaptador, el numero de tokens de audio utilizados ni los hiperparametros de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre Moshi (transformer temporal + codec de audio Mimi, full-duplex) |
| Parametros totales | no disponible (el modelo base Moshi ronda los 7B; el adaptador LoRA anade un subconjunto de parametros de bajo rango) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (Moshi procesa audio en streaming continuo, sin ventana de contexto discreta documentada en esta ficha) |
| Tipos de cuantizacion | no disponible (formato de pesos del adaptador en safetensors; el modelo base admite bf16 y cuantizaciones derivadas) |
| Idiomas soportados | en (ingles) |
| Licencia | cc-by-4.0 |
| Formato de pesos | safetensors (adaptador LoRA); modelo base en PyTorch bf16 |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `kyutai/moshiko-pytorch-bf16`, un modelo de dialogo hablado full-duplex de Kyutai. Moshi combina un codec de audio neuronal (Mimi), que tokeniza el audio en streams semanticos y acusticos a baja latencia, con un transformer temporal que procesa simultaneamente los tokens de audio del usuario y los del asistente. Este diseno permite que el modelo escuche y hable a la vez, con una latencia teorica de unos 160 ms en el modelo original.

El LoRA `moshi-turn-taking-lora` se ha entrenado presumiblemente para ajustar el comportamiento de cesion de turno: cuando el modelo debe permanecer en silencio, cuando debe interrumpir y cuando debe responder. Sin embargo, la model card disponible no detalla el dataset de entrenamiento, el numero de horas de audio, la composicion de los dialogos, ni si se emplearon tecnicas de RLHF o DPO. Tampoco se documentan innovaciones adicionales mas alla del propio diseno full-duplex del modelo base. Toda esta informacion debe considerarse no disponible.

## Capacidades

- Dialogo hablado full-duplex en tiempo real: el modelo puede escuchar y generar audio simultaneamente, lo que permite interrupciones y solapamiento natural.
- Gestion de turnos mejorada: el adaptador LoRA esta orientado a mejorar la deteccion de cuando el interlocutor ha terminado de hablar y cuando el modelo debe ceder la palabra.
- Generacion de voz (speech-to-speech): el modelo produce audio directamente, sin pipeline separado de ASR + LLM + TTS.
- Comprension de audio de entrada en ingles.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes multi-paso ni razonamiento multi-step.
- Capacidades multilingues limitadas al ingles segun la informacion disponible.
- No se documentan modos especiales como thinking mode, vision o audio de entrada adicional mas alla del propio dialogo hablado.

## Casos de uso

- Asistentes de voz conversacionales en tiempo real: el adaptador permite que el asistente gestione interrupciones y silencios de forma mas natural, adecuado para centros de llamadas o asistentes domesticos donde el usuario espera respuestas inmediatas sin pulsar botones.
- Atencion al cliente telefonica automatizada: el modelo puede mantener dialogos hablados multi-turno con deteccion de fin de turno, reduciendo la sensacion de robotizacion en llamadas de soporte.
- Interfaces de voz para aplicaciones de manos libres: en entornos donde el usuario no puede tocar una pantalla (conduccion, cocina, industria), el full-duplex permite conversaciones fluidas con interrupciones.
- Prototipado de agentes de voz para investigacion: investigadores que estudian turn-taking pueden usar este LoRA como punto de partida para experimentos de cesion de turno sin reentrenar Moshi desde cero.
- Sistemas de tutoria o practica de idiomas: el modelo puede mantener conversaciones habladas en ingles con gestion natural de turnos, util para practicar speaking con feedback en tiempo real.
- Evaluacion de modelos full-duplex: el adaptador sirve como referencia para comparar estrategias de turn-taking en benchmarks de dialogo hablado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; el modelo base Moshi en bf16 requiere del orden de 14-16 GB de VRAM para los pesos, mas el coste del codec Mimi y el estado de streaming.
- GPU recomendadas: no disponibles en la informacion proporcionada; por el tamano del modelo base, se situaria en el rango de GPUs con 16 GB o mas (por ejemplo, RTX 4090, A100, H100), aunque no hay confirmacion en la ficha.
- Cabe en GPU de consumo: no confirmado; probablemente en GPUs con 16 GB o mas, pero no hay dato oficial.
- Opciones de despliegue: la libreria indicada es `moshi`; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI para este adaptador.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Full-duplex | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| datahiveai/moshi-turn-taking-lora | LoRA sobre Moshi (~7B base) | no disponible | Si | CC-BY-4.0 | Gated en HF |
| kyutai/moshiko-pytorch-bf16 (base) | ~7B | no disponible | Si | CC-BY-4.0 (segun el autor del adaptador) | Publico en HF |
| Modelos speech-to-speech por turnos (p. ej. pipelines ASR+LLM+TTS) | variable | variable | No | variable | Amplia |

No se dispone de datos de rendimiento comparativo entre este adaptador y alternativas, por lo que la comparativa se limita a caracteristicas estructurales.

## Limitaciones y advertencias

- Acceso restringido (gated): es necesario aceptar condiciones en Hugging Face antes de descargar el adaptador.
- Solo ingles: el adaptador no declara soporte multilingue.
- Sin benchmarks publicados: no hay evidencia cuantitativa de mejora en turn-taking respecto al modelo base.
- Riesgo de alucinacion y respuestas incoherentes en audio, comun en modelos generativos de voz.
- Sesgos desconocidos: no se documenta la composicion del dataset de entrenamiento, por lo que no se pueden evaluar sesgos de genero, acento o dominio.
- Licencia CC-BY-4.0: permite uso comercial con atribucion, pero conviene verificar las condiciones del modelo base Moshi y del codec Mimi, que pueden tener terminos adicionales.
- Dependencia del ecosistema `moshi`: el adaptador requiere la libreria Moshi y el modelo base, lo que limita su portabilidad a otros stacks de inferencia.
- Fecha de creacion futura (2026-12-04) en los metadatos: conviene verificar la vigencia y el soporte del repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/datahiveai/moshi-turn-taking-lora
- Modelo base: https://huggingface.co/kyutai/moshiko-pytorch-bf16
- Repositorio de Kyutai Moshi: no disponible en la informacion proporcionada
- Paper de Moshi: no disponible en la informacion proporcionada
- Demo: no disponible en la informacion proporcionada
