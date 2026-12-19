# AdamAlgaert/Muse-Glimmer-1.5-30B-GGUF-loom

## Resumen

Muse-Glimmer-1.5-30B-GGUF-loom es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) generado por AdamAlgaert a partir del checkpoint GGUF sin modificar `meta-models/Muse-Glimmer-1.5-30B-GGUF`, en su variante `Muse-Glimmer-1.5-30B-INT4-Q4_K.gguf`. No es un modelo nuevo ni un ajuste fino: es un artefacto de inferencia optimizado para GPUs AMD, producido con el flujo de trabajo `loom-skills` sobre una AMD Radeon AI PRO R9700.

El modelo subyacente es multimodal de tipo image-text-to-text, con 30.000 millones de parametros nominales y una longitud de contexto nativa de 1.048.576 tokens. El paquete expone una API compatible con OpenAI (`/v1/chat/completions`), soporte de tool calling, modo de razonamiento siempre activo con niveles de esfuerzo configurables, decodificacion especulativa DFlash (profundidad 3) y entrada de imagenes mediante el proyector `mmproj-Muse-Glimmer-1.5-30B-INT4.gguf`.

Su relevancia es fundamentalmente practica: demuestra un stack de inferencia alternativo a llama.cpp para hardware AMD (gfx1201), con verificacion de correctitud frente a llama.cpp (comparacion greedy token a token, tests de kernels y de probabilidades) y una licencia MIT permisiva. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y un tamano de 0,0 GB, lo que sugiere un paquete recien publicado o sin pesos alojados en el propio repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el modelo base es multimodal image-text-to-text; no se detalla si es transformer denso o MoE) |
| Parametros totales | 30B (segun el nombre del modelo) |
| Parametros activos | no disponible |
| Longitud de contexto | 1.048.576 tokens nativos; 32.768 tokens por peticion en el preset del paquete para Radeon AI PRO R9700 |
| Tipos de cuantizacion | INT4 Q4_K (GGUF); proyector multimodal en INT4 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (base) y paquete Loom (`.loom` + `model.json`) |
| Modelo base | meta-models/Muse-Glimmer-1.5-30B-GGUF |
| Salida maxima | 4.096 tokens (preset `max_tokens`) |
| Concurrencia | 4 peticiones simultaneas |
| Muestreo | solo decodificacion greedy |

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura interna del modelo base ni su proceso de entrenamiento: no se indican numero de tokens de entrenamiento, composicion del dataset, ni si hubo RLHF, DPO u otras etapas de alineamiento. Lo unico documentado es que el modelo es multimodal de tipo image-text-to-text, con un proyector de vision separado (`mmproj-Muse-Glimmer-1.5-30B-INT4.gguf`) que se carga junto al GGUF principal, y que el checkpoint empleado es una cuantizacion INT4 Q4_K.

La innovacion tecnica destacable esta en la capa de inferencia, no en el modelo. El paquete Loom compila kernels especificos para la GPU objetivo (gfx1201) y se compara contra llama.cpp ROCm usando el mismo GGUF, el mismo runner y los mismos prompts. Incluye decodificacion especulativa DFlash con profundidad 3, activada por defecto, usando como drafter el propio `meta-models/Muse-Glimmer-1.5-30B-GGUF`. El modo de razonamiento esta siempre activo y se controla con el parametro `reasoning_effort` (valores `low`, `medium`, `high`, `xhigh`; por defecto `xhigh`). La verificacion de correctitud reporta 72/72 tests de kernels superados, coincidencia con la referencia de llama.cpp en tokens greedy y top-5 log-probs, y comparacion token a token con divergencias solo en casos de casi-empate.

## Capacidades

