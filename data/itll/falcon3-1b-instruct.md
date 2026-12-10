# ITLL/Falcon3-1B-Instruct

## Resumen

Falcon3-1B-Instruct es un modelo de lenguaje de 1.669 millones de parámetros desarrollado por el Technology Innovation Institute (TII) de Abu Dabi. Forma parte de la familia Falcon3, que abarca modelos de 1B a 10B parámetros, y se distribuye como un ajuste fino por instrucciones del modelo base tiiuae/Falcon3-1B-Base. El repositorio ITLL/Falcon3-1B-Instruct es una réplica del modelo oficial publicado por TII, subida por el usuario ITLL.

El modelo emplea una arquitectura transformer decoder-only con 18 bloques, atención de consultas agrupadas (GQA) con 8 cabezas de consulta y 4 de clave-valor, dimensión de cabeza de 256 y un vocabulario de 131.000 tokens. Soporta una longitud de contexto de 8.000 tokens y está entrenado para cuatro idiomas: inglés, francés, español y portugués.

Su relevancia radica en ofrecer un modelo compacto que cabe en GPUs de consumo, con soporte para function calling y un rendimiento competitivo en tareas de instrucciones y razonamiento dentro de su categoría de tamaño. La licencia Falcon-LLM permite uso comercial bajo ciertas condiciones, lo que lo hace atractivo para despliegues en producción con recursos limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only causal |
| Parametros totales | 1.669.408.768 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 8.000 tokens |
| Tipos de cuantizacion | No disponible (se espera compatibilidad con GGUF, GPTQ, AWQ por el ecosistema, pero no se confirma en la informacion) |
| Idiomas soportados | Ingles, frances, espanol, portugues |
| Licencia | Falcon-LLM License 2.0 (other) |
| Formato de pesos | Safetensors |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura transformer decoder-only con 18 bloques. Utiliza Grouped Query Attention (GQA) con 8 cabezas de consulta y 4 de clave-valor, lo que reduce el coste de inferencia en comparación con la atención multi-cabeza completa. La dimensión de cabeza es de 256, más ancha de lo habitual en modelos de este tamaño, y emplea SwiGLU y RMSNorm. El valor de RoPE es 1.000.042, diseñado para soportar contexto largo. El vocabulario es de 131.000 tokens.

El entrenamiento se realizó en dos fases. Primero, el modelo fue podado y sanado (pruned and healed) a partir de modelos Falcon más grandes (3B y 7B) utilizando 80.000 millones de tokens de datasets que incluyen web, código, STEM, datos de alta calidad y multilingües, con 256 GPUs H100. Después, se realizó un post-entrenamiento con 1,2 millones de muestras de STEM, conversacionales, código, seguridad y function calling. No se especifica si se emplearon técnicas de RLHF o DPO.

## Capacidades

- Generación de texto y conversación multi-turno con plantilla de chat.
- Razonamiento y comprensión del lenguaje, con resultados destacados en MUSR y GPQA con cadena de pensamiento.
- Generación de código y matemáticas, aunque con rendimiento moderado en GSM8K y MATH.
- Soporte de function calling / tool calling, según la model card.
- Capacidades multilingües en inglés, francés, español y portugués.
- Modo de razonamiento con cadena de pensamiento (COT) implícito en algunas evaluaciones.
- No se mencionan capacidades de visión ni audio.

## Casos de uso

- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto de hasta 8.000 tokens, suficiente para historiales de chat extensos y consultas recurrentes en inglés, francés, español o portugués.
- Generación de código en producción: soporta function calling, lo que permite integrarlo en pipelines de CI/CD para autocompletar funciones, generar tests o documentar APIs en repositorios con recursos limitados.
- Asistente de razonamiento para tareas STEM: con un rendimiento de 21,3 en GPQA con COT, puede emplearse en entornos educativos o de soporte técnico donde se requiera explicar pasos intermedios.
- Traducción y localización: al soportar cuatro idiomas, es adecuado para tareas de traducción automática entre inglés, francés, español y portugués en aplicaciones de bajo coste.
- Prototipado rápido en GPUs de consumo: su tamaño de 1,6B parámetros permite desplegarlo en una RTX 4090 o incluso en GPUs con 8 GB de VRAM mediante cuantización, ideal para pruebas de concepto.
- Clasificación y extracción de información: puede utilizarse para tareas de etiquetado, resumen y extracción de entidades en documentos multilingües con contexto moderado.
- Agentes simples de múltiples pasos: aunque no se detalla su soporte para agentes complejos, el function calling y la ventana de 8K permiten encadenar llamadas a herramientas en flujos acotados.

## Benchmarks y rendimiento

Los resultados publicados en la model card (evaluados con lm-evaluation-harness, aplicando chat template y fewshot_as_multiturn) son los siguientes:

