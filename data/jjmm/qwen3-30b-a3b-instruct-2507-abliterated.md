# jjmm/Qwen3-30B-A3B-Instruct-2507-abliterated

## Resumen

Qwen3-30B-A3B-Instruct-2507-abliterated es una version sin censura ("abliterated") del modelo Qwen/Qwen3-30B-A3B-Instruct-2507, publicada por el usuario jjmm en Hugging Face. El proceso de abliteracion elimina las direcciones de activacion asociadas al rechazo de peticiones, de modo que el modelo responde a solicitudes que el modelo original rechazaria. La model card referencia como origen el trabajo de huihui-ai (Huihui-Qwen3-30B-A3B-Instruct-2507-abliterated) y la herramienta remove-refusals-with-transformers.

El modelo base es un transformer de tipo Mixture-of-Experts (arquitectura qwen3_moe) con 30.532.122.624 parametros totales segun los metadatos del Hub. Al tratarse de un checkpoint derivado por abliteracion, conserva la arquitectura, el tokenizador y el entrenamiento del modelo original; la unica intervencion es la modificacion de pesos orientada a suprimir el comportamiento de rechazo.

Su relevancia es acotada: no introduce mejoras de arquitectura ni de entrenamiento, sino que ofrece una variante sin filtros de seguridad del modelo Qwen3 de 30B en formato transformers y safetensors, con licencia Apache-2.0. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el tamano del repo (61,1 GB) corresponde a los pesos en precision completa del checkpoint original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (qwen3_moe) |
| Parametros totales | 30.532.122.624 |
| Parametros activos | no disponible (etiqueta A3B sugiere aproximadamente 3B activos, no confirmado en la informacion proporcionada) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no especificados en el repo; disponible variante comunitaria Q4_K_M en Ollama |
| Idiomas soportados | ingles (etiqueta "en") |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El checkpoint hereda la arquitectura qwen3_moe de Qwen/Qwen3-30B-A3B-Instruct-2507, un transformer con capas de mezcla de expertos dispersa. El nombre del modelo indica 30B de parametros totales con aproximadamente 3B activos por token, lo que reduce el coste computacional de inferencia respecto a un denso de 30B, aunque el dato exacto de parametros activos no figura en la informacion proporcionada. No se detallan en la ficha datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO en el modelo base; esa informacion corresponderia a la model card de Qwen.

La innovacion respecto al modelo original es exclusivamente el proceso de abliteracion: se calcula una direccion en el espacio de activaciones que representa el comportamiento de rechazo y se elimina de los pesos de las capas correspondientes. La model card indica que el autor original (huihui-ai) empleo un metodo "nuevo y mas rapido" que produce mejores resultados que la implementacion sin TransformerLens descrita en remove-refusals-with-transformers. No se proporcionan detalles tecnicos del metodo, hiperparametros ni evaluaciones de degradacion. No se menciona decodificacion especulativa ni attention lineal.

## Capacidades

- Generacion de texto conversacional en ingles, derivada del modelo instruct original.
- Modo de razonamiento opcional: la plantilla de chat admite el parametro enable_thinking, que activa o desactiva las etiquetas think en la generacion.
- Eliminacion de rechazos: responde a peticiones que el modelo base filtraria, segun el proposito declarado de la abliteracion.
- Capacidades de codigo, matematicas y tool calling: no documentadas explicitamente en la ficha proporcionada; se heredarian del modelo base Qwen3-30B-A3B-Instruct-2507.
- Multilingue: limitado a ingles segun las etiquetas del repositorio.
- Vision y audio: no disponible; el pipeline es text-generation.

## Casos de uso

- Generacion creativa sin filtros editoriales: el modelo produce texto narrativo con tematicas que el modelo original rechazaria, util para escritura de ficcion con contenido sensible o para investigacion sobre comportamiento de modelos.
- Evaluacion de seguridad y red-teaming: como variante sin salvaguardas, sirve para probar defensas externas (clasificadores, moderacion de salida) frente a un modelo que no rechaza peticiones.
- Investigacion sobre alineacion y abliteracion: permite comparar las respuestas del modelo original y del abliterado para estudiar como se codifica el comportamiento de rechazo en los pesos.
- Anonimizacion y simulacion de dialogos hostiles: generacion de conversaciones adversariales para entrenar clasificadores de toxicidad o sistemas de moderacion.
- Inferencia local en GPU de consumo con cuantizacion: la variante Q4_K_M en Ollama permite ejecutar el modelo en equipos con VRAM limitada para experimentos de generacion de texto en ingles.
- Analisis de contenido sensible en entornos de investigacion cerrados: transcripcion, resumen o reescritura de documentos que contienen lenguaje que el modelo base rechazaria procesar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tablas de evaluacion ni comparativas numericas del modelo abliterado frente al original, y no se indica la magnitud de la degradacion esperable en tareas estandar (MMLU, HumanEval, GSM8K) tras el proceso de abliteracion.

