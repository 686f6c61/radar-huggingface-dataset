# LiamCarter/Llama-3-8B-GRASPrune-20pct-20261212

## Resumen

Llama-3-8B-GRASPrune-20pct-20261212 es un checkpoint experimental de Llama 3 8B al que se ha aplicado una poda estructurada del 20 % mediante el metodo GRASPrune, partiendo del modelo base meta-llama/Meta-Llama-3-8B. Lo publica el usuario LiamCarter en Hugging Face como linea base (baseline) reproducible de una investigacion sobre poda de modelos, no como un modelo listo para produccion.

El checkpoint no es un transformer estandar: las anchuras de las proyecciones de atencion y de la red feed-forward (FFN) varian capa por capa, por lo que la arquitectura resultante es heterogenea y requiere reconstruir las dimensiones leyendo `meta.json` antes de cargar `pruned_state_dict.safetensors`. Un cargador convencional de Transformers no puede inferir esas formas.

Su relevancia es metodologica: documenta el proceso completo de poda (tiempos, revision del modelo base, provenance) y sirve como referencia para comparar tecnicas de poda estructurada sobre Llama 3 8B. El autor advierte explicitamente de que el 20 % es la tasa solicitada al metodo y puede diferir de la fraccion real de parametros eliminados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only derivado de Llama 3 8B, con anchuras de atencion y FFN variables por capa tras poda estructurada |
| Parametros totales | No disponible (el modelo base tiene ~8 000 millones; la reduccion efectiva no se especifica) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el modelo base Llama 3 8B soporta 8 192 tokens) |
| Tipos de cuantizacion | No disponible (solo se publican pesos en safetensors en precision de entrenamiento) |
| Idiomas soportados | No disponibles |
| Licencia | llama3 (Llama 3 Community License) |
| Formato de pesos | safetensors (`pruned_state_dict.safetensors`) con configuracion de dimensiones en `meta.json` |

## Arquitectura y entrenamiento

El modelo parte de meta-llama/Meta-Llama-3-8B, un transformer decoder-only con atencion por grupos (GQA) y FFN de tipo SwiGLU. Sobre esa base se aplica GRASPrune, una tecnica de poda estructurada que reduce las dimensiones de las proyecciones de atencion y de las capas feed-forward de forma selectiva por capa, generando anchuras distintas en cada bloque. El resultado se almacena como un state dict en safetensors junto con un `meta.json` que describe las dimensiones necesarias para reconstruir la arquitectura antes de la carga estricta.

No se ha realizado ningun reentrenamiento ni ajuste fino posterior a la poda segun la informacion disponible: el proceso documentado es unicamente el job de poda, con inicio el 2026-12-12 19:19:51 (hora de Pekin) y fin el 2026-12-12 19:31:43, es decir, 712 segundos de ejecucion. No se dispone de datos sobre el dataset utilizado (no hay entrenamiento), ni sobre tecnicas de alineacion como RLHF o DPO. La innovacion tecnica destacable es precisamente el esquema de poda estructurada con anchuras heterogeneas por capa y la funcion `rebuild_from_meta` de GRASPrune para reconstruir el modelo.

## Capacidades

- Generacion de texto autoregresiva heredada de Llama 3 8B, potencialmente degradada por la poda y sin ajuste posterior.
- Razonamiento, codigo y matematicas: capacidades heredadas del modelo base, pero sin evaluacion publicada tras la poda.
- Soporte de tool calling / function calling: no confirmado en la informacion disponible (el base Llama 3 8B tiene soporte limitado de chat, pero este checkpoint no documenta plantilla de chat ni fine-tuning instruct).
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles (el modelo base cubre varios idiomas, pero no se documenta el efecto de la poda sobre ellos).
- Capacidades especiales: no se documentan modo thinking, vision ni audio.

## Casos de uso

