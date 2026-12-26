# inclusionAI/Uni-Merge-Qwen3.5-2B-General-10in1

## Resumen

Uni-Merge-Qwen3.5-2B-General-10in1 es un modelo multimodal (imagen-texto a texto) de 2.274 millones de parametros publicado por inclusionAI, obtenido mediante fusion de pesos (model merging) con el metodo CADS-Flow a partir de 10 especialistas open source (5 LLM y 5 MLLM) todos ellos fine-tuned desde el mismo checkpoint base, Qwen/Qwen3.5-2B. No se realiza ningun reentrenamiento: se combinan los pesos de los diez expertos para consolidar en un unico modelo capacidades de matematicas, razonamiento, codigo, SQL, OCR en varios idiomas, parsing de documentos y grounding de GUI.

El valor principal del modelo es que concentra en 2B parametros habilidades que normalmente exigen modelos mucho mayores o despliegues multi-modelo, con una mejora notable frente al base en benchmarks especializados: GSM8K pasa de 20,7 a 79,76, MATH-500 de 12,0 a 65,8 y MMLU de 33,47 a 69,82. La absorcion media de los ocho benchmarks especialistas alcanza el 93,39 %, mientras que la retencion en los benchmarks generales (Common-8) se situa en el 104,91 %, lo que indica que la fusion no degrada las capacidades generales del checkpoint original.

Se publica con licencia Apache 2.0, en formato bfloat16 safetensors, con soporte para transformers mediante `AutoModelForImageTextToText`, y declarado para ingles y chino. Es relevante ahora porque ofrece una alternativa de bajo coste computacional para tareas de documento, OCR y razonamiento multimodal en entornos con GPU consumer, sin sobrecoste de inferencia respecto al base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo multimodal basado en Qwen3.5-2B, fusion de pesos CADS-Flow) |
| Parametros totales | 2.274.069.824 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (la model card menciona evaluacion "16K Thinking" en MATH-500, GPQA-Diamond y LiveCodeBench) |
| Tipos de cuantizacion | no disponible (pesos publicados en bfloat16) |
| Idiomas soportados | en, zh (los especialistas fusionados cubren ademas OCR en tailandes y turco) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria transformers) |
| Tarea / pipeline | image-text-to-text |
| Tamano del repositorio | 4,6 GB |

## Arquitectura y entrenamiento

El modelo no se entrena desde cero: es el resultado de una fusion de pesos (checkpoint merging) aplicada con CADS-Flow sobre diez especialistas derivados todos de Qwen/Qwen3.5-2B. Los diez expertos son cinco LLM (empero-ai/Qwen3.8-2B-Distill, allenai/tmax-2b, AlioLeuchtmann/qwen-3.5-sql-27B-Distill-2B, occ-ai/Qwen3.5-2B-Unloop y trl-lab/qwen3.5-2b-grpo-sqale) y cinco MLLM (tencent/WePocketModel1.0-2B, typhoon-ai/typhoon-ocr2-2b, AminiTech/Soma-1X-lite, infly/Infinity-Parser2-Flash y moganai/MoganOCR-TR). Cada especialista aporta un dominio concreto: matematicas y razonamiento, codigo, SQL, OCR en tailandes y turco, parsing de documentos y grounding de interfaz grafica.

La fusion se hace en precision bfloat16 sin reentrenamiento posterior, de modo que la arquitectura final coincide con la del modelo base Qwen3.5-2B y no anade coste de inferencia (sin cabezales adicionales ni enrutadores). La model card informa de porcentajes de retencion y absorcion por categoria: 104,91 % de retencion en el promedio Common-8 (de 60,80 a 62,22) y 93,39 % de absorcion global en benchmarks especialistas (94,76 % en LLM general y 90,64 % en MLLM general). No se detallan en la informacion disponible el numero de tokens de entrenamiento de cada especialista, la composicion de sus datasets ni si se emplearon tecnicas de RLHF o DPO, mas alla de que uno de los expertos (trl-lab/qwen3.5-2b-grpo-sqale) indica GRPO en su nombre.

## Capacidades

