# HLDKNotFound/qwen3-vl-medical-bpe-union

## Resumen

`HLDKNotFound/qwen3-vl-medical-bpe-union` es un tokenizador byte-level BPE publicado por el usuario HLDKNotFound que fusiona dos vocabularios previos: un tokenizador inglés derivado de Qwen3-VL (fase 1, 68.531 tokens) y un tokenizador médico entrenado sobre texto PMC OA (fase 2, 32.768 tokens). No es un modelo de lenguaje, sino un componente de tokenización que se distribuye en formato `tokenizer.json` para su uso con la librería Transformers.

El problema que aborda es el coste de tokenización de terminología biomédica en modelos Qwen3-VL: la unión reduce un 14,67% el número de tokens por término médico frente a la fase 1 y mantiene un 0,00% de reducción en oraciones generales, es decir, conserva el comportamiento del tokenizador inglés original mientras mejora la eficiencia en texto clínico. El vocabulario resultante tiene 81.555 tokens, con 86.614 merges BPE deduplicados y 19.744 tokens compartidos entre ambas fases.

Es relevante ahora porque permite adaptar pipelines de Qwen3-VL a dominios médicos sin reentrenar el modelo: basta sustituir el tokenizador y remapear los IDs mediante el archivo `union_map.json` incluido. La publicación tiene 0 descargas y 0 likes en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tokenizador byte-level BPE (no es un modelo de lenguaje) |
| Parametros totales | no disponible (vocabulario de 81.555 tokens) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (depende del modelo al que se acople) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en |
| Licencia | no disponible |
| Formato de pesos | tokenizer.json, tokenizer_config.json, special_tokens_map.json |

## Arquitectura y entrenamiento

El tokenizador es una unión de vocabularios byte-level BPE. La fase 1 proviene de `HLDKNotFound/qwen3-vl-4b-english-tokens` (commit `b069dcaff15599953495b5f8cad0bad142041c4f`, vocabulario de 68.531 tokens, podado a tokens ingleses de Qwen3-VL); la fase 2 proviene de `HLDKNotFound/pmc-oa-medical-bpe-32k-official` (commit `eed66b118c571b67b0396cf21e4bbaa15018e013`, vocabulario de 32.768 tokens entrenado sobre texto médico de PMC OA).

La construcción deduplica cadenas de tokens, renumera los IDs y fusiona las listas de merges de ambas fuentes. El resultado tiene 81.555 tokens: 19.744 en la intersección, 48.787 exclusivos de la fase 1 y 13.024 exclusivos de la fase 2. El modelo de unión contiene 81.525 tokens más 30 tokens añadidos (18 especiales, 256 tokens de byte y 0 reservados) y 81.269 tokens de merge BPE; de los 86.614 merges finales se eliminaron 13.765 duplicados. El pre-tokenizador es `phase1`, el orden de merges es `phase1_first` y el normalizador es `none`. El tamaño no se fuerza a una potencia de dos.

## Capacidades

- Tokenización byte-level BPE de texto en inglés con soporte de texto biomédico y clínico.
- Round-trip sin pérdida verificado en 70 frases y términos de prueba.
- Reducción del 14,67% de tokens por término médico frente a la fase 1 y del 15,42% de tokens en oraciones generales frente a la fase 2.
- Vocabulario de 81.555 tokens con 11 de 155 términos médicos de prueba codificados como token único (frente a 1/155 en fase 1 y 15/155 en fase 2).
- Compatible con la API `AutoTokenizer` de Transformers.
- Incluye `union_map.json` para traducir IDs antiguos de fase 1 y fase 2 a los IDs de la unión.
- No incluye capacidades de generación, razonamiento, visión ni tool calling: es exclusivamente un tokenizador.

## Casos de uso

- Sustitución del tokenizador en pipelines Qwen3-VL para dominio médico: se carga el tokenizador de la unión y se remapean los IDs con `union_map.json`, reduciendo el coste de codificación de informes clínicos sin modificar los pesos del modelo.
- Procesamiento de literatura biomédica PMC OA: con 22.071.874 tokens en el split de validación frente a 22.836.170 del Qwen3-VL-4B original (3,35% de reducción), resulta adecuado para indexar y entrenar sobre corpus científicos.
- Sistemas de pregunta-respuesta visual médica (VQA): en SLAKE reduce un 1,55% en preguntas, un 5,24% en respuestas y un 2,18% en pares pregunta-respuesta; en VQA-RAD, un 4,34%, 6,32% y 4,74% respectivamente; en PathVQA, un 5,80%, 7,62% y 6,22%.
- Extracción de entidades clínicas: la mejora de 3,6065 a 3,0774 tokens por término médico reduce la longitud de secuencia en tareas de NER biomédico.
- Ajuste fino eficiente en dominios médicos: secuencias más cortas permiten mayor tamaño de lote efectivo con el mismo presupuesto de contexto.
- Evaluación comparativa de tokenizadores: el repositorio incluye `report.json` y `validation_comparison.json` para reproducir las métricas de alcanzabilidad y recuento de tokens.

## Benchmarks y rendimiento

| Metrica | Fase 1 | Fase 2 | Union |
|---|---:|---:|---:|
| Terminos medicos, tokens/termino | 3,6065 | 2,7935 | 3,0774 |
| Terminos medicos, token unico | 1/155 | 15/155 | 11/155 |
| Frases medicas, caracteres/token | 5,3156 | 6,1649 | 5,6415 |
| Frases generales, caracteres/token | 5,8674 | 4,9626 | 5,8674 |

