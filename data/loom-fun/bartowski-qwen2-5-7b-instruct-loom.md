# loom-fun/bartowski-Qwen2.5-7B-Instruct-loom

## Resumen

Loom-fun/bartowski-Qwen2.5-7B-Instruct-loom es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) para el checkpoint GGUF sin modificar `Qwen2.5-7B-Instruct-Q4_K_M.gguf` de bartowski, derivado a su vez del modelo Qwen2.5-7B-Instruct de Alibaba. No se trata de un modelo nuevo ni de un fine-tune: es un artefacto de empaquetado que permite servir el mismo GGUF con el runtime `loom-serve` (paquete `hrx-loom`) sobre GPUs AMD, concretamente el Ryzen AI Max+ 395 "Strix Halo" (gfx1151) y la Radeon AI PRO R9700 (gfx1201, 32 GB).

El problema que resuelve es la portabilidad y el rendimiento del despliegue en hardware AMD de consumo y estación de trabajo: el paquete incluye presets de memoria, comandos de lanzamiento y mediciones frente a llama.cpp ROCm y Vulkan. La model card reporta ventajas de entre el 2 y el 4 % en decodificación y de hasta el 55 % en prefill frente al mejor backend de llama.cpp en Strix Halo, con una eficiencia del 92-97 % del roofline en decodificación.

El modelo subyacente es un transformer denso de 7.000 millones de parámetros con ventana de contexto de 32.768 tokens (según la longitud usada en las pruebas del paquete), licencia MIT y cuantización Q4_K_M. El paquete tiene 55 descargas y ningún like en el momento de la consulta, lo que indica un ecosistema incipiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen2.5-7B-Instruct) |
| Parametros totales | 7 000 millones (modelo base Qwen2.5-7B) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 32 768 tokens (usada en las pruebas del paquete; la nativa de Qwen2.5-7B-Instruct es mayor, no confirmada aquí) |
| Tipos de cuantizacion | Q4_K_M (GGUF); el paquete solo distribuye esta variante |
| Idiomas soportados | no disponible en la informacion proporcionada |
| Licencia | MIT |
| Formato de pesos | GGUF (Qwen2.5-7B-Instruct-Q4_K_M.gguf) empaquetado como programas `.loom` + `model.json` |
| Modelo base | bartowski/Qwen2.5-7B-Instruct-GGUF |
| Runtime | loom-serve (hrx-loom 0.3.0), compatible con Lemonade |
| Hardware objetivo | AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151) y Radeon AI PRO R9700 (gfx1201) |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen2.5-7B-Instruct, un transformer denso de 7.000 millones de parámetros desarrollado por Alibaba Qwen. La información proporcionada no detalla la composición del dataset de entrenamiento, el número de tokens ni si hubo fases de RLHF o DPO; esos datos corresponden a la model card original de Qwen2.5-7B-Instruct, no incluida en esta consulta.

La innovación relevante de este paquete no está en el modelo sino en el runtime: `loom-serve` sirve el GGUF con un pool de memoria de respaldo fijo (`--pool_backing=fixed`) y espera activa de finalizaciones de GPU (`completion_spin_ns=4294967295`), ajustes que según la model card son los usados en las mediciones de rendimiento. El paquete se genera con el flujo `loom-skills` y se distribuye vía Hugging Face y Lemonade. No se menciona decodificación especulativa: la propia tarjeta indica que no hay cabeza MTP en el GGUF ni drafter publicado para este modelo exacto, por lo que la fila de decodificación especulativa figura como no aplicable.

## Capacidades

- Generación de texto conversacional multi-turno en formato chat (endpoint `/v1/chat/completions` compatible con OpenAI).
- Razonamiento, matemáticas y generación de código heredados de Qwen2.5-7B-Instruct (no verificados en esta ficha por falta de benchmarks en la información proporcionada).
- Soporte de tool calling y function calling: no confirmado explícitamente en la información disponible, aunque es una capacidad documentada del modelo base Qwen2.5-7B-Instruct.
- Capacidades multilingües: no disponible en la información proporcionada.
- No incluye visión, audio ni modo de razonamiento extendido (thinking mode) según los datos disponibles.
- Servicio concurrente: la tarjeta reporta pruebas con 4 streams en paralelo (175,9 tok/s agregados en Strix Halo).

