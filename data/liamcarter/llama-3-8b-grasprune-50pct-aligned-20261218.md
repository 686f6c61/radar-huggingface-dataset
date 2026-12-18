# LiamCarter/Llama-3-8B-GRASPrune-50pct-aligned-20261218

## Resumen

Llama-3-8B-GRASPrune-50pct-aligned-20261218 es un checkpoint derivado de meta-llama/Meta-Llama-3-8B al que se ha aplicado una poda estructurada del 50% mediante el metodo GRASPrune, reduciendo el numero de parametros de los 8.030 millones originales a 4.012.072.960 (una reduccion del 50,0381%). El modelo lo publica el usuario LiamCarter en Hugging Face y se distribuye bajo la licencia llama3 heredada del modelo base.

El checkpoint se presenta en formato safetensors con una disposicion por capas ("layer-wise structured checkpoint") que no es directamente compatible con la carga estandar de transformers: es necesario reconstruir cada capa con las dimensiones de atencion y anchuras de FFN indicadas en `meta.json` antes de cargar `pruned_state_dict.safetensors`, usando el cargador `rebuild_from_meta` de GRASPrune. El ajuste nativo empleado es `keep_ratio=0.424`.

Su relevancia radica en que ejemplifica una linea de trabajo de compresion de LLM: obtener un modelo de ~4B parametros efectivos a partir de un 8B sin reentrenamiento completo, con el objetivo de reducir requisitos de memoria y coste de inferencia. No obstante, la informacion publicada es muy limitada: no hay datos de benchmarks, idiomas ni pipeline declarados, y el repositorio registra 0 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3), con poda estructurada por capas |
| Parametros totales | 4.012.072.960 (50,0381% de reduccion respecto al base de 8B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card (el modelo base Llama 3 8B soporta 8.192 tokens) |
| Tipos de cuantizacion | no disponible (solo se publican pesos safetensors; no hay GGUF ni cuantizaciones precomputadas) |
| Idiomas soportados | no disponible (no declarados; el base Llama 3 esta orientado a ingles y multilingue limitado) |
| Licencia | llama3 (Llama 3 Community License) |
| Formato de pesos | safetensors, checkpoint estructurado por capas (`pruned_state_dict.safetensors` + `meta.json`) |

## Arquitectura y entrenamiento

El modelo parte de Meta-Llama-3-8B, un transformer decoder-only con atencion de causalidad completa, RoPE y FFN de tipo SwiGLU. Sobre esa arquitectura se aplica GRASPrune, un metodo de poda estructurada que reduce dimensiones de atencion y anchuras de FFN capa por capa hasta alcanzar un objetivo del 50% de parametros eliminados. El checkpoint resultante conserva 4.012.072.960 parametros y se guarda como un estado por capas que requiere reconstruccion previa a la carga mediante `meta.json` y el cargador `rebuild_from_meta` de GRASPrune.

No se documenta en la model card el proceso de recuperacion tras la poda: no se indica si hubo fine-tuning posterior, cuantos tokens se usaron, ni si se aplico destilacion, RLHF o DPO. La variante publicada se etiqueta como "original baseline" y el ajuste nativo es `keep_ratio=0.424`. Tampoco se describe la composicion del dataset de calibracion o evaluacion. Las marcas de tiempo del checkpoint (pesos y evaluacion CS5) corresponden a diciembre de 2026 en zona UTC+08:00.

## Capacidades

- Generacion de texto autoregresiva heredada del modelo base Llama 3 8B, condicionada por la perdida de capacidad derivada de la poda del 50%.
- Razonamiento y conocimiento general: el autor menciona una evaluacion "CS5" (probablemente un conjunto de tareas de sentido comun), pero no publica resultados numericos.
- Codigo y matematicas: capacidad esperable del base, aunque no verificada en la informacion disponible.
- Tool calling y function calling: no documentado; depende de la plantilla de chat y del post-entrenamiento del base, no del checkpoint podado.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingues: no documentadas; el base Llama 3 8B tiene soporte limitado fuera del ingles.
- Capacidades especiales (vision, audio, modo pensamiento): no disponibles; es un modelo exclusivamente de texto.

## Casos de uso

- Investigacion en compresion de modelos: servir como referencia reproducible de poda estructurada al 50% sobre Llama 3 8B, permitiendo comparar curvas de degradacion frente al modelo original en tareas de sentido comun.
- Despliegue con restricciones de memoria: al reducir los parametros a ~4B, el checkpoint puede caber en GPU de consumo con cuantizacion adicional, aunque requiere primero reconstruir las capas con `meta.json`.
- Experimentos de destilacion o recuperacion: usar el checkpoint podado como inicializacion para fine-tuning de recuperacion y medir cuanto rendimiento se recupera respecto al base.
- Evaluacion de pipelines de inferencia: probar el cargador `rebuild_from_meta` de GRASPrune en frameworks propios y validar la compatibilidad con vLLM o llama.cpp tras convertir el checkpoint a un formato estandar.
- Estudio de eficiencia energetica: comparar latencia y throughput del modelo podado frente al Llama 3 8B original en el mismo hardware para cuantificar el ahorro real.
- Docencia y formacion: ilustrar en cursos de IA el impacto de la poda estructurada en un LLM conocido, con un caso concreto y verificable.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona una evaluacion "CS5" con marca de tiempo, pero no incluye puntuaciones ni comparaciones con el modelo base.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 8 GB solo para pesos (4,01B parametros x 2 bytes), mas overhead de KV cache y activaciones; en la practica se recomienda al menos 12-16 GB para contexto moderado.
- VRAM estimada con cuantizacion a 8 bits: ~4-5 GB de pesos; a 4 bits: ~2,5-3 GB de pesos, aunque no se publican cuantizaciones listas para usar.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 para inferencia comoda en bf16; RTX 3090/4080 con cuantizacion.
- Cabe en GPU de consumo: si, previsiblemente en RTX 4090, 3090 y 4080 en bf16 con contexto limitado, y en GPUs de 8-12 GB tras cuantizacion, siempre que se resuelva la reconstruccion de capas.
- Opciones de despliegue: no hay conversion oficial a GGUF, vLLM ni Ollama; el checkpoint requiere el cargador `rebuild_from_meta` de GRASPrune o una conversion manual a un formato estandar antes de usar esos motores.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Llama-3-8B-GRASPrune-50pct-aligned (este) | 4,01B | no disponible (base: 8.192) | llama3 | HF, safetensors por capas | Requiere cargador especifico; sin benchmarks publicados |
| meta-llama/Meta-Llama-3-8B | 8,03B | 8.192 | llama3 | HF, safetensors estandar | Modelo base de referencia, ampliamente soportado |
| Mistral-7B-v0.3 | 7,24B | 32.768 | Apache 2.0 | HF, safetensors y GGUF | Alternativa de tamano similar con licencia permisiva |
| Qwen2.5-3B | 3,09B | 32.768 | Apache 2.0 | HF, safetensors y GGUF | Modelo nativo de ~3B, sin necesidad de poda |

## Limitaciones y advertencias

- La poda del 50% sin recuperacion documentada implica una degradacion de calidad no cuantificada; no hay benchmarks que permitan estimar la perdida real.
- El checkpoint no es cargable directamente con `AutoModelForCausalLM.from_pretrained`; requiere reconstruccion de capas con `meta.json` y el cargador de GRASPrune, lo que limita su uso en pipelines estandar.
- No se publican cuantizaciones (GGUF, AWQ, GPTQ) ni conversiones a motores de inferencia habituales.
- Licencia llama3: uso comercial sujeto a la Llama 3 Community License y a la politica de uso aceptable de Meta; hay que revisar los archivos `LICENSE`, `Notice` y `USE_POLICY.md` del repositorio.
- Idiomas no declarados; el modelo base esta orientado principalmente al ingles y su soporte multilingue es limitado.
- Riesgo de alucinacion inherente a los LLM, potencialmente agravado por la poda.
- Repositorio con 0 descargas y 0 likes: no hay evidencia de validacion por parte de la comunidad.
- La model card contiene texto en chino y referencias a evaluaciones internas no publicadas; la trazabilidad del proceso de poda es parcial.

## Enlaces

- Hugging Face: https://huggingface.co/LiamCarter/Llama-3-8B-GRASPrune-50pct-aligned-20261218
- Modelo base: https://huggingface.co/meta-llama/Meta-Llama-3-8B
- Metadatos del checkpoint: `provenance.json` (en el repositorio)
- Checksums: `SHA256SUMS` (en el repositorio)
- Licencia: `LICENSE` (en el repositorio)
- Aviso: `Notice` (en el repositorio)
- Politica de uso aceptable: `USE_POLICY.md` (en el repositorio)
