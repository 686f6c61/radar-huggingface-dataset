# na-dev-12/Qwen3-4B-Instruct-2507-MLX-4bit-AWQ-Audited

## Resumen

Qwen3-4B-Instruct-2507-MLX-4bit-AWQ-Audited es una cuantizacion 4-bit en formato MLX del modelo Qwen/Qwen3-4B-Instruct-2507, publicada por el usuario na-dev-12. El modelo emplea cuantizacion AWQ (Activation-aware Weight Quantization) manteniendo exactamente el mismo numero de bytes de tensores que la version estandar round-to-nearest de mlx-community (2.262.920.192 bytes, 4,501 bits por peso, 904 tensores), e incluye una auditoria determinista de cuatro partes: perplejidad en WikiText-2, evaluacion completa de ARC-Easy en tres formatos, una comparacion de comportamiento greedy frente a BF16 con 40 prompts y una suite de 270 ensayos de recuperacion en contexto largo con distintos modos de cuantizacion de KV-cache.

El modelo esta disenado para ejecucion en Apple Silicon mediante la libreria MLX y resuelve el problema de desplegar un modelo de 4B parametros con calidad cercana a BF16 en hardware de consumo con memoria unificada limitada. Su relevancia radica en que documenta de forma reproducible el compromiso entre perplejidad y rendimiento downstream a 4 bits, y aporta una regla practica sobre KV-cache: usar 8 bits en lugar de 4 bits cuando la exactitud de numeros o identificadores es critica. La licencia es Apache 2.0 y el unico idioma declarado es ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Qwen3-4B-Instruct-2507); no se detallan mas especificaciones de arquitectura en la informacion disponible |
| Parametros totales | No disponible (el recuento de parametros no esta verificado; no se infiere del tamano de pesos) |
| Parametros activos | No aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | No disponible como limite oficial; la auditoria cubre hasta ~17.100 tokens |
| Tipos de cuantizacion | 4-bit AWQ (MLX); KV-cache soporta bfloat16 nativo, 8-bit y 4-bit |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria MLX) |

## Arquitectura y entrenamiento

El modelo es una cuantizacion AWQ 4-bit del checkpoint Qwen/Qwen3-4B-Instruct-2507 (revision cdbee75f17c01a7cc42f958dc650907174af0554), realizada con `mlx_lm.quant.awq`. La calibracion AWQ se aplico bloque a bloque minimizando el error cuadratico medio de salida sobre 128 ventanas de 512 tokens del conjunto de entrenamiento de WikiText-2. En 1 de los 36 bloques (model.layers.0) el MSE no mejoro y se recurrio a round-to-nearest, de modo que las capas 1 a 35 quedan modificadas respecto a la cuantizacion estandar. El resultado conserva exactamente los mismos bytes de tensores que la version round-to-nearest de mlx-community: 2.262.920.192 bytes, 4,501 bits por peso, 904 tensores, 2,263 GB decimales (2,11 GiB), sin valores no finitos ni escalas nulas.

No se dispone de informacion sobre el entrenamiento del modelo base (numero de tokens, composicion del dataset, RLHF/DPO) en la documentacion proporcionada. La innovacion destacable de esta publicacion es la auditoria determinista de cuatro partes: perplejidad en WikiText-2 test (62 articulos, 613 ventanas, 298.263 objetivos), evaluacion completa de ARC-Easy con n = 2.376 en tres formatos de prompt, comparacion greedy de 40 prompts frente a BF16 y una suite de 270 ensayos de needle-in-a-haystack con codigos exactos de 6 digitos en tres niveles de contexto (~4,1K, ~8,5K y ~17,1K tokens) y tres modos de KV-cache.

## Capacidades

- Generacion de texto conversacional en ingles.
- Razonamiento y resolucion de problemas aritmeticos sencillos (la auditoria incluye problemas verbales como el de los pajaros en la valla).
- Comprension de formato de instrucciones (listas separadas por comas, transformaciones de cadenas como invertir palabras).
- Recuperacion de informacion exacta en contexto largo: en los ensayos de needle-in-a-haystack con KV-cache de 8 bits o bfloat16 nativo se alcanza 90/90 aciertos hasta ~17,1K tokens.
- Soporte de KV-cache cuantizado configurable (bfloat16 nativo, 8-bit y 4-bit con `kv_group_size = 64`).
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito en la informacion disponible.