## Casos de uso

- Asistente conversacional local en estación de trabajo AMD: desplegar el paquete con `loom-serve` en una Radeon AI PRO R9700 de 32 GB permite servir un chat compatible con la API de OpenAI sin salir del ecosistema ROCm, útil para equipos que ya trabajan sobre hardware AMD.
- Prototipado de agentes con contexto largo: la ventana de 32k tokens y el rendimiento de prefill reportado (1.237 tok/s con 32k de documento en Strix Halo) hacen viable inyectar documentación extensa o historiales de conversación largos en cada llamada.
- Generación de código en pipelines internos: el modelo base Qwen2.5-7B-Instruct está orientado a código; el paquete permite montarlo detrás de un endpoint compatible con OpenAI para autocompletado o revisión en CI, siempre que se valide la calidad con benchmarks propios.
- Servicio multi-usuario ligero: con 4 streams agregando 175,9 tok/s en Strix Halo, un equipo pequeño puede compartir una única instancia para tareas de resumen o clasificación sin infraestructura dedicada.
- Evaluación comparativa de runtimes AMD: el paquete incluye mediciones reproducibles frente a llama.cpp ROCm y Vulkan, por lo que sirve como banco de pruebas para decidir el motor de inferencia en hardware gfx1151 o gfx1201.
- Despliegue en entornos con requisitos de licencia permisiva: la licencia MIT del paquete y del modelo base facilita su integración en productos comerciales sin obligaciones de atribución más allá del aviso de copyright.
- Pruebas de regresión de prompts y plantillas de chat: al ser un GGUF sin modificar, cualquier evaluación hecha con llama.cpp puede replicarse en Loom para aislar diferencias de motor frente a diferencias de modelo.

## Benchmarks y rendimiento

La model card incluye mediciones de throughput del runtime, no benchmarks de calidad del modelo (MMLU, HumanEval, GSM8K). Se reproducen las de Strix Halo; la tabla de R9700 aparece truncada en la información disponible.

| Metrica (Strix Halo, gfx1151) | Loom | Margen vs mejor llama.cpp | % del roofline |
|---|---|---|---|
| Decode tok/s, prompt corto | 47,3 | +2 % | 96 % |
| Decode tok/s, contexto 2k | 44,7 | +3 % | 93 % |
| Decode tok/s, contexto 32k | 33,6 | +4 % | 97 % |
| Prefill tok/s, documento 1k | 2009,5 | +41 % | 45 % |
| Prefill tok/s, documento 2k | 2093,2 | +46 % | 48 % |
| Prefill tok/s, documento 8k | 1903,0 | +49 % | 47 % |
| Prefill tok/s, documento 16k | 1686,5 | +55 % | 46 % |
| Prefill tok/s, documento 32k | 1237,5 | +50 % | 41 % |
| 4 streams, decode agregado | 175,9 | +21 % | 92 % |
| Decodificacion especulativa | n/a | n/a | n/a |

