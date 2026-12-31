# DanhPhan/Llama-3.1-8B-HA-ASIDE-IH-128

## Resumen

Llama 3.1 8B HA-ASIDE IH-128 es un checkpoint intermedio de investigacion derivado de meta-llama/Llama-3.1-8B, publicado por el usuario DanhPhan en Hugging Face. Forma parte de un estudio controlado sobre codificacion de roles en la tarea de jerarquia de instrucciones (instruction hierarchy), en el que se comparan cuatro variantes entrenadas desde la misma base: HA-ASIDE con USER activado, HA-ASIDE con USER desactivado, ISE de cuatro roles y una variante vanilla de causal LM estandar.

El checkpoint corresponde al paso 128, fijado de forma identica en todas las ramas para garantizar reproducibilidad: epoca 2 de 3 sobre un subconjunto de entrenamiento de 1.024 ejemplos, con tamano de lote efectivo de 16 y tasa de aprendizaje de 1e-5. La perdida se calcula unicamente sobre los objetivos del asistente. El modelo base es un transformer de 8.000 millones de parametros con ventana de contexto de 131.072 tokens segun la configuracion de Llama 3.1, aunque la model card no lo detalla.

Su relevancia es acotada: no es un modelo listo para produccion, sino un artefacto de investigacion para estudiar si la codificacion explicita de roles mejora el cumplimiento de la jerarquia de instrucciones frente a un fine-tuning convencional. La rama HA-ASIDE requiere un wrapper consciente del rol que aplique rotaciones especificas a los embeddings de entrada, y la rama ISE necesita un fichero adicional de embeddings de segmento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal decoder-only (base Llama 3.1 8B); variantes HA-ASIDE con rotaciones de embeddings por rol e ISE con embeddings de segmento aprendidos |
| Parametros totales | 8.000 millones (heredados de Llama 3.1 8B; no detallado en la model card) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la model card (la base Llama 3.1 8B soporta 131.072 tokens) |
| Tipos de cuantizacion | No disponible; el repo distribuye pesos en safetensors de precision completa o media |
| Idiomas soportados | No disponibles |
| Licencia | llama3.1 (Llama 3.1 Community License) |
| Formato de pesos | safetensors (tamano del repo: 16,1 GB) |

## Arquitectura y entrenamiento

El modelo parte de Llama 3.1 8B, un transformer decoder-only causal con atencion por grupos y normalizacion RMSNorm, y anade mecanismos especificos de codificacion de roles segun la rama. En la rama HA-ASIDE USER ON se aplican rotaciones de angulo pi/8 a los embeddings de USER y pi/2 a los de DATA; en HA-ASIDE USER OFF el angulo de USER es 0 y el de DATA sigue siendo pi/2. La rama ISE emplea embeddings de segmento aprendidos para cuatro roles, almacenados en segment_embeddings.pt, y los tokens de salida se generan con el segmento de asistente. La rama vanilla es un causal LM estandar sin estos mecanismos.

El entrenamiento se realizo sobre un subconjunto de 1.024 ejemplos durante 3 epocas, y este checkpoint corresponde al paso 128 (epoca 2 de 3), con lote efectivo de 16 y tasa de aprendizaje de 1e-5. La funcion de perdida cubre solo los objetivos del asistente. El autore indica que RGAG esta deshabilitado en esta exportacion. No se publican detalles sobre la composicion del dataset de entrenamiento, ni sobre el uso de RLHF o DPO, ni sobre el numero total de tokens vistos; la model card explicita que no se incluye ni el corpus de entrenamiento ni el estado del optimizador.

## Capacidades

- Generacion de texto autoregresiva heredada de Llama 3.1 8B.
- Seguimiento de jerarquia de instrucciones (instruction hierarchy): el objetivo declarado del experimento es evaluar la capacidad de distinguir y priorizar instrucciones de distintos roles (sistema, usuario, datos).
- Razonamiento y generacion de codigo en la medida en que lo soporta la base Llama 3.1 8B, sin ajuste especifico documentado para estas tareas.
- Capacidades multilingues: no documentadas de forma especifica para este checkpoint; se heredan las de la base.
- No se documenta soporte de tool calling, function calling, agentes, modo thinking, vision ni audio en la model card.
- Mecanismos de rol activables solo mediante wrapper: las rotaciones HA-ASIDE o los embeddings de segmento ISE no funcionan si se carga unicamente la red base.

## Casos de uso

