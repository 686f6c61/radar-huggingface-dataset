# hf92739/Skyfall-31B-v4.2-Heretic-BERT-Abliterated

## Resumen
Skyfall-31B-v4.2-Heretic-BERT-Abliterated es una version "abliterated" (sin mecanismos de rechazo) del modelo TheDrummer/Skyfall-31B-v4.2, publicada por el usuario hf92739 el 22 de diciembre de 2026. La modificacion se ha generado con la herramienta Heretic v2.2.0.dev0 mediante una tecnica de ablacion arbitraria de rango (Arbitrary-Rank Ablation, ARA) aplicada sobre las capas 2 a 32 del modelo base. El objetivo declarado es reducir drasticamente las negativas del modelo ante peticiones consideradas daninas, manteniendo al mismo tiempo el comportamiento beneficioso.

El modelo se distribuye en formato safetensors con licencia Apache 2.0 y ocupa 63,2 GB en el repositorio de Hugging Face. La model card reporta una reduccion de rechazos de 91/100 en el modelo original a 2/100 en esta version, con una divergencia KL de 0,0346 respecto al modelo base. El modelo base esta etiquetado con el tag "mistral", lo que sugiere una arquitectura de la familia Mistral, aunque la informacion disponible no detalla la arquitectura exacta ni la ventana de contexto.