Metodología declarada: comparación contra llama.cpp ROCm b1374 y llama.cpp Vulkan b12211 con el mismo GGUF y los mismos prompts; mediana de 3 sesiones (2 en el caso de 4 streams); roofline calculado a 216 GB/s y 59 TFLOP/s. No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: el GGUF Q4_K_M de un modelo de 7B ocupa aproximadamente 4,5-5 GB de pesos; el pool de memoria de `loom-serve` se reserva por adelantado con `--pool_backing=fixed`, por lo que conviene dimensionar holgadamente para contexto y KV cache.
- GPU soportadas explícitamente: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151, memoria unificada) y AMD Radeon AI PRO R9700 (gfx1201, 32 GB).
- GPU de consumo: no se documenta soporte para GPUs consumer NVIDIA ni para Radeon de gama de consumo; el paquete está orientado a las dos plataformas AMD citadas.
- Opciones de despliegue: `loom-serve` (hrx-loom 0.3.0, instalable con `pipx install "hrx-loom[hf]==0.3.0"`) y Lemonade (`lemonade pull loom-fun/bartowski-Qwen2.5-7B-Instruct-loom`). El GGUF subyacente es compatible con llama.cpp, pero el paquete `.loom` no.
- Latencia y throughput: ver tabla de benchmarks; en Strix Halo, 47,3 tok/s en decodificación con prompt corto y 1.237-2.093 tok/s en prefill según longitud del documento.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / runtime | Notas |
|---|---|---|---|---|---|
| loom-fun/bartowski-Qwen2.5-7B-Instruct-loom | 7B denso | 32k (en pruebas) | MIT | GGUF Q4_K_M empaquetado para loom-serve | Paquete de despliegue AMD, no modelo nuevo |
| bartowski/Qwen2.5-7B-Instruct-GGUF | 7B denso | el del modelo base | MIT (heredada) | GGUF para llama.cpp | Mismo checkpoint sin empaquetar; portable a más hardware |
| Qwen2.5-7B-Instruct (original) | 7B denso | el de la model card original | licencia Qwen (no confirmada aquí) | safetensors | Referencia de calidad; requiere convertir a GGUF para este uso |

La comparación se limita al linaje del propio modelo porque la información proporcionada no incluye datos de rendimiento de calidad frente a alternativas de otros fabricantes. No disponible para comparaciones con Llama, Mistral u otros modelos de tamaño similar.

## Limitaciones y advertencias

- No es un modelo nuevo: cualquier limitación de Qwen2.5-7B-Instruct (sesgos, alucinación, cobertura idiomática) aplica sin cambios; el paquete no documenta mitigaciones.
- La cuantización Q4_K_M introduce pérdida de precisión frente a los pesos originales en safetensors; no se han publicado evaluaciones de esa degradación en esta información.
- El soporte de hardware está restringido a Strix Halo (gfx1151) y Radeon AI PRO R9700 (gfx1201); no hay garantía de funcionamiento en otras GPUs AMD ni en NVIDIA.
- El runtime `hrx-loom` está en versión 0.3.0 y el ecosistema Loom es muy reciente (55 descargas, 0 likes), por lo que la estabilidad en producción no está contrastada.
- La tabla de rendimiento de la R9700 aparece incompleta en la información disponible; no debe citarse como validada.
- Las mediciones comparativas se hicieron en sesiones distintas para Loom y llama.cpp (diciembre y noviembre de 2026 respectivamente, según las fechas de la tarjeta), con runners distintos, lo que introduce incertidumbre pese a la metodología declarada.
- La licencia MIT del paquete no exime de verificar la licencia del modelo base original de Qwen si se redistribuye o se usa comercialmente.
- El endpoint usa el identificador `Qwen/Qwen2.5-7B-Instruct` en las peticiones aunque el paquete sea de loom-fun; conviene revisar la configuración del servidor antes de integrarlo.

## Enlaces

- Paquete en Hugging Face: https://huggingface.co/loom-fun/bartowski-Qwen2.5-7B-Instruct-loom
- Modelo base GGUF: https://huggingface.co/bartowski/Qwen2.5-7B-Instruct-GGUF
- Repositorio del runtime Loom: https://github.com/ROCm/hrx-system
- Flujo de generación loom-skills: https://github.com/loom-fun/loom-skills
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Documentación de Lemonade: https://lemonade-server.ai/docs/guide/install/
- Ejecución de benchmarks Loom (DevLab Dispatch): https://github.com/loom-fun/loom-skills/actions/runs/46562736006
- Ejecución de benchmarks llama.cpp (DevLab Dispatch): https://github.com/loom-fun/loom-skills/actions/runs/43392598780/job/131775918728
