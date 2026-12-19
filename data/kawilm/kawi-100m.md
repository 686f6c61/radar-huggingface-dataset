# KawiLM/kawi-100m

## Resumen

Kawi 100M (base) v0.5.0 es un modelo de lenguaje de 100,1 millones de parametros desarrollado por KawiLM, entrenado desde cero con arquitectura, tokenizer y pesos propios, sin derivar de otros modelos o APIs. Su objetivo es el software engineering, la programacion y la computer engineering, con soporte para instrucciones en indonesio e ingles y codigo en 13 lenguajes de programacion.

El modelo emplea una arquitectura decoder-only al estilo Llama (RMSNorm, RoPE, SwiGLU y GQA) con 12 capas, dimension 768 y 12 cabezas de atencion (4 KV). Su ventana de contexto es de 1024 tokens y utiliza un tokenizer BPE byte-level de 32000 tokens con tokens especiales para fill-in-the-middle (FIM) e interpolacion entre archivos. Por su tamano reducido y licencia Apache 2.0, resulta interesante como modelo base para experimentacion, fine-tuning y despliegue en entornos con recursos muy limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decoder-only estilo Llama (RMSNorm, RoPE, SwiGLU, GQA) |
| Parametros totales | 100.092.672 (100,1 M) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | 1024 tokens |
| Tipos de cuantizacion | GGUF (q8_0 mencionado en la model card); otras cuantizaciones no disponibles |
| Idiomas soportados | Code, en, id |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (transformers), GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura transformer decoder-only de estilo Llama con 12 capas, dimension de modelo 768, 12 cabezas de atencion y 4 cabezas KV (GQA). Incorpora RMSNorm, RoPE y SwiGLU. El tokenizer es un BPE byte-level de 32000 tokens entrenado sobre una mezcla de codigo, ingles e indonesio, con tokens especiales para FIM e interpolacion entre archivos. Se entrenaron 10000 pasos sobre un corpus compuesto por: 18% starcoderdata-python-edu (skor >= 3), 20% StarCoderData (12 lenguajes), 7% StarCoderData (commits, issues, notebooks), 15% Stack Exchange tecnico y Stack Overflow (Common Pile), 25% FineWeb-Edu (SmolLM-Corpus) y 15% FineWeb-2 `ind_Latn` junto con Wikipedia `20231101.id`. El 50% de los documentos de codigo se entrenaron con formato fill-in-the-middle y los datos se decontaminaron frente a HumanEval, MBPP y MMLU de ingenieria mediante 13-gram. Los shards del corpus estan en `KawiLM/kawi-corpus`.

## Capacidades

- Generacion de texto y continuacion de codigo en 13 lenguajes de programacion.
- Relleno de codigo (fill-in-the-middle) gracias a tokens FIM dedicados.
- Interpolacion entre archivos (tokens entre archivos).
- Comprension de instrucciones basicas en indonesio e ingles (modelo base, no ajustado a instrucciones).
- Razonamiento tecnico limitado y respuesta a preguntas de ingenieria (MMLU de ingenieria con acc_norm de 0,2618, ligeramente por encima del azar de 0,25).
- No dispone de soporte documentado de tool calling, function calling, agentes o modo thinking.
- No dispone de capacidades de vision ni audio.

## Casos de uso

- Autocompletado de codigo en editores: el modelo puede usarse para continuar funciones y fragmentos en 13 lenguajes, aprovechando los tokens FIM para rellenar huecos en el codigo existente.
- Fine-tuning como modelo base para dominios tecnicos: por su tamano de 100 M y licencia Apache 2.0, sirve como punto de partida para ajustar tareas especificas de programacion o documentacion tecnica en indonesio.
- Generacion de documentacion y comentarios: puede completar docstrings y comentarios tecnicos en ingles e indonesio a partir de firmas de funciones.
- Prototipado y experimentacion educativa: util para estudiar el entrenamiento desde cero, el diseno de tokenizers con tokens FIM y la evaluacion de modelos pequenos en tareas de codigo.
- Despliegue en entornos con recursos minimos: con cuantizacion GGUF q8_0 puede ejecutarse en CPU o GPUs de gama baja para tareas de autocompletado offline.
- Analisis de codigo asistido en pipelines internos: como generador de candidatos en tareas de continuacion o relleno de plantillas de codigo, siempre con revision humana posterior.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| val loss | 2,3367 |
| val ppl | 10,35 |
| val bpb | 0,8909 |
| val tokens | 2.001.920 |
| humaneval pass@1 | 0,0 |
| mbpp pass@1 | 0,0039 |
| mmlu-eng acc_norm | 0,2618 |
| bpb code | 0,5976 |
| bpb en | 1,1286 |
| bpb git | 0,757 |
| bpb id | 1,0198 |
| bpb py | 0,624 |
| bpb tech | 1,0155 |

