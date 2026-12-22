# ggufvault/SmolLM3-3B-Base-GGUF

## Resumen

SmolLM3-3B-Base-GGUF es la versión cuantizada en formato GGUF del modelo base HuggingFaceTB/SmolLM3-3B-Base, publicada por el usuario ggufvault. Se trata de un modelo de lenguaje de 3.075.098.624 parámetros (aproximadamente 3,08B) con arquitectura SmolLM3ForCausalLM, orientado a generación de texto y diseñado para despliegue local en entornos con recursos limitados mediante llama.cpp, Ollama, LM Studio, Jan y Open WebUI.

El modelo base emplea una ventana de contexto de 65.536 tokens y está entrenado para ocho idiomas (inglés, francés, español, italiano, portugués, chino, árabe y ruso). Esta versión GGUF ofrece cuantizaciones estáticas K-Quant (Q8_0, Q6_K, Q5_K_M y Q4_K_M), lo que permite reducir el tamaño de los pesos y ejecutar el modelo en GPUs de consumo o incluso en CPU, manteniendo un equilibrio razonable entre calidad y huella de memoria.

Su relevancia radica en que democratiza el acceso a un modelo de 3B con contexto largo (64K) y licencia Apache 2.0, facilitando su integración en aplicaciones locales, prototipos y pipelines de generación de texto sin depender de infraestructura en la nube. La versión cuantizada incluye además calibración multi-dominio (chat, tool calling, código y razonamiento matemático) para preservar el rendimiento tras la cuantización.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SmolLM3ForCausalLM (transformer decoder-only) |
| Parametros totales | 3.075.098.624 (aproximadamente 3,08B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 65.536 tokens (64K) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (K-Quant estáticas); IQ4_NL, IQ4_XS, IQ3_M en repositorio i1-GGUF separado |
| Idiomas soportados | en, fr, es, it, pt, zh, ar, ru |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (también etiquetado con transformers.js y ONNX en los tags) |

## Arquitectura y entrenamiento

El modelo base SmolLM3-3B-Base emplea una arquitectura transformer decoder-only (SmolLM3ForCausalLM) con 3,08B de parámetros y una ventana de contexto máxima de 65.536 tokens. La versión GGUF aquí presentada es una conversión estática mediante K-Quant de llama.cpp, que comprime los pesos originales en safetensors a formatos GGUF optimizados para inferencia local.

La calibración para la cuantización utiliza el corpus "bartowski_v6" en su variante GGUFVault v6 Hybrid, compuesto por Bartowski calibration_datav5.txt, teknium/OpenHermes-2.5, openai/gsm8k e iamtarun/python_code_instructions_18k_alpaca. Esta mezcla estratificada combina chat multi-turno, function/tool calling, razonamiento matemático con cadena de pensamiento y fragmentos de código, con el objetivo de preservar el rendimiento en esos dominios tras la cuantización. No se dispone de información detallada sobre el número de tokens de entrenamiento del modelo base ni sobre si se aplicaron técnicas de RLHF o DPO en esta versión cuantizada.

## Capacidades

- Generación de texto autoregresiva en ocho idiomas (inglés, francés, español, italiano, portugués, chino, árabe y ruso).
- Razonamiento y sentido común, con resultados destacados en HellaSwag (76,15), ARC-CF (65,61) y PIQA (78,89) en el modelo base.
- Conocimiento general y comprensión, con MMLU-CF de 44,13 y MMLU Pro MCF de 32,70 en el modelo base.
- Matemáticas y código: GSM8k 5-shot de 67,63, MATH 4-shot de 46,10, HumanEval+ de 30,48 y MBPP+ de 52,91 en el modelo base.
- Contexto largo: Ruler 32k de 76,35, Ruler 64k de 67,85 y Ruler 128k de 61,03 en el modelo base.
- Capacidad multilingüe evaluada en francés, español, alemán, italiano y portugués con métricas MLMM Hellaswag, Belebele, Global MMLU y Flores-200.
- Soporte de tool calling y function calling implícito en la calibración (OpenHermes-2.5), aunque no se detalla en la model card si el modelo base está específicamente ajustado para ello.
- Compatibilidad con runtimes de inferencia local: llama.cpp, Ollama, LM Studio, Jan y Open WebUI.
- No se menciona soporte de visión, audio ni modo de razonamiento explícito (etiquetas think) en la información disponible.

## Casos de uso

- Asistente conversacional local multi-turno: el modelo puede gestionar conversaciones con hasta 65.536 tokens de contexto, lo que permite mantener historiales extensos y documentos de referencia en aplicaciones de chat offline mediante Ollama o LM Studio.
- Generación de código en entornos de desarrollo local: con HumanEval+ de 30,48 y MBPP+ de 52,91 en el modelo base, es adecuado para autocompletado y generación de fragmentos de código en IDE con integración vía llama.cpp, sin necesidad de conexión a la nube.
- Resolución de problemas matemáticos paso a paso: GSM8k 5-shot de 67,63 y MATH 4-shot de 46,10 lo hacen útil para tutores educativos o asistentes de cálculo que operan localmente en portátiles con GPU de consumo.
- Procesamiento de documentos largos en español y otros idiomas europeos: la ventana de 64K tokens y las métricas multilingües (MLMM Hellaswag español 65,85, Global MMLU español 38,51) permiten resumir, extraer información y responder preguntas sobre contratos, informes o artículos extensos.
- Prototipado de agentes con tool calling: la calibración incluye OpenHermes-2.5 y datos de function calling, por lo que el modelo puede servir como base para agentes sencillos que invocan herramientas en flujos de múltiples pasos.
- Despliegue en dispositivos con recursos limitados: las cuantizaciones Q4_K_M y Q5_K_M reducen la huella de memoria lo suficiente para ejecutar el modelo en GPUs de consumo (por ejemplo, RTX 3060 o superiores) o en CPU con llama.cpp, ideal para demos y aplicaciones embebidas.
- Generación de texto multilingüe en producción ligera: con licencia Apache 2.0 y soporte para ocho idiomas, puede integrarse en pipelines de generación de contenido, traducción asistida o atención al cliente en varios idiomas sin costes de licencia.

## Benchmarks y rendimiento

Los siguientes resultados corresponden al modelo base SmolLM3-3B-Base antes de la cuantización, según la model card del repositorio GGUF:

| Categoría | Métrica | SmolLM3-3B | Qwen2.5-3B | Llama3-3.2B | Qwen3-1.7B-Base | Qwen3-4B-Base |
|---|---|---|---|---|---|---|
| Razonamiento y sentido común | HellaSwag | 76,15 | 74,19 | 75,52 | 60,52 | 74,37 |
| | ARC-CF (media) | 65,61 | 59,81 | 58,58 | 55,88 | 62,11 |
| | Winogrande | 58,88 | 61,41 | 58,72 | 57,06 | 59,59 |
| | CommonsenseQA | 55,28 | 49,14 | 60,60 | 48,98 | 52,99 |
| Conocimiento y comprensión | MMLU-CF (media) | 44,13 | 42,93 | 41,32 | 39,11 | 47,65 |
| | MMLU Pro CF | 19,61 | 16,66 | 16,42 | 18,04 | 24,92 |
| | MMLU Pro MCF | 32,70 | 31,32 | 25,07 | 30,39 | 41,07 |
| | PIQA | 78,89 | 78,35 | 78,51 | 75,35 | 77,58 |
| | OpenBookQA | 40,60 | 40,20 | 42,00 | 36,40 | 42,40 |
| | BoolQ | 78,99 | 73,61 | 75,33 | 74,46 | 74,28 |
| Matemáticas y código | HumanEval+ | 30,48 | 34,14 | 25,00 | 43,29 | 54,87 |
| | MBPP+ | 52,91 | 52,11 | 38,88 | 59,25 | 63,75 |
| | MATH (4-shot) | 46,10 | 40,10 | 7,44 | 41,64 | 51,20 |
| | GSM8k (5-shot) | 67,63 | 70,13 | 25,92 | 65,88 | 74,14 |
| Contexto largo | Ruler 32k | 76,35 | 75,93 | 77,58 | 70,63 | 83,98 |
| | Ruler 64k | 67,85 | 64,90 | 72,93 | 57,18 | 60,29 |
| | Ruler 128k | 61,03 | 62,23 | 71,30 | 43,03 | 47,23 |

Resultados multilingües del modelo base (extracto):

| Idioma | Métrica | SmolLM3-3B | Qwen2.5-3B | Llama3.2-3B | Qwen3-1.7B-Base | Qwen3-4B-Base |
|---|---|---|---|---|---|---|
| Español | MLMM Hellaswag | 65,85 | 58,25 | 59,39 | 52,40 | 61,85 |
| | Belebele | 47,00 | 48,88 | 47,00 | 47,56 | 50,33 |
| | Global MMLU (CF) | 38,51 | 35,84 | 35,60 | 34,79 | 41,22 |
| | Flores-200 (5-shot) | 48,25 | 50,00 | 44,45 | 46,93 | 50,16 |
| Francés | MLMM Hellaswag | 63,94 | 57,47 | 57,66 | 51,26 | 61,00 |
| | Belebele | 51,00 | 51,55 | 49,22 | 49,44 | 55,00 |
| | Global MMLU (CF) | 38,37 | 34,22 | 33,71 | 34,94 | 41,80 |
| | Flores-200 (5-shot) | 62,85 | 61,38 | 62,89 | 58,68 | 65,76 |

No se han publicado resultados de benchmarks específicos para las versiones cuantizadas GGUF en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo tiene 3,08B parámetros. Con Q8_0 se requiere aproximadamente 3,3 GB de VRAM; con Q6_K alrededor de 2,6 GB; con Q5_K_M unos 2,2 GB; y con Q4_K_M aproximadamente 1,9 GB (estimaciones basadas en el tamaño de los pesos, sin contar overhead de contexto KV).
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para Q4_K_M o Q5_K_M; RTX 3060, RTX 4060, RTX 4090, A100 o H100 funcionan sin problemas. Para Q8_0 se recomienda al menos 6 GB de VRAM.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060 (12 GB), RTX 4060 (8 GB), RTX 4070 o superiores, así como en GPUs integradas con suficiente memoria compartida.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI, transformers.js (tags) y ONNX (tags). También es compatible con endpoints de Hugging Face (tag endpoints_compatible).
- Latencia y throughput estimados: no disponible en la información proporcionada. El tamaño del repositorio es de 10,2 GB, lo que incluye todas las cuantizaciones.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Rendimiento destacado (modelo base) |
|---|---|---|---|---|---|
| SmolLM3-3B-Base-GGUF (este) | 3,08B | 65.536 | Apache 2.0 | GGUF en HF, compatible con llama.cpp/Ollama | HellaSwag 76,15; GSM8k 67,63; Ruler 64k 67,85 |
| Qwen2.5-3B | 3B | no disponible en la información | no disponible en la información | no disponible en la información | HellaSwag 74,19; GSM8k 70,13; Ruler 64k 64,90 |
| Llama3.2-3B | 3B | no disponible en la información | no disponible en la información | no disponible en la información | HellaSwag 75,52; GSM8k 25,92; Ruler 64k 72,93 |
| Qwen3-4B-Base | 4B | no disponible en la información | no disponible en la información | no disponible en la información | HellaSwag 74,37; GSM8k 74,14; Ruler 32k 83,98 |

SmolLM3-3B destaca en razonamiento y sentido común (HellaSwag, ARC-CF, PIQA, BoolQ) frente a Qwen2.5-3B y Llama3.2-3B, y muestra un rendimiento sólido en contexto largo (Ruler 64k de 67,85) solo superado por Llama3.2-3B en esa métrica. En matemáticas y código, Qwen3-4B-Base y Qwen3-1.7B-Base obtienen mejores resultados en HumanEval+ y MBPP+, mientras que SmolLM3-3B es competitivo en GSM8k y MATH. La licencia Apache 2.0 y la disponibilidad en GGUF con múltiples cuantizaciones son ventajas para despliegue local.

## Limitaciones y advertencias

- Sesgos conocidos: no se detallan sesgos específicos en la información proporcionada; como modelo base entrenado con datos web, es probable que herede sesgos de género, raza y cultura, aunque no se cuantifican.
- Riesgo de alucinación: al ser un modelo base de 3B parámetros, la generación puede contener afirmaciones incorrectas o inventadas, especialmente en dominios especializados y con contexto largo.
- Limitaciones de contexto o idioma: aunque soporta 64K tokens, el rendimiento en Ruler 128k cae a 61,03 en el modelo base; los idiomas árabe, chino y ruso están listados pero no se proporcionan métricas específicas para ellos en la model card.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución, siempre que se incluya el aviso de licencia y se indique si se han realizado cambios. No se especifican restricciones adicionales.
- Caveats para producción: las cuantizaciones K-Quant pueden degradar ligeramente el rendimiento respecto al modelo base en tareas sensibles; no se han publicado benchmarks de las versiones cuantizadas. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que es una publicación reciente sin validación comunitaria extensa. La fecha de creación (2026-12-22) es posterior a la fecha actual, lo que puede indicar metadatos anómalos o programados.
- El modelo es una versión "Base" sin ajuste de instrucciones (no Instruct/Chat), por lo que no está optimizado para seguir instrucciones conversacionales directas sin un prompt adecuado o fine-tuning posterior.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/SmolLM3-3B-Base-GGUF
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM3-3B-Base
- Repositorio i1-GGUF (cuantizaciones IQ): https://huggingface.co/ggufvault/SmolLM3-3B-Base-i1-GGUF
- Perfil del autor: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Dataset de calibración OpenHermes-2.5: https://huggingface.co/datasets/teknium/OpenHermes-2.5
- Dataset GSM8K: https://huggingface.co/datasets/openai/gsm8k
- Dataset Python Code Instructions: https://huggingface.co/datasets/iamtarun/python_code_instructions_18k_alpaca
