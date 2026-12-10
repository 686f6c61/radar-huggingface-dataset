# mseo3/klear8b-planswap-rl-v14-s20

## Resumen

klear8b-planswap-rl-v14-s20 es un checkpoint de un modelo de lenguaje de aproximadamente 8.190 millones de parametros, publicado por el usuario mseo3 en Hugging Face. Se trata de la version 14 de un pipeline de aprendizaje por refuerzo (RL) centrado en el "plan swapping", es decir, el entrenamiento del modelo para seguir, ignorar o adoptar planes de razonamiento ajenos en tareas de matematicas. El checkpoint parte de una version anterior (klear8b-planswap-rfdpo-v1-s60) y aplica una unica etapa de RL con datos de entrenamiento DAPO-Math.

El modelo se distribuye como una copia en bf16 de un guardado en fp32, en formato safetensors, y esta etiquetado como qwen3, lo que sugiere que la arquitectura base es un transformer de la familia Qwen3 con aproximadamente 8.000 millones de parametros. El entrenamiento combina senales de recompensa por pasos (step-end labels: DONE, OVER, UNDER, OFF) con recompensas de resultado sobre las continuaciones, usando GRPO entre las muestras de cada punto y una penalizacion KL baja (0,001) respecto al modelo de partida.

La relevancia de este checkpoint es acotada: es un artefacto de investigacion de un autor individual, sin descargas ni likes en el momento de la consulta, sin licencia declarada ni idiomas especificados, y orientado a experimentos de plan-steering en razonamiento matematico. No es un modelo listo para produccion, sino un paso intermedio de un proceso de RL documentado con detalle inusualmente tecnico en su model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (etiqueta qwen3; detalles no disponibles) |
| Parametros totales | 8.190.735.360 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (el entrenamiento usa un presupuesto de respuesta de 30.463 tokens y un tope de cuerpo de 4.096 tokens) |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna mas alla de la etiqueta qwen3 y del recuento de parametros (8.190.735.360). Por la nomenclatura y el tamano, se trata presumiblemente de un transformer denso de la familia Qwen3 de 8B, pero no se confirma en la informacion disponible. Los pesos se publican como una copia en bf16 de un guardado en fp32 mediante un cast exacto `.to(bf16)`.

El entrenamiento es una etapa unica de RL ("Plan-swap point RL v14", centralia, 2026-12) que parte del checkpoint mseo3/klear8b-planswap-rfdpo-v1-s60 (commit 73d70df8376770b759ab360424facb12187c00fd), que tambien actua como referencia para la penalizacion KL (low_var_kl, coeficiente 0,001) y como ancla de cierre, con optimizador nuevo. Los datos son los puntos de entrenamiento de DAPO-Math de la RL v12: la linea de plan k de los rollouts de RL v7 s60, antes de cualquier plan repetido, con un plan forzado que puede ser el propio, SKIP (el siguiente propio) o FOREIGN (el de otro problema), en posicion temprana, media o tardia. Cada punto genera 8 muestras; 4 de cada 8 continuan hasta el final de la solucion dentro de un presupuesto de 30.463 tokens y el resto se detiene tras el paso forzado.

La senal de recompensa combina dos componentes. Por un lado, una puntuacion de paso sobre el cuerpo del paso forzado en todas las muestras, basada en la etiqueta step-end del juez de la evaluacion de plan-steering (DONE 1, OVER 0,5, UNDER 0,5, OFF 0); un paso forzado cortado por el tope de 4.096 tokens del cuerpo queda fuera de su grupo y sus ultimos tokens reciben una ventaja fija por token de -0,5 x 256. Por otro, una recompensa de resultado sobre los tokens de continuacion (incluidas las siguientes lineas de plan, con factor x2,0 cuando el plan forzado no es el propio): se exige terminar dentro del presupuesto y que la respuesta final en caja coincida con la verdad de referencia de DAPO, con GRPO entre las muestras continuadas del punto y escalado por longitud (min(1, 1100/n) por token). Se anade una penalizacion por reabrir lineas de plan (exactas o con Jaccard de palabras > 0,8, salvo hermanos del siguiente caso) y por repetir parrafos anteriores, de -1 por token hasta un maximo de 1100 por muestra, y una penalizacion por rehacer el plan en la siguiente linea (solo en filas de plan propio). La perdida es la media por token, con 64 puntos por paso, learning rate 5e-6 y paso global 20.

## Capacidades

- Generacion de texto y razonamiento matematico en el dominio DAPO-Math, con enfasis en la planificacion explicita por pasos.
- Seguimiento de planes: el modelo esta entrenado para continuar, ignorar o adoptar planes de razonamiento forzados, incluidos planes ajenos (FOREIGN) y la opcion SKIP.
- Razonamiento multi-paso con lineas de plan y cuerpo de paso separados, dentro de un presupuesto de respuesta de hasta 30.463 tokens.
- Capacidad de finalizar con respuesta en caja (boxed answer) verificable, requisito de la recompensa de resultado.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes mas alla del propio bucle de planificacion entrenado.
- Capacidades multilingues: no disponibles.
- No se documenta modo thinking, vision ni audio.

