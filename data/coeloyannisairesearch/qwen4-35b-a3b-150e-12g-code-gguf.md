# Coeloyannisairesearch/Qwen4-35B-A3B-150E-12G-Code-GGUF

## Resumen

Qwen4-35B-A3B-150E-12G-Code-GGUF es una cuantización GGUF personalizada del modelo MoE Qwen4-35B-A3B de Qwen, publicada por el usuario Coeloyannisairesearch. Se trata de un build orientado a programación que conserva 150 de los 256 expertos enrutados por capa (8 activos por token) y la capa MTP de borrador integrada, con el objetivo de ejecutarse en torno a 12 GiB de memoria con una ventana de contexto de 65.536 tokens en un Mac Apple Silicon de 24 GB.

El modelo base es Qwen4-35B-A3B (licencia Apache 2.0), del que este GGUF deriva a través de una cuantización UD-Q2_K_XL de Unsloth. La propuesta del autor es un compromiso explícito: mejora el rendimiento en tareas de programación difíciles frente a alternativas de memoria similar, a costa de una velocidad de generación aproximadamente un 15 % menor y de un conocimiento general claramente inferior.

Es relevante porque demuestra una técnica de compresión selectiva de expertos en modelos MoE (poda de expertos enrutados) que permite desplegar un modelo de decenas de miles de millones de parámetros en hardware de consumo, manteniendo contexto largo mediante el desplazamiento de la tabla de embeddings n-gram por capa a CPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts) tipo transformer, con capa MTP de borrador integrada |
| Parametros totales | 42.696.456.064 (según metadatos del Hub; el autor indica que incluye la tabla de embeddings n-gram por capa) |
| Parametros activos | 3B (etiqueta A3B); 8 expertos activos por token de los 150 retenidos |
| Longitud de contexto | 65.536 tokens (medido con caché de contexto de 8 bits) |
| Tipos de cuantizacion | GGUF; derivado de UD-Q2_K_XL (Unsloth), con caché K/V q8_0 en la configuración de referencia |
| Idiomas soportados | Inglés y multilingüe (según etiquetas del repo) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (archivo único, 21.963.698.336 bytes) |

## Arquitectura y entrenamiento

El modelo es una variante podada del MoE Qwen4-35B-A3B. En lugar de los 256 expertos enrutados por capa del modelo original, este build retiene 150 expertos por capa con 8 activos por token, lo que reduce el peso en disco y en memoria. Incluye además la capa MTP (multi-token prediction) de borrador integrada, que permite decodificación especulativa dentro de llama.cpp. La mayor parte del tamaño del archivo (unos 22 GB en disco) corresponde a la tabla de embeddings n-gram por capa, que el autor recomienda mantener en el lado de CPU y leer de disco según sea necesario mediante `-ot per_layer_token_embd=CPU`.

El autor no documenta un entrenamiento propio: el modelo deriva de una cuantización de terceros (UD-Q2_K_XL de Unsloth) del Qwen4-35B-A3B original, y algunos metadatos se heredan de ella. No se dispone de información sobre datos de entrenamiento, número de tokens, composición del dataset ni si hubo RLHF o DPO en el modelo base. La innovación técnica destacable es la poda selectiva de expertos enrutados combinada con el desplazamiento de la tabla de embeddings n-gram a CPU para reducir la huella de memoria en inferencia.

## Capacidades

- Generación de texto y conversación multi-turno (pipeline text-generation, etiqueta conversational).
- Programación: especialización declarada en código; el autor reporta 99/160 en tareas de programación difíciles y 142/164 en HumanEval+.
- Razonamiento con modo thinking: soporta `--reasoning on` y `--reasoning-budget` en llama.cpp (etiquetas think).
- Tool calling / function calling: evaluado con 400 casos paralelos, con 332/400 de acierto.
- Capacidades multilingües según las etiquetas del repo (inglés y multilingüe).
- Compatible con endpoints (etiqueta endpoints_compatible) y con el formato de plantilla Jinja (`--jinja`).
- Decodificación especulativa mediante la capa MTP de borrador integrada.
- No se documentan capacidades de visión ni de audio.

## Casos de uso

- Asistente de programación local en estación de trabajo: el modelo puede ejecutarse en un Mac Apple Silicon de 24 GB con 65.536 tokens de contexto, adecuado para editar repositorios grandes y mantener el contexto de varios archivos en una misma sesión.
- Generación y reparación de código en pipelines de CI/CD: con soporte de tool calling y plantilla Jinja, puede integrarse en flujos automatizados de revisión de código o generación de parches donde la memoria disponible es limitada.
- Agentes de código multi-paso: la combinación de tool calling, modo thinking con presupuesto de 2.048 tokens y contexto largo permite encadenar pasos de razonamiento y llamadas a herramientas en tareas de refactorización.
- Evaluación y benchmarking de cuantizaciones: el autor publica un arnés reproducible (llama.cpp b13002, temperatura 1.0, top-p 0.95, top-k 20) útil para comparar builds de MoE podados.
- Prototipado de asistentes de autocompletado de código en entornos con GPU consumer: al caber en torno a 12 GiB, es viable en tarjetas de 16-24 GB o en Apple Silicon.
- Despliegue en servidor con llama-server: la configuración documentada permite servir el modelo con caché de contexto de 8 bits y presupuesto de razonamiento acotado, útil para entornos de desarrollo internos.
- No es adecuado para tareas que requieran conocimiento factual amplio: el propio autor recomienda otro build para eso.

## Benchmarks y rendimiento

