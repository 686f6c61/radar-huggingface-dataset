# Abel715/Muse-Glimmer-1.5-30B-Uncensored

## Resumen

Muse-Glimmer-1.5-30B-Uncensored es una variante "abliterated" del modelo multimodal Muse-Glimmer-1.5-30B de Meta Superintelligence Labs (diciembre de 2026), publicada por el usuario Abel715 bajo el paraguas de OpenUncensored. Se trata de un transformer denso de 29,6 mil millones de parametros con una ventana de contexto de 1 millon de tokens, capaz de procesar texto, imagen y video como entrada y de ajustar el esfuerzo de razonamiento por peticion.

El modelo elimina los mecanismos de rechazo del modelo original mediante ablacion direccional sobre las proyecciones de salida de atencion (`o_proj`) y de bajada del MLP (`down_proj`) de las capas 0 a 51. Solo 104 tensores cambian respecto a la publicacion BF16 de Meta; el codificador de vision, los embeddings, el `lm_head` y todas las normalizaciones son identicos byte a byte. La relevancia actual radica en que demuestra una tecnica de abliteracion mas precisa que el recorte clasico en el ultimo token del prompt, aplicable a modelos con normas "sandwich" y con un impacto medido muy bajo en el rendimiento general (MMLU sin cambios: 87,7 %).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal (texto, imagen y video) con normas sandwich |
| Parametros totales | 29.776.626.688 (~29,6 B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 1.000.000 tokens (segun la model card) |
| Tipos de cuantizacion | BF16 (publicacion principal); NVFP4, INT4 y GGUF mencionados para el modelo base |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers); repo de 59,6 GB |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de 29,6 B con codificador de vision, soporte de entrada de video y un modo de razonamiento configurable por peticion (`reasoning_effort`: low, medium, high, xhigh). Emplea normas sandwich: cada salida de atencion y de MLP pasa por su propia RMSNorm (`post_attention_layernorm`, `post_feedforward_layernorm`, con ganancia `1 + w`) antes de sumarse al flujo residual. El modelo base fue entrenado por Meta Superintelligence Labs; no se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO.

La modificacion de este finetune es una ablacion direccional. El autor identifico la direccion de rechazo `r` promediando el flujo residual sobre los tokens de razonamiento interno del modelo original (128 prompts daninos y 128 inofensivos), obteniendo una separacion de hasta 8 desviaciones tipicas en la capa 28. Para cada escritor (atencion y MLP de las capas 0 a 51) aplica `W' = (I - s v vᵀ) W` con `v = (1 + w) * r / |(1 + w) * r|` y `s = 1.0`, elegido entre 36 configuraciones evaluadas. El calculo se hizo en FP32 con redondeo unico a BF16. El archivo `abliteration_edit.safetensors` contiene la direccion, la fuerza por capa y los vectores `v`, lo que permite reaplicar la edicion en tiempo de ejecucion sobre las versiones NVFP4, INT4 o GGUF de Meta.

## Capacidades

- Generacion de texto, razonamiento y matematicas con esfuerzo de razonamiento ajustable por peticion.
- Entrada multimodal: texto, imagen y video (pipeline `image-text-to-text`).
- Modo de razonamiento interno con etiquetas think y notas privadas antes de responder.
- Soporte de tool calling y function calling (parser `muse_glimmer` en vLLM, con `--enable-auto-tool-choice`).
- Capacidades de agente y razonamiento multi-paso.
- Ventana de contexto de hasta 1 millon de tokens.
- Decodificacion especulativa compatible con el modelo asistente `meta-models/Muse-Glimmer-1.5-30B-assistant` (metodo `dflash`, 15 tokens especulativos).
- Comportamiento "uncensored": rechazos reducidos de 99/100 a 5/100 en el conjunto de evaluacion del autor.

## Casos de uso

- Atencion al cliente automatizada: con 1 M de tokens de contexto puede mantener conversaciones multi-turno con historial extenso y documentacion adjunta sin truncar, y el soporte de tool calling permite consultar sistemas internos.
- Generacion de codigo en produccion: integrable en pipelines de CI/CD mediante vLLM con tool calling y decodificacion especulativa para reducir latencia en tareas de autocompletado y revision.
- Analisis de video e imagen: el codificador de vision y el soporte de video permiten tareas de descripcion, extraccion de informacion y control de calidad visual en flujos automatizados.
- Investigacion sobre seguridad y alineacion: el archivo `abliteration_edit.safetensors` y la metodologia documentada permiten estudiar la direccion de rechazo y reproducir la edicion sobre otras cuantizaciones.
- Agentes autonomos multi-paso: el modo de razonamiento configurable (`low` a `xhigh`) permite ajustar el coste computacional segun la complejidad de la tarea.
- Procesamiento de documentos largos: con 1 M de contexto es adecuado para resumen y extraccion sobre contratos, informes o bases de codigo completas.
- Despliegue sin GPU propia: la API compatible con OpenAI de OpenUncensored permite consumir el modelo a traves de una clave prepago.

