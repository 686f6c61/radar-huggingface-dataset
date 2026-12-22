# Harambus/NemoChonk-Nano-95B-A7B-Uncensored-MXFP4_MOE-loom

## Resumen

NemoChonk-Nano-95B-A7B-Uncensored-MXFP4_MOE-loom es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) generado a partir del checkpoint GGUF sin modificar `Harambus/NemoChonk-Nano-95B-A7B-Uncensored-GGUF-cardfmt`, concretamente el fichero `NemoChonk-Nano-95B-A7B-Preview-Uncensored-MXFP4_MOE-00001-of-00002.gguf`. Lo publica el usuario Harambus y esta orientado a la ejecucion local sobre GPUs AMD, en particular el SoC AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151).

El modelo subyacente es un transformer de tipo mezcla de expertos (MoE) con 95.000 millones de parametros totales y aproximadamente 7.000 millones activos por token, segun la nomenclatura del identificador. El paquete expone una API compatible con OpenAI (`/v1/chat/completions`) mediante `loom-serve`, admite entrada de imagen a traves de un proyector multimodal `mmproj-NemoChonk-Nano-95B-A7B-Preview-BF16.gguf` y declara una ventana de contexto nativa de 1.048.576 tokens en Strix Halo, limitada por la memoria del dispositivo.

Su relevancia radica en que demuestra un flujo de despliegue alternativo a llama.cpp sobre hardware AMD integrado con memoria unificada, con cuantizacion MXFP4 para los expertos y soporte de vision, bajo licencia MIT. No obstante, el propio autor indica que las mediciones de rendimiento y las puertas de verificacion de correctitud aun no se han vuelto a medir en esta configuracion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de mezcla de expertos (MoE), inferida del identificador y del checkpoint MXFP4_MOE |
| Parametros totales | 95B (segun el identificador del modelo) |
| Parametros activos | ~7B (segun el identificador A7B) |
| Longitud de contexto | 1.048.576 tokens nativos; en Strix Halo el preset sirve hasta 1.048.576 tokens por peticion (limitado por memoria) |
| Tipos de cuantizacion | MXFP4 para los expertos (checkpoint MXFP4_MOE); proyector de vision en BF16 |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (origen) empaquetado como programas `.loom` y `weights.loom`, con `model.json`, `tokenizer.json`, `llm_config.json` |
| Tamano del repositorio | 0,0 GB segun la ficha de Hugging Face (sin datos de pesos reflejados) |
| Concurrencia | 4 peticiones concurrentes |
| Tokens maximos de salida | 4.096 (preset `max_tokens`) |
| Entrada multimodal | Imagen, mediante `mmproj-NemoChonk-Nano-95B-A7B-Preview-BF16.gguf` |
| Version del runtime | hrx-loom 0.3.0; esquema de tarjeta `loom-card/3` |

## Arquitectura y entrenamiento

El modelo base es una arquitectura de mezcla de expertos con 95B de parametros totales y aproximadamente 7B activos por token, lo que permite un coste de computo por token propio de un modelo de ~7B manteniendo la capacidad de un modelo de 95B. Los pesos de los expertos se cuantizan en MXFP4 (formato de punto flotante de 4 bits con escala compartida por bloque), una eleccion que reduce el espacio de memoria a costa de una precision reducida en las proyecciones de los expertos. El checkpoint incluye un proyector multimodal separado en BF16 para la torre de vision.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, el proceso de alineamiento (RLHF, DPO u otro) ni sobre innovaciones tecnicas del modelo original. La model card del paquete Loom no documenta el entrenamiento del checkpoint, solo el proceso de empaquetado: generacion de kernels `.loom` a partir de `llm_config.json` mediante el flujo `loom-skills`, con verificacion de hashes sha256 de los ficheros fuente por parte de `loom-fetch`. El sufijo "Uncensored" del identificador sugiere un ajuste fino con restricciones de contenido reducidas, pero no se aporta detalle tecnico al respecto.

## Capacidades

