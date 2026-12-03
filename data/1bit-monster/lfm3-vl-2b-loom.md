# 1bit-MONSTER/lfm3-vl-2b-loom

## Resumen

LFM3-VL-2B-Loom es un paquete de despliegue en formato Loom para el checkpoint GGUF `LiquidAI/LFM3-VL-2B-GGUF` (cuantizacion Q4_K_M), publicado por el usuario 1bit-MONSTER. No se trata de un modelo nuevo ni de un fine-tune con pesos modificados: el autor empaqueta el GGUF original de LiquidAI junto con programas `.loom` y una tarjeta `model.json` para servirlo mediante `loom-serve`, el runtime del ecosistema Loom orientado a GPUs AMD (en concreto, el SoC Ryzen AI Max+ 395 "Strix Halo", gfx1151).

El modelo subyacente es LFM3-VL-2B de LiquidAI, un modelo de 2B parametros con capacidad de vision (segun la model card del autor, el modelo original acepta imagenes, aunque el runtime Loom no las soporta). El paquete esta pensado para inferencia local en hardware AMD con memoria unificada, y el autor publica mediciones comparativas frente a llama.cpp ROCm sobre la misma maquina, con mejoras de entre el 17 % y el 64 % en throughput segun el escenario.

La relevancia de esta ficha es acotada: no documenta un modelo nuevo sino un artefacto de empaquetado y serving. La licencia es MIT (heredada del modelo base), el contexto configurado es de 128.000 tokens por peticion y el soporte de tool calling y modo thinking esta presente en el preset.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base LiquidAI/LFM3-VL-2B; el paquete no detalla la arquitectura interna) |
| Parametros totales | 2B (segun el nombre del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | 128.000 tokens por peticion (preset Loom) |
| Tipos de cuantizacion | Q4_K_M (GGUF) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (empaquetado como programa `.loom` + `model.json`) |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna del modelo base LFM3-VL-2B en el material proporcionado: la model card del paquete Loom no describe capas, atencion, tipo de transformer ni composicion del dataset de entrenamiento. El nombre del modelo base indica capacidad vision-lenguaje (VL) y un tamano de 2B parametros, pero no se detalla si emplea atencion lineal, MoE u otra variante.

El paquete en si no modifica los pesos: el autor indica explicitamente que se trata del "unmodified GGUF checkpoint" de LiquidAI. El trabajo tecnico consiste en la generacion de kernels y la configuracion del preset de `loom-serve` (pool de memoria fijo, espera activa de completions GPU con `completion_spin_ns=4294967295`). No se documenta RLHF, DPO ni proceso de alineacion alguno en este artefacto.

## Capacidades

- Generacion de texto conversacional mediante API compatible con OpenAI (`/v1/chat/completions`).
- Tool calling en formato OpenAI (`tools` y `tool_calls`), segun la tabla de features del autor.
- Modo razonamiento (thinking) activado por defecto, desactivable con `chat_template_kwargs: {"enable_thinking": false}`.
- Contexto de hasta 128.000 tokens por peticion.
- Concurrencia de 4 peticiones simultaneas.
- Limite de 4.096 tokens de salida por peticion (preset `max_tokens`).
- Entrada de imagen: no soportada por el runtime Loom, aunque el modelo base la admite.
- Entrada y salida de audio: no aplicable.
- Decodificacion especulativa: no aplicable (no hay cabecera MTP en el GGUF ni drafter para este modelo).
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Asistente conversacional local en estaciones de trabajo AMD Strix Halo: el modelo se sirve con `loom-serve` sobre memoria unificada y ofrece una API compatible con OpenAI, lo que permite conectar clientes existentes sin adaptadores. El contexto de 128k permite mantener conversaciones largas sin truncar.
- Automatizacion con tool calling en entornos de escritorio: el soporte de `tools` y `tool_calls` en formato OpenAI permite integrar el modelo en asistentes que invocan funciones locales (lectura de ficheros, consultas a bases de datos, ejecucion de comandos) sin necesidad de infraestructura cloud.
- Procesamiento de documentos largos en local: con prefill medido de 4.781 tok/s a 32k tokens de documento y 129 tok/s de decodificacion en ese mismo contexto, resulta viable resumir o extraer informacion de documentos extensos en hardware de consumo profesional.
- Servicio multi-cliente ligero: los 4 streams concurrentes con 588 tok/s agregados permiten atender a un pequeno equipo de desarrolladores sobre una unica maquina, por ejemplo para tareas de generacion de codigo o revision de texto.
- Prototipado de agentes multi-paso: el modo thinking y el tool calling permiten construir bucles de razonamiento con llamadas a herramientas; conviene desactivar thinking para tareas de baja latencia.
- Evaluacion de runtimes alternativos: el paquete sirve como banco de pruebas reproducible para comparar Loom frente a llama.cpp ROCm en la misma maquina y con el mismo GGUF, con metodologia documentada por el autor.
- Despliegue en entornos sin conectividad: al ser un artefacto local con licencia MIT, puede ejecutarse en maquinas aisladas sin dependencia de APIs externas.

## Benchmarks y rendimiento

El autor publica mediciones de throughput de Loom frente a llama.cpp ROCm sobre AMD Ryzen AI Max+ 395 (Radeon 8060S, 228 GB/s, 44 TFLOP/s sostenidos a 85 W). No se publican resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la informacion disponible.

| Metrica | llama.cpp | Loom | Margen vs mejor llama.cpp | Roofline | Loom % del roofline |
|---|---|---|---|---|---|
| Decode tok/s, prompt corto | 143,6 | 168,5 | +17 % | 208,9 | 81 % |
| Decode tok/s, contexto 2k | 121,4 | 166,1 | +37 % | 203,8 | 82 % |
| Decode tok/s, contexto 32k | 101,0 | 129,1 | +28 % | 153,3 | 84 % |
| Prefill tok/s, documento 1k | 4930,5 | 6501,4 | +32 % | 14757,5 | 44 % |
| Prefill tok/s, documento 2k | 5102,4 | 6550,0 | +28 % | 14636,3 | 45 % |
| Prefill tok/s, documento 8k | 4635,2 | 5943,4 | +28 % | 13949,0 | 43 % |
| Prefill tok/s, documento 16k | 3950,3 | 5476,3 | +39 % | 13127,1 | 42 % |
| Prefill tok/s, documento 32k | 3521,0 | 4781,7 | +36 % | 11743,2 | 41 % |
| 4 streams, decode agregado tok/s | 358,9 | 588,0 | +64 % | 820,1 | 72 % |
| Decodificacion especulativa, tokens aceptados | n/a | n/a | n/a | n/a | n/a |

Metodologia declarada: misma maquina, misma sesion, mismo GGUF y mismos prompts; mediana de 1 sesion (4 streams: mediana de 1); Loom cronometrado por el cliente y llama.cpp por su servidor; sin barrido de ajustes en ningun motor; argumentos del servidor llama.cpp ROCm no registrados. Medicion del 2026-12-02.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el checkpoint es un GGUF Q4_K_M de un modelo de 2B parametros, por lo que el peso de los pesos ronda los 1,5 GB en Q4, aunque el pool de memoria del preset y el contexto de 128k incrementan el consumo total.
- GPU recomendadas: el autor ha validado el paquete en AMD Ryzen AI Max+ 395 con Radeon 8060S (gfx1151, memoria unificada, 228 GB/s). No se documentan otras GPU.
- GPU de consumo: el modelo base de 2B en Q4_K_M es compatible por tamano con GPUs de consumo, pero el runtime Loom esta orientado a AMD y el paquete concreto solo se ha medido en Strix Halo; no hay evidencia de funcionamiento en otras tarjetas.
- Opciones de despliegue: `loom-serve` (runtime Loom, instalacion via `pipx install "hrx-loom[hf]==0.3.0"`). El GGUF subyacente es compatible con llama.cpp y derivados (Ollama, etc.), aunque el paquete `.loom` en si es especifico de Loom.
- Latencia y throughput: decode de 168,5 tok/s en prompt corto, 166,1 tok/s a 2k de contexto y 129,1 tok/s a 32k; prefill entre 4.781 y 6.550 tok/s segun longitud del documento; 588 tok/s agregados con 4 streams. Todo medido en Strix Halo con espera activa de completions GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vision | Licencia | Runtime | Notas |
|---|---|---|---|---|---|---|
| LFM3-VL-2B-Loom (este paquete) | 2B | 128k | Si en modelo base, no en Loom | MIT | Loom (AMD) | Mediciones propias frente a llama.cpp |
| LiquidAI/LFM3-VL-2B-GGUF (base) | 2B | no disponible | Si | MIT | llama.cpp y otros | Checkpoint original sin empaquetar |
| llama.cpp ROCm (mismo GGUF) | 2B | no disponible | Si | MIT (modelo) | llama.cpp | Referencia de rendimiento del autor: 143,6 tok/s decode corto |

No se dispone de datos de benchmarks de calidad ni de comparativas con otros modelos de 2B en la informacion proporcionada, por lo que la comparacion se limita a parametros, contexto, licencia y rendimiento de serving medido.

## Limitaciones y advertencias

- El paquete no incluye evidencia de correccion: las puertas `kernel_tests`, `golden`, `compare`, `consistency` y `agent` figuran como "no evidence" en la tabla del autor. No hay garantia de que la salida coincida token a token con la referencia de llama.cpp.
- La entrada de imagen no esta soportada por Loom pese a que el modelo base es vision-lenguaje; se pierde la capacidad multimodal principal del checkpoint original.
- El runtime esta atado a hardware AMD (medido solo en Strix Halo, gfx1151); no hay evidencia de funcionamiento en GPU NVIDIA ni en otras arquitecturas AMD.
- La opcion `completion_spin_ns=4294967295` emplea espera activa: consume CPU mientras hay trabajo en GPU, lo que puede penalizar en despliegues con muchos procesos o en maquinas compartidas.
- Las mediciones son mediana de 1 sesion, sin barrido de ajustes y con argumentos del servidor llama.cpp no registrados; la reproducibilidad es limitada.
- No se documentan sesgos, comportamiento multilingue ni tasas de alucinacion del modelo base en la informacion disponible.
- Licencia MIT heredada del modelo base: permite uso comercial, pero conviene verificar los terminos del checkpoint original de LiquidAI antes de desplegar en produccion.
- El modelo tiene 2B parametros: es adecuado para tareas ligeras y automatizacion local, pero no para razonamiento complejo de alta exigencia.
- El limite de salida del preset es de 4.096 tokens, inferior al contexto de entrada de 128k.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/1bit-MONSTER/lfm3-vl-2b-loom
- Modelo base: https://huggingface.co/LiquidAI/LFM3-VL-2B-GGUF
- Repositorio del runtime Loom: https://github.com/ROCm/hrx-system
- Flujo de trabajo loom-skills: https://github.com/loom-fun/loom-skills
- Sitio del ecosistema Loom: https://loom-fun.github.io/loom-dev/
