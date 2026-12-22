# KawiLM/kawi-100m

## Resumen

Kawi 100M (base) v0.5.0 es un modelo de lenguaje decoder-only de 100,1 millones de parametros desarrollado por KawiLM y entrenado desde cero: arquitectura, tokenizer y pesos propios, sin derivar de otros modelos o APIs. Su objetivo es el software engineering, la programacion y la computer engineering, con cobertura de 13 lenguajes de programacion, texto tecnico, ingles e indonesio.

Sigue la arquitectura Llama (RMSNorm, RoPE, SwiGLU, GQA) con 12 capas, dimension 768 y 12 cabezas de atencion (4 KV). La longitud de contexto es de 1024 tokens, y el tokenizer es un BPE byte-level de 32.000 tokens con tokens especiales para fill-in-the-middle y contexto entre ficheros. Es un modelo base, sin instruction tuning: solo completa texto y codigo.

Su relevancia actual es acotada pero concreta: sirve como modelo pequeno, abierto (Apache 2.0) y reproducible para experimentar con entrenamiento propio, despliegue en CPU/ONNX y pipelines de autocompletado de codigo en entornos con recursos muy limitados. Los resultados de evaluacion publicados (HumanEval pass@1 de 0.0, MBPP pass@1 de 0.0039) indican que su utilidad practica en generacion de codigo funcional es todavia muy baja.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decoder-only estilo Llama (RMSNorm, RoPE, SwiGLU, GQA) |
| Parametros totales | 100.092.672 (100,1 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1024 tokens |
| Tipos de cuantizacion | int8 dynamic (ONNX quantized); fp32 en ONNX; safetensors en precision original |
| Idiomas soportados | code (13 lenguajes de programacion), en, id |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato HF Llama), ONNX (fp32 y int8 dynamic, opset 17 con KV-cache), best.pt |

Datos adicionales de arquitectura: 12 capas, dimension 768, 12 cabezas de atencion con 4 cabezas KV (GQA). Tokenizer BPE byte-level de 32.000 tokens, entrenado sobre la mezcla de codigo, ingles e indonesio, con tokens para fill-in-the-middle y entre ficheros. Entrenado durante 10.000 pasos. Tamano del repositorio: 1,1 GB.

## Arquitectura y entrenamiento

Modelo transformer decoder-only de estilo Llama con RMSNorm, RoPE, SwiGLU y GQA, entrenado desde cero (arquitectura, tokenizer y pesos propios) durante 10.000 pasos. No se especifica el numero total de tokens de entrenamiento.

La mezcla de datos de entrenamiento se compone de: starcoderdata-python-edu con puntuacion >= 3 (18%, CC-BY-4.0); StarCoderData de 12 lenguajes (20%, Terms of Use The Stack); StarCoderData de commits, issues y notebooks (7%); Stack Exchange de sitios tecnicos y Stack Overflow desde Common Pile (15%, CC BY-SA); FineWeb-Edu de SmolLM-Corpus (25%, ODC-By 1.0); y FineWeb-2 `ind_Latn` mas Wikipedia `20231101.id` (15%, ODC-By 1.0 / CC BY-SA 4.0). El 50% de los documentos de codigo se entrenaron con formato fill-in-the-middle. Los datos se descontaminaron frente a HumanEval, MBPP y MMLU de ambito tecnico mediante coincidencia de 13-gramas.

No se menciona el uso de RLHF, DPO ni instruction tuning; el modelo es explicitamente base.

## Capacidades

- Generacion de texto y continuacion de codigo en 13 lenguajes de programacion.
- Fill-in-the-middle (FIM) para autocompletado de codigo en el interior de funciones y ficheros.
- Contexto entre ficheros mediante tokens especificos del tokenizer.
- Cobertura de texto tecnico de software engineering y computer engineering.
- Multilingue limitado: ingles e indonesio, ademas de codigo.
- No soporta tool calling ni function calling (no se menciona en la model card).
- No soporta agentes ni razonamiento multi-paso (modelo base sin instruction tuning).
- No dispone de modo thinking, vision ni audio.

## Casos de uso

