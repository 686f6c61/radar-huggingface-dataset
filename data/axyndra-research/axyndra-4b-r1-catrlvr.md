# Axyndra-Research/Axyndra-4B-R1-CatRLVR

## Resumen
Axyndra-4B-R1-CatRLVR es un ajuste fino de Qwen/Qwen3-4B, publicado por Axyndra-Research el 24 de diciembre de 2026, orientado a razonamiento matemático y generación de código en hardware de consumo. Parte de un transformer denso de 4.022.468.096 parámetros y combina dos técnicas propias: Catalyzed Finetuning (arXiv:2612.34081) y un entrenamiento por refuerzo con verificación de recompensa (RLVR) con presupuesto de pensamiento adaptativo basado en DAPO/GRPO.

La propuesta es explícitamente práctica: mejorar el rendimiento en presupuestos de 4096 tokens, que es el escenario realista en GPUs de consumo, y lo consigue con resultados muy superiores a la base en AIME 2024 (26,7 % frente a 0 % en 4096 tokens) y AMC 2023 (85 % en 8192 tokens). Además mantiene una retención conversacional que el autor declara monotónicamente creciente durante el RLVR (NLL 2,374 → 2,358) y ofrece pesos standalone en BF16 sin envoltorios LoRA.

Es relevante porque demuestra que, con receta de datos y RLVR bien diseñada, un modelo de 4B puede superar en matemáticas de competición a la base Qwen3-14B en ciertos presupuestos, reduciendo el coste de despliegue.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (base Qwen3-4B) |
| Parametros totales | 4.022.468.096 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la información proporcionada (los benchmarks evalúan con presupuestos de 4096 y 8192 tokens) |
| Tipos de cuantizacion | No disponible en la información proporcionada (pesos publicados en BF16 safetensors) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16 standalone, sin envoltorios LoRA) |

## Arquitectura y entrenamiento
El modelo hereda la arquitectura del transformer denso Qwen3-4B. El ajuste se ejecuta en dos fases documentadas por el autor. La primera, Catalyzed Finetuning (PB-E007-CATALYZED-4B): 100 pasos de fase A con datos de FineWeb-Edu (r=64, alpha=128, lr=3e-5), 300 pasos de SFT en fase B sobre 4.800 trazas concisas tipo R1 (r=32, alpha=64, lr=1,5e-5, beta_anchor=0,0) y una fase C de sustracción exacta y trasplante sobre Qwen3-4B sin modificar (lambda=1,0, Anchor-KL=0).

La segunda fase aplica 120 actualizaciones de RLVR con presupuesto de pensamiento adaptativo y objetivos DAPO/GRPO. El entrenamiento se realizó en una RTX 3090 con un pico de memoria de 10,61 GiB y una tasa activa del 34,99 % sobre 343 intentos. El autor reporta una divergencia KL media de 0,000278. Los conjuntos de datos citados incluyen nvidia/OpenMathReasoning, open-r1/Mixture-of-Thoughts y HuggingFaceFW/fineweb-edu. No se indica el número total de tokens de entrenamiento ni el uso de RLHF clásico o DPO.

## Capacidades
- Razonamiento matemático de competición: MATH-500, AIME 2024, AMC 2023 y pruebas tipo olimpiada.
- Generación de código en modo no-thinking y en modo thinking (evaluado en MBPP y HumanEval).
- Modo de razonamiento con presupuesto de tokens variable (etiquetas think), optimizado para 4096 y 8192 tokens.
- Conversación multi-turno con retención medida mediante NLL a lo largo del entrenamiento RLVR.
- Resolución de problemas con trazas de razonamiento concisas.
- No se documentan capacidades de visión, audio ni tool calling en la información disponible.

## Casos de uso
- Evaluación de modelos en entornos de consumo: sirve como referencia para medir cuánto gana un 4B con RLVR frente a su base, integrándolo en scripts de evaluación con vLLM y presupuestos fijos de 2048, 4096 y 8192 tokens.
- Tutoría matemática automatizada: el modelo genera trazas concisas y acierta el 77,4 % de MATH-500 con 4096 tokens, lo que permite ofrecer explicaciones paso a paso en aplicaciones educativas con GPUs de 12-24 GB.
- Generación de código en pipelines internos: los resultados en HumanEval (85,7 % en nothink_512) y MBPP (76 %) lo hacen adecuado como asistente de completado en entornos con restricciones de memoria.
- Benchmarking de técnicas de RLVR: investigadores pueden usar los pesos y la receta publicada (120 pasos DAPO/GRPO, misma semilla) para reproducir y comparar variantes de razonamiento.
- Despliegue en endpoints compatibles: al ser safetensors BF16 compatible con transformers, vLLM y SGLang, encaja en servicios de inferencia text-generation-inference con hardware modesto.
- Investigación sobre retención conversacional: el autor publica curvas de NLL y KL, útiles para estudiar el equilibrio entre capacidad matemática y degradación de chat.

