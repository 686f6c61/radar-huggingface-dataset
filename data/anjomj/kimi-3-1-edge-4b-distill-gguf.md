# anjomj/Kimi-3.1-Edge-4B-Distill-GGUF

## Resumen

Kimi 3.1 Edge 4B es un modelo de lenguaje de 4.020 millones de parámetros (denso) desarrollado por el usuario anjomj como destilación de trazas de razonamiento de Kimi-K3.1-Pro (un MoE de 2,78 billones de parámetros de Moonshot AI) sobre la arquitectura base Qwen/Qwen3-4B. El objetivo es trasladar el razonamiento estructurado en cadena de pensamiento (etiquetas think) a un modelo compacto capaz de ejecutarse en portátiles con CPU de 12 GB, GPUs de consumo o espacios ZeroGPU gratuitos sin depender de APIs en la nube.

El modelo se distribuye principalmente en formato GGUF cuantizado (con bloques como IQ4_XS de 2,11 GiB) y también incluye un adaptador DoRA en bfloat16 de 256 MiB. Soporta una ventana de contexto nativa de 40.960 tokens, extensible a 131.072 tokens mediante escalado YaRN, y está orientado a tareas de matemáticas, programación y razonamiento conversacional. Su licencia Apache 2.0 y su enfoque en inferencia local lo hacen relevante para desarrolladores que necesitan un modelo pequeño con capacidades de razonamiento sin costes de infraestructura.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (base Qwen3-4B, ajuste fino con DoRA) |
| Parametros totales | 4,02 B (denso) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 40.960 tokens nativos; 131.072 tokens con YaRN (factor 3,2×) |
| Tipos de cuantizacion | GGUF (IQ4_XS, q4_0 KV cache, q6_K en token_embd y output.weight); adaptador en bfloat16 |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF y safetensors (adaptador DoRA) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-4B como estudiante denso de 4,02 B parámetros y se entrena mediante destilación de conocimiento a partir de trazas generadas por Kimi-K3.1-Pro (MoE de 2,78 T) y Kimi-K3. Se emplean técnicas de ajuste fino eficiente: DoRA (r=32, alpha=64) en 252 módulos, con fusión en FP32 y una mezcla de pesos (weight soup) de 0,95 del modelo destilado y 0,05 del Qwen3-4B base para mitigar el olvido catastrófico. También se menciona el uso de rsLoRA y NEFTune.

Los datos de entrenamiento provienen de varios conjuntos: greghavens/kimi-k3-coding-and-debugging-traces, beyoru/kimi-k3-distillation, AJ-Gonzalez/coder-kimi-k3.1-pro-lfm3 y bbbbteageuf66/kimi-k31-pro-distill-gsm8k. Se aplicó rechazo de muestras y deduplicación en las trazas de razonamiento. La cuantización GGUF utiliza una matriz de importancia (imatrix) calibrada con 24 fragmentos de Kimi-K3.1 (12.288 tokens) y bloqueos de precisión q6_K en los pesos de embedding y salida para preservar la fidelidad matemática. No se detalla el número total de tokens de entrenamiento ni la composición exacta del dataset.

## Capacidades

- Generación de texto con razonamiento paso a paso estructurado mediante etiquetas think (100 % de cumplimiento declarado).
- Razonamiento matemático (GSM8K) y resolución de problemas.
- Programación y depuración de código (según los datasets de trazas de codificación).
- Conversación multi-turno con ventana de contexto larga (40K nativo, 128K con YaRN).
- Capacidad de seguir instrucciones y mantener fluidez general gracias a la mezcla con el modelo base.
- No se menciona soporte explícito de tool calling, function calling, agentes, visión, audio ni otras modalidades.

## Casos de uso

- Razonamiento matemático en local: el modelo puede resolver problemas de aritmética y álgebra paso a paso en un portátil sin GPU, gracias a su cuantización IQ4_XS de 2,11 GiB y a su entrenamiento específico en trazas GSM8K; es adecuado para entornos educativos o de análisis sin conexión.
- Asistente de programación offline: con 40K tokens de contexto nativo, puede mantener conversaciones largas sobre un repositorio de código y generar explicaciones o parches, ejecutándose en CPU con llama.cpp u Ollama.
- Generación de documentación técnica: el modelo produce respuestas finales limpias tras un bloque de razonamiento interno, lo que permite separar el borrador del resultado final en pipelines de documentación automatizada.
- Chat conversacional en el navegador: el adaptador bfloat16 de 256 MiB se puede cargar en espacios ZeroGPU gratuitos de Hugging Face, ofreciendo una demo interactiva sin coste de API.
- Análisis de textos largos en el borde: con la extensión YaRN a 128K tokens, puede resumir o extraer información de documentos extensos en dispositivos con 12 GB de RAM.
- Prototipado de agentes de razonamiento: aunque no se declara soporte de tool calling, su formato de cadena de pensamiento permite integrarlo en bucles de razonamiento multi-paso controlados por el desarrollador.
- Evaluación de destilación: investigadores pueden usar el adaptador DoRA para estudiar cómo se transfieren capacidades de un MoE de 2,78 T a un modelo denso de 4 B.

