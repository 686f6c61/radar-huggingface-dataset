# mlx-community/OCC-4B-OptiQ-4bit

## Resumen

OCC-4B-OptiQ-4bit es una cuantizacion en 4 bits de precision mixta del modelo agentico OCC-4B (occ-ai/OCC-4B), un modelo multimodal de proposito general afinado a partir de Qwen3.5-4B para tareas de asistente de larga duracion que combinan interaccion con el usuario y uso de herramientas. La publica mlx-community con la herramienta mlx-optiq, un conjunto de utilidades nativas de MLX para cuantizar, ajustar y servir modelos localmente en Apple Silicon, sin PyTorch ni servicios en la nube. Resuelve el problema de ejecutar un modelo agentico multimodal de 4.000 millones de parametros en equipos Apple Silicon con un presupuesto de memoria reducido (4,0 GB en disco), conservando la torre de vision y la cabeza de especulacion MTP.

La cuantizacion emplea precision mixta con anchura de bits elegida por capa: 173 capas a 4 bits y 76 capas a 8 bits, un reparto heredado de Qwen3.5-4B-OptiQ-4bit, que comparte arquitectura y tamanos de capa; no se volvio a medir sobre este modelo. La etiqueta "4bit" designa a la familia de cuantizacion, no un promedio, del mismo modo que llama.cpp nombra sus cuantizaciones mixtas.

Su relevancia actual es practica: permite prototipar y desplegar localmente un modelo de pipeline image-text-to-text con soporte de tool use y razonamiento multimodal sobre macOS, con un servidor compatible con las API de OpenAI y Anthropic (`optiq serve`). La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (etiqueta qwen3_5), con cabeza de especulacion MTP y torre de vision |
| Parametros totales | No disponible en la model card (el ID indica 4B; el recuento no esta verificado) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Mixta OptiQ: 173 capas a 4 bits y 76 capas a 8 bits; torre de vision en bf16 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX); carpeta adicional `optiq/` con `mtp.safetensors`, `optiq_vision.safetensors` y `kv_config.json` |
| Tamano en disco | 4,0 GB |
| Libreria | mlx (con `mlx-optiq`) |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento

El modelo parte de occ-ai/OCC-4B, un modelo agentico de proposito general afinado desde Qwen3.5-4B para tareas de asistente de larga duracion que mezclan interaccion con el usuario y uso de herramientas. La arquitectura es la de Qwen3.5-4B (etiqueta `qwen3_5`), con una torre de vision en bf16 para entrada de imagen y una cabeza de especulacion MTP (multi-token prediction) para decodificacion especulativa. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon RLHF o DPO.

La cuantizacion OptiQ asigna anchuras de bits por capa; el reparto concreto (173 capas a 4 bits, 76 a 8 bits) se reutiliza del modelo Qwen3.5-4B-OptiQ-4bit, que comparte arquitectura y tamanos de capa, y no se volvio a medir sobre OCC-4B. La inferencia usa una cache KV de precision mixta configurada en `kv_config.json` para el servidor `optiq serve`. El modelo recomienda modo instruct con temperatura 0,7, top-p 0,8 y top-k 20; para modo pensamiento (etiquetas think activadas con `enable_thinking=True`), temperatura 0,6, top-p 0,95 y top-k 20.

## Capacidades

- Generacion de texto y conversacion multi-turno en formato instruct.
- Razonamiento en modo pensamiento (etiquetas think), activable con `enable_thinking=True`.
- Uso de herramientas y function calling, con el modelo afinado especificamente para tareas agenticas.
- Entrada multimodal de imagen y texto (pipeline image-text-to-text) gracias a la torre de vision incluida.
- Razonamiento multi-paso y tareas de asistente de larga duracion que combinan interaccion y llamadas a herramientas.
- Decodificacion especulativa mediante la cabeza MTP incluida en el paquete.
- Soporte de endpoint compatible con las API de OpenAI y Anthropic mediante `optiq serve`.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Asistente personal local en macOS: con 4,0 GB en disco y Precision mixta, puede ejecutarse en un Mac con Apple Silicon sin GPU dedicada; se usa como asistente conversacional en modo instruct con la configuracion recomendada de muestreo.
- Agente de reservas y comparacion de opciones: el ejemplo de la model card (planificar la comparacion de tres vuelos y reservar el mas barato) ilustra su uso en tareas de planificacion con llamadas a herramientas externas.
- Automatizacion de flujos con tool calling: integracion en scripts y pipelines que requieren function calling, expuesto como endpoint compatible con OpenAI y Anthropic mediante `optiq serve`.
- Analisis de imagenes con preguntas en lenguaje natural: al incluir torre de vision en bf16, puede recibir imagenes y texto en el mismo prompt para tareas de descripcion, extraccion de datos o preguntas sobre capturas.
- Prototipado rapido de agentes con razonamiento: activando `enable_thinking=True` se obtiene una traza de razonamiento antes de la respuesta, util para depurar decisiones de un agente multi-paso en local.
- Inferencia local sin nube en entornos con requisitos de privacidad: todo el stack es MLX nativo, sin PyTorch ni servicios externos, lo que permite procesar datos sensibles en el propio portatil.
- Servidor local de bajo consumo: `optiq serve` y la cache KV de precision mixta permiten montar un endpoint de chat multimodal en estaciones de trabajo Apple Silicon para pruebas de desarrollo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de este modelo en la informacion disponible; la model card indica explicitamente que OCC-4B-OptiQ-4bit no fue evaluado. Las puntuaciones siguientes pertenecen a Qwen3.5-4B-OptiQ-4bit, el modelo del que se hereda el reparto de bits, y se ofrecen solo como referencia de familia.

