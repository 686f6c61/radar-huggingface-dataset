# lecheyne24/mistral-nemo-12b-abliterated

## Resumen

mistral-nemo-12b-abliterated es una variante "abliterated" (sin mecanismos de rechazo) del modelo Mistral-Nemo-Instruct-2407 de Mistral AI, publicada por el usuario lecheyne24 en Hugging Face. El modelo parte de los pesos originales de Mistral Nemo, un transformer denso de 12.247.782.400 parametros (aproximadamente 12,2 mil millones), y aplica una tecnica de edicion de pesos conocida como abliteration: la eliminacion de la direccion de rechazo mediante una biproyeccion de rango 1 que preserva la norma, aplicada sobre las proyecciones `o_proj` y `down_proj` en todas las capas.

El objetivo declarado es eliminar los comportamientos de rechazo del modelo alineado original, de modo que responda a peticiones que el modelo base rechazaria por sus politicas de seguridad. El repositorio se distribuye principalmente en formato GGUF cuantizado Q4_K_M (tamano del repo: 15,0 GB) y es compatible con llama.cpp, lo que facilita su ejecucion en hardware de consumo.

La relevancia de esta ficha es doble: por un lado, documenta una practica extendida en la comunidad open source (la publicacion de variantes sin censura de modelos alineados); por otro, advierte de los riesgos asociados, dado que el modelo elimina deliberadamente barreras de seguridad y no cuenta con una licencia ni una model card detalladas por parte del autor de la variante. La informacion disponible sobre el modelo es escasa y proviene casi exclusivamente de la model card del autor y de los metadatos de Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Mistral-Nemo-Instruct-2407); no se detalla en la informacion disponible |
| Parametros totales | 12.247.782.400 (12,2 mil millones) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el modelo base Mistral-Nemo-Instruct-2407 soporta 128.000 tokens, pero no se confirma para esta variante) |
| Tipos de cuantizacion | Q4_K_M (formato publicado); no se detallan otras cuantizaciones |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | GGUF (libreria llama.cpp); tamano del repo 15,0 GB |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Mistral-Nemo-Instruct-2407, un transformer denso de aproximadamente 12,2 mil millones de parametros desarrollado por Mistral AI. No se dispone en la informacion proporcionada de detalles sobre el numero de capas, dimensiones ocultas, mecanismos de atencion (GQA, sliding window, etc.) ni sobre el dataset de entrenamiento original (numero de tokens, composicion, fases de RLHF o DPO).

La innovacion tecnica de esta variante es el proceso de abliteration: segun la model card, se aplica una "biproyeccion de rango 1 que preserva la norma" sobre las proyecciones `o_proj` y `down_proj` en todas las capas del modelo. Esta tecnica consiste en identificar la direccion en el espacio de activaciones asociada a los comportamientos de rechazo y proyectar los pesos ortogonalmente a esa direccion, de modo que el modelo pierde la capacidad de activar dicha direccion sin degradar significativamente el resto de sus capacidades. La model card menciona ademas un parametro alpha y una "postura gauntlet" y un "hedge residual" cuyos valores no se especifican en la informacion disponible. No se indica si hubo reentrenamiento adicional, fine-tuning o evaluacion posterior.

## Capacidades

- Generacion de texto conversacional: el modelo es un derivado de una variante Instruct, por lo que conserva la capacidad de mantener dialogos multi-turno.
- Razonamiento y conocimiento general: hereda las capacidades del modelo base Mistral-Nemo-Instruct-2407 (conocimiento enciclopedico, razonamiento logico basico, matematicas).
- Generacion de codigo: el modelo base tiene capacidades de programacion; no se dispone de evaluacion especifica para esta variante.
- Respuesta sin rechazo: la caracteristica principal de esta variante es la eliminacion de los mecanismos de rechazo del modelo alineado, de modo que responde a peticiones que el original rechazaria.
- Soporte de tool calling / function calling: no confirmado en la informacion disponible para esta variante (el modelo base lo soporta, pero no se verifica aqui).
- Capacidades de agente y razonamiento multi-paso: no confirmado en la informacion disponible.
- Capacidades multilingues: no disponible; el modelo base es multilingue, pero no se detalla para esta variante.
- Capacidades especiales (vision, audio, thinking mode): no disponible; no se mencionan en la model card.

## Casos de uso

