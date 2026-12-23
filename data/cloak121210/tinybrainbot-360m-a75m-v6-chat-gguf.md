# Cloak121210/TinyBrainBot-360M-A75M-v6-Chat-GGUF

## Resumen

TinyBrainBot-360M-A75M-v6-Chat-GGUF es una cuantización en formato GGUF del modelo base `nkthebass/tinybrainbot-360m-a75m-v6-chat`, publicada por el usuario Cloak121210 en Hugging Face. Se trata de un modelo conversacional en inglés de arquitectura Mixtral MoE (Mixture of Experts) con 24 expertos, 383,4 millones de parámetros totales y aproximadamente 75 millones de parámetros activos por token. El repositorio incluye dos builds cuantizados, `Q8_0` y `Q4_K_M`, junto con benchmarks de perplejidad, divergencia KL y coincidencia de tokens frente a la línea base F16.

El modelo está pensado para ejecución local mediante llama.cpp u Ollama, con un tamaño de tensor de 389,19 MiB en Q8_0 y 226,73 MiB en Q4_K_M. Su relevancia radica en que demuestra el comportamiento de la cuantización en un MoE extremadamente pequeño: en 4 bits la divergencia KL respecto a F16 se multiplica por unas 8,4 veces y la coincidencia del top-1 cae del 94,90 % al 83,87 %, por lo que el autor recomienda Q8_0 como opción principal.

La licencia es Apache 2.0 y el modelo está etiquetado como conversacional, en inglés y compatible con endpoints. No hay información publicada sobre la longitud de contexto nativa, la composición del dataset de entrenamiento ni el proceso de alineación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixtral MoE (24 expertos), transformer con mezcla de expertos |
| Parametros totales | 383.429.376 (383,4 M) |
| Parametros activos | ~75 M |
| Longitud de contexto | No disponible (los benchmarks se evaluaron con n_ctx=512) |
| Tipos de cuantizacion | Q8_0 y Q4_K_M (frente a línea base F16) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors no disponible en este repositorio) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura Mixtral MoE con 24 expertos y un enrutador que activa aproximadamente 75 millones de parámetros de los 383,4 millones totales en cada paso de inferencia. Esta proporción de activación (en torno al 20 % de los parámetros) permite un coste computacional por token mucho menor que el de un modelo denso del mismo tamaño, a cambio de una mayor huella de memoria en pesos.

No se ha publicado información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicó RLHF, DPO u otra técnica de alineación. El repositorio se limita a documentar el proceso de cuantización y sus métricas: evaluación con `llama-perplexity` sobre 8 chunks (`n_ctx=512`, 4.096 tokens), midiendo perplejidad media, divergencia KL frente a F16, coincidencia top-1 y coincidencia greedy. La innovación técnica destacable de esta ficha es precisamente el análisis empírico del impacto de la cuantización en un MoE pequeño, que muestra una degradación desproporcionada en 4 bits.

## Capacidades

- Generación de texto conversacional en inglés, con soporte multi-turno mediante el modo `-cnv` de llama.cpp.
- Razonamiento y generación de código: no hay benchmarks publicados que confirmen su rendimiento en estas tareas.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: limitadas al inglés según la model card.
- Capacidades especiales: no se documentan visión, audio ni modo de razonamiento extendido (etiquetas think no mencionadas).
- Ajuste de muestreo recomendado por el autor: temperatura 0,4 (0,6 para prompts creativos largos), top-p 0,9, repeat penalty 1,15 con `repeat_last_n` de 256, y logit bias en llama.cpp (`--logit-bias 241-inf --logit-bias 255-inf`) para bloquear bytes iniciales de emoji.

## Casos de uso

