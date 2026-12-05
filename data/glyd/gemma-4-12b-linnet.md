# glyd/gemma-4-12B-linnet

## Resumen

Gemma 4 12B · Glyd Linnet es una distribucion cuantizada del modelo Gemma 4 12B-it de Google DeepMind, publicada por el usuario glyd bajo licencia Apache 2.0. No se trata de un modelo entrenado desde cero, sino de una version comprimida del checkpoint oficial mediante el esquema de cuantizacion propietario de Glyd, denominado "linnet", que aplica codigos de 5 bits con una escala de 16 bits por cada grupo de 32 pesos, lo que resulta en aproximadamente 5,5 bits por peso. El objetivo es reducir los 23,8 GB del modelo original en bf16 hasta 7,7 GB en disco, facilitando su ejecucion en GPUs de consumo.

El modelo conserva la arquitectura densa del Gemma 4 12B-it original, con 8.198.171.633 parametros reales segun los safetensors del repositorio (a pesar de la denominacion "12B" del modelo base). Incluye ademas un modelo draft empaquetado en el directorio `draft/`, que habilita decodificacion especulativa para acelerar la generacion sin alterar la salida final. Es relevante ahora porque permite desplegar un modelo de la familia Gemma 4 en hardware consumer con un coste de almacenamiento y memoria significativamente menor que el checkpoint oficial.

La principal advertencia es que los pesos estan en un formato propietario de Glyd y solo funcionan con el motor Glyd (version 0.35.1 o superior), sobre Linux y GPUs NVIDIA de la serie RTX 30 o posteriores. No es compatible con Transformers, vLLM, llama.cpp ni Ollama. Para esos ecosistemas debe usarse el checkpoint original de Google.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (gemma4_unified), modelo base google/gemma-4-12B-it |
| Parametros totales | 8.198.171.633 (segun safetensors) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Linnet: codigos de 5 bits con escala de 16 bits por grupo de 32 pesos (~5,5 bits por peso) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Formato propietario de Glyd (no safetensors estandar para inferencia; solo motor Glyd) |

## Arquitectura y entrenamiento

El modelo subyacente es Gemma 4 12B-it, un transformer denso desarrollado por Google DeepMind. Esta distribucion no modifica la arquitectura ni reentrena el modelo: aplica una cuantizacion post-entrenamiento con perdida (lossy) sobre los pesos originales. El esquema linnet redondea cada peso al codigo de 5 bits mas cercano y lo multiplica por la escala de su grupo, empaquetando los resultados con la herramienta `glyd-engine pack ... --layout i5`. El resultado ocupa 7,7 GB en disco frente a los 23,8 GB del checkpoint en bf16.

La innovacion principal de esta distribucion es la inclusion de un modelo draft en el directorio `draft/` (el mismo que emplea glyd/gemma-4-12B-penguin), que permite decodificacion especulativa: el modelo pequeno propone tokens que el modelo grande verifica, acelerando la generacion sin cambiar la salida. El autor indica que las mediciones de velocidad y calidad en GPUs reales se anadiran cuando pasen su "release gate"; en el momento de redactar esta ficha no estan publicadas. No se dispone de informacion sobre el dataset de entrenamiento original ni sobre el proceso de alineacion (RLHF/DPO) del modelo base en la informacion proporcionada.

## Capacidades

- Generacion de texto y conversacion multi-turno, heredadas del modelo base Gemma 4 12B-it.
- Razonamiento y respuesta a instrucciones (variante -it, ajustada para instrucciones).
- Generacion de codigo y matematicas, en la medida en que lo soporte el modelo base.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Decodificacion especulativa mediante modelo draft incluido, que acelera la inferencia sin alterar la salida.
- Modalidad exclusivamente texto: el autor indica explicitamente que no hay entrada de imagen ni audio.

## Casos de uso