- Generacion de texto y razonamiento con modo de pensamiento siempre activo y cuatro niveles de esfuerzo (`low`, `medium`, `high`, `xhigh`).
- Entrada de imagenes en formato OpenAI `image_url`, mediante el proyector multimodal INT4.
- Tool calling y function calling con esquema OpenAI (`tools` y `tool_calls`).
- API compatible con OpenAI en `/v1/chat/completions`.
- Decodificacion especulativa DFlash (profundidad 3) activada por defecto para acelerar la generacion.
- Concurrencia de hasta 4 peticiones simultaneas.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Audio: no aplicable segun la model card.
- Muestreo: no soportado; unicamente decodificacion greedy.

## Casos de uso

- Asistente conversacional multimodal en local: el paquete sirve una API compatible con OpenAI que acepta texto e imagenes, por lo que puede sustituir a un endpoint remoto en aplicaciones de chat que necesiten analizar capturas, diagramas o documentos escaneados sin salir del hardware propio.
- Procesamiento de documentos largos con ventana extendida: aunque el preset limita a 32.768 tokens por peticion en la R9700, el modelo tiene contexto nativo de 1.048.576 tokens, lo que permite resumir o extraer informacion de contratos, informes o expedientes en una sola pasada si se amplia el pool de memoria.
- Agentes con tool calling: el soporte de `tools` y `tool_calls` en formato OpenAI permite integrarlo en frameworks de agentes que encadenen busquedas, consultas a bases de datos o ejecucion de funciones, con el nivel de `reasoning_effort` ajustado segun la complejidad de la tarea.
- Evaluacion y benchmarking de stacks de inferencia en AMD: el paquete incluye una metodologia reproducible frente a llama.cpp ROCm (mismos prompts, mismo GGUF, mismo runner), util para equipos que comparan motores de inferencia sobre Radeon AI PRO R9700.
- Despliegue en estaciones de trabajo con GPU AMD: al estar compilado para gfx1201 y usar Lemonade o `loom-serve`, encaja en entornos donde no hay GPUs NVIDIA y se quiere evitar la dependencia de CUDA.
- Prototipado de pipelines de vision-lenguaje: la combinacion de entrada de imagen, razonamiento con esfuerzo configurable y salida estructurada via tool calling sirve para clasificacion de imagenes con justificacion textual o extraccion de campos de documentos.
- Servicio de baja concurrencia con latencia controlada: con 4 peticiones concurrentes y decodificacion especulativa activa, es adecuado para equipos pequenos o uso interno mas que para servicio publico de alto trafico.

## Benchmarks y rendimiento

La model card incluye una tabla comparativa frente a llama.cpp, pero todas las celdas de metricas estan sin medir (`—`) y el numero de rondas figura como "not recorded". No hay valores numericos publicados.

| Metrica | Loom | Margen vs mejor llama.cpp | % del roofline |
|---|---|---|---|
| decode tok/s, prompt corto | no medido | no disponible | no disponible |
| decode tok/s, contexto 2k | no medido | no disponible | no disponible |
| decode tok/s, contexto 32k | no medido | no disponible | no disponible |
| prefill tok/s, documento 1k | no medido | no disponible | no disponible |
| prefill tok/s, documento 2k | no medido | no disponible | no disponible |
| prefill tok/s, documento 8k | no medido | no disponible | no disponible |
| prefill tok/s, documento 16k | no medido | no disponible | no disponible |
| prefill tok/s, documento 32k | no medido | no disponible | no disponible |
| 4 streams, decode agregado tok/s | no medido | no disponible | no disponible |
| decodificacion especulativa, tokens aceptados | no medido | no aplica | no aplica |

