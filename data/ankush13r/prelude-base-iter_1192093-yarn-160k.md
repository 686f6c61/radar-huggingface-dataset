# ankush13r/prelude-base-iter_1192093-yarn-160k

## Resumen

prelude-base-iter_1192093-yarn-160k es una reparametrización de la ventana de contexto del modelo base openeurollm/prelude-base, un transformer denso de 9.094 millones de parámetros con arquitectura de estilo Qwen3. Lo publica el usuario ankush13r y no implica ningún reentrenamiento: los pesos son idénticos al checkpoint final de preentrenamiento del modelo base (revisión anneal2t_multilingual1_dominant1_iter_1192093, 1.192.093 iteraciones, aproximadamente 10 billones de tokens). La única modificación es el archivo config.json, que aplica un escalado RoPE de tipo YaRN para extender la ventana efectiva desde los 4096 tokens nativos hasta 163.840 tokens.

La relevancia de esta ficha está en que documenta un proceso de búsqueda sistemática de parámetros RoPE (alrededor de 1000 configuraciones evaluadas en tres fases) y ofrece métricas de perplejidad por bandas de posición, algo poco habitual en adaptaciones de contexto largo. El autor justifica la elección de YaRN frente a LongRoPE y frente a una ventana de 256k con datos concretos de coste en contexto corto y perplejidad en cada banda.

El modelo conserva el tokenizador y el vocabulario del base (262.145 entradas, ampliado a 262.272), así como su naturaleza multilingüe europea, y se distribuye bajo licencia Apache 2.0 en formato safetensors. Es una pieza pensada para fine-tuning e inferencia con contexto largo, no para uso directo sin ajuste, ya que se trata de un modelo base sin alineamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso estilo Qwen3 (36 capas, hidden 4096, FFN 12288, 32 cabezas de atencion / 8 grupos KV, head dim 128, RMSNorm con QK-norm, SwiGLU, embeddings no atados) |
| Parametros totales | 9.094.607.872 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 163.840 tokens (ventana efectiva con YaRN); 4096 posiciones nativas de entrenamiento |
| Tipos de cuantizacion | no disponible en la informacion proporcionada (pesos en safetensors sin cuantizar) |
| Idiomas soportados | en, es, ka, fr, de, pt, it, pl, el, nl, tr, ro, hu, uk, cs, sv, bg, fi, ca, hr, sk, da, lt, bs, sl, nb, sr, sq, lv, lvs, mk, is, mt, gl, eu, ekk, et, ga, als, nn, ltg |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repositorio de 18,2 GB) |

## Arquitectura y entrenamiento

El modelo es un transformer denso de 9B con 36 capas, dimensión oculta 4096, FFN de 12288 y atención con 32 cabezas y 8 grupos KV (GQA), dimensión de cabeza 128. Usa RMSNorm con QK-norm, activación SwiGLU y embeddings de entrada y salida no atados. El vocabulario es de 262.145 tokens, ampliado a 262.272. El preentrenamiento del base se realizó con 4096 posiciones nativas y RoPE base 100000, a lo largo de 1.192.093 iteraciones y aproximadamente 10 billones de tokens, con una fase de anneal y composición multilingüe dominante.

La modificación de esta publicación es exclusivamente de configuración: se aplica YaRN con factor 11,9, theta 813.000, beta_fast 1448,0, beta_slow 32,44, attention_factor 1,322513 y attn_factor 1,06, con original_max_position_embeddings fijado en 16384. El autor documenta una forma equivalente con original 4096 y betas 362 / 8,11, y explica que se publica con original 16384 y betas multiplicadas por 4 para que la comprobación de arranque de vLLM (factor × original_max_position_embeddings ≥ max_model_len) se cumpla. La búsqueda de parámetros se hizo sobre unas 1000 configuraciones de YaRN y LongRoPE en tres fases (barrido global, barrido local por ventana objetivo y conversión exacta de los mejores puntos YaRN a LongRoPE), puntuando cada configuración sobre los mismos documentos. No hubo entrenamiento adicional ni RLHF/DPO en esta revisión.

## Capacidades

