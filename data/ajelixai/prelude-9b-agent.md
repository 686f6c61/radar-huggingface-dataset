# AjelixAI/prelude-9b-agent

## Resumen

Prelude-9B-Agent es un modelo de lenguaje denso de 9.090 millones de parámetros (9,09B) desarrollado por Ajelix, obtenido mediante fine-tuning de `openeurollm/prelude-base`, un modelo de arquitectura Qwen3 densa. Está publicado bajo licencia Apache 2.0 y orientado a tareas de razonamiento, generación de código y function calling estructurado.

Su rasgo diferencial es el modo dual de inferencia: permite activar o desactivar el razonamiento paso a paso por petición mediante `enable_thinking=True/False`, de forma que el mismo modelo puede usarse tanto para tareas que requieren cadena de pensamiento como para respuestas directas de baja latencia. Soporta una ventana de contexto verificada de 65.536 tokens (64K), con RoPE nativo hasta 262.144 tokens, y un formato de llamada a herramientas basado en etiquetas `tool_call` en JSON compatible con el parser `qwen3_json` de vLLM.

Es relevante porque combina un tamaño de 9B —desplegable en una única GPU profesional o en GPUs de consumo con cuantización— con un rendimiento en MMLU de 70,40% (5-shot) y un 90,22% en BFCL v3, superando en varios benchmarks a alternativas de tamaño similar como Granite-3.3-8B-Instruct y EuroLLM-9B-Instruct. El modelo está etiquetado únicamente para inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (arquitectura Qwen3) |
| Parametros totales | 9.093.567.488 (9,09B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 65.536 tokens verificados; 262.144 tokens con RoPE nativo |
| Tipos de cuantizacion | BF16 (safetensors); GGUF Q4_K_M, Q6_K y Q8_0 en repo separado |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16, ~17 GiB); GGUF en `AjelixAI/prelude-9b-agent-GGUF` |

## Arquitectura y entrenamiento

El modelo parte de `openeurollm/prelude-base`, un transformer denso de arquitectura Qwen3 con 9,09B de parámetros. Sobre esa base, Ajelix realiza un fine-tuning orientado a agentes, razonamiento, código y llamada a funciones, manteniendo la licencia Apache 2.0. No se detalla en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO.

La innovación técnica destacable es el control de razonamiento por petición: mediante `chat_template_kwargs={"enable_thinking": True | False}` se alterna entre un modo de razonamiento con etiquetas think y un modo directo sin cadena de pensamiento explícita. El formato de tool calling es `<tool_call>{"name": ..., "arguments": {...}}</tool_call>` en estilo `qwen3_json`, con parser de razonamiento `qwen3` en vLLM. El autor documenta que la decodificación voraz (`temperature=0.0`) en modo razonamiento provoca bucles repetitivos en las etiquetas think, y recomienda muestreo con `temperature=0.6, top_p=0.95, top_k=20, presence_penalty=0.3`, lo que elevó el cierre limpio de las etiquetas think del 79,7% al 92,3% en MMLU-Pro con presupuesto de 8K.

## Capacidades

- Generación de texto y razonamiento paso a paso en modo `enable_thinking=True`, con presupuesto de tokens configurable (4.096–8.192 recomendados).
- Modo directo (`enable_thinking=False`) para respuestas de baja latencia, extracción de JSON y enrutamiento de herramientas en un solo paso.
- Function calling estructurado con formato JSON `qwen3_json`, evaluado en BFCL v3 con un 90,22% combinado.
- Generación de código: HumanEval 74,4% y MBPP 75,9% (pass@1 greedy, EvalPlus).
- Razonamiento matemático: GSM8K 90,98%, MATH-500 69,40%, AIME 2024 10,00%.
- Capacidades de agente y razonamiento multi-paso, con planificación multi-turno en modo razonamiento.
- Ventana de contexto larga de 64K verificada con 100% en Needle-in-a-Haystack (8K–60K, tres profundidades).
- Capacidades multilingües: limitadas al inglés según la model card.
- No se documentan capacidades de visión ni audio.

## Casos de uso

- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con hasta 64K tokens de contexto, manteniendo el histórico completo de la conversación sin truncar, y alternando a modo directo para respuestas rápidas cuando no se requiere razonamiento.
- Enrutamiento de herramientas en agentes: con `enable_thinking=False` y el formato `tool_call` JSON, puede decidir qué función invocar en un solo paso con baja latencia, integrándose en orquestadores de agentes que necesitan selección rápida de herramientas.
- Generación de código en producción: con HumanEval de 74,4% y soporte de tool calling, puede integrarse en pipelines de CI/CD para generar parches, tests o documentación, y llamar a herramientas externas como linters o ejecutores de tests.
- Asistencia en depuración y planificación multi-paso: en modo razonamiento con presupuesto de 4.096–8.192 tokens, puede analizar trazas de error, proponer hipótesis y construir planes de corrección encadenados.
- Extracción estructurada de datos: en modo directo con `temperature=0.2` y `max_tokens` de 1.024–2.048, puede convertir texto no estructurado en JSON validable, adecuado para pipelines ETL.
- Resolución de problemas matemáticos y STEM: con GSM8K de 90,98% y MATH-500 de 69,40%, es adecuado para tutores automáticos o generación de soluciones paso a paso en dominios cuantitativos.
- Recuperación sobre documentos largos: con 100% en Needle-in-a-Haystack hasta 60K, puede usarse en sistemas RAG que requieran razonar sobre contratos, informes o bases de código extensas dentro de una sola ventana.

