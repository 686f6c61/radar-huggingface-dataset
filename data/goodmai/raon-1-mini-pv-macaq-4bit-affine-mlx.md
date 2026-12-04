# goodmai/Raon-1-mini-PV-MACaQ-4bit-Affine-MLX

## Resumen

Raon-1-mini-PV-MACaQ-4bit-Affine-MLX es una cuantizacion de 4 bits del modelo KRAFTON/Raon-1-mini, publicada por el usuario goodmai para su uso con el runtime Basalt sobre MLX (el framework de Apple para Apple Silicon). No se trata de un modelo entrenado desde cero, sino de una conversion del checkpoint original a un formato cuantizado que reduce el peso en disco a 17,13 GB distribuidos en cuatro shards, manteniendo las partes sensibles en BF16 o F32.

El checkpoint base tiene 15.251.923.874 parametros segun los datos reales de safetensors, lo que lo situa en la categoria de modelos densos de aproximadamente 15B. La model card describe una arquitectura hibrida con modulos de atencion `Raon1RDA` y `Raon1MLA`, ademas de una capa MoE con 128 expertos por capa en las capas 1 a 24, lo que indica una mezcla de atencion con decodificacion lineal y expertos enrutados.

La relevancia de esta ficha es doble: por un lado documenta una tecnica de cuantizacion concreta (PV-MACaQ, con rotacion Walsh-Hadamard por bloques de 64, balanceo de canales y pulido de minimos cuadrados en P/V) que mejora la relacion senal-ruido de cuantizacion frente al redondeo simple; por otro, expone las limitaciones de un artefacto con cero descargas y sin licencia declarada, lo que exige precaucion antes de usarlo en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido con atencion `Raon1RDA` y `Raon1MLA` y capas MoE apiladas (128 expertos por capa en capas 1-24) |
| Parametros totales | 15.251.923.874 |
| Parametros activos | no disponible (la model card no desglosa el numero de expertos activos por token) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits afina PV-MACaQ en modulos de atencion y expertos MoE; 8 bits afina en backbone y modulos compartidos; BF16/F32 en normas, routers y proyecciones sensibles |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (4 shards, 17,13 GB) para el runtime MLX de Basalt |

## Arquitectura y entrenamiento

El modelo base KRAFTON/Raon-1-mini emplea una arquitectura que combina atencion con decodificacion lineal (`Raon1RDA`) y atencion con latencia multi-cabeza (`Raon1MLA`), junto con una pila de mezcla de expertos con 128 expertos por capa en las capas 1 a 24. La model card de esta cuantizacion no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO; esos datos corresponden al modelo original y no se reproducen aqui.

La innovacion tecnica de este artefacto es el esquema de cuantizacion PV-MACaQ. Se aplica una rotacion Walsh-Hadamard por bloques de 64 elementos, un balanceo de canales mediante `pre_scale` (con `per_expert_pre_scale=true` en los expertos MoE), un barrido de clip-ratio y un pulido de minimos cuadrados en forma cerrada sobre las matrices P y V. Los 161 modulos de atencion 2D y los 72 modulos `MACaQSwitchLinear` de los expertos se cuantizan a 4 bits con `group_size=64` y `scale_dtype=bfloat16`, mientras que el backbone, los embeddings, la cabeza de salida y los expertos compartidos se mantienen en 8 bits. Las normas, los flujos mHC, las convoluciones 1D, las puertas escalares RDA, los routers, el modulo `reasoning_effort_steering` y `kv_b_proj` se preservan en BF16 o F32.

## Capacidades

- Generacion de texto y razonamiento: el checkpoint base es un modelo de lenguaje de ~15B parametros, por lo que se espera capacidad de generacion y razonamiento general, aunque la model card no documenta evaluaciones especificas.
- Razonamiento multi-paso: la presencia del modulo `reasoning_effort_steering` en el checkpoint sugiere soporte para control del esfuerzo de razonamiento, aunque no se detalla su funcionamiento.
- Mezcla de expertos: las capas MoE con 128 expertos permiten, en teoria, un mayor rendimiento por parametro activo, si bien el numero de expertos activos no se declara.
- Tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.
- Vision, audio o modalidades adicionales: no disponible.
- Despliegue en Apple Silicon: el formato MLX y el runtime Basalt permiten ejecutar el modelo en hardware de Apple con aceleracion Metal.

## Casos de uso

