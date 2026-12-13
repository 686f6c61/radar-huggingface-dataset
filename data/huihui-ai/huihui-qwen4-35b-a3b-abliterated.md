# huihui-ai/Huihui-Qwen4-35B-A3B-abliterated

## Resumen
Huihui-Qwen4-35B-A3B-abliterated es una variante "abliterated" (sin rechazos) del modelo multimodal Qwen/Qwen4-35B-A3B, publicada por el usuario huihui-ai. Se ha generado mediante la tecnica de abliteration, que identifica y elimina direcciones de activacion asociadas a la negativa a responder, produciendo un modelo que no aplica los filtros de seguridad habituales del modelo original. Es, segun el propio autor, una implementacion tosca y de prueba de concepto para eliminar rechazos sin usar TransformerLens.

El modelo base es un transformer de tipo MoE (mezcla de expertos) con capacidad de entrada imagen-texto, orientado a tareas conversacionales multimodales. Aunque la nomenclatura sugiere 35B de parametros, los pesos reales en safetensors suman 56.823.261.843 parametros totales, lo que indica que el nombre comercial no refleja el conteo exacto de parametros. El repositorio ocupa 136,5 GB en bfloat16.

Su relevancia actual radica en el interes de la comunidad por variantes sin censura para investigacion sobre alineamiento, red teaming y estudio de sesgos, asi como por su soporte de entrada de imagenes. La licencia Apache 2.0 del modelo base se mantiene, aunque el proceso de abliteration altera el comportamiento respecto al original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos), multimodal imagen-texto |
| Parametros totales | 56.823.261.843 (segun safetensors) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en la informacion proporcionada (existe version Ollama: huihui_ai/Qwen4-abliterated) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors; parches en directorio abliterated-patch-all |

## Arquitectura y entrenamiento
El modelo hereda la arquitectura del Qwen4-35B-A3B: un transformer con capas de mezcla de expertos (MoE) y capacidad de procesamiento conjunto de imagen y texto (pipeline image-text-to-text). El tag qwen4_moe confirma la naturaleza MoE. No se dispone en la informacion proporcionada de detalles sobre el numero de expertos, el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO en el modelo base.

La innovacion tecnica de esta variante es la abliteration: se aplican parches sobre las capas 3 a 31 (indexadas desde 0) del modelo base para eliminar las direcciones de activacion responsables de los rechazos. El repositorio incluye el directorio abliterated-patch-all con ficheros de parche que permiten ajustar la intensidad de la ablacion capa por capa sobre las capas 0-39 del modelo original. Estos parches no son cargables directamente como modelo, sino que deben aplicarse al modelo base.

## Capacidades
- Generacion de texto conversacional multi-turno.
- Procesamiento de entrada imagen-texto (pipeline image-text-to-text), lo que permite describir, analizar y razonar sobre imagenes.
- Razonamiento y respuesta a instrucciones sin los rechazos del modelo alineado original.
- Soporte de etiquetas think para modo de razonamiento (segun se desprende del codigo de ejemplo, que contabiliza tokens hasta la etiqueta de cierre).
- Compatibilidad con endpoints (tag endpoints_compatible).
- Capacidad de ejecucion en Ollama mediante el modelo huihui_ai/Qwen4-abliterated.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes: no disponible en la informacion proporcionada.