- Chatbot local en equipos con poca memoria: con 226,73 MiB en Q4_K_M o 389,19 MiB en Q8_0, el modelo cabe en cualquier GPU consumer e incluso en CPU, lo que permite desplegar un asistente conversacional en inglés en portátiles sin GPU dedicada.
- Prototipado de pipelines de generación de texto: sirve como banco de pruebas para validar integraciones con llama.cpp u Ollama antes de escalar a modelos mayores, gracias a su bajo coste de descarga (0,6 GB de repositorio) y arranque rápido.
- Evaluación de técnicas de cuantización: el repositorio incluye métricas de perplejidad, KLD y coincidencia top-1 que lo convierten en un caso de estudio reproducible para investigar cómo afecta la cuantización a arquitecturas MoE con pocos parámetros activos.
- Generación de texto en entornos con restricciones de privacidad: al ejecutarse íntegramente en local con llama.cpp, no requiere enviar datos a servicios externos, lo que encaja en escenarios de procesamiento de texto confidencial en inglés.
- Educación y experimentación con arquitecturas MoE: su tamaño reducido (383 M totales, 75 M activos) permite inspeccionar el comportamiento de un enrutador de 24 expertos en hardware modesto.
- Integración en aplicaciones de línea de comandos: el modo conversacional de `llama-cli -cnv` y la creación de un Modelfile para Ollama facilitan incrustar el modelo en scripts y herramientas de terminal para tareas de texto cortas en inglés.

## Benchmarks y rendimiento

Evaluación con `llama-perplexity` sobre 8 chunks (`n_ctx=512`, 4.096 tokens) frente a la línea base F16:

| Cuantizacion | Tamano del tensor | BPW | Perplejidad media | KLD media | Coincidencia top-1 | Coincidencia greedy | Recomendacion |
|---|---:|---:|---:|---:|---:|---:|---|
| F16 (base) | 731,79 MiB | 16,01 | 13,44 | 0,00000 | 100,00 % | 6/6 | Referencia |
| Q8_0 | 389,19 MiB | 8,51 | 13,88 (+3,24 %) | 0,01923 | 94,90 % | 5/6 | Primera opción (mejor calidad/tamano) |
| Q4_K_M | 226,73 MiB | 4,96 | 14,38 (+6,99 %) | 0,16079 | 83,87 % | 3/6 | Alternativa (menor tamano / mayor velocidad) |

El autor señala que Q8_0 evita la divergencia KL aproximadamente 8,4 veces mayor y la deriva de token top-1 de en torno al 16 % observada en 4 bits sobre este MoE de 75 M de parámetros activos. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: unos 389 MiB de pesos en Q8_0 y 227 MiB en Q4_K_M, más la memoria de contexto y overhead de llama.cpp (del orden de unos cientos de MiB adicionales según la ventana configurada).
- GPU recomendadas: cualquier GPU consumer moderna sirve; no se requieren A100 ni H100. El modelo cabe holgadamente en RTX 3060, RTX 4060, RTX 4090 o incluso en iGPU con memoria unificada.
- Cabe en GPU consumer: sí, en prácticamente todas, y también en CPU.
- Opciones de despliegue: llama.cpp (`llama-cli -m ... -cnv`) y Ollama (`ollama create tinybrainbot-q8 -f Modelfile.Q8_0`). No se documenta soporte para vLLM ni TGI.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TinyBrainBot-360M-A75M-v6-Chat-GGUF | 383,4 M / ~75 M | No disponible | PPL 13,88 en Q8_0 (F16: 13,44) | Apache 2.0 | GGUF en Hugging Face |
| Modelo base `nkthebass/tinybrainbot-360m-a75m-v6-chat` | 383,4 M / ~75 M | No disponible | PPL 13,44 en F16 | Apache 2.0 (según esta ficha) | Pesos originales en Hugging Face |
| Alternativas de la misma categoría (MoE < 1 B) | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de benchmarks de modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al ser un modelo entrenado en inglés y de tamaño reducido, es esperable un sesgo hacia el inglés y una cobertura limitada de dominios.
- Riesgo de alucinación: alto en modelos de este tamaño; el autor recomienda repeat penalty de 1,15 y `repeat_last_n` de 256 para evitar bucles de párrafo, lo que sugiere tendencia a la repetición sin ajuste.
- Limitaciones de contexto o idioma: solo inglés; no se publica la longitud de contexto nativa y los benchmarks se hicieron con `n_ctx=512`.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base original antes de producción.
- Caveats para producción: la cuantización Q4_K_M degrada notablemente la fidelidad respecto a F16 (KLD 0,16079 frente a 0,01923 en Q8_0); se recomienda Q8_0 si la calidad importa. El modelo está etiquetado como compatible con endpoints, pero no hay datos de latencia ni throughput. El repositorio es el primer trabajo del autor, sin historial de mantenimiento.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Cloak121210/TinyBrainBot-360M-A75M-v6-Chat-GGUF
- Modelo base: https://huggingface.co/nkthebass/tinybrainbot-360m-a75m-v6-chat
