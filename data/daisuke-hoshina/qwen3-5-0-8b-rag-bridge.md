# daisuke-hoshina/qwen3.5-0.8b-rag-bridge

## Resumen

qwen3.5-0.8b-rag-bridge es un ajuste fino mediante LoRA del modelo base Qwen/Qwen3.5-0.8B, desarrollado por el usuario daisuke-hoshina en el contexto del curso de LLM del laboratorio Matsuo-Iwasawa de la Universidad de Tokio (edicion 2026). El modelo no es un asistente conversacional general, sino un componente especializado dentro de una arquitectura de generacion aumentada por recuperacion (RAG) de dos etapas: recibe una pregunta y los cinco resultados de busqueda mas relevantes, y devuelve en formato JSON el titulo del articulo que conviene recuperar a continuacion.

La relevancia de este modelo es acotada pero clara: demuestra como un modelo de menos de 900 millones de parametros puede actuar como "puente" entre dos rondas de recuperacion, seleccionando la siguiente entidad a consultar en preguntas encadenadas (multi-hop). Su salida estrictamente estructurada (`{"title": "<nombre del articulo>"}`) lo hace facilmente integrable en pipelines de recuperacion iterativa sin necesidad de parseo complejo.

Con 873.438.784 parametros reales en safetensors, licencia Apache 2.0 y una estructura, config, tokenizer y chat template identicos al modelo base, se trata de un artefacto de investigacion orientado a un cometido muy concreto, no de un modelo de proposito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de Qwen/Qwen3.5-0.8B; no se detalla en la model card) |
| Parametros totales | 873.438.784 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (heredada del modelo base, no confirmada) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se documentan cuantizaciones GGUF/AWQ) |
| Idiomas soportados | no disponible en la model card; el entrenamiento y los datos son en japones |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |
| Modelo base | Qwen/Qwen3.5-0.8B (revision 2fc06364715b967f1860aea9cf38778875588b17) |
| Metodo de ajuste | LoRA fusionado en los pesos originales (r=16, alpha=32) |
| Tamano del repo | 8.7 GB |

## Arquitectura y entrenamiento

El modelo conserva integramente la arquitectura, configuracion, tokenizer y chat template de Qwen/Qwen3.5-0.8B. El ajuste se realizo con LoRA de rango 16 y alpha 32, tasa de aprendizaje 1e-4, batch efectivo de 8 y 750 pasos de actualizacion, con la perdida calculada unicamente sobre la porcion de salida. Posteriormente, el delta de LoRA se fusiono (sumandolo) en los pesos originales, por lo que el resultado es un checkpoint denso de aproximadamente 873 millones de parametros, sin adaptadores separados.

El conjunto de entrenamiento consta de 1.801 ejemplos (mas 242 de validacion excluidos), ampliados a 2.005 mediante un sobremuestreo de 5x de un subconjunto. Se compone de tres fuentes: 977 preguntas de dos etapas generadas mecanicamente a partir de chunks de Wikipedia japonesa distribuidos por la organizacion del curso; 773 preguntas de dos etapas construidas seleccionando pares de articulos donde el cuerpo de uno menciona al otro y encadenando preguntas generadas por un modelo escritor de preguntas propio (Qwen3.5-0.8B ajustado con JSQuAD y JaQuAD); y 51 preguntas de dos etapas derivadas de JEMHopQA. Cada ejemplo incluye los cinco resultados de busqueda de mayor rango y una lista de candidatos a articulo, y la salida objetivo es el articulo correcto.

## Capacidades

- Seleccion de la siguiente entidad a recuperar en preguntas de dos etapas (multi-hop) sobre Wikipedia japonesa.
- Generacion de salida JSON estricta con la clave `title` y el nombre del articulo candidato.
- Lectura conjunta de una pregunta y cinco fragmentos de documento para desambiguar entre candidatos.
- Razonamiento de encadenamiento: identificar que articulo intermedio permite responder la pregunta final.
- Especializacion en japones para la tarea descrita; no se documentan capacidades multilingues generales.
- No se documentan capacidades de tool calling, agentes genericos, vision, audio, codigo ni modo de razonamiento extendido.

## Casos de uso

