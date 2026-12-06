# loom-fun/unsloth-Qwen3-VL-4B-Instruct-loom

## Resumen

`loom-fun/unsloth-Qwen3-VL-4B-Instruct-loom` es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) que empaqueta el checkpoint GGUF sin modificar `Qwen3-VL-4B-Instruct-Q4_K_M.gguf` de Unsloth, derivado del modelo Qwen3-VL-4B-Instruct de Alibaba. El autor del paquete es la organizacion `loom-fun`, y su proposito no es reentrenar ni modificar el modelo, sino ofrecer una via de ejecucion optimizada sobre GPUs AMD concretas: el APU AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151) y la GPU AMD Radeon AI PRO R9700 (gfx1201, 32 GB).

El modelo subyacente es un transformer multimodal de 4 mil millones de parametros con capacidad de vision y texto (pipeline `image-text-to-text`), cuantizado en Q4_K_M. El paquete se genera con el flujo de trabajo `loom-skills` y se sirve mediante `loom-serve` o el gestor Lemonade, exponiendo una API compatible con OpenAI en `/v1/chat/completions`.

Su relevancia actual es doble: por un lado, demuestra el rendimiento de un runtime alternativo (Loom) frente a llama.cpp en hardware AMD, con mejoras medidas de hasta un 51 % en prefill y un 26 % en decodificacion agregada con 4 streams; por otro, facilita el despliegue de un modelo vision-lenguaje pequeno en equipos de consumo y estaciones de trabajo AMD sin necesidad de GPUs NVIDIA. La licencia del paquete es MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (vision-lenguaje), modelo base Qwen3-VL-4B-Instruct |
| Parametros totales | 4 mil millones (aproximado, segun denominacion del modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 65 536 tokens configurados en la comparativa ROCm (contexto nativo del modelo base: no disponible en la informacion) |
| Tipos de cuantizacion | Q4_K_M (GGUF) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (Qwen3-VL-4B-Instruct-Q4_K_M.gguf); paquete Loom con programas `.loom` y `model.json` |

## Arquitectura y entrenamiento

El paquete no introduce cambios en los pesos: sirve el GGUF Q4_K_M de `unsloth/Qwen3-VL-4B-Instruct-GGUF` tal cual. El modelo subyacente es un transformer multimodal de Qwen que procesa entradas de imagen y texto y genera texto, con 4 mil millones de parametros y una ventana de contexto que en la configuracion de referencia de llama.cpp se fija en 65 536 tokens. La informacion disponible no detalla la composicion del dataset de entrenamiento, el numero de tokens vistos, ni si hubo fases de RLHF o DPO; esos datos corresponden a la model card original de Qwen3-VL-4B-Instruct y no se reproducen aqui.

La innovacion tecnica del paquete reside en el runtime Loom: soporta espera activa de finalizacion en GPU (`completion_spin_ns=4294967295`), reserva de memoria fija por adelantado (`--pool_backing=fixed`) y presets especificos por dispositivo (`chat` para Strix Halo, `chat-r9700` para R9700). La comparativa publicada indica que no hay cabeza MTP en el GGUF ni drafter publicado para este modelo exacto, por lo que la decodificacion especulativa no esta disponible en ninguna de las dos implementaciones medidas.

## Capacidades

- Generacion de texto y conversacion multi-turno con contexto largo (hasta 65 536 tokens en la configuracion medida).
- Comprension de imagenes y respuesta en texto (pipeline `image-text-to-text`): descripcion de imagenes, preguntas sobre contenido visual y tareas de documento con imagenes.
- Razonamiento y respuesta a instrucciones, heredado de la variante Instruct del modelo base.
- Capacidades de codigo y matematicas: no verificadas en la informacion disponible para esta cuantizacion concreta.
- Tool calling y function calling: no documentado en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no documentado en la informacion proporcionada.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Modo thinking, audio u otras capacidades especiales: no documentadas en la informacion proporcionada.

## Casos de uso

- Asistente visual local en estacion de trabajo AMD: desplegar el paquete con `loom-serve` en una Radeon AI PRO R9700 para responder preguntas sobre capturas de pantalla o imagenes tecnicas sin enviar datos a la nube, aprovechando la licencia MIT y el caracter local del runtime.
- Procesamiento de documentos escaneados: introducir imagenes de paginas y obtener texto estructurado o respuestas sobre su contenido, apoyandose en el prefill medido de 1811 tok/s a 16k tokens en Strix Halo, que permite digerir documentos largos con latencia razonable.
- Prototipado de aplicaciones vision-lenguaje en equipos de consumo: usar el APU Ryzen AI Max+ 395 como banco de pruebas para pipelines `image-text-to-text` antes de escalar a hardware mayor, con decodificacion de 76,8 tok/s en prompts cortos.
- Servicio interno de chat multimodal con API OpenAI-compatible: exponer `/v1/chat/completions` en localhost o red interna y conectar clientes existentes sin adaptadores, gracias a la compatibilidad de la API de `loom-serve`.
- Evaluacion comparativa de runtimes en AMD: emplear el paquete como referencia reproducible para medir Loom frente a llama.cpp ROCm y Vulkan con el mismo GGUF y los mismos prompts, tal como documenta el autor.
- Atencion al cliente con contexto largo: gestionar conversaciones de hasta 32k tokens con decodificacion sostenida de 28,8 tok/s en Strix Halo, suficiente para dialogos extensos con historial acumulado.
- Despliegue en entornos con requisitos de licencia permisiva: integrar el modelo en productos comerciales internos al estar bajo MIT, sin las restricciones de licencias con clausulas de uso aceptable mas estrictas.

## Benchmarks y rendimiento

Rendimiento medido en AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), comparando Loom con la mejor implementacion de llama.cpp (ROCm b1374 o Vulkan b12211):