- Investigacion en poda estructurada: el checkpoint sirve como linea base reproducible para comparar metodos de poda sobre Llama 3 8B, ya que incluye `provenance.json`, `meta.json` y registro temporal del job.
- Estudio de degradacion por capa: al tener anchuras heterogeneas por capa, permite analizar que bloques de atencion y FFN son mas sensibles a la reduccion de dimensiones.
- Validacion de pipelines de reconstruccion de arquitectura: util para probar herramientas que reconstruyen modelos a partir de metadatos (`rebuild_from_meta`) antes de cargar pesos estrictamente.
- Benchmarking de eficiencia computacional: permite medir ahorro de memoria y latencia frente al Llama 3 8B original en el mismo hardware, aunque no hay cifras publicadas.
- Base para recuperacion mediante fine-tuning: punto de partida para experimentos de recuperacion de capacidad tras poda (no documentado, pero coherente con el proposito del checkpoint).
- Docencia y divulgacion tecnica: ejemplo practico de poda estructurada con artefactos de trazabilidad completos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma exacta; el repo ocupa 13,3 GB, lo que sugiere pesos en bf16/fp16 de un modelo ligeramente menor que los ~16 GB del Llama 3 8B original. En cuantizacion 4 bits cabria en torno a 4-5 GB, pero no se ofrecen pesos cuantizados.
- GPU recomendadas: no especificadas por el autor. Por tamano, cabria en GPUs de 16-24 GB (RTX 4090, A10, L4) en bf16, y en GPUs de 24 GB o superiores (A100 40/80 GB, H100) para mayor throughput.
- Cabe en consumer GPU: previsiblemente si en RTX 4090 (24 GB) y GPUs de 16 GB en bf16, siempre que se reconstruya la arquitectura correctamente; no confirmado por el autor.
- Opciones de despliegue: no se documentan. La carga requiere reconstruir las proyecciones con `rebuild_from_meta` de GRASPrune y usar el tokenizer original de Llama 3; vLLM, llama.cpp, Ollama o TGI no pueden cargar este layout sin conversion previa.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Poda / metodo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama-3-8B-GRASPrune-20pct-20261212 | No disponible (~8B base, reduccion no especificada) | No disponible | GRASPrune estructurada 20 % | llama3 | Hugging Face (LiamCarter) |
| meta-llama/Meta-Llama-3-8B | ~8 000 M | 8 192 tokens | Sin poda | llama3 | Hugging Face (oficial) |
| meta-llama/Meta-Llama-3-8B-Instruct | ~8 000 M | 8 192 tokens | Sin poda, ajuste instruct | llama3 | Hugging Face (oficial) |

No se dispone de otros checkpoints comparables de poda estructurada sobre Llama 3 8B en la informacion proporcionada.

## Limitaciones y advertencias

- Checkpoint experimental de investigacion: 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de validacion por terceros.
- El 20 % es la tasa solicitada al metodo, no necesariamente la fraccion real de parametros eliminados, segun el propio autor.
- No hay evaluacion de calidad tras la poda: se desconoce la degradacion en razonamiento, codigo, matematicas o multilingue.
- Carga no estandar: un cargador vanilla de Transformers falla; es obligatorio reconstruir las dimensiones desde `meta.json` con la funcion `rebuild_from_meta` de GRASPrune.
- No se documenta plantilla de chat ni fine-tuning instruct; no es un modelo conversacional listo para uso.
- Licencia llama3: el uso comercial esta sujeto a la Llama 3 Community License y a la Acceptable Use Policy; conviene revisar los archivos `LICENSE`, `Notice` y `USE_POLICY.md` del repo.
- Riesgo de alucinacion y sesgos: no evaluados en este checkpoint; hereda los del modelo base sin cuantificar el efecto de la poda.
- Idiomas soportados no documentados; el efecto de la poda sobre idiomas distintos del ingles es desconocido.
- No se ofrecen pesos cuantizados (GGUF, AWQ, GPTQ), lo que limita el despliegue en hardware de consumo sin conversion adicional.

## Enlaces

- Hugging Face: https://huggingface.co/LiamCarter/Llama-3-8B-GRASPrune-20pct-20261212
- Modelo base: https://huggingface.co/meta-llama/Meta-Llama-3-8B
- Repositorio de GRASPrune: no disponible en la informacion proporcionada
- Paper o blog del metodo: no disponible en la informacion proporcionada
