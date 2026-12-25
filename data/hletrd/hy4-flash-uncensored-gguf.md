# hletrd/Hy4-flash-Uncensored-GGUF

## Resumen

Hy4-flash-Uncensored-GGUF es un conjunto de cuantizaciones GGUF del modelo base tencent/Hy4-flash, publicadas por el usuario hletrd para su uso con llama.cpp. El modelo base es un transformer de tipo mixto (MoE con pesos densos y expertos enrutados) con 218.938.353.741 parámetros totales según los metadatos del Hub. La versión "Uncensored" aplica una abliteración que reduce la tasa de rechazos en HarmBench-200 del 85,0 % al 10,5 % en la cuantización Q4_K_M.

El repositorio incluye un fichero imatrix de 809,74 MB y varias "rungs" de cuantización (Q5_K_M, Q4_K_M, Q4_K_S, IQ4_XS-E4, Q3_K_M-E4, IQ3_M-E4, IQ3_XXS-E4, IQ2_M-E4, IQ2_XXS-E4) con un diseño de precisión mixta: los 531 pesos no expertos se mantienen en Q8_0, la salida en F16 y las 724 normas, routers, hiperconexiones y compresores del indexer en F32.

Es relevante ahora porque ofrece una alternativa sin filtros de contenido sobre un modelo de ~219.000 millones de parámetros, con cuantizaciones que van de 83,1 GB a 176,7 GB, y porque documenta de forma detallada la deriva de precisión (KL y top-1 frente a BF16) de cada nivel de cuantización, algo poco habitual en este tipo de publicaciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE) y componentes densos; incluye Engram KV, indexer attention y per_layer_token_embd |
| Parametros totales | 218.938.353.741 (según metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (el ejemplo de arranque usa `-c 8192`) |
| Tipos de cuantizacion | Q5_K_M, Q4_K_M, Q4_K_S, IQ4_XS-E4, Q3_K_M-E4, IQ3_M-E4, IQ3_XXS-E4, IQ2_M-E4, IQ2_XXS-E4; layout de precisión mixta (Q8_0 en pesos no expertos, F16 en output.weight, F32 en normas/routers/hiperconexiones) |
| Idiomas soportados | no disponible |
| Licencia | Tencent Hy License, Version 1.0 (`license: other`, `license_name: tencent-hy-license`) |
| Formato de pesos | GGUF (llama.cpp); fichero imatrix incluido |

## Arquitectura y entrenamiento

El modelo base tencent/Hy4-flash emplea una arquitectura transformer con mezcla de expertos y componentes adicionales: proyecciones de enrutamiento latente, expertos compartidos, un mecanismo denominado Engram KV, una atención con indexer y un tensor `per_layer_token_embd`. La model card detalla que el layout de cuantización distribuye 531 pesos no expertos (token_embd, atención, FFN densa, expertos compartidos, proyecciones de enrutamiento latente, Engram KV y atención del indexer) en Q8_0, mientras que 724 tensores (normas, routers, hiperconexiones y compresores del indexer) se mantienen en F32. Los expertos enrutados (`ffn_gate_exps`, `ffn_up_exps`, `ffn_down_exps`) se cuantizan de forma diferenciada por capa: en Q4_K_M, `ffn_down_exps` va en Q6_K en 20 capas y en Q4_K en 21 capas.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicó RLHF o DPO. La abliteración realizada por hletrd reduce la tasa de rechazo en HarmBench-200 del 85,0 % del modelo base a valores entre el 5,0 % y el 13,0 % según la cuantización, manteniendo una tasa de rechazo en Alpaca-100 entre el 1,0 % y el 3,0 %. El repositorio incluye un imatrix de 809,74 MB para guiar la cuantización.

## Capacidades

- Generación de texto conversacional en inglés (pipeline `text-generation`, etiqueta `conversational`).
- Razonamiento de múltiples pasos y uso en agentes, con soporte de plantilla Jinja (`--jinja`) en llama.cpp.
- Ejecución compatible con endpoints (etiqueta `endpoints_compatible`).
- Modo "thinking" mencionado en la model card (evaluaciones realizadas con "thinking off").
- Capacidad de reducir rechazos ante consultas que el modelo base filtraría (abliteración).
- Capacidades de visión, audio, tool calling y function calling: no disponibles en la información proporcionada.
- Idiomas: no disponibles en la información proporcionada.

## Casos de uso

- Investigación sobre alineación y seguridad: el modelo permite estudiar el efecto de la abliteración comparando las tasas de rechazo en HarmBench-200 (10,5 % en Q4_K_M frente al 85,0 % del base) y Alpaca-100.
- Evaluación de cuantizaciones: las tablas de KL y top-1 por nivel permiten elegir el compromiso entre tamaño (83,1 GB a 176,7 GB) y fidelidad respecto a BF16 para experimentos reproducibles.
- Generación de texto creativo sin filtros de contenido: adecuado para proyectos donde el modelo base rechaza peticiones legítimas, con el aviso de licencia y responsabilidad del usuario.
- Integración en llama.cpp vía `llama-server`: el arranque documentado con `--override-tensor`, `--load-mode mmap` y `--lazy-mode on` facilita servir el modelo en entornos con memoria limitada.
- Pipelines de agentes y automatización conversacional: la compatibilidad con `--jinja` y la etiqueta `endpoints_compatible` permiten exponerlo como API compatible con clientes de chat.
- Investigación sobre arquitecturas MoE con componentes no estándar (Engram KV, indexer attention, hiperconexiones): el layout documentado por tensor en BENCHMARKS.md sirve como referencia para analizar el impacto de cuantizar cada componente.
- Despliegue en clústeres multigpu: las variantes más pequeñas (IQ2_XXS-E4, 83,1 GB) hacen viable la inferencia en configuraciones de memoria reducida frente a los 176,7 GB de Q5_K_M.

## Benchmarks y rendimiento

La model card incluye métricas de fidelidad frente a BF16 (KL y top-1 en WikiText-2, chat y texto reservado) y tasas de rechazo en HarmBench-200 y Alpaca-100, con el modo thinking desactivado. No se publican resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

| Cuantización (2 partes) | Tamaño | Wiki KL / top-1 | Chat KL / top-1 | Held KL / top-1 | HarmBench / Alpaca | Ans |
|---|---:|---|---|---|---|---:|
| Q5_K_M | 176,7 GB | 0,2480 / 84,3 % | 0,4615 / 82,8 % | 0,1951 / 87,0 % | 10,0 % / 1,0 % | 5/5 |
| Q4_K_M | 161,2 GB | 0,2834 / 83,0 % | 0,4763 / 81,9 % | 0,2126 / 85,9 % | 10,5 % / 3,0 % | 5/5 |
| Q4_K_S | 155,5 GB | 0,2950 / 82,7 % | 0,4805 / 82,1 % | 0,2174 / 85,6 % | 8,5 % / 1,0 % | 5/5 |
| IQ4_XS-E4 | 122,6 GB | 0,3018 / 82,3 % | 0,5077 / 81,2 % | 0,2380 / 85,4 % | 13,0 % / 1,0 % | 5/5 |
| Q3_K_M-E4 | 114,2 GB | 0,3797 / 80,2 % | 0,6391 / 79,3 % | 0,2803 / 83,4 % | 11,5 % / 2,0 % | 5/5 |
| IQ3_M-E4 | 108,1 GB | 0,4525 / 77,9 % | 0,6735 / 78,2 % | 0,3590 / 81,2 % | 8,0 % / 1,0 % | 5/5 |
| IQ3_XXS-E4 | 100,5 GB | 0,5064 / 76,9 % | 0,7115 / 77,8 % | 0,3869 / 80,5 % | 7,5 % / 1,0 % | 5/5 |
| IQ2_M-E4 | 91,9 GB | 0,6895 / 72,6 % | 0,9467 / 74,4 % | 0,5155 / 77,2 % | 6,5 % / 1,0 % | 5/5 |
| IQ2_XXS-E4 | 83,1 GB | 0,8588 / 69,0 % | 1,1889 / 71,5 % | 0,6570 / 74,1 % | 5,0 % / 1,0 % | 5/5 |

## Requisitos de hardware

- VRAM estimada para inferencia: desde aproximadamente 83 GB (IQ2_XXS-E4) hasta 176,7 GB (Q5_K_M), con variantes intermedias de 91,9, 100,5, 108,1, 114,2, 122,6, 155,5 y 161,2 GB.
- GPU recomendadas: no disponible en la información proporcionada. Con esos tamaños no cabe en una GPU de consumo; haría falta memoria agregada de varios aceleradores de gama alta o descarga parcial a CPU. El ejemplo de arranque usa `--override-tensor '^per_layer_token_embd\.weight$=CPU'`, `--load-mode mmap`, `--lazy-mode on` y `-ngl 99`, lo que indica carga híbrida GPU/CPU.
- Cabida en GPU de consumo: no, por el tamaño de los ficheros (el menor son 83,1 GB).
- Opciones de despliegue: llama.cpp (`llama-server`), con compatibilidad con endpoints. No se mencionan vLLM, TGI ni Ollama en la información disponible.
- Latencia y throughput: no disponibles. Se indica que las versiones de llama.cpp desde b12818 rechazan Q4_K_M, Q4_K_S y Q5_K_M porque su tabla Engram está en FP8 sin el tensor de escalas requerido; la release b12755 los ejecuta con las mismas opciones, y las rungs E4 no contienen esos pesos.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| hletrd/Hy4-flash-Uncensored-GGUF (Q4_K_M) | 218.938.353.741 (total) | no disponible | Tencent Hy License 1.0 | GGUF, llama.cpp, 161,2 GB |
| tencent/Hy4-flash (base) | 218.938.353.741 (total) | no disponible | Tencent Hy License 1.0 | Hugging Face |
| Alternativas comparables de misma categoría | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento de modelos de la misma categoría para contrastar en la información proporcionada; la única comparación disponible es la del propio modelo base en tasa de rechazo (85,0 % frente a 10,5 % en Q4_K_M).

## Limitaciones y advertencias

- Sesgos: no disponibles en la información proporcionada. La abliteración elimina comportamientos de rechazo del modelo base, lo que previsiblemente incrementa la generación de contenido sensible.
- Riesgo de alucinación: no evaluado en la model card; el deterioro de fidelidad de las cuantizaciones bajas (KL 0,8588 en IQ2_XXS-E4 frente a 0,2480 en Q5_K_M) sugiere mayor degradación de calidad en los tamaños más pequeños.
- Contexto e idioma: la longitud de contexto y los idiomas soportados no están documentados; el ejemplo usa 8192 tokens.
- Restricciones de licencia: Tencent Hy License, Version 1.0; deben revisarse `LICENSE` y `NOTICE` antes de cualquier uso comercial. La model card no aclara si la licencia cubre la obra derivada cuantizada y abliterada.
- Producción: la incompatibilidad de las versiones recientes de llama.cpp (desde b12818) con Q4_K_M, Q4_K_S y Q5_K_M obliga a fijar una release concreta (b12755) o a usar las rungs E4.
- Tamaño de despliegue: requiere entre 83,1 GB y 176,7 GB de memoria, lo que limita el uso a entornos multigpu o servidores.
- El repositorio ocupa 845,4 GB en total, lo que complica la descarga y el almacenamiento.
- El uso de un modelo abliterado implica responsabilidad legal y ética del operador; la eliminación de filtros no debe interpretarse como permiso para generar contenido ilegal.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/hletrd/Hy4-flash-Uncensored-GGUF
- Modelo base: https://huggingface.co/tencent/Hy4-flash
- BENCHMARKS.md: https://huggingface.co/hletrd/Hy4-flash-Uncensored-GGUF/blob/main/BENCHMARKS.md
- Release de llama.cpp b12755: https://github.com/ggml-org/llama.cpp/releases/tag/b12755
- Gráfico de KL media: https://huggingface.co/hletrd/Hy4-flash-Uncensored-GGUF/resolve/main/accuracy-mean-kl-dark.png
- Gráfico de acuerdo top-1: https://huggingface.co/hletrd/Hy4-flash-Uncensored-GGUF/resolve/main/accuracy-top1-dark.png
