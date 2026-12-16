# kingjones777/Qwen3.8-Flash-Next-Uncensored-ROCmFP4-STRIX_LEAN-imatrix-GGUF

## Resumen
`Qwen3.8-Flash-Next-Uncensored-ROCmFP4-STRIX_LEAN-imatrix-GGUF` es una cuantizacion GGUF en formato ROCmFP4 del modelo base `Qwen/Qwen3.8-Flash-Next`, publicada por el usuario `kingjones777` y optimizada para ejecutarse en GPUs integradas AMD Radeon 8060S (gfx1151) presentes en el Ryzen AI Max+ 395 con 128 GB de memoria unificada. La variante "Uncensored" procede de `orcarouter/Qwen3.8-Flash-Next-Uncensored` y elimina el comportamiento de rechazo del modelo original. La cuantizacion combina una receta STRIX_LEAN (mayor precision en embeddings, PLE y atencion) con calibracion mediante importance matrix (imatrix), lo que segun el autor produce la perplexity mas baja de toda la familia de builds publicados.

El modelo esta pensado como artefacto de investigacion para ejecucion local en hardware AMD con ROCm. Requiere un fork especifico de `llama.cpp` (`kingjones30/ROCmFPX`) que incorpora tanto la arquitectura `qwen4exp` como los tipos de tensor ROCmFP4, ya que el `llama.cpp` estandar no puede cargar estos ficheros. El repositorio ocupa 212,8 GB y contiene tanto la build STRIX_LEAN imatrix en tres shards como una variante posterior con tensores `hc_attn`/`hc_ffn` en Q8_0 y tensores `hc`/`ssm_alpha`/`ssm_beta` en F32.

