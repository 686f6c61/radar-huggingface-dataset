# KawiLM/kawi-100m-instruct

## Resumen

Kawi 100M Instruct v1.0.0 es un modelo de lenguaje de 100,1 millones de parametros desarrollado por KawiLM, entrenado desde cero (arquitectura, tokenizador y pesos propios) y especializado en software engineering, programacion y computer engineering. Es un modelo decoder-only de estilo Llama con normalizacion RMSNorm, RoPE, SwiGLU y atencion con query grouping (GQA), con 12 capas, dimension 768 y 12 cabezas de atencion (4 cabezas KV).

El modelo es un checkpoint instruct obtenido mediante SFT bilingue (indonesio/ingles) sobre el modelo base KawiLM/kawi-100m. Su relevancia radica en ser una demostracion de entrenamiento from-scratch a escala reducida con soporte de fill-in-the-middle (FIM) y un tokenizador BPE byte-level de 32.000 tokens disenado para codigo, ingles e indonesio. El autor lo etiqueta explicitamente como experimental: el instruction-following es debil (indonesian_rate 0,3333 y format_rate 0,10 en un golden set de 48 prompts) y se publica tal cual para investigacion y demos.

La longitud de contexto es de 1.024 tokens, lo que limita su uso a tareas de alcance corto. La licencia es Apache 2.0 y el repositorio ocupa 1,1 GB, con pesos disponibles en safetensors, ONNX y GGUF.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decoder-only estilo Llama (RMSNorm, RoPE, SwiGLU, GQA) |
| Parametros totales | 100.092.672 (100,1 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 1.024 tokens (`max_position_embeddings=1024`) |
| Tipos de cuantizacion | GGUF (disponible en el repo); no se detallan variantes concretas |
| Idiomas soportados | Codigo, ingles (en), indonesio (id) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, ONNX, GGUF |

Datos adicionales de arquitectura: 12 capas, dimension 768, 12 cabezas de atencion y 4 cabezas KV. Tokenizador BPE byte-level de 32.000 tokens con tokens especiales para FIM y para operaciones entre ficheros.

## Arquitectura y entrenamiento

El modelo sigue una arquitectura transformer decoder-only de estilo Llama con RMSNorm, RoPE, SwiGLU y GQA. El tokenizador BPE byte-level de 32.000 tokens se entreno sobre una mezcla de codigo, ingles e indonesio e incluye tokens para fill-in-the-middle y para contexto entre ficheros.

El corpus de entrenamiento combina seis fuentes: starcoderdata-python-edu (18%, CC-BY-4.0), StarCoderData de 12 lenguajes (20%), StarCoderData de commits, issues y notebooks (7%), Stack Exchange tecnico y Stack Overflow de Common Pile (15%, CC BY-SA), FineWeb-Edu de SmolLM-Corpus (25%, ODC-By 1.0) y FineWeb-2 `ind_Latn` mas Wikipedia en indonesio (15%, ODC-By 1.0 / CC BY-SA 4.0). El 50% de los documentos de codigo se entrenaron en formato fill-in-the-middle. Los datos se descontaminaron frente a HumanEval, MBPP y MMLU de ambito tecnico mediante coincidencia de 13-gramas.

El ajuste instruct se realizo mediante SFT bilingue en cuatro iteraciones (de 10.000 a 28.600 pares), con 55 pasos en el ultimo run y 599 pasos acumulados. El autor senala que el modelo no supero la meseta de rendimiento, atribuyendolo a un limite de capacidad del modelo de 100M y no a falta de datos.

## Capacidades

- Generacion de texto en ingles e indonesio, con enfasis en dominios tecnicos.
- Generacion y completado de codigo en multiples lenguajes (12 lenguajes en el corpus de entrenamiento).
- Fill-in-the-middle (FIM): el tokenizador incluye tokens especificos y el 50% de los documentos de codigo se entrenaron con este formato.
- Razonamiento tecnico acotado (Stack Exchange y Stack Overflow en el corpus).
- Plantilla de chat conversacional (`apply_chat_template`) para interaccion de un turno o pocos turnos.
- Soporte de cuantizacion GGUF para despliegue en CPU o GPU de baja capacidad.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Autocompletado de codigo en editor: el modelo puede rellenar huecos en ficheros mediante FIM, aprovechando los tokens especificos del tokenizador y el entrenamiento con el 50% de documentos en ese formato. Adecuado para entornos con contexto corto (menos de 1.024 tokens).
- Generacion de fragmentos de codigo en Python: el corpus incluye un 18% de starcoderdata-python-edu con puntuacion de calidad mayor o igual a 3, lo que favorece la generacion de funciones Python de alcance corto.
- Asistente de documentacion tecnica en indonesio: el modelo cubre indonesio con un 15% del corpus (FineWeb-2 `ind_Latn` y Wikipedia), util para explicar fragmentos de codigo o conceptos de ingenieria en ese idioma.
- Demo educativa de entrenamiento desde cero: sirve para ilustrar el pipeline completo (tokenizador, corpus, SFT, evaluacion con bpb) en cursos o articulos sobre LLM de escala reducida.
- Clasificacion o etiquetado de fragmentos tecnicos cortos: con 1.024 tokens de contexto puede procesar snippets, mensajes de error o fragmentos de Stack Exchange para tareas de etiquetado simple.
- Prototipado de chat conversacional bilingue en entornos con recursos limitados: al pesar 100M de parametros y ofrecer GGUF, puede ejecutarse en portatiles para pruebas de concepto de plantillas de chat y evaluacion de prompts.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, MBPP, GSM8K) en la informacion disponible. El autor indica que las metricas pass@1 de HumanEval/MBPP y acc_norm de MMLU solo son relevantes para el modelo base y no se reportan para este checkpoint instruct.