| Metrica | Loom | Margen vs mejor llama.cpp | % del roofline |
|---|---|---|---|
| Decode tok/s, prompt corto | 76,8 | +7 % | 89 % |
| Decode tok/s, contexto 2k | 65,8 | +2 % | 85 % |
| Decode tok/s, contexto 32k | 28,8 | +1 % | 96 % |
| Prefill tok/s, documento 1k | 3050,0 | +47 % | 39 % |
| Prefill tok/s, documento 2k | 3105,5 | +51 % | 41 % |
| Prefill tok/s, documento 8k | 2473,3 | +51 % | 40 % |
| Prefill tok/s, documento 16k | 1811,1 | +45 % | 37 % |
| Prefill tok/s, documento 32k | 1269,1 | +51 % | 36 % |
| 4 streams, decode agregado tok/s | 269,9 | +26 % | 89 % |
| Decodificacion especulativa, tokens aceptados | n/a | n/a | n/a |

El roofline de referencia para este GGUF en Strix Halo se calcula con 216 GB/s de ancho de banda y 59 TFLOP/s. Los valores son la mediana de 3 sesiones (2 para los 4 streams). Para la Radeon AI PRO R9700 (gfx1201, 32 GB) la model card incluye una tabla adicional, pero el contenido disponible se corta en la cabecera y no permite reproducir cifras. No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el GGUF Q4_K_M de un modelo de 4B ocupa aproximadamente 2,5-3 GB de pesos; la reserva total depende del contexto configurado y del pool fijo de Loom. Cifra exacta de VRAM: no disponible en la informacion proporcionada.
- GPU soportadas explicitamente: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151) y AMD Radeon AI PRO R9700 (gfx1201, 32 GB). No se documenta soporte para GPUs NVIDIA en este paquete.
- Cabe en GPU de consumo: si, en el APU Strix Halo con memoria unificada; en GPUs discretas AMD con al menos 8 GB de VRAM es plausible, aunque no esta verificado en la informacion.
- Opciones de despliegue: `loom-serve` (con `pipx install "hrx-loom[hf]==0.3.0"`) y Lemonade (`lemonade pull loom-fun/unsloth-Qwen3-VL-4B-Instruct-loom`). El paquete esta pensado para Loom, no para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 76,8 tok/s de decodificacion en prompt corto y 3050 tok/s de prefill a 1k tokens en Strix Halo; 269,9 tok/s agregados con 4 streams. Los valores usan espera activa (`completion_spin_ns=4294967295`) y pool de memoria fijo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / despliegue | Notas |
|---|---|---|---|---|---|
| Qwen3-VL-4B-Instruct-loom (este paquete) | 4B | 65 536 (config. medida) | MIT | GGUF Q4_K_M + Loom | Optimizado para AMD Strix Halo y R9700 |
| Qwen3-VL-4B-Instruct (Unsloth GGUF) | 4B | no disponible | MIT (segun paquete) | GGUF | Checkpoint original sin empaquetar; ejecutable en llama.cpp |
| Qwen3-VL-4B-Instruct (modelo base Qwen) | 4B | no disponible | no disponible | safetensors | Pesos originales; requiere runtime compatible con transformers |
| llama.cpp (ROCm/Vulkan) con el mismo GGUF | 4B | 65 536 / 36 864 segun backend | MIT | GGUF | Referencia de rendimiento: Loom supera en prefill (+45 a +51 %) y decode (+1 a +7 %) |