Los valores de bpb se calcularon sobre el split de validacion del corpus propio (total y por fuente); cuanto menor, mejor. pass@1 corresponde al porcentaje de problemas de HumanEval/MBPP que superan los tests unitarios en modo greedy. acc_norm es la precision en preguntas de opcion multiple de MMLU de ingenieria (el azar es 0,25). No se han publicado comparativas con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,4 GB en FP32 (100 M parametros) y alrededor de 0,1-0,2 GB con cuantizacion GGUF q8_0 o inferior; el peso en disco del repo es de 0,4 GB.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es mas que suficiente; tambien funciona en CPU.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con al menos 1 GB de VRAM, e incluso en CPU.
- Opciones de despliegue: transformers, llama.cpp (GGUF), text-generation-inference (etiqueta presente en el Hub) y endpoints compatibles.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Kawi 100M (base) v0.5.0 | 100,1 M | 1024 | Apache 2.0 | Hugging Face (KawiLM/kawi-100m) |
| SmolLM-135M | 135 M | 2048 | Apache 2.0 | Hugging Face |
| Qwen2.5-Coder-0.5B | 0,5 B | 32768 | Apache 2.0 | Hugging Face |
| StarCoder2-3B | 3 B | 16384 | BigCode OpenRAIL-M | Hugging Face |

Los datos de los modelos comparables se incluyen como referencia general de categoria; no se dispone de comparativas publicadas en la informacion proporcionada para Kawi 100M frente a ellos.

## Limitaciones y advertencias

- Modelo pequeno entrenado con computo gratuito: frecuentes errores factuales y riesgo de repeticion.
- Es un modelo base: solo continua codigo o texto, no sigue instrucciones de forma fiable.
- Ventana de contexto muy limitada (1024 tokens), insuficiente para archivos o conversaciones largas.
- Rendimiento en generacion de codigo muy bajo (HumanEval pass@1 = 0,0; MBPP pass@1 = 0,0039); no es adecuado para tareas de programacion sin fine-tuning.
- No debe usarse para decisiones importantes ni en produccion sin validacion humana.
- Riesgo de sesgos derivados de los corpus de codigo y texto de origen (Stack Exchange, Wikipedia, FineWeb), no evaluados en la model card.
- Licencia Apache 2.0 permite uso comercial, pero los terminos de las fuentes de datos (Terms of Use The Stack, CC BY-SA, ODC-By) deben revisarse para usos derivados.

## Enlaces

- Hugging Face: https://huggingface.co/KawiLM/kawi-100m
- Repositorio GitHub: https://github.com/aryasep-a/Kawi
- Corpus: `KawiLM/kawi-corpus` (referenciado en la model card)
- Dataset starcoderdata-python-edu: https://huggingface.co/datasets/jon-tow/starcoderdata-python-edu
- Dataset StarCoderData: https://huggingface.co/datasets/bigcode/starcoderdata
- Dataset Stack Exchange filtrado (Common Pile): https://huggingface.co/datasets/common-pile/stackexchange_filtered
- Dataset SmolLM-Corpus: https://huggingface.co/datasets/HuggingFaceTB/smollm-corpus
- Dataset FineWeb-2: https://huggingface.co/datasets/HuggingFaceFW/fineweb-2
- Dataset Wikipedia: https://huggingface.co/datasets/wikimedia/wikipedia
