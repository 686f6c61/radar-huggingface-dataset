# loom-fun/unsloth-gemma-4-26B-A4B-it-qat-loom

## Resumen

`loom-fun/unsloth-gemma-4-26B-A4B-it-qat-loom` es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) que empaqueta el checkpoint GGUF sin modificar `unsloth/gemma-4-26B-A4B-it-qat-GGUF`, concretamente el fichero `gemma-4-26B-A4B-it-qat-UD-Q4_K_XL.gguf`. Lo publica el usuario `loom-fun` dentro del ecosistema Loom, una infraestructura de servicio de inferencia orientada a GPUs AMD, y esta generado con el flujo de trabajo `loom-skills`.

El modelo subyacente es un Gemma 4 de 26B parametros totales con 4B parametros activos (la nomenclatura A4B indica arquitectura de mezcla de expertos), en variante instruct y con cuantizacion consciente de cuantizacion (QAT, quantization-aware training) realizada por Unsloth. El paquete Loom anade presets especificos para dos aceleradores AMD: el Ryzen AI Max+ 395 "Strix Halo" (gfx1151) y la Radeon AI PRO R9700 (gfx1201, 32 GB), e incluye configuracion de decodificacion especulativa con un modelo asistente MTP.

La relevancia de esta ficha es doble: por un lado documenta un modelo Gemma 4 MoE de 26B en cuantizacion Q4_K_XL; por otro, ilustra un caso poco habitual de empaquetado de inferencia especifico para hardware AMD ROCm, con mediciones de rendimiento frente a llama.cpp publicadas por el autor. La licencia del paquete es MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), segun la nomenclatura A4B del modelo base; detalles internos no disponibles |
| Parametros totales | 26B |
| Parametros activos | 4B (segun nomenclatura A4B) |
| Longitud de contexto | Hasta 65536 tokens en la configuracion ROCm de llama.cpp citada; el preset Loom no declara un valor propio |
| Tipos de cuantizacion | Q4_K_XL (UD-Q4_K_XL de Unsloth); el paquete se sirve como `q4_0-unquantized` |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (empaquetado como programa `.loom` con tarjeta `model.json`) |

## Arquitectura y entrenamiento

El modelo base es un Gemma 4 de 26B parametros totales y 4B activos, lo que implica una arquitectura de mezcla de expertos con activacion dispersa. La variante `it` corresponde a un ajuste instruccional y el sufijo `qat` indica que el checkpoint se entreno con cuantizacion consciente, de modo que el GGUF Q4_K_XL conserva mejor la calidad que una cuantizacion post-entrenamiento equivalente. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

El paquete Loom no modifica los pesos: aporta los programas de servicio, los presets de memoria para cada GPU y la configuracion de decodificacion especulativa. Esta ultima emplea un modelo asistente MTP (`mtp-gemma-4-26B-A4B-it.gguf`) con profundidad de borrador 1 en Loom, y el autor reporta una tasa de aceptacion del 85 % de tokens redactados. El despliegue se realiza con `hrx-loom` 0.3.0 sobre ROCm, con opciones como `completion_spin_ns=4294967295` (espera activa de finalizaciones de GPU) y `--pool_backing=fixed` (reserva fija del pool de memoria).

## Capacidades

- Generacion de texto conversacional multi-turno en formato chat, con plantilla de chat propia y control opcional del modo de razonamiento mediante `enable_thinking`.
- Razonamiento opcional: el autor documenta un modo de pensamiento desactivable por peticion, con etiquetas think en la plantilla.
- Servicio compatible con la API OpenAI de chat completions (`/v1/chat/completions`), lo que facilita integracion con clientes existentes.
- Decodificacion especulativa con modelo asistente MTP, que acelera la generacion en un solo flujo.
- Soporte de multiples flujos concurrentes: el autor mide un escenario de 4 peticiones en paralelo con decodificacion agregada.
- Capacidades de codigo, matematicas, vision o tool calling del modelo base: no disponibles en la informacion proporcionada.
- Idiomas soportados: no disponibles.

