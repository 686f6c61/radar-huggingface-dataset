# glossia/Rambley-V4-150M-Preview

## Resumen

Rambley-V4-150M-Preview es un modelo de lenguaje de 145 millones de parametros publicado por el usuario glossia en Hugging Face. Se trata de una vista previa ("preview") de la cuarta iteracion de la familia Rambley, entrenada con una arquitectura nueva y minimalista y con una mezcla de datos ampliada respecto a versiones anteriores. En la fecha de publicacion el entrenamiento llevaba menos de la mitad del recorrido previsto: 51.000 de 129.361 pasos, aproximadamente 26.000 millones de tokens de un total de 66.000 millones.

El modelo destaca mas por su diseno arquitectonico que por su rendimiento: combina atencion de ventana deslizante (SWA) de 128 tokens con capas de atencion global, normalizacion QK, MLP con activacion ReLU al cuadrado, atencion con compuerta sigmoidea por cabeza, 4 flujos de hiperconexiones de identidad y un esquema de optimizadores mixto (FOAM para matrices y AdamW para embeddings y vectores). Su contexto nativo es de 2.048 tokens y los pesos se distribuyen en formato safetensors con codigo personalizado (`custom_code`), lo que exige cargar el modelo con `trust_remote_code=True`.

Es relevante ahora como experimento de investigacion abierta sobre arquitecturas eficientes a escala pequena, no como modelo listo para produccion: los resultados publicados en tareas de sentido comun (ARC, HellaSwag, PIQA) se sitúan en el rango propio de un modelo de 145M parcialmente entrenado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con atencion hibrida SWA:GQA (patron SWA:SWA:GQA, ultima capa forzada a GQA), 4 flujos de hiperconexiones de identidad |
| Parametros totales | 145.043.532 (segun metadatos del Hub) |
| Parametros activos | no disponible (no es MoE segun la informacion proporcionada) |
| Longitud de contexto | 2.048 tokens nativos |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | CC-BY-SA-4.0 |
| Formato de pesos | safetensors (con `custom_code`) |

Otros datos tecnicos relevantes: tipo de modelo `rambley_v2`, ventana deslizante de 128 tokens, entrenamiento en BF16 (aritmetica y pesos), repo de 0,6 GB.

## Arquitectura y entrenamiento

La arquitectura es un transformer con varias innovaciones poco habituales en modelos de este tamano. Las capas alternan un patron de atencion SWA:SWA:GQA, de modo que dos de cada tres capas usan atencion de ventana deslizante de 128 tokens (segun Qiao et al., 2026) y una usa atencion global con Grouped Query Attention; la ultima capa se fuerza a GQA. Las capas SWA aplican RoPE, mientras que las globales usan NoPE (sin codificacion posicional rotatoria). El modelo incorpora normalizacion QK, MLPs con activacion ReLU al cuadrado, atencion con compuerta sigmoidea por cabeza y 4 flujos de hiperconexiones de identidad (denominadas "4-stream Identity Hyperconnections").

El entrenamiento se realizo con aritmetica y pesos en BF16 usando dos optimizadores: FOAM con tasa 0,001 y decaimiento de peso 0,1 para la mayoria de matrices de pesos, y AdamW con LR 0,001 y decaimiento 0,1 para embeddings y vectores, con betas (0,95, 0,95) en ambos. El scheduler es de decaimiento lineal con un 10% de los pasos como calentamiento. En cuanto a los datos, solo se emplearon los clusters 2, 3, 6, 12 y 15 de ClimbMix, lo que excluye expresamente la mayor parte de los clusters de STEM. Segun la model card, la ejecucion se realizo en hardware Ascend y el modelo lleva un 39,4% del entrenamiento planificado.

## Capacidades

- Generacion de texto en continuacion autoregresiva (tareas de continuacion y respuesta corta).
- Razonamiento basico de sentido comun y comprension lectora elemental, con resultados medidos en ARC, HellaSwag y PIQA.
- Aritmetica elemental en tareas de continuacion (sumas, restas, multiplicaciones, divisiones, comparaciones, geometria basica), con precisiones individuales publicadas.
- Contexto limitado a 2.048 tokens nativos; no se documentan mecanismos de extension de contexto.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento con etiquetas think.
- Multilingue: no disponible; no se especifican idiomas de entrenamiento.
- Capacidad especial: el modelo requiere codigo personalizado (`rambley_v2`, `custom_code`) para cargarse, por lo que las herramientas genericas pueden no ejecutarlo sin ajustes.

## Casos de uso

- Investigacion de arquitecturas eficientes: el modelo sirve como referencia reproducible para evaluar SWA, NoPE en capas globales, normalizacion QK y hiperconexiones de identidad a escala de 145M, comparando sus curvas de perdida y benchmarks con transformers convencionales del mismo presupuesto.
- Prototipado de pipelines de generacion con modelos pequenos: permite levantar un servicio local de continuacion de texto con `transformers` (codigo personalizado) para experimentar con embeddings, tokenizacion y prompt engineering antes de escalar a un modelo mayor.
- Tests de cuantizacion y portabilidad: al ser un modelo de 145M en safetensors, es facil convertirlo a otros formatos y medir degradacion; util como campo de pruebas para tecnicas de compresion (siempre que se adapte el codigo personalizado).
- Evaluacion de aritmetica elemental: las tareas de continuacion de matematicas de primaria (sumas, restas, geometria, dinero) permiten analizar las brechas entre modelos pequenos y modelos de referencia en habilidades numericas basicas.
- Docencia y divulgacion: por su tamano y su mezcla de tecnicas modernas (GQA, SWA, RoPE/NoPE), es un caso practico adecuado para explicar componentes de un transformer moderno en asignaturas de machine learning.
- Estudio de sesgos y filtrado de datos: la decision de excluir los clusters STEM de ClimbMix ofrece una oportunidad concreta para medir el impacto de la composicion del corpus en el rendimiento en matematicas y ciencias.

