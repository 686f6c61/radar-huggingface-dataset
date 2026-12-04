# anddyworld/mt_slm_ctx_compress-3b-120k

## Resumen
mt_slm_ctx_compress-3b-120k es un ajuste fino (fine-tuning) del modelo ibm-granite/granite-4.0-h-micro, publicado por el usuario anddyworld en Hugging Face. Se presenta como un modelo especializado para la "arena" Microtensor ctx_compress-3b-120k, un entorno o tarea concreta que la model card no detalla mas alla de remitir a un fichero `training/recipe.json`. El modelo conserva la arquitectura del original (etiquetada como granitemoehybrid) y cuenta con 3.191.396.096 parametros reales segun los pesos en safetensors.

La relevancia de esta ficha es limitada: se trata de un modelo derivado con muy poca documentacion publica, sin pipeline declarado, sin idiomas indicados y sin resultados de benchmarks. Su interes practico depende de que el consumidor conozca la tarea ctx_compress, presumiblemente orientada a compresion de contexto. La licencia Apache 2.0 y el hecho de partir de Granite 4.0 Micro facilitan su reutilizacion, pero la ausencia de datos de evaluacion obliga a validarlo antes de cualquier uso en produccion.

Al estar construido sobre Granite 4.0 H Micro de IBM, hereda las caracteristicas de esa familia (arquitectura hibrida con componentes MoE segun la etiqueta granitemoehybrid), aunque el autor no documenta cambios estructurales. El repositorio ocupa 6,4 GB y acumula 7 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | granitemoehybrid (herencia de ibm-granite/granite-4.0-h-micro) |
| Parametros totales | 3.191.396.096 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (el nombre sugiere 120k, sin confirmar) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento
El modelo parte de ibm-granite/granite-4.0-h-micro, un modelo de la familia Granite 4.0 de IBM cuya etiqueta en Hugging Face es granitemoehybrid, lo que indica una arquitectura hibrida con mezcla de expertos. El autor no documenta la configuracion interna (numero de expertos, dimension oculta, cabezas de atencion) ni si el ajuste fino modifico la estructura. Los pesos publicados suman 3.191.396.096 parametros, dato que conviene contrastar con la configuracion del modelo base, ya que no se especifica si todos los parametros son activos en cada paso.

Respecto al entrenamiento, la model card es minima: unicamente indica que se trata de un modelo especializado para la arena Microtensor ctx_compress-3b-120k y remite a `training/recipe.json` para conocer la receta. No se detalla el volumen de tokens, la composicion del dataset, el uso de RLHF o DPO, ni innovaciones tecnicas como decodificacion especulativa o atencion lineal. Toda esta informacion debe considerarse no disponible hasta que el autor la publique.

## Capacidades
- Generacion de texto y razonamiento: heredadas del modelo base Granite 4.0 H Micro, sin evaluacion publica especifica para este ajuste.
- Codigo y matematicas: presumiblemente presentes por herencia del base, pero no verificadas en esta version.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible; la model card no declara idiomas.
- Capacidades especiales: el nombre sugiere especializacion en compresion de contexto (ctx_compress) con ventana de 120k, pero no hay documentacion que lo confirme.

## Casos de uso
- Compresion de contexto en pipelines RAG: si la especializacion ctx_compress se confirma, el modelo podria resumir o comprimir pasajes largos antes de pasarlos a un modelo mayor, reduciendo coste de tokens en recuperacion aumentada.
- Preprocesado de documentos extensos: con una ventana potencial de 120k tokens, podria condensar contratos, informes o articulos cientificos en representaciones mas cortas para etapas posteriores.
- Fine-tuning experimental en entornos Microtensor: util para investigadores que trabajen en la arena ctx_compress-3b-120k y necesiten un punto de partida ya ajustado.
- Prototipado de agentes con contexto largo: como modelo pequeno (3,2B parametros) puede desplegarse en una sola GPU consumer para experimentar con flujos multi-paso antes de escalar a modelos mayores.
- Generacion de resumenes jerarquicos: combinado con un modelo base, podria encargarse de la primera pasada de resumen sobre documentos largos y delegar la sintesis final.
- Evaluacion comparativa de tecnicas de compresion: sirve como referencia reproducible para medir tecnicas de compresion de contexto frente al Granite 4.0 H Micro original.
- Despliegue en entornos con recursos limitados: sus 3,2B parametros permiten inferencia en GPUs de gama media para tareas de procesamiento de texto por lotes.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia en fp16: aproximadamente 6,4 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica se recomiendan 10-12 GB.
- VRAM estimada en cuantizacion de 8 bits: en torno a 3,5-4 GB de pesos, con margen para cache KV.
- VRAM estimada en cuantizacion de 4 bits: en torno a 2 GB de pesos, viable en GPUs consumer de 6-8 GB.
- GPU recomendadas: NVIDIA RTX 4090, RTX 3090, A10G, L4 o A100 para mayor throughput; tambien cabe en RTX 3060 de 12 GB en fp16 con contexto moderado.
- Cabe en GPU consumer: si, en tarjetas con 8 GB o mas en cuantizacion, y en 12-16 GB en fp16.
- Opciones de despliegue: vLLM, TGI, llama.cpp y Ollama si se generan pesos GGUF; el repositorio solo incluye safetensors, por lo que habria que convertirlos.
- Latencia y throughput: no disponibles; dependen del hardware y del backend.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| mt_slm_ctx_compress-3b-120k | 3,19B | no disponible (sugerido 120k) | Apache 2.0 | Ajuste especializado, sin benchmarks |
| ibm-granite/granite-4.0-h-micro | no disponible | no disponible | Apache 2.0 | Modelo base del que deriva |
| Qwen2.5-3B | 3,09B | 32k (128k en variantes) | Apache 2.0 | Alternativa generalista con benchmarks publicos |
| Llama-3.2-3B | 3,21B | 128k | Llama 3.2 Community License | Alternativa generalista, licencia con restricciones |

## Limitaciones y advertencias
- Documentacion practicamente inexistente: sin pipeline, idiomas, contexto ni receta de entrenamiento publicados.
- Sin benchmarks: no hay evidencia publica de que el ajuste mejore al modelo base en la tarea declarada.
- Riesgo de alucinacion: inherente a los modelos generativos; sin evaluacion especifica no puede acotarse.
- Sesgos: desconocidos; dependen del dataset de ajuste, que no se documenta.
- Contexto: el sufijo 120k sugiere una ventana de 120.000 tokens, pero no esta confirmado en la model card ni en la configuracion publicada.
- Licencia Apache 2.0: permite uso comercial, pero el consumidor debe verificar que los datos de ajuste no introduzcan restricciones adicionales.
- Madurez: 7 descargas y 0 likes indican un modelo muy reciente y sin validacion por la comunidad; no recomendable en produccion sin pruebas propias.
- Dependencia del modelo base: cualquier limitacion de Granite 4.0 H Micro se hereda en este ajuste.

## Enlaces
- Hugging Face: https://huggingface.co/anddyworld/mt_slm_ctx_compress-3b-120k
- Modelo base: https://huggingface.co/ibm-granite/granite-4.0-h-micro
- Receta de entrenamiento (referenciada en la model card, no verificada): `training/recipe.json` dentro del repositorio
