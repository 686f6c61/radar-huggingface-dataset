# fdgzdfzgfz/x

## Resumen

x es un ajuste fino del modelo Qwen/Qwen4-35B-A3B, un transformer MoE multimodal (texto e imagen) desarrollado originalmente por el equipo Qwen de Alibaba. Este build concreto lo publica el usuario fdgzdfzgfz y aplica una tecnica de "decensoring" mediante la herramienta Heretic, que reduce sistematicamente la tasa de rechazo ante peticiones que el modelo base denegaria. El checkpoint mantiene intacta la arquitectura, el tokenizador, la plantilla de chat y la cabeza MTP del original; solo se modifican 31 tensores en las capas 20 a 39.

El modelo base Qwen4-35B-A3B emplea una arquitectura MoE con atencion hibrida (combinacion de atencion lineal y atencion completa) y un contexto nativo de 1 millon de tokens, lo que lo situa en la gama alta de modelos abiertos para tareas de contexto largo y entrada multimodal. La relevancia de este build reside en su naturaleza sin censura: segun el autor, la tasa de rechazo cae de 89/100 a 2/100 sobre un conjunto de 100 prompts de `mlabonne/harmful_behaviors`, medido con el scorer de Heretic.

La licencia Apache-2.0 se hereda del modelo original, lo que permite uso comercial con atribucion. El repositorio ocupa 150 GB e incluye pesos en FP16 (unos 114 GB repartidos en 33 ficheros safetensors) y una cuantizacion GGUF Q4_K_M de aproximadamente 34 GB para llama.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen4 MoE con atencion hibrida (lineal + completa) |
| Parametros totales | no disponible (el nombre sugiere 35B, sin confirmar en la informacion) |
| Parametros activos | no disponible (el sufijo A3B sugiere ~3B activos, sin confirmar) |
| Longitud de contexto | 1.000.000 tokens (contexto nativo, segun model card) |
| Tipos de cuantizacion | FP16 (pesos originales) y GGUF Q4_K_M |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (33 shards) y GGUF |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del Qwen4-35B-A3B: un transformer de mezcla de expertos (MoE) con atencion hibrida que combina capas de atencion lineal (Gated DeltaNet, segun la model card) y capas de atencion completa. Incluye una cabeza MTP (multi-token prediction), lo que habilita decodificacion especulativa nativa. El pipeline declarado es image-text-to-text, por lo que el modelo acepta entradas multimodales de imagen y texto. El contexto nativo es de 1 millon de tokens.

El ajuste fino de este build no reentrena el modelo: aplica una edicion selectiva de pesos sobre 31 tensores en las capas 20 a 39, concretamente en las proyecciones down de los expertos compartidos, las proyecciones de salida de Gated DeltaNet y las proyecciones de salida de la atencion completa. El resto de tensores son identicos byte a byte al modelo original. La tecnica de abliteration elimina la direccion de rechazo en el espacio de activaciones, reduciendo la probabilidad de respuestas negativas sin eliminar por completo el comportamiento de rechazo. Segun el autor, el scorer de Heretic reporta 2/100 rechazos frente a 89/100 del original sobre 100 prompts de `mlabonne/harmful_behaviors`. No se detalla la composicion del dataset de entrenamiento original ni si hubo fases de RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento multi-turno con ventana de contexto de hasta 1 millon de tokens.
- Entrada multimodal image-text-to-text: procesa imagenes junto a texto en la misma conversacion.
- Modo de razonamiento (thinking) activado por defecto, desactivable con `reasoning_effort="off"` o `enable_thinking=False` en la plantilla de chat.
- Decodificacion especulativa mediante la cabeza MTP del modelo base.
- Comportamiento sin censura: reduce drasticamente los rechazos ante peticiones que el modelo original denegaria.
- Soporte de tool calling y function calling heredado del modelo base (no detallado en la model card, pero coherente con la familia Qwen4).
- Capacidades multilingues: no disponible el listado concreto de idiomas.

## Casos de uso