## Casos de uso

- Despliegue local en Apple Silicon: el modelo cabe en memoria unificada de equipos Mac con 8 GB o mas gracias a sus 2,11 GiB de pesos en 4 bits, y se ejecuta con la libreria MLX sin necesidad de GPU dedicada.
- Extraccion exacta de identificadores y numeros en documentos largos: con `kv_bits = 8` el modelo recupera codigos de 6 digitos con 90/90 aciertos hasta ~17,1K tokens, lo que lo hace adecuado para tareas de extraccion de campos en contratos, facturas o registros.
- Evaluacion comparativa de tecnicas de cuantizacion: la publicacion incluye scripts y datos de auditoria (perplejidad, ARC-Easy, diff greedy, KV-cache) que sirven como referencia reproducible para investigadores que comparan AWQ frente a round-to-nearest.
- Asistente conversacional en ingles para entornos con recursos limitados: el modelo mantiene 39/40 aciertos en la auditoria greedy de 40 prompts, con 27/40 coincidencias exactas frente a BF16, lo que indica calidad cercana a la version sin cuantizar.
- Prototipado de pipelines de generacion de texto en macOS: integrable mediante la libreria MLX y el ecosistema `mlx_lm`, adecuado para pruebas de concepto antes de escalar a despliegues en servidor.
- Generacion de respuestas con formato controlado: la auditoria muestra que respeta formatos solicitados (por ejemplo, listas separadas por comas) donde BF16 fallaba, lo que resulta util en tareas de formateo estructurado.
- Investigacion sobre cuantizacion de KV-cache: los datos de 270 ensayos permiten decidir entre KV de 8 bits y 4 bits segun el requisito de exactitud, util para ingenieros que ajustan memoria en inferencia de contexto largo.

## Benchmarks y rendimiento

| Benchmark | AWQ 4-bit | Community 4-bit | BF16 |
|---|---|---|---|
| WikiText-2 test PPL (menor es mejor) | 14,1972 | 14,0800 | 12,9586 |
| ARC-Easy test, bare-letter (n = 2.376) | 2.249 | 2.232 | No disponible en el texto |
| ARC-Easy test, spaced prompts | +10 vs Community (p = 0,1934) | Referencia | No disponible |
| ARC-Easy test, bold prompts | +1 vs Community (p = 1,0000) | Referencia | No disponible |
| Auditoria greedy 40 prompts (aprobados) | 39/40 | 38/40 | 38/40 |
| Coincidencia exacta de texto (40 prompts) | 27/40 (67,5%) | 25/40 | No disponible |
| Needle-in-a-haystack KV 8-bit (90 ensayos) | 90/90 | 90/90 | 90/90 |
| Needle-in-a-haystack KV 4-bit (30 ensayos por modelo) | 29/30 | 26/30 | 25/30 |

Datos adicionales: la perplejidad AWQ 4-bit es +0,00829 nats superior a Community 4-bit (IC 95% agrupado por 62 articulos: [+0,00478, +0,01161]) y +1,2387 PPL superior a BF16. En ARC-Easy, AWQ 4-bit supera a Community 4-bit en +17 preguntas netas (+0,72 pp, 33 victorias frente a 16 derrotas, p exacto de McNemar = 0,0213, p ajustado por Holm = 0,0639). La dispersion entre los tres formatos de prompt se reduce de 11 preguntas en Community 4-bit a 5 en AWQ 4-bit (2 en BF16). En la auditoria greedy, AWQ 4-bit no presenta regresiones automaticas de aprobado a fallo frente a BF16, mejora en `fmt_02` (BF16 omitia las comas) y evita la regresion de Community 4-bit en `log_05`. El fallo compartido `fmt_05` (invertir "bridge") afecta a los tres modelos.

## Requisitos de hardware