- Generación de texto y modelado de lenguaje en contexto largo: ventana efectiva de hasta 163.840 tokens, con perplejidad estable en las bandas de 64k-128k (4,85) y 128k-160k (6,45).
- Capacidad multilingüe amplia: 41 códigos de idioma declarados, con foco en lenguas europeas (incluye catalán, gallego, euskera, islandés, maltés y variedades como als, ekk, lvs, ltg).
- Razonamiento y código: capacidades heredadas del preentrenamiento del base; no se han publicado evaluaciones específicas en esta revisión.
- Tool calling / function calling: no documentado en la información disponible.
- Soporte de agentes y razonamiento multi-paso: no documentado; al ser un modelo base sin alineamiento, no se garantiza un formato de conversación fiable sin ajuste.
- Modo thinking: no disponible.
- Visión o audio: no soportados (modelo exclusivamente de texto).
- Tokenizador del base sin cambios, con add_bos_token desactivado.

## Casos de uso

- Fine-tuning para clasificación y extracción de información sobre documentos largos: el modelo puede procesar contratos, expedientes o informes de hasta 160k tokens en una sola pasada, lo que evita trocear el documento y perder dependencias entre secciones.
- Resumen de actas y transcripciones extensas: con 163.840 tokens de ventana, una reunión de varias horas o un pleno municipal completo cabe en el contexto, y el ajuste posterior puede especializarse en resúmenes estructurados.
- Procesamiento de código en repositorios medianos: la ventana permite incluir varios archivos y su contexto de importación en una misma inferencia, útil para tareas de revisión, documentación automática o detección de inconsistencias entre módulos.
- Modelo base para investigación en eficiencia de contexto: al publicarse con métricas de perplejidad por bandas y una búsqueda reproducible de parámetros RoPE, sirve como referencia para estudiar el compromiso entre coste en contexto corto y alcance efectivo.
- Atención al cliente multilingüe previo ajuste: la cobertura de 41 idiomas europeos permite entrenar asistentes para mercados con lenguas de bajos recursos (euskera, maltés, letón, lituano) partiendo de un modelo con vocabulario ya adaptado.
- Generación aumentada por recuperación (RAG) con muchos fragmentos: la ventana de 160k permite insertar decenas de pasajes recuperados sin truncar, lo que reduce la pérdida de evidencia en dominios documentales densos.
- Análisis legal y regulatorio comparado: la combinación de contexto largo y cobertura multilingüe facilita tareas de contraste entre normativas en distintos idiomas dentro de una misma ventana.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) en la información disponible. El autor indica explícitamente que la configuración no se ha validado en un benchmark downstream ni en una prueba de recuperación. Lo que sí se publica es perplejidad por bandas de posición, medida sobre 5 documentos:

| Banda de posiciones | Perplejidad (config publicada) |
|---|---|
| 16384-32768 | 4,68 |
| 32768-65536 | 6,66 |
| 65536-131072 | 4,85 |
| 131072-163840 | 6,45 |
| 163840-262144 | 235 (roto) |

Comparación de configuraciones sobre los mismos 5 documentos (short = incremento de NLL en posiciones ≤ 4096 respecto al base sin escalado):

| Objetivo | Tipo | Short | 16-32k | 32-64k | 64-128k | 128-160k | 160-256k |
|---|---|---|---|---|---|---|---|
| — | base sin escalado | 0 | 1580 | 5099 | 11929 | 43651 | 23229 |
| 128k | YaRN | +0,30 | 4,81 | 6,59 | 4,86 | 12,0 | 576 |
| 128k | LongRoPE | +0,25 | 4,42 | 6,50 | 4,96 | 60,6 | 637 |
| 160k | YaRN (esta) | +0,31 | 4,68 | 6,66 | 4,85 | 6,45 | 235 |
| 256k | LongRoPE | +0,42 | 4,90 | 7,43 | 5,27 | 6,71 | 5,77 |

