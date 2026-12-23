# kuxxnai/Muse-Glimmer-1.5-30B-CHiPS-Abliterated-8GB-GGUF

## Resumen

Muse-Glimmer-1.5-30B-CHiPS-Abliterated-8GB-GGUF es una cuantizacion GGUF derivada y de muy bajo peso (2,25 bits por peso efectivos) del modelo Muse-Glimmer-1.5-30B en su variante CHiPS-Abliterated, publicada por el usuario kuxxnai. El objetivo declarado es ejecutar un modelo de aproximadamente 27.850 millones de parametros en un portatil con 8 GB de VRAM reales, tanto con las 52 capas en GPU (7,31 GiB) como en modo hibrido CPU/GPU (8,21 GiB con `off4`).

La pieza tecnica diferencial es la tecnica SBSB-v2 (Super-Block Scale Baking), que destila escalas de superbloque desde un profesor CHiPS Q8_0 para recuperar calidad en cuantizaciones de 2 bits. El autor reporta una reduccion del 30,1 % en divergencia KL media (0,4926 a 0,3443) frente a su propia version previa al horneado, con un coste de 0 bytes adicionales.

El modelo esta orientado a generacion de texto conversacional en japones e ingles, con soporte de modo de razonamiento interno (etiquetas think) y tool calling. La licencia declarada es Apache 2.0, aunque el propio autor advierte de que no es una publicacion oficial de Meta, Unsloth ni Kujirachan.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (arquitectura base de Muse-Glimmer-1.5-30B; detalles internos no disponibles en la informacion proporcionada) |
| Parametros totales | 27.854.794.240 (~27,85 B) |
| Parametros activos | no disponible |
| Longitud de contexto | 16.384 tokens (contexto de referencia en las pruebas reportadas; el maximo nativo no se indica) |
| Tipos de cuantizacion | GGUF de ~2,25 bpw (variante full-GPU, 7,85 GB) y ~2,53 bpw (variante Q4KJA hibrida, 8,82 GB); KV cache q8_0 |
| Idiomas soportados | japones (ja), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp, requiere build b13559 o superior) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base Muse-Glimmer-1.5-30B (numero de capas, dimensiones, tipo de atencion ni si emplea mecanismos de atencion lineal o decodificacion especulativa). Si se indica que el modelo tiene 52 capas, dato deducible de la nomenclatura de offload (`off0` = 52/52 capas en GPU; `off4` = 48/52 capas en GPU). El modelo base proviene de `meta-models/Muse-Glimmer-1.5-30B`, sobre el que se aplico una modificacion CHiPS y una ablacion de rechazos (abliterated), y posteriormente una cuantizacion por parte de Kujirachan.

El proceso de cuantizacion de esta ficha combina dos tecnicas: por un lado, cuantizacion con matriz de importancia (imatrix) para minimizar el error en pesos de baja precision; por otro, SBSB-v2 (Super-Block Scale Baking), que ajusta las escalas de superbloque usando como profesor una cuantizacion CHiPS Q8_0. El autor reporta que, en un conjunto de validacion estratificado de 65 bins (`32 x 512` tokens), la divergencia KL de cola paso de 0,6419 a 0,3523 (-45,1 %), la perplejidad de holdout de 10,1874 a 7,6629 y el Top-1 de 70,45 % a 78,75 % (+8,30 puntos), con una deriva de horneado FP16 de -0,000002 y sin incremento de tamano. No se documentan datos de entrenamiento del modelo base (tokens, composicion del dataset, RLHF o DPO) en la informacion proporcionada.

## Capacidades

- Generacion de texto conversacional en japones e ingles.
- Modo de razonamiento interno mediante etiquetas think, con parametro `--reasoning-effort` (el autor recomienda `low` y `max_tokens` de al menos 1024 para evitar truncamientos por `finish=length`).
- Soporte de tool calling / function calling (el autor reporta pruebas especificas de "Tool" con throughput medido).
- Generacion de codigo y resumenes (categorias "Code" y "Summary" evaluadas en las pruebas de rendimiento).
- Comportamiento "abliterated" o decensored: el autor reporta 0/30 rechazos explicitos sobre 30 peticiones abstractas y 30/30 respuestas normales sobre 30 prompts benignos.
- Capacidades de agentes y razonamiento multi-paso: no se documentan explicitamente en la informacion disponible.
- Vision, audio u otras modalidades: no disponibles.

