# cstr/trocr-medieval-print-GGUF

## Resumen

`cstr/trocr-medieval-print-GGUF` es la conversion al formato GGUF del modelo `medieval-data/trocr-medieval-print`, un `VisionEncoderDecoderModel` de la familia TrOCR especializado en reconocimiento óptico de caracteres (OCR) y reconocimiento de texto manuscrito (HTR) sobre líneas de imprenta medieval. El modelo deriva de `microsoft/trocr-base-handwritten` (MIT) y fue ajustado sucesivamente en `medieval-data/trocr-medieval-latin-caroline` y en el corpus CATMuS/medieval (CC-BY-4.0). El autor de la conversión es `cstr`, y el artefacto se publica bajo licencia MIT.

El modelo resuelve un problema muy concreto: la transcripción automática de líneas de texto impreso medieval en escritura gótica y humanística, un dominio donde los OCR genéricos contemporáneos fallan con frecuencia por la tipografía, las abreviaturas y el deterioro del soporte. Con 333.921.792 parámetros (encoder ViT-B y decoder Transformer de 12 capas), ocupa un tamaño muy manejable para inferencia en CPU.

La relevancia actual del artefacto reside en su formato: es un grafo GGUF específico de CrispEmbed (`general.architecture = trocr`), no compatible con llama.cpp, lo que permite ejecutar el modelo con un runtime ligero en CPU y publicar variantes cuantizadas verificadas etapa por etapa contra la implementación de referencia en PyTorch.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VisionEncoderDecoder (ViT-B encoder + Transformer decoder TrOCR) |
| Parametros totales | 333.921.792 (480 tensores) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (decoder autoregresivo con token de inicio 0, EOS 2 y PAD 1; longitud máxima no especificada en la información) |
| Tipos de cuantizacion | F16 (publicado), Q8_0 (publicado); recetas evaluadas no publicadas: F32, Q6_K, Q5_K, Q4_K, Q4_0, IQ4_NL, Q5_0 |
| Idiomas soportados | la (latín), fr (francés), es (español) |
| Licencia | MIT |
| Formato de pesos | GGUF (formato CrispEmbed, no compatible con llama.cpp) |

Detalles adicionales del encoder y decoder: encoder ViT-B de 12 capas, dimensión 768, 12 cabezas, parches de 16 sobre entrada 384×384, `qkv_bias=false`, GELU exacto, epsilon 1e-12; decoder de 12 capas, dimensión 1024, 16 cabezas, FFN de 4096, `scale_embedding=false`, GELU, layernorm en embeddings, epsilon 1e-5, `lm_head` atado a `dec.d.embed_tokens.weight`. Tokenizador GPT-2 Byte-Level BPE de 50.265 tokens.

## Arquitectura y entrenamiento

El modelo sigue la arquitectura TrOCR de tipo `VisionEncoderDecoderModel`: un encoder de visión ViT-B procesa la imagen de la línea de texto redimensionada a 384×384 (reescalado bilineal de Pillow, normalización con media y desviación 0,5 en RGB) y un decoder Transformer autorregresivo genera la transcripción token a token condicionada por la salida del encoder mediante atención cruzada. El tokenizador es un BPE byte-level de GPT-2 con 50.265 entradas.

El entrenamiento parte de `microsoft/trocr-base-handwritten` (MIT) y se afina en dos fases documentadas: primero sobre `medieval-data/trocr-medieval-latin-caroline` y después sobre el corpus CATMuS/medieval (CC-BY-4.0, no redistribuido). No se detallan en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO. La innovación técnica destacable de esta publicación no está en el modelo en sí, sino en el pipeline de conversión y verificación: la conversión a GGUF reproduce etapa por etapa (169 etapas comparadas con `crispembed-diff`) la salida de `transformers` 4.57.1, con coincidencia exacta de texto decodificado, tokens y argmax en F32 y F16 (coseno mínimo 1.0000000 y ≥ 0.9997 respectivamente).

## Capacidades

- Reconocimiento óptico de caracteres (OCR) sobre líneas de texto impreso medieval.
- Reconocimiento de texto manuscrito (HTR) en escrituras históricas, incluyendo gótica textualis y carolina.
- Transcripción a texto de imágenes de líneas individuales en latín, francés y español.
- Pipeline `image-to-text` con decoder autorregresivo y decodificación greedy.
- No dispone de tool calling, function calling, capacidades de agente, razonamiento multi-paso ni modo de pensamiento.
- No dispone de capacidades de visión general (no es un VLM conversacional): la imagen de entrada es una línea de texto y la salida es su transcripción.
- No soporta entrada de audio ni generación de imagen.

## Casos de uso

- Digitalización masiva de incunables y libros impresos medievales: el modelo procesa líneas segmentadas y devuelve transcripciones listas para indexar en catálogos bibliográficos, aprovechando su ajuste específico sobre escritura de imprenta gótica.
- Proyectos de humanidades digitales con presupuesto de cómputo limitado: al ejecutarse en CPU con el runtime CrispEmbed y pesos Q8_0 de 417,8 MB, permite transcribir lotes de imágenes sin GPU dedicada.
- Integración en pipelines de corpus históricos (por ejemplo, CATMuS/medieval): la verificación etapa por etapa contra PyTorch facilita sustituir la inferencia de `transformers` por un binario nativo en entornos de producción.
- Revisión asistida de transcripciones: el modelo genera una primera transcripción que un paleógrafo corrige, reduciendo el tiempo de catalogación de manuscritos e impresos.
- Extracción de texto para motores de búsqueda académicos: las transcripciones alimentan índices full-text sobre fondos medievales en latín, francés y español.
- Docencia e investigación en paleografía: permite comparar transcripciones automáticas con transcripciones de referencia en ejercicios y estudios de error.
- Despliegue en dispositivos sin GPU (servidores de archivo, Raspberry Pi o portátiles): el formato GGUF y las variantes F16/Q8_0 están pensadas para inferencia en CPU con hilos configurables (los resultados publicados usan 4 hilos de CPU).