Datos publicados por el autor (llama.cpp b13002, Apple M5 24 GB, presupuesto de thinking de 2.048 tokens, caché de contexto de 8 bits, temperatura 1.0, top-p 0.95, top-k 20):

| Metrica | Este build | UD-IQ1_M (stock, memoria similar) | Qwen4-35B-A3B-192E-11G-GGUF (release anterior) |
|---|---|---|---|
| Memoria a 65.536 de contexto | 12.010 MiB | 12.196 MiB | 10.957 MiB |
| Velocidad (tokens/s, generación) | 37,4 | 44,2 | 41,4 |
| Programación difícil, 80 tareas × 2 semillas | 99 / 160 | 78 / 160 | 75 / 160 |
| Tareas de programación difícil resueltas al menos una vez (de 80) | 64 | 46 | 46 |
| Tool calls, 400 casos paralelos, 1 semilla | 332 / 400 | 342 / 400 | 341 / 400 |
| HumanEval+ (164), contexto 32.768 | 142 / 164 | — | 141 / 164 |
| MMLU-Pro (60 preguntas), contexto 32.768 | 36 / 60 | 50 / 60 | 44 / 60 |

El autor reporta que la mejora en programación difícil frente a UD-IQ1_M es de +21 de 160 (intervalo bootstrap del 95 % de +7 a +35, p = 0,007 con test exacto de sign-flip) y frente al release anterior de +24 de 160 (intervalo +10 a +38, p = 0,002). En tool calls la diferencia de -10 sobre 400 no es concluyente (p = 0,27) y el autor indica que no se demuestra equivalencia. En MMLU-Pro el modelo es claramente inferior (36 frente a 50 de UD-IQ1_M). El autor advierte que los resultados provienen de un único arnés, una única máquina y un único conjunto de preguntas por fila, sin holdout congelado.

## Requisitos de hardware

- VRAM/memoria estimada: en torno a 12 GiB (12.010 MiB medidos) con contexto de 65.536 tokens, caché K/V q8_0 y la tabla de embeddings n-gram en CPU.
- GPU recomendadas: no se especifican; el autor midió en un Apple M5 de 24 GB. Por huella de memoria, encaja en tarjetas consumer de 16-24 GB (por ejemplo, RTX 4090) si se mantiene la tabla de embeddings en CPU y se usa offload parcial.
- Cabe en GPU consumer: sí, en el rango de 16-24 GB, con la configuración de offload indicada.
- Opciones de despliegue: llama.cpp / llama-server (configuración documentada con `-c 65536 -ctk q8_0 -ctv q8_0 -ot per_layer_token_embd=CPU --jinja --reasoning on --reasoning-budget 2048`); el autor menciona además `--load-mode mmap --lazy-mode on --cache-ram 0 -np 1` para las mediciones. No hay datos de vLLM, TGI ni Ollama.
- Latencia y throughput estimados: 37,4 tokens/s de generación en Apple M5 24 GB, aproximadamente un 15 % más lento que UD-IQ1_M (44,2 tokens/s).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Memoria (65.536 ctx) | Programación difícil | MMLU-Pro | Licencia |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B-150E-12G-Code-GGUF | 42,7B totales / 3B activos (150 de 256 expertos) | 65.536 | 12.010 MiB | 99 / 160 | 36 / 60 | Apache 2.0 |
| UD-IQ1_M (Qwen4-35B-A3B stock) | MoE base, 256 expertos | no disponible en la información | 12.196 MiB | 78 / 160 | 50 / 60 | Apache 2.0 |
| Qwen4-35B-A3B-192E-11G-GGUF | 192 de 256 expertos, 8 activos | 65.536 | 10.957 MiB | 75 / 160 | 44 / 60 | Apache 2.0 |

Los tres builds comparten modelo base y licencia; la diferencia está en el número de expertos retenidos, la memoria y el equilibrio entre programación y conocimiento general. El build de 150 expertos gana en programación difícil y pierde claramente en MMLU-Pro y algo de velocidad.

## Limitaciones y advertencias

- Conocimiento general degradado: 36/60 en MMLU-Pro frente a 50/60 del build stock; el autor recomienda otro build si se necesita recuerdo factual amplio.
- Velocidad inferior: aproximadamente un 15 % más lento que UD-IQ1_M.
- Tool calling: la evaluación no demuestra equivalencia con el build stock (diferencia de 10 casos sobre 400, p = 0,27).
- Riesgo de alucinación: no se han publicado tasas de alucinación; la poda de expertos y el conocimiento general reducido pueden aumentar el riesgo en dominios factuales.
- Metadatos heredados: el recuento de parámetros y la etiqueta de tamaño "256x23B" se leen de metadatos heredados y de la tabla de embeddings n-gram, no reflejan exactamente los expertos retenidos.
- Evaluación limitada: un único arnés, una única máquina y un único conjunto de preguntas por fila, sin holdout congelado.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen4-35B-A3B.
- Requiere configuración específica de llama.cpp (offload de la tabla de embeddings a CPU) para mantenerse cerca de 12 GiB; sin ella la huella de memoria crece.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay validación comunitaria independiente.

## Enlaces

- Hugging Face: https://huggingface.co/Coeloyannisairesearch/Qwen4-35B-A3B-150E-12G-Code-GGUF
- Release anterior: https://huggingface.co/Coeloyannisairesearch/Qwen4-35B-A3B-192E-11G-GGUF
- Modelo base: Qwen/Qwen4-35B-A3B (referenciado en los metadatos; no se proporciona URL directa en la información disponible)
