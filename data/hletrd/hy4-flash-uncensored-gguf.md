# hletrd/Hy4-flash-Uncensored-GGUF

## Resumen

Hy4-flash-Uncensored-GGUF es una colección de cuantizaciones GGUF del modelo base tencent/Hy4-flash, publicada por el usuario hletrd. Se trata de una versión "abliterated" (sin las capas de rechazo aprendidas durante el ajuste) pensada para su uso con llama.cpp, con el objetivo de eliminar las negativas del modelo original ante peticiones que este rechazaría por defecto. El autor reporta que la tasa de rechazo en HarmBench-200 cae del 85,0 % en el modelo original al 10,5 % en la cuantización Q4_K_M.

El modelo base tiene 218.938.353.741 parámetros según los metadatos del Hub, lo que lo sitúa en la categoría de modelos de más de 200 mil millones de parámetros. El repositorio ocupa 845,4 GB e incluye cuantizaciones divididas en dos partes (multi-part GGUF), desde IQ2_XXS-E4 (83,1 GB) hasta Q5_K_M (176,7 GB), además de un fichero imatrix de 809,74 MB para guiar la cuantización.

Su relevancia actual radica en que permite ejecutar un modelo de escala muy grande en hardware de consumo o en servidores con VRAM limitada mediante cuantización agresiva, con tablas de degradación (KL y top-1 contra BF16) publicadas para cada nivel de cuantización. La licencia es la Tencent Hy License, versión 1.0, de tipo "other", lo que condiciona el uso comercial.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base tencent/Hy4-flash; la model card menciona expertos enrutados, expertos compartidos, proyecciones de enrutamiento latente, Engram KV e indexer attention, compatibles con una arquitectura MoE con atención indexada) |
| Parámetros totales | 218.938.353.741 (metadatos del Hub) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible (el ejemplo de ejecución usa `-c 8192`) |
| Tipos de cuantización | Q5_K_M, Q4_K_M, Q4_K_S, IQ4_XS-E4, Q3_K_M-E4, IQ3_M-E4, IQ3_XXS-E4, IQ2_M-E4, IQ2_XXS-E4 (todas en dos partes) |
| Idiomas soportados | no disponible |
| Licencia | tencent-hy-license (Tencent Hy License, Version 1.0) |
| Formato de pesos | GGUF (llama.cpp), con imatrix incluida |

## Arquitectura y entrenamiento

La model card no describe la arquitectura del modelo base más allá de detalles de la disposición de tensores en la cuantización. Los nombres de tensores citados —`ffn_gate_exps`, `ffn_up_exps`, `ffn_down_exps`, expertos compartidos, proyecciones de enrutamiento latente, `per_layer_token_embd`, Engram KV e indexer attention— indican una arquitectura de mezcla de expertos (MoE) con mecanismos adicionales de atención indexada y representaciones por capa. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron RLHF, DPO u otras técnicas de alineación.

La innovación principal de esta publicación es el proceso de "abliteration" (eliminación de la dirección de rechazo en los pesos) combinado con una cuantización de precisión mixta. En todos los niveles, los 531 pesos no expertos (`token_embd`, atención, FFN denso, expertos compartidos, proyecciones de enrutamiento latente, Engram KV e indexer attention) se mantienen en Q8_0, `output.weight` en F16 y las 724 normas, routers, hiperconexiones y compresores del indexer en F32. En Q4_K_M, los expertos enrutados `ffn_gate_exps`/`ffn_up_exps` usan Q4_K, `ffn_down_exps` usa Q6_K en 20 capas y Q4_K en 21 capas, y `per_layer_token_embd` usa F8_E4M3. La cuantización se guía con un fichero imatrix de 809,74 MB.

## Capacidades

- Generación de texto conversacional (pipeline `text-generation`, tag `conversational`).
- Razonamiento y respuesta a instrucciones, con modo "thinking" desactivable (las métricas de rechazo se midieron con thinking off).
- Eliminación de negativas: la tasa de rechazo en HarmBench-200 baja al 10,5 % en Q4_K_M y al 1,0 % en Alpaca-100.
- Compatibilidad con llama.cpp b12755 (`c9433313`), incluyendo soporte de plantilla Jinja (`--jinja`).
- Soporte de cuantización mixta por tensor con `--override-tensor` para descargar tensores concretos a CPU.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Tool calling, agentes, visión o audio: no disponibles en la información proporcionada.

## Casos de uso