- Generacion de texto y razonamiento multi-paso, con mejoras fuertes frente al base en GSM8K y MMLU.
- Razonamiento matematico y cientifico: MATH-500 y GPQA-Diamond evaluados con ventana de 16K en modo "thinking" (etiquetas think).
- Generacion de codigo y evaluacion en LiveCodeBench, HumanEval+ y tareas de seguimiento de instrucciones (IFEval) aportadas por los especialistas de codigo.
- Generacion y manejo de SQL, heredado del especialista de destilacion de 27B a 2B.
- Comprension de imagenes: pipeline image-text-to-text, entrada multimodal con procesador `AutoProcessor`.
- OCR y parsing de documentos, incluidos tailandes y turco, evaluado en ThaiOCRBench, TurkishOCR-Bench y olmOCR-Bench.
- Grounding de interfaz grafica (ScreenSpot-Pro), util para agentes sobre GUI.
- Ingles y chino como idiomas declarados; capacidades adicionales de OCR en tailandes y turco.
- No se indica de forma explicita soporte de tool calling, function calling ni uso como agente multi-paso en la informacion disponible.

## Casos de uso

- Digitalizacion de documentos empresariales: usar el modelo como OCR y parser de facturas, formularios o contratos en ingles y chino, aprovechando la fusion de los tres especialistas de document parsing y OCR incluidos.
- Extraccion de texto en tailandes y turco: escenarios de digitalizacion de documentos regionales donde los modelos genericos de 2B suelen fallar, dado que dos de los expertos fusionados estan especializados en esos idiomas.
- Automatizacion de agentes sobre interfaz grafica: localizar elementos en capturas de pantalla (grounding GUI) para scripts de automatizacion de escritorio o pruebas E2E, gracias al experto WePocketModel1.0-2B.
- Asistente de consultas SQL para analitica: traducir preguntas en lenguaje natural a consultas SQL sobre esquemas de bases de datos, integrable en un backend de BI o en una herramienta de desarrollo.
- Tutor de matematicas y resolucion paso a paso: explicar la resolucion de problemas algebraicos y de razonamiento cientifico con el modo de pensamiento de 16K, adecuado para entornos educativos con requisitos de coste bajos.
- Copiloto de programacion ligero: autocompletar y generar funciones a partir de contexto de codigo, ejecutable en estaciones de trabajo con GPU consumer (2B en bfloat16).

## Benchmarks y rendimiento

| Benchmark | Base (Qwen3.5-2B) | Uni-Merge | Delta vs Base |
|---|---:|---:|---:|
| MMMU | 36,00 | 48,56 | +12,56 |
| BBH | 37,78 | 42,96 | +5,18 |
| MMBench-EN | 82,30 | 85,80 | +3,50 |
| C-Eval | 54,09 | 57,21 | +3,12 |
| HallusionBench | 68,03 | 69,72 | +1,69 |
| ARC-Challenge | 80,46 | 81,57 | +1,11 |
| Common-8 Improved Avg (6 benchmarks) | 59,78 | 64,30 | +4,53 |
| GSM8K | 20,70 | 79,76 | +59,06 |
| MMLU | 33,47 | 69,82 | +36,35 |
| ThaiOCRBench | 28,33 | 49,73 | +21,40 |
| TurkishOCR-Bench | 79,37 | 93,37 | +14,00 |
| olmOCR-Bench | 46,96 | 49,15 | +2,19 |
| MATH-500 (16K thinking) | 12,00 | 65,80 | +53,80 |
| GPQA-Diamond (16K thinking) | 4,55 | 38,89 | +34,34 |
| LiveCodeBench (16K thinking) | 1,71 | 15,43 | +13,72 |
| Specialist Improved Avg (8 benchmarks) | 28,39 | 57,74 | +29,36 |

Retencion y absorcion:

| Grupo | Metrica | Valor |
|---|---|---:|
| General Benchmarks | Common-8 Retention | 104,91 % (60,80 a 62,22) |
| Specialist Benchmarks | LLM General Absorption | 94,76 % |
| Specialist Benchmarks | MLLM General Absorption | 90,64 % |
| Specialist Benchmarks | Overall Specialist Absorption | 93,39 % |

## Requisitos de hardware