La relevancia de esta ficha radica en que documenta un flujo de cuantizacion muy especializado (ROCmFP4 + imatrix + arquitectura hibrida con MTP) para un modelo de gran tamano ejecutado en una APU de consumo profesional, con metricas de rendimiento y calidad medidas y publicadas por el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `qwen4exp` (transformer hibrido con componentes SSM y atencion, segun los tensores `ssm_alpha`/`ssm_beta` y `hc_attn`/`hc_ffn`; detalles completos no disponibles) |
| Parametros totales | no disponible (el recuento de parametros del repo no esta verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible en la model card; el ejemplo de ejecucion usa `--context 32768` |
| Tipos de cuantizacion | ROCmFP4 (tipos de tensor 100 y 101), Q8_0, F32 |
| Idiomas soportados | no disponible |
| Licencia | `qwen-community-1.0` (etiquetada como `other` en la model card) |
| Formato de pesos | GGUF (tres shards de hasta 40 GiB) |

## Arquitectura y entrenamiento
La arquitectura del modelo base es `qwen4exp`, una variante de la familia Qwen con componentes hibridos: la model card menciona tensores `ssm_alpha` y `ssm_beta` (propios de capas de tipo space-state model) junto con tensores `hc_attn` y `hc_ffn` (matrices de proyeccion de atencion y feed-forward). No se dispone de informacion sobre el numero de capas, dimensiones ocultas, numero de cabezas ni composicion del dataset de entrenamiento del modelo base. Tampoco se documenta si hubo fases de RLHF, DPO u otro ajuste por preferencias.

La innovacion tecnica principal de esta publicacion es el proceso de cuantizacion. El autor aplica una receta STRIX_LEAN que asigna mayor precision a los embeddings de tokens y a los PLE (probablemente positional/layer embeddings), asi como a la mitad de la atencion, y sobre ella aplica calibracion con importance matrix usando el corpus `calibration_datav3` de bartowski. La imatrix se calculo sobre el modelo ya cuantizado a 4 bits, porque el forward pass en BF16 no cabe en los 128 GB de memoria unificada del Ryzen AI Max+ 395. La variante `hcq8-ssmf32` sustituye 194 tensores `hc_attn`/`hc_ffn` por Q8_0 y 252 tensores `hc`/`ssm_alpha`/`ssm_beta` por F32, copiados del fichero UD-Q4_K_XL de Unsloth. El autor documenta que la decodificacion especulativa MTP (`draft-mtp`) funciona tras aplicar el parche `qwen4exp-mtp-graph.patch`.

## Capacidades
- Generacion de texto en un modelo de gran tamano con arquitectura hibrida.
- Razonamiento con modo "thinking" configurable mediante `--think on` y `--reasoning-effort low` en el runtime Super ROC.
- Generacion de codigo: el autor reporta 65,8 tok/s de media en seis prompts de codigo.
- Tool calling / function calling: el autor reporta 7/7 llamadas correctas con `tool_choice` en modo required y 6/7 en modo auto.
- Decodificacion especulativa mediante MTP (multi-token prediction) con un modelo draft Q8_0 separado.
- Comportamiento "uncensored": se ha eliminado el rechazo del modelo base, lo que amplia el rango de respuestas generadas pero no anade capacidades nuevas.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso
- Inferencia local en Ryzen AI Max+ 395: el modelo esta optimizado para ejecutarse en la GPU integrada Radeon 8060S (gfx1151) con 128 GB de memoria unificada, lo que permite desplegar un modelo de gran tamano en un equipo de escritorio sin GPU dedicada.
- Generacion de codigo asistida en local: con 65,8 tok/s de media en prompts de codigo y soporte de tool calling, puede integrarse en un IDE o en un pipeline de CI/CD para autocompletado y generacion de tests sin enviar codigo a la nube.
- Agentes multi-paso con llamadas a herramientas: el soporte de `tool_choice` required/auto y la decodificacion especulativa MTP permiten construir agentes que encadenan llamadas a funciones con latencia reducida.
- Procesamiento de documentos largos: el ejemplo de ejecucion usa 32 768 tokens de contexto y el autor mide 1753,9 tok/s de prompt processing con 26 849 tokens, lo que lo hace adecuado para analisis de documentos extensos en local.
- Investigacion sobre cuantizacion de bajo bit: el repositorio documenta de forma reproducible el efecto de imatrix, la receta STRIX_LEAN y el splice de tensores, y sirve como referencia para estudiar el impacto de la cuantizacion en perplexity.
- Evaluacion de modelos sin filtros de rechazo: en entornos de investigacion controlados, la variante uncensored permite estudiar el comportamiento del modelo sin las restricciones del ajuste original.
- Servidor de inferencia local con `llama-server`: el fork ROCmFPX compila `llama-server` y `llama-quantize`, de modo que el modelo puede exponerse como API compatible con OpenAI en una red local.

## Benchmarks y rendimiento
El autor publica metricas de perplexity y de rendimiento medidas en un Ryzen AI Max+ 395 (Radeon 8060S, gfx1151, 128 GB, ROCm 7.2.4) con la release 0.22.8 de Super ROC.

Calidad (perplexity en WikiText-2 raw, `-c 512`):

| Build | PPL |
|---|---|
| FAST sin imatrix | 5,3465 ± 0,034 |
| FAST imatrix | 5,0337 ± 0,031 |
| STRIX_LEAN imatrix (este repo) | 4,9865 ± 0,031 |

Calidad de la variante `hcq8-ssmf32` (corpus de texto largo de 6K tokens, contexto 4096):

| Build | PPL |
|---|---|
| Shards `hcq8-ssmf32` | 5,97374 |
| STRIX_LEAN imatrix base | 6,18385 |

Rendimiento (variante `hcq8-ssmf32`, una peticion a la vez, temperatura 0, cache de prompt fria):

| Medicion | Resultado |
|---|---|
| Prompt processing, prompt de 1594 tokens | 1587,4 tok/s |
| Generacion tras ese prompt (hasta 256 tokens) | 64,1 tok/s |
| Prompt processing, prompt de 13412 tokens | 1734,8 tok/s |
| Generacion tras ese prompt | 56,7 tok/s |
| Prompt processing, prompt de 26849 tokens | 1753,9 tok/s |
| Generacion tras ese prompt | 58,0 tok/s |
| Generacion de codigo, 6 prompts, hasta 256 tokens, media (rango) | 65,8 tok/s (62,6-70,0) |
| Tokens draft aceptados en esos prompts | 1048/1407 |
| Tool calls correctas, `tool_choice` required / auto | 7/7 / 6/7 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware
- VRAM/memoria unificada: el autor indica que el forward pass en BF16 no cabe en los 128 GB de memoria unificada del Ryzen AI Max+ 395, lo que motivo calcular la imatrix sobre el modelo a 4 bits. No se publica una cifra exacta de VRAM necesaria para inferencia.
- GPU objetivo: AMD Radeon 8060S (gfx1151) integrada en el Ryzen AI Max+ 395, con 128 GB de memoria unificada.
- GPU dedicadas: no se documenta compatibilidad con A100, H100 ni RTX 4090; el fork ROCmFPX se compila con `-DGPU_TARGETS=gfx1151`.
- Cabe en GPU de consumo: si, en APUs AMD con arquitectura gfx1151 y memoria unificada suficiente; no hay datos para GPUs NVIDIA de consumo.
- Despliegue: fork `kingjones30/ROCmFPX` de `llama.cpp` compilado con `GGML_HIP=ON`, `GPU_TARGETS=gfx1151` y `GGML_NATIVE=ON`; el runtime Super ROC (`superroc serve`) se usa en los ejemplos del autor. No es compatible con `llama.cpp` estandar, Ollama, vLLM ni TGI segun la informacion disponible.
- Latencia y throughput: 1587,4 a 1753,9 tok/s de prompt processing y 56,7 a 65,8 tok/s de generacion en las condiciones medidas.
- Parches necesarios: `qwen4exp-qsa-checkpoint-fix.patch` siempre, y `qwen4exp-mtp-graph.patch` (o `qwen4exp-mtp-graph-fork.patch`) para usar `--spec-type draft-mtp`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad (PPL WikiText-2) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este repo (STRIX_LEAN imatrix) | no disponible | no disponible (ejemplo a 32768) | 4,9865 ± 0,031 | qwen-community-1.0 | GGUF, 3 shards, 212,8 GB |
| Qwen3.8-Flash-Next-Uncensored-ROCmFP4-FAST-GGUF | no disponible | no disponible | 5,3465 ± 0,034 | qwen-community-1.0 | GGUF |
| Qwen3.8-Flash-Next-Uncensored-ROCmFP4-FAST-imatrix-GGUF | no disponible | no disponible | 5,0337 ± 0,031 | qwen-community-1.0 | GGUF |
| Qwen/Qwen3.8-Flash-Next (base) | no disponible | no disponible | no disponible | qwen-community-1.0 | pesos originales |

No se dispone de datos de modelos comparables de otros autores en la informacion proporcionada.

## Limitaciones y advertencias
- Artefacto de investigacion con el rechazo eliminado: el autor advierte explicitamente de que la variante uncensored no anade capacidad, solo elimina guardrails, y que debe usarse de forma deliberada y asumiendo la responsabilidad de la salida.
- Requiere un runtime no estandar: `llama.cpp` estandar no carga estos ficheros; es obligatorio compilar el fork ROCmFPX con soporte de `qwen4exp` y ROCmFP4, y aplicar los parches incluidos antes de `cmake`.
- Compatibilidad de hardware muy restringida: la compilacion documentada apunta a `gfx1151` (Radeon 8060S); no hay datos de funcionamiento en otras GPU.
- Contexto e idiomas: la longitud de contexto del modelo no esta documentada en la model card y los idiomas soportados figuran como no disponibles.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad o tasas de alucinacion; al tratarse de un modelo sin filtros de rechazo, el riesgo de respuestas incorrectas o inapropiadas en produccion es mayor.
- Licencia: `qwen-community-1.0` etiquetada como `other`; no se detallan en la informacion disponible las restricciones concretas para uso comercial.
- Calidad de la cuantizacion: la imatrix se calculo sobre el modelo a 4 bits por limitaciones de memoria, no sobre BF16, lo que el autor reconoce como una aproximacion.
- Sesgos conocidos: no disponibles.
- El recuento de parametros del repositorio no esta verificado y no debe usarse para inferir tamano de pesos ni VRAM.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/kingjones777/Qwen3.8-Flash-Next-Uncensored-ROCmFP4-STRIX_LEAN-imatrix-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Modelo base uncensored: https://huggingface.co/orcarouter/Qwen3.8-Flash-Next-Uncensored
- Fork ROCmFPX (kingjones30): https://github.com/kingjones30/ROCmFPX
- Fork ROCmFPX original (charlie12345): https://github.com/charlie12345/ROCmFPX
- Runtime Super ROC: https://github.com/kingjones30/superroc
- Repo FAST sin imatrix: https://huggingface.co/kingjones777/Qwen3.8-Flash-Next-Uncensored-ROCmFP4-FAST-GGUF
- Repo FAST imatrix: https://huggingface.co/kingjones777/Qwen3.8-Flash-Next-Uncensored-ROCmFP4-FAST-imatrix-GGUF
- Corpus de calibracion `calibration_datav3`: https://gist.github.com/bartowski1182/eb213dccb3571f863da82e99418f81e8