## Casos de uso

- Servicio de chat local en estacion de trabajo AMD: el paquete se instala con `pipx install "hrx-loom[hf]==0.3.0"` y se sirve con `loom-serve`, lo que permite levantar un endpoint compatible con OpenAI en una maquina con Strix Halo sin depender de la nube.
- Asistente conversacional de baja latencia: con 102,3 tok/s de decodificacion en contexto corto sobre Strix Halo, es adecuado para interacciones de chat donde la respuesta percibida importa.
- Procesamiento de documentos largos: la prefill de 2331 tok/s en documentos de 1k tokens y la decodificacion de 68,2 tok/s a 32k de contexto permiten resumir o consultar documentos extensos en una sola sesion.
- Evaluacion de hardware AMD para inferencia: sirve como banco de pruebas reproducible para comparar Loom frente a llama.cpp ROCm y Vulkan con el mismo GGUF y las mismas peticiones.
- Despliegue en Radeon AI PRO R9700 para equipos de desarrollo: el preset `chat-r9700` esta pensado para GPUs de 32 GB, lo que facilita estandarizar un nodo de inferencia dedicado.
- Servicio multi-usuario ligero: el escenario de 4 flujos con 183,8 tok/s agregados en Strix Halo cubre un pequeno equipo de desarrollo o un entorno de pruebas interno.
- Integracion en pipelines con cliente HTTP: al exponer una API compatible con OpenAI, se puede conectar a orquestadores de agentes o herramientas internas sin adaptadores propios.

## Benchmarks y rendimiento

El autor publica mediciones de rendimiento de Loom frente a llama.cpp sobre el mismo GGUF y el mismo tipo de runner. No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la informacion disponible.

Rendimiento en Strix Halo (gfx1151), Loom frente al mejor llama.cpp:

| Metrica | Loom | Margen vs llama.cpp | % de roofline |
|---|---|---|---|
| Decodificacion tok/s, prompt corto | 102,3 | +17 % | 75 % |
| Decodificacion tok/s, contexto 2k | 89,4 | +22 % | 73 % |
| Decodificacion tok/s, contexto 32k | 68,2 | +36 % | 68 % |
| Prefill tok/s, documento 1k | 2331,2 | +80 % | 34 % |
| Prefill tok/s, documento 2k | 2338,9 | +70 % | 36 % |
| Prefill tok/s, documento 8k | 2184,5 | +64 % | 36 % |
| Prefill tok/s, documento 16k | 1993,2 | +68 % | 36 % |
| Prefill tok/s, documento 32k | 1668,3 | +76 % | 35 % |
| 4 flujos, decodificacion agregada tok/s | 183,8 | +21 % | 48 % |
| Decodificacion especulativa, tokens aceptados | 85 % | n/a | n/a |

