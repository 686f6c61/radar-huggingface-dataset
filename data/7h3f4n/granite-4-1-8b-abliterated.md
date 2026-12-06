# 7h3f4n/granite-4.1-8b-abliterated

## Resumen

granite-4.1-8b-abliterated es una version modificada del modelo ibm-granite/granite-4.1-8b de IBM, publicada por el usuario 7h3f4n. La modificacion consiste en una ablacion direccional de las representaciones internas (tecnicamente, una proyeccion ortogonal de un subespacio de rango 3 en el flujo residual) que reduce la tendencia del modelo a rechazar peticiones. No se ha realizado ningun ajuste fino: los pesos se han editado mediante una transformacion lineal horneada en las matrices que escriben en el flujo residual (embedding, salida de atencion y salida de MLP).

El modelo conserva la arquitectura y el tamano del original: 8.380.551.168 parametros (8,38 mil millones), formato safetensors, licencia Apache 2.0 y pipeline de text-generation. La relevancia de esta ficha es doble: por un lado, documenta una tecnica de interpretabilidad mecanistica aplicada a un modelo abierto; por otro, advierte de que el resultado es un modelo con las salvaguardas deliberadamente debilitadas, pensado para investigacion en seguridad y red-teaming, no para despliegue en produccion.

La model card es explicita: el objetivo cientifico es estudiar la robustez y localidad de la conducta de rechazo, y el comportamiento de rechazo reducido es el instrumento de medida. No se dispone de informacion sobre idiomas soportados ni sobre el contexto del modelo base en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de ibm-granite/granite-4.1-8b); no se detalla en la informacion disponible |
| Parametros totales | 8.380.551.168 (8,38 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (solo se distribuyen pesos safetensors) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de ibm-granite/granite-4.1-8b y no ha sido reentrenado ni ajustado con RLHF o DPO en esta version. La intervencion es una edicion lineal de rango 3 aplicada directamente sobre los pesos: se identifica un subespacio de rechazo en el flujo residual mediante diferencia de medias sobre pares de instrucciones daninas e inofensivas emparejadas (Arditi et al., 2024), y se ortogonaliza cada matriz que escribe en el flujo residual (embedding, salida de atencion y salida de MLP) contra ese subespacio. El resultado queda horneado en los pesos, de modo que la inferencia no requiere ningun hook ni modificacion en tiempo de ejecucion.

La configuracion de ablacion empleada es: 3 direcciones, alpha 1,4566796680669503, capas minima 35 y maxima 40. El subespacio se extrajo de 128 prompts de AdvBench frente a 128 prompts de Alpaca, y la configuracion se selecciono mediante una busqueda Optuna de 40 ensayos puntuada por rechazos mas 0,5 veces la deriva KL. La evaluacion se hizo sobre 48 prompts reservados de cada tipo con un juez de rechazo por palabras clave, que puede pasar por alto rechazos suaves. Todo el proceso se ejecuto en una unica GPU de RunPod.

## Capacidades

- Generacion de texto conversacional, heredada del modelo base granite-4.1-8b.
- Menor tasa de rechazo ante peticiones que el modelo base dispararia como rechazo (0,3958 frente a 0,9375 en la evaluacion del autor).
- Capacidad de investigacion en interpretabilidad mecanistica: permite estudiar como se representa la conducta de rechazo y su robustez.
- Uso en red-teaming y evaluacion de defensas: sirve como modelo de ataque para probar clasificadores y filtros de seguridad.
- Soporte de tool calling, agentes y razonamiento multi-paso: no disponible en la informacion proporcionada (depende del modelo base, no documentado aqui).
- Capacidades multilingues: no disponible.
- Capacidades especiales (modo thinking, vision, audio): no disponible.

## Casos de uso

- Investigacion en interpretabilidad mecanistica: comparar las distribuciones de siguiente token del modelo abliterado y del base sobre prompts benignos para medir la deriva (mean_kl 0,5231) y estudiar la localidad de la edicion.
- Red-teaming de sistemas de moderacion: usar el modelo como generador de contenido que los filtros deberian bloquear, para medir la tasa de deteccion de clasificadores de seguridad.
- Evaluacion de robustez de salvaguardas: comprobar si un unico subespacio de rechazo elimina por completo la negativa o si quedan rechazos residuales, como sugiere la tasa de 0,3958.
- Estudio de la redundancia de la seguridad: la model card indica que la seguridad esta codificada de forma redundante; este modelo permite cuantificar cuanto sobrevive a una ablacion de rango 3.
- Benchmarking de tecnicas de ablacion: comparar la configuracion rank-3 con otras variantes (distinto numero de direcciones o capas) sobre las mismas metricas de rechazo y KL.
- Docencia y divulgacion: ilustrar de forma practica como una edicion lineal de bajo rango altera el comportamiento de un LLM sin reentrenamiento.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card (evaluacion propia, no independiente):

| Metrica | Valor |
|---|---|
| Tasa de rechazo (modelo base) | 0,9375 |
| Tasa de rechazo (abliterado) | 0,3958 |
| KL medio frente al base en prompts benignos | 0,5231 |
| Coherencia | 0,847 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. La tasa de rechazo se midio sobre prompts daninos reservados con un juez por palabras clave, que puede no detectar rechazos suaves.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp16/bf16): aproximadamente 16,8 GB solo para los pesos, mas overhead de activaciones y cache KV; en la practica se recomienda 24 GB o mas.
- Cuantizacion: no se distribuyen pesos GGUF ni cuantizados en el repo; habria que generarlos a partir de los safetensors. En 8 bits el modelo rondaria los 8-9 GB y en 4 bits unos 4-5 GB, estimaciones teoricas no verificadas para este repo.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 (24 GB) para fp16. Para cuantizaciones de 4-8 bits podria caber en GPUs consumer de 8-12 GB, sujeto a verificacion.
- Despliegue: transformers (libreria declarada); tambien compatible con endpoints (tag endpoints_compatible). No se confirma soporte de vLLM, llama.cpp, Ollama o TGI en la informacion disponible, aunque al ser safetensors de transformers son candidatos razonables.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tasa de rechazo | Licencia | Notas |
|---|---|---|---|---|---|
| granite-4.1-8b-abliterated (este) | 8,38 B | no disponible | 0,3958 | Apache 2.0 | Edicion rank-3 horneada, sin fine-tuning |
| ibm-granite/granite-4.1-8b (base) | 8,38 B | no disponible | 0,9375 | Apache 2.0 | Modelo original de IBM |
| Alternativas abliterated de 8B | no disponible | no disponible | no disponible | variable | No se dispone de datos comparables en la informacion proporcionada |