## Benchmarks y rendimiento

Evaluación controlada en el mismo hardware (4× RTX PRO 6000, BF16), con `lm-evaluation-harness` para MMLU 5-shot y vLLM con `temperature=0.6, top_p=0.95, top_k=20, presence_penalty=0.3`:

| Benchmark | Protocolo | Prelude-9B-Agent (9,1B) | Granite-3.3-8B-Instruct (8B) | EuroLLM-9B-Instruct (9B) | prelude-base (9,1B) |
|---|---|---|---|---|---|
| MMLU | 5-shot LL | 70,40% | 65,07% | 58,54% | 68,89% |
| MMLU-Pro | CoT (994 estratificado, T=0.6) | 61,97% | 43,66% | — | — |
| GSM8K | Full 1.319 (T=0.6) | 90,98% | 87,57% | — | — |
| MATH-500 | Full 500 (T=0.6) | 69,40% | 62,40% | — | — |
| SuperGPQA | 494 estratificado, 10 opciones | 30,97% | 24,29% | — | — |
| AIME 2024 | Full 30 (T=0.6) | 10,00% | 16,67% | — | — |
| IFEval | Full 541 (inst-loose) | 75,18% (Think) / 73,86% (Direct) | 83,57% | — | — |

Código, function calling y recuperación en contexto largo:

| Benchmark | Split / Protocolo | Puntuación |
|---|---|---|
| HumanEval / HumanEval+ | EvalPlus greedy pass@1 (164 problemas) | 74,4% / 66,5% |
| MBPP / MBPP+ | EvalPlus greedy pass@1 (378 problemas) | 75,9% / 63,8% |
| BFCL v3 (900 tests) | Combined Simple + Multiple + Irrelevance | 90,22% (812/900) |
| BFCL v3 Non-Live | Simple / Multiple / Irrelevance (150 cada uno) | 98,0% / 94,0% / 77,3% |
| BFCL v3 Live | Simple / Multiple / Irrelevance (150 cada uno) | 89,3% / 94,0% / 88,7% |
| Needle-in-a-Haystack 64K | 8K, 16K, 32K, 48K, 60K × 3 profundidades | 100,0% (15/15) |
| HellaSwag / ARC-Challenge | lm-eval 0-shot acc_norm | 79,32% / 57,59% |

## Requisitos de hardware

- VRAM estimada en BF16: ~17 GiB de pesos, más KV cache; con 64K de contexto se recomienda una GPU de 48–80 GB para margen suficiente.
- Cuantización GGUF: Q4_K_M aproximadamente 5,5–6 GB, Q6_K alrededor de 7,5–8 GB y Q8_0 cerca de 10 GB, aptas para GPUs de consumo como RTX 4090 (24 GB) o RTX 3090.
- GPU recomendadas: RTX PRO 6000, A100 40/80 GB o H100 para BF16 con contexto largo; RTX 4090/3090 para cuantizaciones GGUF y contextos moderados.
- Cabe en GPU de consumo: sí, en RTX 4090, RTX 3090 y GPUs con 16–24 GB usando cuantización Q4_K_M o Q6_K.
- Opciones de despliegue: vLLM (recomendado por el autor, con `--tool-call-parser qwen3_json`, `--reasoning-parser qwen3`, `--enable-prefix-caching` y `--max-model-len 65536`), llama.cpp y Ollama mediante los GGUF, y TGI por compatibilidad con `text-generation-inference` declarada en los tags.
- Latencia y throughput: no se han publicado medidas concretas de latencia o tokens por segundo en la información disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | MMLU | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Prelude-9B-Agent | 9,09B | 64K verificado (262K RoPE nativo) | 70,40% | Apache 2.0 | Hugging Face (safetensors y GGUF) |
| Granite-3.3-8B-Instruct | 8B | no disponible en la información | 65,07% | no disponible en la información | Hugging Face |
| EuroLLM-9B-Instruct | 9B | no disponible en la información | 58,54% | no disponible en la información | Hugging Face |
| prelude-base | 9,09B | no disponible en la información | 68,89% | Apache 2.0 (modelo base) | Hugging Face |

## Limitaciones y advertencias

- El modelo está etiquetado exclusivamente para inglés; no hay evidencia de rendimiento multilingüe.
- Riesgo de alucinación no cuantificado en la información disponible; como todo modelo de 9B, conviene validar salidas en dominios sensibles.
- En modo razonamiento con decodificación voraz (`temperature=0.0`) se producen bucles repetitivos en las etiquetas think; es obligatorio usar muestreo recomendado.
- IFEval por debajo de Granite-3.3-8B-Instruct (75,18% frente a 83,57%), lo que sugiere menor adherencia a instrucciones complejas.
- AIME 2024 con 10,00% frente al 16,67% de Granite-3.3-8B-Instruct: rendimiento inferior en matemáticas de competición de alto nivel.
- El contexto verificado es de 64K; aunque el RoPE nativo llega a 262K, no hay evaluación publicada a esa longitud.
- Licencia Apache 2.0 permite uso comercial, pero al derivar de `openeurollm/prelude-base` conviene revisar las condiciones del modelo base.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que la validación comunitaria es inexistente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AjelixAI/prelude-9b-agent
- Cuantizaciones GGUF: https://huggingface.co/AjelixAI/prelude-9b-agent-GGUF
- Modelo base: https://huggingface.co/openeurollm/prelude-base
- Sitio del autor: https://ajelix.com