| Categoria | Benchmark | Llama-3.2-1B | Qwen2.5-1.5B | SmolLM2-1.7B | Falcon3-1B-Instruct |
|---|---|---|---|---|---|
| General | MMLU (5-shot) | 68,2 | 59,8 | 49,2 | 46,1 |
| General | MMLU-PRO (5-shot) | 16 | 28,2 | 20 | 18,6 |
| General | IFEval | 55,3 | 44,2 | 53 | 54,4 |
| Matematicas | GSM8K (5-shot) | 82,6 | 57,8 | 47,6 | 43,9 |
| Matematicas | GSM8K (8-shot, COT) | 46,6 | 58,8 | 46,3 | 45,8 |
| Matematicas | MATH Lvl-5 (4-shot) | 5,2 | 1,1 | 3,1 | 1 |
| Razonamiento | ARC Challenge (25-shot) | 58,6 | 50,7 | 49,7 | 47,7 |
| Razonamiento | GPQA (0-shot) | 24,4 | 29,6 | 28,6 | 26,5 |
| Razonamiento | GPQA (0-shot, COT) | 13,2 | 9,2 | 16 | 21,3 |
| Razonamiento | MUSR (0-shot) | 32 | 36,5 | 32,9 | 40,7 |
| Razonamiento | BBH (3-shot) | 33,8 | 39,2 | 34 | 35,1 |
| Sentido comun | PIQA (0-shot) | 72,1 | 73,2 | 74,4 | 72 |
| Sentido comun | SciQ (0-shot) | no disponible en el extracto | no disponible | no disponible | no disponible |

No se han publicado resultados completos para todas las categorias en la informacion disponible; los datos de SciQ y otras metricas quedan truncados en el extracto proporcionado.

## Requisitos de hardware

- VRAM estimada para inferencia: en FP16, el modelo requiere aproximadamente 3,3 GB solo para los pesos, mas overhead de activaciones y cache KV. Con cuantizacion a 8 bits, unos 1,7 GB; a 4 bits, alrededor de 0,9 GB.
- GPU recomendadas: A100, H100 para despliegues de alta concurrencia; RTX 4090, RTX 3090, RTX 4080 para inferencia en FP16 sin problemas.
- Cabe en GPUs de consumo: si, en tarjetas con 8 GB o mas de VRAM (RTX 3060 Ti, RTX 3070, RTX 4060 Ti) usando cuantizacion; en FP16 requiere al menos 6-8 GB libres.
- Opciones de despliegue: transformers (nativo), text-generation-inference (TGI), vLLM, llama.cpp y Ollama (previa conversion a GGUF, no confirmada oficialmente), y endpoints compatibles.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MMLU | GSM8K | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Falcon3-1B-Instruct | 1,67B | 8K | 46,1 | 43,9 | Falcon-LLM 2.0 | Hugging Face |
| Llama-3.2-1B | 1,24B | 128K | 68,2 | 82,6 | Llama 3.2 Community | Hugging Face |
| Qwen2.5-1.5B | 1,54B | 32K | 59,8 | 57,8 | Apache 2.0 | Hugging Face |
| SmolLM2-1.7B | 1,71B | 8K | 49,2 | 47,6 | Apache 2.0 | Hugging Face |

Falcon3-1B-Instruct queda por debajo en MMLU y GSM8K frente a Llama-3.2-1B y Qwen2.5-1.5B, pero destaca en MUSR (40,7) y GPQA con COT (21,3) dentro de su categoria. Su contexto de 8K es inferior al de Llama-3.2-1B (128K) y Qwen2.5-1.5B (32K).

## Limitaciones y advertencias

- Rendimiento inferior en MMLU y GSM8K en comparacion con Llama-3.2-1B y Qwen2.5-1.5B, lo que puede limitar su uso en tareas de conocimiento general y matemáticas complejas.
- Riesgo de alucinacion inherente a modelos de 1B parámetros, especialmente en dominios especializados.
- Contexto limitado a 8.000 tokens, insuficiente para documentos largos o conversaciones muy extensas.
- Soporte multilingüe limitado a cuatro idiomas; no se garantiza un rendimiento adecuado en otros.
- Licencia Falcon-LLM 2.0: aunque permite uso comercial, impone condiciones que deben revisarse (atribucion, restricciones de uso aceptable).
- No se han publicado datos sobre sesgos especificos ni evaluaciones de seguridad detalladas en la informacion disponible.
- El repositorio ITLL/Falcon3-1B-Instruct tiene 0 descargas y 0 likes, y fue creado en 2026; se recomienda verificar la integridad y procedencia frente al repositorio oficial de TII.

## Enlaces

- Hugging Face: https://huggingface.co/ITLL/Falcon3-1B-Instruct
- Modelo base: https://huggingface.co/tiiuae/Falcon3-1B-Base
- Licencia Falcon-LLM: https://falconllm.tii.ae/falcon-terms-and-conditions.html
- TII: https://www.tii.ae
- lm-evaluation-harness: https://github.com/EleutherAI/lm-evaluation-harness
