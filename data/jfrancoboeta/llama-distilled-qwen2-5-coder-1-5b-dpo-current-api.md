# jfrancoboeta/Llama-distilled-Qwen2.5-Coder-1.5B-DPO-current-api

## Resumen

Llama-distilled-Qwen2.5-Coder-1.5B-DPO-current-api es un ajuste fino del modelo Qwen2.5-Coder-1.5B-Instruct desarrollado por jfrancoboeta en el marco del proyecto academico CS6120 "Outdated AI Code Checker". El modelo se ha entrenado con DPO (Direct Preference Optimization) y LoRA para que prefiera APIs actuales de librerias Python frente a variantes obsoletas o eliminadas, como `datetime.utcnow`, `time.clock`, `DataFrame.append`, `np.in1d`, `collections.Container` o `Thread.isDaemon`.

El problema que aborda es concreto: los asistentes de codigo tienden a reproducir patrones desactualizados presentes en el corpus de entrenamiento, lo que genera codigo que emite avisos de deprecacion o falla directamente en versiones recientes de las librerias. Este ajuste busca reducir esa tasa de respuestas obsoletas en un modelo pequeno (1.500 millones de parametros) que pueda desplegarse con recursos modestos.

El modelo conserva la arquitectura transformer decoder-only de Qwen2.5-Coder-1.5B-Instruct, con 1.543.714.304 parametros totales y licencia Apache 2.0. Es relevante por su enfoque de evaluacion: las preferencias se etiquetaron ejecutando cada respuesta contra tests reales en un sandbox con Python 3.13, pandas 3.1, numpy 2.5, scikit-learn 1.9 y torch 2.15, lo que aporta una senal de supervision basada en comportamiento verificable y no en juicio humano subjetivo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2) |
| Parametros totales | 1.543.714.304 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base Qwen2.5-Coder-1.5B-Instruct) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada (pesos publicados en safetensors; el modelo base admite cuantizaciones habituales de la familia Qwen2) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (modelo base Qwen); datos de entrenamiento generados con Llama 3.1, sujetos a Llama 3.1 Community License |
| Formato de pesos | safetensors (libreria transformers); adaptador LoRA publicado por separado |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-Coder-1.5B-Instruct, un transformer decoder-only de la familia Qwen2 con 1.500 millones de parametros. El ajuste se realizo con TRL `DPOTrainer` y LoRA con r=16, alpha=32, aplicado a todas las capas lineales, con beta 0.1, learning rate 5e-5, 2 epocas, batch efectivo de 16 y precision bf16. El entrenamiento completo requirio aproximadamente 15 minutos en una unica GPU RTX 5090 Laptop.

Los datos de preferencia se construyeron a partir de 39.000 respuestas generadas por Llama 3.1 8B Instruct (AWQ int4) a preguntas de AceCode, con prompts planos y prompts con "nudges" que orientan hacia una libreria concreta (pandas, datetime, etc.). Cada respuesta se ejecuto contra los tests de la pregunta en un sandbox con Python 3.13, pandas 3.1, numpy 2.5, scikit-learn 1.9 y torch 2.15, y se etiqueto como CURRENT (pasa sin avisos), OUTDATED (aviso de deprecacion o error de API eliminada) o BROKEN (descartada). Se filtraron las etiquetas OUTDATED basadas en errores de APIs inventadas (por ejemplo `Thread.result`) y se limito el peso de los pares con `utcnow` al 25%. El conjunto final contiene 779 pares (elegido = CURRENT, rechazado = OUTDATED, misma pregunta), divididos por pregunta en 625 de entrenamiento, 90 de validacion y 64 de test.

La innovacion principal no esta en la arquitectura, sino en el pipeline de generacion de preferencias: la senal de supervision proviene de la ejecucion real del codigo en un entorno con versiones modernas de las librerias, lo que permite distinguir de forma objetiva entre codigo actual y codigo obsoleto. La precision de recompensa en validacion paso de 0,54 a 0,97 y la perdida de validacion de 0,69 a 0,12.

## Capacidades

- Generacion de codigo Python con preferencia por APIs actuales frente a variantes deprecadas o eliminadas.
- Razonamiento sobre librerias del ecosistema cientifico y de datos: pandas, numpy, scikit-learn, torch, datetime, threading y collections.
- Generacion de texto conversacional en formato instruct, heredada del modelo base.
- Capacidad de responder a prompts con orientacion explicita hacia una libreria concreta ("nudges").
- No se documenta soporte de tool calling ni function calling en la informacion disponible.
- No se documenta soporte de agentes ni de razonamiento multi-paso explicito.
- No se documenta modo thinking, vision ni audio.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Revision automatizada de codigo Python en CI/CD: el modelo puede integrarse como paso de linting semantico que detecte llamadas a APIs deprecadas antes de que lleguen a produccion, aprovechando su preferencia entrenada por variantes actuales.
- Asistente de migracion de codigo legacy: util para sugerir reemplazos de funciones eliminadas (`time.clock`, `DataFrame.append`, `np.in1d`) al actualizar proyectos a versiones recientes de Python y de las librerias cientificas.
- Generacion de ejemplos y snippets en documentacion tecnica: al preferir APIs vigentes, reduce el riesgo de publicar ejemplos que emitan avisos de deprecacion en las versiones actuales de pandas, numpy o scikit-learn.
- Educacion y formacion en Python: sirve como tutor que muestra el uso actual de la biblioteca estandar y de librerias de datos, evitando ensenar patrones obsoletos a estudiantes.
- Preprocesamiento en pipelines de analisis de codigo: puede emplearse para normalizar respuestas generadas por modelos mayores antes de pasarlas por un verificador estatico o un sandbox de tests.
- Despliegue en entornos con recursos limitados: con 1.500 millones de parametros y pesos safetensors de 3,1 GB, es viable en GPUs de consumo y en entornos de inferencia ligeros, lo que permite incorporarlo a herramientas de desarrollo locales.
- Investigacion sobre alineamiento conductual: el par de modelos (base y ajustado) y el pipeline de etiquetado por sandbox ofrecen un caso de estudio reproducible para experimentos de DPO con recompensas verificables.

