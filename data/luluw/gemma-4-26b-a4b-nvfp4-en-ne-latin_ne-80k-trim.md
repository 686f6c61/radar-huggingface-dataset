# luluw/Gemma-4-26B-A4B-NVFP4-en-ne-latin_ne-80k-trim

## Resumen

Gemma-4-26B-A4B-NVFP4-en-ne-latin_ne-80k-trim es una variante optimizada de `nvidia/Gemma-4-26B-A4B-NVFP4`, que a su vez deriva de `google/gemma-4-26B-A4B-it` (Google DeepMind). El cambio principal introducido por el autor (luluw) es un recorte de vocabulario de 262.144 a 81.920 tokens, especializado en ingles, nepalí (devanagari y nepalí romanizado), codigo fuente y matematicas, manteniendo intactos los pesos cuantizados en NVFP4.

El modelo conserva la arquitectura original de Gemma 4 (26B totales con 4B activos, formato MoE) y el checkpoint cuantizado en NVFP4 para GPUs NVIDIA Blackwell. La reducción de vocabulario elimina 507.510.784 parametros del embedding y de la cabeza de salida, disminuyendo el tamano del checkpoint de 18,78 GB a 17,77 GB sin reentrenar los embeddings (las filas supervivientes se copian literalmente).

Es relevante para desarrolladores que despliegan Gemma 4 en entornos donde el vocabulario completo supone un coste innecesario en memoria (embeddings ligados y head de salida) y donde el trafico real se concentra en ingles, nepalí, codigo o matematicas, con una perdida de fertilidad (tokens por cada 1.000 caracteres) inferior al 3 % en la mayoria de fuentes evaluadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (heredada de Gemma 4); pesos cuantizados NVFP4 |
| Parametros totales | 26B (modelo base `gemma-4-26B-A4B-it`); se eliminan 507.510.784 param. de embedding/head con el recorte |
| Parametros activos | 4B (A4B, segun el nombre del base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (expertos, escaleras, router, atencion y vision tower bit-a-bit identicos al checkpoint de NVIDIA) |
| Idiomas soportados | Ingles y nepalí (devanagari y romanizado); codigo multi-lenguaje, matematicas y emoji preservados; el resto de scripts solo via byte fallback |
| Licencia | Apache 2.0 (enlace oficial de Google: `https://ai.google.dev/gemma/apache_2`) |
| Formato de pesos | safetensors, libreria Model Optimizer, configuracion `hf_quant_config.json` |
| Tamano del vocabulario | 81.920 tokens (original: 262.144) |
| Tamano del checkpoint | 17,77 GB (original: 18,78 GB) |
| Embedding / head | `[81920, 2816]` (ligado) |
| Tamano del repo | 17,8 GB |
| Descargas / likes | 84 / 1 (a fecha de la ficha) |
| Creado / actualizado | 2026-12-24 / 2026-12-26 |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de `google/gemma-4-26B-A4B-it`: un transformer MoE con 26B parametros totales y 4B activos por token, con torre de vision y soporte de razonamiento (thinking mode), tool calling y chat template. Sobre esa base, NVIDIA produjo el checkpoint NVFP4 (`nvidia/Gemma-4-26B-A4B-NVFP4`), en el que expertos, escaleras de cuantizacion, router, capas de atencion y vision tower se mantienen en cuantizacion de 4 bits (NVFP4).

El autor (luluw) aplica un recorte de vocabulario sin reentrenamiento: se conservan las filas del embedding y de la cabeza de salida para los tokens que sobreviven (copiadas literalmente) y se descartan las demas, reduciendo la matriz ligada de `[262144, 2816]` a `[81920, 2816]`. La seleccion de tokens es mayoritariamente forzada (tokens especiales, 256 tokens de byte, ASCII corto, operadores, palabras clave de Python/SQL/shell/LaTeX, todos los emoji y todo lo que aparece en renders de chat template); el resto se elige por frecuencia ponderada con cierre de merges, con unas ponderaciones por fuente que van de 0,25 (ingles), 0,20 (nepalí devanagari), 0,15 (archivo nepalí propio) hasta 0,04-0,06 (matematicas) y 0,05 (render de chat). El tokenizador es BPE estilo SentencePiece con byte fallback: el vocabulario y los merges se podan, el byte fallback se mantiene y no hay `<unk>`. Los IDs de tokens especiales, chat, thinking, tool-call, imagen y audio se conservan y se reasignan en `config.json` y `generation_config.json`.

## Capacidades

- Generacion de texto en ingles y nepalí (devanagari y romanizado) con fertilidad casi identica a la del modelo original (ratio 1,001-1,030 en fuentes de ingles, nepalí, Python, codigo multi-lenguaje, instrucciones y razonamiento de codigo).
- Generacion de codigo en Python, JS/TS, C/C++, Java, Go, Rust, shell, SQL, HTML/CSS, JSON, YAML y Markdown.
- Razonamiento matematico y LaTeX (simbolos de matematicas, flechas, box-drawing y griego preservados).
- Tool calling y function calling (tokens especiales originales conservados y remapeados).
- Razonamiento multi-paso y capacidades de agente (heredadas del base con thinking mode).
- Emoji completo (1.691 tokens, incluidos ZWJ, tonos de piel, banderas, keycap y tags).
- Capacidades multimodales heredadas del base (torre de vision intacta en cuantizacion NVFP4), aunque la model card no detalla el uso multimodal tras el recorte.
- Renders de chat-template identicos al modelo original (129/129 comprobados).
- Decodificacion round-trip identica al original en todos los conjuntos evaluados.

## Casos de uso

- Atencion al cliente en ingles y nepalí: el modelo conserva el 98,17 % de ocurrencias de ingles y el 99,47 % de nepalí devanagari, por lo que las conversaciones multi-turno con contexto largo mantienen la calidad de tokenizacion del base.
- Generacion de codigo en produccion: soporta tool calling y una fertilidad de 1,015-1,017 en Python y codigo multi-lenguaje, adecuado para integrar en pipelines de CI/CD que generen tests, parches o revisiones de PR.
- Copiloto de codigo especializado en shell, JSON, YAML y Markdown: aunque la fertilidad aumenta aqui (ratio 1,245), sigue siendo un caso viable porque se preservan todas las palabras clave y operadores.
- Asistentes de razonamiento matematico y LaTeX: ratios 1,010-1,013 en MetaMath y OpenR1, con simbolos matematicos completos, lo que permite resolver problemas paso a paso con thinking mode.
- Traduccion y procesamiento de texto nepalí (devanagari y romanizado), incluido tratamiento de nombres y transcripciones en alfabeto latino, un nicho raramente cubierto por modelos grandes.
- Despliegue en produccion sobre GPUs NVIDIA Blackwell con cuantizacion NVFP4: 17,77 GB de checkpoint permiten tener varias instancias por nodo B200 o RTX Blackwell, con la ventaja de que el vocabulario reducido elimina 507M parametros de embedding/head que no aportan al trafico real.
- Uso como modelo de vision-lenguaje ligero en entornos ingleses/nepalíes: la torre de vision se conserva bit-a-bit, por lo que OCR o descripcion de imagenes en ingles funcionan sin cambios respecto al base.
- Agentes con tool calling en escenarios de codigo o analisis de datos: el chat template y los tokens de tool-call son identicos a los originales, lo que facilita migrar prompts y evaluaciones existentes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks tipicos (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card solo reporta metricas del propio proceso de recorte de vocabulario (fertilidad, porcentaje de ocurrencias preservadas, integridad de chat template).

| Metrica (recorte de vocabulario) | Original | Recortado | Ratio |
|---|---|---|---|
| Tokens/1.000 car. - ingles | 229,5 | 236,4 | 1,030 |
| Tokens/1.000 car. - nepalí FineWeb-2 | 344,6 | 344,8 | 1,001 |
| Tokens/1.000 car. - nepalí archivo propio | 291,9 | 294,3 | 1,008 |
| Tokens/1.000 car. - Python | 291,4 | 296,3 | 1,017 |
| Tokens/1.000 car. - codigo multi-lenguaje | 246,4 | 250,1 | 1,015 |
| Tokens/1.000 car. - instrucciones codigo | 256,5 | 259,0 | 1,010 |
| Tokens/1.000 car. - razonamiento codigo | 265,6 | 267,3 | 1,006 |
| Tokens/1.000 car. - shell/JSON/YAML/Markdown | 308,4 | 384,0 | 1,245 |
| Tokens/1.000 car. - matematicas MetaMath | 334,2 | 338,6 | 1,013 |
| Tokens/1.000 car. - matematicas OpenR1 | 363,2 | 366,7 | 1,010 |
| Tokens/1.000 car. - chat template | 257,0 | 257,4 | 1,001 |

| Check | Resultado |
|---|---|
| Tokens especiales preservados | 24 / 24 |
| Renders de chat template identicos | 129 / 129 |
| Round-trip de codificacion | identico en todas las fuentes |
| Fuentes bajo el limite 1,15 | todas salvo shell/JSON/YAML/Markdown |

## Requisitos de hardware

- El checkpoint ocupa 17,77 GB en NVFP4; la VRAM de inferencia depende del contexto y del runtime, pero se recomienda un minimo de 24 GB para uso holgado.
- La model card indica explicitamente el uso en GPUs NVIDIA Blackwell (el formato NVFP4 requiere soporte hardware de cuantizacion de 4 bits con escalas de bloque).
- Opciones de GPU: NVIDIA B200, RTX 5090 / Blackwell consumer (con soporte NVFP4 en los kernels de vLLM/TensorRT-LLM); en GPUs no Blackwell la ejecucion de NVFP4 nativo no esta garantizada.
- No cabe en GPUs consumer Ampere/Ada en formato NVFP4 nativo; para RTX 3090/4090 habria que recurrir a conversiones a otros formatos de cuantizacion (no proporcionadas en este repo).
- Opciones de despliegue: el repo usa la libreria Model Optimizer de NVIDIA; se infiere compatibilidad con vLLM / TensorRT-LLM para NVFP4, aunque no se documenta explicitamente en la model card.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Vocabulario | Cuantizacion | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|---|
| Gemma-4-26B-A4B-NVFP4-en-ne-latin_ne-80k-trim (este) | 26B total / 4B activos | 81.920 | NVFP4 | Apache 2.0 | safetensors (Model Optimizer) | HF, 84 descargas |
| nvidia/Gemma-4-26B-A4B-NVFP4 (original) | 26B total / 4B activos | 262.144 | NVFP4 | Apache 2.0 | safetensors | HF, checkpoint 18,78 GB |
| google/gemma-4-26B-A4B-it (base) | 26B total / 4B activos | 262.144 | bf16 (base) | Gemma/Apache 2.0 | safetensors | HF, Google DeepMind |

La ventaja principal del recortado es el ahorro de 1 GB de checkpoint y 507M parametros de embedding/head con una perdida de fertilidad minima en los idiomas y dominios objetivo. El principal coste es la perdida de cobertura nativa para CJK, cirilico, arabe, otros idiomas indicos, tailandes y hebreo, que pasan a tokenizarse via byte fallback con muchos mas tokens.

## Limitaciones y advertencias

- El vocabulario recortado degrada significativamente la tokenizacion de idiomas no incluidos (CJK, cirilico, arabe, tailandes, hebreo, otros indicos, acentos mas alla de Latin-1): el texto sigue siendo codificable gracias al byte fallback, pero consume muchos mas tokens y, por tanto, mas contexto y latencia.
- En shell, JSON, YAML y Markdown la fertilidad empeora un 24,5 % (ratio 1,245); el autor lo atribuye a la eliminacion intencionada de comentarios no ingleses.
- Al no haber reentrenamiento, las filas de embedding de los tokens conservados son identicas al original y las descartadas se pierden: no hay adaptacion al corpus especifico mas alla de la seleccion de tokens.
- La configuracion de cuantizacion (NVFP4) es la misma que la del checkpoint de NVIDIA; no se ha verificado en la informacion disponible que el remapeo de IDs de tokens especiales en `config.json` y `generation_config.json` sea compatible con todos los runtimes (vLLM, TensorRT-LLM, etc.).
- Algunos splits de texto originales cambian ligeramente (en torno al 1 % mas de tokens, sin perdida de texto) cuando todos los tokens sobreviven al recorte.
- El modelo solo soporta oficialmente ingles y nepali (devanagari y romanizado); el resto de idiomas debe tratarse como no soportado en produccion.
- Riesgos de alucinacion y sesgos: heredados del modelo base Gemma 4, no evaluados por el autor del recorte.
- Restricciones de licencia: Apache 2.0, con enlace oficial a la licencia de Google (`https://ai.google.dev/gemma/docs/gemma_4_license`); no se han identificado clausulas adicionales en la model card, pero conviene revisar la licencia del base.
- El modelo esta orientado a GPUs NVIDIA Blackwell; en otra hardware el uso no esta soportado de forma nativa.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/luluw/Gemma-4-26B-A4B-NVFP4-en-ne-latin_ne-80k-trim
- Modelo base NVFP4 de NVIDIA: https://huggingface.co/nvidia/Gemma-4-26B-A4B-NVFP4
- Modelo base original: https://huggingface.co/google/gemma-4-26B-A4B-it
- Coleccion Gemma 4 en Hugging Face: https://huggingface.co/collections/google/gemma-4
- Repositorio GitHub de Google Gemma: https://github.com/google-gemma
- Blog de lanzamiento de Gemma 4: https://blog.google/innovation-and-ai/technology/developers-tools/gemma-4/
- Documentacion de Gemma: https://ai.google.dev/gemma/docs/core
- Technical Report (arXiv:2607.02770): https://arxiv.org/abs/2607.02770
- Licencia Apache 2.0 de Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Pagina de Gemma en Google DeepMind: https://deepmind.google/models/gemma/
- Dataset de recorte de vocabulario: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming, https://huggingface.co/datasets/codeparrot/codeparrot-clean, https://huggingface.co/datasets/ise-uiuc/Magicoder-OSS-Instruct-75K, https://huggingface.co/datasets/m-a-p/CodeFeedback-Filtered-Instruction, https://huggingface.co/datasets/nvidia/OpenCodeReasoning, https://huggingface.co/datasets/meta-math/MetaMathQA, https://huggingface.co/datasets/open-r1/OpenR1-Math-220k
