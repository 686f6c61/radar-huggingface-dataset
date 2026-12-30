# frameleaf/translategemma-4b

## Resumen

`translategemma-4b` es un repositorio de pesos cuantizados en formato GGUF derivado de `google/translategemma-4b-it`, un modelo de traduccion automatica desarrollado por Google DeepMind y ajustado con instrucciones. Lo publica el usuario `frameleaf` como ficheros de uso interno de su aplicacion Frameleaf, no como un modelo entrenado desde cero: el autor solo empaqueta la cuantizacion Q4_K_M producida por mradermacher a partir del checkpoint original de Google.

El modelo cuenta con 3.880.263.168 parametros totales (aproximadamente 3,9 mil millones, de ahi el sufijo "4b") y se distribuye bajo los Gemma Terms of Use. El repositorio ocupa 2,5 GB, coherente con una cuantizacion de 4 bits de un modelo de este tamano. Su relevancia practica radica en que permite ejecutar un modelo de traduccion de calidad en hardware de consumo o en entornos con VRAM limitada, con compatibilidad con endpoints y pipelines conversacionales.

La informacion publicada por el autor es muy escasa: no se detallan idiomas soportados, longitud de contexto, arquitectura interna ni resultados de benchmarks. Esta ficha recoge lo disponible y marca explicitamente como "no disponible" el resto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base: google/translategemma-4b-it) |
| Parametros totales | 3.880.263.168 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q4_K_M |
| Idiomas soportados | no disponible |
| Licencia | Gemma Terms of Use (`gemma`) |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

No se ha publicado informacion sobre la arquitectura interna en la model card de este repositorio. El unico dato estructural es que se trata de una cuantizacion de `google/translategemma-4b-it`, un modelo de parametros densos de aproximadamente 3,9 mil millones. No se especifica si la arquitectura base es transformer pura u otra variante, ni el mecanismo de atencion utilizado.

Tampoco hay informacion sobre los datos de entrenamiento: numero de tokens, composicion del corpus, uso de RLHF o DPO, ni innovaciones tecnicas del modelo original. La unica traza del proceso de produccion de estos pesos es que la cuantizacion Q4_K_M fue realizada por mradermacher a partir del checkpoint comun\# - se registra un commit concreto del repositorio GGUF original (`@d37868f759d2f817a43d28dd80cf9f982ffa62fd`) - y posteriormente empaquetada por frameleaf.

## Capacidades

- Traduccion automatica: por el nombre y el linaje del modelo base (`translategemma-4b-it`), la tarea principal es traduccion entre idiomas, aunque los pares concretos no estan documentados.
- Generacion de texto conversacional: los tags del repositorio incluyen `conversational`, lo que indica soporte de dialogos multi-turno con formato de chat.
- Ajuste con instrucciones: el sufijo `-it` del modelo base corresponde a una version instruction-tuned.
- Compatibilidad con endpoints: el tag `endpoints_compatible` indica que los pesos pueden servirse mediante infraestructura de inferencia estandar compatible con el Hub.
- Tool calling y function calling: no disponible.
- Capacidades de agente y razonamiento multi-paso: no disponible.
- Modo thinking, vision o audio: no disponible.

## Casos de uso

- Traduccion de interfaces de usuario y cadenas de aplicacion: con 3,9 B de parametros y cuantizacion Q4_K_M, el modelo puede desplegarse en servidores modestos o equipos locales para traducir batches de texto de forma offline, integrado en el pipeline de Frameleaf u otra aplicacion similar.
- Traduccion de documentacion tecnica: el modelo de 4B permite procesar documentos largos por fragmentos en CPU o GPU consumer; su formato conversacional facilita instructar el par de idiomas con un prompt de sistema.
- Asistente de chat con traduccion integrada: para aplicaciones que requieren conversaciones multilingues, el formato instruction-tuned permite alternar entre responder y traducir dentro del mismo dialogo.
- Procesamiento por lotes en entornos sin red: la distribucion en GGUF permite ejecucion local con llama.cpp u Ollama, util para empresas con requisitos de soberania de datos que traduzcan contenido sensible.
- Prototipado de sistemas de traduccion en research: investigadores que quieran evaluar el modelo base Google TranslateGemma sin depender de la API de Google pueden utilizarlo via vLLM con cuantizacion Q4_K_M como baseline.
- Portales de atencion al cliente multilingues: el modelo puede servir como capa de traduccion en tiempo real entre el usuario y el operador, siempre que la latencia tolerada sea moderada (inferencia en GPU consumer o CPU).
- Extraccion y normalizacion de contenido multilingue: uso como paso previo a pipelines de NLP, traduciendo textos a un idioma pivote antes de aplicar clasificadores o extractores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card del repositorio no incluye metricas de MMLU, HumanEval, GSM8K, BLEU, COMET ni ninguna evaluacion especifica de traduccion. Tampoco se encontraron datos en los enlaces de atribucion mencionados en el README.

