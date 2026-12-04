# estrema/sn92-r2-j

## Resumen

estrema/sn92-r2-j es un ajuste fino (finetune) del modelo MachinePulseAI/karpo-decision-31B, publicado por el usuario estrema en Hugging Face. Se distribuye como un checkpoint de 31.273.088.876 parametros (aproximadamente 31,3 mil millones) en formato safetensors, con un tamano de repositorio de 62,6 GB, lo que sugiere pesos en precision bf16/fp16. La model card asociada no aporta informacion sobre arquitectura, datos de entrenamiento ni capacidades, por lo que la mayor parte de las especificaciones deben inferirse del modelo base o marcarse como no disponibles.

El modelo esta etiquetado con los terminos gemma4, reax, bittensor y sn92, lo que indica que forma parte del ecosistema de subredes de Bittensor (SN92) y que probablemente se apoya en la familia Gemma 4 de Google como arquitectura subyacente, aunque esta afiliacion no se confirma de forma explicita en la informacion proporcionada. El prefijo "reax" sugiere un pipeline de razonamiento y accion (reasoning and acting) orientado a agentes. El modelo base, karpo-decision-31B, es un modelo de decision de 31B de MachinePulseAI, presumiblemente disenado para tareas de toma de decisiones o seleccion de acciones.

