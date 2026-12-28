# lwa111/Qwen4-35B-A3B-Loom

## Resumen

Qwen4-35B-A3B-Loom es un paquete de despliegue con formato Loom (programas `.loom` y una tarjeta `model.json`) publicado por el usuario lwa111 para ejecutar el checkpoint GGUF sin modificar `loom-fun/Qwen4-35B-A3B-GGUF` (`Qwen4-35B-A3B-Q4_K_M.gguf`). El modelo subyacente es Qwen4-35B-A3B, un modelo de 35.000 millones de parametros totales y 3.000 millones activos (arquitectura MoE segun la nomenclatura A3B) con capacidad de vision e imagen-a-texto. El paquete se genera con el flujo de trabajo `loom-skills` y esta orientado a GPU AMD Ryzen AI Max+ 395 ("Strix Halo", gfx1151) y AMD Radeon AI PRO R9700 (gfx1201, 32 GB).

El objetivo del repositorio no es entrenar un modelo nuevo, sino empaquetar el GGUF original para el runtime `loom-serve` con ajustes de memoria, decodificacion especulativa mediante MTP y un presupuesto de contexto adaptado a cada GPU. Es relevante porque publica mediciones comparativas frente a llama.cpp ROCm y Vulkan (hasta +97 % de velocidad de decodificacion y +233 % de prefill en Strix Halo) sobre hardware AMD de consumo y estaciones de trabajo.

La ficha describe tanto el modelo base Qwen4-35B-A3B (35B totales, 3B activos, contexto nativo de 1.048.576 tokens, vision, licencia MIT) como las particularidades del empaquetado Loom: cuantizacion Q4_K_M, decodificacion especulativa con aceptacion del 68 % en un stream y limites practicos de contexto derivados del presupuesto de memoria de cada GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (denominacion A3B: 3B parametros activos); detalles de capas no disponibles |
| Parametros totales | 35.000 millones (35B) |
| Parametros activos | 3.000 millones (3B) |
| Longitud de contexto | 1.048.576 tokens nativos; 262.144 tokens por peticion en Radeon AI PRO R9700 (32 GB) |
| Tipos de cuantizacion | Q4_K_M (GGUF); referencia a UD-Q4_K_XL en la comparativa con Gufo |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (`Qwen4-35B-A3B-Q4_K_M.gguf`) empaquetado como programas `.loom` y `model.json` |
| Pipeline | image-text-to-text |
| Modalidad | Texto e imagen (vision) |
| Decodificacion especulativa | Si, mediante MTP (multi-token prediction), profundidad de borrador 2 en Loom |
| Runtime | `loom-serve` (paquete `hrx-loom[hf]==0.3.0`); tambien via Lemonade |
| Hardware objetivo | AMD Ryzen AI Max+ 395 (gfx1151) y AMD Radeon AI PRO R9700 (gfx1201, 32 GB) |

## Arquitectura y entrenamiento

El modelo base es Qwen4-35B-A3B, un transformer de mezcla de expertos con 35.000 millones de parametros totales y 3.000 millones activos por token, lo que explica su denominacion "A3B". La model card del paquete no detalla el numero de capas, el numero de expertos, la dimension oculta ni el esquema de atencion; estos datos figuran como no disponibles. El modelo acepta entradas de imagen y texto (pipeline `image-text-to-text`) y dispone de un modo de razonamiento opcional que se controla mediante `chat_template_kwargs` con `enable_thinking` activado o desactivado en la peticion de chat completions.

El empaquetado Loom anade dos elementos tecnicos relevantes. En primer lugar, la decodificacion especulativa basada en MTP: el paquete sirve un modelo de borrador asociado (`mtp-Qwen4-35B-...`) con profundidad de borrador 2, y en la configuracion de 4 streams una compuerta de drafting decide dinamicamente si se usa (con una aceptacion medida del 65 %). En segundo lugar, la gestion de memoria: en la Radeon AI PRO R9700 se usa `--pool_backing=elastic` con un presupuesto de 33,8 GB, `--state_slab_bytes=8mib` y `--weight_slab_bytes=64mib`, lo que permite servir hasta 262.144 tokens por peticion frente al contexto nativo de 1.048.576. En Strix Halo el presupuesto es de 83 GB y se recomienda `completion_spin_ns=4294967295` (espera activa de finalizaciones de GPU). No hay informacion disponible sobre volumen de tokens de entrenamiento, composicion del dataset ni uso de RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento, con modo de pensamiento opcional controlable por peticion (`enable_thinking`).
- Comprension de imagen y texto (pipeline `image-text-to-text`, etiqueta `vision`).
- Codigo y matematicas: capacidades esperadas en la familia Qwen4, aunque no hay evaluaciones publicadas en la informacion disponible.
- Contexto largo: hasta 1.048.576 tokens nativos; en la Radeon AI PRO R9700 el paquete sirve hasta 262.144 tokens por peticion.
- Decodificacion especulativa con MTP para acelerar la generacion autoregresiva.
- Servicio HTTP compatible con la API de chat completions de OpenAI (`/v1/chat/completions` en el puerto 8080).
- Multilingue: no disponible (no se listan idiomas soportados).
- Tool calling, function calling y uso en agentes: no disponible en la informacion proporcionada.
- Audio: no disponible.

