# kauntey/strotur-reason-124m

## Resumen

Strotur Reason 124M es un modelo de lenguaje de 123,6 millones de parámetros entrenado desde cero por el autor kauntey para resolver problemas matemáticos escolares planteados en forma de enunciado (word problems). Utiliza una arquitectura decoder de estilo Llama (12 capas, 12 cabezas, dimensión 768, contexto de 1.024 tokens) y se ha optimizado específicamente para el benchmark GSM8K mediante GRPO (reinforcement learning con respuestas verificadas).

El modelo destaca por su enfoque de entrenamiento completo desde pesos aleatorios (unos 1,57B tokens de FineWeb-Edu, Cosmopedia, problemas matemáticos y acertijos) seguido de 600 rondas de GRPO, lo que le permite generar el desarrollo paso a paso y terminar con el formato `Answer: N`. Su relevancia radica en que, con un tamaño muy reducido (133 MB en cuantización Q8 GGUF), alcanza un 37,45% en GSM8K con decodificación greedy y un 44,05% con votación de 8 intentos, y está pensado para ejecutarse íntegramente en el navegador dentro del proyecto Strotur.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder estilo Llama (12 capas, 12 cabezas, 768 de dimensión) |
| Parametros totales | 123,6M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 1.024 tokens |
| Tipos de cuantizacion | 8-bit GGUF (Q8); otros formatos no disponibles |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (strotur-reason-124m-q8.gguf, 133 MB) |

## Arquitectura y entrenamiento

El modelo es un decoder transformer de estilo Llama con 12 capas, 12 cabezas de atención, anchura de 768 y una tabla de vocabulario compartida (embedding y output). Se entrenó desde pesos aleatorios sobre aproximadamente 1,57B tokens procedentes de FineWeb-Edu, Cosmopedia, problemas matemáticos de enunciado y acertijos. Posteriormente se aplicó GRPO durante 600 rondas sobre problemas con respuestas verificables, conservando la versión del paso 350.

La innovación principal es el uso de GRPO (Group Relative Policy Optimization) para reforzar el razonamiento paso a paso en un modelo muy pequeño, junto con la generación de votaciones múltiples (vote of 8) a temperatura 0,7 para mejorar la precisión en GSM8K. El modelo produce el desarrollo del problema y termina con la cadena `Answer: N`, lo que facilita la extracción automática de la respuesta.

## Capacidades

- Generación de texto orientada a resolución de problemas matemáticos escolares (word problems).
- Razonamiento paso a paso con salida estructurada terminada en `Answer: N`.
- Mejora mediante votación de múltiples muestras (vote of 8 a temperatura 0,7).
- Capacidad de cálculo aritmético básico (sumas, restas, multiplicaciones, divisiones), aunque con errores frecuentes en división y multiplicación larga.
- No es un modelo de chat generalista: responde cualquier entrada como si fuese un problema de matemáticas.
- No dispone de tool calling, function calling, soporte de agentes, visión, audio ni modo de pensamiento explícito (etiquetas think no mencionadas).
- Soporte multilingüe limitado al inglés.

## Casos de uso

- Resolución automática de problemas matemáticos de primaria y secundaria: el modelo genera el desarrollo paso a paso y la respuesta final en el formato `Answer: N`, lo que permite integrarlo en correctores o tutores educativos que validen la respuesta extraída.
- Aplicaciones educativas en el navegador: al ejecutarse con llama.cpp o cualquier runtime compatible con GGUF y pesar solo 133 MB en Q8, puede embeberse en aplicaciones web (como el proyecto Strotur) para ofrecer ayuda matemática offline sin servidor.
- Generación de conjuntos de datos sintéticos de razonamiento matemático: su salida estructurada con pasos intermedios permite filtrar y reutilizar cadenas de razonamiento para entrenar o evaluar otros modelos.
- Evaluación de técnicas de RL en modelos pequeños: sirve como referencia reproducible de GRPO desde cero en 124M parámetros para investigar cuánto razonamiento se puede inducir con refuerzo verificado.
- Prototipado de asistentes de deberes en entornos con recursos muy limitados (Raspberry Pi, navegador, móvil) donde no es viable un modelo de mayor tamaño.
- Benchmarking rápido de pipelines de inferencia GGUF: su tamaño reducido permite medir latencia y throughput en hardware consumer sin necesidad de GPUs de datacenter.
- Filtrado y verificación de problemas GSM8K en pipelines de datos: usando votación de 8 intentos (44,05% de acierto) como heurística de calidad.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre el conjunto de test de GSM8K (1.319 problemas):

| Configuracion | GSM8K |
|---|---|
| Un intento (greedy) | 37,45% |
| Votacion de 8 intentos (temperatura 0,7) | 44,05% |
| Acierto al menos una vez en 8 intentos | 61,9% |

No se han publicado resultados de otros benchmarks (MMLU, HumanEval, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 133 MB en cuantización Q8 GGUF, más overhead del runtime (del orden de unos cientos de MB en total).
- GPU recomendadas: cualquier GPU consumer moderna es sobrada; el modelo cabe en CPU y en GPUs integradas. No requiere A100, H100 ni RTX 4090.
- Cabe en cualquier GPU consumer (incluso GTX 1050, RTX 3050 o iGPU) y también en CPU.
- Opciones de despliegue: llama.cpp y cualquier runtime basado en él (llama-cli, llama-server, bindings de navegador). Compatible con Ollama si se importa el GGUF. No se mencionan vLLM ni TGI.
- Latencia y throughput estimados: no disponibles en la información proporcionada. Por el tamaño (124M parámetros, contexto 1.024), la inferencia en CPU es de decenas de tokens por segundo en hardware moderno, pero no hay cifras oficiales.

## Comparativa con modelos similares

No se han proporcionado datos de modelos comparables en la información disponible. Como referencia cualitativa, modelos de tamaño similar (p. ej., GPT-2 124M o SmolLM 135M) no están especializados en matemáticas ni reportan resultados en GSM8K en esta ficha, por lo que no se incluye comparación numérica.

| Modelo | Parametros | Contexto | GSM8K | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Strotur Reason 124M | 123,6M | 1.024 | 37,45% (greedy) / 44,05% (vote 8) | Apache 2.0 | GGUF en Hugging Face |
| Alternativas de tamano similar | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Solo matemáticas: responde cualquier entrada como un problema matemático; no es un modelo de chat ni un asistente generalista.
- Aproximadamente 1 de cada 3 respuestas incorrectas contiene un error aritmético (especialmente en división y multiplicación larga); el resto son errores de planteamiento.
- Modelo pequeño (124M) y solo en inglés; se recomienda verificar sus respuestas antes de usarlas en producción.
- Contexto muy corto (1.024 tokens), lo que limita problemas largos o conversaciones multi-turno.
- Riesgo de alucinación en problemas fuera del dominio de matemáticas escolares.
- Licencia Apache 2.0: permite uso comercial, pero el autor advierte explícitamente de la fiabilidad limitada.
- No dispone de tool calling, agentes ni capacidades multimodales.

## Enlaces

- Hugging Face: https://huggingface.co/kauntey/strotur-reason-124m
- Proyecto Strotur (GitHub): https://github.com/hatkai/strotur
- Archivo GGUF: strotur-reason-124m-q8.gguf (SHA-256: e2ac7871084241c774d357e791653355f74e30ed8101616a4d6fb9ea163c7971)