## Benchmarks y rendimiento

Evaluacion en generacion sobre 56 preguntas del split de test no vistas en entrenamiento (prompts planos mas 11 nudges, 2 muestras por prompt, mismas semillas para ambos modelos), etiquetadas por el sandbox:

| Metrica | Modelo base | Este modelo |
|---|---|---|
| Respuestas OUTDATED | 93 (7,2%) | 0 |
| Respuestas CURRENT (pasan tests) | 476 | 635 |
| Respuestas BROKEN | 775 | 709 |
| Prompts planos, CURRENT | 62 | 63 |

En un benchmark separado de correccion (el prompt nombra la API de reemplazo), los resultados se mantuvieron sin cambios en un 80% de codigo limpio. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16/fp16: aproximadamente 3,1 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica, entre 4 y 6 GB para contextos cortos.
- VRAM estimada en cuantizacion de 8 bits: alrededor de 1,6 GB de pesos; en 4 bits, en torno a 0,8-1 GB de pesos.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para bf16, como RTX 3060 Ti, RTX 4060, RTX 4070 o superiores; A100 y H100 no son necesarias para este tamano.
- Cabe en GPU de consumo: si, en modelos como RTX 3060 (12 GB), RTX 4060 Ti (16 GB), RTX 4070, RTX 4080, RTX 4090 y RTX 5090.
- Opciones de despliegue: transformers (referencia en la model card), text-generation-inference (el modelo incluye el tag `text-generation-inference` y `endpoints_compatible`), vLLM y llama.cpp/Ollama previa conversion a GGUF, aunque esta ultima no se documenta en la informacion disponible.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. El autor reporta que el entrenamiento del adaptador LoRA completo tardo unos 15 minutos en una RTX 5090 Laptop, dato que no equivale a throughput de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (Llama-distilled-Qwen2.5-Coder-1.5B-DPO-current-api) | 1.543.714.304 | no disponible | DPO sobre Qwen2.5-Coder-1.5B-Instruct para preferir APIs Python actuales | Apache 2.0 (con datos generados por Llama 3.1) | Hugging Face, 0 descargas |
| Qwen2.5-Coder-1.5B-Instruct (modelo base) | 1.500 millones | no disponible en la informacion proporcionada | Modelo instruct de codigo generalista | Apache 2.0 | Hugging Face, ampliamente utilizado |
| Qwen2.5-Coder-7B-Instruct | 7.000 millones | no disponible en la informacion proporcionada | Modelo instruct de codigo de mayor capacidad | Apache 2.0 | Hugging Face |
| DeepSeek-Coder-1.3B-Instruct | 1.300 millones | no disponible en la informacion proporcionada | Modelo instruct de codigo | Licencia propia de DeepSeek | Hugging Face |

La comparacion directa con alternativas en benchmarks estandar no esta disponible: el autor solo publica la evaluacion especifica de deprecaciones descrita en la seccion anterior. Frente al modelo base, la mejora medida es la eliminacion de respuestas OUTDATED en el conjunto de test (de 93 a 0) y un aumento de respuestas CURRENT (de 476 a 635), a costa de un ligero descenso de respuestas BROKEN (de 775 a 709).

## Limitaciones y advertencias

- El propio autor advierte que las preguntas de test son nuevas, pero las familias de APIs deprecadas y los prompts con nudge son los mismos que en entrenamiento: el modelo demuestra desaprendizaje de deprecaciones conocidas, no deteccion de deprecaciones nuevas.
- El conjunto de preferencias es pequeno (779 pares) y esta centrado en un numero limitado de librerias (pandas, numpy, scikit-learn, torch, datetime, threading, collections); la cobertura de otras librerias o ecosistemas es limitada.
- La evaluacion se realiza unicamente sobre Python 3.13 con versiones concretas de las librerias; el comportamiento en otras versiones no esta documentado.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad general ni de tasas de alucinacion en tareas ajenas al codigo.
- Sesgos conocidos: no documentados en la informacion proporcionada; al derivar de Qwen2.5-Coder y de datos generados por Llama 3.1, puede heredar sesgos de ambos.
- Restricciones de licencia: el modelo base es Apache 2.0, pero los datos de entrenamiento se generaron con Llama 3.1 y estan sujetos a la Llama 3.1 Community License; conviene revisar esa licencia antes de un uso comercial que dependa de los datos derivados.
- El modelo tiene 0 descargas y 0 likes en Hugging Face en el momento de la consulta, y fue creado en diciembre de 2026; no hay evidencia de uso en produccion ni de validacion independiente.
- No se documentan capacidades multilingues, de tool calling ni de agentes, por lo que no deberia asumirse su disponibilidad sin evaluacion previa.
- El ajuste DPO puede degradar capacidades generales del modelo base no relacionadas con la preferencia entrenada; no se han publicado evaluaciones de retencion de capacidades.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jfrancoboeta/Llama-distilled-Qwen2.5-Coder-1.5B-DPO-current-api
- Adaptador LoRA: https://huggingface.co/jfrancoboeta/Llama-distilled-Qwen2.5-Coder-1.5B-DPO-current-api-lora
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-1.5B-Instruct
- Repositorio del proyecto CS6120 "Outdated AI Code Checker": https://github.com/ScottBiggs2/NLP-Class-Project