## Benchmarks y rendimiento

La model card incluye una barrida de cuantización sobre 3 líneas reales del conjunto de test de CATMuS/medieval, comparando cada receta contra la referencia en PyTorch:

| Receta | Tamano | Lineas iguales a ref | Desajustes de argmax | logits cos_global min | Filas de etapa < 0.999 (por linea) |
|---|---:|---:|---:|---:|---|
| f32 | 1336.5 MB | 3/3 | 0/30 | 1.000000 | [0, 0, 0] |
| f16 | 669.3 MB | 3/3 | 0/30 | 1.000000 | [0, 0, 0] |
| q8_0 | 417.8 MB | 3/3 | 0/30 | 0.999799 | [28, 28, 30] |
| q6_k | 365.4 MB | 2/3 | 8/29 | 0.169462 | [30, 30, 121] |
| q5_k | 336.7 MB | 3/3 | 0/30 | 0.996114 | [58, 64, 64] |
| q4_k | 309.7 MB | 2/3 | 8/29 | 0.173038 | [147, 141, 152] |
| q4_0 | 309.7 MB | 1/3 | 9/29 | 0.183772 | [156, 145, 156] |
| iq4_nl | 309.7 MB | 2/3 | 8/29 | 0.187554 | [152, 141, 154] |
| q5_0 | 336.7 MB | 2/3 | 1/30 | 0.994098 | [66, 68, 136] |

El autor recomienda publicar solo F16 y Q8_0; las recetas de 4 bits y Q5/Q6_K no se recomiendan ni se publican porque alteran el texto decodificado o producen desajustes de argmax. La model card menciona un panel de evaluación CER/WER sobre 60 líneas de test retenidas de CATMuS/medieval (script_type=Print, revisión `e11965909ba89dea89476f665fc4d8541b0bf7a1`, split test de 22.590 líneas), pero los valores numéricos de CER y WER no aparecen en la información disponible.

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible como dato oficial; por tamaño de pesos, F16 (669,3 MB) y Q8_0 (417,8 MB) caben holgadamente en cualquier GPU consumer.
- GPU recomendadas: no se especifican en la información; el modelo está pensado para inferencia en CPU mediante CrispEmbed (los resultados publicados usan 4 hilos de CPU).
- Cabe en GPU consumer: sí, en cualquier GPU con al menos 1 GB de VRAM libre, aunque no es el escenario principal.
- Opciones de despliegue: exclusivamente CrispEmbed (runtime con soporte TrOCR; alias de registro `-m trocr-medieval-print`, `-m trocr-medieval-print-f16`, `-m trocr-medieval-print-q8_0` o ruta local al GGUF). No es compatible con llama.cpp, vLLM, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles como cifras; la model card indica que la inferencia se ejecutó en CPU con 4 hilos y decodificación greedy, sin publicar tiempos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cstr/trocr-medieval-print-GGUF | 333,9 M | no disponible | coincidencia exacta con referencia en F16; Q8_0 con 0/30 desajustes de argmax | MIT | Hugging Face (GGUF para CrispEmbed) |
| medieval-data/trocr-medieval-print | 333,9 M | no disponible | modelo base; misma arquitectura TrOCR | MIT | Hugging Face (pesos transformers) |
| microsoft/trocr-base-handwritten | ~334 M (TrOCR base) | no disponible | referencia general de HTR en inglés; no ajustado a imprenta medieval | MIT | Hugging Face (transformers) |

No se dispone de datos comparativos de CER/WER entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- El formato GGUF es específico de CrispEmbed (`general.architecture = trocr`) y no es compatible con llama.cpp ni con runtimes GGUF estándar.
- Solo se recomiendan y publican las variantes F16 y Q8_0; las recetas de 4 bits, Q5 y Q6_K alteran el texto decodificado o producen desajustes de argmax y no deben usarse en producción.
- El modelo está especializado en líneas de texto medieval impreso (y, por herencia del ajuste, manuscrito); no es un OCR genérico y puede degradarse en otros dominios o idiomas.
- Los idiomas declarados son latín, francés y español; no hay evidencia de cobertura fuera de esos idiomas.
- Riesgo de alucinación en transcripciones: como todo modelo generativo autorregresivo, puede producir caracteres o palabras plausibles pero incorrectas en zonas dañadas o ilegibles; se recomienda revisión humana en material patrimonial.
- La evaluación publicada se basa en un conjunto reducido (3 líneas para la barrida de cuantización y 60 líneas para el panel CER/WER, cuyos valores no se detallan), por lo que la generalización a otros fondos no está cuantificada.
- El corpus de entrenamiento CATMuS/medieval es CC-BY-4.0 y no se redistribuye; el uso debe respetar la atribución correspondiente además de la licencia MIT del artefacto.
- No se documentan sesgos específicos ni análisis de errores por tipo de escritura más allá de la mención a fallos de las recetas cuantizadas en textualis.

## Enlaces

- Hugging Face: https://huggingface.co/cstr/trocr-medieval-print-GGUF
- Modelo base: https://huggingface.co/medieval-data/trocr-medieval-print
- Modelo original de TrOCR: https://huggingface.co/microsoft/trocr-base-handwritten
- Runtime CrispEmbed: https://github.com/CrispStrobe/CrispEmbed
- Corpus CATMuS/medieval: no disponible como enlace directo en la información proporcionada (referenciado en la model card como `CATMuS/medieval`, revisión `e11965909ba89dea89476f665fc4d8541b0bf7a1`)
