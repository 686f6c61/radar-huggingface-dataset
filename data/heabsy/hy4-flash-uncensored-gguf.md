# heabsy/Hy4-flash-Uncensored-GGUF

## Resumen

Hy4-flash-Uncensored-GGUF es una distribucion en formato GGUF del modelo Hy4-flash-Uncensored, una variante "abliterated" (con la mayoria de los rechazos integrados eliminados) del modelo base de la familia Hunyuan Hy4-flash, publicada por el usuario heabsy. El modelo conserva la arquitectura Mixture-of-Experts (MoE) del original, con aproximadamente 218.900 millones de parametros totales segun los metadatos del Hub, y esta pensado para su ejecucion en llama.cpp. La model card declara capacidades de razonamiento, tool calling, contexto largo y entrada multimodal de imagen y texto.

La relevancia de esta publicacion es doble: por un lado, ofrece una cuantizacion lista para usar de un modelo MoE de gran tamano en un ecosistema (GGUF/llama.cpp) donde este tipo de modelos no suele estar disponible de forma inmediata; por otro, la variante "uncensored" elimina gran parte de las negativas aprendidas por alineamiento, lo que interesa a investigadores que estudian comportamiento de modelos sin filtros. El repositorio ocupa 744 GB, lo que refleja la presencia de multiples niveles de cuantizacion del modelo completo.

