# mseo3/klear8b-planswap-rl-v14-s10

## Resumen

klear8b-planswap-rl-v14-s10 es un modelo de lenguaje de 8.190.735.360 parametros publicado por el usuario mseo3 en Hugging Face. Se trata de un checkpoint resultante de un proceso de aprendizaje por refuerzo (RL) sobre una base de la familia Qwen3 (asi lo indica la etiqueta `qwen3` del repositorio), orientado especificamente a mejorar el comportamiento de planificacion en tareas de razonamiento matematico. El nombre del modelo refleja su proposito: "planswap" hace referencia a la manipulacion forzada de lineas de plan durante el entrenamiento, y "rl-v14-s10" identifica la version del experimento y el paso global alcanzado.

El modelo se distribuye como una copia en bf16 de un guardado en fp32, con un tamano de repositorio de 16,4 GB. No es un modelo de proposito general publicado con documentacion de producto, sino un artefacto de investigacion derivado de un pipeline de RL con recompensas verificables sobre problemas de matematicas. Su interes es acotado: sirve para estudiar como el RL con senales de proceso (no solo de resultado) afecta a la estructura de los planes intermedios que genera el modelo.

La informacion disponible es escasa: no hay pipeline declarado, ni licencia, ni idiomas, ni resultados de benchmarks publicados. La model card describe con detalle el esquema de entrenamiento, pero no las capacidades finales ni las evaluaciones. Por tanto, esta ficha debe leerse como una descripcion tecnica del checkpoint y de su receta de entrenamiento, no como una evaluacion de rendimiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base de la familia Qwen3, segun etiqueta del repo) |
| Parametros totales | 8.190.735.360 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible como spec del modelo; el entrenamiento uso un presupuesto de respuesta de 30.463 tokens y un tope de cuerpo de 4.096 tokens |
| Tipos de cuantizacion | pesos en bf16 (copia exacta de un guardado fp32); no se documentan otras cuantizaciones |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer de la familia Qwen3 con aproximadamente 8,19 mil millones de parametros, segun el recuento real de tensores safetensors. El checkpoint publicado es una conversion `.to(bf16)` exacta de un guardado en fp32, y la model card advierte de que la copia fp32 podria no conservarse. No se documentan innovaciones arquitectonicas propias: el interes del modelo reside en el procedimiento de RL, no en cambios estructurales.

El entrenamiento parte de `mseo3/klear8b-planswap-rfdpo-v1-s60` (commit `73d70df8376770b759ab360424facb12187c00fd`), que actua tambien como referencia de anclaje KL. Se trata de una unica etapa de "Plan-swap point RL v14" con optimizador nuevo. Los datos son los puntos de entrenamiento de DAPO-Math de la RL v12: la linea de plan k de los rollouts de RL v7 s60, antes de cualquier plan repetido, con un plan forzado que puede ser el propio, SKIP (el siguiente propio) o FOREIGN (el de otro problema), en posiciones temprana, media o tardia. Cada punto genera 8 muestras; 4 de cada 8 continuan hasta el final de la solucion dentro de un presupuesto de 30.463 tokens y el resto se detiene tras el paso forzado.

La senal de recompensa combina dos componentes. Por un lado, una puntuacion de paso sobre el cuerpo del paso forzado (todas las muestras), basada en un juez de fin de paso que ve la siguiente linea de plan del propio estudiante y el inicio de su siguiente paso, con etiquetas DONE 1, OVER 0,5, UNDER 0,5 y OFF 0; los pasos cortados por el tope de 4.096 tokens quedan fuera de su grupo y reciben una ventaja fija por token (coeficiente -0,5 x 256). Por otro, un resultado sobre los tokens de continuacion (incluidas las siguientes lineas de plan, con factor x2,0 cuando el plan forzado no es el propio): se exige terminar dentro del presupuesto y que la respuesta final en caja coincida con la verdad de referencia de DAPO, con GRPO entre las muestras continuadas del punto y escalado por longitud (`min(1, 1100/n)` por token). Se aplica ademas una penalizacion por repeticion local de tokens (-1 por token, maximo 1.100 por muestra) sobre lineas de plan reabiertas (identicas o con Jaccard de palabras > 0,8, salvo hermanos de siguiente caso) y sobre sus cuerpos cuando repiten parrafos anteriores. La divergencia KL es 0,001 (`low_var_kl`) respecto al modelo inicial, con perdida media por token, 64 puntos por paso y tasa de aprendizaje 5e-6. El checkpoint corresponde al paso global 10.

## Capacidades

- Generacion de texto y razonamiento matematico: el modelo fue entrenado sobre problemas de DAPO-Math con respuestas finales verificables en formato de caja.
- Planificacion explicita: genera lineas de plan antes de resolver, y el entrenamiento busca que siga el plan que se le impone (propio, SKIP o ajeno) sin reabrir planes ya usados.
- Razonamiento de multiples pasos: el esquema de recompensa penaliza pasos incompletos (UNDER), excesivos (OVER) y fuera de plan (OFF), lo que moldea la estructura del razonamiento.
- Control de repeticion: incluye penalizaciones de entrenamiento contra la reapertura de lineas de plan y la repeticion de parrafos.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible; no se declaran idiomas.
- Capacidades especiales (vision, audio, thinking mode): no disponible; la etiqueta del repo solo indica `qwen3` y `safetensors`.

