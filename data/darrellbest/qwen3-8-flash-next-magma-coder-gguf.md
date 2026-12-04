# darrellbest/Qwen3.8-Flash-Next-Magma-Coder-GGUF

## Resumen

Qwen3.8-Flash-Next-Magma-Coder-GGUF es una cuantización no oficial, publicada por el usuario darrellbest, del modelo Qwen/Qwen3.8-Flash-Next de Alibaba. Se trata de una build GGUF de tipo MoE (mezcla de expertos) con 176.943.899.520 parámetros totales (unos 177 mil millones), pensada específicamente para uso en programación y flujos agénticos. No es un fine-tune ni una poda: todos los pesos provienen del modelo original, se conservan los 512 expertos enrutados de las 48 capas y la cabeza MTP.

La relevancia de esta ficha está en que la cuantización emplea una matriz de importancia (imatrix) calibrada sobre texto de código, tool calling, razonamiento y trazas de agentes, en lugar de texto web genérico. Eso permite que los expertos enrutados bajen a 4 bits (Q4_K para gate/up e IQ4_NL para down) manteniendo el resto de pesos en Q8_0, con un tamaño final de 130,9 GB. El autor reporta una divergencia KL media de 0,207 frente a la referencia Q8_0, con un 86,83 % de coincidencia en top-1.