La licencia es propia (Heabsy Model License), con acceso condicionado mediante gate en Hugging Face, y hereda terminos adicionales de la Tencent Hy License para servicios alojados a gran escala. El modelo esta etiquetado para ingles, chino y multilingue, y no se han publicado resultados de benchmarks en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE), transformer, segun etiquetas del modelo |
| Parametros totales | 218.938.353.741 (aproximadamente 218,9 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (etiquetado como long-context) |
| Tipos de cuantizacion | no disponible (repositorio GGUF de 744 GB, niveles concretos no especificados) |
| Idiomas soportados | ingles, chino, multilingue |
| Licencia | heabsy-model-license (licencia propia, con terminos heredados de Tencent Hy License) |
| Formato de pesos | GGUF (para llama.cpp) |

## Arquitectura y entrenamiento

La informacion disponible indica que el modelo sigue una arquitectura Mixture-of-Experts, heredada del modelo base Hunyuan Hy4-flash, con unos 218,9 mil millones de parametros totales. Al tratarse de una variante "abliterated", el proceso de publicacion implica una modificacion de los pesos orientada a suprimir el comportamiento de rechazo aprendido durante el alineamiento, aunque la model card no detalla la tecnica concreta empleada (por ejemplo, si se aplico una direccion de abliteracion calculada a partir de pares de activaciones o un ajuste supervisado).

No se especifican en la informacion proporcionada el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo etapas de RLHF o DPO en el modelo original. Tampoco se detallan innovaciones tecnicas como decodificacion especulativa o mecanismos de atencion lineal. La model card si menciona soporte de tool calling y razonamiento, lo que sugiere que el modelo base fue entrenado con datos de instrucciones y agentes, pero los detalles concretos no estan disponibles.

## Capacidades

- Generacion de texto y razonamiento multi-paso, con etiquetas think segun la model card.
- Entrada multimodal de imagen y texto (pipeline image-text-to-text).
- Tool calling / function calling.
- Capacidades de agente y razonamiento encadenado.
- Contexto largo (etiqueta long-context, longitud exacta no disponible).
- Multilingue, con enfasis en ingles y chino.
- Variante "uncensored": se han eliminado la mayoria de los rechazos integrados del modelo base.
- Ejecucion en llama.cpp mediante pesos GGUF.

## Casos de uso

- Investigacion sobre alineamiento y rechazo: el modelo permite estudiar como se comporta un MoE de gran tamano cuando se eliminan sus negativas, comparandolo con el modelo base en tareas sensibles y de seguridad.
- Asistencia conversacional multi-turno: su etiqueta de contexto largo y su naturaleza MoE lo hacen adecuado para dialogos extensos donde se requiere mantener informacion de turnos anteriores, aunque la ventana exacta debe verificarse en el modelo base.
- Automatizacion de agentes con tool calling: puede integrarse en flujos donde el modelo decide que funcion invocar y encadena varias llamadas, aprovechando el soporte declarado de function calling.
- Procesamiento de documentos con imagenes: al aceptar entrada image-text-to-text, sirve para extraer y razonar sobre contenido de capturas, formularios o diagramas en pipelines internos.
- Generacion de codigo y explicaciones tecnicas en entornos controlados: util para prototipado y tareas de desarrollo donde se prefiere un modelo sin filtros de rechazo, siempre con revision humana.
- Despliegue local en llama.cpp para experimentacion: la cuantizacion GGUF permite ejecutar el modelo en infraestructura propia sin depender de APIs externas, util para equipos que trabajan con datos sensibles.
- Traduccion y generacion bilingue ingles-chino: el modelo declara soporte de ambos idiomas, lo que lo hace util para tareas de localizacion y documentacion tecnica en esos pares.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma exacta; con 218,9 mil millones de parametros totales, incluso cuantizaciones agresivas requieren decenas de GB. Una cuantizacion de 4 bits rondaria los 110-120 GB solo de pesos, sin contar overhead de contexto y KV cache.
- GPU recomendadas: para el modelo completo en precision alta se necesitarian multiples A100/H100 (80 GB cada una) o configuraciones multi-GPU. Cuantizaciones bajas podrian caber en una unica GPU de 80 GB o en varias RTX 4090 (24 GB) en configuracion multi-GPU.
- Consumer GPU: no cabe en una sola GPU de consumo; requiere configuraciones multi-GPU o uso de RAM del sistema con llama.cpp (offloading parcial), con la penalizacion de latencia correspondiente.
- Opciones de despliegue: llama.cpp es el soporte nativo del formato GGUF; tambien podria usarse con servidores compatibles con GGUF. vLLM y TGI no se mencionan en la informacion disponible para este formato.
- Latencia y throughput: no disponibles. Al ser un MoE, el numero de parametros activos por token determinaria el rendimiento real, pero ese dato no se ha publicado.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|
| Hy4-flash-Uncensored-GGUF | ~218,9 mil millones (MoE) | no disponible | heabsy-model-license | GGUF | Hugging Face, con gate |
| Modelo base heabsy/Hy4-flash-Uncensored | no disponible | no disponible | heabsy-model-license | safetensors (presumiblemente) | Hugging Face |
| Hunyuan Hy4-flash original (familia Tencent) | no disponible | no disponible | Tencent Hy License | no disponible | no disponible en la informacion |

No se dispone de datos de benchmarks ni de especificaciones detalladas de los modelos comparables en la informacion proporcionada, por lo que la comparacion cuantitativa de rendimiento no es posible.

## Limitaciones y advertencias

- Al ser una variante "abliterated", el modelo puede generar contenido que el modelo base rechazaria; esto incluye riesgos de contenido danino si no se aplican salvaguardas externas.
- La licencia prohibe explicitamente usos como contenido sexual con menores, contenido intimo de personas reales sin consentimiento, actividades ilegales o ataques a sistemas sin autorizacion.
- La licencia tambien restringe ofrecer el modelo como API alojada de pago o listarlo en un router sin licencia separada de Heabsy.
- Se aplican los terminos adicionales de la Tencent Hy License para servicios alojados a gran escala (seccion 10).
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad; al tratarse de un modelo sin benchmarks publicos, la fiabilidad en tareas criticas no esta verificada.
- El acceso esta condicionado mediante gate en Hugging Face, lo que limita la distribucion automatica en pipelines.
- El repositorio de 744 GB implica requisitos de almacenamiento considerables y descargas largas.
- No se dispone de informacion sobre sesgos conocidos, comportamiento en idiomas distintos del ingles y el chino, ni sobre la longitud exacta de contexto.
- El modelo no esta marcado como listo para inferencia directa en el Hub (inference: false); requiere descarga y ejecucion local.

## Enlaces

- Hugging Face: https://huggingface.co/heabsy/Hy4-flash-Uncensored-GGUF
- Modelo base: https://huggingface.co/heabsy/Hy4-flash-Uncensored
- Licencia: LICENSE.md (referenciada en la model card del repositorio)
- No se han encontrado en la informacion proporcionada enlaces adicionales a papers, blogs, repositorios o demos.