La relevancia de esta ficha es limitada pero concreta: se trata de un checkpoint derivado, con licencia Apache 2.0, acceso restringido (gated) y solo 7 descargas en el momento de la consulta, lo que lo situa en una fase muy temprana de publicacion. Resulta util para quienes sigan el ecosistema Bittensor o quieran evaluar ajustes finos sobre karpo-decision-31B, pero no debe considerarse un modelo con documentacion suficiente para produccion sin una evaluacion propia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (etiqueta gemma4; presumiblemente transformer decoder-only, sin confirmar) |
| Parametros totales | 31.273.088.876 (~31,3B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en la model card; el formato safetensors permite cuantizacion posterior a GGUF, AWQ o GPTQ, pero no se documenta |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (repo de 62,6 GB) |
| Modelo base | MachinePulseAI/karpo-decision-31B |
| Acceso | restringido (gated), requiere aceptar condiciones en Hugging Face |
| Descargas / likes | 7 / 0 |
| Fecha de creacion | 2026-11-29 |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna del modelo en la documentacion proporcionada. La etiqueta gemma4 sugiere que el modelo base emplea la arquitectura de la familia Gemma 4 de Google, que en sus variantes conocidas es un transformer decoder-only con atencion por ventanas deslizantes y atencion global alternadas, pero esta afirmacion no puede confirmarse para este checkpoint concreto. El numero de parametros (31,3B) es coherente con un modelo denso de esa escala, aunque no se descarta una configuracion MoE; la informacion disponible no lo especifica.

Tampoco se detallan los datos de entrenamiento del ajuste fino: numero de tokens, composicion del dataset, uso de RLHF, DPO o cualquier otra tecnica de alineacion. La etiqueta reax apunta a un entrenamiento orientado a razonamiento y accion, posiblemente con trayectorias de agente y ejemplos de tool calling, pero se trata de una inferencia a partir del tag, no de un dato documentado. El modelo base karpo-decision-31B, de MachinePulseAI, indica por su nombre un enfoque en tareas de decision, lo que reforzaria ese caracter orientado a agentes. No hay informacion sobre innovaciones tecnicas como decodificacion especulativa, atencion lineal o modos de pensamiento extendido.

## Capacidades

- Generacion de texto y razonamiento: capacidad esperable por herencia del modelo base de 31B, aunque no documentada en la model card.
- Razonamiento orientado a decision: el nombre del modelo base (karpo-decision-31B) y la etiqueta reax sugieren soporte para seleccion de acciones y razonamiento multi-paso, sin confirmacion oficial.
- Tool calling / function calling: plausible por el tag reax, no documentado.
- Soporte de agentes: plausible por el contexto Bittensor/SN92 y el tag reax, no documentado.
- Capacidades multilingues: no disponibles.
- Capacidades especiales (vision, audio, thinking mode): no disponibles.
- Codigo y matematicas: no documentado; depende de las capacidades heredadas del modelo base, que no se detallan.

## Casos de uso

- Evaluacion de ajustes finos sobre karpo-decision-31B: investigadores que ya trabajen con el modelo base pueden comparar este checkpoint frente al original en tareas de decision, midiendo si el ajuste de estrema mejora la seleccion de acciones en sus propios conjuntos de validacion.
- Experimentacion en el ecosistema Bittensor (SN92): participantes de la subred pueden evaluar el modelo como candidato para tareas de mineria o validacion, siempre que acepten las condiciones de acceso y verifiquen el rendimiento con sus propias metricas.
- Prototipado de agentes con razonamiento y accion: si se confirma el caracter reax, el modelo podria integrarse en bucles de agente que requieran decidir la siguiente accion a partir de observaciones, aunque la falta de documentacion obliga a validar el comportamiento antes de usarlo.
- Generacion de texto asistida en dominios de decision: aplicaciones internas donde se necesite resumir opciones, puntuar alternativas o justificar una eleccion, aprovechando los 31B de parametros para mantener coherencia en contextos moderadamente largos (longitud exacta no disponible).
- Base para cuantizacion y despliegue en local: al estar en safetensors, puede convertirse a GGUF y ejecutarse con llama.cpp u Ollama en equipos con suficiente memoria, lo que permite probarlo sin infraestructura de datacenter.
- Investigacion sobre linaje de modelos: util para estudiar como se comportan los finetunes de la familia Gemma 4 en tareas de decision y comparar con otros derivados de karpo-decision-31B publicados en Hugging Face.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16/fp16: aproximadamente 62-64 GB solo para pesos, mas overhead de activaciones y cache KV; se recomienda un minimo de 80 GB para contexto corto.
- VRAM estimada con cuantizacion de 8 bits: en torno a 32-35 GB, viable en una A100 40GB o en dos RTX 4090.
- VRAM estimada con cuantizacion de 4 bits: en torno a 17-20 GB, potencialmente ejecutable en una RTX 4090 (24 GB) con contexto limitado.
- GPU recomendadas: H100 80GB, A100 80GB para precision completa; A100 40GB o 2x RTX 4090 para 8 bits; RTX 4090 o RTX 3090 para 4 bits.
- Cabe en GPU de consumo: si, en RTX 4090/3090 con cuantizacion 4 bits y contexto reducido; no en bf16.
- Opciones de despliegue: vLLM y TGI para precision completa o FP8 en servidor; llama.cpp y Ollama tras conversion a GGUF; no se documentan integraciones oficiales.
- Latencia y throughput estimados: no disponibles; dependen de la GPU, la cuantizacion y la longitud de contexto, que no se conoce.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Acceso | Notas |
|---|---|---|---|---|---|
| estrema/sn92-r2-j | ~31,3B | no disponible | Apache 2.0 | Gated | Finetune de karpo-decision-31B, sin benchmarks |
| MachinePulseAI/karpo-decision-31B | ~31B (presumible) | no disponible | no disponible | no disponible | Modelo base del que deriva este checkpoint |
| Gemma 4 (variante de 31B, si existe) | no disponible | no disponible | no disponible | no disponible | Arquitectura de referencia segun la etiqueta gemma4 |

La comparativa con alternativas de la misma categoria no puede completarse con datos verificables: no se dispone de especificaciones del modelo base ni de las variantes de Gemma 4 a las que apunta la etiqueta. Cualquier comparacion de rendimiento seria especulativa.

## Limitaciones y advertencias

- Documentacion practicamente inexistente: la model card no describe arquitectura, entrenamiento, idiomas ni capacidades, lo que impide garantizar su comportamiento en produccion.
- Acceso restringido (gated): es necesario aceptar condiciones en Hugging Face antes de descargar los pesos, lo que anade friccion a cualquier evaluacion.
- Riesgo de alucinacion: inherente a los modelos de 31B sin datos de alineacion documentados; no hay informacion sobre RLHF o DPO que lo mitigue.
- Sesgos desconocidos: al no publicarse la composicion del dataset de entrenamiento, no es posible evaluar sesgos de genero, idioma o dominio.
- Idiomas no especificados: no se puede asumir soporte de castellano ni de otros idiomas distintos del que use el modelo base.
- Longitud de contexto desconocida: limita el diseno de aplicaciones con documentos largos o conversaciones multi-turno extensas.
- Licencia Apache 2.0: permite uso comercial y modificacion, pero el acceso gated y la falta de garantias del autor trasladan al usuario toda la responsabilidad sobre el comportamiento del modelo.
- Madurez muy baja: 7 descargas y 0 likes en el momento de la consulta; no hay evidencia de comunidad, issues resueltos ni validacion independiente.
- Posible dependencia del ecosistema Bittensor: si el modelo se entreno para tareas especificas de la subred SN92, su rendimiento fuera de ese contexto puede degradarse.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/estrema/sn92-r2-j
- Modelo base: https://huggingface.co/MachinePulseAI/karpo-decision-31B
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la informacion proporcionada.