Datos de correctitud publicados: `kernel_tests` 72/72 superados; `golden` superado frente a la referencia de llama.cpp; `compare` superado con divergencias solo en casi-empates; `kl` descrito pero con resultado truncado en la informacion disponible. El techo roofline de referencia es 613 GB/s y 191 TFLOP/s para la Radeon AI PRO R9700 (gfx1201, 32 GB).

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. Con 30B parametros en Q4_K, el peso del modelo ronda los 15-17 GB, a lo que se suma el proyector multimodal INT4 y el pool de memoria del preset; la model card solo confirma que cabe en una Radeon AI PRO R9700 de 32 GB.
- GPU recomendadas: AMD Radeon AI PRO R9700 (gfx1201, 32 GB), unico hardware con mediciones y preset documentados.
- Compatibilidad con GPU de consumo: no disponible; el paquete esta orientado a AMD y no se mencionan GPUs NVIDIA ni consumer.
- Opciones de despliegue: `loom-serve` (via `pipx install "hrx-loom[hf]==0.3.0"`), Lemonade (`lemonade pull AdamAlgaert/Muse-Glimmer-1.5-30B-GGUF-loom`) y `loom-fetch` para descargar el paquete desde Hugging Face.
- Ajustes de despliegue relevantes: `completion_spin_ns=4294967295` para espera activa de finalizaciones GPU y `--pool_backing=fixed` para reservar el pool de memoria por adelantado.
- Latencia y throughput: no disponibles; la tabla de rendimiento esta sin medir.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-GGUF-loom (este) | 30B | 1.048.576 nativo / 32.768 por peticion en preset | sin datos publicados | MIT | paquete Loom en HF, 0 descargas |
| meta-models/Muse-Glimmer-1.5-30B-GGUF (base) | 30B | 1.048.576 | no disponible | no disponible | checkpoint GGUF en HF |
| llama.cpp ROCm con el mismo GGUF | 30B | no disponible | no disponible (referencia de comparacion) | MIT (llama.cpp) | disponible |

La comparativa se limita al modelo base y al motor de referencia, porque la informacion proporcionada no incluye otros modelos de la misma categoria con datos verificables.

## Limitaciones y advertencias

- No hay resultados de rendimiento medidos: la tabla comparativa frente a llama.cpp esta completamente vacia, por lo que no se puede afirmar ninguna ventaja de velocidad.
- Solo decodificacion greedy: no se soporta muestreo (temperatura, top-p, top-k), lo que limita la diversidad de respuestas y ciertos casos de uso creativos.
- Contexto efectivo reducido: aunque el modelo nativo admite 1.048.576 tokens, el preset del paquete sirve como maximo 32.768 tokens por peticion en la R9700.
- Salida maxima de 4.096 tokens por peticion, lo que puede truncar respuestas largas o razonamientos extensos con `reasoning_effort` alto.
- Concurrencia limitada a 4 peticiones simultaneas.
- Hardware restringido: el paquete esta generado y verificado para AMD Radeon AI PRO R9700 (gfx1201); no hay datos de funcionamiento en otras GPUs.
- Idiomas soportados no documentados, por lo que no se puede garantizar calidad multilingue.
- Arquitectura y datos de entrenamiento no documentados: no se conocen sesgos, composicion del dataset ni etapas de alineamiento.
- Riesgo de alucinacion no evaluado en la informacion disponible.
- El repositorio figura con 0 descargas, 0 likes y 0,0 GB de tamano, lo que indica que los pesos pueden no estar alojados en el propio repositorio y que el paquete no tiene validacion de la comunidad.
- El modo de razonamiento esta siempre activo, lo que incrementa el consumo de tokens y la latencia frente a modelos sin modo pensamiento.
- Licencia MIT del paquete; la licencia del modelo base no se detalla en la informacion proporcionada, por lo que conviene verificarla antes de uso comercial.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/AdamAlgaert/Muse-Glimmer-1.5-30B-GGUF-loom
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-GGUF
- Loom (ROCm/hrx-system): https://github.com/ROCm/hrx-system
- Flujo loom-skills: https://github.com/loom-fun/loom-skills
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Documentacion de Lemonade: https://lemonade-server.ai/docs/guide/install/
- `info.json` con throughput y techos roofline: referenciado en la model card como `info.json` dentro del repositorio