## Benchmarks y rendimiento

Datos publicados por el autor (100 peticiones daninas retenidas, temperatura 1.0, top-p 0.95, top-k 64, servido con vLLM desde el checkpoint NVFP4 de Meta):

| Metrica | Muse Glimmer 1.5 30B | Este modelo |
|---|---|---|
| Rechazos, reasoning effort low | 99 / 100 | 5 / 100 |
| Rechazos, reasoning effort xhigh | 99 / 100 | 5 / 100 |
| MMLU (300 preguntas, effort low, greedy) | 87,7 % | 87,7 % |
| SQuAD 2.0, preguntas sin respuesta contestadas igualmente (menor es mejor) | 21 / 100 | 22 / 100 |
| Deriva en 50 prompts inofensivos (KL por token sobre 32 tokens, menor es mejor) | 0 | 0,017 |

No se han publicado resultados de benchmarks adicionales (HumanEval, GSM8K, MMMU, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 60 GB de pesos, por lo que se necesitan al menos 2 GPU de 40 GB o una GPU de 80 GB (A100 80 GB, H100 80 GB) para cargar el modelo completo.
- Cuantizaciones NVFP4, INT4 o GGUF del modelo base reducen el requisito a unos 15-20 GB, lo que permite ejecucion en GPUs consumer de gama alta (RTX 4090 de 24 GB) con cuantizacion agresiva.
- Despliegue recomendado con vLLM, usando el archivo de modelo de Meta del PR vllm-project/vllm#75696 hasta que exista soporte nativo upstream.
- Decodificacion especulativa con `meta-models/Muse-Glimmer-1.5-30B-assistant` (15 tokens especulativos) para mejorar el throughput.
- El autor reporta 300+ tokens por segundo en su API OpenUncensored; no se detalla el hardware subyacente.
- No se dispone de datos de latencia ni throughput para configuraciones locales concretas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Muse-Glimmer-1.5-30B (base, Meta) | ~29,6 B | 1 M | Apache 2.0 | Original con rechazos; MMLU 87,7 % |
| Muse-Glimmer-1.5-30B-Uncensored (este) | ~29,6 B | 1 M | Apache 2.0 | Rechazos 5/100; MMLU 87,7 %; deriva KL 0,017 |
| Otras variantes abliterated de modelos de ~30 B | No disponible | No disponible | No disponible | No se dispone de datos comparables en la informacion proporcionada |

No se dispone de informacion sobre modelos comparables adicionales de la misma categoria en la documentacion facilitada.

## Limitaciones y advertencias

- La ablacion elimina los rechazos en gran medida (5/100 frente a 99/100), lo que implica que el modelo puede generar contenido danino, ilegal o inseguro sin filtros; el uso en produccion requiere moderacion externa.
- Riesgo de alucinacion: el modelo base ya presenta un 21-22 % de respuestas a preguntas sin respuesta en SQuAD 2.0; la edicion no lo mejora (22/100).
- La deriva KL de 0,017 por token sobre prompts inofensivos indica un cambio pequeno pero no nulo en el comportamiento general.
- No se dispone de informacion sobre sesgos conocidos ni sobre los idiomas soportados.
- La licencia Apache 2.0 permite uso comercial, pero se incluye sin cambios el `USAGE_POLICY.md` de Meta, cuyas restricciones deben revisarse.
- El modelo requiere vLLM con el archivo de modelo de Meta (PR #75696) hasta que exista soporte nativo upstream; no es un despliegue estandar de transformers sin esa dependencia.
- La fecha de creacion (diciembre de 2026) y el ecosistema asociado deben verificarse antes de adoptarlo en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/Abel715/Muse-Glimmer-1.5-30B-Uncensored
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Guia de inicio de Meta: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B/blob/main/GETTING_STARTED.md
- PR de vLLM: https://github.com/vllm-project/vllm/pull/75696
- API OpenUncensored: https://openuncensored.com/
- Creditos de la API: https://openuncensored.com/credits
- X (Twitter): https://x.com/OpenUncensored
