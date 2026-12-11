# hletrd/kanana-2-o-1.3b-Uncensored-MLX-4bit

## Resumen

kanana-2-o-1.3b-Uncensored-MLX-4bit es una cuantizacion en 4 bits para MLX del modelo hletrd/kanana-2-o-1.3b-Uncensored, a su vez derivado de la familia Kanana de Kakao (la model card no confirma el linaje exacto mas alla del nombre). El autor de esta version es hletrd, que publica una escalera de cuantizaciones de 3, 4, 6 y 8 bits para ejecucion nativa en Apple Silicon mediante mlx-lm.

Se trata de un modelo de generacion de texto de aproximadamente 1.455 millones de parametros (1,3B) con arquitectura step3p5 segun los metadatos, disenado para conversacion y generacion de texto en coreano e ingles. La variante "Uncensored" implica la ausencia de capas de rechazo alineadas, lo que lo orienta a usos de investigacion y entornos controlados.

La relevancia de esta ficha concreta esta en el proceso de cuantizacion: no es un redondeo simple (RTN), sino una optimizacion OBS con Hessiano completo en dos pasadas y refinamiento acoplado de escala y sesgo, con embeddings y cabeza de salida mantenidos en 8 bits. El resultado es un artefacto de 0,98 GB que cabe en cualquier Mac moderno con memoria unificada modesta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | step3p5 (transformer decoder, segun metadatos; detalles no disponibles) |
| Parametros totales | 1.455.663.872 (~1,3B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MLX 4-bit, group_size=64; embed_tokens y lm_head en 8-bit; escalera 3/4/6/8 bits publicada |
| Idiomas soportados | coreano (ko), ingles (en) |
| Licencia | kanana-open-license (Kanana Open License Agreement) |
| Formato de pesos | safetensors (MLX), libreria mlx-lm >= 0.31.3 |

## Arquitectura y entrenamiento

La model card solo declara la arquitectura como step3p5 y confirma que el modelo es solo texto: los codificadores de vision y audio del modelo base se han omitido en esta cuantizacion. No se documentan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO en el modelo original.

La innovacion tecnica de esta publicacion es el metodo de cuantizacion: las 224 proyecciones lineales del decoder se cuantizan con OBS de Hessiano completo en dos pasadas y cuatro barridos de refinamiento Gauss-Seidel acoplado de (escala, sesgo), lo que el autor cifra en una reduccion del 78,2 % del error cuadratico medio del Hessiano frente al redondeo RTN. Los embeddings y la cabeza de salida se mantienen en 8 bits para preservar la fidelidad del vocabulario. El resultado queda por debajo de 4,5 bits por peso, un regimen que el propio autor advierte como orientado a dispositivos con memoria limitada.

## Capacidades

- Generacion de texto y conversacion multi-turno en coreano e ingles.
- Respuestas sin capas de rechazo alineadas (variante "uncensored"), orientada a investigacion.
- Generacion de texto libre y continuacion de contexto; no se documentan capacidades de codigo o matematicas especificas.
- Sin soporte de vision ni audio en esta version (codificadores omitidos).
- No se documenta soporte de tool calling ni de function calling.
- No se documenta modo de razonamiento explicito ni etiquetas think.
- Multilingue limitado a ko y en; el resto de idiomas no esta garantizado.

## Casos de uso

- Prototipado local en Apple Silicon: ejecucion directa con `mlx-lm` en un Mac con 8-16 GB de memoria unificada, sin GPU dedicada, gracias al artefacto de 0,98 GB.
- Experimentacion con modelos sin alineacion de rechazo: estudio de comportamientos, sesgos y robustez en entornos de investigacion aislados.
- Generacion de texto en coreano para pruebas de localizacion: borradores, parafrasis y variaciones de copy antes de pasar a un modelo mayor.
- Asistente conversacional de bajo coste en prototipos: respuestas multi-turno con latencia baja en hardware de consumo.
- Evaluacion comparativa de cuantizaciones: la escalera 3/4/6/8 bits del mismo autor permite medir el impacto de la precision en calidad (KL y top-1) sobre el mismo modelo base.
- Filtrado y etiquetado de texto bilingue ko/en en pipelines offline: clasificacion ligera o reescritura de fragmentos donde no se requiere un modelo grande.
- Base para fine-tuning ligero o destilacion en entornos con recursos limitados, dado el tamano reducido del checkpoint.

## Benchmarks y rendimiento

Datos de fidelidad de cuantizacion publicados por el autor, medidos en mlx-lm 0.31.3 contra la referencia BF16 en texto (WikiText-2 80x512, Chat 33x512 y Held-out bilingue 39x512):

| Variante | Tamano | KL WikiText-2 | top-1 | KL Chat | top-1 | KL Held-out | top-1 | KL medio | Respuestas |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| MLX 8-bit | 1,55 GB | 0,002152 | 97,51 % | 0,001334 | 98,17 % | 0,001827 | 97,69 % | 0,001771 | 6/7 |
| MLX 6-bit | 1,27 GB | 0,005247 | 95,83 % | 0,004215 | 96,86 % | 0,005333 | 96,11 % | 0,004932 | 6/7 |
| MLX 4-bit (esta ficha) | 0,98 GB | 0,042427 | 88,96 % | 0,039666 | 90,67 % | 0,052364 | 88,43 % | 0,044819 | 6/7 |
| MLX 3-bit | 0,84 GB | 0,229463 | 75,38 % | 0,226546 | 77,77 % | 0,296489 | 74,37 % | 0,250833 | 7/7 |

No se han publicado resultados de benchmarks de capacidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible; la tabla anterior mide unicamente fidelidad respecto al modelo original.

## Requisitos de hardware

- VRAM/memoria estimada: ~1,0 GB para los pesos en 4 bits; con overhead de mlx-lm, reservar 2-3 GB de memoria unificada.
- GPU recomendadas: cualquier chip Apple Silicon (M1 o posterior); no aplica a GPU NVIDIA o AMD porque el formato es MLX.
- Cabe sobradamente en Mac de consumo con 8 GB de memoria unificada; tambien en iPhone/iPad recientes via MLX si el entorno lo permite.
- Despliegue: `mlx-lm >= 0.31.3` con `python -m mlx_lm generate`; no es compatible con vLLM, llama.cpp, Ollama ni TGI sin conversion previa a otro formato.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| kanana-2-o-1.3b-Uncensored-MLX-4bit | 1,3B | no disponible | MLX 4-bit | kanana-open-license | Solo Apple Silicon, sin vision/audio |
| kanana-2-o-1.3b-Uncensored-MLX-8bit | 1,3B | no disponible | MLX 8-bit | kanana-open-license | Misma familia, mayor fidelidad (KL 0,0018), 1,55 GB |
| kanana-2-o-1.3b-Uncensored (base) | 1,3B | no disponible | safetensors BF16 | kanana-open-license | Referencia de calidad; requiere mas memoria |
| Qwen2.5-1.5B-Instruct (GGUF) | 1,5B | 32k | GGUF | Apache 2.0 | Alternativa en llama.cpp/Ollama, mas portable, contexto documentado |

La comparacion con modelos de otras familias se limita a caracteristicas publicas; no hay datos de rendimiento comparables en la informacion disponible.

## Limitaciones y advertencias

- La cuantizacion 4-bit degrada la fidelidad de forma notable frente a 8 bits: el KL medio sube de 0,0018 a 0,0448 y el top-1 baja de ~97,7 % a ~89 %; el autor la recomienda solo para dispositivos con memoria limitada.
- Al ser una variante "uncensored", no incorpora capas de rechazo: puede generar contenido sensible, ofensivo o inseguro; no es apta para produccion orientada al publico sin filtros externos.
- Riesgo de alucinacion propio de un modelo de 1,3B; sin benchmarks de capacidad publicados no se puede acotar su fiabilidad en tareas factuales.
- Soporte limitado a coreano e ingles; el rendimiento en castellano no esta garantizado ni documentado.
- Longitud de contexto no documentada: no se debe asumir una ventana larga en produccion.
- Licencia kanana-open-license: no es una licencia open source estandar; revisar el texto de LICENSE antes de cualquier uso comercial, ya que puede imponer restricciones.
- Dependencia exclusiva del ecosistema MLX: no ejecutable en GPU NVIDIA/AMD ni en servidores Linux convencionales sin conversion.
- Artefacto con 0 descargas y 0 likes en el momento de la consulta: sin validacion comunitaria, tratar como experimental.

## Enlaces

- Hugging Face: https://huggingface.co/hletrd/kanana-2-o-1.3b-Uncensored-MLX-4bit
- Modelo base: https://huggingface.co/hletrd/kanana-2-o-1.3b-Uncensored
- Variante 8-bit: https://huggingface.co/hletrd/kanana-2-o-1.3b-Uncensored-MLX-8bit
- Variante 6-bit: https://huggingface.co/hletrd/kanana-2-o-1.3b-Uncensored-MLX-6bit
- Variante 3-bit: https://huggingface.co/hletrd/kanana-2-o-1.3b-Uncensored-MLX-3bit
- Detalles de benchmarks: BENCHMARKS.md y accuracy-by-size.csv en el repositorio del modelo
- Licencia: LICENSE, AIHUB_DATASETS.md y NOTICE en el repositorio del modelo