- Analisis de documentos extensos con imagenes intercaladas: gracias al contexto de 1 millon de tokens y la entrada multimodal, el modelo puede procesar informes completos con graficos, tablas escaneadas y texto en una sola pasada sin fragmentacion.
- Investigacion sobre seguridad y alineamiento: el build permite estudiar el comportamiento de un modelo abliterated frente al original, comparando tasas de rechazo y respuestas en dominios sensibles dentro de un entorno controlado.
- Generacion creativa sin restricciones: escritura de ficcion, guiones o narrativa que aborde temas que el modelo base rechazaria, con control de estilo mediante prompting.
- Asistencia en tareas de red teaming y evaluacion de robustez: generar prompts adversariales y respuestas para probar filtros y clasificadores de seguridad en pipelines propios.
- Procesamiento de imagenes tecnicas con contexto largo: interpretacion de planos, capturas de pantalla o diagramas junto a especificaciones tecnicas extensas en una misma ventana.
- Despliegue local con cuantizacion: la version GGUF Q4_K_M (~34 GB) permite ejecutar el modelo en estaciones de trabajo con GPU de 48 GB o en configuraciones multi-GPU consumer, para prototipado sin depender de la nube.
- Extraccion de informacion estructurada de conversaciones o documentos multimodales largos, con salida en JSON mediante tool calling.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica reportada es la tasa de rechazo sobre 100 prompts de `mlabonne/harmful_behaviors`: 2/100 para este build frente a 89/100 del modelo original, medida con el scorer de Heretic.

## Requisitos de hardware

- VRAM estimada en FP16: aproximadamente 114 GB solo para pesos, mas overhead de activaciones y cache KV; requiere multiples GPU de 80 GB (por ejemplo, 2x A100 80GB o 2x H100 80GB) o una H200/B200.
- VRAM estimada en Q4_K_M: unos 34 GB para pesos; cabe en una unica GPU de 48 GB (A6000, L40S, RTX 6000 Ada) y, con cuantizaciones mas agresivas no publicadas, potencialmente en 24 GB con riesgo de degradacion.
- GPU consumer: el formato FP16 no cabe en ninguna GPU consumer actual; la version Q4_K_M puede ejecutarse en RTX 4090 (24 GB) solo con offloading parcial a RAM o cuantizaciones mas bajas no incluidas en el repo.
- Opciones de despliegue: Transformers, vLLM y SGLang (con `trust_remote_code=True`); llama.cpp con soporte `qwen4exp` para el GGUF Q4_K_M.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Notas |
|---|---|---|---|---|---|
| x (este build) | no disponible (~35B MoE) | 1M tokens | texto + imagen | Apache-2.0 | Ajuste abliterated de Qwen4-35B-A3B |
| Qwen/Qwen4-35B-A3B | no disponible (~35B MoE) | 1M tokens | texto + imagen | Apache-2.0 | Modelo base original, con censura activa |
| aimeri/Qwen4-35B-A3B-heretic | no disponible (~35B MoE) | 1M tokens | texto + imagen | Apache-2.0 | Pesos decensored de referencia usados por este build |

No se dispone de datos de benchmarks comparativos entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo sin censura: puede generar contenido ofensivo, ilegal o danino que el modelo original rechazaria. La responsabilidad legal y etica del uso recae integramente en el usuario.
- El comportamiento de rechazo esta reducido, no eliminado: el propio autor reporta 2/100 rechazos residuales, por lo que no es un modelo completamente libre de filtros.
- Riesgo de alucinacion: inherente a los modelos de lenguaje; el ajuste no introduce mecanismos de verificacion factual.
- Idiomas soportados no documentados: no hay listado oficial de cobertura linguistica en la model card.
- Uso comercial permitido por Apache-2.0, pero el contenido generado puede infringir politicas de plataformas o legislacion local; el autor declina toda responsabilidad.
- El GGUF Q4_K_M requiere una build especifica de llama.cpp con soporte `qwen4exp`; versiones anteriores no cargaran el modelo.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validacion comunitaria ni auditoria externa del ajuste.
- La edicion de pesos se limita a 31 tensores; cambios en el comportamiento fuera de las capas 20-39 no estan documentados y podrian diferir de lo esperado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/fdgzdfzgfz/x
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Pesos decensored de referencia: https://huggingface.co/aimeri/Qwen4-35B-A3B-heretic
- Heretic (proyecto): https://heretic-project.org
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
