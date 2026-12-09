# mseo3/klear8b-planswap-rl-v12-s20

## Resumen

klear8b-planswap-rl-v12-s20 es un checkpoint de 8.190.735.360 parametros publicado por el usuario mseo3 en Hugging Face, derivado de la familia Qwen3 y afinado mediante aprendizaje por refuerzo. El modelo parte del checkpoint de DPO mseo3/klear8b-planswap-rfdpo-v1-s60 y aplica una etapa de RL con el algoritmo GRPO sobre puntos de entrenamiento de matematicas del dataset DAPO-Math. El objetivo declarado es mejorar el comportamiento del modelo en tareas de resolucion de problemas con planes estructurados, penalizando la repeticion de lineas de plan y premiando la finalizacion correcta de la solucion.

El checkpoint se distribuye como una copia en bf16 (casteo exacto `.to(bf16)`) de un guardado en fp32, con un tamano de repositorio de 16,4 GB. La ficha tecnica es muy escasa: no se declara licencia, ni idiomas, ni pipeline, y el repositorio no tiene descargas ni likes en el momento de la consulta. La model card describe con detalle el procedimiento de entrenamiento, pero no aporta informacion sobre la arquitectura interna mas alla de la etiqueta qwen3.

La relevancia de este checkpoint es acotada y experimental: se trata de un artefacto de investigacion sobre tecnicas de RL para control de repeticiones y planificacion en modelos de 8B, no de un modelo listo para produccion. Su interes principal radica en documentar una receta concreta de GRPO con recompensas compuestas (seguimiento de plan, finalizacion, respuesta final y penalizacion de repeticion) que puede servir de referencia a quien investigue metodos de alineamiento en dominios de razonamiento matematico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only de la familia Qwen3 (detalle no disponible) |
| Parametros totales | 8.190.735.360 |
| Parametros activos | no disponible (no se declara que sea MoE) |
| Longitud de contexto | no disponible (el entrenamiento uso un presupuesto de respuesta de 30.463 tokens) |
| Tipos de cuantizacion | no disponible en el repo (pesos en bf16; no se publican GGUF ni cuantizaciones) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (bf16) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna; la etiqueta del repositorio indica qwen3, por lo que se trata presumiblemente de un transformer decoder-only de la familia Qwen3 con aproximadamente 8.000 millones de parametros, aunque no se confirma el numero de capas, cabezas, dimension oculta ni si incorpora innovaciones como atencion lineal o decodificacion especulativa. El checkpoint es una copia en bf16 de un guardado en fp32, y el autor advierte que la copia fp32 podria no conservarse.

El entrenamiento consistio en una unica etapa de RL (Plan-swap point RL v12, diciembre de 2026) que arranca desde el checkpoint de DPO mseo3/klear8b-planswap-rfdpo-v1-s60, que actua tambien como referencia de KL y ancla de cierre, con optimizador nuevo. Los datos son puntos de entrenamiento de matematicas de DAPO-Math construidos a partir de rollouts previos (RL v7 s60): se toma una linea de plan y se fuerza un plan propio, un SKIP (el siguiente plan propio) o un plan ajeno (FOREIGN, de otro problema), en posiciones temprana, media o tardia. Cada punto genera 8 muestras; 4 de 8 continuan hasta el final de la solucion dentro de un presupuesto de 30.463 tokens y el resto se detiene tras el paso forzado. La recompensa combina una puntuacion de paso sobre el cuerpo del paso forzado (etiquetas DONE 1, UNDER 0,5, OVER 0,5, OFF 0, segun un juez G1 con rubrica enmendada) y un resultado sobre los tokens de continuacion (finalizacion dentro del presupuesto y respuesta final en caja igual a la verdad de referencia), con GRPO entre las muestras continuadas y escalado por longitud (min(1, 1100/n) por token). Se anade una penalizacion de repeticion local por token (-1 por token, maximo 1100 por muestra) sobre lineas de plan reabiertas (identicas o con Jaccard de palabras > 0,8, salvo hermanos de caso siguiente) y sobre sus cuerpos cuando repiten parrafos anteriores. La KL es 0,001 (low_var_kl) respecto al inicio, la perdida es media por token, se usan 64 puntos por paso, learning rate 5e-6 y el paso global final es 20.

## Capacidades

- Generacion de texto y razonamiento matematico: el entrenamiento se centra en problemas de DAPO-Math con soluciones de respuesta en caja, por lo que el modelo esta orientado a resolver problemas con pasos intermedios y respuesta final verificable.
- Planificacion estructurada: el modelo ha sido entrenado para producir y seguir lineas de plan, con control explicito de cuando continuar, saltar o cerrar un paso.
- Control de repeticion: la penalizacion de repeticion en el RL busca reducir la reapertura de lineas de plan y la repeticion de parrafos ya escritos.
- Finalizacion dentro de presupuesto: el reward premia terminar la solucion dentro de un limite de tokens, lo que favorece respuestas completas y acotadas.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: parcial, en la medida en que el modelo maneja planes multi-paso en el dominio matematico, pero no se documenta integracion con herramientas ni bucles de agente.
- Capacidades multilingues: no disponible.
- Capacidades especiales (modo thinking, vision, audio): no disponible.

