# EthicalSecurity-Agency-ceo/GPT-OSS-20B-Uncensored-HauhauCS-Aggressive

## Resumen

GPT-OSS-20B-Uncensored-HauhauCS-Aggressive es una derivacion del modelo gpt-oss-20b de OpenAI a la que se ha aplicado un proceso de "abliteration" (eliminacion de las direcciones del espacio de activaciones asociadas al rechazo) mediante herramientas propias del autor. El objetivo declarado es reducir el numero de rechazos del modelo base, en su variante mas agresiva frente a la version Balanced del mismo autor.

El repositorio esta publicado bajo la cuenta EthicalSecurity-Agency-ceo y contiene pesos en formato GGUF con cuantizacion MXFP4, orientados a inferencia local con llama.cpp, Ollama y LM Studio. Los metadatos del Hub indican 20.914.757.184 parametros y un tamano de repositorio de 12,1 GB, y la model card limita el modelo al idioma ingles.

Su relevancia es limitada pero concreta: permite ejecutar un modelo de aproximadamente 21.000 millones de parametros en equipos de consumo gracias a la cuantizacion MXFP4, y esta etiquetado como compatible con endpoints. No obstante, el repositorio no documenta arquitectura detallada, datos de entrenamiento ni evaluaciones de rendimiento, y la licencia es "other" sin texto especificado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (herencia de gpt-oss-20b; detalles no disponibles en la informacion proporcionada) |
| Parametros totales | 20.914.757.184 (segun metadatos del Hub) |
| Parametros activos | no disponible (no se confirma si es MoE en la informacion proporcionada) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MXFP4 (formato GGUF) |
| Idiomas soportados | Ingles (en) |
| Licencia | other |
| Formato de pesos | GGUF (cuantizacion MXFP4) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base gpt-oss-20b: no se especifica si emplea atencion completa o mecanismos alternativos, ni se describen datos de entrenamiento, numero de tokens, composicion del corpus o procesos de alineacion como RLHF o DPO. Los metadatos indican 20.914.757.184 parametros en los pesos completos.

El unico proceso tecnico documentado por el autor es la abliteracion con herramientas personalizadas sobre el modelo base, en una variante "Aggressive" orientada a suprimir los comportamientos de rechazo. La model card no cuantifica el impacto de esta modificacion sobre capacidades, calibracion o calidad de generacion, ni indica que conjuntos de evaluacion se usaron para verificar el resultado.

## Capacidades

- Generacion de texto conversacional en ingles, segun la etiqueta "conversational" del repositorio.
- Reduccion deliberada de rechazos mediante abliteracion, en la variante "Aggressive".
- Compatibilidad con "Reasoning Effort custom buttons" en LM Studio, lo que sugiere que conserva el control de esfuerzo de razonamiento del modelo base.
- Etiquetado como compatible con endpoints en el Hub.
- No se documenta soporte de tool calling, vision, audio ni otros modos multimodales en la informacion proporcionada.

## Casos de uso

- Inferencia local en portatil o sobremesa con GPU de gama media: el formato GGUF MXFP4 permite cargar un modelo de unos 21.000 millones de parametros en equipos con 12 GB de VRAM o en configuracion CPU/GPU mixta con llama.cpp u Ollama.
- Prototipado de asistentes conversacionales sin filtros en un entorno aislado de investigacion, para estudiar el comportamiento del modelo ante solicitudes que el modelo base rechazaria.
- Integracion en LM Studio con los botones de esfuerzo de razonamiento, util para comparar calidad de respuesta segun el nivel de esfuerzo configurado en tareas de analisis.
- Evaluacion academica del impacto de la abliteracion: comparar este modelo con el gpt-oss-20b original para medir la degradacion de capacidades tras eliminar la direccion de rechazo.
- Despliegue mediante endpoints compatibles con la API de OpenAI, para conectar el modelo a clientes existentes que hablan ese protocolo sin reescribir el codigo cliente.
- Generacion de texto en un pipeline de pruebas interno con licencia "other": cualquier uso comercial exige revisar previamente los terminos de la licencia del modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El repositorio ocupa 12,1 GB con cuantizacion MXFP4, por lo que la inferencia requiere aproximadamente esa cantidad de memoria mas el espacio de contexto.
- Cabe en GPUs de consumo con 16 GB de VRAM (RTX 4080, RTX 4090, RTX 5080) y, con limitaciones de contexto, en tarjetas de 12 GB.
- Para despliegue en servidor se puede usar cualquier GPU profesional con al menos 16 GB de memoria; no hay datos que justifiquen A100 o H100 salvo por concurrencia.
- Opciones de despliegue documentadas: llama.cpp, Ollama y LM Studio. El Hub lo marca como compatible con endpoints.
- Latencia y throughput estimados: no disponible.
- En LM Studio, la model card indica colocar el modelo en la ruta `LM Models\lmstudio-community\gpt-oss-20b-GGUF\` para que funcionen los botones de esfuerzo de razonamiento.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| GPT-OSS-20B-Uncensored-HauhauCS-Aggressive | 20.914.757.184 | no disponible | other | GGUF en Hugging Face |
| GPT-OSS-20B-Uncensored-HauhauCS-Balanced | no disponible | no disponible | no disponible | Hugging Face (variante menos agresiva, segun la model card) |
| gpt-oss-20b (modelo base) | no disponible en la informacion proporcionada | no disponible | no disponible | no disponible |

El autor remite a la variante Balanced como alternativa con menos rechazos. Los datos de rendimiento frente a estos modelos no estan disponibles.

## Limitaciones y advertencias

- La abliteracion puede degradar la utilidad del modelo en tareas sensibles y aumentar el riesgo de generar contenido danino; no hay evaluaciones publicadas que midan ese impacto.
- Modelo solo en ingles segun el metadatos; el rendimiento en otros idiomas no esta documentado.
- Licencia "other" sin terminos publicados en la informacion disponible: no se puede confirmar si el uso comercial esta permitido. Al derivar de gpt-oss-20b, las condiciones de la licencia del base son relevantes.
- Repositorio nuevo (0 descargas, 0 likes) sin validacion comunitaria ni revision de seguridad.
- No se documentan la longitud de contexto, el esquema de cuantizacion por capa ni el proceso de abliteracion, lo que impide auditar la calidad del modelo.
- Riesgo elevado de alucinacion inherente a la generacion libre de texto sin filtros, agravado por la ausencia de benchmarks.
- La ruta indicada para LM Studio es de Windows y las instrucciones de la model card no cubren otros sistemas operativos.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/EthicalSecurity-Agency-ceo/GPT-OSS-20B-Uncensored-HauhauCS-Aggressive
- Variante Balanced: https://huggingface.co/HauhauCS/GPT-OSS-20B-Uncensored-HauhauCS-Balanced
- Discord del autor: https://discord.gg/SZ5vacTXYf
