# Axyndra-Research/Axyndra-4B-R2-Cat-L050

## Resumen

Axyndra-4B-R2-Cat-L050 es un modelo de razonamiento de 4.000 millones de parámetros desarrollado por Axyndra Research, obtenido mediante ajuste fino continuado sobre Qwen/Qwen3-4B con una técnica propia denominada "Continual Catalyzed Finetuning" (arXiv:2612.34081) y sin refuerzo por RLVR (λ = 0,50). Su objetivo es maximizar las capacidades de razonamiento matemático, código e instrucciones en un presupuesto de hardware de consumo, manteniendo una deriva mínima respecto al modelo original.

La variante L050 forma parte de la familia R2: según la model card, corresponde a la rama de ajuste fino supervisado continuado que después se combina por "model soup" lineal con la rama R2-CatRLVR para producir el modelo insignia Axyndra-4B-R2. El modelo declara resultados destacados en matemáticas de competición (MATH-500: 85,2 % con contexto de 8192 tokens; AMC 2023: 85,0 %; AIME 2024: 46,7 %) y una perplejidad de 18,51 en WikiText-2 (16K), lo que indica una retención del modelado de lenguaje notable para un ajuste de razonamiento.

Su relevancia actual reside en que demuestra que es posible alcanzar cotas de razonamiento cercanas a modelos de 14B con un modelo de 4B entrenado íntegramente en GPUs de consumo (RTX 4090 y RTX 3090, con coste declarado de 0,00 USD en nube), bajo licencia Apache 2.0 y en formato safetensors compatible con transformers y text-generation-inference.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3, basada en Qwen/Qwen3-4B) |
| Parametros totales | 4.022.468.096 |
| Parametros activos | No disponible (no es un modelo MoE) |
| Longitud de contexto | No disponible de forma explícita; evaluado con ventanas de 4096, 8192 y 16384 tokens |
| Tipos de cuantizacion | No disponible de forma explícita (pesos en safetensors; compatible con cuantización estándar de transformers/TGI) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (biblioteca transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-4B, un transformer denso de 4.022 millones de parámetros, y se entrena mediante "Continual Catalyzed Finetuning" (arXiv:2612.34081), un procedimiento de ajuste fino continuado que introduce un coeficiente λ de catalización para controlar la deriva de pesos y preservar el conocimiento del modelo base. En esta variante L050, λ = 0,50 y no se aplica RLVR en la fase de entrenamiento (etiquetada como "zero RLVR"), por lo que la mejora de razonamiento proviene del ajuste supervisado sobre datos de razonamiento, matemáticas y código.

Los datos de entrenamiento declarados incluyen nvidia/OpenMathReasoning, open-r1/Mixture-of-Thoughts y aimar00/OpenFrontier-10K. El repositorio etiqueta técnicas de RLVR, GRPO, DAPO y model soup, que corresponden a la familia R2 completa (la combinación lineal 0,5 × R2-Cat-L050 + 0,5 × R2-CatRLVR), si bien esta variante concreta se presenta como la rama sin RLVR. La model card declara una deriva de KL media de 0,0226 respecto al modelo de referencia, descrita como la más baja de la familia, y una perplejidad de WikiText-2 (16K) de 18,51, inferior a la de R1-Catalyzed (18,62), lo que sugiere una retención superior del modelado de lenguaje.

No se dispone de información pública sobre el número total de tokens de entrenamiento, la composición exacta del dataset ni la aplicación de RLHF o DPO.

## Capacidades

- Generación de texto en inglés con modo de razonamiento explícito (etiquetas think) y respuesta posterior a dichas etiquetas; los benchmarks se miden en modo "strict post-think".
- Razonamiento matemático: aritmética, álgebra, problemas de competición tipo MATH-500, AIME, AMC y HMMT.
- Generación de código y resolución de problemas de programación (evaluado con MBPP+ y HumanEval+).
- Seguimiento de instrucciones evaluado con IFEval (precisión prompt-strict del 75,05 % y 82,01 % a nivel de instrucción).
- Conocimiento general y razonamiento de dominio amplio evaluado con MMLU-Pro y GPQA Diamond.
- Capacidad de razonamiento largo con presupuesto adaptativo de "thinking"; los resultados mejoran al pasar de 4096 a 8192 tokens de contexto (por ejemplo, MATH-500 de 81,6 % a 85,2 %).
- Etiquetas de razonamiento tipo think con posible control de presupuesto (mencionado como "Adaptive-Budget Thinking RLVR" en la familia R2).
- No se declaran capacidades de visión, audio, tool calling ni function calling en la información disponible.

## Casos de uso

- Resolución de problemas matemáticos de competición asistida: el modelo puede generar trazas de razonamiento largas (hasta 8192 tokens) y responder con precisión del 85,2 % en MATH-500, adecuado para plataformas de entrenamiento o corrección de ejercicios en inglés.
- Generación y verificación de código en pipelines locales: con un 74,87 % en MBPP+ y 70,73 % en HumanEval+, sirve para autocompletar funciones y corregir errores en entornos donde no se dispone de GPUs de gama alta.
- Asistentes conversacionales en inglés en hardware de consumo: el tamaño de 4B y la licencia Apache 2.0 permiten desplegar el modelo en RTX 3090 o RTX 4090 con cuantización, con perplejidad de 18,51 que indica una fluidez de texto razonable.
- Evaluación de datos de razonamiento: el modelo puede usarse como filtro o generador de cadenas de pensamiento para construir datasets sintéticos en inglés, aprovechando su modo de thinking.
- Seguimiento de instrucciones en aplicaciones de back-office: con un 75,05 % en IFEval, es adecuado para tareas de reescritura, clasificación con formato y resúmenes con instrucciones estructuradas en inglés.
- Investigación sobre ajuste fino con baja deriva: al declarar una KL media de 0,0226 respecto al modelo de referencia, sirve como referencia para estudiar métodos de ajuste continuado y model soup en entornos académicos.
- Prototipado de benchmarks de matemáticas: su evaluación en AIME, AMC y MATH-500 lo hace útil como baseline de 4B en experimentos comparativos de investigación.

## Benchmarks y rendimiento

Resultados declarados por el autor (evaluación greedy, temperatura 0,0, modo strict post-think):

| Benchmark | Contexto | Métrica | Valor |
|---|---|---|---|
| MATH-500 | 8192 | Accuracy | 85,2 % |
| MATH-500 | 4096 | Accuracy | 81,6 % |
| AIME 2024 | 8192 | Accuracy | 46,7 % |
| AIME 2025 | 8192 | Accuracy | 26,7 % |
| AMC 2023 | 8192 | Accuracy | 85,0 % |
| MBPP+ | 4096 | Accuracy | 74,87 % |
| IFEval | 4096 | Prompt-Strict Accuracy | 75,05 % |
| IFEval | 4096 | Inst-level Accuracy | 82,01 % |
| MMLU-Pro | 4096 | Accuracy | 61,70 % |
| HumanEval+ | 4096 | Accuracy | 70,73 % |
| GPQA Diamond | 4096 | Accuracy | 31,82 % |
| HMMT Feb 2025 | 4096 | Accuracy | 10,00 % |
| WikiText-2 (16384 tok) | 16384 | Perplexity | 18,51 |

Comparativa declarada por el autor (matemáticas, n = 1200 en 4K + 8K):

| Modelo | Math 4K+8K (/1200) | Tier 1 (/2311) | WT2 16K (↓) | KL vs R1 (↓) |
|---|---:|---:|---:|---:|
| Qwen/Qwen3-4B (Base) | 721 (60,1 %) | 1284 (55,6 %) | No disponible | No disponible |
| Qwen/Qwen3-14B (Base) | 768 (64,0 %) | No disponible | No disponible | No disponible |
| R2-STD-L075 (SFT estándar) | 740 (61,7 %) | 1435 (62,1 %) | 15,57 | 0,2576 |
| Axyndra-4B-R1-Catalyzed | 885 (73,8 %) | 1448 (62,7 %) | 18,62 | 0,0000 |
| R2-Cat-L075 (zero RLVR) | 899 (74,9 %) | 1472 (63,7 %) | 18,57 | 0,1106 |
| Axyndra-4B-R2-CatRLVR | 902 (75,2 %) | 1478 (64,0 %) | 18,54 | No disponible |

Los datos del autor indican que el modelo completo R2 (soup de L050 y CatRLVR) alcanza 933/1200 (77,8 %) y 1497/2311 (64,8 %) en Tier 1. Los valores específicos de L050 no se detallan por separado en el extracto disponible. Todos los resultados están marcados como no verificados por el autor en el model-index.

## Requisitos de hardware

- VRAM estimada para inferencia: en FP16/BF16, aproximadamente 8-9 GB de pesos (el repositorio ocupa 8,1 GB); en cuantización de 8 bits, alrededor de 4-5 GB; en 4 bits, cerca de 2,5-3 GB (sin contar la caché KV).
- GPU recomendadas: RTX 4090 (24 GB) y RTX 3090 (24 GB) son las utilizadas por el autor para el entrenamiento; para inferencia en FP16 cabe en GPUs de 16 GB o superior.
- Cabe en GPU de consumo: sí, en RTX 4090, RTX 3090 y, con cuantización de 8 o 4 bits, en GPUs de 8-12 GB como RTX 3080 o RTX 4070.
- Opciones de despliegue: transformers, text-generation-inference (etiqueta del Hub), endpoints compatibles con la API de TGI. No se declara soporte explícito de llama.cpp, Ollama ni vLLM en la información disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Math 4K+8K (/1200) | Tier 1 (/2311) |
|---|---|---:|---|---:|---:|
| Qwen/Qwen3-4B (Base) | 3,8-4B | 32768 (referencia Qwen3) | Apache 2.0 | 721 (60,1 %) | 1284 (55,6 %) |
| Qwen/Qwen3-14B (Base) | 14B | 32768 (referencia Qwen3) | Apache 2.0 | 768 (64,0 %) | No disponible |
| Axyndra-4B-R1 | 4B | No disponible | Apache 2.0 | 908 (75,7 %) | 1454 (62,9 %) |
| Axyndra-4B-R2-CatRLVR | 4B | No disponible | Apache 2.0 | 902 (75,2 %) | 1478 (64,0 %) |

El contexto de Qwen3-4B y Qwen3-14B se indica como referencia general de la familia Qwen3; la longitud de contexto específica de Axyndra-4B-R2-Cat-L050 no está disponible.

## Limitaciones y advertencias

- Idioma: solo se declara inglés; el rendimiento en castellano u otros idiomas no está evaluado.
- Licencia Apache 2.0: permite uso comercial, pero los resultados de benchmarks no están verificados por terceros (campo "verified: false" en model-index).
- Riesgo de alucinación inherente a modelos de 4B y a la generación de trazas de razonamiento largas; no se declaran salvaguardas específicas.
- Sesgos: no se documentan análisis de sesgo en la información disponible.
- Deriva de pesos baja declarada (KL media de 0,0226), pero la evaluación del autor es interna; no hay reproducción independiente publicada.
- Restricción de idioma y ausencia de tool calling declarado limitan su uso en agentes o integración con APIs.
- Los resultados de benchmarks provienen de la model card del autor y corresponden a configuración greedy y modo strict post-think; no extrapolables a otras configuraciones de muestreo.
- El repositorio muestra 72 descargas y 0 likes a fecha de creación, por lo que la validación comunitaria es escasa.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Axyndra-Research/Axyndra-4B-R2-Cat-L050
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- Dataset OpenMathReasoning: https://huggingface.co/datasets/nvidia/OpenMathReasoning
- Dataset Mixture-of-Thoughts: https://huggingface.co/datasets/open-r1/Mixture-of-Thoughts
- Dataset OpenFrontier-10K: https://huggingface.co/datasets/aimar00/OpenFrontier-10K
- Papers referenciados en las etiquetas: arXiv:2612.34081, arXiv:2106.09685, arXiv:2109.01903, arXiv:2203.05482, arXiv:2212.04089, arXiv:2310.14152, arXiv:2404.00228, arXiv:2402.03300, arXiv:2503.14476
- Datasets de evaluación citados: https://huggingface.co/datasets/HuggingFaceH4/MATH-500, https://huggingface.co/datasets/Maxwell-Jia/AIME_2024, https://huggingface.co/datasets/MathArena/aime_2025, https://huggingface.co/datasets/zwhe99/amc23, https://huggingface.co/datasets/evalplus/mbppplus, https://huggingface.co/datasets/google/IFEval, https://huggingface.co/datasets/Salesforce/wikitext