## Casos de uso

- Investigacion en RL para razonamiento: el checkpoint sirve como punto de partida o de comparacion en experimentos de plan-steering y recompensas por pasos sobre matematicas, gracias a la documentacion detallada de la receta (recompensas, KL, penalizaciones).
- Evaluacion de robustez ante planes ajenos: permite medir como responde el modelo cuando se le fuerza un plan de otro problema (FOREIGN) y si lo corrige o lo sigue, util para estudiar sycophancy en cadenas de razonamiento.
- Analisis de repeticion y degeneracion: las penalizaciones por reabrir lineas de plan y repetir parrafos hacen del modelo un sujeto de estudio para medir bucles de repeticion en generaciones largas.
- Generacion de soluciones matematicas con respuesta verificable: el entrenamiento exige respuesta final en caja coincidente con la verdad de referencia, lo que facilita la evaluacion automatica en lotes de problemas DAPO-Math.
- Reproduccion de experimentos: al indicar el commit de partida, el learning rate, el numero de puntos por paso y el paso global, permite reproducir la etapa de RL en entornos de investigacion con GPUs de 80 GB.
- Estudio de calibracion de recompensas por pasos: las etiquetas DONE/OVER/UNDER/OFF permiten analizar la correlacion entre la calidad de un paso intermedio y el exito final de la solucion.
- Fine-tuning posterior: al ser un checkpoint bf16 de 8B en safetensors, puede servir de base para SFT o DPO adicionales en tareas de razonamiento, siempre que se resuelva la licencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 16,4 GB solo para pesos (2 bytes por parametro x 8.190 millones), mas KV cache y activaciones; en la practica, 20-24 GB para contextos moderados.
- VRAM estimada en cuantizacion de 8 bits: unos 8,2 GB de pesos; en 4 bits, unos 4,1 GB, mas overhead.
- GPU recomendadas para bf16: A100 40/80 GB, H100 80 GB, L40S 48 GB; tambien cabe en RTX 4090 (24 GB) con contextos limitados.
- Cabe en GPU de consumo: si, en RTX 4090 (24 GB) en bf16 con contexto ajustado, y en GPUs de 12-16 GB si se cuantiza a 8 o 4 bits.
- Opciones de despliegue: vLLM, TGI y llama.cpp/Ollama tras conversion a GGUF; al ser safetensors estandar, es compatible con los cargadores habituales de la familia Qwen3.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| klear8b-planswap-rl-v14-s20 | 8,19 B | no disponible | sin benchmarks publicados | no disponible | Hugging Face (0 descargas) |
| Qwen3-8B (base presumible) | ~8 B | no disponible en esta ficha | benchmarks publicados por el autor original | licencia Qwen | Hugging Face |
| klear8b-planswap-rfdpo-v1-s60 (checkpoint de partida) | ~8 B | no disponible | sin benchmarks publicados | no disponible | Hugging Face |

La comparacion con modelos de la misma categoria no puede completarse con datos verificados en la informacion proporcionada; los datos de Qwen3-8B corresponden al modelo base presumible y no se detallan aqui.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al entrenarse solo con datos de matematicas (DAPO-Math), el modelo puede degradar su comportamiento fuera de ese dominio.
- Riesgo de alucinacion: alto en tareas abiertas; la recompensa de resultado solo cubre problemas con verdad de referencia verificable.
- Limitaciones de contexto e idioma: no se especifican idiomas ni longitud de contexto; el entrenamiento usa presupuestos de 30.463 tokens de respuesta y 4.096 tokens de cuerpo, lo que puede condicionar generaciones mas largas.
- Licencia no declarada: no hay permiso explicito de uso comercial; debe tratarse como artefacto de investigacion hasta aclaracion del autor.
- Es un checkpoint intermedio (paso global 20) de un pipeline de RL, no un modelo final afinado para instrucciones generales.
- Sin descargas ni likes en el momento de la consulta, sin pipeline declarado y con fecha de creacion futura (2026-12-10) en los metadatos, lo que anade incertidumbre sobre su mantenimiento y procedencia.
- La model card no incluye evaluacion de seguridad, sesgos ni toxicidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mseo3/klear8b-planswap-rl-v14-s20
- Checkpoint de partida: https://huggingface.co/mseo3/klear8b-planswap-rfdpo-v1-s60
- Commit de referencia del checkpoint de partida: 73d70df8376770b759ab360424facb12187c00fd
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la informacion disponible.
