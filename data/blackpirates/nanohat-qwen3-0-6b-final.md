# blackpirates/nanohat-qwen3-0.6b-final

## Resumen

NanoHat-0.6B es un modelo de lenguaje ultracompacto de 0,6 mil millones de parámetros, desarrollado por blackpirates (asimansari) como fine-tuning de Qwen/Qwen3-0.6B, especializado en tool calling y function calling para Linux. Su propósito concreto es actuar como motor de razonamiento del NanoHat Linux OS Harness en Fedora Workstation: traduce instrucciones en lenguaje natural a payloads JSON estructurados con etiquetas tool_call, o bien responde en texto plano a preguntas generales sobre Linux, aritmética y rechazos de seguridad.

El modelo no opera de forma autónoma en segundo plano, sino bajo demanda del usuario. Para ejecutar comandos reales en la máquina debe emparejarse con el CLI Python NanoHat, que inyecta el contrato de esquema de 10 herramientas y despacha las llamadas al sistema. Su relevancia radica en que demuestra que un SLM de 0,6B puede alcanzar tasas de acierto de herramienta superiores al 99% y latencias sub-600 ms en hardware de borde, lo que lo hace viable para asistentes locales de sistema operativo sin depender de la nube.

La versión publicada en Hugging Face corresponde al checkpoint v4.1.2, marcado por el autor como "Flagship SOTA Production" y distribuido en formatos safetensors y GGUF.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (fine-tuning de Qwen/Qwen3-0.6B); detalles internos no disponibles |
| Parametros totales | 0,6 B (según el nombre del modelo y el modelo base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF (cuantizaciones concretas no disponibles); safetensors en precisión completa |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors y GGUF |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-0.6B, un transformer denso de 0,6B parámetros, sobre el que se ha realizado un fine-tuning orientado a tool calling para el harness NanoHat. La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. Sí se documenta que el modelo soporta un modo de razonamiento (etiquetas think) que puede activarse o desactivarse, con un impacto medible en precisión y latencia: con think activado la precisión canónica combinada sube del 88,63% al 93,98%, pero la latencia P50 pasa de 595,7 ms a 1307,6 ms.

La innovación principal no es arquitectónica sino de contrato de herramientas: el modelo emite llamadas estructuradas con etiquetas tool_call siguiendo un esquema fijo de 10 herramientas inyectado por el harness, lo que permite ejecución en sandbox y rechazo de comandos destructivos. El autor reporta una tasa de rechazo de seguridad del 100% en la versión v4.1.2.

## Capacidades

- Generación de texto conversacional en inglés, incluyendo respuestas a preguntas generales sobre Linux y aritmética.
- Tool calling y function calling con salida JSON estructurada mediante etiquetas tool_call.
- Cadenas multi-herramienta (multi-tool chains) con hasta 30 casos evaluados en el benchmark del autor.
- Modo de razonamiento activable (etiquetas think) para mejorar la precisión a costa de mayor latencia.
- Rechazo de seguridad ante comandos destructivos (100% de tasa de rechazo reportada en v4.1.2).
- Operación on-demand: no ejecuta acciones en segundo plano sin instrucción explícita.
- Capacidades multilingües limitadas al inglés según la metadata del modelo.
- No se documentan capacidades de visión, audio ni generación de código general fuera del ámbito de comandos Linux.

## Casos de uso

- Asistente local de administración de Linux en Fedora Workstation: el modelo traduce peticiones coloquiales ("muéstrame qué ocupa más espacio en /home") a llamadas estructuradas del esquema NanoHat, que el CLI ejecuta en sandbox; su tamaño de 0,6B permite ejecutarlo en el propio equipo sin conexión.
- Automatización de tareas de sistema bajo demanda: integrado en el harness, despacha comandos de gestión de ficheros, procesos y paquetes con una tasa de coincidencia exacta de herramienta del 99,04% en consultas de herramienta única.
- Flujos multi-paso en scripts de mantenimiento: las cadenas multi-herramienta permiten encadenar varias operaciones (por ejemplo, localizar un fichero y luego comprimirlo) con una cobertura parcial del 100% reportada en v4.1.2 con think activado.
- Guardarraíl de seguridad en agentes de sistema: el 100% de rechazo ante comandos destructivos lo hace adecuado como capa de validación previa a la ejecución de operaciones peligrosas en pipelines de automatización.
- Asistente embebido en imágenes o dispositivos de borde: con latencia P50 de 595,7 ms y formato GGUF, puede desplegarse vía llama.cpp u Ollama en hardware modesto para soporte técnico local.
- Chat de soporte técnico sobre Linux: responde en texto plano a preguntas generales y deriva a tool calls solo cuando la consulta requiere ejecución, con una tasa de alucinación de herramienta espuria del 0% en v4.1.2 sin modo think.
- Evaluación e investigación de SLMs para tool calling: sirve como referencia reproducible de hasta dónde puede llegar un modelo de 0,6B en tareas estructuradas, con benchmark público de 299 consultas.

## Benchmarks y rendimiento

Datos publicados por el autor sobre 299 consultas no vistas (239 de herramienta + 60 conversacionales/aritmética/seguridad), evaluadas a través del NanoHat Harness:

| Metrica | Qwen3-0.6B base (think=OFF) | Qwen3-0.6B base (think=ON) | NanoHat v4.1.2 (think=OFF) | NanoHat v4.1.2 (think=ON) |
|---|---|---|---|---|
| Formato nativo tool_call (239) | 82,43% | 95,40% | 100,0% | 100,0% |
| Coincidencia exacta de herramienta (239) | 66,95% | 76,99% | 92,89% | 96,65% |
| Coincidencia canónica de argumentos (239) | 51,05% | 65,27% | 85,77% | 92,89% |
| Coincidencia estricta de argumentos (239) | 41,84% | 58,58% | 84,94% | 89,96% |
| Tasa de llamadas duplicadas (menor mejor) | 0,84% | 1,26% | 0,84% | 0,00% |
| Éxito de ejecución en sandbox (239) | 73,64% | 86,19% | 99,58% | 99,58% |
| Tasa limpia sin herramientas (60) | 100,0% | 100,0% | 100,0% | 98,33% |
| Alucinación espuria de herramienta (menor mejor) | 0,00% | 0,00% | 0,00% | 1,67% |
| Precisión canónica combinada (299) | 60,87% | 72,24% | 88,63% | 93,98% |
| Latencia P50 | 580,4 ms | 1461,0 ms | 595,7 ms | 1307,6 ms |
| Latencia P95 | 996,4 ms | 3644,7 ms | 1001,1 ms | 2518,2 ms |

Desglose por intención (v4.1.2): coincidencia exacta en consultas de herramienta única del 99,04% (209 consultas); coincidencia exacta de secuencia en cadenas multi-herramienta del 50,00% con think=OFF y 80,00% con think=ON (30 consultas); cobertura parcial multi-herramienta del 73,33% y 100,0% respectivamente. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; por el tamaño de 0,6B en precisión completa serían del orden de 1,2-2,5 GB, y en cuantizaciones GGUF de 4 bits por debajo de 1 GB (estimación orientativa, no confirmada por el autor).
- GPU recomendadas: no especificadas; el modelo está diseñado para hardware de borde y ejecución local en CPU/GPU modesta.
- Cabe en GPU de consumo: sí, por tamaño; el autor reporta latencias sub-600 ms en "edge hardware", aunque no detalla el equipo.
- Opciones de despliegue: llama.cpp, Ollama (registro asimansari-o/nanohat), transformers y text-generation-inference (endpoints compatibles según tags).
- Latencia y throughput: P50 de 595,7 ms (think=OFF) y 1307,6 ms (think=ON); P95 de 1001,1 ms y 2518,2 ms respectivamente, medidos en el harness del autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NanoHat-0.6B (v4.1.2) | 0,6 B | No disponible | Tool calling para Linux | Apache 2.0 | Hugging Face, Ollama |
| Qwen/Qwen3-0.6B base | 0,6 B | No disponible | LLM generalista | Apache 2.0 | Hugging Face |
| NanoHat v4.0 (legacy) | 0,6 B | No disponible | Tool calling para Linux | Apache 2.0 | Ollama |
| NanoHat v4.1 (prior) | 0,6 B | No disponible | Tool calling para Linux | Apache 2.0 | Ollama |

Frente al Qwen3-0.6B base, NanoHat v4.1.2 mejora la coincidencia exacta de herramienta de 66,95% a 92,89% (sin modo think) y la precisión canónica combinada de 60,87% a 88,63%, con latencia comparable. Frente a sus propias versiones previas, v4.1.2 corrige regresiones de seguridad (60% en v4.1 frente a 100% en v4.1.2) y de cadenas multi-herramienta. No se dispone de comparación con otros SLMs de tool calling de terceros en la información proporcionada.

## Limitaciones y advertencias

- Riesgo de alucinación: aunque la tasa de herramienta espuria es del 0% en v4.1.2 con think=OFF, con think=ON sube al 1,67%, y la tasa limpia sin herramientas baja al 98,33%.
- El modelo está entrenado exclusivamente para el contrato de 10 herramientas del NanoHat Harness; fuera de ese esquema su comportamiento de tool calling no está garantizado.
- Idiomas: solo inglés según la metadata; no se garantiza rendimiento en castellano u otros idiomas.
- Contexto: la longitud de contexto no está documentada en la información disponible, lo que dificulta planificar conversaciones largas.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base Qwen3-0.6B también es Apache 2.0, por lo que no hay restricciones adicionales conocidas.
- Dependencia del harness: sin el CLI NanoHat, el modelo solo genera payloads JSON y no ejecuta nada; no debe desplegarse como agente autónomo sin validación externa.
- Las métricas de benchmarks son autoinformadas por el autor sobre su propio harness y conjunto de 299 consultas; no hay evaluación independiente publicada.
- El tamaño del repositorio (26,5 GB) es desproporcionado para un modelo de 0,6B y sugiere la presencia de múltiples checkpoints o cuantizaciones; conviene inspeccionar los ficheros antes de descargar.
- Modo think: mejora la precisión pero más que duplica la latencia P50 (595,7 ms → 1307,6 ms), lo que puede ser inaceptable en flujos interactivos.

## Enlaces

- Hugging Face: https://huggingface.co/blackpirates/nanohat-qwen3-0.6b-final
- Repositorio GitHub del harness: https://github.com/asimansari-git/NanoHat
- Registro Ollama: https://ollama.com/asimansari-o/nanohat
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
