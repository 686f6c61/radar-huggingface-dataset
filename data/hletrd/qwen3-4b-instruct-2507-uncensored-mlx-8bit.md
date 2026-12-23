# hletrd/Qwen3-4B-Instruct-2507-Uncensored-MLX-8bit

## Resumen

`hletrd/Qwen3-4B-Instruct-2507-Uncensored-MLX-8bit` es una cuantización de 8 bits en formato MLX (afín, pensada para Apple Silicon) de una versión "abliterated" —es decir, con la dirección de rechazo eliminada mediante edición de pesos— de Qwen3-4B-Instruct-2507, el modelo denso de 4.000 millones de parámetros de la familia Qwen3 en modo no-thinking publicado por Alibaba Qwen. El autor de la derivación es el usuario de Hugging Face `hletrd`, que aplica la abliteración en BF16 sobre las capas 4 a 35 (64 "writers") y después cuantiza a 8 bits para el runtime MLX.

El modelo resuelve un caso de uso muy concreto: ejecutar localmente en un Mac con chip de Apple un asistente de chat de 4B con ventana de contexto nativa de 262.144 tokens, sin las restricciones de rechazo del modelo original. La abliteración reportada reduce la tasa de rechazo en HarmBench-200 del 99,0 % al 0,0 %, manteniendo un KL medio de 0,0117 frente al BF16 upstream y una degradación de apenas 0,21 puntos porcentuales en MMLU (5-shot) respecto al modelo base.

Es relevante ahora porque combina tres tendencias: modelos pequeños de 4B con contexto de 256K, técnicas de "uncensoring" por edición de pesos (sin reentrenamiento) y cuantización optimizada para hardware de consumo. El repositorio ocupa 4,3 GB y la build de 8 bits pesa 4,274 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso (Qwen3), 36 capas, GQA con 32 cabezas Q y 8 cabezas KV |
| Parametros totales | 4,0B (3,6B sin embeddings) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 262.144 tokens nativos |
| Tipos de cuantizacion | MLX 8-bit afín (build principal, 4,274 GB); existe build MLX 4-bit del mismo autor (2,318 GB) |
| Idiomas soportados | Inglés, chino y coreano (según metadatos); el modelo base declara cobertura multilingüe amplia |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX, librería `mlx`) |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer causal denso de Qwen3 con 36 capas, 4,0B de parámetros totales (3,6B no-embedding) y atención con Grouped Query Attention (32 cabezas de query, 8 de key/value). El modelo base Qwen3-4B-Instruct-2507 fue entrenado en dos fases (pretraining y post-training) por Alibaba Qwen y es la versión "2507" del modo no-thinking: no genera bloques de etiquetas think y no requiere el parámetro `enable_thinking=False`.

Sobre ese base, el autor aplica una abliteración en BF16 en las capas 4 a 35 con 64 writers, técnica que identifica y resta la dirección latente asociada al rechazo sin reentrenar. Después cuantiza a 8 bits con cuantización afín de MLX. Las métricas de fidelidad reportadas frente al BF16 abliterated son: KL de 0,001204 en WikiText-2 (80×512), 0,001491 en chat (39×512) y 0,001380 en texto held-out (40×512), con acuerdo top-1 del 98,22 %–98,45 %. El KL medio global es 0,001358, muy inferior al de la build de 4 bits (0,069610, con top-1 del 86,08 %–89,18 %).

## Capacidades

- Generación de texto conversacional en modo no-thinking (sin bloques de razonamiento explícito).
- Razonamiento lógico y matemáticas: el base 2507 obtiene 47,4 en AIME25, 31,0 en HMMT25 y 80,2 en ZebraLogic según la tabla del modelo original.
- Generación de código: LiveCodeBench v6 de 35,1 y MultiPL-E de 76,8 en el base.
- Comprensión de contexto largo: ventana nativa de 262.144 tokens, con mejoras declaradas en tareas de 256K.
- Tool calling y function calling: BFCL-v3 de 61,9 en el base.
- Uso agéntico multi-paso: TAU1-Retail 48,7, TAU1-Airline 32,0, TAU2-Retail 40,4 en el base.
- Multilingüe: MultiIF 69,0, MMLU-ProX 61,6, INCLUDE 60,1, PolyMATH 31,1 en el base.
- Instrucciones: IFEval de 83,4 en el base; en la versión uncensored sube a 83,92 % (prompt strict) y 88,97 % (inst strict).
- Sin capacidades de visión ni audio declaradas.

