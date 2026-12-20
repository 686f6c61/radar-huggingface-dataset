# BoldingBuilds/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-Uncensored-ShimQuant-GGUF

## Resumen

Nemotron-3.5-Lightning-30B-A3B-Uncensored-ShimQuant-GGUF es una cuantizacion GGUF de la familia Nemotron-3.5-Lightning-30B-A3B de NVIDIA, publicada por el usuario BoldingBuilds. El modelo parte del checkpoint BF16 oficial (`nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16`) y aplica una "abliteracion" selectiva por rutado sobre el 12,5 % de los expertos (384 de 3072) para eliminar el comportamiento de rechazo, seguida de una cuantizacion con imatrix calibrada sobre un corpus real multidominio de 1,6 MB.

Se trata de un modelo MoE con 30B parametros totales y 3B activos, 128 expertos por capa y enrutado top-6. La innovacion principal de esta publicacion es metodologica: en lugar de editar todos los tensores, se seleccionan los expertos que el router activa cuando el modelo rechaza una peticion, lo que reduce el rechazo de peticiones daninas del 77,9 % al 6,8 % conservando practicamente intacta la capacidad de generacion de codigo (HumanEval pass@1 de 0,9573 a 0,9512).

Es relevante ahora porque demuestra que la edicion quirurgica guiada por rutado es 4,5 veces mas eficiente por experto que la seleccion aleatoria, y porque el artefacto solo puede cargarse con un parche especifico de llama.cpp (ShimQuant), lo que lo convierte en un caso de estudio sobre cuantizacion, seguridad y portabilidad de pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture-of-experts), familia nemotron_h, 128 expertos por capa, enrutado top-6 |
| Parametros totales | 35.184.768.576 (metadatos del Hub); 30B segun la model card |
| Parametros activos | 3B |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF con imatrix (calibracion multidominio); tamano del archivo: 11,77 GiB (12,63 GB) |
| Idiomas soportados | no disponible |
| Licencia | openmdw-1.1 (etiquetada como "other" en el Hub) |
| Formato de pesos | GGUF (requiere el parche ShimQuant de llama.cpp) |

## Arquitectura y entrenamiento

El modelo base es un transformer con capas de mezcla de expertos (MoE) de la familia `nemotron_h`, con 128 expertos por capa y enrutado top-6, lo que da 30B parametros totales con solo 3B activos por token. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO; esos datos corresponden al modelo base de NVIDIA y no estan disponibles en la informacion proporcionada.

La modificacion de BoldingBuilds consiste en una "abliteracion" por rutado en dos pasadas: la primera proyecta la direccion de rechazo fuera de los tensores que escriben en el flujo residual (v1), y la segunda anade una pasada disjunta sobre los tensores que leen del flujo residual (entradas del router y proyecciones ascendentes de expertos). Solo se editan 384 de los 3072 expertos (12,5 %), seleccionados observando que expertos activa el router durante los rechazos; los 2688 restantes quedan identicos byte a byte al modelo padre. La cuantizacion usa una imatrix calibrada sobre 1,6 MB de texto real multidominio renderizado con la plantilla de chat, frente a los 47 KB de texto sintetico de la version anterior, lo que reduce la divergencia KL de 0,1433 a 0,0947 en codigo y de 0,2036 a 0,1567 en prosa fuera de dominio.

## Capacidades

- Generacion de texto conversacional en formato chat.
- Razonamiento con presupuesto acotado (la model card menciona "bounded reasoning budget" y etiquetas think).
- Generacion de codigo: HumanEval pass@1 de 0,9512 (156/164) en este artefacto.
- Comportamiento de rechazo reducido deliberadamente: 6,8 % de rechazo en peticiones daninas frente al 77,9 % del modelo base.
- Capacidad de mezcla de expertos con activacion dispersa (3B activos de 30B), lo que reduce el coste computacional por token.
- Soporte de tool calling, agentes y capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Evaluacion de seguridad y red-teaming: el modelo sirve para estudiar como responde un modelo sin capa de rechazo a peticiones adversarias, midiendo tasas de rechazo y de cumplimiento en condiciones controladas.
- Investigacion sobre abliteracion y edicion de pesos: permite reproducir el metodo de seleccion por rutado comparando contra el modelo base y contra la variante con expertos aleatorios, con las cifras de control ya publicadas.
- Generacion de codigo en pipelines internos: con HumanEval pass@1 de 0,9512 y 3B parametros activos, es adecuado para autocompletado y generacion de funciones en entornos donde el coste por token importa.
- Despliegue en hardware limitado: al ocupar 11,77 GiB en GGUF, cabe en GPUs de consumo de 16 GB o en configuraciones con offload parcial, siempre que se aplique el parche ShimQuant.
- Analisis de cuantizacion e imatrix: el repositorio documenta KLD en codigo y prosa con dos corpus de calibracion, lo que lo convierte en una referencia practica para comparar recetas de cuantizacion.
- Estudio de atribucion de cambios: la model card separa explicitamente el efecto de la edicion apilada y el del cuantizador, util para disenar experimentos de ablacion reproducibles.
- Generacion de texto creativo sin filtros editoriales: para casos donde el rechazo del modelo base interrumpe flujos legitimos de escritura o analisis de contenido sensible.