## Requisitos de hardware

- VRAM estimada para inferencia en Q4_K_M: aproximadamente 2,5-3 GB de pesos mas overhead de contexto y runtime; con contexto moderado (2-4 K tokens) cabria en GPUs con 4-6 GB de VRAM.
- GPU recomendadas: cualquier GPU consumer reciente con 6-8 GB o mas, como RTX 3060, RTX 4060, RTX 4090. Para produccion con concurrencia alta se recomiendan A10, A100 o H100.
- Ejecucion en consumer GPU: si, cabe en GPUs de 6 GB en adelante con cuantizacion Q4_K_M.
- Opciones de despliegue: llama.cpp y Ollama de forma nativa (formato GGUF); vLLM y TGI pueden servir el modelo si aceptan GGUF o si se reconvierte, aunque no se documenta soporte explicito en el repositorio. El tag `endpoints_compatible` sugiere despliegue gestionado de Hugging Face.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. Como referencia cualitativa, un modelo de 4B en 4 bits rinde en decenas de tokens por segundo en una RTX 4090 y en un orden de magnitud inferior en CPU, pero esto no es un dato medido publicado para este repositorio.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| frameleaf/translategemma-4b | 3,88 B | no disponible | Gemma Terms of Use | GGUF Q4_K_M | Hugging Face |
| google/translategemma-4b-it | no disponible en esta ficha | no disponible | Gemma Terms of Use | pesos originales (formato no disponible) | Hugging Face |
| mradermacher/translategemma-4b-it-GGUF | no disponible | no disponible | Gemma Terms of Use | GGUF | Hugging Face |
| Alternativas de traduccion de tamano similar (p. ej. modelos NLLB/M2M traducidos a GGUF) | no disponible | no disponible | segun el modelo | GGUF | Hugging Face |

No se dispone de datos de rendimiento comparado para sostener una comparativa cuantitativa. La principal diferencia entre este repositorio y el modelo original es el formato cuantizado y el empaquetado por Frameleaf; frente al GGUF de mradermacher, este repositorio es un reempaquetado del mismo commit.

## Limitaciones y advertencias

- Sesgos conocidos: no hay informacion publicada. Toda traduccion automatica puede introducir sesgos culturales y de genero; el usuario debe evaluar en su dominio antes de usar en produccion.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad de traduccion; tratandose de un modelo generativo, puede inventar contenido en pasajes ambiguos o muy largos.
- Limitaciones de contexto e idioma: ni la longitud de contexto ni los pares de idiomas soportados estan documentados en el repositorio. Es imprescindible consultar la model card del modelo base `google/translategemma-4b-it` antes de usarlo.
- Restricciones de licencia: los pesos se rigen por los Gemma Terms of Use y la Gemma Prohibited Use Policy. Existen exigencias de atribucion y restricciones de uso (notablemente usos prohibidos por politica y obligaciones de distribucion de los terminos); no es una licencia permisiva tipo Apache 2.0.
- Fiabilidad del repositorio: el repositorio es un empaquetado por un tercero (frameleaf) con 0 descargas y 0 likes en el momento de redactar esta ficha, sin proceso de verificacion de integridad documentado mas alla de la atribucion al commit de mradermacher. Para produccion se recomienda preferir el repositorio GGUF original de mradermacher o los pesos originales de Google y verificar los checksums.
- Cuantizacion Q4_K_M: introduce una perdida de calidad frente a los pesos en bf16/fp16 no cuantificada en ninguna evaluacion publicada.
- Al uso comercial: permitido solo dentro de los terminos de Gemma; revisar el texto actual en ai.google.dev/gemma/terms por si hubo cambios.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/frameleaf/translategemma-4b
- Modelo base original: https://huggingface.co/google/translategemma-4b-it (referenciado en los metadatos)
- Repositorio de cuantizacion de origen: https://huggingface.co/mradermacher/translategemma-4b-it-GGUF (commit `d37868f759d2f817a43d28dd80cf9f982ffa62fd`)
- Aplicacion Frameleaf: https://frameleaf.app
- Gemma Terms of Use: https://ai.google.dev/gemma/terms
- Gemma Prohibited Use Policy: https://ai.google.dev/gemma/prohibited_use_policy
