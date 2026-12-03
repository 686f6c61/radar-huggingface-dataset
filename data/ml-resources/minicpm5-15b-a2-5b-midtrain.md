# ml-resources/MiniCPM5-15B-A2.5B-Midtrain

## Resumen

MiniCPM5-15B-A2.5B-Midtrain es un checkpoint intermedio de la familia MiniCPM5, desarrollada por OpenBMB. Se trata de un modelo de lenguaje de arquitectura Mixture of Experts (MoE) con 15.000 millones de parametros totales y aproximadamente 2.500 millones de parametros activos por token, lo que lo situa en la categoria de modelos eficientes en computo de inferencia: procesa una fraccion reducida de sus pesos en cada paso, manteniendo una capacidad representacional propia de un modelo denso mucho mayor.

El checkpoint publicado es un "midtrain", es decir, una instantanea del proceso de entrenamiento previo a las fases de alineamiento final (instruccion y preferencias). Esto lo hace relevante para investigadores que quieran continuar el entrenamiento, hacer fine-tuning sobre una base solida o estudiar el comportamiento de un MoE de esta escala en etapas tempranas. No esta pensado como un asistente listo para produccion conversacional, aunque su pipeline declarado sea text-generation.

La relevancia actual del modelo reside en su relacion parametros totales/activos (15B/2.5B), que permite desplegarlo con requisitos de VRAM cercanos a los de un modelo de 2.5B en inferencia, pero con la calidad potencial de un 15B. El repositorio de Hugging Face es un espejo no oficial del original alojado en ModelScope; la licencia Apache-2.0 se mantiene y los pesos no han sido modificados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE), codigo de modelado personalizado (`minicpm5_moe`) |
| Parametros totales | 15.002.552.320 (15B) |
| Parametros activos | 2.5B (aproximado, segun nomenclatura del modelo) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizaciones de terceros no documentadas) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (requiere `trust_remote_code=True`) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura Transformer con capas de mezcla de expertos (MoE), identificada en los tags como `minicpm5_moe` e implementada mediante codigo personalizado que debe cargarse con `trust_remote_code=True`. La distribucion 15B totales / 2.5B activos implica que, en cada token generado, solo se activa una fraccion de los parametros, lo que reduce el coste computacional de la inferencia respecto a un modelo denso de 15B.

Al tratarse de un checkpoint de mid-training, el modelo ha completado una fase de preentrenamiento sobre grandes volumenes de texto pero no ha recibido (o no ha finalizado) las etapas de alineamiento tipicas: ajuste por instrucciones, RLHF o DPO. No se dispone de informacion publica sobre el numero de tokens de entrenamiento, la composicion del dataset, la estrategia de enrutamiento de expertos ni posibles innovaciones tecnicas adicionales (atencion lineal, decodificacion especulativa, etc.). La model card original en ModelScope contenia unicamente texto de relleno, por lo que estos datos no estan documentados.

## Capacidades

- Generacion de texto autoregresiva como capacidad base del preentrenamiento.
- Razonamiento y conocimiento general derivados del preentrenamiento, sin garantia de alineamiento conversacional.
- Capacidad potencial de continuar el entrenamiento (mid-training checkpoint) para tareas posteriores.
- Soporte de tool calling / function calling: no disponible (no confirmado en la informacion proporcionada).
- Soporte de agentes y razonamiento multi-paso: no disponible (no confirmado).
- Capacidades multilingues: no disponible.
- Capacidades especiales (modo thinking, vision, audio): no disponibles en esta variante.

## Casos de uso

- Investigacion en arquitecturas MoE: el checkpoint permite estudiar el comportamiento de un modelo 15B/2.5B activos en fases intermedias de entrenamiento, comparando activaciones de expertos y dinamicas de enrutamiento antes del alineamiento.
- Base para fine-tuning supervisado: equipos que quieran entrenar un asistente especializado pueden partir de este checkpoint y aplicar SFT sobre sus propios datos, ahorrando la fase de preentrenamiento.
- Experimentos de alineamiento (RLHF/DPO): al ser un modelo sin alinear, es un punto de partida idoneo para investigar tecnicas de preferencias y medir su efecto sobre un MoE de esta escala.
- Generacion de texto controlada en laboratorio: util para tareas de completado y evaluacion de perplejidad en dominios especificos, dado que el modelo no ha sido moldeado hacia un estilo conversacional.
- Destilacion y estudio de eficiencia: su relacion 15B/2.5B lo hace util para analizar el equilibrio entre calidad y coste de inferencia frente a modelos densos de tamano similar.
- Desarrollo de pipelines de investigacion reproducibles: al estar bajo Apache-2.0 y con pesos en safetensors, puede integrarse en entornos de experimentacion sin restricciones de licencia para uso academico o comercial.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp16/bf16): aproximadamente 30 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica, se recomienda al menos 40-48 GB.
- VRAM estimada con cuantizacion a 8 bits: en torno a 15-16 GB para pesos, mas overhead; viable en GPUs de 24 GB.
- VRAM estimada con cuantizacion a 4 bits: en torno a 8-9 GB para pesos; podria caber en GPUs consumer de 12-16 GB, aunque no hay cuantizaciones oficiales documentadas.
- GPUs recomendadas: A100 (40/80 GB) o H100 para inferencia en precision completa; RTX 4090 (24 GB) para 8 bits; RTX 3090/4080 para cuantizaciones agresivas.
- Cabe en GPU consumer: si, en configuraciones cuantizadas, aunque el soporte de cuantizacion para esta arquitectura MoE personalizada no esta confirmado.
- Opciones de despliegue: transformers con `trust_remote_code=True` es la via documentada; soporte en vLLM, llama.cpp, Ollama o TGI no disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiniCPM5-15B-A2.5B-Midtrain | 15B | 2.5B | no disponible | Apache-2.0 | Hugging Face (espejo) y ModelScope |
| Alternativas MoE de escala similar | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la informacion proporcionada que permitan una comparacion cuantitativa fiable.

## Limitaciones y advertencias

- Al ser un checkpoint de mid-training, no ha pasado por alineamiento; es probable que genere texto poco util como asistente y que requiera fine-tuning antes de cualquier uso conversacional.
- Riesgo elevado de alucinacion y de respuestas no ajustadas a instrucciones.
- Sesgos conocidos: no documentados, pero al no haber alineamiento es esperable que herede sesgos del corpus de preentrenamiento.
- Longitud de contexto e idiomas soportados no documentados; no se debe asumir un contexto largo ni un multilingueismo verificado.
- El repositorio de Hugging Face es un espejo no oficial; la model card original contenia solo texto de relleno, por lo que la documentacion tecnica es practicamente inexistente.
- Requiere `trust_remote_code=True`, lo que implica ejecutar codigo de modelado no auditado por la libreria transformers; conviene revisar el codigo antes de desplegarlo en produccion.
- Licencia Apache-2.0 permite uso comercial, pero la ausencia de alineamiento y de evaluaciones hace desaconsejable su uso directo en produccion sin validacion previa.

## Enlaces

- Hugging Face: https://huggingface.co/ml-resources/MiniCPM5-15B-A2.5B-Midtrain
- ModelScope (original): https://modelscope.cn/models/OpenBMB/MiniCPM5-15B-A2.5B-Midtrain