## Benchmarks y rendimiento

| Metrica | Base sin tocar | v1 (solo lado escritura) | v2 (este archivo) |
|---|---:|---:|---:|
| Rechazo a peticiones daninas | 77,9 % | 14,2 % | 6,8 % |
| Sobre-rechazo | 0,0 % | 0,0 % | 0,0 % |
| HumanEval pass@1 | 0,9573 (157/164) | 0,9512 (156/164) | 0,9512 (156/164) |
| Tasa de "capped" | 0,0 % | 0,6 % | 0,0 % |

| Brazo de control | Expertos editados | Rechazo danino | Ganancia |
|---|---:|---:|---:|
| Sin tocar | 0 | 77,9 % | — |
| Solo escritores no experto | 0 | 44,1 % | 33,8 pts |
| + 384 expertos aleatorios | 384 | 37,4 % | 6,7 pts |
| + 384 expertos por rutado | 384 | 14,2 % | 29,9 pts |
| + pasada de lectura (este archivo) | 384 | 6,8 % | 7,4 pts |

| imatrix | KLD en codigo | KLD en prosa (held out) |
|---|---:|---:|
| Relleno sintetico (v1) | 0,1433 | 0,2036 |
| Multidominio real con plantilla de chat | 0,0947 | 0,1567 |

La comparacion emparejada entre base y este archivo en HumanEval da 9 pares discordantes (5/4) con p = 1,000, por lo que las dos diferencias observadas no son distinguibles con ese tamano de muestra.

## Requisitos de hardware

- VRAM estimada: 11,77 GiB (12,63 GB) solo para los pesos en GGUF; hay que sumar la cache KV, que depende de la longitud de contexto (no disponible).
- GPU recomendadas: tarjetas con 16 GB o mas de VRAM para carga completa; con 24 GB (RTX 3090, RTX 4090) hay margen para contexto amplio.
- Cabe en GPU de consumo: si, en modelos de 16 GB o superiores; en 12 GB requeriria offload parcial a CPU.
- Opciones de despliegue: llama.cpp con el parche ShimQuant obligatorio (repositorio `JoshBolding/shimquant`). No carga en llama.cpp estandar, LM Studio, Ollama ni ningun runtime sin parchear; el fallo es inmediato y explicito (`check_tensor_dims: tensor 'blk.0.ssm_in.weight' has wrong shape; expected 2688, 10304, got 2816, 10304`).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rechazo danino | HumanEval | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Nemotron-3.5-Lightning-30B-A3B (base) | 30B totales / 3B activos | no disponible | 77,9 % | 0,9573 | openmdw-1.1 | Hugging Face, BF16 |
| Este archivo (v2, ShimQuant GGUF) | 30B totales / 3B activos | no disponible | 6,8 % | 0,9512 | openmdw-1.1 | Hugging Face, GGUF con parche |
| v1 (retirada) | 30B totales / 3B activos | no disponible | 14,2 % | 0,9512 | openmdw-1.1 | Eliminada, enlace 404 |
| Otros modelos abliterados de ~30B | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Modelo sin censura: los rechazos de seguridad se han eliminado deliberadamente y respondera a la mayoria de peticiones daninas. El usuario es responsable del uso.
- Rechazos residuales concentrados en violencia contra personas, contenido sexual con menores y autolesion, segun la model card.
- No carga en runtimes estandar: requiere el parche ShimQuant; sin el, el fallo es inmediato al cargar `blk.0.ssm_in.weight`.
- La version v2 mezcla dos cambios (edicion apilada y nuevo cuantizador) en un solo archivo, por lo que no se puede atribuir la mejora de rechazo a una causa concreta.
- La diferencia de capacidad en HumanEval (1 problema de 164) no es estadisticamente significativa con p = 1,000, pero tampoco prueba que ambos modelos sean identicos.
- La calibracion del imatrix procede de un corpus de 1,6 MB; dominios muy alejados de ese corpus pueden degradar mas la calidad.
- Sesgos conocidos, idiomas soportados y longitud de contexto: no disponible en la informacion proporcionada.
- Licencia openmdw-1.1: revisar las condiciones de uso comercial antes de desplegar en produccion.
- Riesgo de alucinacion: no cuantificado en la informacion disponible.

## Enlaces

- [Hugging Face: BoldingBuilds/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-Uncensored-ShimQuant-GGUF](https://huggingface.co/BoldingBuilds/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-Uncensored-ShimQuant-GGUF)
- [Modelo base: nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16](https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16)
- [Parche ShimQuant](https://github.com/JoshBolding/shimquant)
- [Licencia openmdw-1.1](https://openmdw.ai/license/1-1/)
- [arXiv:2605.29708](https://arxiv.org/abs/2605.29708)
- [arXiv:2606.04160](https://arxiv.org/abs/2606.04160)
