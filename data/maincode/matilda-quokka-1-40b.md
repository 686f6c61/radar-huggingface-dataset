# Maincode/Matilda-Quokka-1-40B

## Resumen

Matilda Quokka 1 es un modelo de lenguaje de 39.100 millones de parametros desarrollado por Maincode, publicado en Hugging Face bajo licencia Apache 2.0. Se trata de un transformer denso de 96 capas y 5120 dimensiones ocultas, con una longitud de contexto de 262.144 tokens y pesos en bfloat16 (78,3 GB). Su rasgo diferencial es que no se ha preentrenado desde cero, sino que es un "retrofit transformer": se ha construido ensamblando las capas frontales de un modelo Qwen de 27B con las capas traseras de otro, unidas mediante una nueva capa Relay.

El modelo esta orientado a razonamiento, matematicas, generacion de codigo y uso de herramientas, con modo de pensamiento activado por defecto y controlable mediante el parametro `reasoning_effort` (valores `low`, `medium` y `xhigh`). Segun la model card, resuelve el 71,2 % de SWE-bench Verified y obtiene una media de 88,1 en 24 benchmarks ejecutados en un mismo arnes de evaluacion.

Su relevancia actual reside en el enfoque de construccion: el modelo base se entreno en unas 8.800 GPU-horas sobre AMD Instinct MI355X, lo que el autor estima entre 240 y 580 veces menos que preentrenar la misma arquitectura desde cero. Ademas, el coste de inferencia por token es aproximadamente 1,48 veces el de un modelo de 27B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso causal con capa Relay y atencion hibrida (Gated DeltaNet y Gated Attention) |
| Parametros totales | 39,10B (39.098.816.256) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | No disponible (pesos publicados en bfloat16) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato Hugging Face Transformers, requiere `trust_remote_code=True`) |

Datos adicionales de configuracion: dimension oculta de 5120, 96 capas, vocabulario de 248.320 tokens (con padding), layout oculto de 24 bloques del tipo 3 x (Gated DeltaNet -> FFN) seguidos de 1 x (Gated Attention -> FFN). Tamano del repositorio en el Hub: 122,0 GB.

## Arquitectura y entrenamiento

Matilda Quokka 1 es un transformer causal de solo texto. Su arquitectura combina capas de atencion lineal del tipo Gated DeltaNet con capas de atencion clasica (Gated Attention) en una proporcion de 3 a 1 dentro de cada bloque, lo que reduce el coste de atencion en contextos largos. La innovacion estructural principal es la capa Relay, situada entre la parte frontal y la parte trasera del modelo: toma el estado oculto de la parte frontal y lo proyecta al espacio que espera la parte trasera, permitiendo que dos conjuntos de capas ya entrenados funcionen como un unico modelo.

El entrenamiento se organizo en cuatro fases: primero se ajusto la capa Relay para acoplar ambas partes; despues se realizo preentrenamiento continuado (midtraining) para fusionar el modelo; a continuacion, ajuste supervisado con trazas de razonamiento verificadas; y finalmente aprendizaje por refuerzo con recompensas de verificadores sobre tareas reales, incluyendo codigo agentico en sandbox. Las dos primeras fases consumieron unas 8.800 GPU-horas en AMD Instinct MI355X. No se especifica el numero de tokens de entrenamiento ni la composicion del dataset.

## Capacidades

- Generacion de texto y razonamiento multi-paso con modo de pensamiento activado por defecto.
- Control del esfuerzo de razonamiento por peticion mediante `reasoning_effort` (`low`, `medium`, `xhigh`) y posibilidad de desactivar el pensamiento.
- Matematicas de competicion y resolucion de problemas cuantitativos (AIME, HMMT, MATH-500, MGSM, TheoremQA).
- Generacion y edicion de codigo, incluyendo tareas de ingenieria de software sobre repositorios reales.
- Uso de herramientas y function calling (BFCL, CRUXEval).
- Trabajo agentico en terminal y sandbox: edita y ejecuta codigo en tareas de varios pasos.
- Contexto largo de 262.144 tokens, adecuado para repositorios y documentos extensos.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Vision y audio: no disponibles (modelo de solo texto).