Metodologia declarada: comparacion contra llama.cpp ROCm `llamacpp-rocm/b1375` y llama.cpp Vulkan `llamacpp-vulkan/b12211`, con el mismo GGUF, el mismo tipo de runner y las mismas peticiones; valores medianos de 6 sesiones (4 en el caso de 4 flujos); Loom cronometrado por el cliente y llama.cpp por su servidor. No se realizo barrido de ajuste en ningun motor. No hay mediciones publicadas para la Radeon AI PRO R9700.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el modelo base en Q4_K_XL y la configuracion de contexto de 65536 tokens sugieren que el preset esta dimensionado para GPUs de 32 GB como la R9700 y para la memoria unificada del Strix Halo.
- GPUs soportadas por el paquete: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151) y AMD Radeon AI PRO R9700 (gfx1201, 32 GB).
- GPU de consumo: no se documenta soporte para GPUs de consumo NVIDIA o AMD en esta ficha; el paquete esta orientado a los dos aceleradores AMD citados.
- Opciones de despliegue: `loom-serve` mediante `hrx-loom[hf]==0.3.0`, o Lemonade con `lemonade pull loom-fun/unsloth-gemma-4-26B-A4B-it-qat-loom`. El GGUF subyacente es compatible con llama.cpp, pero el rendimiento medido corresponde a Loom.
- Latencia y throughput: en Strix Halo, 102,3 tok/s de decodificacion en contexto corto y 2331 tok/s de prefill en documentos de 1k; en 4 flujos concurrentes, 183,8 tok/s agregados. Para R9700 no hay datos publicados.
- Ajustes relevantes: `completion_spin_ns=4294967295` activa la espera activa de finalizaciones de GPU y `--pool_backing=fixed` reserva el pool de memoria por adelantado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| unsloth-gemma-4-26B-A4B-it-qat-loom (este paquete) | 26B totales, 4B activos | Hasta 65536 en configuracion ROCm citada | MIT | Hugging Face, via Loom o Lemonade |
| unsloth/gemma-4-26B-A4B-it-qat-GGUF (modelo base) | 26B totales, 4B activos | No disponible | No disponible en la informacion | Hugging Face, GGUF generico |
| Gemma 4 26B-A4B-it (sin QAT) | 26B totales, 4B activos | No disponible | No disponible en la informacion | No disponible en la informacion |
| llama.cpp como motor de servicio | n/a (motor) | Configurable | No disponible | Codigo abierto |

La comparativa se limita al ecosistema del propio modelo: no se dispone de datos de benchmarks de calidad ni de especificaciones de alternativas de otros fabricantes en la informacion proporcionada.

## Limitaciones y advertencias

- La ficha describe un paquete de despliegue, no un modelo nuevo: cualquier limitacion del checkpoint `unsloth/gemma-4-26B-A4B-it-qat-GGUF` se hereda sin cambios.
- No hay informacion sobre sesgos, idiomas soportados ni calidad multilingue del modelo base.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; como en cualquier modelo generativo, debe validarse la salida en produccion.
- El paquete esta especificamente orientado a dos GPUs AMD (Strix Halo y R9700); no se garantiza su funcionamiento en otras plataformas sin adaptar los presets.
- La decodificacion especulativa depende de un modelo asistente MTP adicional y de ajustes concretos de profundidad de borrador; modificar estos parametros altera el rendimiento reportado.
- Las mediciones comparativas no se reejecutaron para este paquete en llama.cpp y usan trabajos de distinta fecha con el mismo tipo de runner; el propio autor advierte de que no hubo barrido de ajuste en ningun motor.
- La licencia MIT del paquete no sustituye a la licencia del modelo base, que no se detalla en la informacion proporcionada; conviene verificarla antes de un uso comercial.
- El repositorio tiene 0,0 GB declarados y 131 descargas en el momento de la consulta, lo que sugiere un paquete de metadatos y programas mas que de pesos alojados.

## Enlaces

- Paquete en Hugging Face: https://huggingface.co/loom-fun/unsloth-gemma-4-26B-A4B-it-qat-loom
- Modelo base GGUF: https://huggingface.co/unsloth/gemma-4-26B-A4B-it-qat-GGUF
- Repositorio de Loom: https://github.com/ROCm/hrx-system
- Flujo de trabajo loom-skills: https://github.com/loom-fun/loom-skills
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Documentacion de Lemonade: https://lemonade-server.ai/docs/guide/install/
- Ejecucion de referencia en DevLab Dispatch (Loom): https://github.com/loom-fun/loom-skills/actions/runs/46582314523
- Ejecucion de referencia en DevLab Dispatch (llama.cpp, 2026-11-18): https://github.com/loom-fun/loom-skills/actions/runs/44214639897/job/134501352137
- Ejecucion de referencia en DevLab Dispatch (llama.cpp, segunda medicion): https://github.com/loom-fun/loom-skills/actions/runs/44339373078/job/134924882483