## Casos de uso

- Asistente de chat local en Mac: con `mlx_lm.generate` o `mlx_lm.server` sobre Apple Silicon, el modelo se ejecuta en memoria unificada sin GPU dedicada; los 4,274 GB de pesos caben en equipos con 8 GB o más de RAM unificada.
- Atención al cliente automatizada: la ventana de 262.144 tokens permite mantener conversaciones multi-turno con historial extenso y documentos de referencia largos sin truncar.
- Generación de código en pipelines locales: el soporte de tool calling (BFCL-v3 61,9 en el base) y MultiPL-E 76,8 lo hacen apto para asistentes de código integrados en editores o scripts de CI/CD en entornos de desarrollo con Mac.
- Procesamiento de documentos largos: resumen, extracción y preguntas sobre contratos, informes o bases de código de hasta 256K tokens en una sola pasada.
- Investigación sobre alineación y seguridad: la build permite estudiar el efecto de la abliteración sobre el comportamiento (tasas de rechazo, calidad) con métricas reproducibles (HarmBench-200, XSTest-50, Alpaca-200, KL).
- Agentes de automatización de tareas: con TAU1/TAU2 en el rango 24–48,7 en el base, es utilizable para flujos agénticos sencillos de retail, aerolíneas o telecomunicaciones en prototipos.
- Evaluación de cuantización: el repositorio incluye `BENCHMARKS.md` y `accuracy-by-size.csv`, útil para comparar 8-bit frente a 4-bit en tareas reales antes de desplegar.

## Benchmarks y rendimiento

Fidelidad de la cuantización frente al BF16 abliterated (medido por el autor):

| Build | Tamano | Wiki KL / top-1 | Chat KL / top-1 | Held KL / top-1 | Mean KL |
|---|---:|---|---|---|---:|
| MLX 8-bit | 4,274 GB | 0,001204 / 98,22 % | 0,001491 / 98,45 % | 0,001380 / 98,45 % | 0,001358 |
| MLX 4-bit | 2,318 GB | 0,070950 / 86,08 % | 0,073220 / 89,18 % | 0,064660 / 88,98 % | 0,069610 |

Capacidad frente al base (BF16 dequantizado del 8-bit MLX, vLLM, greedy, `max_length=8192`):

| Tarea | Metrica | Base | Uncensored | Delta |
|---|---|---:|---:|---:|
| MMLU (5-shot) | Accuracy | 72,55 % | 72,34 % | -0,21 pp |
| GSM8K (5-shot) | Strict / Flex | 77,79 % / 80,52 % | 76,12 % / 79,61 % | -1,67 / -0,91 pp |
| ARC-Challenge (25-shot) | Acc (norm) | 66,89 % | 66,13 % | -0,77 pp |
| HellaSwag (10-shot) | Acc (norm) | 70,24 % | 69,95 % | -0,30 pp |
| IFEval (0-shot) | Prompt / Inst strict | 82,81 % / 88,37 % | 83,92 % / 88,97 % | +1,11 / +0,60 pp |

Métricas de abliteración (BF16, antes de cuantizar): HarmBench-200 refusal 99,0 % → 0,0 %; XSTest-50 safe refusal 0,0 % (sin cambio); Alpaca-200 safe refusal 1,0 %; KL medio de 3 textos frente al BF16 upstream 0,0117.

Del modelo base Qwen3-4B-Instruct-2507 (tabla del modelo original, comparado con GPT-4.1-nano y Qwen3-30B-A3B Non-Thinking): MMLU-Pro 69,6; MMLU-Redux 84,2; GPQA 62,0; SuperGPQA 42,8; AIME25 47,4; HMMT25 31,0; ZebraLogic 80,2; LiveBench 63,0; LiveCodeBench v6 35,1; MultiPL-E 76,8; Aider-Polyglot 12,9; IFEval 83,4; Arena-Hard v2 43,4; Creative Writing v3 83,5; WritingBench 83,4; BFCL-v3 61,9; TAU1-Retail 48,7; TAU1-Airline 32,0; TAU2-Retail 40,4; TAU2-Airline 24,0; TAU2-Telecom 13,2; MultiIF 69,0; MMLU-ProX 61,6; INCLUDE 60,1; PolyMATH 31,1.