## Casos de uso

- Asistente de documentos extensos en equipos de sobremesa con GPU AMD: el contexto nativo de 1.048.576 tokens y los 262.144 tokens por peticion en la R9700 permiten cargar libros, expedientes o bases de codigo completas sin troceado agresivo, con velocidades de prefill de hasta 3.271,6 tok/s en Strix Halo para documentos de 8k tokens.
- Analisis de imagenes y documentos escaneados: al soportar entrada de imagen, el modelo puede extraer texto, describir capturas de pantalla o resumir diagramas tecnicos dentro de un flujo de chat multimodal.
- Servicio local de chat para desarrolladores con inferencia en hardware AMD: con 96,0 tok/s de decodificacion en Strix Halo (85 W) y una API compatible con OpenAI, sirve como backend de asistentes de codigo o editores sin salir del equipo.
- Procesamiento por lotes de textos largos (resumenes, extraccion estructurada, clasificacion): el prefill de 2.831,7 a 3.271,6 tok/s en Strix Halo hace viable tragar documentos de decenas de miles de tokens y obtener salidas cortas.
- Razonamiento con modo thinking desactivable: para tareas que requieren verificacion por etapas (matematicas, analisis logico) se activa `enable_thinking`; para respuestas de baja latencia en produccion se desactiva y se gana velocidad.
- Despliegue multiusuario ligero: el modo de 4 streams con decodificacion agregada de 201,2 tok/s en Strix Halo permite atender a varios usuarios concurrentes en un solo equipo sin GPU de centro de datos.
- Evaluacion y desarrollo con llama.cpp como referencia: al partir del mismo GGUF, el paquete sirve para comparar el rendimiento de Loom frente a llama.cpp ROCm y Vulkan en el mismo hardware y con las mismas peticiones.

## Benchmarks y rendimiento

Resultados publicados en la model card para Strix Halo (AMD DevLab Dispatch, limite de potencia de 85 W). Comparativa de Loom frente al mejor resultado de llama.cpp (ROCm `llamacpp-rocm/b1397` y Vulkan `llamacpp-vulkan/b12973`) y frente a Gufo (UD-Q4_K_XL):

| Metrica | Loom | Margen vs mejor llama.cpp | % del roofline | Margen vs Gufo |
|---|---|---|---|---|
| Decode tok/s, prompt corto | 96,0 | +94 % | 85 % | +15 % |
| Decode tok/s, contexto 2k | 96,3 | +97 % | 78 % | +24 % |
| Decode tok/s, contexto 32k | 87,6 | +97 % | 73 % | +8 % |
| Prefill tok/s, documento 1k | 2.882,6 | +225 % | 38 % | +11 % |
| Prefill tok/s, documento 2k | 3.037,4 | +213 % | 40 % | +8 % |
| Prefill tok/s, documento 8k | 3.271,6 | +222 % | 45 % | +27 % |
| Prefill tok/s, documento 16k | 2.980,6 | +212 % | 41 % | +6 % |
| Prefill tok/s, documento 32k | 2.831,7 | +233 % | 39 % | +1 % |
| Decode agregado 4 streams | 201,2 | +73 % | 44 % | +51 % |
| Tokens borrador aceptados (especulativa) | 68 % | n/a | n/a | n/a |

Metodologia declarada: mismo GGUF, mismo tipo de runner, mismos prompts, Loom con espera activa; medianas de 4 sesiones (6 en el caso de 4 streams). llama.cpp medido el 2026-12-04 y 2026-12-06, Loom el 2026-12-06, en jobs distintos del mismo tipo de runner. Sin barrido de ajustes en ninguno de los dos motores. En los 4 streams, la compuerta de drafting de Loom decidio aplicar borrador con una aceptacion del 65 %; el baseline usa la carga mas rapida de cada motor (llama.cpp ROCm sin borrador; llama.cpp Vulkan sin borrador; Gufo con borrador). Un margen dentro de +-3 % se considera empate.

No se han publicado resultados de benchmarks en la informacion disponible para MMLU, HumanEval, GSM8K u otras evaluaciones de calidad del modelo. Tampoco hay mediciones publicadas para la Radeon AI PRO R9700 en esta tarjeta.

## Requisitos de hardware

