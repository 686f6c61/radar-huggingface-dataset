# FoolDev/Qwen4-35B-A3B-MONK

## Resumen

Qwen4-35B-A3B-MONK es una variante "abliterated" del modelo Qwen/Qwen4-35B-A3B, publicado por el usuario FoolDev bajo licencia Apache-2.0. La abliteración es una tecnica de edicion de pesos, sin entrenamiento adicional, que elimina la denominada "direccion de rechazo" del modelo, de modo que este responde a peticiones que el modelo base declinaria. El resultado conserva intacta la arquitectura y el camino de decodificacion: no se anaden pesos ni se realiza fine-tuning, solo se ortogonaliza una direccion lineal en los tensores existentes.

El modelo base pertenece a la familia Qwen4 (variante experimental) y emplea una arquitectura hibrida poco convencional: atencion gated-DeltaNet combinada con atencion completa, un MoE de 256 expertos con experto compartido, embeddings n-gram PLE y hyper-connections con residual multi-flujo ensanchado. El repositorio declara 56.823.261.843 parametros reales en safetensors (pese al "35B-A3B" del nombre, que corresponde a la nomenclatura del modelo base), un tamano de repo de 113,7 GB y pipeline de text-generation con soporte de image-text-to-text.

La relevancia de esta ficha es doble: por un lado documenta un caso practico de abliteracion sobre una arquitectura no estandar, validada bit-exacta contra transformers antes de la edicion; por otro, advierte de que la eficacia de la eliminacion del rechazo en esta arquitectura concreta esta aun en evaluacion, por lo que debe tratarse como best-effort. El modelo esta pensado para investigacion sobre mecanismos de rechazo y alineacion, no para produccion sin salvaguardas adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido MoE: atencion gated-DeltaNet + atencion completa, 256 expertos con experto compartido, hyper-connections, embeddings n-gram PLE (tipo qwen4_moe) |
| Parametros totales | 56.823.261.843 (56,8 mil millones, segun safetensors) |
| Parametros activos | no disponible (el nombre indica "A3B", pero no se confirma el numero exacto de parametros activos en la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (solo se distribuyen pesos safetensors; no se listan GGUF ni otras variantes) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (heredada del modelo base Qwen/Qwen4-35B-A3B) |
| Formato de pesos | safetensors |
| Tamano del repositorio | 113,7 GB |
| Libreria | transformers |
| Modelo base | Qwen/Qwen4-35B-A3B |
| Pipeline | text-generation (tags incluyen image-text-to-text) |

## Arquitectura y entrenamiento

El modelo base Qwen4-Exp no es un decoder estandar. Combina capas de atencion gated-DeltaNet (atencion lineal) con capas de atencion completa, un MoE de 256 expertos enrutados mas un experto compartido, embeddings n-gram PLE y hyper-connections, que mantienen un residual multi-flujo ensanchado. Esta configuracion implica que la senal de residual por capa corresponde a la entrada del bloque de atencion (hidden-size), no al residual ensanchado completo.

Sobre el proceso de abliteracion: se ejecutaron prompts contrastivos daninos/inofensivos, se leyo la activacion residual de cada capa, se estimo la direccion de rechazo como la diferencia de medias normalizada en la capa mas separadora y se ortogonalizo esa direccion en todos los escritores del residual: embedding de entrada, cada `o_proj` de atencion completa, cada `out_proj` de atencion lineal, cada `down_proj` del experto compartido y cada `down_proj` de los expertos enrutados. Se siguio el enfoque de projected-abliteration (ablacionar solo la componente ortogonal a la direccion benigna). No hubo anadido de pesos, fine-tuning ni cambio de arquitectura. El forward pass de la herramienta (monk, en Rust, reimplementacion de heretic) se valido bit-exacto contra transformers con diferencia absoluta maxima inferior a 6e-8 en todos los componentes antes de aplicar la edicion.

## Capacidades

- Generacion de texto y razonamiento conversacional multi-turno, heredados del modelo base.
- Capacidades multimodales de entrada (image-text-to-text segun los tags), aunque no se detalla el alcance exacto.
- Soporte de tool calling / function calling: no confirmado en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no confirmado en la informacion disponible.
- Capacidades multilingues: no disponibles (no se listan idiomas).
- Respuesta a peticiones que el modelo base rechazaria, por eliminacion de la direccion de rechazo (eficacia best-effort en esta arquitectura).
- Thinking mode, vision o audio: no confirmado en la informacion disponible.

## Casos de uso

- Investigacion sobre mecanismos de rechazo: el modelo permite estudiar como se codifica y elimina la direccion de rechazo en una arquitectura hibrida con MoE y hyper-connections, comparando activaciones con el modelo base.
- Analisis de alineacion y robustez: util para medir hasta que punto una edicion lineal de pesos altera el comportamiento de seguridad sin reentrenar, sirviendo de caso de estudio reproducible con la herramienta monk.
- Evaluacion de tecnicas de abliteracion: al ser una edicion sin entrenamiento, permite aislar el efecto de la ortogonalizacion frente a otras intervenciones como RLHF o DPO.
- Experimentos de interpretabilidad: la validacion bit-exacta del forward pass facilita trazar activaciones por capa y verificar la correspondencia entre el residual de atencion y la senal ablacionada.
- Pruebas controladas de generacion de texto en entornos de laboratorio: con contexto y licencia Apache-2.0, sirve para prototipar pipelines de transformers en investigacion, siempre con salvaguardas externas.
- Comparativas de rendimiento entre modelo base y variante ablacionada: permite medir si la eliminacion del rechazo degrada capacidades generales (razonamiento, codigo) en esta arquitectura concreta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. No se proporcionan cifras de MMLU, HumanEval, GSM8K ni de ninguna otra evaluacion, ni para el modelo base ni para la variante ablacionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Con 56,8 mil millones de parametros, en precision completa (fp16/bf16) se requeririan del orden de 110-115 GB solo para pesos, mas overhead de activaciones y cache; en cuantizacion de 8 bits rondaria 55-60 GB y en 4 bits unos 30-35 GB, aunque estas cifras son estimaciones tecnicas y no datos publicados por el autor.
- GPU recomendadas: para precision completa se necesitarian multiples aceleradores (varias A100 80 GB o H100 80 GB). No se confirman requisitos oficiales.
- Cabe en consumer GPU: no en configuracion completa; solo con cuantizacion agresiva (4 bits) podria intentarse en GPUs de 24-48 GB, sin datos de rendimiento confirmados.
- Opciones de despliegue: transformers (soporte declarado). No se confirma soporte de vLLM, llama.cpp, Ollama ni TGI; la arquitectura qwen4_moe hibrida puede requerir versiones especificas de las librerias.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| FoolDev/Qwen4-35B-A3B-MONK | 56,8 mil millones | no disponible | Apache-2.0 | Hugging Face | Variante abliterated del base |
| Qwen/Qwen4-35B-A3B (base) | no disponible en la informacion | no disponible | Apache-2.0 | Hugging Face | Modelo original con salvaguardas |
| Alternativas ablacionadas de la familia Qwen | no disponible | no disponible | variable | Hugging Face | No se dispone de datos comparables en la informacion |

No se dispone de datos de benchmarks ni de especificaciones completas de modelos alternativos en la informacion proporcionada, por lo que la comparativa cuantitativa no esta disponible.

## Limitaciones y advertencias

- La abliteracion elimina las salvaguardas entrenadas del modelo base: respondera a peticiones daninas, poco eticas o peligrosas que el original rechazaria. Uso previsto exclusivamente para investigacion.
- La eficacia de la eliminacion del rechazo en la arquitectura Qwen4 esta aun en evaluacion; debe tratarse como best-effort y verificarse para cada caso de uso.
- Riesgo de alucinacion: inherente al modelo base; no se documentan evaluaciones especificas tras la ablacion.
- Sesgos conocidos: no documentados en la informacion disponible; se heredan los del modelo base.
- Limitaciones de contexto e idioma: no disponibles (no se especifican ventana de contexto ni idiomas soportados).
- Restricciones de licencia: los pesos se distribuyen bajo Apache-2.0 heredada del base; conviene confirmar contra el LICENSE del repositorio upstream. La herramienta monk es AGPL-3.0, pero no relicencia los modelos que edita.
- Caveat de produccion: no usar sin capas de seguridad externas; el autor no garantiza el comportamiento de rechazo ni la calidad general tras la edicion.
- Soporte de tooling limitado: no se confirma compatibilidad con vLLM, llama.cpp u otros motores, lo que puede complicar el despliegue en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/FoolDev/Qwen4-35B-A3B-MONK
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Herramienta monk: https://github.com/foolish-dev/monk
- Herramienta heretic (metodo de referencia): https://github.com/p-e-w/heretic
- Blog de projected-abliteration: https://huggingface.co/blog/grimjim/projected-abliteration