| Corpus / campo | Ejemplos | Palabras | Qwen3-VL-4B original | Fase 1 | Fase 2 | Union | Reduccion union vs original |
|---|---:|---:|---:|---:|---:|---:|---:|
| PMC OA validation | 2.708 | 13.951.090 | 22.836.170 | 23.504.477 | 20.862.167 | 22.071.874 | 3,35% |
| SLAKE / question | 7.033 | 56.442 | 67.386 | 67.432 | 68.827 | 66.342 | 1,55% |
| SLAKE / answer | 7.033 | 9.914 | 13.998 | 13.998 | 13.672 | 13.264 | 5,24% |
| SLAKE / question_newline_answer | 7.033 | 59.323 | 81.384 | 81.430 | 89.532 | 79.606 | 2,18% |
| VQA-RAD / question | 2.244 | 15.291 | 19.926 | 19.937 | 18.972 | 19.062 | 4,34% |
| VQA-RAD / answer | 2.244 | 3.619 | 5.285 | 5.291 | 4.820 | 4.951 | 6,32% |
| VQA-RAD / question_newline_answer | 2.244 | 16.666 | 25.283 | 25.300 | 26.036 | 24.085 | 4,74% |
| PathVQA / question | 32.632 | 203.318 | 295.922 | 295.959 | 278.430 | 278.750 | 5,80% |
| PathVQA / answer | 32.632 | 58.236 | 87.869 | 87.884 | 78.843 | 81.170 | 7,62% |
| PathVQA / question_newline_answer | 32.632 | 228.922 | 383.805 | 383.857 | 389.905 | 359.934 | 6,22% |

Alcanzabilidad de tokens: 99,40% de tokens de merge de fase 1 (67.842/68.249) y 82,36% de tokens de merge de fase 2 (26.740/32.466). Verificación de vocabulario completo: `True`. Round-trip sin pérdida en 70 pruebas: `True`.

## Requisitos de hardware

- Al ser un tokenizador, la inferencia se ejecuta en CPU; no requiere VRAM ni GPU.
- El coste de memoria es el del vocabulario: 81.555 tokens y 86.614 merges, del orden de decenas de megabytes en memoria del proceso.
- Puede utilizarse en cualquier máquina que ejecute Transformers o una implementación BPE compatible.
- Opciones de despliegue: el propio repositorio distribuye `tokenizer.json` y `tokenizer_config.json`, por lo que es compatible con `AutoTokenizer`, vLLM, TGI y llama.cpp siempre que la implementación soporte el formato de tokenizador de Qwen.
- Latencia y throughput: no disponibles; dependen del modelo al que se acople el tokenizador, no de este componente.

## Comparativa con modelos similares

| Tokenizador | Vocabulario | Origen | Terminos medicos (tokens/termino) | Licencia |
|---|---:|---|---:|---|
| Union (este repositorio) | 81.555 | Union de fase 1 inglés + PMC OA médico | 3,0774 | no disponible |
| Phase 1 (`qwen3-vl-4b-english-tokens`) | 68.531 | Qwen3-VL podado a inglés | 3,6065 | no disponible |
| Phase 2 (`pmc-oa-medical-bpe-32k-official`) | 32.768 | PMC OA médico | 2,7935 | no disponible |
| Qwen3-VL-4B original (`Qwen/Qwen3-VL-4B-Instruct`) | no disponible | Qwen | no disponible | licencia del modelo base |

La unión sacrifica 10,16% de tokens médicos frente a la fase 2 a cambio de mantener las oraciones generales idénticas a la fase 1 (0,00% de reducción), lo que evita degradar el rendimiento en inglés general al aplicar el tokenizador a un pipeline Qwen3-VL existente.

## Limitaciones y advertencias

- Licencia no disponible: no se especifica el término legal de uso, por lo que no se puede asumir uso comercial sin consultar al autor o los repositorios de origen.
- Solo idioma inglés (`en`); no hay soporte declarado para castellano ni otros idiomas.
- La reordenación de IDs es incompatible con modelos entrenados con los IDs originales de Qwen3-VL: cualquier embedding o matriz de salida debe remapearse mediante `union_map.json` y recalibrarse.
- Alcanzabilidad de tokens de la fase 2 reducida al 82,36% (26.740/32.466), lo que implica que aproximadamente 5.726 tokens de merge médicos no son alcanzables por codificación de su texto decodificado en el tokenizador de unión.
- El normalizador es `none`, por lo que no se aplica normalización Unicode ni de espacios; el pre-tokenizador es `phase1`, lo que puede afectar a la segmentación de texto médico con formatos particulares.
- No se han publicado evaluaciones de calidad downstream (perplejidad, precisión en tareas médicas con los pesos remapeados): las métricas disponibles son exclusivamente de recuento de tokens y alcanzabilidad.
- Repositorio con 0 descargas y 0 likes; no hay evidencia de uso en producción ni mantenimiento continuado.

## Enlaces

- Hugging Face: https://huggingface.co/HLDKNotFound/qwen3-vl-medical-bpe-union
- Tokenizador de fase 1: https://huggingface.co/HLDKNotFound/qwen3-vl-4b-english-tokens
- Tokenizador de fase 2: https://huggingface.co/HLDKNotFound/pmc-oa-medical-bpe-32k-official
- Informe de validación: https://huggingface.co/datasets/HLDKNotFound/medical-tokenizer-validation-comparison
- Modelo base de referencia: https://huggingface.co/Qwen/Qwen3-VL-4B-Instruct