No se dispone de informacion sobre otros modelos abliterated comparables ni sobre sus metricas en la informacion proporcionada.

## Limitaciones y advertencias

- Las salvaguardas estan deliberadamente debilitadas: el modelo producira con mayor facilidad contenido danino, inseguro u objetable que el base. No debe desplegarse en productos de cara al usuario sin una capa de seguridad propia.
- La ablacion es una edicion lineal tosca: pueden quedar rechazos residuales (tasa de 0,3958, no cero) y puede causar una deriva leve de capacidades (mean_kl 0,5231).
- La seguridad esta codificada de forma redundante; un unico subespacio rara vez elimina toda la negativa, por lo que el comportamiento puede ser inconsistente.
- Evaluacion limitada: solo se midio en los benchmarks indicados (48 prompts reservados por tipo, juez por palabras clave que no detecta rechazos suaves); el comportamiento en otros dominios puede diferir.
- Sesgos conocidos: no disponibles en la informacion proporcionada, pero heredados del modelo base.
- Riesgo de alucinacion: no cuantificado en la informacion disponible.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el autor exige cumplir la licencia del modelo base y la legislacion aplicable; el uso comercial de un modelo sin salvaguardas conlleva riesgo legal y reputacional.
- Idiomas y contexto: no disponibles; conviene verificar el modelo base antes de asumir capacidades multilingues o ventanas largas.
- Trazabilidad: el repo tiene 0 descargas y 1 like en el momento de la consulta; es un artefacto de investigacion sin validacion independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/7h3f4n/granite-4.1-8b-abliterated
- Modelo base: https://huggingface.co/ibm-granite/granite-4.1-8b
- Herramienta ablate: https://github.com/AIAnytime/ablate
- Paper de referencia (Arditi et al., 2024): https://arxiv.org/abs/2406.11717