- Generacion de texto conversacional a traves de una API compatible con OpenAI (`/v1/chat/completions`).
- Entrada de imagen en estilo OpenAI (`image_url`), con proyector `mmproj-NemoChonk-Nano-95B-A7B-Preview-BF16.gguf`; el pipeline declarado es `image-text-to-text`.
- Ventana de contexto de hasta 1.048.576 tokens por peticion en Strix Halo, lo que habilita tareas sobre documentos muy largos.
- Concurrencia de hasta 4 peticiones simultaneas.
- Salida limitada a 4.096 tokens por defecto segun el preset.
- Tool calling: la tarjeta indica "not applicable" en el paquete Loom.
- Razonamiento o modo thinking: "not applicable" en el paquete; el modelo original tiene razonamiento, pero Loom no soporta el parametro de esfuerzo de razonamiento (`reasoning effort`).
- Decodificacion especulativa: "not applicable".
- Entrada y salida de audio: sin determinar.
- Muestreo (temperatura, top_k, semilla, penalizaciones): sin determinar en la tarjeta.
- Idiomas: no disponibles.

## Casos de uso

- Analisis de documentos extensos en local: con 1.048.576 tokens de contexto en Strix Halo, el modelo puede procesar libros completos, expedientes o bases de codigo en una sola peticion, util para resumen y extraccion de informacion sin fragmentacion.
- Preguntas y respuestas sobre imagenes en escritorio: la entrada multimodal con `image_url` permite construir asistentes locales que describen capturas, extraen texto de imagenes o responden sobre diagramas sin enviar datos a la nube.
- Despliegue en equipos con GPU AMD integrada: el paquete Loom esta pensado para `loom-serve` sobre `amdgpu://`, de modo que un Ryzen AI Max+ 395 puede servir el modelo con memoria unificada y sin depender de CUDA.
- Prototipado de asistentes conversacionales con API OpenAI: al exponer `/v1/chat/completions`, se puede apuntar un cliente existente al endpoint local (`http://127.0.0.1:8080`) y reutilizar codigo de integracion sin cambios.
- Evaluacion de modelos sin censura en investigacion: el ajuste "Uncensored" resulta adecuado para estudios sobre comportamiento del modelo en dominios sensibles, siempre que se cumplan las politicas aplicables y la licencia MIT.
- Servicio multiusuario ligero: con 4 peticiones concurrentes y un preset de memoria fija (`--pool_backing=fixed`), puede atender un pequeno equipo interno en tareas de generacion de texto y vision.
- Comparacion de runtimes: el paquete incluye puertas de correctitud (`golden`, `compare`, `kl`, `vision`, `consistency`, `agent`, `sampling`) disenadas para contrastar la salida de Loom frente a llama.cpp sobre el mismo GGUF, util en proyectos de validacion de motores de inferencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La tarjeta indica explicitamente que, en Strix Halo (gfx1151), los resultados de rendimiento de este paquete "no se han vuelto a medir" y que todas las puertas de correctitud aparecen como "not yet re-measured", es decir, sin evidencia registrada. Tampoco se aportan datos de MMLU, HumanEval, GSM8K ni de latencia o throughput.

## Requisitos de hardware

