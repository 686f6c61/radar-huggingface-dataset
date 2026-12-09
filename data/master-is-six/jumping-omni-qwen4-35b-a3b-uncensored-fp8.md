# master-is-six/Jumping-Omni-Qwen4-35B-A3B-Uncensored-FP8

## Resumen

Jumping-Omni-Qwen4-35B-A3B-Uncensored-FP8 es una cuantizacion en FP8 de un modelo multimodal derivado de la familia Qwen4, publicado por el usuario master-is-six en Hugging Face. Se trata de un modelo de arquitectura MoE (mezcla de expertos) con capacidad image-text-to-text, es decir, acepta imagenes y texto como entrada y genera texto. El modelo base es una variante "uncensored" (abliterada) del Qwen4-35B-A3B, sobre el que se ha aplicado un proceso de post-entrenamiento en varias etapas y una cuantizacion FP8 por bloques de 128x128.

La relevancia de esta ficha es acotada: el repositorio presenta cero descargas y cero likes en el momento de la consulta, fue creado el 8 de diciembre de 2026 y no dispone de model card publica mas alla de los metadatos tecnicos de cuantizacion. El autor declara compatibilidad total de esquema con `Qwen/Qwen4-35B-A3B-FP8` para su despliegue en vLLM y SGLang, y aporta una verificacion de integridad de la cuantizacion (similitud coseno minima por experto de 0,999646).