- Pipelines RAG multi-hop en japones: el modelo se inserta como paso intermedio entre la primera y la segunda ronda de recuperacion, tomando los cinco resultados iniciales y devolviendo el titulo del articulo a consultar despues. Es adecuado porque su salida es JSON parseable y su tarea esta acotada a la seleccion de entidad.
- Desambiguacion de entidades en busqueda documental: cuando una pregunta menciona una entidad ambigua y los fragmentos recuperados apuntan a varias posibles, el modelo elige el articulo candidato coherente con la pregunta.
- Enrutamiento de consultas en bases de conocimiento estructuradas como Wikipedia: el titulo devuelto se usa como clave de busqueda directa, reduciendo la necesidad de reindexar o de reformular la pregunta.
- Evaluacion de sistemas de recuperacion: sirve como componente reproducible para medir la calidad del salto entre etapas en experimentos academicos de RAG.
- Prototipado de bajo coste: al tener menos de 1.000 millones de parametros, puede desplegarse en hardware modesto para experimentar con estrategias de recuperacion iterativa antes de escalar a modelos mayores.
- Educacion e investigacion: util como ejemplo didactico de ajuste LoRA orientado a una tarea estrecha y de construccion de datasets sinteticos de dos etapas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: en torno a 1,7-1,8 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica, unos 3-4 GB en funcion de la longitud de contexto.
- VRAM estimada en cuantizacion de 8 bits: aproximadamente 0,9-1 GB de pesos; en 4 bits, alrededor de 0,5 GB.
- GPU recomendadas: cualquier GPU consumer moderna con 8 GB o mas (RTX 3060, 4060, 4070, 4090) es suficiente; tambien cabe en GPUs de datacenter como A100 o H100, aunque sobredimensionadas para este tamano.
- Cabe en GPU consumer: si, practicamente en cualquier GPU con 6-8 GB de VRAM, incluso en CPU con llama.cpp si se generan cuantizaciones GGUF (no publicadas por el autor).
- Opciones de despliegue: transformers con safetensors; vLLM o TGI para servir en produccion; llama.cpp u Ollama requeririan conversion a GGUF, no documentada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qwen3.5-0.8b-rag-bridge | 873 M | no disponible | Seleccion de entidad en RAG de dos etapas (japones) | Apache 2.0 | Hugging Face |
| Qwen/Qwen3.5-0.8B (base) | ~0,8 B | no disponible | Proposito general | Apache 2.0 (segun base) | Hugging Face |
| Modelos de reranking multilingues (p. ej. familia BGE-reranker) | variable | variable | Reordenacion de pasajes | variable | Hugging Face |

La comparacion con el modelo base es la mas directa: comparten arquitectura y tamano, pero el ajuste restringe drasticamente el rango de tareas a cambio de una salida estructurada fiable en el dominio de preguntas encadenadas en japones. Frente a rerankers genericos, este modelo no reordena pasajes sino que selecciona un titulo de articulo candidato, una operacion distinta.

## Limitaciones y advertencias

- Modelo de tarea unica: fuera del escenario de seleccion de articulo en preguntas de dos etapas, su comportamiento no esta garantizado ni documentado.
- Entrenado exclusivamente con datos en japones; no se declaran capacidades en castellano ni en otros idiomas.
- Riesgo de alucinacion: puede devolver un titulo que no figure entre los candidatos proporcionados; el pipeline consumidor deberia validar la salida contra la lista de candidatos.
- Dependencia fuerte del formato de entrada: espera cinco resultados de busqueda y una lista de candidatos en el formato de entrenamiento; variaciones en el prompt pueden degradar el rendimiento.
- Dataset pequeno (1.801 ejemplos, ampliado a 2.005) y generado en gran parte de forma sintetica o mecanica, lo que puede introducir sesgos hacia los patrones de Wikipedia japonesa distribuida en el curso.
- No se documentan limitaciones de contexto, cuantizaciones oficiales ni resultados de evaluacion publicos; conviene validar en el dominio propio antes de produccion.
- La licencia Apache 2.0 permite uso comercial, pero las obligaciones de atribucion de los datos de entrenamiento (Wikipedia CC BY-SA 4.0, JSQuAD CC BY-SA 4.0, JaQuAD CC BY-SA 3.0, JEMHopQA CC BY-SA 4.0) deben revisarse si se redistribuye el modelo o derivados.
- Sin likes ni documentacion adicional en el repositorio; el soporte de la comunidad es practicamente nulo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/daisuke-hoshina/qwen3.5-0.8b-rag-bridge
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Wikipedia japonesa (CC BY-SA 4.0): https://creativecommons.org/licenses/by-sa/4.0/
- JSQuAD (JGLUE, Yahoo Japan): https://github.com/yahoojapan/JGLUE
- JaQuAD (SkelterLabs): https://github.com/SkelterLabsInc/JaQuAD
- JEMHopQA (Ishii et al.): https://github.com/aiishii/JEMHopQA