- VRAM/memoria estimada para inferencia: los pesos ocupan 2,11 GiB (2,263 GB decimales) en 4 bits; el total depende del KV-cache y del contexto. No se proporcionan cifras de memoria total en la informacion disponible.
- GPU recomendadas: el modelo esta orientado a Apple Silicon mediante MLX; no se documentan GPU NVIDIA recomendadas.
- Compatibilidad con GPU de consumo: si, en equipos Apple Silicon con memoria unificada suficiente para los pesos mas el KV-cache (2,11 GiB solo de pesos); no se especifican modelos concretos de chip.
- Opciones de despliegue: libreria MLX (`mlx_lm`); no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Configuracion de KV-cache: se recomienda `kv_bits = 8` y `kv_group_size = 64` para tareas que requieran exactitud numerica; `kv_bits = 4` reduce memoria pero provoca fallos (10/90 en la suite de needle-in-a-haystack).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Rendimiento destacado |
|---|---|---|---|---|---|
| na-dev-12/Qwen3-4B-Instruct-2507-MLX-4bit-AWQ-Audited | No disponible (base 4B) | No disponible (auditado hasta ~17,1K) | 4-bit AWQ MLX | Apache 2.0 | PPL 14,1972; 39/40 auditoria greedy; 29/30 KV 4-bit |
| mlx-community/Qwen3-4B-Instruct-2507-4bit | No disponible (base 4B) | No disponible | 4-bit round-to-nearest MLX | Apache 2.0 (heredada) | PPL 14,0800; 38/40 auditoria greedy; 26/30 KV 4-bit |
| Qwen/Qwen3-4B-Instruct-2507 (BF16) | 4B (segun nombre del modelo) | No disponible | bfloat16 | Apache 2.0 | PPL 12,9586; 38/40 auditoria greedy; 25/30 KV 4-bit |
| na-dev-12/format-vs-perplexity-qwen3-0.6b | 0,6B (segun nombre) | No disponible | No disponible | No disponible | Dataset de referencia citado en la model card |

## Limitaciones y advertencias

- Perplejidad superior a la cuantizacion round-to-nearest de mlx-community (14,1972 frente a 14,0800) y a BF16 (12,9586): la mejora en tareas downstream no compensa la perdida en perplejidad.
- La ventaja de AWQ 4-bit sobre Community 4-bit en ARC-Easy no supera el umbral de multiplicidad estadistica tras la correccion de Holm (p = 0,0639), por lo que debe interpretarse con cautela.
- KV-cache de 4 bits provoca corrupciones de digitos, alucinaciones de digitos extra o desplazados (por ejemplo, 401193 -> 4011931) y un fallo de instruccion en el modelo BF16; se recomienda usar 8 bits cuando la exactitud importe.
- El modelo hereda los fallos del modelo base, como la incapacidad de invertir correctamente la palabra "bridge" (`fmt_05`), compartida por las tres variantes auditadas.
- Un error sutil de explicacion en `code_05` se documenta en la auditoria greedy de AWQ 4-bit; no se detalla su contenido en la informacion disponible.
- El unico idioma declarado es ingles; no hay evidencia de rendimiento en castellano u otros idiomas.
- La cuantizacion esta orientada a MLX y Apple Silicon; no se documenta soporte para otros runtimes ni GPU NVIDIA.
- El recuento de parametros no esta verificado y no debe inferirse del tamano de pesos.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda verificar las condiciones del modelo base Qwen3-4B-Instruct-2507.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta; la validacion externa es practicamente inexistente mas alla de la auditoria del propio autor.

## Enlaces

- Hugging Face: https://huggingface.co/na-dev-12/Qwen3-4B-Instruct-2507-MLX-4bit-AWQ-Audited
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Cuantizacion de referencia mlx-community: https://huggingface.co/mlx-community/Qwen3-4B-Instruct-2507-4bit
- Dataset de auditoria de formato: https://huggingface.co/datasets/na-dev-12/format-vs-perplexity-qwen3-0.6b
- Archivos de auditoria citados en la model card: `audit/wikitext2_test_articles.jsonl`, `audit/arc_easy_format_2376.jsonl`