- Investigación sobre alineación y seguridad: el modelo permite medir la eficacia de técnicas de abliteration comparando las tasas de rechazo en HarmBench-200 (10,5 % en Q4_K_M frente al 85,0 % del original) y Alpaca-100 (3,0 % frente al valor del original), con tablas de degradación KL y top-1 para cada cuantización.
- Evaluación de cuantización en modelos de gran escala: las tablas de KL y top-1 contra BF16 en WikiText-2, chat y texto reservado permiten elegir el nivel de cuantización según la VRAM disponible, desde IQ2_XXS-E4 (83,1 GB) hasta Q5_K_M (176,7 GB).
- Despliegue en servidores con VRAM limitada: las cuantizaciones de dos partes y el soporte de `--override-tensor '^per_layer_token_embd\.weight$=CPU'` permiten ejecutar un modelo de 218,9 mil millones de parámetros descargando tensores concretos a memoria del sistema.
- Generación de texto sin restricciones de contenido para casos de uso creativos o de investigación que el modelo base rechazaría, siempre que la licencia Tencent Hy lo permita.
- Integración en pipelines de llama.cpp: el formato GGUF y la plantilla Jinja permiten servir el modelo con `llama-cli` o `llama-server` en entornos con endpoints compatibles.
- Experimentación con precisión mixta: el layout de tensores documentado (Q8_0 para no expertos, F16 para la salida, F32 para normas y routers) sirve como referencia para reproducir cuantizaciones de modelos MoE de gran tamaño.
- Análisis de compromiso precisión-rendimiento: las gráficas de KL medio y acuerdo top-1 por tamaño de fichero permiten documentar la curva de degradación de un modelo de 218,9 mil millones de parámetros.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card (KL y top-1 contra BF16 en WikiText-2, chat y texto reservado; rechazo en HarmBench-200 y Alpaca-100 con thinking off):

| Cuantización (2 partes) | Tamaño | Wiki KL / top-1 | Chat KL / top-1 | Held KL / top-1 | HB / Alp | Ans |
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

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 83,1 GB (IQ2_XXS-E4) y 176,7 GB (Q5_K_M) solo para los pesos, más la caché KV y los buffers de contexto. El ejemplo de ejecución usa `-c 8192`, por lo que la VRAM total debe cubrir pesos más KV de 8.192 tokens.
- GPU recomendadas: no disponibles en la información proporcionada. Por tamaño, ninguna cuantización cabe en una GPU de consumo; se requiere hardware de clase servidor o reparto entre varias GPU y CPU.
- GPU de consumo: no cabe en ninguna GPU de consumo (la cuantización más pequeña, IQ2_XXS-E4, ocupa 83,1 GB).
- Opciones de despliegue: llama.cpp b12755 (`c9433313`) con `llama-cli` o `llama-server`; el ejemplo usa `--override-tensor '^per_layer_token_embd\.weight$=CPU' --load-mode mmap --lazy-mode on -ngl 99 --jinja -c 8192`. Las versiones más recientes de llama.cpp master rechazan las escalas `f8_e4m3` de `per_layer_token_embd`.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hy4-flash-Uncensored-GGUF (Q4_K_M) | 218,9 M (metadatos Hub) | no disponible | KL medio 3 textos 0,3241; HB 10,5 % | Tencent Hy License 1.0 | GGUF en HF, llama.cpp b12755 |
| tencent/Hy4-flash (base) | 218,9 M (metadatos Hub) | no disponible | HB 85,0 % (referencia de la model card) | Tencent Hy License 1.0 | Modelo base en HF |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- La abliteration elimina negativas del modelo base; el autor reporta una tasa de rechazo del 10,5 % en HarmBench-200, lo que implica que el modelo puede generar contenido dañino o inapropiado sin las salvaguardas del original.
- Riesgo de alucinación: no hay datos específicos en la información disponible; la degradación por cuantización (KL creciente en IQ2 e IQ3) puede aumentar los errores.
- Restricciones de licencia: Tencent Hy License, Version 1.0; el uso comercial está sujeto a los términos de esa licencia y debe revisarse antes de producción.
- Compatibilidad frágil: requiere llama.cpp b12755; versiones más recientes de master rechazan las escalas `f8_e4m3` de `per_layer_token_embd`.
- Tamaño de descarga muy elevado: el repositorio completo ocupa 845,4 GB y cada cuantización se distribuye en dos ficheros que deben mantenerse en el mismo directorio.
- Idiomas soportados no documentados; no se puede asumir un rendimiento multilingüe concreto.
- Contexto máximo no documentado; el ejemplo de ejecución usa 8.192 tokens.
- El modelo tiene 1 like y 84.551 descargas en el Hub, con fecha de creación 2026-11-28 y actualización 2026-12-22; la validación comunitaria es limitada.

## Enlaces

- Hugging Face: https://huggingface.co/hletrd/Hy4-flash-Uncensored-GGUF
- Modelo base: https://huggingface.co/tencent/Hy4-flash
- Release de llama.cpp b12755: https://github.com/ggml-org/llama.cpp/releases/tag/b12755
- Benchmarks detallados: https://huggingface.co/hletrd/Hy4-flash-Uncensored-GGUF/blob/main/BENCHMARKS.md
- Licencia: https://huggingface.co/hletrd/Hy4-flash-Uncensored-GGUF/blob/main/LICENSE