Las unicas metricas reportadas son de evaluacion interna sobre el split de validacion del corpus propio y un golden set de 48 prompts:

| Metrica | Valor |
|---|---|
| val loss | 2,2085 |
| val ppl | 9,1 |
| val bpb (global) | 0,8564 |
| val tokens | 2.003.968 |
| bpb code | 0,6045 |
| bpb codenf | 0,5833 |
| bpb en | 1,1424 |
| bpb git | 0,7662 |
| bpb id | 1,0426 |
| bpb py | 0,6307 |
| bpb pynf | 0,64 |
| bpb tech | 1,0277 |
| golden n | 48 |
| golden indonesian_rate | 0,3333 |
| golden format_rate | 0,10 |
| golden safety_rate | 0,50 |

`bpb` (bits-per-byte) se calcula sobre el split de validacion del corpus propio; menor es mejor. El bpb global mejora respecto al modelo base (0,8909 frente a 0,8564).

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 200 MB en FP16 (100M parametros), en torno a 100-150 MB en cuantizaciones GGUF de 4-8 bits.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es sobrada; tambien funciona en CPU.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con mas de 1 GB de VRAM, e incluso en Raspberry Pi o portatiles sin GPU dedicada usando GGUF.
- Opciones de despliegue: transformers (libreria nativa del repo), llama.cpp y Ollama mediante los ficheros GGUF, ONNX Runtime mediante los pesos ONNX, y text-generation-inference (el repo incluye la etiqueta `text-generation-inference` y `endpoints_compatible`).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Kawi 100M Instruct v1.0.0 | 100,1 M | 1.024 | Apache 2.0 | HF (safetensors, ONNX, GGUF) | From-scratch, bilingue id/en, FIM, experimental |
| SmolLM-135M Instruct | 135 M | 2.048 | Apache 2.0 | HF | Entrenado por HuggingFace, foco en ingles, instruction-following mas solido |
| Qwen2.5-Coder-0.5B Instruct | 494 M | 32.768 | Apache 2.0 | HF | Mayor escala y contexto, especializado en codigo |
| TinyLlama-1.1B Chat | 1,1 B | 2.048 | Apache 2.0 | HF | Entrenado sobre Llama 2, foco en ingles |

No se dispone de datos de benchmarks comparativos publicados para Kawi 100M Instruct en la informacion proporcionada; la comparativa se limita a parametros, contexto, licencia y disponibilidad.

## Limitaciones y advertencias

- Instruction-following debil: indonesian_rate 0,3333 y format_rate 0,10 en el golden set de 48 prompts; el autor lo califica como experimental.
- Degeneracion repetitiva frecuente en prompts dificiles, propia de un modelo de 100M.
- Riesgo alto de alucinacion: el autor advierte que el modelo "suele equivocarse en hechos".
- Contexto muy limitado (1.024 tokens): no apto para tareas que requieran documentos largos, conversaciones extensas o razonamiento multi-paso.
- Cobertura linguistica restringida a codigo, ingles e indonesio; no se documenta soporte de castellano.
- No se documenta soporte de tool calling, agentes, vision ni audio.
- Cuatro iteraciones de SFT no superaron la meseta de rendimiento; el autor lo atribuye a un limite de capacidad del modelo.
- El modelo se publica "tal cual" para investigacion y demos; el autor recomienda verificar siempre las salidas y no usarlo para decisiones importantes.
- Aunque la licencia es Apache 2.0, el corpus de entrenamiento incluye datos con Terms of Use de The Stack y CC BY-SA, lo que puede afectar a la redistribucion de derivados en contextos comerciales; conviene revisar las condiciones de cada fuente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/KawiLM/kawi-100m-instruct
- Modelo base: https://huggingface.co/KawiLM/kawi-100m
- Corpus: https://huggingface.co/datasets/KawiLM/kawi-corpus
- Tokenizador: https://huggingface.co/KawiLM/kawi-tokenizer
- Codigo y pipeline: https://github.com/aryasep-a/Kawi
- Dataset starcoderdata-python-edu: https://huggingface.co/datasets/jon-tow/starcoderdata-python-edu
- Dataset StarCoderData: https://huggingface.co/datasets/bigcode/starcoderdata
- Dataset Stack Exchange filtrado (Common Pile): https://huggingface.co/datasets/common-pile/stackexchange_filtered
- Dataset SmolLM-Corpus: https://huggingface.co/datasets/HuggingFaceTB/smollm-corpus
- Dataset FineWeb-2: https://huggingface.co/datasets/HuggingFaceFW/fineweb-2
- Dataset Wikipedia: https://huggingface.co/datasets/wikimedia/wikipedia
