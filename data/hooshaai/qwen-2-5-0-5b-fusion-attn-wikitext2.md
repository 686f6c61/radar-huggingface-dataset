# Hooshaai/qwen-2.5-0.5b-fusion-attn-wikitext2

## Resumen

`qwen-2.5-0.5b-fusion-attn-wikitext2` es un checkpoint experimental publicado por Hooshaai dentro de su "Attention Surgery Zoo", un banco de pruebas controlado que compara arquitecturas de atencion sobre un mismo modelo base. El punto de partida es `Qwen/Qwen2.5-0.5B` (494 millones de parametros, 24 capas de decoder, dimension oculta 896, 14 cabezas de consulta y 2 cabezas KV), sobre el que se sustituyen quirurgicamente 18 de las 24 capas de atencion por el operador `fusion_attn` (`FUSIONATTN`) de la libreria NeuralOps, manteniendo las 6 capas restantes con la atencion GQA original de Qwen2 en un patron hibrido 3:1.

Tras la sustitucion, el modelo se somete a una destilacion de conocimiento en dos etapas sobre WikiText-2 (`Salesforce/wikitext`, configuracion `wikitext-2-raw-v1`), entrenada en una unica NVIDIA GeForce RTX 3090 de 24 GB. El checkpoint es relevante como evidencia empirica de cuanto se degrada un modelo compacto cuando se reemplaza la atencion softmax completa por variantes subcuadraticas: la perplejidad salta de 15,38 en el profesor a 176.122,80 en cero-shot tras la cirugia, y la destilacion la reduce a 6.215,12, una mejora relativa del 96,47 % que aun queda muy lejos del rendimiento original.

Se trata, por tanto, de un artefacto de investigacion reproducible y no de un modelo listo para produccion. Su interes esta en la telemetria de destilacion y en la metodologia de "attention surgery", no en su calidad de generacion de texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder causal Qwen2 con atencion hibrida: 18/24 capas con operador `fusion_attn` (atencion dispersa con compuertas por bloques) y 6/24 capas con GQA softmax nativa |
| Parametros totales | 535.963.552 (pesos en el Hub); el modelo base declara 494 M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible de forma explicita; la evaluacion se realizo a longitud de secuencia 512. El operador usa ruta densa con N <= 128 y ruta dispersa en secuencias largas |
| Tipos de cuantizacion | No disponible en la informacion publicada; los pesos se distribuyen en FP16 completo (1022,33 MB) mas un adaptador |
| Idiomas soportados | Ingles (`en`) |
| Licencia | MIT (enlace a `github.com/tahamajs/NeuralOps`) |
| Formato de pesos | Safetensors (FP16 completo mas adaptador); libreria `neuralops` |

## Arquitectura y entrenamiento

El operador `fusion_attn` (`FUSIONATTN`, familia `hybrid`) es una atencion dispersa hibrida con compuertas por bloques que despacha dos rutas de ejecucion: atencion densa cuando la secuencia tiene N <= 128 o en atencion cruzada, y atencion dispersa con gating por bloques en secuencias largas. Soporta causalidad autoregresiva, gestion de Grouped-Query Attention, RoPE gestionado por adaptador con theta = 1.000.000 y un despacho de kernel en tres niveles (CUDA, Triton y PyTorch). La cirugia `hybrid_3_1` sustituye las capas de indices [0, 1, 2, 4, 5, 6, 8, 9, 10, 12, 13, 14, 16, 17, 18, 20, 21, 22] y conserva como anclas nativas las capas [3, 7, 11, 15, 19, 23]. Cada capa transplantada hereda exactamente los tensores `q_proj`, `k_proj`, `v_proj` y `o_proj` del profesor, sin proyecciones de salida duplicadas y con expansion de cabezas KV de 2 a 14.