## Casos de uso

- Asistente conversacional local en japones e ingles sobre portatiles con 8 GB de VRAM: el modelo cabe completo en GPU (`off0`, 7,31 GiB) con 16K de contexto y KV q8_0, lo que permite desplegar un asistente privado sin depender de la nube.
- Generacion de codigo en estaciones de trabajo modestas: con ~16 tok/s en decodificacion simple y soporte de tool calling, es viable para autocompletado asistido, generacion de scripts y refactorizacion interactiva en equipos sin GPU de gama alta.
- Resumen de documentos largos en japones: el contexto de 16K tokens y el modo de razonamiento permiten resumir informes tecnicos o actas; el autor mide hasta 50,91 tok/s en primera ejecucion en frio con ngram speculativo en tareas de resumen.
- Evaluacion de tecnicas de cuantizacion extrema: el repositorio incluye recetas, codigo de SBSB-v2 y registros de evaluacion (KLD, PPL, Top-1), lo que lo convierte en material de referencia para investigadores que estudian compresion de modelos a ~2 bits.
- Prototipado de agentes con tool calling en entornos con restricciones de VRAM: la variante `off4` (8,21 GiB) permite ejecutar 48 de 52 capas en GPU con 317 MiB libres, adecuada para pruebas de integracion de funciones externas.
- Investigacion sobre alineacion y rechazo: la variante abliterated, con 0/30 rechazos reportados, sirve para estudiar el efecto de la ablacion de direcciones de rechazo y su interaccion con la cuantizacion.
- Despliegue en servidor llama.cpp (`llama-server`) para APIs locales compatibles con endpoints: el modelo esta etiquetado como `endpoints_compatible`.

## Benchmarks y rendimiento

El autor publica mediciones de rendimiento en un RTX 4060 Laptop 8GB con limite de 45 W, contexto 16K, KV q8_0 y llama.cpp b13559:

| Metrica | candidateD full-GPU (`off0`) | candidateC Q4KJA (`off4`) |
|---|---|---|
| Tamano efectivo | 7,85 GB / 7,31 GiB (2,25 bpw) | 8,82 GB / 8,21 GiB (2,53 bpw) |
| Capas en GPU | 52/52 (`token_embd` en CPU) | 48/52 |
| Decodificacion simple | 15,72–15,97 tok/s | 11,66–12,04 tok/s |
| Primera ejecucion + ngram (resumen) | 50,91 tok/s | 17,75 tok/s |
| Primera ejecucion + ngram (tool) | 35,60 tok/s | 16,43 tok/s |
| Primera ejecucion + ngram (codigo) | 16,85 tok/s | no disponible |
| VRAM libre minima | 397 MiB (425 MiB sin spec) | 301 MiB (317 MiB sostenido) |
| KLD media vs Q8_0 estandar | 0,3443 (-30,1 % vs pre-bake 0,4926) | no disponible |
| PPL media | 2,6474 | no disponible |
| Top-1 coincidente | 82,19 % | no disponible |
| Rechazos en sanity check | 0/30 | 0/30 |

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K) en la informacion disponible. Las unicas metricas de calidad son las de divergencia KL, perplejidad y coincidencia Top-1 frente a una referencia Q8_0 estandar.

## Requisitos de hardware

