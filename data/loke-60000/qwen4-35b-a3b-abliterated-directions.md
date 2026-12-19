# Loke-60000/Qwen4-35B-A3B-abliterated-directions

## Resumen

Qwen4-35B-A3B-abliterated-directions es una variante "abliterated" del modelo Qwen4-35B-A3B de Qwen, publicada por el usuario Loke-60000 en Hugging Face. La abliteration es una tecnica de edicion de pesos que elimina (o reduce) la direccion de rechazo aprendida durante el alineamiento, de modo que el modelo responde a peticiones que el modelo base rechazaria por politicas de seguridad. En este caso, el autor indica que se han aplicado "abliteration directions", es decir, direcciones de ablacion calculadas para el modelo base.

El modelo base, Qwen4-35B-A3B, es un modelo de arquitectura Mixture of Experts (MoE) con 35.000 millones de parametros totales y aproximadamente 3.000 millones activos por token, segun la nomenclatura estandar de Qwen (A3B indica parametros activos). La ficha se publica con licencia Apache 2.0 y acceso restringido (gated), lo que obliga a aceptar condiciones en Hugging Face antes de descargar los pesos.

La relevancia de esta publicacion es limitada: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, un tamano de 0.0 GB (lo que sugiere que los pesos no estan subidos o que el repo solo contiene metadatos/configuracion), y no se proporciona informacion sobre idiomas, pipeline ni resultados de evaluacion. Debe tratarse como una publicacion experimental sin validacion publica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE), derivada de Qwen4-35B-A3B (detalles internos no disponibles) |
| Parametros totales | 35.000 millones (segun nomenclatura 35B) |
| Parametros activos | aproximadamente 3.000 millones (segun nomenclatura A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible (el repo reporta 0.0 GB) |

## Arquitectura y entrenamiento

La arquitectura subyacente corresponde a Qwen4-35B-A3B, un transformer con capas de mezcla de expertos (MoE) en las que se activan aproximadamente 3.000 millones de parametros por token sobre un total de 35.000 millones. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si el modelo base utilizo RLHF, DPO u otras tecnicas de alineamiento.

Sobre el modelo base se ha aplicado una edicion de pesos de tipo abliteration. Esta tecnica identifica una direccion en el espacio de activaciones asociada al comportamiento de rechazo y proyecta los pesos ortogonalmente a esa direccion, reduciendo la probabilidad de respuestas negativas ante peticiones sensibles. El autor menciona "abliteration directions", lo que sugiere que las direcciones se calcularon especificamente para este modelo base en lugar de reutilizarse de otro. No se documenta el metodo exacto (por ejemplo, diferencias de medias entre prompts daninos y benignos, o tecnicas como refusal direction removal), ni el impacto en capacidades generales. El modelo base declarado incluye tambien orcarouter/Qwen4-35B-A3B-abliterated, lo que indica que esta variante parte de una abliteration previa.

## Capacidades

- Generacion de texto y razonamiento: heredadas del modelo base Qwen4-35B-A3B, aunque no verificadas en esta publicacion.
- Codigo y matematicas: presumiblemente presentes por herencia del modelo base, sin datos de evaluacion disponibles.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles (el campo de idiomas esta vacio en la model card).
- Modo thinking: no disponible.
- Vision o audio: no disponible.
- Comportamiento sin rechazo: la abliteration reduce las negativas del modelo base ante peticiones sensibles, lo que constituye la capacidad diferencial de esta variante.

## Casos de uso

- Investigacion sobre seguridad y alineamiento: el modelo permite estudiar como la abliteration afecta a la distribucion de respuestas, comparando directamente con el modelo base Qwen4-35B-A3B y con la variante orcarouter/Qwen4-35B-A3B-abliterated. Es util para medir la degradacion de capacidades tras la edicion de pesos.
- Evaluacion de robustez de filtros: sirve como modelo de prueba para validar sistemas de moderacion y clasificadores de contenido, ya que genera respuestas que un modelo alineado rechazaria y permite comprobar si las capas de seguridad externas las detectan.
- Red teaming controlado: en entornos de auditoria autorizada, se puede usar para generar casos adversarios y estudiar vectores de ataque contra sistemas desplegados.
- Experimentos de interpretabilidad: las direcciones de ablacion calculadas permiten analizar que componentes del modelo codifican el comportamiento de rechazo, comparando activaciones entre el modelo base y la variante editada.
- Generacion creativa sin restricciones de estilo: en aplicaciones donde el modelo base rechaza contenido por precaucion excesiva (ficcion, dialogos dramaticos, temas sensibles), la variante puede ofrecer respuestas mas directas, siempre que el uso cumpla la legislacion aplicable.
- Benchmarking de cuantizacion: si se publican pesos, permite comparar el efecto de la abliteration bajo distintas cuantizaciones (GGUF, AWQ, etc.) frente al modelo base, aunque actualmente el repo reporta 0.0 GB y no hay pesos verificables.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Como referencia general para un modelo MoE de 35B totales y 3B activos, la inferencia en precision completa requeriria del orden de 70 GB en BF16, mientras que cuantizaciones de 4 bits rondarian los 18-20 GB; estos calculos son estimaciones genericas y no estan confirmados para este modelo.
- GPU recomendadas: no disponible.
- Cabe en consumer GPU: no disponible; dependeria de la cuantizacion y de si los pesos llegan a publicarse.
- Opciones de despliegue: no disponible (no se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Loke-60000/Qwen4-35B-A3B-abliterated-directions | 35B totales / 3B activos | no disponible | Apache 2.0 | Gated, repo de 0.0 GB | Variante abliterated experimental, 0 descargas |
| Qwen/Qwen4-35B-A3B | 35B totales / 3B activos | no disponible | Apache 2.0 (segun tag del repo) | Modelo base | Alineado, sin edicion de rechazo |
| orcarouter/Qwen4-35B-A3B-abliterated | 35B totales / 3B activos | no disponible | no disponible | Modelo base declarado | Abliteration previa sobre la que se construye esta variante |

No se dispone de datos de rendimiento para establecer comparaciones cuantitativas entre estas variantes.

## Limitaciones y advertencias

- La abliteration elimina o reduce el comportamiento de rechazo, por lo que el modelo puede generar contenido danino, ilegal o inseguro; no debe desplegarse en produccion sin capas de moderacion externas.
- Riesgo de alucinacion: no evaluado en esta publicacion; la edicion de pesos puede degradar capacidades generales del modelo base.
- El repositorio reporta 0.0 GB, por lo que los pesos pueden no estar disponibles o estar incompletos; no es posible verificar el modelo.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face, lo que anade friccion para su uso.
- Sin informacion sobre idiomas soportados, contexto maximo ni formato de pesos.
- Sin resultados de benchmarks publicados; no hay evidencia de que las capacidades del modelo base se conserven tras la abliteration.
- La licencia Apache 2.0 permite uso comercial, pero el uso de un modelo sin filtros de seguridad puede incumplir normativas (por ejemplo, la Ley de IA de la UE o terminos de servicio de plataformas) segun el contexto de despliegue.
- Publicacion con 0 descargas y 0 likes: sin validacion comunitaria ni mantenimiento conocido.
- No se documenta el metodo exacto de abliteration ni las direcciones utilizadas, lo que dificulta la reproducibilidad.

## Enlaces

- Hugging Face: https://huggingface.co/Loke-60000/Qwen4-35B-A3B-abliterated-directions
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante abliterated previa: https://huggingface.co/orcarouter/Qwen4-35B-A3B-abliterated