## Casos de uso
- Investigacion sobre alineamiento y seguridad: el modelo permite estudiar que comportamientos emergen al eliminar las direcciones de rechazo, comparando respuestas con el modelo base alineado en experimentos controlados.
- Red teaming y evaluacion de robustez: util para generar respuestas que un modelo alineado bloquearia y analizar los modos de fallo, sesgos o contenido problematico antes de desplegar sistemas propios.
- Analisis de imagenes sin restricciones de contenido: al aceptar entrada imagen-texto, puede emplearse en tareas de descripcion y extraccion de informacion de imagenes en entornos de investigacion donde los filtros del modelo base resultan limitativos.
- Ajuste fino posterior (fine-tuning) sobre dominio propio: al estar bajo Apache 2.0 y en formato safetensors compatible con transformers, sirve como punto de partida para especializar un modelo multimodal en un dominio concreto.
- Estudio de la tecnica de abliteration: los parches del directorio abliterated-patch-all permiten reproducir y variar la intensidad de la ablacion capa por capa (capas 3-31) para investigar el efecto de cada capa en el comportamiento de rechazo.
- Despliegue local con Ollama para pruebas: mediante `ollama run huihui_ai/Qwen4-abliterated` se puede experimentar rapidamente con el modelo en estaciones de trabajo, sin infraestructura de servidor dedicada.
- Generacion de dialogos sinteticos para datasets: util para producir conversaciones multimodales que alimenten pipelines de entrenamiento, con la advertencia de revisar el contenido generado.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia en bfloat16: aproximadamente 113,6 GB solo para pesos (56,82 mil millones de parametros x 2 bytes), mas overhead de activaciones y cache KV. Requiere multiples GPU o GPU con memoria unificada de gran capacidad.
- En cuantizacion de 8 bits: en torno a 57 GB de pesos; en 4 bits, en torno a 28-30 GB, aunque no se confirman cuantizaciones oficiales en la informacion proporcionada.
- GPU recomendadas: para bfloat16 completo, varios A100 80 GB o H100 80 GB en paralelo (por ejemplo, 2x A100 80 GB o 2x H100). Para cuantizaciones de 4 bits, una unica A100 80 GB o H100 resulta suficiente; en consumer, una RTX 4090 (24 GB) no cubre 4 bits con comodidad y requeriria offloading a CPU.
- Despliegue: transformers (segun el ejemplo de la model card, con trust_remote_code=True y device_map="auto"), Ollama (huihui_ai/Qwen4-abliterated). vLLM, TGI o llama.cpp no se mencionan en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada. El codigo de ejemplo incluye medicion de latencia del primer token y tokens por segundo, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Notas |
|---|---|---|---|---|---|
| Huihui-Qwen4-35B-A3B-abliterated | 56,82B (MoE) | no disponible | Si (imagen-texto) | apache-2.0 | Variante sin rechazos |
| Qwen/Qwen4-35B-A3B (base) | mismo conteo real | no disponible | Si (imagen-texto) | apache-2.0 | Modelo alineado original, con filtros de rechazo |
| Otras variantes abliterated de huihui-ai | variable | no disponible | variable | segun base | Misma tecnica aplicada a otros modelos |

No se dispone de datos de benchmarks ni de contexto para comparar rendimiento con alternativas de la misma categoria.

## Limitaciones y advertencias
- La abliteration elimina los mecanismos de rechazo, por lo que el modelo puede generar contenido danino, ilegal o eticamente problematica; no es apto para produccion orientada al publico sin capas adicionales de moderacion.
- El propio autor califica la implementacion como "tosca" y "prueba de concepto"; la calidad y coherencia pueden degradarse respecto al modelo base.
- Solo se ablacionaron las capas 3 a 31 (indexadas desde 0); el comportamiento en capas no modificadas puede seguir mostrando rechazos parciales o inconsistencia.
- Riesgo elevado de alucinacion, agravado por la alteracion de los pesos; no se han publicado evaluaciones que cuantifiquen esta degradacion.
- Idiomas soportados y contexto no documentados; no se puede garantizar un rendimiento multilingue concreto.
- La licencia Apache 2.0 permite uso comercial, pero el uso de una variante sin censura puede incumplir politicas de plataformas, terminos de servicio o normativa aplicable; la responsabilidad recae en el desplegador.
- El repositorio incluye parches que no son cargables directamente; es necesario aplicar los parches al modelo base, lo que anade complejidad operativa.
- No hay informacion sobre sesgos especificos medidos ni sobre evaluaciones de seguridad de esta variante.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/huihui-ai/Huihui-Qwen4-35B-A3B-abliterated
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio de la tecnica de abliteration: https://github.com/Sumandora/remove-refusals-with-transformers
- Instrucciones de parches: https://huggingface.co/huihui-ai/Huihui-Qwen4-35B-A3B-abliterated/blob/main/abliterated-patch-all/README-safetensors-patch.md
- Directorio de parches: https://huggingface.co/huihui-ai/Huihui-Qwen4-35B-A3B-abliterated/tree/main/abliterated-patch-all
- Version Ollama: https://ollama.com/huihui_ai/Qwen4-abliterated
- Repositorio Ollama: https://github.com/ollama/ollama/releases