El modelo se distribuye en formato GGUF y está pensado para ejecutarse en llama.cpp estándar (LM Studio, Ollama), con soporte para visión mediante un proyector mmproj y para decodificación especulativa a través de la cabeza MTP. La licencia es la Qwen Community License 1.0, incluida en el repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) con 48 capas y 512 expertos enrutados; incluye cabeza MTP y proyector de visión |
| Parametros totales | 176.943.899.520 (~177 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | 32.768 tokens (configuración de ejemplo con `-c 32768`); máximo no disponible |
| Tipos de cuantizacion | Q4-uniform: expertos enrutados gate/up en Q4_K, down en IQ4_NL (imatrix); resto en Q8_0. Cabeza MTP en Q8_0. Proyector de visión en F16 |
| Idiomas soportados | no disponible |
| Licencia | Qwen Community License 1.0 (qwen-community-1.0) |
| Formato de pesos | GGUF (6 shards), más `mtp-...-Q8_0.gguf` y `mmproj-F16.gguf` |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer de mezcla de expertos con 48 capas y 512 expertos enrutados por capa, lo que da un total de 73.728 proyecciones de experto (512 expertos × 3 proyecciones × 48 capas). El modelo incorpora una cabeza MTP (multi-token prediction) que actúa como draft head para decodificación especulativa, y un proyector de visión que habilita entrada multimodal. La cuantización conserva la totalidad de los expertos y no aplica poda.

El proceso de cuantización se apoya en una imatrix calibrada con aproximadamente 1,5 millones de tokens, todos renderizados con la plantilla de chat de Qwen3.8 (llamadas a herramientas en XML, bloques `<tool_response>` y bloques de razonamiento). La composición del corpus es: 40 % agentes (60 % de transcripciones privadas de sesiones de agente de código del autor, filtradas de secretos y no distribuidas, y 40 % de trayectorias del benchmark de agentes KannaCode), 25 % código (issues de SWE-bench Lite con sus parches gold, más ficheros fuente de Magma y KannaCode), 15 % tool calling (hermes-function-calling-v1 de NousResearch), 15 % razonamiento (MATH-500 y GSM8K) y 5 % general (ultrachat_200k). El texto de calibración y la imatrix no se distribuyen; se reservó un 10 % por categoría para evaluación.

Como innovación destacable, la build PerExpert (experimental) asigna a cada proyección de experto su propia anchura de bits entre 2 y 8, derivada de un proxy de imatrix basado en el error de reconstrucción ponderado por enrutamiento. El autor indica que, en su test de KL, esta asignación no superó al 4 bits uniforme, y la publica como funcionalidad de Magma y para experimentación, no como una mejora de calidad.

## Capacidades

- Generación de texto y razonamiento multi-paso, con bloques de pensamiento (etiquetas think) según la plantilla de chat de Qwen3.8.
- Generación de código: el autor reporta smoke tests con una función `merge_intervals` correcta y asserts de test pasando a 57 tok/s.
- Tool calling y function calling: llamada estructurada `get_weather` correcta a 55 tok/s en los smoke tests; el corpus de calibración incluye un 15 % de datos de tool calling.
- Uso agéntico: calibrado con trazas de agentes de código y trayectorias de benchmark, lo que favorece el comportamiento multi-paso.
- Capacidades de visión: el repositorio incluye el proyector `mmproj-F16.gguf`, lo que habilita entrada de imágenes.
- Decodificación especulativa: soportada mediante la cabeza MTP en Q8_0.
- Capacidades multilingües: no disponible en la información proporcionada.
- Conversacional: etiquetado como conversational en los tags del repositorio.

## Casos de uso

- Asistencia de programación en local: el modelo puede generar y revisar código en un flujo de trabajo con llama.cpp o LM Studio, aprovechando la calibración sobre issues de SWE-bench Lite y ficheros fuente reales, lo que reduce la degradación en tareas de parcheo.
- Agentes de código autónomos: su calibración con un 40 % de trazas de agente y tool calling permite encadenar pasos de razonamiento, invocación de herramientas y verificación de resultados en pipelines de desarrollo.
- Automatización de atención al cliente con herramientas: la llamada estructurada a funciones (por ejemplo, consultar un pedido o el tiempo) se beneficia de la ventana de 32.768 tokens y de la calibración específica en tool calling.
- Integración en CI/CD para revisión de parches: el modelo puede recibir un diff junto con el contexto del issue y proponer correcciones o detectar regresiones, ejecutándose en una GPU de 96 GB o repartiendo expertos en CPU.
- Análisis multimodal de documentación técnica: gracias al proyector de visión, puede procesar capturas de pantalla de interfaces o diagramas junto con texto para generar explicaciones o código asociado.
- Despliegue en estaciones de trabajo con GPU de consumo: con `--n-cpu-moe N` se puede repartir parte de los expertos en CPU, lo que permite ejecutar el modelo en equipos con menos VRAM a costa de throughput.
- Prototipado de asistentes con decodificación especulativa: la cabeza MTP permite acelerar la generación en escenarios de baja latencia, útil para demos interactivas o entornos de investigación.

## Benchmarks y rendimiento

El autor publica métricas de divergencia KL frente a una referencia Q8_0 emparejada (misma tabla n-gram Q8_0, de modo que solo difiere la cuantización de expertos). Texto de evaluación: mezcla reservada de código, tool call, razonamiento, agente y chat, 2 fragmentos de 4.096 tokens, unas 4.000 posiciones puntuadas, con `--parse-special` activado.

| Build | KLD media | KLD mediana | KLD p99 | Top-1 igual | RMS Δp | Ratio PPL |
|---|---|---|---|---|---|---|
| Q4-uniform | 0,207 ± 0,011 | 0,0085 | 3,24 | 86,83 ± 0,53 % | 12,23 % | 0,965 |
| PerExpert (experimental) | 0,221 ± 0,012 | 0,0089 | 3,49 | 86,37 ± 0,54 % | 12,72 % | 1,112 |
| Per-layer mix (no publicado) | 0,262 ± 0,012 | 0,0108 | 3,82 | 85,83 ± 0,55 % | 14,37 % | 1,082 |

El autor advierte que la muestra de dos fragmentos es pequeña y que diferencias de aproximadamente una sigma son ruido; la ruta de referencia es determinista (el Q8_0 puntuado contra sí mismo da KLD 0,000000 y 100 % de top-1). Además, señala que la tabla n-gram (PLE) Q8_0 por sí sola, frente a la tabla BF16 sin pérdida, cuesta KLD 0,171 y 13 puntos de top-1, un efecto mayor que cualquier cuantización de expertos probada.

Smoke tests en una RTX PRO 6000 con llama-server y `--jinja`:

| Build | Tarea | Resultado | Velocidad |
|---|---|---|---|
| Q4-uniform | `merge_intervals` con asserts | Correcto | 57 tok/s |
| Q4-uniform | Tool call `get_weather` estructurado | Correcto | 55 tok/s |
| PerExpert (Q8_0, expertos parcialmente en CPU) | Mismas tareas | Correcto | 6-9 tok/s |

En Mac con MLX Q4-uniform (magma-mlx): prefill ~1.300 tok/s, decode 37-57 tok/s. El mismo Mac con llama.cpp Metal sobre el GGUF: prefill 140 tok/s, decode 11,4 tok/s.

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: unos 72 GB en el ejemplo del autor, con la tabla n-gram de 54 GB en CPU. El fichero GGUF pesa 130,9 GB (121,9 GiB), por lo que la VRAM necesaria depende del reparto de capas y expertos.
- GPU recomendadas: RTX PRO 6000 (usada en los smoke tests), A100 80 GB, H100 80 GB; con reparto de expertos en CPU puede ejecutarse en GPUs de menor capacidad.
- GPU de consumo: no cabe íntegramente en una RTX 4090 (24 GB); es necesario usar `--n-cpu-moe N` para descargar expertos a CPU, con la consiguiente caída de throughput.
- Opciones de despliegue: llama.cpp (con soporte `qwen4exp`), LM Studio, Ollama, mlx-lm/mlx-serve (build MLX), vLLM (build W4A16 con compressed-tensors) y Magma (builds PerExpert).
- Latencia y throughput: en RTX PRO 6000, 55-57 tok/s en Q4-uniform; en Mac con MLX, 37-57 tok/s de decode y ~1.300 tok/s de prefill; en Mac con llama.cpp Metal, 11,4 tok/s de decode y 140 tok/s de prefill.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-Flash-Next-Magma-Coder-GGUF (esta ficha) | ~177 mil millones (MoE) | 32.768 (config. ejemplo) | GGUF | Qwen Community 1.0 | Hugging Face |
| Qwen/Qwen3.8-Flash-Next (base) | ~177 mil millones (MoE) | no disponible | safetensors | Qwen Community 1.0 | Hugging Face |
| Qwen3.8-Flash-Next-Base-GGUF (Q8_0 de Unsloth) | ~177 mil millones (MoE) | no disponible | GGUF | Qwen Community 1.0 | Hugging Face |
| Qwen3.8-Flash-Next-Magma-Coder-MLX | ~177 mil millones (MoE) | no disponible | MLX | Qwen Community 1.0 | Hugging Face |

Las alternativas de la misma categoría y tamaño no están disponibles en la información proporcionada; la comparativa se limita a variantes del mismo modelo base.

## Limitaciones y advertencias

- Cuantización no oficial: no está afiliada ni respaldada por Qwen ni por Alibaba, según declara el propio autor.
- La evaluación de calidad se basa en solo dos fragmentos de 4.096 tokens; el autor reconoce que la muestra es pequeña y que las diferencias de una sigma son ruido.
- La tabla n-gram (PLE) Q8_0 introduce por sí sola una pérdida de KLD 0,171 y 13 puntos de top-1 frente a BF16, mayor que la de la cuantización de expertos; es un caveat relevante para producción.
- La build PerExpert no superó al 4 bits uniforme en el test de KL del autor; no debe interpretarse como una mejora de calidad.
- El texto de calibración y la imatrix no se distribuyen, lo que limita la reproducibilidad exacta de la cuantización.
- Riesgo de alucinación: no se han publicado evaluaciones específicas de alucinación en la información disponible.
- Sesgos conocidos: no disponible.
- Idiomas soportados: no disponible.
- Licencia Qwen Community License 1.0: el resumen del autor menciona que la cláusula 1 exige mantener el aviso de copyright y licencia en todas las copias y que hay restricciones para productos o servicios comerciales con más de 100 millones de usuarios activos mensuales; el texto exacto está en el fichero `LICENSE` del repositorio.
- Requiere una build de llama.cpp con soporte `qwen4exp`; las builds estándar sin ese soporte no podrán cargar el modelo.
- El rendimiento cae drásticamente (6-9 tok/s) cuando los expertos se descargan a CPU, lo que limita su uso interactivo en hardware modesto.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/darrellbest/Qwen3.8-Flash-Next-Magma-Coder-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Build MLX: https://huggingface.co/darrellbest/Qwen3.8-Flash-Next-Magma-Coder-MLX
- Build W4A16 para vLLM: https://huggingface.co/darrellbest/Qwen3.8-Flash-Next-Magma-Coder-W4A16
- Build PerExpert GGUF: https://huggingface.co/darrellbest/Qwen3.8-Flash-Next-Magma-Coder-GGUF-PerExpert
- Build PerExpert MLX: https://huggingface.co/darrellbest/Qwen3.8-Flash-Next-Magma-Coder-MLX-PerExpert
- Build base Q8_0 de Unsloth: https://huggingface.co/darrellbest/Qwen3.8-Flash-Next-Base-GGUF
