# BellXP/sgl-250m-single-pass-ar

## Resumen

`sgl-250m-single-pass-ar` es un modelo de lenguaje causal de 308,8 millones de parametros (unos 243 millones sin contar embeddings) desarrollado por el autor BellXP dentro de la familia Sphere Gated Loop (SGL). Se trata de la linea base "single-pass" de esa familia: un transformer pre-norm convencional, sin bucle recurrente ni puerta de control, que sirve como referencia de capacidad equiparable para comparar con las variantes `sgl-250m-anchor-live` y `sgl-250m-flatloop`. Es, por tanto, un modelo de investigacion mas que un asistente de produccion.

La relevancia de este checkpoint es metodologica: fija un punto de comparacion controlado (mismo tokenizador, mismo dataset, mismos pasos de entrenamiento) para medir el efecto de las arquitecturas con bucle. El modelo se entreno sobre aproximadamente 26.200 millones de tokens de FineWeb-Edu con un backbone de 16 capas, `d_model` de 1024, atencion GQA y MLP SwiGLU, con una longitud de contexto de 2048 tokens.

Aunque su rendimiento absoluto es modesto (perplejidad de validacion de 11,16 y media zero-shot de 43,92 en diez tareas), su valor esta en la trazabilidad experimental: es un artefacto reproducible con pesos en `bfloat16`, licencia MIT y metricas verificadas en el paso 25.000 de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal pre-norm, single-pass (sin bucle), atencion GQA |
| Parametros totales | 308.839.424 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 2048 tokens |
| Tipos de cuantizacion | no disponible (pesos publicados en bfloat16; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible (entrenado sobre FineWeb-Edu, predominantemente ingles) |
| Licencia | MIT |
| Formato de pesos | safetensors (`model.safetensors`, bfloat16) |

## Arquitectura y entrenamiento

El modelo es un transformer causal estandar con normalizacion previa: 16 capas, `d_model = 1024`, 16 cabezas de consulta y 4 cabezas KV (atencion con query grouping, GQA), `head_dim = 64`. El MLP usa SwiGLU con `intermediate_size = 4096` y proyeccion `gate_up_proj` fusionada. La codificacion posicional es RoPE con `theta = 10.000`. Los embeddings de entrada y la cabeza LM estan desacoplados (untied), y la normalizacion final es RMSNorm afin con `rms_norm_eps = 1e-6`. Los parametros `loop_times = 1` y `bypass = false` confirman que no hay recurrencia ni puerta: es un transformer de un solo paso.

El entrenamiento consistio en 25.000 pasos con batch de 512 secuencias de 2048 tokens, lo que suma aproximadamente 26.200 millones de tokens de FineWeb-Edu. Se uso AdamW con `lr = 5e-4` y decaimiento coseno en precision `bf16`. El tokenizador es el SentencePiece de TinyLlama/LLaMA con vocabulario de 32.000 entradas. No se documentan fases de RLHF, DPO ni ajuste por instrucciones; es un modelo base preentrenado. La model card verifica que los pesos almacenados coinciden con la implementacion nativa `sgl.model.Model` con una diferencia absoluta maxima de 0,0.

## Capacidades

- Generacion de texto autoregresiva basica en ingles sobre dominios educativos y web.
- Razonamiento de sentido comun y conocimiento factual de nivel bajo-medio (ver benchmarks).
- Respuesta a preguntas de opcion multiple y completado de frases (ARC, OBQA, PIQA, HellaSwag).
- Capacidad limitada de comprension lectora (RACE 30,53) y de modelado de lenguaje de largo alcance (LAMBADA).
- No dispone de tool calling ni function calling documentado.
- No soporta agentes ni razonamiento multi-paso de forma nativa.
- Sin capacidades multimodales (vision, audio) ni modo de pensamiento explicito.
- Multilingue: no confirmado; el corpus de entrenamiento es fundamentalmente ingles.

## Casos de uso

- Linea base de investigacion en arquitecturas recurrentes: sirve para medir el delta de rendimiento de las variantes con bucle (`anchor-live`, `flatloop`) frente a un transformer plano de capacidad equivalente, con protocolo identico de datos y pasos.
- Ablacion controlada de profundidad efectiva: al comparar el empuje de profundidad no entrenado (`K = 2`, CE 3,5440) con el resultado a `K = 1`, se puede cuantificar cuanto aporta realmente la recurrencia en la familia SGL.
- Prototipado rapido en entornos con poca VRAM: con 308,8 millones de parametros en `bfloat16` ocupa aproximadamente 0,6 GB, por lo que cabe en cualquier GPU consumer moderna para pruebas de generacion.
- Generacion de texto de dominio educativo: util para tareas de completado y resumen simple sobre material tipo FineWeb-Edu, donde el modelo fue entrenado.
- Evaluacion de pipelines de `lm_eval`: sirve como sujeto de prueba barato para validar arneses de evaluacion zero-shot con `--prepend-bos`.
- Docencia y reproducibilidad: ejemplo compacto y de licencia permisiva para estudiar el efecto de GQA, SwiGLU, RoPE y RMSNorm en un transformer pequeno.
- Filtrado o scoring de texto: el modelo puede usarse como estimador de perplejidad para clasificar o filtrar textos por su probabilidad bajo el dominio de entrenamiento.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Perplejidad de validacion teacher-forced (`K = 1`, 4.096 secuencias) | CE 2,4122 nats / PPL 11,16 |
| Empuje de profundidad no entrenado (`K = 2`) | CE 3,5440 nats (delta +1,1318) |
| `gen_ppl` en generacion libre (`n = 512`, 1024 tokens, juez TinyLlama-1.1B) | 48,93 (entropia 8,284 bits) |
| Media zero-shot en 10 tareas (`lm_eval`, `--prepend-bos`, `K = 1`) | 43,92 |
| ARC-Easy | 57,83 |
| ARC-Challenge | 26,28 |
| HellaSwag | 39,03 |
| LAMBADA (OpenAI) | 32,23 |
| LAMBADA (Standard) | 23,69 |
| OpenBookQA | 30,20 |
| PIQA | 65,34 |
| RACE | 30,53 |
| SciQ | 83,10 |
| WinoGrande | 50,99 |

No se han publicado comparaciones directas con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en `bfloat16`: en torno a 0,62 GB solo para pesos; con cache KV para contexto de 2048 y batch pequeno, aproximadamente 0,8-1,2 GB.
- VRAM estimada en `float32`: unos 1,24 GB para pesos.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; RTX 3060, RTX 4060, RTX 4090, A100 y H100 funcionan sin problema.
- Cabe holgadamente en GPU consumer, incluidas integradas con suficiente memoria compartida y GPUs de portatil.
- Opciones de despliegue: `transformers` con `trust_remote_code=True` (requerido por el codigo personalizado `sgl`); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Nota: al usar `trust_remote_code`, conviene auditar el codigo remoto antes de ejecutarlo en produccion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| `BellXP/sgl-250m-single-pass-ar` | 308,8 M | 2048 | MIT | Linea base single-pass de la familia SGL |
| `BellXP/sgl-250m-anchor-live` | no disponible | no disponible | no disponible | Variante con bucle y puerta de la misma familia |
| `BellXP/sgl-250m-flatloop` | no disponible | no disponible | no disponible | Variante con bucle de la misma familia |
| TinyLlama-1.1B | 1.100 M | 2048 | Apache 2.0 | Modelo de referencia de tamano superior; se usa como juez en la evaluacion |

No se dispone de datos de rendimiento de las variantes `anchor-live` ni `flatloop` en la informacion proporcionada, por lo que la comparacion cuantitativa queda pendiente.

## Limitaciones y advertencias

- Es un modelo base preentrenado: no esta ajustado por instrucciones ni por preferencias humanas, por lo que no sigue ordenes de forma fiable.
- Riesgo alto de alucinacion y de generar texto incoherente en generacion libre; la `gen_ppl` de 48,93 frente a la perplejidad teacher-forced de 11,16 evidencia una degradacion notable fuera del modo profesor.
- Contexto limitado a 2048 tokens, insuficiente para documentos largos o conversaciones multi-turno extensas.
- Rendimiento zero-shot bajo en tareas de razonamiento (ARC-Challenge 26,28, OpenBookQA 30,20, RACE 30,53), cercano al azar en varias de ellas.
- Idiomas: no se confirma soporte multilingue; el entrenamiento sobre FineWeb-Edu sugiere dominio predominantemente ingles.
- Sesgos: no documentados por el autor, pero heredables del corpus FineWeb-Edu (sesgos de genero, culturales y de representacion).
- Licencia MIT: permite uso comercial, pero no se ofrece garantia alguna sobre calidad o idoneidad para produccion.
- Requiere `trust_remote_code=True` por el codigo personalizado `sgl`, lo que implica ejecutar codigo del autor; auditar antes de desplegar.
- No se documentan cuantizaciones oficiales ni soporte en runtimes de inferencia de alto rendimiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BellXP/sgl-250m-single-pass-ar
- Variante `sgl-250m-anchor-live`: https://huggingface.co/BellXP/sgl-250m-anchor-live
- Variante `sgl-250m-flatloop`: https://huggingface.co/BellXP/sgl-250m-flatloop
- Dataset FineWeb-Edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Tokenizador TinyLlama: https://huggingface.co/TinyLlama/TinyLlama-1.1B