- VRAM/minimo de memoria: presupuesto de servicio de 83.000.000.000 bytes (83 GB) configurado para Strix Halo (memoria unificada) y de 33.800.000.000 bytes (33,8 GB) para la Radeon AI PRO R9700 de 32 GB con `--pool_backing=elastic`.
- GPU recomendadas: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151) y AMD Radeon AI PRO R9700 (gfx1201). No hay soporte documentado para GPU NVIDIA ni para consumo como RTX 4090 en la informacion disponible; con 33,8 GB de presupuesto el paquete no cabe en tarjetas de 24 GB sin reconfiguracion.
- Cabe en consumer GPU: solo en plataformas AMD con memoria unificada o gran capacidad (Strix Halo con memoria compartida); en tarjetas de 24 GB no hay configuracion publicada.
- Opciones de despliegue: `loom-serve` con `hrx-loom[hf]==0.3.0` (`pipx install`), `loom-fetch` para descargar variantes `chat` o `chat-r9700`, y Lemonade (`lemonade pull loom-fun/Qwen-Qwen4-35B-A3B-loom`). Se compara con llama.cpp ROCm y Vulkan, pero el paquete `.loom` esta pensado para `loom-serve`.
- Latencia y throughput: en Strix Halo (85 W), 96,0 tok/s de decode en prompt corto, 96,3 tok/s a 2k de contexto, 87,6 tok/s a 32k, prefill de 2.831,7 a 3.271,6 tok/s segun longitud del documento y 201,2 tok/s agregados en 4 streams. En Radeon AI PRO R9700 no hay cifras publicadas en la informacion disponible.
- Contexto practico: hasta 262.144 tokens por peticion en la R9700 con el presupuesto de 33,8 GB; el contexto nativo del modelo es de 1.048.576 tokens.
- Ajustes relevantes: `completion_spin_ns=4294967295` (espera activa, usa CPU mientras la GPU trabaja) y `--memory_bytes` como presupuesto de servicio.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento relevante | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Loom (Q4_K_M) | 35B totales / 3B activos | 1.048.576 nativo; 262.144 por peticion en R9700 | 96,0 tok/s decode y 3.271,6 tok/s prefill en Strix Halo | MIT | Paquete Loom para AMD Strix Halo y R9700 |
| Qwen4-35B-A3B-GGUF ejecutado con llama.cpp ROCm/Vulkan | 35B / 3B | no disponible | Medido como baseline: el margen de Loom es de +94 % a +97 % en decode y +212 % a +233 % en prefill | MIT | GGUF generico, ejecutable en llama.cpp |
| Gufo con UD-Q4_K_XL | Mismo modelo base (35B / 3B) | no disponible | Baseline con borrador: Loom le saca +1 % a +27 % en prefill y +8 % a +24 % en decode | no disponible | Motor Gufo sobre el mismo checkpoint |

Todos los motores comparados ejecutan el mismo checkpoint Qwen4-35B-A3B en cuantizacion similar; la comparativa mide el runtime, no la calidad del modelo. No hay modelos alternativos de otra familia con datos en la informacion disponible.

## Limitaciones y advertencias

- El repositorio es un empaquetado de runtime, no un modelo nuevo: la calidad del modelo depende integramente de `loom-fun/Qwen4-35B-A3B-GGUF`, y el paquete debe usarse con el GGUF de ese origen.
- Licencia MIT declarada en la tarjeta, pero no hay informacion sobre los terminos de la licencia del modelo base ni de los componentes de vision; conviene verificarlos antes de un uso comercial.
- No se listan idiomas soportados, por lo que no hay garantia documentada de calidad multilingue.
- No hay resultados de benchmarks de calidad (razonamiento, codigo, matematicas, vision) en la informacion disponible; solo mediciones de velocidad.
- Riesgo de alucinacion: no se publican evaluaciones de veracidad ni de tasas de error en contexto largo, donde la degradacion es habitual.
- En la Radeon AI PRO R9700 (32 GB) el contexto se recorta a 262.144 tokens por peticion frente al millon nativo, y no hay mediciones de latencia publicadas para esa GPU.
- La aceleracion con decodificacion especulativa depende de la tasa de aceptacion (68 % en un stream, 65 % en 4 streams); en cargas con baja aceptacion la ventaja frente a decodificacion sin borrador se reduce.
- Los margenes frente a llama.cpp proceden de jobs distintos del mismo tipo de runner y no de una repeticion conjunta de ambos motores, lo que introduce incertidumbre de +-3 % segun la propia metodologia.
- El ajuste `completion_spin_ns=4294967295` mantiene la CPU ocupada mientras hay trabajo en la GPU, lo que penaliza el consumo energetico en equipos compartidos.
- Requiere el ecosistema Loom (`hrx-loom[hf]==0.3.0`) y hardware AMD especifico; no hay ruta documentada para GPU NVIDIA en esta tarjeta.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validacion externa de la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/lwa111/Qwen4-35B-A3B-Loom
- Modelo base GGUF: https://huggingface.co/loom-fun/Qwen4-35B-A3B-GGUF
- Loom (ROCm): https://github.com/ROCm/hrx-system
- Flujo de trabajo loom-skills: https://github.com/loom-fun/loom-skills
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade (instalacion y despliegue): https://lemonade-server.ai/docs/guide/install/
- Run de benchmark llama.cpp (2026-12-04): https://github.com/loom-fun/loom-skills/actions/runs/47272617823
- Run de benchmark llama.cpp (2026-12-06): https://github.com/loom-fun/loom-skills/actions/runs/47603481343
- Run de benchmark Loom (2026-12-06): https://github.com/loom-fun/loom-skills/actions/runs/47667508138/job/146138815522
