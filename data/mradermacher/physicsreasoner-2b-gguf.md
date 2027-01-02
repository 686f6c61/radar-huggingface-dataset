# mradermacher/PhysicsReasoner-2B-GGUF

## Resumen

PhysicsReasoner-2B-GGUF es la distribucion en formato GGUF de PhysicsReasoner-2B, un modelo de lenguaje de 2.000 millones de parametros especializado en razonamiento fisico y fines educativos, desarrollado por rvbabu y cuantizado por mradermacher. El modelo base se entrena combinando destilacion y aprendizaje por refuerzo con GRPO sobre conjuntos de datos de problemas de fisica (rvbabu/PhysicsReasoner-Problems) y datos de instrucciones verificadas (TIGER-Lab/WebInstruct-verified).

La relevancia de esta version GGUF reside en que permite ejecutar un modelo de razonamiento especializado en fisica en hardware de consumo, con cuantizaciones desde Q2_K (1,1 GB) hasta f16 (4,0 GB), facilitando su despliegue en entornos educativos, herramientas de resolucion de problemas y pipelines locales sin depender de GPUs de centros de datos. El modelo esta orientado exclusivamente al ingles y se distribuye bajo licencia Apache 2.0.

Al tratarse de una cuantizacion estatica del modelo original, no incorpora cambios arquitectonicos respecto al base: hereda su ventana de contexto, su tokenizador y sus capacidades de razonamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (no se detalla variante en la informacion disponible) |
| Parametros totales | 1.942.653.248 (aproximadamente 2B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16, mas mmproj Q8_0 y f16 |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones estaticas) |

## Arquitectura y entrenamiento

PhysicsReasoner-2B parte de una arquitectura transformer de aproximadamente 2.000 millones de parametros. El entrenamiento del modelo base combina destilacion y aprendizaje por refuerzo con GRPO (Group Relative Policy Optimization), una tecnica de RL que ajusta el modelo comparando respuestas dentro de un grupo para favorecer las de mayor calidad sin necesidad de un modelo critico separado. Los datos de entrenamiento provienen de dos fuentes: rvbabu/PhysicsReasoner-Problems, un conjunto de problemas de fisica, y TIGER-Lab/WebInstruct-verified, datos de instrucciones verificadas de proposito general.

La cuantizacion GGUF realizada por mradermacher es estatica (quantize_version 2, output_tensor_quantised 1, convert_type hf) y no incluye, segun la model card, cuantizaciones ponderadas o imatrix en el momento de su publicacion. El repositorio incluye tambien ficheros mmproj (Q8_0 y f16) que actuan como suplemento multimodal, aunque la informacion disponible no detalla la naturaleza de esa capacidad multimodal. El pipeline declarado en el Hub es reinforcement-learning y el modelo incluye metadatos de conversacion (conversational).

## Capacidades

- Generacion de texto y razonamiento paso a paso orientado a problemas de fisica.
- Resolucion de problemas fisicos de nivel educativo (mecanica, electricidad, termodinamica, etc., segun el dataset de entrenamiento).
- Razonamiento con cadenas de pensamiento derivado del entrenamiento con GRPO.
- Capacidad conversacional (metadato conversational en el Hub).
- Soporte de cuantizaciones que permiten ejecucion local en CPU y GPU.
- No se ha documentado soporte de tool calling, function calling, agentes ni razonamiento multi-paso con herramientas en la informacion disponible.
- No se ha documentado capacidad de vision, audio ni thinking mode explicito en la informacion disponible.

## Casos de uso