## Benchmarks y rendimiento

| Benchmark | Métrica | Valor | Notas |
|---|---|---|---|
| GSM8K Held-Out Slice (10 items) | Accuracy (%) | 90,0 | Evaluación local con llama.cpp b13098; no verificado |
| GSM8K Held-Out Slice (10 items) | Cumplimiento de etiquetas think (%) | 100,0 | No verificado |
| Distillation Validation Split (290 traces) | Mean Token Accuracy (%) | 85,68 | Telemetría del checkpoint DoRA paso 400; no verificado |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: ~2,11 GiB con cuantización IQ4_XS; ~2,33 GiB en otras variantes GGUF de 4 bits; el adaptador bfloat16 requiere ~256 MiB adicionales sobre el modelo base Qwen3-4B.
- GPU recomendadas: cualquier GPU de consumo con al menos 4 GB de VRAM (por ejemplo, RTX 3050, RTX 4060) para el GGUF cuantizado; para el adaptador en bfloat16 se necesita una GPU con ~8 GB o más (RTX 3060, RTX 4070) junto al modelo base.
- Cabe en GPU de consumo: sí, en tarjetas con 4 GB o más usando GGUF; también en CPU de portátiles de 12 GB de RAM.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-inference (mencionado en tags), y espacios ZeroGPU de Hugging Face.
- Latencia y throughput estimados: en un Intel Core i5-1035G1 de 15 W sin GPU discreta se reportan 7,6–8,53 tokens/s de generación y hasta 66,4 tokens/s de procesamiento de prompt. No se proporcionan cifras para GPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Kimi 3.1 Edge 4B | 4,02 B denso | 40K nativo / 128K YaRN | Apache 2.0 | GGUF y adaptador DoRA en HF | Destilado de Kimi-K3.1-Pro sobre Qwen3-4B |
| Qwen3-4B (base) | 4 B denso | 32K nativo (según versión) | Apache 2.0 | HF, GGUF, Ollama | Modelo base sin destilación de razonamiento Kimi |
| DeepSeek-R1-Distill-Qwen-1.5B | 1,5 B denso | 32K | MIT | HF, GGUF | Destilación de razonamiento de DeepSeek-R1, menor tamaño |
| Llama 3.2 3B Instruct | 3 B denso | 128K | Llama 3.2 Community License | HF, GGUF | No especializado en cadenas de pensamiento explícitas |

No se dispone de comparativas de rendimiento verificadas frente a estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Solo soporta inglés; no se declara capacidad multilingüe.
- Los resultados de benchmarks son declarados por el autor y no están verificados; la evaluación GSM8K se realizó sobre solo 10 ítems, lo que limita su significancia estadística.
- Riesgo de alucinación inherente a modelos de 4 B, especialmente en tareas fuera de matemáticas y código.
- No se declara soporte de tool calling ni de agentes, por lo que su uso en pipelines que requieran integración con herramientas externas debe implementarse manualmente.
- La ventana de 128K depende de escalado YaRN y de cuantización de KV cache (q4_0); el rendimiento puede degradarse en contextos muy largos.
- Aunque la licencia es Apache 2.0, el modelo base Qwen3-4B también es Apache 2.0, pero las trazas de destilación provienen de Kimi-K3.1-Pro cuyos términos de uso no se detallan; conviene revisar posibles restricciones derivadas del profesor.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta, lo que indica una validación comunitaria muy limitada.
- La fusión de pesos con un 5 % del modelo base puede diluir parte de las capacidades de razonamiento destiladas.

## Enlaces

- Hugging Face: https://huggingface.co/anjomj/Kimi-3.1-Edge-4B-Distill-GGUF
- Demo ZeroGPU: https://huggingface.co/spaces/anjomj/Kimi-3.1-Edge-4B-Chat
- Resultados de evaluación: https://huggingface.co/anjomj/Kimi-3.1-Edge-4B-Distill-GGUF/blob/main/eval_results.json
- Informe de curación: https://huggingface.co/anjomj/Kimi-3.1-Edge-4B-Distill-GGUF/blob/main/curation_report.json
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
