# LiamCarter/Llama-2-7B-LLM-Pruner-50pct-aligned-20261218

## Resumen

Llama 2 7B · LLM-Pruner · 50% pruning target es un checkpoint derivado de Llama 2 7B publicado por el usuario LiamCarter en Hugging Face. Se trata de una poda estructurada por capas aplicada con el metodo LLM-Pruner sobre el modelo base `meta-llama/Llama-2-7b-hf`, con un objetivo de reduccion del 50% de parametros. El resultado conserva 3.368.988.672 parametros (una reduccion del 50,0033% respecto al modelo original de aproximadamente 6.740 millones), manteniendo la arquitectura transformer decoder-only de Llama 2 pero con dimensiones de atencion y anchuras de FFN reducidas capa a capa.

El checkpoint se distribuye como safetensors con pesos en BF16 y requiere reconstruir cada capa a partir de las dimensiones recogidas en `meta.json` antes de cargar `pruned_state_dict.safetensors`. La variante se identifica como "original baseline" y emplea un ajuste nativo `native_ratio=0.6479`. El repositorio ocupa 6,7 GB e incluye metadatos de procedencia, sumas de verificacion SHA256, licencia y politica de uso aceptable.

Su relevancia es metodologica: sirve como referencia reproducible de poda estructurada al 50% sobre Llama 2 7B, util para investigar compromisos entre compresion y calidad en modelos de lenguaje de tamano medio. No obstante, el repositorio no documenta resultados de evaluacion ni detalles de alineamiento adicional, y su uso en produccion requiere validacion propia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 2) con poda estructurada por capas |
| Parametros totales | 3.368.988.672 (reduccion del 50,0033% respecto al base) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada de Llama 2 7B: 4096 tokens, no confirmado en la model card) |
| Tipos de cuantizacion | No disponible (pesos exportados en BF16; no se documentan cuantizaciones GGUF/INT8/INT4) |
| Idiomas soportados | No disponibles |
| Licencia | llama2 (Llama 2 Community License) |
| Formato de pesos | safetensors (checkpoint estructurado por capas, BF16) |

## Arquitectura y entrenamiento

El modelo parte de Llama 2 7B, un transformer decoder-only con atencion causal, normalizacion RMSNorm, activacion SwiGLU y embeddings rotatorios (RoPE). Sobre esa base se aplica LLM-Pruner, un metodo de poda estructurada que elimina canales o dimensiones completas de atencion y de la red feed-forward capa a capa, de modo que la estructura resultante sigue siendo densa y directamente ejecutable. El objetivo de poda es del 50% y el ajuste nativo empleado es `native_ratio=0.6479`.

No se documentan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo fases de RLHF, DPO o fine-tuning de recuperacion tras la poda. El checkpoint se etiqueta como "original baseline", lo que sugiere que no se aplico un ajuste posterior de recuperacion de calidad. El proceso de carga exige reconstruir cada capa con las dimensiones de atencion y FFN indicadas en `meta.json` y usar la implementacion de Llama de LLM-Pruner con buffers rotatorios persistentes; el state dict incluye 32 buffers `rotary_emb.inv_freq`.

## Capacidades

- Generacion de texto autoregresiva en el estilo de Llama 2 7B, con calidad degradada previsiblemente por la poda del 50%.
- Razonamiento y respuesta a instrucciones solo en la medida en que el modelo base Llama 2 7B las soporte; no se documenta fine-tuning de instrucciones ni de alineamiento adicional.
- Generacion de codigo y matematicas basicas heredadas del modelo base, sin garantias tras la poda.
- Soporte de tool calling / function calling: no documentado en la model card; depende de la implementacion y del modelo base, no confirmado.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingues: no disponibles; Llama 2 7B base esta orientado principalmente a ingles.
- Capacidades especiales (modo thinking, vision, audio): no disponibles.

## Casos de uso