- Despliegue en estaciones de trabajo con GPU consumer: al ocupar 7,7 GB en disco y requerir menos memoria que el checkpoint bf16, permite ejecutar un modelo de la familia Gemma 4 en equipos con RTX 30 o superior sin infraestructura de centro de datos.
- Asistentes conversacionales locales: el modelo conserva el ajuste para instrucciones del Gemma 4 12B-it, por lo que puede gestionar dialogos multi-turno en entornos de escritorio o prototipos.
- Generacion de texto en pipelines de desarrollo: util para pruebas de integracion y evaluacion de prompts en local antes de escalar al modelo completo en la nube.
- Prototipado rapido de aplicaciones de IA: el formato compacto reduce el tiempo de descarga (frente a los 24 GB del original) y el espacio en disco, agilizando iteraciones.
- Inferencia acelerada por decodificacion especulativa: el modelo draft incluido permite obtener respuestas mas rapidas en tareas de generacion larga, manteniendo la misma salida que el modelo grande.
- Evaluacion comparativa de cuantizacion: util para investigadores que quieran medir el impacto de la cuantizacion de 5 bits frente al checkpoint oficial en sus propias tareas.
- Educacion y experimentacion: permite estudiar el comportamiento de un modelo Gemma 4 en hardware asequible, siempre dentro del ecosistema Glyd.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica que las mediciones de velocidad y calidad en GPUs reales se anadiran al repositorio cuando pasen su "release gate".

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el modelo ocupa 7,7 GB en disco en formato linnet, por lo que se espera un consumo de memoria del orden de esa cifra mas overhead del motor, aunque el autor no publica la cifra exacta.
- GPUs recomendadas: NVIDIA RTX 30 series o posteriores (requisito explicito del motor Glyd). No hay soporte para Mac ni AMD.
- Cabe en GPU consumer: si, en tarjetas NVIDIA RTX 30 o superior con memoria suficiente para los pesos comprimidos y el modelo draft.
- Opciones de despliegue: exclusivamente el motor Glyd (version 0.35.1 o superior) sobre Linux + NVIDIA. No es compatible con vLLM, llama.cpp, Ollama, TGI ni Transformers.
- Latencia y throughput: no disponibles; el autor no ha publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Compatibilidad |
|---|---|---|---|---|---|
| glyd/gemma-4-12B-linnet | 8.198.171.633 | no disponible | 5 bits (~5,5 bpw) | Apache 2.0 | Solo motor Glyd, Linux + NVIDIA |
| google/gemma-4-12B-it | 12B (nominal) | no disponible | bf16 original | Apache 2.0 | Transformers, vLLM, llama.cpp, etc. |
| glyd/gemma-4-12B-penguin | no disponible | no disponible | sin perdida (lossless) | Apache 2.0 | Solo motor Glyd |

La comparativa se limita a las variantes del mismo modelo base disponibles en la informacion proporcionada. No se dispone de datos de rendimiento para comparar con alternativas de otros fabricantes.

## Limitaciones y advertencias

- La cuantizacion linnet es con perdida: cada peso se redondea a un codigo de 5 bits, lo que puede degradar la calidad respecto al checkpoint original. El autor no publica metricas de esa degradacion.
- Formato propietario: los pesos solo funcionan con el motor Glyd. No se pueden cargar en Transformers, vLLM, llama.cpp, Ollama ni TGI.
- Plataforma restringida: solo Linux con GPUs NVIDIA RTX 30 o superior. Sin soporte para Mac ni AMD.
- Solo texto: no admite entrada de imagen ni audio.
- Idiomas soportados no documentados en la informacion disponible.
- Riesgo de alucinacion: inherente a los modelos de lenguaje; no se documentan mitigaciones especificas en esta distribucion.
- Sesgos: no se documentan sesgos conocidos en la informacion proporcionada; se heredan los del modelo base.
- Licencia Apache 2.0, que permite uso comercial, pero conviene verificar los terminos del modelo base de Google y del motor Glyd, que no se detallan en la informacion disponible.
- Madurez: el repositorio tiene 228 descargas y 0 likes, y el autor aun no ha publicado mediciones de calidad ni velocidad, por lo que su idoneidad para produccion no esta validada publicamente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/glyd/gemma-4-12B-linnet
- Modelo base: https://huggingface.co/google/gemma-4-12B-it
- Variante sin perdida del mismo autor: https://huggingface.co/glyd/gemma-4-12B-penguin
