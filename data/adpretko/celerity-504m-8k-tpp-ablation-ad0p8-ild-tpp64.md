# adpretko/celerity-504m-8k-tpp-ablation-ad0p8-ild-tpp64

## Resumen

Celerity 504M 8K es un checkpoint de la familia Celerity, un modelo de lenguaje de aproximadamente 504 millones de parametros entrenado por Cerebras y convertido al formato de Hugging Face por el usuario adpretko. Se trata de una ablacion concreta dentro de un experimento mas amplio de escalado de tokens por parametro (TPP), identificada como `ad0.8_ild_tpp64`: un entrenamiento de 64 tokens por parametro nominal con un schedule de attention dropout dependiente de la capa que alcanza 0,8 en su extremo. El modelo esta pensado para investigacion sobre dinamicas de entrenamiento y regularizacion, no como un asistente listo para produccion.

El checkpoint se entreno sobre 32.194.658.304 tokens (unos 32,2 mil millones) durante 36.389 pasos, con una longitud maxima de secuencia de 8192 tokens y embeddings posicionales ALiBi. El dataset combina CommonPile con un pool TPP de 103 mil millones de tokens globalmente barajado, con posible repeticion limitada en la porcion de Pressbooks. El entrenamiento se ejecuto en 2 sistemas CSX con el runtime cbcore 2.6.0.

La relevancia de esta ficha es acotada: se trata de un artefacto de investigacion con cero descargas y cero likes en el momento de la consulta, sin model card orientada a uso general, sin licencia declarada y sin resultados de benchmarks publicados. Resulta util para quien quiera reproducir o analizar ablaciones de attention dropout en modelos pequenos con contexto largo, pero no para despliegues de producto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con embeddings posicionales ALiBi (familia Celerity) |
| Parametros totales | 504M (segun nombre del modelo; no confirmado en la model card) |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | 8192 tokens |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | pesos PyTorch (pytorch, custom_code); repo de 1,0 GB |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura de la familia Celerity, un transformer con embeddings posicionales ALiBi que permite extrapolacion de contexto y se entrena con el stack de Cerebras (runtime cbcore 2.6.0). La configuracion de regularizacion es el eje del experimento: el attention dropout no es uniforme, sino que sigue un schedule lineal dependiente de la capa cuyo extremo es 0,8 (`ad0.8`), con un parametro `ild` (probablemente "inverse layer dropout" o similar) y un objetivo de 64 tokens por parametro (`tpp64`). El residual dropout, stochastic depth y LayerDrop estan todos a 0,0. El dropout se desactiva en evaluacion con `model.eval()`.

El entrenamiento consumio 32.194.658.304 tokens en 36.389 pasos, con batch global de 108, learning rate pico de 0,15, weight decay de 0,001878 y tau_ema de 0,0975. El dataset es CommonPile aumentado con un pool TPP de 103 mil millones de tokens globalmente barajado, con posible repeticion limitada para la porcion de Pressbooks. No se documenta RLHF, DPO ni ninguna fase de alineacion posterior al preentrenamiento. El checkpoint original (`checkpoint_36389.mdl`) se convirtio al formato de Hugging Face con el commit de convertidor `0e3d5d375695293479df9d2a3717f05f71a345b4`.

## Capacidades

- Generacion de texto autoregresiva basica, derivada del preentrenamiento sobre CommonPile.
- Contexto largo de hasta 8192 tokens gracias a ALiBi, sin necesidad de recalibrar posiciones.
- Capacidad multilingue: no documentada; el dataset CommonPile es predominantemente ingles, por lo que el soporte de otros idiomas es incierto.
- Tool calling / function calling: no documentado ni esperado en un checkpoint de preentrenamiento sin alineacion.
- Razonamiento multi-paso y uso como agente: no documentado.
- Modo thinking, vision o audio: no disponible.
- Capacidad de codigo y matematicas: no evaluada; no hay benchmarks publicados.

## Casos de uso

