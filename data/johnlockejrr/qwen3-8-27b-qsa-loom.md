# johnlockejrr/Qwen3.8-27B-QSA-loom

## Resumen

Qwen3.8-27B-QSA-loom es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) para el checkpoint GGUF sin modificar `Qwen3.8-27B-QSA-GGUF`, en su cuantización Unsloth Dynamic Q6_K. Lo publica el usuario johnlockejrr y está pensado específicamente para ejecutarse sobre GPUs integradas AMD Radeon 8060S del sistema Ryzen AI Max+ 395, conocido como Strix Halo. No es un modelo nuevo: es un artefacto de empaquetado y optimización de inferencia sobre un modelo de la familia Qwen3.8 de 27.000 millones de parámetros.

El paquete incluye soporte de decodificación especulativa mediante MTP (multi-token prediction) con profundidad 3, atención dispersa opcional sobre 16 capas QSA, entrada de imágenes a través de un proyector multimodal y una API compatible con OpenAI. Su relevancia radica en que demuestra la viabilidad de servir un modelo denso de 27B con contexto nativo de 262.144 tokens en hardware de consumo AMD, con un rendimiento medido de aproximadamente 20,6 tokens por segundo en decodificación y 579,5 tokens por segundo en prefill de documentos de 8k.

La licencia es MIT tanto para el paquete como, según la model card, para los pesos subyacentes. El modelo se distribuye exclusivamente en formato GGUF y requiere la herramienta `loom-serve` del ecosistema Loom para su ejecución.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso con 16 capas QSA (atención dispersa opcional) y MTP para decodificación especulativa |
| Parametros totales | 27.000 millones (27B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 262.144 tokens por petición |
| Tipos de cuantizacion | UD-Q6_K (Unsloth Dynamic Q6_K); proyector multimodal en F16 |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (checkpoint base) empaquetado en formato Loom (`.loom` + `model.json`) |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer denso de 27.000 millones de parámetros con 16 capas que incorporan QSA, un mecanismo de atención que puede operar en modo denso (por defecto, `qsa.enable_sparse=0`) o en modo disperso (`qsa.enable_sparse=1`), este último mediante un pipeline de indexación, selección y atención dispersa. El paquete Loom añade decodificación especulativa MTP con profundidad 3, activada por defecto, y un proyector multimodal `mmproj-Qwen3.8-27B-QSA-F16.gguf` que habilita la entrada de imágenes.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en la información proporcionada. El checkpoint base procede de `higa2515/Qwen3.8-27B-QSA-GGUF` y fue cuantizado por Unsloth en formato UD-Q6_K. La model card no documenta el proceso de alineación ni los datos de preentrenamiento.

## Capacidades

- Generación de texto y razonamiento con modo thinking activado por defecto, desactivable mediante `chat_template_kwargs: {"enable_thinking": false}`.
- Control de esfuerzo de razonamiento mediante el parámetro `reasoning_effort` con valores low, medium, high y xhigh (por defecto xhigh).
- Tool calling y function calling con formato compatible con OpenAI (`tools` y `tool_calls`).
- Entrada de imágenes mediante partes `image_url` al estilo OpenAI, con soporte image-text-to-text.
- Decodificación especulativa MTP con profundidad 3 activada por defecto.
- Concurrencia de hasta 4 peticiones simultáneas.
- Límite de 4.096 tokens de salida por petición según el preset `max_tokens`.
- API compatible con OpenAI en el endpoint `/v1/chat/completions`.
- No soporta entrada ni salida de audio.

## Casos de uso

- Asistente conversacional de contexto largo: con 262.144 tokens de ventana nativa, el modelo puede mantener conversaciones multi-turno sobre documentos extensos o historiales completos sin truncamiento, adecuado para atención al cliente con base de conocimiento adjunta.
- Análisis de documentos técnicos con imágenes: la combinación de entrada visual y contexto largo permite procesar manuales, diagramas o capturas junto con texto de referencia en una sola petición.
- Generación de código con tool calling: la integración con `tools` y `tool_calls` permite conectarlo a pipelines de CI/CD o a entornos de desarrollo que requieran invocación de funciones externas, ejecución de tests o consulta de repositorios.
- Razonamiento multi-paso con esfuerzo configurable: el parámetro `reasoning_effort` permite ajustar el coste computacional según la tarea, usando xhigh para problemas matemáticos o de planificación y low para respuestas rápidas.
- Despliegue en estaciones de trabajo con GPU integrada AMD: el paquete está optimizado para Strix Halo, lo que permite servir un modelo de 27B en un equipo sin GPU dedicada, útil para prototipado y desarrollo local.
- Procesamiento por lotes con concurrencia moderada: los 4 flujos concurrentes con 37,6 tokens por segundo agregados permiten servir varias peticiones simultáneas en entornos de baja carga, como herramientas internas o demos.
- Evaluación comparativa de motores de inferencia: al incluir métricas frente a llama.cpp ROCm, sirve como referencia para equipos que evalúen Loom frente a otras alternativas en hardware AMD.

## Benchmarks y rendimiento

Los datos publicados corresponden exclusivamente a métricas de inferencia medidas en un Ryzen AI Max+ 395 con Radeon 8060S, Pop!_OS 24.04, con hrx-loom 0.3.0. No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible.

| Metrica | Loom | llama.cpp ROCm | Notas |
|---|---|---|---|
| Decodificación tok/s, prompt corto | 20,6 | No medido | MTP profundidad 3 en Loom |
| Decodificación tok/s, contexto 2k | No medido | No medido | — |
| Decodificación tok/s, contexto 32k | No medido | No medido | — |
| Prefill tok/s, documento 1k | No medido | No medido | — |
| Prefill tok/s, documento 2k | No medido | No medido | — |
| Prefill tok/s, documento 8k | 579,5 | No medido | — |
| Prefill tok/s, documento 16k | No medido | No medido | — |
| Prefill tok/s, documento 32k | No medido | No medido | — |
| 4 flujos, decodificación agregada tok/s | 37,6 | No medido | Sin drafting en ambos motores |
| Tokens draft aceptados | No medido | No aplica | — |

La model card indica que el modo denso por defecto (`qsa.enable_sparse=0`) iguala o supera la línea base densa, con aproximadamente 20,3 tok/s en decodificación, 37,6 tok/s agregados con 4 flujos y 580 tok/s en prefill. La comparación con llama.cpp no registra los argumentos del servidor ROCm ni los valores del backend, por lo que la comparativa es incompleta.

## Requisitos de hardware

- VRAM estimada: el preset del paquete reserva un pool de memoria de 54.000.000.000 bytes (54 GB) mediante `--memory_bytes=54000000000` y `--pool_backing=fixed`, que compromete la memoria por adelantado.
- GPU recomendada: AMD Ryzen AI Max+ 395 con Radeon 8060S (Strix Halo), el único hardware con mediciones publicadas. No se documenta compatibilidad con otras GPUs.
- No cabe en GPUs de consumo convencionales con 8-24 GB de VRAM dado el tamaño del pool reservado; está diseñado para memoria unificada de sistemas APU de gama alta.
- Despliegue mediante `loom-serve` del paquete `hrx-loom[hf]==0.3.0`, instalable con pipx. No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI en el paquete; llama.cpp solo aparece como referencia comparativa.
- Latencias y throughput medidos: 20,6 tok/s en decodificación de prompt corto, 579,5 tok/s en prefill de 8k y 37,6 tok/s agregados con 4 flujos concurrentes.
- El ajuste `completion_spin_ns=4294967295` activa la espera activa de finalizaciones de GPU, consumiendo CPU mientras hay trabajo en vuelo; las mediciones usan esta configuración.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. El único punto de comparación documentado es el motor llama.cpp ROCm ejecutando el mismo checkpoint GGUF en el mismo hardware, cuyos valores no se registran en la tabla de rendimiento. No se han publicado datos que permitan comparar este paquete con otras alternativas de la misma categoría en parámetros, contexto, rendimiento o licencia.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos, comportamiento multilingüe ni evaluación de alucinación; los idiomas soportados figuran como no disponibles.
- El paquete está atado al ecosistema Loom (`hrx-loom`, `loom-serve`) y al hardware Strix Halo; no se documenta funcionamiento en otras GPUs ni motores de inferencia.
- La comparativa con llama.cpp carece de valores del backend ROCm y de los argumentos del servidor, y se basa en una única sesión con 4 muestras por métrica, lo que limita la solidez estadística.
- El modo de atención dispersa (`qsa.enable_sparse=1`) está marcado como opt-in y con las fases de pool y publish aún condicionadas, por lo que no debe considerarse estable para producción.
- El límite de salida por defecto es de 4.096 tokens, inferior al contexto de entrada; las tareas que requieran respuestas más largas necesitan ajustar el preset.
- La concurrencia máxima documentada es de 4 peticiones; cargas superiores no están evaluadas.
- Aunque la licencia es MIT, el uso comercial del checkpoint subyacente depende de los términos del modelo original de la familia Qwen3.8, que no se detallan en la información disponible.
- El campo `inference: false` en los metadatos de Hugging Face indica que el modelo no es servible directamente desde la plataforma.

## Enlaces

- [Paquete en Hugging Face](https://huggingface.co/johnlockejrr/Qwen3.8-27B-QSA-loom)
- [Checkpoint GGUF base](https://huggingface.co/johnlockejrr/Qwen3.8-27B-QSA-GGUF)
- [Checkpoint GGUF upstream](https://huggingface.co/higa2515/Qwen3.8-27B-QSA-GGUF)
- [Repositorio ROCm/hrx-system](https://github.com/ROCm/hrx-system)
- [Workflow loom-skills](https://github.com/loom-fun/loom-skills)
- [Sitio del ecosistema Loom](https://loom-fun.github.io/loom-dev/)