## Casos de uso

- Investigacion en RL para alineamiento: el checkpoint sirve como referencia reproducible de una receta GRPO con recompensas compuestas (seguimiento de plan, finalizacion, respuesta final y penalizacion de repeticion), util para comparar variantes de reward shaping en modelos de 8B.
- Evaluacion de control de repeticion: puede emplearse como sujeto de pruebas para medir la tasa de lineas de plan repetidas y de parrafos duplicados frente al checkpoint de DPO del que parte, usando el mismo juez G1 descrito en la model card.
- Generacion de soluciones matematicas paso a paso: en entornos de investigacion, el modelo puede generar cadenas de razonamiento con planes explicitos y respuesta final en caja, adecuado para analizar la calidad de los pasos intermedios.
- Estudio de plan-swap: al haber sido entrenado con planes propios, saltos y planes ajenos forzados, permite analizar como responde el modelo cuando se le impone un plan incorrecto o de otro problema, un escenario util en investigacion sobre robustez de planes.
- Baseline para experimentos de destilacion o merging: al ser un checkpoint bf16 de 8B con pesos safetensors, puede usarse como punto de partida en experimentos de fusion o ajuste posterior dentro de un laboratorio.
- Analisis de presupuesto de tokens: el entrenamiento con un limite de 30.463 tokens y recompensa escalada por longitud lo hace util para estudiar el equilibrio entre completitud y brevedad en respuestas matematicas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 16,4 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica se recomienda al menos 20-24 GB para contexto moderado.
- Cuantizacion: el repositorio solo publica safetensors en bf16; no hay GGUF ni cuantizaciones de 8 o 4 bits, por lo que el uso en GPUs de consumo requiere cuantizar el modelo por cuenta propia.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 (24 GB) para bf16 con contexto corto; en GPUs de 16 GB no cabe en bf16.
- Cabe en GPU de consumo: si, en RTX 4090 o RTX 3090 (24 GB) en bf16 con contexto limitado; en GPUs de 16 GB solo tras cuantizacion manual.
- Opciones de despliegue: vLLM, TGI o transformers para bf16; llama.cpp u Ollama solo si se genera previamente una cuantizacion GGUF, que no se distribuye.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| klear8b-planswap-rl-v12-s20 | 8,19B | no disponible | no disponible | Hugging Face, 0 descargas | Checkpoint experimental de RL sobre Qwen3 |
| mseo3/klear8b-planswap-rfdpo-v1-s60 | no disponible | no disponible | no disponible | Hugging Face | Checkpoint de DPO del que parte este modelo |
| Qwen3 8B (base de la familia) | ~8B | no disponible en esta ficha | no disponible en esta ficha | Hugging Face | Modelo original de la familia; la model card no confirma la variante exacta |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; no se documenta evaluacion de sesgos.
- Riesgo de alucinacion: no evaluado; el entrenamiento en matematicas con respuesta verificable no garantiza correccion en dominios abiertos.
- Limitaciones de contexto o idioma: no se declara longitud de contexto nativa ni idiomas soportados; el presupuesto de 30.463 tokens es una restriccion del entrenamiento, no necesariamente del modelo.
- Licencia: no disponible, lo que impide confirmar si se permite uso comercial; debe tratarse como no apto para produccion hasta verificar la licencia.
- Caveat de procedencia: es un checkpoint experimental de un autor individual, con 0 descargas y sin pipeline declarado; no hay garantias de soporte ni de mantenimiento.
- Caveat de pesos: el autor advierte que la copia fp32 podria no conservarse; solo el bf16 esta garantizado en el repositorio.
- Riesgo de sobreajuste al dominio: el RL se limita a puntos de DAPO-Math y a la dinamica de plan-swap, por lo que el comportamiento fuera de ese dominio puede degradarse respecto al checkpoint de partida.
- Integridad: la model card menciona un MANIFEST.md5 subido en ultimo lugar que lista el resto de archivos; conviene verificarlo antes de usar los pesos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mseo3/klear8b-planswap-rl-v12-s20
- Checkpoint de partida (DPO): https://huggingface.co/mseo3/klear8b-planswap-rfdpo-v1-s60
- Revision de referencia del checkpoint de partida: 73d70df8376770b759ab360424facb12187c00fd
- Dataset DAPO-Math: no disponible en la informacion proporcionada
- Paper o blog del metodo: no disponible en la informacion proporcionada
