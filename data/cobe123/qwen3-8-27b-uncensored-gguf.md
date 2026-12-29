# cobe123/Qwen3.8-27B-Uncensored-GGUF

## Resumen
Qwen3.8-27B-Uncensored-GGUF es una redistribución en formato GGUF del modelo Qwen3.8-27B, publicado por el usuario cobe123, orientada a ejecución local con llama.cpp. Se trata de una versión modificada mediante ablación de direcciones de rechazo (eliminación de comportamiento renuente a responder) aplicada en bf16 y fusionada en los pesos base, con el resultado de que el comportamiento de rechazo se reduce de forma sustancial sin eliminar por completo. El modelo conserva intactas las capacidades, los datos de entrenamiento y la arquitectura del original, y se distribuye con licencia Apache 2.0.

Técnicamente destaca por conservar y verificar la cabeza de multi-token prediction (MTP), un elemento que las herramientas de ablación suelen descartar al re-guardar el modelo a través de transformers. El autor reconstruye esos tensores desde el checkpoint base y valida cada archivo tras la cuantización. El modelo tiene 27.320.697.856 parámetros, 64 capas, un vocabulario de 248.320 tokens y una ventana de contexto de 262.144 tokens, e incluye una torre de visión. Se ofrece en seis cuantizaciones con imatrix calculada directamente desde f16 sobre wikitext-2, más variantes sin MTP y un borrador específico para decodificación especulativa.

Su relevancia radica en que permite ejecutar un modelo de 27B con contextos muy largos, visión y decodificación especulativa en hardware de consumo, evitando parte de los rechazos del modelo base mediante un método reproducible (Heretic) que minimiza la divergencia KL frente al modelo original.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration |
| Parámetros totales | 27.320.697.856 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantización | IQ2_M, IQ4_XS, Q4_K_M, Q5_K_M, Q6_K, Q8_0 (target); borrador fijo en Q8_0 |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), imatrix incluida |
| Capas | 64 |
| Vocabulario | 248.320 |
| Capas MTP | 1 |
| Visión | Sí (descripción del modelo base) |
| Tamaño del repo | 229,6 GB |
| Herramienta de conversión | llama.cpp a94d563ed |

## Arquitectura y entrenamiento
El modelo replica la arquitectura del Qwen3.8-27B original, que en la información proporcionada se identifica como `Qwen3_5ForConditionalGeneration`, con 64 capas, un vocabulario de 248.320 tokens y una capa MTP. La innovación más destacable respecto al original es la retención verificada de los tensores `mtp.*`, que permiten usar el modelo como borrador integrado para decodificación especulativa. Los archivos fused incluyen la cabeza MTP inline; los archivos `noMTP-*` la eliminan y requieren un borrador externo (`Qwen3.8-27B-Uncensored-draft-Q8_0.gguf`, siempre en Q8_0).

El proceso de modificación es el siguiente: la ablación se realiza con Heretic, que co-minimiza el número de rechazos frente a la divergencia KL respecto al modelo base, sin entrenamiento adicional ni datos extra. La ablación se ejecuta en bf16 (no sobre una cuantización de 4 bits) y la LoRA resultante se fusiona en los pesos base en bf16, de modo que los pesos publicados no son un viaje de ida y vuelta por cuantización. Tras la fusión, los tensores `mtp.*` se copian literalmente desde el checkpoint base; la ablación solo modifica `attn.o_proj` y `mlp.down_proj` en la pila principal. La matriz de importancia (imatrix) se calcula directamente desde f16 (wikitext-2 raw, 200 fragmentos) para que la calibración vea los pesos reales. El borrador MTP se entrenó contra el modelo sin modificar, por lo que la tasa de aceptación puede caer ligeramente; como la decodificación especulativa verifica cada token contra el target, la calidad de salida no se ve afectada.

## Capacidades
- Generación de texto conversacional multi-turno con ventana de contexto de 262.144 tokens.
- Razonamiento y matemáticas heredados del modelo base (capacidades no alteradas por la ablación).
- Generación de código (las capacidades del base se mantienen).
- Capacidades multimodales de visión: el modelo base dispone de torre de visión y se incluye un archivo `vision-f16.gguf` para entrada de imagen.
- Soporte multilingüe limitado a inglés y chino según los metadatos.
- Compatibilidad con endpoints (etiqueta `endpoints_compatible`).
- Decodificación especulativa vía MTP: cabeza de borrador integrada o borrador externo con `--model-draft`.
- Comportamiento de rechazo sustancialmente reducido (no eliminado) respecto al base, mediante ablación.

## Casos de uso
- Asistentes conversacionales largos en local: con 262.144 tokens de contexto, el modelo puede mantener hilos de conversación extensos o ingerir documentos completos sin truncamiento, ejecutándose en GGUF con llama.cpp.
- Procesamiento y análisis de documentos extensos: resúmenes, extracción y preguntas sobre expedientes largos donde el contexto completo cabe en una sola pasada, con cuantizaciones Q5_K_M o Q6_K para calidad casi idéntica al f16.
- Generación de código asistida en estaciones de trabajo: la decodificación especulativa MTP reduce la latencia de generación con GPU, útil en editores o tareas de autocompletado local.
- Análisis de imágenes con descripción textual: mediante el archivo de visión, el modelo puede describir o razonar sobre capturas, diagramas o documentos escaneados en un flujo local.
- Investigación sobre comportamiento de modelos: el conjunto de cuantizaciones con PPL medidos y la ablación reproducible permite estudiar el efecto de la eliminación de rechazos y de la cuantización sobre la calidad.
- Aplicaciones en inglés y chino: atención al cliente o traducción asistida en esos dos idiomas, aprovechando el soporte native declarado.
- Evaluación de cuantizaciones en producción: los datos de PPL y tamaños publicados permiten elegir el equilibrio entre VRAM y calidad, por ejemplo IQ4_XS o Q4_K_M para hardware de 16 GB.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. La model card sí publica mediciones de perplejidad (wikitext-2 raw, test) para cada cuantización:

| Archivo | Tamaño | PPL (wikitext-2) | Diferencia vs f16 |
|---|---|---|---|
| f16 (baseline, no publicado) | No disponible | 7,1557 ± 0,25104 | — |
| Q5_K_M | 19,5 GB | 7,1573 ± 0,25055 | +0,0016 |
| IQ4_XS | 15,3 GB | 7,1583 ± 0,25019 | +0,0026 |
| Q6_K | 22,4 GB | 7,1689 ± 0,25149 | +0,0132 |
| Q8_0 | 29,0 GB | 7,1764 ± 0,25195 | +0,0207 |
| Q4_K_M | 16,8 GB | 7,1814 ± 0,25227 | +0,0257 |
| IQ2_M | 10,6 GB | 7,8581 ± 0,27481 | +0,7024 |

El autor advierte que, con un error estándar de aproximadamente 0,25, todas las cuantizaciones salvo IQ2_M caen dentro de un intervalo de 0,026 y no son distinguibles entre sí ni del f16; el orden mostrado no es significativo. Solo IQ2_M se separa del baseline en unas 2,8 veces el error estándar. Las variantes `noMTP-*` miden idéntico a las fused (el bloque MTP es inerte en una pasada forward normal). La perplejidad detecta daño grave de cuantización y no mide razonamiento, código, multilingüismo ni comportamiento de rechazo.

## Requisitos de hardware
- VRAM estimada (inferencia, pesos + overhead): aproximadamente 11-12 GB con IQ2_M (10,6 GB), 16-17 GB con IQ4_XS (15,3 GB), 17-18 GB con Q4_K_M (16,8 GB), 20-21 GB con Q5_K_M (19,5 GB), 23-24 GB con Q6_K (22,4 GB) y 30-31 GB con Q8_0 (29,0 GB). Súmase el borrador de 3,2 GB si se usa el modo con borrador externo.
- GPU recomendadas: H100, A100 (40/80 GB) para Q8_0 y contextos muy largos; RTX 4090 (24 GB) para Q6_K y Q5_K_M con contexto medio; RTX 3090 o 4080 para Q4_K_M y IQ4_XS.
- Cabe en GPU de consumo: IQ2_M en tarjetas de 12 GB, IQ4_XS y Q4_K_M en 16 GB o más, Q5_K_M y Q6_K en 24 GB. Los contextos cercanos a 262.144 tokens consumen además KV cache considerable que habría que presupuestar aparte.
- Opciones de despliegue: llama.cpp (biblioteca declarada), llama-server y herramientas asociadas, con soporte de `--model-draft` para el borrador MTP. La etiqueta `endpoints_compatible` indica compatibilidad con endpoints.
- Latencia y throughput: no disponibles de forma cuantificada. La decodificación especulativa con MTP puede amortiguar la latencia, aunque la tasa de aceptación puede ser ligeramente inferior a la del modelo base sin modificar.

## Comparativa con modelos similares
No disponible: la información proporcionada no incluye datos comparativos con otros modelos de tamaño o tarea equivalentes.

## Limitaciones y advertencias
- El comportamiento de rechazo está sustancialmente reducido, no eliminado; persisten respuestas renuentes en ciertos casos.
- El borrador MTP se entrenó contra el modelo sin ablacionar; la tasa de aceptación puede caer ligeramente. La calidad de salida no se ve afectada porque los tokens se verifican contra el target.
- La perplejidad solo detecta daño grave de cuantización; no es indicador de razonamiento, código ni comportamiento de rechazo.
- IQ2_M presenta un aumento significativo de perplejidad (+0,70 frente al f16) y es la única cuantización que el autor considera medible como peor; el resto son indistinguibles estadísticamente.
- Idiomas soportados limitados a inglés y chino según los metadatos; no hay evidencia de cobertura en castellano.
- La licencia Apache 2.0 aplica al modelo redistribuido, pero conviene revisar las condiciones del modelo base Qwen original y las obligaciones de atribución.
- Al ser un modelo sin censura, el contenido generado puede ser inapropiado en entornos de producción; se recomienda filtrado o supervisión externa.
- El tamaño del repositorio (229,6 GB) obliga a descargar archivos individuales, no el repo completo.
- No se dispone de datos sobre sesgos específicos del modelo base más allá de los inherentes a su entrenamiento.

## Enlaces
- Hugging Face: https://huggingface.co/cobe123/Qwen3.8-27B-Uncensored-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Heretic (herramienta de ablación): https://github.com/p-e-w/heretic
- Dataset de calibración/perplejidad: https://huggingface.co/datasets/Salesforce/wikitext
