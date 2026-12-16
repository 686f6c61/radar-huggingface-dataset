# Convergent-ch/Endas-2.5-Mini-Writer

## Resumen

Endas-2.5-Mini-Writer es un modelo de generacion de texto de tipo conversacional desarrollado por Convergent-ch, afinado a partir del modelo base Quasar-3.2-246M del mismo autor. Con 245.928.960 parametros de pesos completos, se trata de un modelo compacto orientado a tareas de escritura y generacion textual en ingles, distribuido bajo el paraguas de la iniciativa "army-of-models" de Convergent, que agrupa modelos pequenos y especializados por tarea.

El modelo se publica en Hugging Face con acceso restringido (gated), lo que exige aceptar las condiciones de uso antes de la descarga, y se distribuye en formatos safetensors y GGUF, lo que facilita tanto la inferencia con transformers como el despliegue en entornos con llama.cpp. Su licencia es la "andromeda-license" (etiquetada como "other" en el Hub), una licencia propia del autor cuyos terminos concretos no se detallan en la informacion disponible.

Su relevancia radica en ser una pieza de un ecosistema de modelos ultraligeros (menos de 250 millones de parametros) pensados para ejecutarse en hardware modesto, incluso en CPU o GPUs de consumo, y para ser especializados en subtareas concretas dentro de un flujo de trabajo mayor. La informacion publica disponible es muy limitada: no se detallan datos de entrenamiento, benchmarks ni longitud de contexto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia llama, segun tags del Hub); detalles internos no disponibles |
| Parametros totales | 245.928.960 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF (disponible en el repo); otros formatos no disponibles |
| Idiomas soportados | Ingles (en) |
| Licencia | andromeda-license (etiquetada como "other" en el Hub) |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

La informacion disponible indica que el modelo pertenece a la arquitectura llama (tag "llama") y que se ha obtenido por ajuste (fine-tuning) del modelo base Convergent-ch/Quasar-3.2-246M, que a su vez aparece referenciado como modelo cuantizado en los metadatos. El pipeline declarado es text-generation, con etiquetas de "conversational" y "text-generation-inference", lo que sugiere que el afinado se ha orientado a generar respuestas conversacionales y tareas de escritura.

No se han publicado en la informacion disponible datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de RLHF, DPO u otras. Tampoco se detallan innovaciones tecnicas especificas (decodificacion especulativa, atencion lineal, etc.). El modelo se enmarca en la iniciativa "army-of-models" de Convergent, que por el nombre sugiere una estrategia de modelos pequenos y especializados, pero no hay documentacion tecnica publica al respecto en los datos proporcionados.

## Capacidades

- Generacion de texto en ingles orientada a tareas de escritura y conversacion.
- Generacion conversacional multi-turno (tag "conversational").
- Compatibilidad con text-generation-inference y endpoints compatibles (tags "text-generation-inference", "endpoints_compatible").
- Ejecucion en entornos ligeros gracias a su tamano (menos de 250M de parametros) y a la disponibilidad de pesos en GGUF.
- Capacidades de tool calling, agentes, razonamiento multi-paso, vision, audio o modo de pensamiento: no disponible en la informacion proporcionada.

## Casos de uso

- Generacion de borradores de texto en ingles: el modelo puede producir parrafos y respuestas conversacionales en un entorno de bajo coste computacional, adecuado para prototipado rapido de asistentes de escritura.
- Asistente conversacional ligero en local: con menos de 250M de parametros y pesos GGUF, puede ejecutarse en CPU o en GPUs de consumo para chatbots de proposito general en ingles.
- Clasificacion y etiquetado de texto asistido: su naturaleza conversacional permite plantear tareas de extraccion o reformulacion mediante prompts, aunque sin garantias de precision al no haber benchmarks publicados.
- Integracion en pipelines de text-generation-inference: los tags de compatibilidad con TGI y endpoints permiten desplegarlo detras de una API compatible con el esquema de Hugging Face.
- Prototipado de sistemas multi-modelo ("army-of-models"): al ser un modelo especializado en escritura dentro de un conjunto mayor, puede actuar como componente de generacion textual en una arquitectura orquestada.
- Educacion y experimentacion: su tamano reducido lo hace adecuado para estudiar tecnicas de fine-tuning y cuantizacion en entornos academicos con recursos limitados.
- Generacion de contenido en entornos con restricciones de memoria: al caber en GPUs de consumo y en CPU, es util para demos offline o entornos embebidos donde no se dispone de aceleradores de gran capacidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; por el tamano del modelo (245,9M de parametros), en fp16 requeriria aproximadamente 0,5 GB de pesos, y en cuantizacion GGUF de 4 bits alrededor de 0,15-0,25 GB, estimaciones orientativas no confirmadas por el autor.
- GPU recomendadas: no disponible. Por su tamano, cualquier GPU con al menos 1-2 GB de VRAM deberia ser suficiente en teoria, pero no hay datos oficiales.
- Cabe en GPU de consumo: si, previsiblemente en cualquier GPU de consumo moderna (por ejemplo, series GTX/RTX con 4 GB o mas), aunque no hay confirmacion oficial.
- Opciones de despliegue: transformers (libreria declarada), llama.cpp/Ollama a traves de los pesos GGUF, y text-generation-inference segun los tags del Hub.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de rendimiento del modelo ni de alternativas comparables documentadas en la informacion proporcionada. Como referencia estructural, el propio modelo base Convergent-ch/Quasar-3.2-246M es el comparador natural, pero no se dispone de sus especificaciones completas ni de benchmarks.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Endas-2.5-Mini-Writer | 245,9M | No disponible | andromeda-license | Gated en Hugging Face |
| Quasar-3.2-246M (base) | ~246M (segun nombre) | No disponible | No disponible | No disponible |
| Alternativas de la misma categoria | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; al ser un modelo afinado en ingles sin documentacion de datos, no se puede evaluar la composicion del dataset ni los sesgos potenciales.
- Riesgo de alucinacion: no cuantificado; al no haber benchmarks publicados, no hay evidencia sobre su fiabilidad factual.
- Limitaciones de contexto o idioma: solo se declara soporte de ingles; la longitud de contexto no esta disponible, lo que impide planificar usos con contextos largos.
- Restricciones de licencia: la licencia "andromeda-license" (etiquetada como "other") no esta detallada en la informacion disponible; es necesario revisar los terminos completos antes de cualquier uso comercial. El acceso esta restringido (gated) y requiere aceptar condiciones en Hugging Face.
- Caveats para produccion: no hay benchmarks, no hay documentacion de entrenamiento ni de contexto, y el modelo tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validacion comunitaria. No se recomienda su uso en produccion sin evaluacion propia previa.
- El modelo base aparece referenciado como cuantizado en los metadatos, lo que puede implicar que el afinado se realizo sobre pesos cuantizados; no se detalla el impacto de esto en la calidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Convergent-ch/Endas-2.5-Mini-Writer
- Modelo base: https://huggingface.co/Convergent-ch/Quasar-3.2-246M
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la informacion disponible.