## Casos de uso

- Investigacion sobre RL con recompensas de proceso: el checkpoint permite reproducir y analizar como una senal de puntuacion de paso (DONE/OVER/UNDER/OFF) modifica la estructura de los planes intermedios en un modelo de 8B, comparando con el punto de partida `klear8b-planswap-rfdpo-v1-s60`.
- Estudio de robustez ante planes forzados: al haberse entrenado con planes propios, SKIP y FOREIGN, el modelo es un banco de pruebas para medir hasta que punto un modelo sigue instrucciones de planificacion ajenas frente a las propias.
- Evaluacion de adherencia a instrucciones de estructura: util para experimentos que midan si el modelo respeta un esqueleto de pasos impuesto en el prompt y evita reabrir secciones ya cerradas.
- Analisis de repeticion en cadenas de razonamiento: las penalizaciones de reapertura de planes y de parrafos repetidos hacen del modelo un candidato para estudiar degeneracion de texto largo en tareas de matematicas.
- Generacion de soluciones matematicas con respuesta final verificable: el formato de respuesta en caja y el entrenamiento sobre DAPO-Math lo orientan a problemas con respuesta exacta, util en pipelines de evaluacion automatica.
- Base para ablaciones de hiperparametros de RL: al documentarse KL, tasa de aprendizaje, tamano de grupo (64 puntos por paso) y escalado por longitud, sirve como referencia para replicar recetas en otros modelos de 8B.
- Fine-tuning posterior en dominios acotados: al ser un checkpoint bf16 de 8,19B en safetensors, puede cargarse con las herramientas habituales para ajuste supervisado sobre tareas de razonamiento especificas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 16,4 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica se recomienda al menos 20-24 GB de VRAM para contextos moderados.
- GPU recomendadas: A100 (40/80 GB), H100 (80 GB), L40S (48 GB) para despliegue comodo en bf16; en consumer, RTX 4090 (24 GB) o RTX 3090 (24 GB) pueden alojar los pesos en bf16 con margen ajustado.
- Cabe en consumer GPU: si, en tarjetas de 24 GB en bf16 con contextos contenidos; con cuantizacion a 8 bits o 4 bits (no documentada por el autor, pero aplicable con herramientas estandar) cabria en GPUs de 16 GB o menos.
- Opciones de despliegue: vLLM, TGI, llama.cpp u Ollama tras conversion a GGUF, y transformers con safetensors para evaluacion e investigacion.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| klear8b-planswap-rl-v14-s10 | 8,19B | no disponible | RL con recompensa de proceso sobre matematicas | no disponible | Hugging Face (mseo3) |
| mseo3/klear8b-planswap-rfdpo-v1-s60 | no disponible | no disponible | Punto de partida del anterior (RL con recompensa de proceso) | no disponible | Hugging Face (mseo3) |
| Qwen3 base (familia) | ~8B en sus variantes pequenas | no disponible en esta ficha | Modelo generalista de la familia que da nombre a la etiqueta | no disponible en esta ficha | Hugging Face |

No se dispone de datos de rendimiento para establecer una comparacion cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados por el autor; al entrenarse sobre DAPO-Math, el modelo puede estar sesgado hacia el estilo y la distribucion de ese conjunto de problemas.
- Riesgo de alucinacion: no evaluado; el entrenamiento premia respuestas finales correctas, pero no se han publicado metricas de fiabilidad fuera del dominio de entrenamiento.
- Limitaciones de contexto o idioma: no se declara longitud de contexto nativa ni idiomas soportados; el presupuesto de 30.463 tokens y el tope de cuerpo de 4.096 tokens son parametros de entrenamiento, no especificaciones de inferencia.
- Restricciones de licencia: la licencia no esta disponible, por lo que no puede asumirse uso comercial sin consultar al autor.
- Caveat de produccion: es un artefacto de investigacion de un unico paso global (paso 10) con 0 descargas y 0 likes; no hay evidencia de validacion externa ni de estabilidad fuera del pipeline de RL descrito.
- El checkpoint es una copia bf16 de un guardado fp32 que podria no conservarse, de modo que la referencia exacta en fp32 no esta garantizada.
- La model card esta redactada en un registro muy tecnico y parcial; no sustituye a una evaluacion independiente de capacidades.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mseo3/klear8b-planswap-rl-v14-s10
- Modelo de partida y ancla KL: https://huggingface.co/mseo3/klear8b-planswap-rfdpo-v1-s60 (commit `73d70df8376770b759ab360424facb12187c00fd`)
- Repositorio del autor: https://huggingface.co/mseo3
- Paper, blog, repositorio de codigo o demo: no disponible en la informacion proporcionada.