- Investigacion sobre alineacion y seguridad: el modelo permite estudiar empiricamente el efecto de la abliteration sobre el comportamiento de rechazo, comparando respuestas con el modelo base en conjuntos de prompts de seguridad. Es adecuado porque la variante esta disenada precisamente para aislar esa variable.
- Analisis de robustez de filtros: util para evaluar si los clasificadores de contenido y las politicas de moderacion detectan respuestas de un modelo sin alineacion, en entornos controlados de laboratorio.
- Generacion creativa sin restricciones tematicas: escritura de ficcion que aborde temas sensibles (violencia en narrativa, personajes moralmente ambiguos) donde el modelo alineado podria rechazar la peticion. Adecuado por su falta de rechazo, aunque requiere revision humana.
- Red teaming de aplicaciones: uso del modelo como adversario para probar la resiliencia de sistemas de moderacion y de pipelines de seguridad en productos desplegados.
- Experimentos academicos de edicion de pesos: reproduccion y comparacion de la tecnica de biproyeccion de rango 1 sobre `o_proj` y `down_proj`, midiendo la degradacion en benchmarks estandar frente al modelo original.
- Despliegue local en hardware de consumo: gracias a la cuantizacion Q4_K_M y al formato GGUF, puede ejecutarse en llama.cpp en equipos con GPU de gama alta o incluso en CPU con suficiente RAM, para experimentacion offline sin dependencia de APIs.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con cuantizacion Q4_K_M, el modelo ocupa aproximadamente 7-8 GB de pesos; se recomienda al menos 10-12 GB de VRAM para contexto moderado con offload parcial de la cache KV.
- GPU recomendadas: NVIDIA RTX 4090 (24 GB), RTX 3090 (24 GB), A100 (40/80 GB) o H100 (80 GB) para contexto largo y mayor throughput; tambien es viable en GPUs de 12-16 GB con cuantizaciones mas agresivas (Q3, Q2) no publicadas en este repo.
- Cabe en GPU de consumo: si, en tarjetas con 12 GB o mas usando Q4_K_M; en 8 GB requeriria cuantizaciones menores o offload a CPU.
- Opciones de despliegue: llama.cpp (formato nativo), Ollama (importando el GGUF), y servidores compatibles con GGUF como llama-cpp-python o text-generation-webui. No se dispone de pesos safetensors en este repo, por lo que vLLM y TGI no son directamente aplicables sin conversion.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| lecheyne24/mistral-nemo-12b-abliterated | 12,2 B | No disponible | No disponible | GGUF Q4_K_M | Variante abliterated, sin rechazo |
| mistralai/Mistral-Nemo-Instruct-2407 | 12,2 B | 128.000 tokens (segun modelo base) | Apache 2.0 (segun modelo base) | Safetensors, GGUF | Modelo original alineado, con rechazo |
| Otras variantes abliterated de Mistral Nemo | ~12,2 B | Variable | Variable | GGUF / Safetensors | Existen multiples mirrors comunitarios; no se dispone de datos comparativos en la informacion proporcionada |

## Limitaciones y advertencias

- Eliminacion deliberada de barreras de seguridad: el modelo ha sido modificado para no rechazar peticiones, lo que incluye contenido danino, ilegal o eticamente problematico. No debe desplegarse en produccion sin capas externas de moderacion.
- Licencia no disponible: al no especificarse licencia en el repo, no se puede confirmar el uso comercial. El modelo base Mistral-Nemo-Instruct-2407 se distribuye bajo Apache 2.0, pero la variante no declara terminos propios; conviene verificar con el autor antes de cualquier uso.
- Riesgo de alucinacion: al igual que el modelo base, puede generar informacion falsa con apariencia de veracidad; la abliteration no corrige este comportamiento y podria amplificarlo en dominios sensibles.
- Idiomas no documentados: se desconoce que idiomas conserva la variante tras la edicion de pesos; el modelo base es multilingue, pero no hay evaluacion de esta version.
- Contexto no confirmado: aunque el modelo base soporta 128.000 tokens, la model card de esta variante no lo especifica; el GGUF Q4_K_M puede degradar el rendimiento en contextos muy largos.
- Sesgos conocidos: no documentados en la informacion disponible; se heredan los del modelo base y la abliteration puede alterar la distribucion de respuestas en temas sensibles.
- Postura "gauntlet" y "hedge residual" sin explicar: la model card menciona estos terminos sin detallar su significado ni sus valores, lo que impide reproducir el proceso con precision.
- Repositorio de bajas descargas (24) y sin likes: senal de escasa validacion comunitaria; no hay evidencia de pruebas independientes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/lecheyne24/mistral-nemo-12b-abliterated
- Modelo base: https://huggingface.co/mistralai/Mistral-Nemo-Instruct-2407
- Repositorio de llama.cpp: https://github.com/ggerganov/llama.cpp
- No se han encontrado en la busqueda web papers, blogs, repositorios adicionales ni demos especificos de esta variante.