## Casos de uso

- Atencion al cliente automatizada: con 262.144 tokens de contexto puede mantener conversaciones multi-turno con historial extenso y documentacion de producto adjunta, y el control de `reasoning_effort` permite rebajar la latencia en consultas simples.
- Generacion de codigo en produccion: su rendimiento en HumanEval+ (92,7), LiveCodeBench (93,3) y CRUXEval (98,8) lo hace apto para integrarse en pipelines de CI/CD como generador de parches y tests, con tool calling para consultar el repositorio.
- Agentes de ingenieria de software: con un 71,2 % en SWE-bench Verified y 62,9 % en SWE-bench Pro, puede resolver incidencias sobre repositorios reales editando y ejecutando codigo en un sandbox.
- Automatizacion de terminal y tareas DevOps: su 71,2 % en Terminal-Bench 2.1 con un presupuesto de 300.000 tokens de salida lo hace adecuado para agentes que operan en entornos de linea de comandos.
- Tutoria y resolucion de problemas matematicos: con medias de 93,8 en el bloque de matematicas (AIME 2025: 96,7; HMMT 2025: 98,3) sirve para asistencia educativa con explicaciones paso a paso.
- Analisis de documentacion tecnica extensa: el contexto de 262.144 tokens permite cargar manuales, normativas o bases de codigo completas y hacer preguntas sobre ellas sin troceado.
- Evaluacion cientifica asistida: GPQA Diamond de 89,0 y SciBench de 85,3 lo hacen util para responder preguntas tecnicas de dominio cientifico con verificacion posterior.

## Benchmarks y rendimiento

Resultados publicados por el autor, ejecutados en un mismo arnes con temperatura 1,0, top-p 0,95, top-k 20, pensamiento activado, hasta 64.000 tokens de salida y extraccion estricta de respuesta sin juez LLM. Porcentajes, mayor es mejor.

| Benchmark | Matilda Quokka 1 | Qwen3.8-27B | Qwen3.6-27B | Qwen3.5-397B | Qwen3.5-122B | GLM-4.7 |
|---|---|---|---|---|---|---|
| Media matematicas (5) | 93,8 | 91,2 | 91,1 | 84,8 | 90,2 | 91,4 |
| AIME 2025 | 96,7 | 92,9 | 92,9 | 72,1 | 92,1 | 92,1 |
| HMMT 2025 | 98,3 | 89,6 | 89,2 | 78,8 | 86,7 | 92,9 |
| MATH-500 | 96,0 | 97,4 | 97,6 | 95,0 | 96,8 | 97,0 |
| MGSM | 93,7 | 92,5 | 92,3 | 92,7 | 92,3 | 92,5 |
| TheoremQA | 84,1 | 83,5 | 83,4 | 85,5 | 83,3 | 82,5 |
| Media codigo y herramientas (5) | 90,7 | 89,3 | 88,8 | 89,8 | 85,5 | 89,6 |
| BFCL | 85,8 | 80,6 | 84,7 | 85,0 | 84,6 | 85,2 |
| CRUXEval | 98,8 | 97,6 | 92,8 | 95,7 | 84,5 | 94,6 |
| HumanEval+ | 92,7 | 95,7 | 95,7 | 95,1 | 93,9 | 94,5 |
| LiveCodeBench | 93,3 | 89,2 | 88,4 | 90,7 | 87,3 | 90,0 |
| MBPP+ | 82,8 | 83,6 | 82,3 | 82,5 | 77,0 | 83,9 |
| Media ciencia y conocimiento (5) | 82,1 | 81,6 | 80,5 | 84,2 | 81,6 | 78,6 |
| GPQA Diamond | 89,0 | 88,9 | 84,3 | 86,5 | 85,6 | 82,3 |
| SciBench | 85,3 | 86,0 | 85,2 | 86,9 | 81,7 | 83,1 |