- Prototipado local en Apple Silicon: un desarrollador con un Mac equipado con chip de la familia M puede servir el modelo con `basalt serve --model goodmai/Raon-1-mini-PV-MACaQ-4bit-Affine-MLX --rest` y exponer una API REST para pruebas de concepto, gracias a la integracion nativa con MLX y a los 17,13 GB de peso cuantizado.
- Evaluacion de tecnicas de cuantizacion: investigadores que comparan esquemas de cuantizacion pueden usar este checkpoint como referencia de PV-MACaQ frente a RTN de 4 bits, ya que la model card reporta metricas de SQNR y reduccion de MSE medibles.
- Generacion de texto asistida en entornos sin GPU dedicada: al ejecutarse sobre MLX, el modelo puede integrarse en flujos de trabajo de escritorio para resumen, redaccion o clasificacion de texto sin depender de servidores con CUDA.
- Experimentacion con modelos MoE de grano fino: la estructura de 128 expertos por capa permite estudiar el comportamiento del enrutamiento y el impacto de la cuantizacion selectiva (4 bits en expertos, 8 bits en compartidos) en la calidad de salida.
- Base para fine-tuning ligero: al conservar routers, normas y proyecciones en BF16/F32, el checkpoint puede servir como punto de partida para ajustes posteriores en MLX, aunque la licencia no declarada limita su uso comercial.
- Docencia y divulgacion: el artefacto ilustra de forma concreta como se descompone un modelo hibrido con atencion lineal y MoE en modulos cuantizables, lo que lo hace util en materiales formativos sobre compresion de modelos.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros). Solo se reportan metricas internas del proceso de cuantizacion:

| Metrica | Valor |
|---|---|
| Tamano de salida | 17,13 GB (4 shards) |
| SQNR medio RTN 4 bits | 20,91 dB |
| SQNR medio PV-MACaQ 4 bits | 21,51 dB (+0,59 dB) |
| Reduccion de MSE en atencion vs RTN 4 bits | 13,4 % |
| Reduccion de MSE en expertos MoE enrutados vs RTN 4 bits | 12,8 % |
| Reduccion de MSE global vs RTN 4 bits | 12,8 % |
| Tiempo de conversion de la variante dual en Colab | 4651,0 s |

No se han publicado resultados de benchmarks de calidad en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el checkpoint ocupa 17,13 GB en disco; en inferencia sobre MLX se necesita memoria unificada suficiente para cargar los pesos y el estado de activacion, por lo que se recomienda un minimo de 24 GB de memoria unificada y, para contextos largos, 32 GB o mas.
- GPU recomendadas: el formato MLX esta disenado para Apple Silicon (series M1, M2, M3 y M4, especialmente variantes Pro, Max y Ultra). No es compatible de forma nativa con CUDA, por lo que no aplica a A100, H100 ni RTX 4090 sin conversion previa a otro formato.
- Cabe en GPU de consumo: si, en equipos Apple con memoria unificada de 24 GB o superior; en GPUs de consumo NVIDIA no es directamente utilizable al estar en formato MLX.
- Opciones de despliegue: Basalt con `basalt serve --model ... --rest`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI para este artefacto concreto.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento del modelo base ni de alternativas comparables en la informacion proporcionada, por lo que la comparativa cuantitativa no esta disponible. A modo orientativo, se puede contrastar con el checkpoint original y con otras cuantizaciones del mismo modelo base:

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| goodmai/Raon-1-mini-PV-MACaQ-4bit-Affine-MLX | 15,25B | no disponible | 4 bits PV-MACaQ (MLX) | no disponible | Hugging Face, 0 descargas |
| KRAFTON/Raon-1-mini (original) | 15,25B | no disponible | BF16 nativo | no disponible | Hugging Face |
| Otras cuantizaciones del mismo base | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Licencia no declarada: la model card no especifica licencia, lo que impide determinar si el uso comercial esta permitido; conviene consultar la licencia del modelo base KRAFTON/Raon-1-mini antes de cualquier despliegue.
- Artefacto sin adopcion: cero descargas y cero likes en el momento de la consulta, sin validacion independiente de la calidad de la cuantizacion.
- Perdida de calidad por cuantizacion: aunque PV-MACaQ mejora el SQNR frente a RTN, sigue siendo una cuantizacion de 4 bits y puede degradar tareas sensibles a precision numerica.
- Dependencia de un runtime especifico: el formato MLX y el runtime Basalt limitan la portabilidad a ecosistemas Apple; no hay soporte documentado para CUDA, ROCm ni CPU generica.
- Idiomas y contexto no documentados: se desconoce la cobertura linguistica y la longitud de contexto efectiva, lo que impide garantizar su comportamiento en produccion multilingue o con contextos largos.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad ni de tasas de alucinacion para este checkpoint.
- Sesgos: no se documentan analisis de sesgo del modelo base ni de la cuantizacion.
- Fecha de creacion futura: el repositorio figura creado el 2026-12-04, lo que sugiere metadatos inconsistentes o un artefacto de prueba; conviene verificar la integridad de los shards antes de usarlo.
- Ausencia de benchmarks de calidad: no hay datos de MMLU, HumanEval, GSM8K ni similares que permitan estimar el rendimiento real tras la cuantizacion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/goodmai/Raon-1-mini-PV-MACaQ-4bit-Affine-MLX
- Modelo base: https://huggingface.co/KRAFTON/Raon-1-mini
- Runtime Basalt: https://github.com/goodmai/basalt