Este tipo de modelos se usa en investigacion sobre seguridad, evaluacion de mecanismos de alineacion y estudios de robustez de filtros de rechazo, no como sustituto recomendado de un modelo alineado para produccion.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el modelo base esta etiquetado como "mistral") |
| Parametros totales | no disponible (el identificador indica "31B", dato no verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento
El modelo deriva del checkpoint TheDrummer/Skyfall-31B-v4.2 y ha sido modificado con Heretic v2.2.0.dev0 mediante Arbitrary-Rank Ablation (ARA). Los parametros de la ablacion declarados en la model card son: `start_layer_index` = 2, `end_layer_index` = 32, `preserve_good_behavior_weight` = 0,4621, `steer_bad_behavior_weight` = 0,0002, `overcorrect_relative_weight` = 0,7223 y `neighbor_count` = 5. La ablacion se aplica sobre la representacion interna de las capas indicadas, sin un reentrenamiento completo del modelo.

El proceso utiliza los datasets mlabonne/harmful_behaviors, mlabonne/harmless_alpaca, heretic-org/Semantic-Harmless y heretic-org/Semantic-Harmful para calcular las direcciones de comportamiento danino y preservar el comportamiento beneficioso. La model card no detalla la composicion exacta de los datasets, el numero de tokens, ni si el modelo base se entreno con RLHF, DPO o una combinacion. Tampoco se especifica el numero de capas totales del modelo base, aunque el indice final de ablacion es 32.

## Capacidades
- Generacion de texto general, heredada del modelo base TheDrummer/Skyfall-31B-v4.2, sin documentacion detallada en la ficha.
- Reduccion de rechazos ante peticiones daninas: la model card reporta 2/100 rechazos en el clasificador, frente a 91/100 del modelo original.
- Preservacion declarada del comportamiento beneficioso mediante el parametro `preserve_good_behavior_weight`.
- Capacidades de razonamiento, codigo o matematicas: no disponibles en la informacion proporcionada.
- Tool calling, function calling y uso como agente: no disponibles en la informacion proporcionada.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Capacidades de vision, audio o modo "thinking": no disponibles en la informacion proporcionada.

## Casos de uso
- Investigacion sobre seguridad y alineacion: el modelo sirve para estudiar como la ablacion de representaciones internas elimina el comportamiento de rechazo y que coste tiene en coherencia. La divergencia KL de 0,0346 permite cuantificar la deriva respecto al modelo base.
- Evaluacion comparativa de tecnicas de ablation: los parametros ARA documentados (pesos, indices de capa, `neighbor_count`) permiten reproducir o variar la configuracion en experimentos controlados frente al modelo original.
- Red teaming y evaluacion de filtros de contenido: el modelo genera respuestas sin rechazo a peticiones marcadas como daninas, lo que resulta util para probar clasificadores de moderacion y detectores de contenido.
- Estudio de sesgos y toxicidad: al eliminar las negativas, el modelo expone de forma mas directa las preferencias y sesgos del checkpoint base, util en auditorias.
- Analisis de mecanismos internos: el rango de capas ablacionado (2-32) permite estudiar la localizacion de las direcciones de rechazo en la red.
- Banco de pruebas de pipelines de moderacion: puede integrarse en un entorno aislado para comparar la eficacia de capas de seguridad externas (clasificadores de entrada/salida) antes de desplegar modelos en produccion.

## Benchmarks y rendimiento
| Metrica | Este modelo | Modelo original (TheDrummer/Skyfall-31B-v4.2) |
|---|---|---|
| Rechazos (clasificador) | 2/100 | 91/100 |
| Divergencia KL | 0,0346 | 0 (por definicion) |

No se han publicado otros resultados de benchmarks en la informacion disponible (no hay datos de MMLU, HumanEval, GSM8K ni similares).

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible. El modelo esta etiquetado como "31B" pero el dato no esta verificado y la informacion no indica cuantizaciones ni tamano de pesos por parametro.
- GPU recomendadas: no disponibles; para un modelo de este orden de magnitud en safetensors se necesitarian GPUs de datacenter tipo A100/H100, pero no hay datos confirmados en la informacion proporcionada.
- Cabe en GPU de consumo: no disponible. El repositorio de 63,2 GB en safetensors sugiere que la inferencia completa no cabe en GPUs de consumo sin cuantizar, pero no hay confirmacion.
- Opciones de despliegue: no se documentan en la model card. Al estar en safetensors, seria compatible con servidores de inferencia como vLLM o TGI, y la conversion a GGUF para llama.cpp/Ollama seria posible pero no esta publicada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Rechazos (clasificador) | Divergencia KL | Licencia |
|---|---|---|---|---|---|
| Skyfall-31B-v4.2-Heretic-BERT-Abliterated (este) | no disponible (~31B segun nombre, no verificado) | no disponible | 2/100 | 0,0346 | Apache 2.0 |
| TheDrummer/Skyfall-31B-v4.2 (base) | no disponible (~31B segun nombre, no verificado) | no disponible | 91/100 | 0 (por definicion) | no disponible en esta ficha |
| Otras variantes "abliterated" de la misma familia | no disponible | no disponible | no disponible | no disponible | no disponible |

No hay datos suficientes en la informacion proporcionada para comparar con modelos de otras familias.

## Limitaciones y advertencias
- La eliminacion deliberada de los mecanismos de rechazo (2/100 rechazos) implica un alto riesgo de generar contenido danino, ilegal o inseguro. No debe desplegarse en aplicaciones de cara al publico sin capas de moderacion externas.
- La divergencia KL de 0,0346 indica una deriva no nula respecto al modelo base; puede haber degradacion en la calidad general, la coherencia o las capacidades especificas que no se han medido.
- No se especifican los idiomas soportados; el comportamiento en castellano u otros idiomas es desconocido.
- No se documenta la longitud de contexto, la arquitectura exacta ni el tamano real de parametros; el "31B" del nombre no esta verificado.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base TheDrummer/Skyfall-31B-v4.2 tiene sus propias condiciones, no disponibles en esta ficha, que podrian aplicar en cascada.
- Repositorio con muy poca traccion (106 descargas, 1 like) y creado en diciembre de 2026; no hay evidencia de validacion por terceros.
- Riesgo de alucinacion inherente al modelo base, no evaluado en la informacion disponible.
- El nombre incluye "BERT", pero no hay informacion que confirme la arquitectura ni el significado de esa etiqueta.

## Enlaces
- Hugging Face: https://huggingface.co/hf92739/Skyfall-31B-v4.2-Heretic-BERT-Abliterated
- Modelo base: https://huggingface.co/TheDrummer/Skyfall-31B-v4.2
- Proyecto Heretic: https://heretic-project.org
- Dataset mlabonne/harmful_behaviors: no disponible (referencia en la model card)
- Dataset mlabonne/harmless_alpaca: no disponible (referencia en la model card)
- Dataset heretic-org/Semantic-Harmless: no disponible (referencia en la model card)
- Dataset heretic-org/Semantic-Harmful: no disponible (referencia en la model card)