El dato de parametros totales en safetensors es de 56.823.261.843 (aproximadamente 56,8 mil millones), aunque el nombre del modelo sugiere 35B totales con 3B activos. Esta discrepancia entre el nombre y el recuento real de tensores debe tenerse en cuenta al planificar el despliegue, ya que el tamano del repo es de 80,7 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (qwen4_moe), con componentes SSM/Linear-Attn, shared experts, routers, hyper-connections y PLE segun la model card |
| Parametros totales | 56.823.261.843 (recuento real en safetensors); el nombre del modelo indica 35B-A3B |
| Parametros activos | 3B (segun nomenclatura A3B del nombre; no confirmado en la model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 block-128x128 (`float8_e4m3fn`) para 31.488 tensores de expertos; vision, attention, SSM/Linear-Attn, shared experts, routers, hyper-connections, PLE y MTP en BF16 sin perdida |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (FP8 + BF16 mixto) |

## Arquitectura y entrenamiento

La model card describe una arquitectura MoE con 31.488 tensores de expertos cuantizados en FP8 por bloques de 128x128, mientras que el resto de componentes se mantienen en BF16: vision (333/333 tensores), attention, SSM/Linear-Attn, shared experts, routers, hyper-connections, PLE y MTP (fecha 2026-12-07). La presencia de SSM/Linear-Attn y hyper-connections sugiere una arquitectura hibrida con mecanismos de atencion lineal, aunque la model card no detalla la composicion exacta ni el numero de capas.

El modelo base es `master-is-six/Jumping-Omni-Qwen4-35B-A3B-Uncensored`, sobre el que se aplico, segun el titulo de la model card, una "abliteration de baja distorsion optimizada" mas un "post-entrenamiento completo en multiples etapas". No se especifican el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo RLHF o DPO. La cuantizacion FP8 declara una similitud coseno minima de dequantizacion por experto de 0,999646 y cero valores NaN/Inf en las 31.488 proyecciones cuantizadas.

## Capacidades

- Generacion de texto y razonamiento multimodal image-text-to-text (pipeline declarado en Hugging Face).
- Procesamiento de imagenes como entrada, con torre de vision mantenida en BF16 (333 tensores).
- Capacidad de mezcla de expertos con 3B parametros activos segun nomenclatura, lo que reduce el coste computacional por token.
- Soporte de decodificacion especulativa mediante MTP (multi-token prediction), conservado en BF16.
- Compatibilidad de despliegue con vLLM (>= 0.8 con soporte Qwen4) y SGLang.
- Modo "uncensored" por abliteration: el autor declara eliminacion de rechazos, sin detallar el metodo exacto.
- Soporte de tool calling, agentes o capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Despliegue de inferencia multimodal en produccion con vLLM: el modelo es compatible a nivel de esquema con `Qwen/Qwen4-35B-A3B-FP8`, por lo que puede servirse con `vllm serve` usando tensor-parallel-size 1 y trust-remote-code, aprovechando la cuantizacion FP8 para reducir huella de memoria frente al BF16.
- Procesamiento de documentos con imagenes: al ser image-text-to-text, puede emplearse para extraer y razonar sobre contenido de capturas, formularios o diagramas en pipelines documentales, siempre que se valide la calidad de la torre de vision.
- Experimentacion con modelos abliterados: util para investigadores que estudian el efecto de la abliteration sobre el comportamiento del modelo y su alineacion, comparando con el modelo base no abliterado.
- Servicio de inferencia de bajo coste por token: con 3B parametros activos declarados, el coste de computo por token es menor que el de un modelo denso de 35B, adecuado para cargas con alto throughput y presupuesto de GPU limitado.
- Despliegue en SGLang para cargas con decodificacion especulativa: el MTP conservado en BF16 permite aprovechar tecnicas de decodificacion especulativa en SGLang para reducir latencia.
- Evaluacion comparativa de cuantizaciones FP8: el repositorio aporta metricas de integridad (cosine similarity 0,999646) que permiten estudiar la degradacion introducida por la cuantizacion block-128x128 en modelos MoE multimodales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el repo ocupa 80,7 GB en disco; en FP8 con componentes BF16, se requiere aproximadamente esa cifra mas overhead de KV cache y activaciones. Para contexto largo, prever margen adicional.
- GPU recomendadas: H100 80GB (una unidad puede ser ajustada para pesos, con margen limitado para KV cache), H200 141GB o A100 80GB; para mayor holgura, multiples GPUs con tensor parallelism.
- GPU de consumo: no cabe en RTX 4090 (24GB) ni en RTX 3090 (24GB) por el tamano de pesos; seria necesario offloading a CPU/Disco, con latencia muy degradada.
- Opciones de despliegue: vLLM (>= 0.8 con soporte Qwen4) y SGLang, ambos con `--trust-remote-code`. No se menciona soporte de llama.cpp, Ollama ni TGI en la model card.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Jumping-Omni-Qwen4-35B-A3B-Uncensored-FP8 | 56,8B totales (recuento safetensors), 3B activos declarados | no disponible | apache-2.0 | Hugging Face, 0 descargas |
| Qwen/Qwen4-35B-A3B-FP8 | 35B-A3B segun nombre | no disponible | no disponible en esta ficha | Referencia de esquema citada por el autor |
| master-is-six/Jumping-Omni-Qwen4-35B-A3B-Uncensored (base) | 35B-A3B segun nombre | no disponible | apache-2.0 | Hugging Face |

La comparativa se limita a los modelos citados en la informacion proporcionada; no se dispone de datos de rendimiento para establecer comparaciones cuantitativas con alternativas de la misma categoria.

## Limitaciones y advertencias

- El modelo es "uncensored" por abliteration: se ha eliminado total o parcialmente el comportamiento de rechazo, lo que incrementa el riesgo de generar contenido danino, ofensivo o ilegal. No es adecuado para aplicaciones orientadas al publico sin filtros adicionales.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad ni benchmarks; el proceso de abliteration y cuantizacion puede degradar la calidad respecto al modelo original.
- Discrepancia entre el nombre (35B-A3B) y el recuento real de parametros en safetensors (56,8B): verificar el consumo real de memoria antes de desplegar.
- Cero descargas y cero likes en Hugging Face: no hay evidencia de uso en produccion ni validacion independiente de la integridad o calidad del modelo.
- Idiomas soportados no declarados: no se puede garantizar un rendimiento multilingue adecuado.
- Longitud de contexto no disponible: limita la planificacion de cargas con documentos o conversaciones largas.
- Licencia apache-2.0 declarada, pero el modelo base y los datos de entrenamiento no se detallan; conviene revisar las condiciones del modelo base antes de uso comercial.
- Requiere `--trust-remote-code` en vLLM y SGLang, lo que implica ejecutar codigo del autor del repositorio; auditar antes de usar en entornos sensibles.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/master-is-six/Jumping-Omni-Qwen4-35B-A3B-Uncensored-FP8
- Modelo base: https://huggingface.co/master-is-six/Jumping-Omni-Qwen4-35B-A3B-Uncensored
- Referencia de esquema citada: `Qwen/Qwen4-35B-A3B-FP8` (no se proporciona URL directa en la informacion disponible)
- vLLM: no se proporciona URL en la informacion disponible
- SGLang: no se proporciona URL en la informacion disponible