La destilacion se ejecuto con la arquitectura de cacheado offline de representaciones de NeuralOps, en una RTX 3090 de 24 GB y con 0 MB de VRAM ocupada por el profesor. La etapa 1 (presupuesto del 30 %, 136 pasos) congela el backbone y alinea el subespacio entrenando solo modulos de atencion y normalizaciones de capa, con pesos maestros en FP32, AMP FP16 con `GradScaler`, AdamW (lr = 2,0e-4, weight decay 0,01, recorte de gradiente 1,0) y una perdida de MSE por capa sobre estados ocultos mas un termino adicional cuyo detalle queda truncado en la informacion disponible. La etapa 2 y la composicion exacta del dataset de destilacion no se detallan mas alla de WikiText-2.

## Capacidades

- Generacion de texto autoregresiva causal en ingles, con soporte de pipeline `text-generation`.
- Conversacion multi-turno declarada en las etiquetas del Hub (`conversational`).
- Ruta de atencion densa para secuencias cortas (N <= 128) y ruta dispersa con gating por bloques para secuencias largas.
- Soporte de Grouped-Query Attention y RoPE con theta = 1.000.000.
- Capacidad de ser comparado de forma directa con el resto de variantes del zoo de atencion de Hoosha AI gracias a metricas homogeneas en WikiText-2.
- No se documentan capacidades de tool calling, function calling, agentes, vision, audio, modo de razonamiento extendido ni capacidades matematicas o de codigo especificas.

## Casos de uso

- Banco de pruebas de arquitecturas de atencion: el checkpoint sirve para medir el coste de perplejidad de sustituir atencion softmax por atencion dispersa subcuadratica en un modelo de 0,5 B, usando la perplejidad en WikiText-2 como metrica comparable entre variantes.
- Investigacion sobre destilacion de conocimiento tras cirugia de atencion: la telemetria publicada (de 176.122,80 a 6.215,12 de perplejidad) permite reproducir protocolos de congelado del backbone y alineacion de subespacos con un presupuesto de 136 pasos en una sola GPU de consumo.
- Validacion de implementaciones de kernels: al exponer un despacho CUDA/Triton/PyTorch con ruta densa y ruta dispersa, es util para comprobar correccion numerica de nuevas implementaciones de atencion frente a la referencia GQA.
- Estudio de la proporcion hibrida: permite comparar ratios de sustitucion (el 3:1 documentado frente a alternativas) aislando el efecto de las capas ancla nativas en la recuperacion de perplejidad.
- Prototipado de pipelines de evaluacion: el pipeline `text-generation` con pesos safetensors en FP16 y tamano de repo de 1,3 GB permite montar evaluaciones de perplejidad sobre `wikitext-2-raw-v1` en una unica GPU consumer.
- Reproduccion de resultados del zoo: junto con el dataset `Hooshaai/neuralops-results` y el leaderboard del Space, sirve para auditar las cifras declaradas y verificar que los experimentos son deterministas.
- No es adecuado para atencion al cliente, generacion de codigo en produccion ni despliegues reales, dada la perplejidad de 6.215,12 frente a los 15,38 del modelo base.

## Benchmarks y rendimiento

Resultados declarados por el autor en WikiText-2 (`wikitext-2-raw-v1`, split de validacion) a longitud de secuencia 512, `batch_size=8`, `grad_accum=4`, en NVIDIA GeForce RTX 3090 de 24 GB. El campo `verified` del model-index es `false`.

| Metrica | Valor |
|---|---:|
| Perplejidad del profesor (`Qwen/Qwen2.5-0.5B`, GQA softmax exacta) | 15,38 |
| Perplejidad del estudiante en cero-shot tras la cirugia (sin destilacion) | 176.122,80 |
| Perplejidad del estudiante tras destilacion en dos etapas | 6.215,12 |
| Delta absoluto de perplejidad | -169.907,68 |
| Reduccion relativa de perplejidad | 96,47 % |

## Requisitos de hardware