- VRAM o memoria unificada: no disponible como cifra explicita. El checkpoint es de 95B en MXFP4 (4 bits por peso en los expertos), lo que situa el peso de los expertos en torno a decenas de GB, pero la tarjeta no publica el consumo real; en Strix Halo el preset dimensiona el pool de memoria y limita el contexto efectivo a 1.048.576 tokens por peticion.
- GPU objetivo: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), con memoria unificada; el paquete se sirve mediante `loom-serve --device=amdgpu://`.
- Compatibilidad con GPU de consumo: no disponible. No se documenta soporte en RTX 4090, A100, H100 ni otras GPU NVIDIA; el flujo descrito es exclusivo de AMD con `hrx-loom` 0.3.0.
- Opciones de despliegue: `loom-serve` (runtime Loom) y Lemonade (`lemonade pull Harambus/NemoChonk-Nano-95B-A7B-Uncensored-MXFP4_MOE-loom`). No se menciona soporte de vLLM, TGI, Ollama ni llama.cpp para este paquete concreto, aunque el checkpoint GGUF de origen es compatible con llama.cpp segun las puertas de referencia.
- Ajustes de ejecucion relevantes: `completion_spin_ns=4294967295` activa espera activa de finalizaciones de GPU (consume CPU mientras hay trabajo en vuelo) y `--pool_backing=fixed` reserva el pool de memoria por adelantado en lugar de crecimiento elastico.
- Latencia y throughput: no disponibles; las mediciones frente a llama.cpp estan pendientes de repetir.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato y runtime | Licencia | Notas |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Uncensored-MXFP4_MOE-loom | 95B totales, ~7B activos (MoE) | 1.048.576 tokens en Strix Halo | Loom (`.loom`), API OpenAI | MIT | Vision via proyector BF16; sin tool calling ni thinking en Loom; benchmarks no medidos |
| Harambus/NemoChonk-Nano-95B-A7B-Uncensored-GGUF-cardfmt | 95B totales, ~7B activos (MoE) | No disponible | GGUF | MIT (heredada) | Checkpoint de origen del paquete Loom; referencia de comparacion en las puertas de correctitud |
| llama.cpp sobre el mismo GGUF | 95B totales, ~7B activos (MoE) | No disponible | GGUF | MIT | Runtime de referencia usado por las puertas `golden`, `compare` y `kl`; rendimiento en Strix Halo no re-medido para este paquete |
| Lemonade | No aplica (servidor) | No disponible | Servidor local | No disponible | Via de despliegue alternativa para el mismo paquete Loom |

No se dispone de datos de modelos comparables de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- Ausencia de evidencia de correctitud: todas las puertas (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) figuran como "not yet re-measured" en Strix Halo; no hay validacion registrada de que la salida coincida con llama.cpp.
- Rendimiento sin medir: no hay cifras de latencia ni throughput para este paquete en la GPU objetivo.
- Funcionalidades ausentes en Loom: no soporta tool calling, modo thinking, esfuerzo de razonamiento ni decodificacion especulativa, aunque el modelo original si tiene razonamiento.
- Muestreo y audio sin determinar: la tarjeta marca como "?" el comportamiento de muestreo y de entrada/salida de audio.
- Contexto dependiente de memoria: los 1.048.576 tokens solo son alcanzables en Strix Halo con el preset y `--pool_backing=fixed`; en otros dispositivos el limite efectivo dependera de la memoria disponible.
- Salida acotada: el preset fija `max_tokens` en 4.096, insuficiente para generaciones largas sin reconfigurar.
- Concurrencia limitada a 4 peticiones simultaneas.
- Modelo "Uncensored": el ajuste reduce las restricciones de contenido, lo que incrementa el riesgo de respuestas inapropiadas o daninas en produccion; requiere filtros y politicas de uso adicionales.
- Riesgo de alucinacion no cuantificado: no hay evaluaciones publicadas de fidelidad ni de sesgos.
- Idiomas no declarados: no se especifica cobertura multilingue, por lo que no debe asumirse buen rendimiento fuera del idioma de entrenamiento.
- Licencia MIT: permite uso comercial, pero conviene verificar las condiciones del checkpoint de origen y de los componentes del proyector multimodal.
- Dependencia de versiones: el paquete esta atado a `hrx-loom` 0.3.0 y al esquema `loom-card/3`; cambios de version pueden romper la compatibilidad.
- Tamano del repositorio reportado como 0,0 GB: la ficha de Hugging Face no refleja el peso real de los ficheros, lo que impide estimar el espacio en disco desde los metadatos.

## Enlaces

- Hugging Face: https://huggingface.co/Harambus/NemoChonk-Nano-95B-A7B-Uncensored-MXFP4_MOE-loom
- Checkpoint GGUF de origen: https://huggingface.co/Harambus/NemoChonk-Nano-95B-A7B-Uncensored-GGUF-cardfmt
- Repositorio del runtime Loom (ROCm/hrx-system): https://github.com/ROCm/hrx-system
- Flujo de generacion loom-skills: https://github.com/loom-fun/loom-skills
- Sitio del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade (guia de instalacion): https://lemonade-server.ai/docs/guide/install/