| Metrica (Qwen3.5-4B-OptiQ-4bit) | Resultado |
|---|---:|
| MMLU (5-shot, 1000 muestras) | 69,9 % |
| GSM8K (1000 muestras, 3-shot CoT) | 80,5 % |
| IFEval (conjunto completo, estricto) | 69,1 % |
| BFCL-V3 simple (200 llamadas) | 90,0 % |
| HumanEval (164 problemas, pass@1) | 78,0 % |
| HashHop (recuperacion en contexto largo) | 25,0 % |
| Capability Score (media de 6) | 68,76 |

Para los resultados propios de OCC-4B, la model card remite a la tarjeta del modelo fuente.

## Requisitos de hardware

- Soporte objetivo: Apple Silicon (MLX nativo); no se distribuye para CUDA.
- Memoria: el repositorio ocupa 4,0 GB en disco; la VRAM o memoria unificada necesaria para inferencia completa no esta indicada en la informacion disponible.
- Modelo de GPU: no se enumeran GPU recomendadas; el paquete esta pensado para Mac con Apple Silicon.
- Compatibilidad con GPU de consumo: si, en equipos Apple Silicon con memoria unificada; no hay datos para GPU NVIDIA de consumo.
- Despliegue: libreria mlx (`mlx-optiq` y `mlx_lm`) mediante Python, o servidor `optiq serve` con endpoints compatibles con OpenAI y Anthropic. En LM Studio, el descargador aplana la carpeta `optiq/`: hay que devolver `mtp.safetensors` a esa carpeta o no se encontrara la cabeza de especulacion.
- Latencia y throughput: no disponibles.
- Ajuste de muestreo recomendado: temperatura 0,7, top-p 0,8 y top-k 20 en modo instruct; temperatura 0,6, top-p 0,95 y top-k 20 en modo pensamiento.

## Comparativa con modelos similares

No hay datos propios de rendimiento de este modelo, y para los comparables solo se dispone de las puntuaciones de referencia de la familia Qwen3.5-4B-OptiQ-4bit.

| Modelo | Base | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OCC-4B-OptiQ-4bit | occ-ai/OCC-4B | no disponible | no evaluado | Apache 2.0 | MLX (Apple Silicon) |
| Qwen3.5-4B-OptiQ-4bit | Qwen/Qwen3.5-4B | no disponible | Capability Score 68,76 (referencia de la familia) | Apache 2.0 (segun el modelo base) | MLX (Apple Silicon) |
| occ-ai/OCC-4B | Qwen/Qwen3.5-4B | no disponible | no disponible | Apache 2.0 (segun este paquete) | Hugging Face, tarjeta fuente |

Los tres comparten arquitectura y reparto de bits los dos primeros; las diferencias concretas de rendimiento entre el modelo original y su cuantizacion no estan disponibles.

## Limitaciones y advertencias

- Este paquete no ha sido evaluado: todos los datos de referencia provienen de Qwen3.5-4B-OptiQ-4bit o remiten a la tarjeta de OCC-4B.
- El reparto de bits por capa se reutiliza de otro modelo con la misma arquitectura y tamanos de capa, pero no se midio sobre OCC-4B.
- La decodificacion especulativa depende de la carpeta `optiq/`; herramientas como LM Studio pueden romper esa ruta.
- No se proporcionan datos sobre sesgos, idiomas soportados ni riesgo de alucinacion.
- Los resultados de recuperacion en contexto largo de la familia (HashHop, 25,0 %) son bajos; conviene validar el uso en tareas que exijan recuperar informacion en contextos extensos.
- La licencia Apache 2.0 permite uso comercial sin restricciones adicionales conocidas, siempre que se cumplan sus condiciones de atribucion.
- No hay informacion sobre el contexto maximo, lo que impide dimensionar tareas de contexto largo sin consultar la tarjeta del modelo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mlx-community/OCC-4B-OptiQ-4bit
- Modelo fuente: https://huggingface.co/occ-ai/OCC-4B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Cuantizacion de la que se hereda el reparto de bits: https://huggingface.co/mlx-community/Qwen3.5-4B-OptiQ-4bit
- Web del proyecto mlx-optiq: https://mlx-optiq.com/
- Todos los cuantizaciones OptiQ: https://mlx-optiq.com/models
- Documentacion: https://mlx-optiq.com/docs/