- El modelo tiene 535.963.552 parametros y pesos FP16 completos de 1022,33 MB, mas un adaptador; el repositorio ocupa 1,3 GB.
- VRAM estimada para inferencia en FP16: entorno a 1,1 GB de pesos mas memoria de activaciones y caché KV, aproximadamente 2 GB en secuencias moderadas. Con cuantizacion de 8 bits o 4 bits (no publicada) podria reducirse a menos de 1 GB.
- El entrenamiento de destilacion documentado se realizo en una sola NVIDIA GeForce RTX 3090 de 24 GB con 0 MB de VRAM del profesor mediante cacheo offline de representaciones; cualquier GPU consumer con 24 GB o menos es suficiente para reproducirlo.
- Cabe en cualquier GPU consumer: RTX 3060, RTX 4060, RTX 4090 y tarjetas de 4 a 8 GB en materiales tecnicos de inferencia FP16 o precision reducida.
- Opciones de despliegue: la libreria declarada es `neuralops`, por lo que la carga nativa depende de ese paquete; al ser un modelo tipo Qwen2 con safetensors es plausible su conversion a formatos de ecosistema (GGUF, vLLM, TGI), pero no esta documentada en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Perplejidad WikiText-2 (val) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Hooshaai/qwen-2.5-0.5b-fusion-attn-wikitext2` | 535.963.552 | No disponible (evaluado a 512) | 6.215,12 (tras destilacion) | MIT | Hugging Face, libreria `neuralops` |
| `Qwen/Qwen2.5-0.5B` (profesor) | 494 M | No disponible en esta ficha | 15,38 (medido por el autor) | Qwen Research / Apache 2.0 segun variante | Hugging Face, amplio soporte de ecosistema |
| Otras variantes del Attention Surgery Zoo (`Hooshaai`) | 535.963.552 aprox. | No disponible | No disponible | MIT | Listadas en el leaderboard del zoo |
| Otros modelos de ~0,5 B para generacion de texto | No disponible | No disponible | No disponible | No disponible | No disponible |

El dato de licencia del profesor se indica de forma orientativa; la informacion proporcionada solo acredita la licencia MIT del checkpoint derivado y su enlace a la licencia de NeuralOps.

## Limitaciones y advertencias

- La perplejidad tras destilacion (6.215,12) sigue siendo ordenes de magnitud superior a la del profesor (15,38), por lo que la calidad de generacion es muy baja y el modelo no es util para tareas de produccion.
- El salto de perplejidad de cero-shot (176.122,80) indica una perdida severa de la funcion de atencion tras la cirugia, con recuperacion solo parcial mediante destilacion.
- La evaluacion se limita a WikiText-2 a longitud de secuencia 512; no hay pruebas en otras tareas, dominios ni longitudes de contexto.
- Solo se declara ingles como idioma soportado; no hay evidencia de capacidades multilingues.
- Todas las metricas son declaradas por el autor y el model-index las marca como no verificadas (`verified: false`).
- No se documenta soporte de tool calling, agentes, razonamiento multi-paso ni capacidades de codigo o matematicas.
- La carga requiere la libreria `neuralops` y un adaptador especifico para RoPE y GQA; no hay garantia de compatibilidad directa con runtimes estandar de Qwen2 sin conversion.
- Licencia MIT: permite uso comercial y modificaciones, pero se recomienda revisar tambien las condiciones del modelo base Qwen2.5-0.5B antes de redistribuir derivados.
- La etapa 2 del protocolo de destilacion y el detalle completo de la composicion de datos aparecen truncados en la model card, lo que dificulta la reproduccion exacta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Hooshaai/qwen-2.5-0.5b-fusion-attn-wikitext2
- Dataset de metricas brutas: https://huggingface.co/datasets/Hooshaai/neuralops-results
- Leaderboard del Attention Zoo: https://huggingface.co/spaces/Hooshaai/Attention-Zoo-Leaderboard
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Implementacion de `fusion_attn`: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/layers/hybrid/fusion_attn.py
- Licencia: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Dataset WikiText-2: https://huggingface.co/datasets/Salesforce/wikitext