El autor señala que la configuración se clasificó sobre 5 documentos y que su predecesora en la búsqueda (factor 9,7, theta 1,2M, también 160k) se confirmó sobre 20 documentos con peor banda hasta 160k de 6,26 y coste corto de +0,34; la correlación entre ambos rankings fue de 0,99 con el mismo top 10.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión nativa (BF16/FP16): aproximadamente 18,2 GB solo para pesos, más caché KV. Con 36 capas, 8 grupos KV y head dim 128, la caché KV ocupa del orden de 150 KB por token en FP16, es decir, unos 24 GB adicionales para llenar los 163.840 tokens.
- GPU recomendadas para contexto completo: A100 80 GB, H100 80 GB o H200; en configuraciones con tensor parallelism se puede repartir entre varias A100 40 GB o L40S.
- GPU de consumo: los pesos en BF16 no caben en una RTX 4090 de 24 GB junto con caché KV apreciable. Con cuantización a 8 bits (aproximadamente 9-10 GB de pesos) cabría en una RTX 4090 o RTX 3090, pero solo con ventanas moderadas; a 4 bits (unos 5-6 GB) cabría incluso en GPUs de 12-16 GB, siempre con contexto reducido.
- Opciones de despliegue: vLLM es la vía documentada por el autor, con `vllm serve <model> --max-model-len 163840`. Para cuantización y equipos modestos, llama.cpp u Ollama requerirían conversión a GGUF, no incluida en el repositorio. TGI no está mencionado en la información disponible.
- Latencia y throughput: no disponibles. La atención sobre 160k tokens implica un coste cuadrático en la fase de prefill, por lo que se recomienda medir en el hardware objetivo antes de fijar el tamaño de lote.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| prelude-base-iter_1192093-yarn-160k | 9,09B denso | 163.840 | Apache 2.0 | Esta ficha; ventana extendida por configuración, sin reentrenamiento |
| openeurollm/prelude-base (sin escalado) | 9,09B denso | 4096 nativo | Apache 2.0 | Mismo modelo sin YaRN; perplejidad 11.929 en 64k-128k, inutilizable más allá de 4096 |
| prelude-base-iter_0989075-yarn-128k | 9,09B denso | 131.072 | Apache 2.0 | Publicación anterior del mismo autor sobre un anneal más corto; reemplazada por esta |
| Configuración LongRoPE a 256k (misma búsqueda) | 9,09B denso | 262.144 | Apache 2.0 | Única que funciona más allá de 160k, pero con coste corto de +0,42 y peor en todas las bandas hasta 160k; no soportada por Megatron/NeMo |

No se dispone de comparación con modelos de otros desarrolladores (por ejemplo, Qwen3 8B o Llama 3.1 8B) en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo alineado: se trata de un checkpoint base de preentrenamiento, sin instrucciones, sin RLHF ni DPO. No debe usarse directamente en producción conversacional sin fine-tuning.
- La ventana de 163.840 tokens es un límite duro: la banda 163840-262144 presenta perplejidad 235 y el autor advierte explícitamente de no superar 163840 en el despliegue.
- La validación se basa en perplejidad por posición, no en tareas downstream ni en recuperación de información; el propio autor lo indica. El rendimiento real en tareas de contexto largo puede diferir.
- La clasificación de configuraciones se hizo sobre 5 documentos; aunque la correlación con una validación de 20 documentos fue de 0,99, el margen estadístico es limitado.
- Riesgo de alucinación inherente a un modelo base sin ajuste; no hay evaluación publicada de fidelidad factual.
- Sesgos: no documentados en la información disponible; al entrenarse sobre corpus multilingüe europeo, es previsible un sesgo hacia esas lenguas y culturas.
- Idiomas: aunque se declaran 41 códigos, la calidad relativa por idioma no está medida; las lenguas de bajos recursos (maltés, letón, lituano, gaélico) probablemente tengan cobertura menor.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero al derivar de openeurollm/prelude-base conviene revisar las condiciones del modelo base y las obligaciones de atribución.
- El tokenizador conserva add_bos_token desactivado; algunas plantillas de chat o pipelines pueden requerir ajuste manual.
- La configuración incluye campos duplicados (rope_parameters y rope_scaling) y una forma equivalente con original 4096; modificarlos de forma inconsistente puede romper la ventana efectiva.
- No se ofrecen pesos cuantizados oficiales; cualquier GGUF o AWQ es una conversión de terceros sin validación publicada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ankush13r/prelude-base-iter_1192093-yarn-160k
- Modelo base: https://huggingface.co/openeurollm/prelude-base
- Publicación anterior del mismo autor: https://huggingface.co/ankush13r/prelude-base-iter_0989075-yarn-128k
- Repositorio vLLM (despliegue recomendado): https://github.com/vllm-project/vllm
- Paper de YaRN: https://arxiv.org/abs/2309.00071
- Paper de LongRoPE: https://arxiv.org/abs/2402.13753
