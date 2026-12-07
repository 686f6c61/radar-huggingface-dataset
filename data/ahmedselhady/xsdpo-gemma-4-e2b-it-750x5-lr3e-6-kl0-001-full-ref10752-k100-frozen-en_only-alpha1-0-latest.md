# ahmedselhady/XSDPO-Gemma-4-E2B-it-750x5-lr3e-6-kl0.001-full-ref10752-k100-frozen-en_only-alpha1.0-latest

## Resumen

XSDPO-Gemma-4-E2B-it es un checkpoint de ajuste fino publicado por el usuario ahmedselhady sobre el modelo base google/gemma-4-E2B-it. Se trata de un experimento de entrenamiento con SDPO (una variante de optimizacion por preferencias, presumiblemente "Self-Distillation Preference Optimization" o similar, aunque el autor no lo desarrolla en la model card) con destilacion top-k de 100, learning rate de 3e-6, coeficiente KL de 0.001, referencia de 10752 y un horizonte de 750 pasos con 5 repeticiones. El snapshot corresponde al paso de entrenamiento 125 y debe cargarse con `revision="step-125"`.

El modelo hereda la modalidad image-text-to-text del Gemma 4 E2B-it, es decir, es multimodal entrada (imagen y texto) y salida texto, con arquitectura transformer propia de la familia Gemma 4. Los pesos suman 5.506.950.723 parametros segun los safetensors del repositorio, lo que sugiere que el sufijo "E2B" no implica 2.000 millones de parametros efectivos en el fichero publicado, sino una denominacion comercial de la variante (posiblemente con parametros embebidos o de vision incluidos en el conteo). El repositorio ocupa 11,0 GB.

La relevancia de esta ficha es limitada: se trata de un checkpoint de investigacion con cero descargas y cero likes en el momento de la consulta, sin model card sustantiva, sin licencia declarada y sin idiomas especificados. Resulta util unicamente como referencia para quienes sigan experimentos de SDPO sobre Gemma 4 o quieran reproducir el paso 125 de este entrenamiento concreto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), familia Gemma 4 |
| Parametros totales | 5.506.950.723 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (repo en safetensors; no se publican GGUF ni cuantizaciones) |
| Idiomas soportados | no disponibles (el nombre del checkpoint sugiere "en_only", es decir, solo ingles) |
| Licencia | no disponible |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de google/gemma-4-E2B-it, un transformer multimodal de la familia Gemma 4 que acepta imagen y texto como entrada y genera texto. El checkpoint publicado no documenta cambios arquitectonicos respecto al base; se trata de un ajuste fino de los pesos completos ("full") segun el nombre del repositorio, con referencia congelada ("frozen") y un coeficiente KL de 0.001 frente a una referencia de 10752 (probablemente el numero de pasos o muestras de referencia del esquema SDPO).

Los hiperparametros visibles en el nombre del checkpoint son: 750 pasos con 5 repeticiones (750x5), learning rate 3e-6, KL 0.001, destilacion top-k 100, alpha 1.0 y entrenamiento solo en ingles ("en_only"). No se especifica el volumen de tokens de entrenamiento, la composicion del dataset, ni si hubo RLHF, DPO o una variante SDPO concreta mas alla de lo que sugiere el nombre. Tampoco se documentan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal. Toda esta informacion debe considerarse no disponible.

## Capacidades

- Generacion de texto conversacional, heredada del modelo base Gemma 4 E2B-it.
- Entrada multimodal imagen-texto: acepta imagenes junto con instrucciones textuales (pipeline image-text-to-text).
- Razonamiento y respuesta a instrucciones propias de un modelo "it" (instruction-tuned).
- Capacidades de codigo y matematicas: no verificadas en este checkpoint; dependen del base y del ajuste, sin datos publicados.
- Tool calling / function calling: no documentado en la model card; no disponible.
- Soporte de agentes y razonamiento multi-paso: no documentado; no disponible.
- Capacidades multilingues: el nombre del checkpoint indica "en_only", por lo que el ajuste se realizo solo en ingles; el comportamiento en castellano no esta verificado.
- Modo "thinking" u otras capacidades especiales: no documentado; no disponible.

## Casos de uso