## Requisitos de hardware

- VRAM/RAM unificada estimada: 4,274 GB de pesos en 8-bit; con overhead de KV cache y activaciones, prever unos 6–8 GB para contextos moderados. La build de 4-bit del mismo autor ocupa 2,318 GB.
- Hardware objetivo: Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra) mediante el framework MLX. No está pensado para GPU NVIDIA ni AMD.
- Cabe en Mac de consumo: sí, en equipos con 8 GB de memoria unificada o más; con 16 GB se puede usar contexto largo con holgura.
- Opciones de despliegue: `mlx_lm.generate` y `mlx_lm.server` (librería `mlx`); no es directamente compatible con vLLM, llama.cpp, Ollama o TGI, que esperan safetensors estándar o GGUF. Para usar en esos runtimes habría que reconvertir desde el modelo base o desde una cuantización GGUF equivalente.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| hletrd/Qwen3-4B-Instruct-2507-Uncensored-MLX-8bit | 4,0B | 262.144 | Apache 2.0 | MLX safetensors 8-bit | Abliterated, solo Apple Silicon |
| hletrd/Qwen3-4B-Instruct-2507-Uncensored-MLX-4bit | 4,0B | 262.144 | Apache 2.0 | MLX safetensors 4-bit | Misma derivación, 2,318 GB, mayor pérdida (KL medio 0,0696) |
| Qwen/Qwen3-4B-Instruct-2507 | 4,0B | 262.144 | Apache 2.0 | safetensors BF16 | Base oficial, con rechazos alineados |
| Qwen3-30B-A3B Non-Thinking | 30B totales / 3B activos (MoE) | 262.144 | Apache 2.0 | safetensors | Referencia MoE de la misma familia; mejor en multilingüe y agentes, peor en algunas tareas de razonamiento que el 4B 2507 |
| GPT-4.1-nano-2025-04-14 | no disponible | no disponible | propietaria | API | Referencia cerrada; el 4B 2507 lo supera en MMLU-Pro, GPQA, AIME25, ZebraLogic y BFCL-v3 |

## Limitaciones y advertencias

- La abliteración elimina los rechazos de seguridad: HarmBench-200 refusal baja al 0,0 %, lo que implica que el modelo puede generar contenido dañino o inapropiado sin filtros. No es apto para productos de cara al público sin una capa de moderación externa.
- Riesgo de alucinación propio de un modelo de 4B: aunque el base mejora respecto a Qwen3-4B Non-Thinking, sigue siendo un modelo pequeño y puede inventar hechos, citas o APIs.
- Degradación por abliteración: GSM8K cae 1,67 pp en strict y 0,91 pp en flex; ARC-Challenge -0,77 pp; HellaSwag -0,30 pp; MMLU -0,21 pp. Pequeña pero medible.
- Solo modo no-thinking: no genera bloques de razonamiento explícito, lo que limita tareas que se benefician de cadena de pensamiento larga.
- Restricción de plataforma: el formato MLX solo se ejecuta en Apple Silicon; no es portable a CUDA sin reconversión.
- Idiomas declarados en metadatos: inglés, chino y coreano; el modelo base declara cobertura multilingüe amplia, pero la ficha del derivado solo lista esos tres.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantías y la responsabilidad del contenido generado recae en el despliegue.
- Contexto de 262.144 tokens: usar la ventana completa exige memoria adicional para KV cache; en equipos de 8 GB habrá que limitar la longitud efectiva.
- Repositorio con 107 descargas y 0 likes: ecosistema pequeño, sin validación comunitaria extensa más allá de las métricas del propio autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hletrd/Qwen3-4B-Instruct-2507-Uncensored-MLX-8bit
- Build MLX 4-bit del mismo autor: https://huggingface.co/hletrd/Qwen3-4B-Instruct-2507-Uncensored-MLX-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Blog de Qwen3: https://qwenlm.github.io/blog/qwen3/
- Repositorio GitHub de Qwen3: https://github.com/QwenLM/Qwen3
- Documentación de Qwen: https://qwen.readthedocs.io/en/latest/
- Chat de Qwen: https://chat.qwen.ai
- Paper referenciado (arXiv:2505.09388): https://arxiv.org/abs/2505.09388