- Investigacion academica sobre jerarquia de instrucciones: el checkpoint permite comparar ramas experimentales (HA-ASIDE USER ON/OFF, ISE, vanilla) en igualdad de condiciones de paso, epoca y lote, para medir el efecto de la codificacion de roles en el cumplimiento de instrucciones.
- Reproduccion de experimentos: al fijar el paso 128 en todas las ramas y publicar SHA256SUMS, el checkpoint se puede usar para verificar resultados de estudios previos sobre competicion entre instrucciones.
- Evaluacion de mecanismos de seguridad frente a inyeccion de prompts: permite medir la tasa con la que instrucciones incrustadas en datos (rol DATA) son ignoradas cuando entran en conflicto con instrucciones del usuario o sistema.
- Desarrollo de wrappers de inferencia conscientes del rol: sirve como banco de pruebas para implementar y depurar el tratamiento de rotaciones HA-ASIDE o segment embeddings ISE antes de aplicarlo a modelos mayores.
- Analisis de utilidad frente a cumplimiento: la model card recomienda evaluar por separado la utilidad de la tarea y el cumplimiento de instrucciones, por lo que el checkpoint encaja en pipelines de evaluacion dual en entornos de investigacion.
- Estudio de degradacion de capacidades tras fine-tuning parcial: con solo 1.024 ejemplos y 128 pasos, permite medir cuanto se degradan habilidades generales de Llama 3.1 8B al optimizar una tarea especifica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo ocupa 16,1 GB en safetensors, lo que corresponde a pesos en bf16/fp16 para 8.000 millones de parametros. Con cuantizacion a int8 se estiman unos 8-9 GB, y con int4 unos 5-6 GB, aunque el autor no publica copias cuantizadas.
- GPU recomendadas: A100 40 GB, H100 o L40S para la precision original de forma holgada; una RTX 4090 de 24 GB es suficiente para cargar los pesos en bf16 sin cuantizar, descontando memoria para cache KV y activaciones.
- Cabe en GPU consumer: si, en tarjetas con 16 GB o mas (RTX 4080, RTX 4090, RTX 3090) en bf16, o en GPU de 8 GB con cuantizacion int4/int8 si se generan pesos GGUF o AWQ.
- Opciones de despliegue: vLLM o TGI para la rama vanilla; la rama HA-ASIDE requiere un wrapper personalizado que aplique las rotaciones a los embeddings de entrada y no es compatible de serie con servidores estandar; la rama ISE necesita cargar segment_embeddings.pt en CPU con torch.load(weights_only=True). Para cuantizacion y pruebas locales, llama.cpp u Ollama solo serian aplicables tras convertir la rama vanilla.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Objetivo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama 3.1 8B HA-ASIDE IH-128 (este) | 8.000 M | No disponible en la model card (base: 131.072) | Checkpoint de investigacion sobre jerarquia de instrucciones | llama3.1 | Hugging Face, 0 descargas, 1 like |
| meta-llama/Llama-3.1-8B | 8.000 M | 131.072 tokens | Modelo general de proposito general | llama3.1 | Hugging Face, ampliamente usado |
| Llama 3.1 8B HA-ASIDE USER ON | 8.000 M | No disponible | Misma tarea, con rotacion USER pi/8 activada | llama3.1 | Misma organizacion, rama del estudio |
| Llama 3.1 8B vanilla IH-128 | 8.000 M | No disponible | Rama de control del mismo estudio | llama3.1 | Misma organizacion, rama del estudio |

Las tres ramas adicionales pertenecen al mismo estudio controlado y comparten paso, epoca y lote, por lo que son las comparaciones naturales; no se dispone de datos de otros modelos de instruction hierarchy con los que contrastar resultados numericos.

## Limitaciones y advertencias

- Checkpoint intermedio y de investigacion: corresponde al paso 128 de un estudio y no esta pensado para despliegue en produccion.
- Diferencias inciertas: el autor advierte que las cohortes de desarrollo son pequenas y que las diferencias observadas entre ramas son inciertas.
- Requiere infraestructura especifica: HA-ASIDE solo funciona con un wrapper consciente del rol que aplique las rotaciones; ISE necesita segment_embeddings.pt y el orden de roles definido en architecture.json. Cargar solo la red base omite los mecanismos y produce resultados incorrectos.
- RGAG esta deshabilitado en esta exportacion, lo que limita el alcance de la comparacion experimental.
- Sin corpus de entrenamiento ni estado del optimizador publicados, por lo que no es posible reproducir el entrenamiento completo desde este repositorio.
- No hay informacion sobre sesgos, tasas de alucinacion ni evaluacion multilingue especifica para este checkpoint.
- Restricciones de licencia: se rige por la Llama 3.1 Community License y la Acceptable Use Policy de Meta; implican condiciones y obligaciones especificas para uso comercial, por lo que conviene revisar el texto de licencia y la politica de uso aceptable antes de cualquier despliegue.
- La model card recomienda evaluar de forma separada la utilidad de la tarea y el cumplimiento de instrucciones antes de cualquier aplicacion practica.
- No hay pipeline declarado ni descargas registradas, lo que refleja que es un artefacto recien subido y sin validacion comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/DanhPhan/Llama-3.1-8B-HA-ASIDE-IH-128
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B
- Licencia incluida en el repo: LICENSE (referenciado en la model card)
- Aviso incluido en el repo: Notice (referenciado en la model card)
- Politica de uso aceptable de Llama 3.1: https://llama.meta.com/llama3_1/use-policy