## Benchmarks y rendimiento

Resultados publicados en la model card (0-shot, filtro `none`):

| Tarea | Version | Metrica | Valor | Error estandar |
|---|---|---|---|---|
| arc_challenge | 1 | acc | 0,2184 | ± 0,0121 |
| arc_challenge | 1 | acc_norm | 0,2611 | ± 0,0128 |
| arc_easy | 1 | acc | 0,5063 | ± 0,0103 |
| arc_easy | 1 | acc_norm | 0,4613 | ± 0,0102 |
| hellaswag | 1 | acc | 0,3180 | ± 0,0046 |
| hellaswag | 1 | acc_norm | 0,3625 | ± 0,0048 |
| piqa | 1 | acc | 0,6556 | ± 0,0111 |
| piqa | 1 | acc_norm | 0,6513 | ± 0,0111 |

Resumen de aritmetica elemental (continuacion, 18 subtareas):

| Metrica | Valor |
|---|---|
| Precision bruta de continuacion | 35,90% |
| Precision normalizada por longitud | 35,80% |
| Metrica primaria (acc_norm) | 35,80% |

Destacan dos subtareas: `time::grades_2_3::easy` alcanza el 100,00% de precision con 55 ejemplos, y `geometry_area::grades_4_5::medium` llega al 59,62%. En el extremo bajo, `data::grades_2_3::easy` obtiene un 16,28% bruto (18,60% normalizado) con 43 ejemplos y `addition::grades_1_2::easy` un 21,88% con 128 ejemplos.

No se publican MMLU, HumanEval, GSM8K ni comparaciones directas con otros modelos en la informacion disponible. La model card indica que las citas de la arquitectura se actualizaran mas adelante.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: en torno a 0,3 GB para los pesos (145M parametros x 2 bytes), mas la memoria del grafo de atencion y del estado KV; valores concretos no disponibles.
- VRAM estimada en cuantizaciones de 8 o 4 bits: no disponible (no se documentan cuantizaciones soportadas).
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM deberia poder ejecutarlo en BF16 o FP16; no hay datos publicados que validen modelos concretos.
- Cabe con holgura en GPU de consumo (RTX 3060, 4070, 4090, etc.) por debajo de 1 GB de pesos; las opciones de despliegue dependen del soporte del codigo personalizado `rambley_v2`.
- Opciones de despliegue: `transformers` con `trust_remote_code=True` es la via documentada. No hay informacion sobre soporte en vLLM, llama.cpp, Ollama o TGI, y la combinacion de SWA, NoPE y codigo personalizado probablemente requiera portabilidad manual.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Criterio | Rambley-V4-150M-Preview | Modelos comparables |
|---|---|---|
| Parametros | 145.043.532 | no disponible en la informacion proporcionada |
| Contexto | 2.048 tokens | no disponible |
| Licencia | CC-BY-SA-4.0 | no disponible |
| Disponibilidad | Hugging Face, codigo personalizado | no disponible |
| Rendimiento | ARC-Challenge 26,11 acc_norm; HellaSwag 36,25 acc_norm; PIQA 65,13 acc_norm | no disponible |

No se han facilitado resultados de modelos comparables en la informacion disponible, por lo que no es posible construir una comparativa numerica fiable.

## Limitaciones y advertencias

- Es una vista previa con menos de la mitad del entrenamiento completado (51.000/129.361 pasos), por lo que sus resultados no reflejan el rendimiento esperado de la version final.
- El corpus de preentrenamiento excluye la mayor parte de los clusters STEM de ClimbMix, lo que limita su utilidad en matematicas avanzadas, ciencias y codigo; no se han publicado evaluaciones en estas areas.
- Contexto nativo limitado a 2.048 tokens, insuficiente para documentos largos o conversaciones extensas; no se documenta extension de contexto.
- Riesgo de alucinacion elevado en tareas de conocimiento: los resultados 0-shot en ARC y HellaSwag son propios de un modelo pequeno parcialmente entrenado, y no consta alineacion (RLHF/DPO) en la informacion disponible.
- Idiomas soportados no disponibles; no hay evidencia de capacidades multilingues.
- La licencia CC-BY-SA-4.0 permite uso comercial, pero es copyleft: las obras derivadas deben distribuirse bajo la misma licencia y con atribucion. Conviene revisar las implicaciones antes de integrarlo en productos propietarios.
- Requiere `trust_remote_code=True`, lo que implica ejecutar codigo del autor al cargar los pesos: riesgo de seguridad y compatibilidad con versiones futuras de `transformers`.
- Repo muy reciente (creado el 2026-12-29) con 0 descargas y 2 likes: no hay historial de uso en produccion ni comunidad que haya validado la estabilidad del codigo.
- No se documentan cuantizaciones ni formatos GGUF, por lo que el despliegue en CPU o en herramientas estandar puede no funcionar sin trabajo adicional.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/glossia/Rambley-V4-150M-Preview
- Paper citado para la ventana deslizante (Qiao et al., 2026): https://arxiv.org/abs/2606.15378
- Articulo en Zhihu sobre hiperconexiones de identidad (涮月亮的谪仙人, 2026): https://zhuanlan.zhihu.com/p/2010852389670908320
- Repositorio de codigo de preentrenamiento: https://cgit.allura.moe/fizz/lobotomy
- Servidor de Discord del autor: https://discord.gg/6acXmq3yx2