El autor indica ademas 71,2 % en SWE-bench Verified, 71,2 % en Terminal-Bench 2.1 y 62,9 % en SWE-bench Pro. La comparativa completa del autor incluye trece modelos (entre ellos Qwen4-35B-A3B, Qwen3-235B, MiMo-V2-Flash, GLM-4.6, MiniMax-M2.5, Nemotron-3-Super y gpt-oss-120b), con una media global de 88,1 en 24 benchmarks para Matilda Quokka 1. Todos los resultados son propios del autor y no han sido replicados de forma independiente.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 80 GB solo para pesos, mas memoria para KV cache y activaciones; el repositorio completo ocupa 122,0 GB.
- GPU recomendadas para bfloat16: H100 de 80 GB, A100 de 80 GB, AMD Instinct MI300X/MI355X. En GPUs de 80 GB puede requerir reparto entre varias unidades segun la longitud de contexto.
- Cuantizacion: no se publican pesos cuantizados oficiales; con cuantizaciones de la comunidad (por ejemplo 4 bits) el modelo podria acercarse a configuraciones de dos RTX 4090 de 24 GB, pero no hay soporte verificado en la informacion disponible.
- Opciones de despliegue: Transformers con `trust_remote_code=True` o el plugin de Matilda Quokka para vLLM. No se menciona soporte para llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. El autor solo indica que el coste de computo por token es aproximadamente 1,48 veces el de un modelo de 27B.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Rendimiento relevante |
|---|---|---|---|---|
| Matilda Quokka 1 | 39,1B denso | 262.144 | Apache 2.0 | Media 88,1 en 24 benchmarks; SWE-bench Verified 71,2 % |
| Qwen3.8-27B | 27B | No disponible | No disponible | Media matematicas 91,2; codigo y herramientas 89,3 |
| Qwen3.5-397B | 397B | No disponible | No disponible | Media ciencia 84,2; matematicas 84,8 |
| GLM-4.7 | No disponible | No disponible | No disponible | Media matematicas 91,4; codigo y herramientas 89,6 |

Frente a los modelos Qwen de 27B, Matilda Quokka 1 ofrece mas profundidad (96 capas frente a la arquitectura de 27B) y un contexto de 262.144 tokens, con ventajas en matematicas y en tareas agenticas, a cambio de un coste de inferencia 1,48 veces mayor. Frente a modelos mucho mas grandes como Qwen3.5-397B, el modelo de Maincode compite en matematicas y codigo con una huella de parametros muy inferior. La comparativa procede integramente del arnes del autor.

## Limitaciones y advertencias

- Modelo de solo texto: no soporta vision ni audio.
- Idiomas soportados no documentados; no hay garantia de calidad multilingue fuera del ingles.
- Todos los benchmarks son del autor, ejecutados en un unico arnes; no hay evaluaciones independientes.
- Riesgo de alucinacion inherente a los modelos de razonamiento; el modo de pensamiento activado por defecto incrementa el consumo de tokens y la latencia.
- Requiere `trust_remote_code=True` o un plugin especifico de vLLM, lo que implica ejecutar codigo personalizado del repositorio.
- No se publican pesos cuantizados oficiales ni soporte documentado para llama.cpp, Ollama o TGI, lo que limita el despliegue en hardware de consumo.
- El modelo se construye a partir de capas de modelos Qwen preentrenados; la model card no detalla obligaciones adicionales derivadas de ello, aunque la licencia declarada es Apache 2.0.
- El repositorio tiene solo 2 descargas y 1 like en el momento de la consulta: no existe validacion de la comunidad.
- La fecha de creacion del repositorio (diciembre de 2026) es posterior a la informacion disponible del resto del ecosistema; conviene verificar la vigencia de los datos antes de usarlo en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/Maincode/Matilda-Quokka-1-40B
- Paper, blog, repositorio de codigo o demo: no disponibles en la informacion proporcionada.