## Benchmarks y rendimiento
Resultados declarados por el autor (vLLM v0.27.1, greedy, evaluación estricta tras etiquetas think):

| Modelo | Presupuesto | MATH-500 | AIME 2024 | AMC 2023 | Olimpiada /100 | WikiText-2 PPL |
|---|---:|---:|---:|---:|---:|---:|
| Base Qwen3-4B | 4096 | 55,2 % | 0,0 % | 32,5 % | 13 | 25,53 |
| Axyndra-4B-R1-CatRLVR | 4096 | 77,4 % | 26,7 % | 57,5 % | 36 | 22,98 |
| Base Qwen3-14B (referencia) | 4096 | 59,6 % | 3,3 % | 35,0 % | 15 | 15,70 |
| Base Qwen3-4B | 8192 | 79,0 % | 23,3 % | 62,5 % | 37 | 25,53 |
| Axyndra-4B-R1-CatRLVR | 8192 | 85,0 % | 46,7 % | 85,0 % | 58 | 22,98 |
| Base Qwen3-14B (referencia) | 8192 | 82,4 % | 36,7 % | 62,5 % | 43 | 15,70 |

Results adicionales declarados: AIME 2025 16,7 % (4096) y 33,3 % (8192); modo nothink_512 con GSM8K 96 %, MBPP 76 % y HumanEval 85,7 %; modo think_2048 con GSM8K 98 %, MBPP 80 % y HumanEval 71,4 %.

## Requisitos de hardware
- Peso del repositorio: 8,1 GB en safetensors BF16.
- VRAM estimada: el autor reporta un pico de 10,61 GiB durante el entrenamiento en una RTX 3090; en inferencia BF16 se requiere aproximadamente 8-9 GB de pesos más la caché KV (no disponible el cálculo exacto).
- GPU recomendadas: para BF16, GPUs con 16-24 GB como RTX 4090, RTX 3090 o A10G; en cuantización 4-bit cabría en GPUs de 8-12 GB (no se publican cuantizaciones oficiales).
- Cabe en GPU de consumo: sí, en RTX 3090/4090 o similares en BF16; en 8 GB solo con cuantización (no provista).
- Opciones de despliegue: transformers, vLLM (v0.27.1 usado en evaluación), SGLang, text-generation-inference y endpoints compatibles; no se menciona soporte GGUF ni Ollama.
- Latencia y throughput: no disponibles en la información proporcionada; el autor reporta un promedio de 2724 tokens por traza en 8192 tokens y 2194 en 4096.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | MATH-500 (4096) | AIME 2024 (4096) | Licencia |
|---|---:|---:|---:|---:|---|
| Axyndra-4B-R1-CatRLVR | 4,02B | no disponible | 77,4 % | 26,7 % | Apache 2.0 |
| Qwen3-4B (base) | 4,02B | no disponible | 55,2 % | 0,0 % | Apache 2.0 |
| Qwen3-14B (base) | 14B (aprox.) | no disponible | 59,6 % | 3,3 % | Apache 2.0 |

No se han incluido otros modelos comparables de la misma categoría porque la información disponible solo proporciona referencias sobre la familia Qwen3.

## Limitaciones y advertencias
- Solo está entrenado y evaluado en inglés; no se documenta rendimiento multilingüe.
- Los benchmarks son declarados por el autor y no están verificados externamente; los resultados dependen de presupuestos fijos de tokens y de evaluación estricta tras etiquetas think.
- Riesgo de alucinación en problemas fuera de dominio o con contexto superior a 8192 tokens.
- No se documentan capacidades de tool calling, visión, audio ni uso de agentes; no asumirlas en producción.
- La cuantización no está publicada: desplegar en GPUs de 8 GB requeriría generar cuantizaciones propias sin validación oficial.
- Licencia Apache 2.0 sin restricciones comerciales conocidas para los pesos; revisar la licencia de Qwen3-4B base por siimpone términos adicionales.
- La retención conversacional se mide solo con NLL; no hay evaluación de calidad de diálogo a gran escala.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/Axyndra-Research/Axyndra-4B-R1-CatRLVR
- Preprint (Zenodo DOI): https://doi.org/10.5281/zenodo.25585237
- Código y ledger: https://github.com/Axyndra-Research/axyndra-path-b
- Familia Path B: https://huggingface.co/Axyndra-Research
- Dataset nvidia/OpenMathReasoning: https://huggingface.co/datasets/nvidia/OpenMathReasoning
- Dataset open-r1/Mixture-of-Thoughts: https://huggingface.co/datasets/open-r1/Mixture-of-Thoughts
- Dataset HuggingFaceFW/fineweb-edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- Benchmarks: https://huggingface.co/datasets/HuggingFaceH4/MATH-500, https://huggingface.co/datasets/Maxwell-Jia/AIME_2024, https://huggingface.co/datasets/zwhe99/amc23, https://huggingface.co/datasets/Salesforce/wikitext
