# loom-draft/bartowski-Ornith-1.5-35B-A3B-loom

## Resumen

Ornith-1.5-35B-A3B es un modelo de lenguaje de tipo mezcla de expertos (MoE) con capacidades de vision, publicado originalmente por un autor no identificado en la informacion disponible y redistribuido en formato GGUF por bartowski. Esta ficha concreta, `loom-draft/bartowski-Ornith-1.5-35B-A3B-loom`, no contiene pesos en el repositorio (tamano 0.0 GB): es un paquete de despliegue para el runtime AMD Loom, compuesto por programas `.loom` y un fichero `model.json` que referencian la cuantizacion Q4_K_M del checkpoint original. El modelo declara 35B parametros totales y 3B activos por token, lo que lo situa en la categoria de MoE disperso con coste de inferencia proximo a un modelo denso de 3B.

El paquete esta generado con la herramienta `loom-next` y esta dirigido especificamente a dos aceleradores AMD: el APU Ryzen AI Max+ 395 "Strix Halo" (gfx1151) y la GPU Radeon AI PRO R9700 (gfx1201, 32 GB). Incluye presets de servicio (`chat` y `chat-r9700`), decodificacion especulativa mediante un modelo drafter DFlash y una plantilla de chat con modo de razonamiento opcional desactivable por peticion.

Su relevancia es fundamentalmente de infraestructura: no aporta un modelo nuevo, sino una via de ejecucion optimizada para hardware AMD consumer y profesional, con mejoras medidas de entre el 23 % y el 117 % frente a llama.cpp ROCm en el mismo GGUF y las mismas prompts. Para desarrolladores que evaluan inferencia local en GPUs AMD, el paquete es un artefacto de referencia util; para quien busque pesos o una model card del modelo base, este repositorio no los contiene.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) transformer, segun el nombre del modelo; detalles no disponibles |
| Parametros totales | 35B |
| Parametros activos | 3B (segun denominacion A3B) |
| Longitud de contexto | Hasta 65.536 tokens en la configuracion de llama.cpp del benchmark (`-c 65536`); contexto nativo del modelo base no disponible |
| Tipos de cuantizacion | Q4_K_M (GGUF) en este paquete; otras cuantizaciones del checkpoint base no detalladas |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (Q4_K_M); el repositorio contiene programas `.loom` y `model.json`, no pesos |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base mas alla de su naturaleza MoE con 35B parametros totales y 3B activos, ni el volumen o composicion de los datos de entrenamiento, ni si hubo fases de RLHF o DPO. Lo que si esta documentado es la capa de despliegue: el paquete Loom incluye un preset de memoria (`--pool_backing=fixed`), precarga de parametros en host (`--parameter_mode=preload`) y espera activa de finalizacion en GPU (`completion_spin_ns=4294967295`), ajustes con los que se midieron las cifras de rendimiento.

La innovacion tecnica destacable es la decodificacion especulativa con un drafter DFlash especifico (`na0x2c6/Ornith-1.5-35B-A3B-DFlash-GGUF`, cuantizacion Q8_0). En las pruebas de una sola secuencia, Loom usa profundidad de borrador 1 mientras que llama.cpp emplea `--spec-draft-n-max 8`, cada motor con su propia configuracion. El modelo soporta ademas un modo de razonamiento opcional controlado mediante `chat_template_kwargs` (`enable_thinking`), desactivado por defecto en el ejemplo de la model card.

## Capacidades

- Generacion de texto conversacional multi-turno mediante una API compatible con `/v1/chat/completions`.
- Procesamiento de imagen y texto (`image-text-to-text`), es decir, entrada multimodal con vision.
- Modo de razonamiento opcional activable o desactivable por peticion mediante la plantilla de chat.
- Decodificacion especulativa integrada en el runtime Loom con drafter DFlash.
- Servicio concurrente: el benchmark reporta agregados de 4 streams en paralelo.
- Soporte de contexto largo en servicio: las pruebas cubren prompts de hasta 32k tokens y el preset de llama.cpp equivalente configura 65.536 tokens.
- Tool calling, function calling, uso como agente y capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia local en Strix Halo: desplegar el modelo en un APU Ryzen AI Max+ 395 usando `loom-fetch` y `loom-serve` con el preset `chat`, aprovechando los 72,7 tok/s de decodificacion en prompt corto medidos frente a 38,6 tok/s de llama.cpp.
- Servicio en GPU profesional AMD de 32 GB: usar el preset `chat-r9700` en una Radeon AI PRO R9700 para servir el modelo Q4_K_M con el pool de memoria fijado por adelantado, evitando crecimiento elastico en produccion.
- Procesamiento de documentos largos: con prompts de 32k tokens el paquete sostiene 51,6 tok/s de decodificacion y 2.061 tok/s de prefill, adecuado para resumir o extraer informacion de contratos, informes o expedientes extensos.
- Analisis de imagenes en local: la pipeline `image-text-to-text` permite enviar imagenes junto al texto en la misma API de chat, util para clasificacion de capturas, extraccion de datos de formularios escaneados o descripcion de contenido visual sin salir del equipo.
- Evaluacion comparativa de runtimes: el paquete sirve como referencia reproducible para medir Loom frente a llama.cpp ROCm con el mismo GGUF, las mismas prompts y el mismo runner, gracias a la metodologia documentada y al enlace a la ejecucion de DevLab.
- Asistentes con razonamiento conmutable: activar `enable_thinking` solo en peticiones que lo requieran y desactivarlo en el resto para reducir latencia en tareas simples de atencion al usuario.
- Prototipado de agentes sobre hardware AMD: la concurrencia de 4 streams con 164,7 tok/s agregados permite atender varias conversaciones o pasos de agente en paralelo en una sola maquina.