- Investigacion sobre regularizacion: el modelo sirve para estudiar el efecto de schedules de attention dropout dependientes de la capa (extremo 0,8) en modelos de 504M, comparando con otras ablaciones de la misma familia.
- Analisis de escalado TPP: util para reproducir el punto de 64 tokens por parametro nominal y medir como afecta a la perplejidad en dominios de CommonPile.
- Experimentos de contexto largo: con 8192 tokens y ALiBi, permite probar tecnicas de evaluacion en ventanas largas sin necesidad de GPUs de gran memoria.
- Baseline academico: como checkpoint pequeno y abierto en pesos, sirve de referencia en papers sobre eficiencia de entrenamiento o destilacion.
- Pruebas de infraestructura de inferencia: su tamano (~1 GB en el repo) permite validar pipelines con `trust_remote_code=True`, vLLM o llama.cpp en entornos de desarrollo antes de escalar a modelos mayores.
- Generacion de texto controlada en laboratorio: para tareas de completado y analisis de distribuciones de salida, siempre con `model.eval()` para desactivar dropout.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en fp16/bf16, aproximadamente 1,0-1,1 GB solo para pesos; con cache KV para 8192 tokens, el consumo total ronda 1,5-2,5 GB segun batch y implementacion.
- En cuantizacion de 8 bits, los pesos bajan a ~0,5 GB; en 4 bits, a ~0,25-0,3 GB (estimaciones, no confirmadas por el autor).
- GPU recomendadas: cualquier GPU consumer con 4 GB o mas de VRAM es suficiente en fp16; una RTX 3060, RTX 4060 o superior cubre el caso con holgura. Para batch alto o contexto completo, se recomienda 8-12 GB (RTX 4070, RTX 3080).
- Cabe en GPU consumer: si, practicamente en cualquier GPU moderna con al menos 4 GB.
- Opciones de despliegue: requiere `trust_remote_code=True` por el codigo custom; compatible potencialmente con transformers, y previsiblemente convertible a GGUF para llama.cpp u Ollama, aunque no se documenta.
- Latencia y throughput: no disponibles; no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Celerity 504M 8K (este) | ~504M | 8192 | no disponible | Hugging Face, 0 descargas | Ablacion de attention dropout, sin benchmarks |
| Cerebras Celerity (checkpoints base) | ~504M | 8192 | no disponible | Hugging Face (familia) | Mismo linaje, sin ablacion ad0.8 |
| Modelos tipo Pythia-410M | 410M | 2048 | Apache 2.0 | Amplia | Referencia academica con benchmarks publicos |
| Modelos tipo SmolLM-360M | 360M | 2048 | Apache 2.0 | Amplia | Alternativa pequena con evaluaciones publicadas |

La comparativa es orientativa: no hay datos de rendimiento del modelo de esta ficha que permitan una comparacion cuantitativa con las alternativas.

## Limitaciones y advertencias

- Ausencia total de benchmarks: no se puede afirmar nada sobre su calidad en MMLU, HumanEval, GSM8K ni tareas similares.
- Sin licencia declarada: el uso comercial es juridicamente incierto; conviene contactar con el autor antes de cualquier despliegue productivo.
- Sin fases de alineacion: no ha pasado por RLHF ni DPO, por lo que puede generar contenido sesgado, toxico o factualmente incorrecto, y no sigue instrucciones de forma fiable.
- Riesgo de alucinacion elevado, propio de un modelo de 504M preentrenado exclusivamente en texto.
- Dataset predominantemente ingles (CommonPile): el rendimiento en castellano y otros idiomas es incierto y probablemente deficiente.
- Posible repeticion de datos en la porcion de Pressbooks del dataset, lo que puede introducir sesgos hacia ese contenido.
- Requiere `trust_remote_code=True` y ejecutar codigo custom del repositorio, lo que implica un riesgo de seguridad si no se audita el codigo.
- El attention dropout con extremo 0,8 es una configuracion de entrenamiento; debe desactivarse con `model.eval()` en inferencia o los resultados seran degenerados.
- Checkpoint de investigacion con cero descargas: no hay comunidad que haya validado su comportamiento en produccion.
- Contexto de 8192 tokens: suficiente para muchas tareas, pero inferior al de modelos contemporaneos de mayor tamano.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/adpretko/celerity-504m-8k-tpp-ablation-ad0p8-ild-tpp64
- Cerebras (organizacion): https://huggingface.co/cerebras
- CommonPile (dataset): no disponible enlace directo en la informacion proporcionada
- Paper o blog de Celerity: no disponible en la informacion proporcionada