- Autocompletado de codigo en el editor: el modelo puede completar fragmentos de codigo y rellenar huecos dentro de funciones gracias al entrenamiento con formato fill-in-the-middle en el 50% de los documentos de codigo.
- Prototipado de pipelines de entrenamiento propios: al ser un modelo entrenado desde cero con arquitectura y tokenizer documentados, sirve como referencia reproducible para experimentar con recetas de preentrenamiento de ~100 M de parametros.
- Despliegue en entornos sin GPU: la exportacion ONNX int8 dynamic con KV-cache permite ejecutar inferencia en CPU para tareas de continuacion de texto de baja exigencia.
- Clasificacion o etiquetado ligero mediante puntuaciones de perplejidad: sus metricas bpb por dominio (code 0.5976, git 0.757, py 0.624, en 1.1286, id 1.0198, tech 1.0155) permiten usarlo como modelo de referencia para detectar texto fuera de dominio.
- Investigacion sobre tokenizers multilingues de codigo: el tokenizer BPE de 32.000 tokens entrenado sobre codigo, ingles e indonesio puede evaluarse de forma aislada en tareas de segmentacion.
- Base para fine-tuning posterior: al estar bajo Apache 2.0 y en formato safetensors compatible con transformers, puede adaptarse con SFT o LoRA a tareas concretas de completado de codigo en dominios especificos.
- Educacion y demos: modelo pequeno y de descarga rapida (1,1 GB de repositorio) adecuado para demostrar conceptos de inferencia autoregresiva, GQA o exportacion ONNX.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| val loss | 2.3367 |
| val ppl | 10.35 |
| val bpb | 0.8909 |
| val tokens | 2.001.920 |
| HumanEval pass@1 | 0.0 |
| MBPP pass@1 | 0.0039 |
| MMLU-eng acc_norm | 0.2618 |
| bpb code | 0.5976 |
| bpb en | 1.1286 |
| bpb git | 0.757 |
| bpb id | 1.0198 |
| bpb py | 0.624 |
| bpb tech | 1.0155 |

Notas de la model card: bpb (bits-per-byte) se calcula sobre el split de validacion del corpus propio, total y por fuente; menor es mejor. pass@1 es el porcentaje de problemas de HumanEval/MBPP que superan los tests unitarios en modo greedy. acc_norm es la precision en preguntas de opcion multiple de MMLU de ambito tecnico (el azar es 0,25). No se proporcionan comparaciones con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: en fp32, aproximadamente 0,4 GB solo de pesos (100 M de parametros); en int8 dynamic ONNX, en torno a 0,1 GB. La memoria real depende del KV-cache, que con contexto de 1024 tokens y 4 cabezas KV es muy reducido.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; el modelo cabe holgadamente en tarjetas con 4 GB o menos de VRAM, e incluso en CPU.
- Cabe en consumer GPU: si, en practicamente cualquier GPU (RTX 3060, RTX 4090, etc.) y tambien en CPU.
- Opciones de despliegue: transformers (formato safetensors, compatible con text-generation-inference y endpoints compatibles segun los tags del Hub), ONNX Runtime (fp32 e int8 dynamic con opset 17 y KV-cache). No se indica soporte explicito de llama.cpp, Ollama ni vLLM en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se han publicado comparativas con otros modelos en la informacion disponible. Como referencia estructural, el modelo pertenece a la categoria de modelos decoder-only de ~100 M de parametros con contexto corto (1024 tokens); no se dispone de datos de rendimiento de alternativas en la informacion proporcionada para realizar una comparacion rigurosa.

## Limitaciones y advertencias

- Modelo pequeno entrenado con computo gratuito, segun la propia model card: comete errores de hechos con frecuencia y puede repetirse.
- Es un modelo base sin instruction tuning: solo continua codigo o texto, no sigue instrucciones.
- Rendimiento muy bajo en generacion de codigo funcional: HumanEval pass@1 de 0.0 y MBPP pass@1 de 0.0039.
- MMLU-eng acc_norm de 0.2618, practicamente en el nivel del azar (0,25) para opcion multiple.
- Contexto limitado a 1024 tokens, insuficiente para ficheros o conversaciones largas.
- Cobertura linguistica restringida a ingles, indonesio y codigo; no hay soporte documentado de espanol.
- Sin soporte de tool calling, agentes ni modos de razonamiento.
- La model card advierte explicitamente de no usarlo para decisiones importantes.
- Licencia Apache 2.0: permite uso comercial, pero los datos de entrenamiento incluyen fuentes con condiciones propias (Terms of Use The Stack, CC BY-SA), lo que conviene revisar antes de un uso comercial en produccion.
- Existe una variante instruct experimental (kawi-100m-instruct v1.0.0) cuyo estado y calidad no se detallan en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/KawiLM/kawi-100m
- Variante instruct: https://huggingface.co/KawiLM/kawi-100m-instruct
- Corpus de entrenamiento: https://huggingface.co/datasets/KawiLM/kawi-corpus
- Tokenizer: https://huggingface.co/KawiLM/kawi-tokenizer
- Codigo: https://github.com/aryasep-a/Kawi
- Dataset starcoderdata-python-edu: https://huggingface.co/datasets/jon-tow/starcoderdata-python-edu
- Dataset StarCoderData: https://huggingface.co/datasets/bigcode/starcoderdata
- Dataset Stack Exchange filtrado: https://huggingface.co/datasets/common-pile/stackexchange_filtered
- Dataset SmolLM-Corpus: https://huggingface.co/datasets/HuggingFaceTB/smollm-corpus
- Dataset FineWeb-2: https://huggingface.co/datasets/HuggingFaceFW/fineweb-2
- Dataset Wikipedia: https://huggingface.co/datasets/wikimedia/wikipedia