- Tutorizacion de fisica en el aula: el modelo puede generar explicaciones paso a paso de problemas de fisica en ingles, adecuado para plataformas educativas que necesiten un asistente local sin enviar datos a la nube.
- Correccion automatica de ejercicios: integrado en un sistema de evaluacion, el modelo puede comparar la resolucion del estudiante con una solucion razonada y senalar errores conceptuales.
- Generacion de problemas de practica: a partir de plantillas o enunciados, el modelo puede producir variantes de problemas de fisica con sus soluciones.
- Asistente de estudio offline: gracias a las cuantizaciones Q4_K_S (1,3 GB) o Q5_K_M (1,6 GB), puede ejecutarse en un portatil con GPU integrada o CPU para sesiones de estudio sin conexion.
- Prototipado de investigación en destilacion y RL: el modelo sirve como referencia reproducible para quienes estudian tecnicas GRPO y destilacion aplicadas a dominios cientificos.
- Integracion en pipelines de generacion aumentada por recuperacion (RAG) sobre apuntes de fisica: el modelo puede responder preguntas sobre material indexado, aunque el contexto disponible no se detalla.
- Evaluacion comparativa de cuantizaciones: el repositorio ofrece 12 variantes de cuantizacion, util para medir la degradacion de calidad frente al modelo f16 en tareas de razonamiento fisico.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos, sin overhead de contexto):
  - Q2_K: aproximadamente 1,1 GB.
  - Q4_K_M: aproximadamente 1,4 GB.
  - Q8_0: aproximadamente 2,2 GB.
  - f16: aproximadamente 4,0 GB.
  - Los ficheros mmproj anaden entre 0,5 y 0,8 GB si se usan.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para Q4_K_M y 6-8 GB para Q8_0 con contexto amplio. GPU de consumo como RTX 3060, RTX 4060 o superiores son suficientes; tambien cabe en A100 o H100, aunque estan sobredimensionadas para este tamano.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna con 4 GB o mas, y en CPU via llama.cpp.
- Opciones de despliegue: llama.cpp, Ollama (a partir del GGUF), vLLM (el modelo base esta etiquetado como vllm), y servidores compatibles con la API de endpoints (endpoints_compatible). El modelo base tambien puede cargarse con transformers en su formato original.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones detalladas de modelos comparables en la informacion proporcionada, por lo que la comparativa cuantitativa no esta disponible. Como referencia estructural, modelos de ~2B parametros en formato GGUF con licencia Apache 2.0 y enfoque educativo o de razonamiento son la categoria natural de comparacion, pero no se aportan numeros verificables en esta ficha.

| Modelo | Parametros | Contexto | Licencia | Formato | Rendimiento |
|---|---|---|---|---|---|
| PhysicsReasoner-2B-GGUF | ~1,94B | no disponible | Apache 2.0 | GGUF | no disponible |
| Alternativas de ~2B | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Idiomas: solo ingles; no se garantiza un rendimiento adecuado en castellano ni en otros idiomas.
- Dominio: el modelo esta especializado en fisica educativa; fuera de ese dominio su calidad puede degradarse respecto a modelos generalistas del mismo tamano.
- Alucinacion: como todo modelo de 2B entrenado con RL, puede producir razonamientos plausibles pero incorrectos, especialmente en problemas fisicos complejos o con calculos numericos largos.
- Contexto: la longitud de contexto no esta documentada, lo que dificulta planificar tareas de documentos largos.
- Cuantizacion: las variantes Q2_K y Q3_K tienen calidad reducida segun la propia model card; se recomienda Q4_K_S, Q4_K_M o Q5_K_M para uso en produccion.
- Licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones de los datasets de entrenamiento (rvbabu/PhysicsReasoner-Problems y TIGER-Lab/WebInstruct-verified) por si imponen restricciones adicionales.
- Repositorio: el modelo tiene 0 descargas y 0 likes en el momento de la consulta; no hay validacion comunitaria publica de su calidad.
- No se documenta soporte de tool calling ni de agentes; no asumir esas capacidades en produccion.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/PhysicsReasoner-2B-GGUF
- Modelo base: https://huggingface.co/rvbabu/PhysicsReasoner-2B
- Pagina de descargas de cuantizaciones: https://hf.tst.eu/model#PhysicsReasoner-2B-GGUF
- Dataset de problemas: https://huggingface.co/datasets/rvbabu/PhysicsReasoner-Problems
- Dataset de instrucciones verificadas: https://huggingface.co/datasets/TIGER-Lab/WebInstruct-verified
- Guia de uso de GGUF (referencia de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- FAQ y peticiones de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Grafica comparativa de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
