# bazmir/MiniCPM5-15B-A2.5B-abliterated-FIT-GGUF-Duplicate

## Resumen

MiniCPM5-15B-A2.5B-abliterated-FIT-GGUF es una cuantizacion GGUF del modelo base openbmb/MiniCPM5-15B-A2.5B, publicada por el usuario bazmir bajo el identificador `bazmir/MiniCPM5-15B-A2.5B-abliterated-FIT-GGUF-Duplicate`. El modelo base es un Mixture-of-Experts (MoE) de MiniCPM5, familia desarrollada por OpenBMB, con 15.002.556.640 parametros totales en el checkpoint y aproximadamente 2.5B parametros activos por token, segun indica el propio nombre del modelo. La variante ha sido sometida a un proceso de "abliteration" para eliminar los mecanismos de rechazo del modelo original, y se distribuye en formato GGUF con cuantizacion mediante imatrix y el metodo FIT-GGUF-v2 del autor.

El modelo esta orientado a generacion de texto, razonamiento, tool calling y contextos largos, con soporte declarado para ingles y chino. Su relevancia practica reside en que combina una arquitectura MoE de gran capacidad total con un coste de inferencia reducido (2.5B activos), lo que lo hace apto para despliegue en dispositivo o en GPUs de consumo mediante llama.cpp.

La ficha se basa exclusivamente en los metadatos del Hub y en la model card proporcionada; no se dispone de datos de entrenamiento, benchmarks ni documentacion tecnica completa del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE), transformer; detalles internos no disponibles |
| Parametros totales | 15.002.556.640 (15B) |
| Parametros activos | aproximadamente 2.5B (segun denominacion del modelo) |
| Longitud de contexto | no disponible (el tag indica "long-context" sin cifra) |
| Tipos de cuantizacion | GGUF con imatrix; 8 niveles FIT-GGUF-v2 (incluye Q4_K_M) |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base openbmb/MiniCPM5-15B-A2.5B emplea una arquitectura Mixture-of-Experts con 15B parametros totales y aproximadamente 2.5B activos por token, lo que reduce el coste computacional frente a un modelo denso de tamano equivalente. Los metadatos del Hub confirman el pipeline de text-generation y la libreria gguf para esta variante cuantizada.

La variante publicada por bazmir aplica abliteration sobre el modelo base, una tecnica de edicion de pesos que busca suprimir la direccion de rechazo para obtener un comportamiento "uncensored". Adicionalmente se ha cuantizado con imatrix y el esquema FIT-GGUF-v2 del autor, con ocho niveles de cuantizacion y un archivo imatrix incluido para reproducibilidad. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo base uso RLHF, DPO u otras tecnicas de alineamiento.

## Capacidades

- Generacion de texto conversacional y razonamiento, segun los tags del modelo.
- Soporte de tool calling / function calling, indicado en los tags.
- Capacidad de razonamiento multi-paso y agentes, segun los tags "reasoning" y "tool-calling".
- Contexto largo (tag "long-context"), sin cifra concreta disponible.
- Multilingue limitado a ingles y chino.
- Comportamiento "uncensored" derivado del proceso de abliteration, orientado a reducir rechazos.
- Orientado a despliegue on-device (tag "on-device") mediante llama.cpp.

## Casos de uso

- Asistente conversacional en dispositivo: el modelo, al tener aproximadamente 2.5B parametros activos y distribuirse en GGUF, puede ejecutarse en portatiles o equipos de consumo mediante llama.cpp, gestionando conversaciones multi-turno sin depender de la nube.
- Generacion de codigo asistida con tool calling: los tags de tool-calling permiten integrarlo en agentes que invocan funciones o APIs, por ejemplo para autocompletar codigo o ejecutar consultas estructuradas.
- Razonamiento multi-paso en pipelines de agentes: el tag "reasoning" y la arquitectura MoE lo hacen adecuado para tareas de planificacion o descomposicion de problemas en entornos con recursos limitados.
- Procesamiento de documentos extensos en ingles o chino: el soporte de contexto largo permite resumir o extraer informacion de documentos que superan la ventana tipica de modelos pequenos.
- Investigacion sobre alineamiento y seguridad: la variante abliterated sirve como objeto de estudio para analizar el efecto de la supresion de la direccion de rechazo en modelos MoE.
- Evaluacion de cuantizaciones: los ocho niveles FIT-GGUF-v2 con imatrix permiten comparar el compromiso entre tamano, latencia y calidad en un mismo modelo base.
- Despliegue en entornos con restricciones de licencia permisiva: la licencia Apache-2.0 facilita el uso comercial y la modificacion, sujeto a las obligaciones de atribucion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con cifras exactas; el repo ocupa 72.4 GB en total, repartido entre los ocho niveles de cuantizacion. Un archivo Q4_K_M de un modelo de 15B suele situarse en torno a 9-10 GB, aunque no se confirma en la informacion proporcionada.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Compatibilidad con GPU de consumo: plausible gracias a los parametros activos reducidos (aproximadamente 2.5B) y a las cuantizaciones GGUF, pero sin datos confirmados.
- Opciones de despliegue: llama.cpp (tag "llama-cpp"), y por extension cualquier runtime compatible con GGUF; no se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones completas de alternativas en la informacion proporcionada, por lo que la comparativa cuantitativa no esta disponible.

| Modelo | Parametros | Contexto | Licencia | Formato |
|---|---|---|---|---|
| MiniCPM5-15B-A2.5B-abliterated-FIT-GGUF (este) | 15B totales / ~2.5B activos | no disponible | apache-2.0 | GGUF |
| openbmb/MiniCPM5-15B-A2.5B (base) | 15B totales / ~2.5B activos | no disponible | no disponible | no disponible |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La abliteration elimina o reduce los mecanismos de rechazo, lo que incrementa el riesgo de generar contenido inapropiado, sesgado o danino; no es apto para produccion sin filtros adicionales.
- Riesgo de alucinacion no cuantificado; no hay benchmarks publicados.
- Soporte multilingue limitado a ingles y chino; el rendimiento en castellano no esta documentado.
- La longitud de contexto real no se especifica, solo el tag "long-context".
- La licencia Apache-2.0 del modelo base no exime de responsabilidad sobre el uso de la variante abliterated.
- El repositorio figura como "Duplicate" y tiene 0 descargas y 0 likes, lo que sugiere que puede ser una copia de otro repositorio (SC117/MiniCPM5-15B-A2.5B-abliterated-FIT-GGUF) y no la fuente canonica.
- No se dispone de informacion sobre el proceso de cuantizacion mas alla de la referencia a imatrix y FIT-GGUF-v2.

## Enlaces

- Hugging Face (este repositorio): https://huggingface.co/bazmir/MiniCPM5-15B-A2.5B-abliterated-FIT-GGUF-Duplicate
- Repositorio original referenciado en la model card: https://huggingface.co/SC117/MiniCPM5-15B-A2.5B-abliterated-FIT-GGUF
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B
- Documentacion tecnica del autor: https://huggingface.co/SC117/MiniCPM5-15B-A2.5B-abliterated-FIT-GGUF/blob/main/TECHNICAL.md
- README en chino: https://huggingface.co/SC117/MiniCPM5-15B-A2.5B-abliterated-FIT-GGUF/blob/main/README.zh-CN.md