- VRAM estimada: 7,31 GiB para la variante full-GPU (`off0`, 52/52 capas) y 8,21 GiB para la variante hibrida (`off4`, 48/52 capas), ambas con contexto de 16K y KV cache q8_0.
- GPU recomendadas: el autor valida sobre RTX 4060 Laptop 8GB con limite de 45 W; por tamano, cualquier GPU con 8 GB o mas de VRAM (RTX 3060 Ti, RTX 4060, RTX 4070, L4, A10) es candidata. En GPUs de 24 GB o mas (RTX 4090, A100, H100) el modelo cabe sobradamente y puede ejecutarse con contexto mayor.
- Cabe en GPU consumer: si, en GPU de 8 GB, que es precisamente el objetivo declarado del repositorio.
- Opciones de despliegue: llama.cpp (build b13559 o superior), `llama-server` para API local, y cualquier runtime compatible con GGUF. No se mencionan vLLM, TGI ni Ollama en la informacion disponible.
- Latencia y throughput: 15,72–15,97 tok/s en decodificacion simple y hasta 50,91 tok/s en primera ejecucion con ngram speculativo (match=4) en el RTX 4060 Laptop a 45 W.
- Nota operativa del autor: usar `max_tokens >= 1024` (recomendado 1024–2048) y `--reasoning-effort low` para evitar truncamientos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion / tamano | Licencia | Notas |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-CHiPS-Abliterated-8GB (este) | ~27,85 B | 16K (referencia) | GGUF 2,25 bpw, 7,85 GB | Apache 2.0 | Full-GPU en 8 GB, SBSB-v2 |
| Kujirachan/Muse-Glimmer-1.5-30B-CHiPS-Abliterated-GGUF | ~27,85 B | no disponible | GGUF (Q8_0 como referencia) | no disponible | Base upstream, sin optimizacion para 8 GB |
| kuxxnai/Muse-Glimmer-1.5-30B-8GB-JA-GGUF | ~27,85 B | no disponible | GGUF para 8 GB | no disponible | Edicion estandar no abliterated |
| meta-models/Muse-Glimmer-1.5-30B | ~27,85 B | no disponible | pesos completos | no disponible | Modelo original |

La comparativa se limita a variantes del mismo linaje, ya que no se dispone de datos de modelos de otros fabricantes con caracteristicas equivalentes en la informacion proporcionada.

## Limitaciones y advertencias

- Cuantizacion extrema (~2,25 bpw): aunque SBSB-v2 reduce la degradacion, la KLD media frente a Q8_0 sigue siendo de 0,3443, lo que implica perdida de calidad no despreciable respecto al modelo completo.
- Modelo abliterated: la eliminacion de mecanismos de rechazo puede incrementar la probabilidad de generar contenido inapropiado o inseguro; el autor etiqueta el repositorio como `not-for-all-audiences`.
- Idiomas limitados a japones e ingles; el rendimiento en castellano no esta documentado y previsiblemente sera inferior.
- El modo de razonamiento interno consume tokens y puede provocar truncamientos si `max_tokens` es demasiado bajo.
- Licencia Apache 2.0 declarada, pero el autor advierte explicitamente de que no es una publicacion oficial de Meta, Unsloth ni Kujirachan; conviene verificar la procedencia y los terminos de la cadena de modelos base antes de uso comercial.
- No se han publicado benchmarks academicos estandar, por lo que las afirmaciones de calidad se basan unicamente en metricas internas del autor (KLD, PPL, Top-1 y sanity check de rechazos).
- El sanity check de rechazos usa un conjunto de prompts distinto del empleado por Kujirachan (90 prompts), por lo que los resultados no son directamente comparables.
- Riesgo de alucinacion no cuantificado en la informacion disponible.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; el mantenimiento y la validacion por terceros son limitados.

## Enlaces

- Hugging Face (este repositorio): https://huggingface.co/kuxxnai/Muse-Glimmer-1.5-30B-CHiPS-Abliterated-8GB-GGUF
- Modelo base upstream: https://huggingface.co/Kujirachan/Muse-Glimmer-1.5-30B-CHiPS-Abliterated-GGUF
- Modelo original: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Edicion estandar 8GB: https://huggingface.co/kuxxnai/Muse-Glimmer-1.5-30B-8GB-JA-GGUF
- Recetas de cuantizacion, codigo SBSB-v2 y logs de evaluacion: https://github.com/KURENAI-beat/Muse-Glimmer-1.5-30B-8GB-Research