- Reproduccion de experimentos SDPO: cargar el snapshot con `revision="step-125"` para comparar el efecto del ajuste frente al Gemma 4 E2B-it original en tareas de preferencia o alineamiento. Es el uso principal dada la naturaleza de checkpoint de investigacion.
- Evaluacion de destilacion top-k: utilizar el modelo para medir como afecta la destilacion con k=100 y KL 0.001 a la calidad de las respuestas en tareas de instruccion en ingles.
- Analisis de deriva respecto al base: comparar salidas del checkpoint y del base google/gemma-4-E2B-it en un conjunto fijo de prompts para cuantificar cambios de comportamiento introducidos por el ajuste.
- Investigacion sobre alineamiento multimodal: al conservar la entrada image-text-to-text, permite estudiar como un ajuste de preferencias afecta a la descripcion de imagenes y al razonamiento visual en ingles.
- Baseline para nuevos checkpoints de la misma serie: sirve como punto de referencia (paso 125 de 750x5) para comparar pasos posteriores del mismo entrenamiento.
- Docencia y formacion: ejemplo practico de como se nombra y publica un checkpoint intermedio en Hugging Face con `revision`, util para explicar flujos de experimentacion con transformers.

No se recomienda su uso en produccion: no hay licencia declarada, no hay benchmarks y el ajuste esta limitado a ingles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 5.506.950.723 parametros en safetensors (aproximadamente 11 GB en fp16/bf16), se necesitan del orden de 11-13 GB de VRAM solo para los pesos, mas overhead de activaciones y cache KV; en la practica, 16-24 GB de VRAM para inferencia comoda en precision media.
- GPU recomendadas: A100 (40/80 GB), H100, L40S o RTX 4090 (24 GB) para fp16; RTX 3090 (24 GB) tambien es viable con cuidado de memoria.
- Cabe en GPU consumer: si, en RTX 4090/3090 con 24 GB en bf16; en GPUs de 16 GB requeriria cuantizacion, que no se publica en el repo.
- Opciones de despliegue: transformers (libreria declarada) y, previsiblemente, vLLM o TGI si el modelo base es compatible; llama.cpp/Ollama requeririan conversion a GGUF, no disponible.
- Latencia y throughput estimados: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| XSDPO-Gemma-4-E2B-it (este) | 5.506.950.723 | no disponible | image-text-to-text | no disponible | Hugging Face, 0 descargas |
| google/gemma-4-E2B-it (base) | no disponible en esta ficha | no disponible | image-text-to-text | la del modelo base (consultar su card) | Hugging Face, modelo oficial |
| Otros checkpoints SDPO de la misma serie | no disponible | no disponible | image-text-to-text | no disponible | no disponible |

La comparativa con alternativas de la misma categoria no puede completarse con datos verificados: no se dispone de benchmarks ni de especificaciones del base en la informacion proporcionada. La unica comparacion solida es frente al modelo base, del que este checkpoint es un ajuste fino.

## Limitaciones y advertencias

- Sin licencia declarada: no se puede asumir uso comercial permitido; hay que consultar la licencia del modelo base google/gemma-4-E2B-it y la del autor del checkpoint.
- Entrenamiento solo en ingles ("en_only"): el rendimiento en castellano no esta verificado y probablemente sea inferior al del base en tareas multilingues.
- Sin benchmarks ni evaluaciones publicadas: no hay evidencia de mejora frente al base; el checkpoint podria degradar capacidades por sobreajuste al objetivo SDPO.
- Riesgo de alucinacion: inherente a los modelos generativos; sin datos de evaluacion no se puede acotar.
- Sesgos: no documentados; se heredan los del modelo base y los del dataset de ajuste, que no se especifica.
- Checkpoint intermedio (paso 125 de 750x5): no es un modelo final; puede presentar inestabilidad o comportamiento incompleto.
- Repositorio con 0 descargas y 0 likes: sin validacion por parte de la comunidad; tratar como experimental.
- Requiere cargarse con `revision="step-125"`; cargar la revision por defecto podria dar un estado distinto al documentado.
- No se publican cuantizaciones (GGUF, AWQ, GPTQ): el despliegue en hardware limitado requiere conversion propia.

## Enlaces

- Hugging Face: https://huggingface.co/ahmedselhady/XSDPO-Gemma-4-E2B-it-750x5-lr3e-6-kl0.001-full-ref10752-k100-frozen-en_only-alpha1.0-latest
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- No se han encontrado en la busqueda web papers, blogs, repositorios ni demos adicionales asociados a este checkpoint.
