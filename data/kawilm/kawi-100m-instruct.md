# KawiLM/kawi-100m-instruct

## Resumen

Kawi 100M Instruct v1.0.0 es un modelo de lenguaje causal de 100.092.672 parametros desarrollado por KawiLM, entrenado desde cero (arquitectura, tokenizador y pesos propios, sin destilacion de otros modelos) y afinado mediante SFT bilingue en indonesio e ingles con enfasis en software engineering, programacion y computer engineering. Emplea una arquitectura decoder-only de estilo Llama con RMSNorm, RoPE, SwiGLU y GQA, con 12 capas, dimension 768 y 12 cabezas de atencion (4 cabezas KV), y una ventana de contexto de 2048 tokens.

El modelo se distribuye como una release experimental y "tal cual" para investigacion y demostracion. El propio autor documenta que el instruction-following es debil (indonesian_rate 0.36 y format_rate 0.17 sobre un golden set de 48 prompts) y que tiende a degenerar en repeticiones ante prompts dificiles, un comportamiento atribuido a la capacidad del modelo y no a la falta de datos de SFT (cuatro iteraciones, de 10K a 28.6K pares, sin superar la meseta).

Su relevancia practica es limitada frente a modelos de mayor tamano, pero resulta interesante como caso de estudio de entrenamiento completo desde cero con computo gratuito, con soporte de fill-in-the-middle en el 50% de los documentos de codigo, tokenizador BPE byte-level propio de 32000 tokens con tokens FIM e interfichero, y publicacion abierta de corpus, tokenizador y pipeline.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decoder-only estilo Llama (RMSNorm, RoPE, SwiGLU, GQA) |
| Parametros totales | 100.092.672 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 2048 tokens |
| Tipos de cuantizacion | GGUF (disponible en el repo); ONNX; safetensors en precision de entrenamiento (no se detallan variantes de cuantizacion adicionales) |
| Idiomas soportados | Codigo, ingles (en), indonesio (id) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF, ONNX |
| Capas / dimension / cabezas | 12 / 768 / 12 (4 KV) |
| Tokenizador | BPE byte-level, 32000 tokens, con tokens FIM e interfichero |
| Pasos de entrenamiento | 55 |
| Tamano del repositorio | 1.1 GB |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura transformer decoder-only de estilo Llama con normalizacion RMSNorm, embeddings posicionales rotatorios (RoPE), activacion SwiGLU y atencion con query grouping (GQA, 12 cabezas de query y 4 de key/value). Consta de 12 capas con dimension oculta de 768, lo que da un total de 100,1 millones de parametros. El tokenizador es un BPE byte-level de 32000 tokens entrenado especificamente sobre la mezcla de codigo, ingles e indonesio, e incluye tokens especiales para fill-in-the-middle (FIM) y para delimitacion interfichero.

El corpus de entrenamiento se compone de seis fuentes: starcoderdata-python-edu con puntuacion >= 3 (18%, CC-BY-4.0), StarCoderData de 12 lenguajes (20%, Terms of Use The Stack), StarCoderData de commits, issues y notebooks (7%), Stack Exchange tecnico y Stack Overflow de Common Pile (15%, CC BY-SA), FineWeb-Edu de SmolLM-Corpus (25%, ODC-By 1.0) y FineWeb-2 ind_Latn junto con Wikipedia en indonesio (15%, ODC-By 1.0 / CC BY-SA 4.0). El 50% de los documentos de codigo se entrenaron en formato fill-in-the-middle. Los datos se descontaminaron frente a HumanEval, MBPP y MMLU de ingenieria mediante n-gramas de 13 tokens.

Tras el preentrenamiento se aplico SFT bilingue en cuatro iteraciones, pasando de 10K a 28.6K pares de instruccion-respuesta. El autor indica que el modelo no supero la meseta de rendimiento en instruction-following, atribuyendolo al limite de capacidad de un modelo de 100M. Los shards del corpus estan publicados en el dataset KawiLM/kawi-corpus.

## Capacidades

- Generacion de texto autoregresiva en ingles e indonesio, con soporte de conversacion multi-turno mediante plantilla de chat (`apply_chat_template`).
- Generacion y completado de codigo, con entrenamiento especifico en software engineering y computer engineering.
- Fill-in-the-middle (FIM): capacidad de completar codigo entre un prefijo y un sufijo, gracias a tokens FIM dedicados y al 50% de documentos de codigo entrenados en ese formato.
- Razonamiento basico y respuesta a preguntas tecnicas, apoyado en el 15% de datos de Stack Exchange y Stack Overflow.
- Capacidad multilingue limitada a ingles, indonesio y codigo; no se documenta soporte de otros idiomas.
- No se documenta soporte de tool calling, function calling, uso de agentes, vision, audio ni modo de razonamiento explicito.

## Casos de uso