## Benchmarks y rendimiento

Rendimiento medido el 2026-11-27 en un runner AMD DevLab Dispatch Strix Halo (X2-LA03-S01-D04), con hrx-loom 0.2.0, frente a llama.cpp ROCm `llamacpp-rocm/b1374`, mismo GGUF y mismas prompts. Medianas de 3 sesiones.

| Metrica | llama.cpp | Loom | Margen |
|---|---|---|---|
| Decodificacion tok/s, prompt corto | 38,6 | 72,7 | +88 % |
| Decodificacion tok/s, contexto 2k | 36,2 | 62,3 | +72 % |
| Decodificacion tok/s, contexto 32k | 29,2 | 51,6 | +77 % |
| Prefill tok/s, documento 1k | 1127,4 | 2165,3 | +92 % |
| Prefill tok/s, documento 2k | 1205,4 | 2398,4 | +99 % |
| Prefill tok/s, documento 8k | 1218,5 | 2649,2 | +117 % |
| Prefill tok/s, documento 16k | 1132,0 | 2370,1 | +109 % |
| Prefill tok/s, documento 32k | 977,3 | 2061,3 | +111 % |
| 4 streams, decodificacion agregada tok/s | 133,7 | 164,7 | +23 % |

No se han publicado resultados de benchmarks de calidad del modelo (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. La fila de tokens borrador aceptados aparece como no aplicable en la tabla original.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; la cuantizacion Q4_K_M de un modelo de 35B parametros ronda los 20-22 GB de pesos, pero el paquete no publica cifras de memoria del preset.
- Hardware objetivo declarado: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151) y AMD Radeon AI PRO R9700 (gfx1201, 32 GB).
- GPU consumer: no se documenta soporte para GPUs NVIDIA ni para Radeon consumer distintas de las citadas; el paquete esta generado para el runtime Loom sobre ROCm.
- Despliegue: `pipx install "hrx-loom[hf]==0.2.0"`, seguido de `loom-fetch` con la etiqueta `chat` o `chat-r9700` y `loom-serve` con `--pool_backing=fixed` y `--parameter_mode=preload`.
- Throughput medido en Strix Halo: 72,7 tok/s de decodificacion en prompt corto, 51,6 tok/s a 32k de contexto, 2.649 tok/s de prefill en documento de 8k y 164,7 tok/s agregados con 4 streams.
- Latencia: no se publican cifras de tiempo hasta el primer token.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Ornith-1.5-35B-A3B (este paquete) | 35B totales, 3B activos | hasta 65.536 en servicio | MIT | GGUF Q4_K_M + paquete Loom | Optimizado para Strix Halo y R9700 |
| bartowski/Ornith-1.5-35B-A3B-GGUF | 35B totales, 3B activos | no disponible | MIT | GGUF | Checkpoint base sin optimizaciones de runtime |
| llama.cpp ROCm (motor, no modelo) | no aplica | 65.536 en la prueba | MIT | no aplica | Referencia de rendimiento: entre 23 % y 117 % por debajo de Loom en las mismas pruebas |

No se dispone de datos de otros modelos MoE de tamano comparable en la informacion proporcionada para establecer una comparativa de calidad o de capacidades.

## Limitaciones y advertencias

- El repositorio no contiene pesos (0.0 GB): es un paquete de despliegue que referencia el GGUF de bartowski, por lo que requiere descargar el checkpoint base por separado.
- No hay model card del modelo base: se desconoce la composicion del entrenamiento, los idiomas soportados y los sesgos conocidos.
- No se han publicado evaluaciones de calidad ni tasas de alucinacion; no hay evidencia en la informacion disponible para recomendar el modelo en tareas de alta precision sin validacion propia.
- El soporte esta limitado a dos aceleradores AMD concretos mediante el runtime Loom; no se documenta compatibilidad con CUDA, Metal ni con llama.cpp en este paquete.
- El rendimiento medido corresponde a runners de DevLab que varian entre sesiones y a una unica fecha; los margenes frente a llama.cpp no deben extrapolarse a otras configuraciones.
- La licencia MIT se declara en el paquete, pero la licencia del modelo base no se verifica en la informacion disponible; conviene comprobarla antes de uso comercial.
- Los resultados de la comparativa usan configuraciones de decodificacion especulativa distintas entre motores (profundidad 1 en Loom frente a 8 en llama.cpp), lo que condiciona la interpretacion de los margenes.

## Enlaces

- Repositorio del paquete: https://huggingface.co/loom-draft/bartowski-Ornith-1.5-35B-A3B-loom
- Checkpoint base GGUF: https://huggingface.co/bartowski/Ornith-1.5-35B-A3B-GGUF
- Runtime Loom (ROCm): https://github.com/ROCm/hrx-system
- Generador loom-next: https://github.com/loom-fun/loom-next
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Ejecucion de benchmark en DevLab: https://github.com/loom-fun/loom-next/actions/runs/46030815910
- Drafter DFlash: https://huggingface.co/na0x2c6/Ornith-1.5-35B-A3B-DFlash-GGUF