- VRAM estimada en bfloat16: aproximadamente 4,5 GB solo para pesos (2.274 millones de parametros), mas overhead de activaciones, cache KV y procesador de imagen; se recomienda reservar entre 6 y 8 GB para imagen a resolucion moderada y contexto largo.
- GPU recomendadas: A100 40/80 GB, H100 o L40S para despliegues concurrentes con batching; una RTX 4090 o RTX 3090 (24 GB) sobrada para lotes medios.
- GPU consumer: cabe holgadamente en RTX 4090, 4080, 3090 y similares con 12 GB o mas; con cuantizacion a 8 bits o 4 bits (no incluida en el repo, pero aplicable a modelos safetensors mediante librerias de cuantizacion) podria ejecutarse en GPUs de 6-8 GB.
- Opciones de despliegue: transformers con `AutoModelForImageTextToText`; vLLM o TGI si hay soporte para la arquitectura Qwen3.5 multimodal en la version instalada (no confirmado en la informacion disponible); llama.cpp/Ollama requeriria conversion a GGUF, no publicada oficialmente en el repo.
- Latencia y throughput: no disponible; no se han publicado medidas en la model card.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento destacado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Uni-Merge-Qwen3.5-2B-General-10in1 | 2,27 B | no disponible (16K thinking evaluado) | GSM8K 79,76; MATH-500 65,80; MMMU 48,56 | Apache 2.0 | Hugging Face, transformers |
| Qwen/Qwen3.5-2B (base) | ~2 B | no disponible | GSM8K 20,70; MMLU 33,47; MMMU 36,00 | Apache 2.0 (segun el autor) | Hugging Face |
| inclusionAI/Uni-Merge-Qwen3.5-4B-General-10in1 | ~4 B | no disponible | no disponible | Apache 2.0 | Hugging Face |
| inclusionAI/Uni-Merge-Qwen3.5-0.8B-General-10in1 | ~0,8 B | no disponible | no disponible | Apache 2.0 | Hugging Face |
| Empero-ai/Qwen3.8-2B-Distill u otros especialistas individuales | ~2 B | no disponible | especializados en un solo dominio | Apacha/no disponible | Hugging Face |

Nota: la comparativa con modelos externos de la misma categoria (por ejemplo otros 2B multimodales de terceros) no se incluye porque la informacion proporcionada no aporta datos de rendimiento de esos modelos.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos; al ser una fusion de modelos derivados de Qwen3.5-2B, hereda los sesgos potenciales del base y de los diez expertos.
- Riesgo de alucinacion presente, especialmente en OCR y parsing de documentos a baja calidad: los benchmarks muestran olmOCR-Bench en 49,15, muy por debajo de sistemas de OCR dedicados.
- Cobertura linguistica oficial limitada a ingles y chino; el OCR en tailandes y turco procede de especialistas y no garantiza generacion textual de calidad en esos idiomas.
- La absorcion especialista global es del 93,6 %, con MLLM en 90,64 %: los especialistas pueden rendir mejor por separado en sus dominios concretos.
- Al ser un modelo fusionado en bfloat16 sin cuantizaciones oficiales publicadas, el despliegue en entornos sin GPU puede requerir conversion manual a GGUF con perdida de algunas capacidades multimodales.
- No se documenta soporte explicito de tool calling ni de flujos agenticos; el uso en pipelines de agentes o CI/CD no esta validado.
- La licencia Apache 2.0 permite uso comercial, pero al tratarse de una fusion debe verificarse que los diez modelos base compartan compatibilidad de licencia (no confirmado en la informacion disponible).
- El repositorio tiene solo 236 descargas y 2 likes, con fecha de creacion 2026-12-22: es un lanzamiento reciente y sin validacion externa amplia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/inclusionAI/Uni-Merge-Qwen3.5-2B-General-10in1
- Pagina del proyecto: https://www.inclusion-ai.org/Uni-merge/
- Toolkit GitHub: https://github.com/inclusionAI/Uni-merge
- Paper: https://arxiv.org/abs/2612.38977
- PDF del paper: https://arxiv.org/pdf/2612.38977
- Coleccion Uni-Merge: https://huggingface.co/collections/inclusionAI/uni-merge
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Variante 9B: https://huggingface.co/inclusionAI/Uni-Merge-Qwen3.5-9B-General-10in1
- Variante 4B: https://huggingface.co/inclusionAI/Uni-Merge-Qwen3.5-4B-General-10in1
- Variante 0.8B: https://huggingface.co/inclusionAI/Uni-Merge-Qwen3.5-0.8B-General-10in1
- Variante Domain-Mix 16-in-1: https://huggingface.co/inclusionAI/Uni-Merge-Qwen3.5-2B-DomainMix-16in1
- Contacto: mailto:yanhong.sjtu@gmail.com