- **Prototipado de autocompletado de codigo en editor**: el modelo puede usarse como backend local de FIM para completar lineas o bloques entre prefijo y sufijo, gracias a los tokens FIM y al entrenamiento especifico en ese formato, con la ventaja de caber en cualquier GPU de consumo.
- **Asistente de documentacion tecnica en indonesio**: puede redactar explicaciones y comentarios de codigo en indonesio e ingles, aprovechando el 15% de datos de Wikipedia y FineWeb-2 en indonesio, aunque la calidad debe verificarse por la tasa de instruction-following documentada (0.36).
- **Generacion de tests unitarios simples en Python**: el modelo esta entrenado con starcoderdata-python-edu y puede proponer funciones y tests basicos, integrable en scripts de pre-commit o revision local sin coste de API.
- **Investigacion sobre entrenamiento desde cero**: sirve como referencia reproducible para estudiar el efecto del SFT en modelos de 100M, con corpus, tokenizador, pipeline y metricas bpb publicados.
- **Aplicaciones educativas offline**: por su tamano reducido y licencia Apache 2.0, puede desplegarse en entornos sin conexion para practicar programacion en indonesio o ingles, con la advertencia de que el output debe revisarse.
- **Generacion de fragmentos de codigo para notebooks y scripts de analisis**: el corpus incluye commits, issues y notebooks de StarCoderData, lo que lo hace adecuado para sugerencias de bajo riesgo en entornos de desarrollo personal.
- **Evaluacion comparativa de tokenizadores**: el tokenizador BPE propio con tokens FIM e interfichero permite experimentar con metricas de compresion (bpb por dominio: code 0.6045, py 0.6307, git 0.7662) en tareas de investigacion sobre tokenizacion de codigo.

## Benchmarks y rendimiento

El autor publica metricas de validacion sobre su propio corpus y un golden set de 48 prompts, sin resultados comparativos de benchmarks estandar (HumanEval, MBPP, MMLU) en la informacion disponible.

| Metrica | Valor |
|---|---|
| val loss | 2.2085 |
| val ppl | 9.1 |
| val bpb | 0.8564 |
| val tokens | 2.003.968 |
| bpb code | 0.6045 |
| bpb codenf | 0.5833 |
| bpb en | 1.1424 |
| bpb git | 0.7662 |
| bpb id | 1.0426 |
| bpb py | 0.6307 |
| bpb pynf | 0.64 |
| bpb tech | 1.0277 |
| golden n | 48 |
| golden indonesian_rate | 0.36 |
| golden format_rate | 0.17 |
| golden safety_rate | 0.50 |
| bpb base model (referencia) | 0.8909 |

No se han publicado resultados de pass@1 en HumanEval o MBPP ni de acc_norm en MMLU en la informacion disponible, aunque la model card define esas metricas en la descripcion de la tabla.

## Requisitos de hardware

- **VRAM estimada en inferencia**: en FP32, unos 0,4 GB de pesos (100M parametros); en FP16/BF16, unos 0,2 GB; en cuantizacion GGUF de 4 bits, aproximadamente 0,06-0,1 GB, mas el overhead de KV cache para 2048 tokens, que es despreciable.
- **GPU recomendadas**: cualquier GPU de consumo moderna (RTX 3060, RTX 4060, RTX 4090) o incluso CPU; tambien cabe en GPUs de datacenter (A100, H100) sin aprovecharlas.
- **Cabe en consumer GPU**: si, en practicamente cualquier GPU con >= 1 GB de VRAM, y en CPU con llama.cpp o ONNX Runtime.
- **Opciones de despliegue**: transformers (libreria nativa), llama.cpp y Ollama mediante el formato GGUF, ONNX Runtime mediante el formato ONNX, y text-generation-inference (el repo incluye el tag `text-generation-inference` y `endpoints_compatible`).
- **Latencia y throughput**: no disponible. Con 100M parametros y contexto de 2048 tokens se espera una latencia muy baja en GPU de consumo, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| Kawi 100M Instruct | 100,1M | 2048 | code, en, id | Apache 2.0 | Entrenado desde cero, FIM, SFT bilingue; instruction-following debil |
| SmolLM-135M Instruct | 135M | 2048 | en (principalmente) | Apache 2.0 | Entrenado con SmolLM-Corpus; sin soporte nativo de indonesio ni FIM documentado |
| Qwen2.5-0.5B Instruct | 0,5B | 32K | multilingue (incluye indonesio) | Apache 2.0 | Mayor capacidad y contexto, pero 5x parametros y sin entrenamiento especifico en FIM |
| Llama 3.2 1B Instruct | 1,2B | 128K | multilingue | Llama 3.2 Community License | Mucho mayor capacidad y contexto; licencia con restricciones de uso comercial |

La comparativa se basa en caracteristicas publicas conocidas de estos modelos; no hay benchmarks cruzados publicados en la informacion disponible para Kawi 100M Instruct.

## Limitaciones y advertencias

- **Instruction-following debil**: indonesian_rate 0.36 y format_rate 0.17 sobre 48 prompts golden; el autor lo califica como experimental y no apto para decisiones importantes.
- **Degeneracion repetitiva**: frecuente ante prompts dificiles, comportamiento tipico de modelos de 100M; el SFT no supero la meseta tras cuatro iteraciones.
- **Riesgo de alucinacion alto**: modelo pequeno entrenado con computo gratuito; el autor advierte explicitamente de errores factuales.
- **Contexto limitado**: 2048 tokens, insuficiente para conversaciones largas o documentos extensos.
- **Idiomas restringidos**: solo ingles, indonesio y codigo; no hay soporte documentado de castellano ni de otros idiomas.
- **Sesgos**: no se documentan analisis de sesgos; el corpus incluye Stack Exchange y Wikipedia, con los sesgos propios de esas fuentes.
- **Licencia**: Apache 2.0 permite uso comercial, pero las fuentes de datos tienen licencias propias (CC-BY-4.0, CC BY-SA, ODC-By 1.0, Terms of Use The Stack) que pueden imponer obligaciones de atribucion o share-alike sobre derivados del corpus.
- **Seguridad**: safety_rate 0.50 en el golden set, lo que indica que la mitad de los prompts de seguridad no se manejan correctamente; no debe exponerse directamente a usuarios finales sin filtros.
- **Verificacion obligatoria**: el autor recomienda verificar siempre el output antes de usarlo.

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