- Investigacion en compresion de modelos: sirve como punto de partida reproducible para medir el impacto de una poda estructurada del 50% sobre Llama 2 7B en tareas de lenguaje, comparando con el modelo base y con otras tecnicas de poda o destilacion.
- Experimentos de recuperacion tras poda: el checkpoint puede usarse como inicializacion para fine-tuning o destilacion de recuperacion, evaluando cuanto rendimiento se recupera con un presupuesto de datos reducido.
- Despliegue en entornos con memoria limitada: con 3.369 millones de parametros en BF16 (unos 6,7 GB de pesos), puede ejecutarse en GPUs consumer de 8-12 GB si se aplica cuantizacion adicional, aunque esta no viene documentada en el repositorio.
- Estudio de escalado de arquitectura: las dimensiones reducidas por capa permiten analizar como afecta la poda por capa a la perplejidad y a tareas de sentido comun (la model card menciona evaluaciones CS5, aunque no publica resultados).
- Benchmarking de metodos de poda: util como baseline "original" frente a variantes con ajuste de recuperacion, al estar etiquetado explicitamente como variante baseline.
- Docencia y prototipado: ejemplo practico de como exportar y cargar un checkpoint podado estructurado con LLM-Pruner, incluyendo la necesidad de reconstruir capas desde `meta.json`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona que se guardaron resultados de evaluacion de sentido comun (CS5), pero no incluye cifras ni tabla comparativa.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 6,7 GB solo para pesos, mas memoria para activaciones y cache KV; en la practica, entre 8 y 10 GB segun longitud de contexto y batch.
- VRAM estimada con cuantizacion INT8: alrededor de 3,4-4 GB de pesos; con INT4, alrededor de 2-2,5 GB (cuantizaciones no documentadas en el repositorio y que requeririan conversion propia).
- GPU recomendadas: A100, H100 o L40S para inferencia de alta concurrencia; RTX 4090, RTX 3090 o RTX A6000 para uso individual; GPUs consumer de 8-12 GB (RTX 3060 12GB, RTX 4070) son viables en BF16 con contexto moderado o tras cuantizacion.
- Opciones de despliegue: al ser un checkpoint estructurado con dimensiones modificadas por capa, no es compatible directamente con vLLM, TGI, llama.cpp u Ollama sin conversion previa; requiere la implementacion de Llama de LLM-Pruner con buffers rotatorios persistentes y reconstruccion de capas desde `meta.json`.
- Latencia y throughput estimados: no disponibles; al ser un modelo denso de 3,37B parametros, el coste por token es aproximadamente la mitad que el de Llama 2 7B, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Llama-2-7B-LLM-Pruner-50pct-aligned-20261218 | 3,37B | No disponible (base: 4096) | llama2 | Hugging Face, 0 descargas | Poda estructurada 50% con LLM-Pruner, variante baseline |
| meta-llama/Llama-2-7b-hf | 6,74B | 4096 | llama2 | Hugging Face, ampliamente usado | Modelo base sin podar; mayor calidad esperada |
| Llama-2-7b-chat-hf | 6,74B | 4096 | llama2 | Hugging Face | Variante alineada para instrucciones |
| Sheared-LLaMA-2.7B | 2,7B | 4096 | llama2 | Hugging Face | Poda + destilacion continua; documenta recuperacion de calidad |
| TinyLlama-1.1B | 1,1B | 2048 | llama2 | Hugging Face | Entrenado desde cero con datos de Llama 2 |

La comparativa directa con modelos de poda similares es limitada porque el repositorio no publica metricas de calidad; la principal diferencia frente a alternativas como Sheared-LLaMA es la ausencia de una fase de recuperacion documentada.

## Limitaciones y advertencias

- La poda del 50% sin recuperacion documentada implica una degradacion sustancial esperable en perplejidad, coherencia y tareas de razonamiento; no hay datos publicados que cuantifiquen esta perdida.
- No se documentan sesgos especificos, pero hereda los sesgos conocidos de Llama 2 7B base (datos de entrenamiento en ingles, sesgos de genero y culturales).
- Riesgo de alucinacion elevado en relacion con el modelo base, agravado por la reduccion de capacidad.
- Idiomas soportados no disponibles; el modelo base esta orientado al ingles, por lo que el rendimiento en castellano sera limitado.
- Restricciones de licencia: Llama 2 Community License, con condiciones de uso comercial, umbrales de usuarios mensuales y politicas de uso aceptable que deben revisarse en `LICENSE.txt` y `USE_POLICY.md`.
- Compatibilidad de despliegue limitada: no es un checkpoint estandar de Hugging Face Transformers; requiere reconstruir capas desde `meta.json` y usar la implementacion de LLM-Pruner con buffers rotatorios persistentes, lo que complica su integracion en pipelines de produccion.
- Repositorio con 0 descargas y 0 likes, creado en diciembre de 2026: no hay evidencia de validacion por parte de la comunidad.
- El nombre del repositorio incluye "aligned", pero la model card no documenta ningun proceso de alineamiento; debe tratarse como una afirmacion no verificada.
- No se proporcionan sumas de verificacion verificadas externamente ni resultados de evaluacion reproducibles en la informacion disponible.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/LiamCarter/Llama-2-7B-LLM-Pruner-50pct-aligned-20261218
- Modelo base: https://huggingface.co/meta-llama/Llama-2-7b-hf
- Metadatos de procedencia: https://huggingface.co/LiamCarter/Llama-2-7B-LLM-Pruner-50pct-aligned-20261218/blob/main/provenance.json
- Sumas de verificacion: https://huggingface.co/LiamCarter/Llama-2-7B-LLM-Pruner-50pct-aligned-20261218/blob/main/SHA256SUMS
- Licencia: https://huggingface.co/LiamCarter/Llama-2-7B-LLM-Pruner-50pct-aligned-20261218/blob/main/LICENSE.txt
- Aviso legal: https://huggingface.co/LiamCarter/Llama-2-7B-LLM-Pruner-50pct-aligned-20261218/blob/main/Notice
- Politica de uso aceptable: https://huggingface.co/LiamCarter/Llama-2-7B-LLM-Pruner-50pct-aligned-20261218/blob/main/USE_POLICY.md