La comparacion con alternativas de otros fabricantes del mismo tamano (por ejemplo, modelos vision-lenguaje de 4B de otras familias) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- El paquete solo esta validado para dos dispositivos AMD concretos (Strix Halo gfx1151 y Radeon AI PRO R9700 gfx1201); en otro hardware el soporte no esta garantizado.
- La cuantizacion Q4_K_M introduce perdida de precision respecto a los pesos originales en safetensors; el impacto en tareas de vision y razonamiento no se ha medido en la informacion disponible.
- No hay drafter ni cabeza MTP en el GGUF, por lo que no se puede usar decodificacion especulativa con este modelo.
- Riesgo de alucinacion inherente a los modelos de lenguaje de 4B, especialmente en tareas de razonamiento complejo y en la interpretacion de imagenes con texto denso; no se documentan evaluaciones especificas.
- Sesgos conocidos del modelo base: no documentados en la informacion proporcionada; se recomienda consultar la model card original de Qwen3-VL-4B-Instruct.
- Idiomas soportados no declarados en el paquete; el comportamiento multilingue depende del modelo base y no esta verificado.
- La licencia MIT del paquete cubre los artefactos de despliegue; conviene verificar la licencia de los pesos originales de Qwen3-VL-4B-Instruct antes de un uso comercial, ya que la informacion disponible no la detalla.
- Las mediciones de rendimiento se tomaron en runners de DevLab con sesiones distintas para Loom y llama.cpp; el margen de ruido aceptado es de +-3 %, por lo que diferencias menores deben interpretarse con cautela.
- La espera activa (`completion_spin_ns`) consume CPU mientras hay trabajo en GPU; en entornos con CPU limitada puede ser preferible desactivarla.

## Enlaces

- Hugging Face del paquete: https://huggingface.co/loom-fun/unsloth-Qwen3-VL-4B-Instruct-loom
- Modelo base GGUF en Hugging Face: https://huggingface.co/unsloth/Qwen3-VL-4B-Instruct-GGUF
- Repositorio del runtime Loom (hrx-system): https://github.com/ROCm/hrx-system
- Flujo de trabajo loom-skills: https://github.com/loom-fun/loom-skills
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Documentacion de Lemonade: https://lemonade-server.ai/docs/guide/install/
- Ejecucion de referencia DevLab (Loom, 2026-12-01): https://github.com/loom-fun/loom-skills/actions/runs/46556942195
- Ejecucion de referencia DevLab (llama.cpp, 2026-11-13): https://github.com/loom-fun/loom-skills/actions/runs/43376548212/job/131724300344