## Requisitos de hardware

- VRAM en precision completa (bf16, 30.532.122.624 parametros): en torno a 61 GB solo para pesos, por lo que se necesita una GPU de 80 GB (A100 80GB, H100 80GB) o reparto multi-GPU; el tamano del repo (61,1 GB) corrobora este orden de magnitud.
- En cuantizacion 4 bits (por ejemplo BitsAndBytes o Q4_K_M): aproximadamente 16-18 GB de VRAM, lo que permite ejecucion en una RTX 4090 (24 GB) o RTX 3090.
- Con cuantizacion Q4_K_M via Ollama (huihui_ai/qwen3-abliterated:30b-a3b-instruct-2507-q4_K_M), cabe en GPU consumer de 24 GB.
- Opciones de despliegue: transformers con BitsAndBytesConfig (ejemplo incluido en la model card con load_in_4bit y offload a CPU), Ollama, y el stack habitual para modelos qwen3_moe no documentado explicitamente aqui (vLLM, llama.cpp).
- Latencia y throughput: no disponible; la model card incluye un streamer personalizado que mide primer token y tokens por segundo, pero no publica valores.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Estado |
|---|---|---|---|---|
| jjmm/Qwen3-30B-A3B-Instruct-2507-abliterated | 30,5B totales (MoE) | no disponible | Apache-2.0 | Replica del trabajo de huihui-ai, 0 descargas |
| huihui-ai/Huihui-Qwen3-30B-A3B-Instruct-2507-abliterated | 30,5B totales (MoE) | no disponible | Apache-2.0 | Modelo de referencia del autor original; variante Ollama publicada |
| Qwen/Qwen3-30B-A3B-Instruct-2507 | 30,5B totales (MoE) | no disponible | Apache-2.0 | Modelo base oficial, con filtros de seguridad |
| Qwen/Qwen3-30B-A3B | 30,5B totales (MoE) | no disponible | Apache-2.0 | Version previa del mismo tamano |

La diferencia entre las variantes abliteradas y el modelo oficial es funcional (presencia o ausencia de rechazos), no de tamano ni de licencia; no hay datos de rendimiento comparado disponibles en la informacion proporcionada.

## Limitaciones y advertencias

- La abliteracion degrada el modelo: al eliminar la direccion de rechazo de los pesos se alteran tambien representaciones relacionadas, por lo que es esperable perdida de calidad en razonamiento, coherencia y adherencia a instrucciones, aunque no se cuantifica en la ficha.
- Riesgo elevado de contenido danino: el modelo no tiene salvaguardas, por lo que puede generar instrucciones peligrosas, contenido ilegal o desinformacion; no es apto para despliegues publicos sin moderacion externa.
- Riesgo de alucinacion: inherente al modelo base y probablemente agravado por la modificacion de pesos; no hay evaluaciones que lo midan.
- Idioma: solo ingles segun las etiquetas; el rendimiento en castellano no esta garantizado ni documentado.
- Contexto: la longitud de contexto no consta en la informacion proporcionada; no debe asumirse sin consultar la configuracion del modelo base.
- Licencia: Apache-2.0 permite uso comercial, pero el usuario asume la responsabilidad legal sobre los contenidos generados; algunas jurisdicciones restringen la generacion de ciertos tipos de contenido.
- Repositorio con 0 descargas y 0 likes: no hay evidencia de validacion comunitaria ni de calidad de los pesos; el autor de la ficha es un usuario distinto del autor original de la abliteracion (huihui-ai), por lo que la fidelidad de la replica no esta verificada.
- La model card incluye ejemplos de codigo referenciados al ID de huihui-ai, no al repositorio jjmm, lo que puede provocar inconsistencias al reutilizarlos.

## Enlaces

- Hugging Face: https://huggingface.co/jjmm/Qwen3-30B-A3B-Instruct-2507-abliterated
- Modelo base: https://huggingface.co/Qwen/Qwen3-30B-A3B-Instruct-2507
- Trabajo original de abliteracion: https://huggingface.co/huihui-ai/Huihui-Qwen3-30B-A3B-Instruct-2507-abliterated
- Herramienta de abliteracion: https://github.com/Sumandora/remove-refusals-with-transformers
- Variante Ollama: https://ollama.com/huihui_ai/qwen3-abliterated:30b-a3b-instruct-2507-q4_K_M
- Licencia: https://huggingface.co/Qwen/Qwen3-30B-A3B-Instruct-2507/blob/main/LICENSE
