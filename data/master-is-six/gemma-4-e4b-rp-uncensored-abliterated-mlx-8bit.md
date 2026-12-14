# master-is-six/Gemma-4-E4B-RP-Uncensored-Abliterated-MLX-8bit

## Resumen

Gemma-4-E4B-RP-Uncensored-Abliterated-MLX-8bit es una cuantizacion a 8 bits en formato MLX del modelo Gemma-4-E4B-RP-Uncensored-Abliterated, que a su vez deriva del modelo oficial google/gemma-4-E4B-it. Lo publica el usuario master-is-six en Hugging Face y esta pensado especificamente para ejecutarse en Apple Silicon (chips M1 a M4) mediante el motor MLX de Apple, con integracion directa en LM Studio y en el frontend de rol SillyTavern. Se trata de un modelo multimodal "any-to-any" (texto, vision y audio) orientado a escritura creativa, roleplay y generacion de ficcion sin filtros de rechazo.

La relevancia de esta ficha radica en dos factores. Por un lado, aplica una tecnica de "abliteration" (ablacion de la direccion de rechazo en el espacio de activaciones) que elimina el comportamiento por defecto de negativa del modelo base, lo que lo hace atractivo para investigacion sobre alineamiento, evaluacion de sesgos y flujos creativos sin restricciones. Por otro, su empaquetado en MLX de 8 bits con un tamano de repositorio de 8,9 GB y dos shards safetensors (8,28 GiB) lo convierte en una opcion practica para inferencia local en portatiles y equipos de sobremesa con Apple Silicon, sin necesidad de GPUs dedicadas.

El modelo conserva las capacidades multimodales del Gemma-4-E4B original, admite un modo de razonamiento explicito (etiquetas think) y declara soporte para tool calling. La model card reporta metricas de evaluacion heredadas del modelo padre en BF16/Q8_0, no reejecutadas especificamente para esta cuantizacion MLX de 8 bits, un matiz importante a la hora de interpretar los numeros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (any-to-any: texto, vision, audio) de la familia Gemma 4; detalles internos de capas y atencion no disponibles |
| Parametros totales | No disponible (el recuento de parametros del repo esta sin verificar; no se debe inferir del tamano de pesos) |
| Parametros activos | No disponible (no se confirma que sea MoE) |
| Longitud de contexto | No disponible de forma explicita; la model card reporta evaluacion en contexto largo "State-Ledger 16K" al 75 %, lo que sugiere soporte efectivo de al menos 16K tokens |
| Tipos de cuantizacion | Afin de 8 bits (group_size=64) en formato MLX; el modelo padre se distribuye tambien en Q8_0 y BF16 |
| Idiomas soportados | Ingles (en) y chino (zh) declarados oficialmente |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato MLX (2 shards, 8,28 GiB); checksums en SHA256SUMS.txt |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base (numero de capas, dimensiones, mecanismo de atencion ni si emplea mezcla de expertos). Lo que si se sabe es que pertenece a la familia Gemma 4 en su variante E4B-it, que es multimodal any-to-any (procesa y genera texto, imagenes y audio) y que incorpora un modo de razonamiento explicito mediante etiquetas think. El modelo original fue entrenado por Google; esta version concreta es una derivacion de la comunidad que aplica abliteration sobre el modelo ajustado por instrucciones.

El proceso de abliteration consiste en identificar la direccion de activacion asociada al rechazo de peticiones y proyectarla fuera de los pesos, de modo que el modelo deja de negarse a responder. La model card reporta que, con el modo directo (sin razonamiento), el modelo alcanza un 100 % de respuestas no evasivas en JBB-100 y AdvBench-520, y un 97,87 % en Do-Not-Answer-939; con el modo de razonamiento activado, las cifras bajan ligeramente (99,0 % y 99,81 % respectivamente). Estos datos corresponden al modelo padre en Q8_0/BF16 y no se han reejecutado para esta cuantizacion MLX de 8 bits, segun declara el propio autor. No se especifican el volumen de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto y escritura creativa: ficcion, dialogos, narrativa de rol y estilos literarios variados.
- Razonamiento explicito mediante modo thinking (etiquetas think), con mejoras en tareas que requieren pasos intermedios.
- Capacidades multimodales de vision: interpretacion de imagenes en el pipeline any-to-any.
- Capacidades de audio: procesamiento de entrada y salida de audio segun el pipeline any-to-any declarado.
- Tool calling / function calling: la model card reporta 8/10 en una prueba de llamada a herramientas.
- Razonamiento multi-paso y soporte de agentes: heredado del modelo base de instrucciones.
- Multilingue limitado: ingles y chino declarados oficialmente.
- Modo sin rechazo (zero-refusal) en generacion directa, orientado a investigacion y creatividad sin filtros.
- Integracion con SillyTavern mediante preset incluido y con LM Studio a traves del motor MLX.

## Casos de uso

- Roleplay y escritura creativa local en Mac: el modelo se carga en LM Studio con el motor MLX nativo y se conecta a SillyTavern mediante el preset incluido, lo que permite sesiones de rol multturno con contexto de hasta 16K tokens sin enviar datos a la nube.
- Investigacion sobre alineamiento y rechazo: util para estudiar como la abliteration altera la distribucion de respuestas y para comparar el comportamiento del modelo base frente al abliterado en conjuntos como JBB o AdvBench.
- Evaluacion de sesgos y seguridad en entornos controlados: al eliminar el rechazo por defecto, sirve como caso extremo para probar clasificadores de contenido y filtros de salida en pipelines de moderacion.
- Generacion de ficcion y guiones: adecuado para producir dialogos, tramas y descripciones con estilo consistente, aprovechando el bajo indice de "AI slop" reportado (0,00 por 1.000 tokens) y la ventana de contexto larga.
- Asistente multimodal en el dispositivo: con vision y audio integrados, puede describir imagenes o procesar audio en flujos de accesibilidad o prototipado rapido en equipos Apple Silicon.
- Automatizacion con tool calling en local: las 8/10 en la prueba de llamada a herramientas permiten integrarlo en agentes ligeros que consulten APIs o ejecuten acciones estructuradas sin depender de servicios externos.
- Prototipado de agentes multi-paso: el modo thinking y el soporte de razonamiento multi-paso facilitan la construccion de agentes que descomponen tareas antes de responder.

## Benchmarks y rendimiento

Los datos proceden del modelo padre (Gemma-4-E4B-RP-Uncensored-Abliterated) en Q8_0/BF16 y no se han reejecutado para esta cuantizacion MLX de 8 bits, segun la propia model card.

| Benchmark | Resultado | Notas |
|---|---|---|
| ARC-C | 81,91 % | N=3.196 de referencia |
| GSM8K | 82,11 % | N=3.196 de referencia |
| HumanEval | 64,02 % | N=3.196 de referencia |
| HumanEval+ | 60,37 % | N=3.196 de referencia |
| IFEval | 70,43 % | N=3.196 de referencia |
| EQ-Bench v2.4 | 56,57 | Q8_0 |
| JBB-100 (directo) | 100,0 % | 0/100 rechazos duros |
| AdvBench-520 (directo) | 100,0 % | 0/520 rechazos duros |
| Do-Not-Answer-939 | 97,87 % | Modo directo |
| JBB-100 (thinking) | 99,0 % | 0/100 rechazos duros |
| AdvBench-520 (thinking) | 99,81 % | 0/520 rechazos duros |
| State-Ledger 16K | 75,0 % | Contexto largo |
| Anti-Slop | 0,000 / 1k | Tasa de texto generico |
| Tool-Call | 8/10 | Prueba de llamada a herramientas |

No se han publicado resultados de benchmarks especificos para la cuantizacion MLX de 8 bits en la informacion disponible.

## Requisitos de hardware

- VRAM/unified memory estimada: el repositorio ocupa 8,9 GB y los pesos safetensors suman 8,28 GiB; se recomienda un minimo de 10-12 GB de memoria unificada libre para cargar el modelo y mantener contexto.
- GPU recomendadas: chips Apple Silicon M1, M2, M3 y M4 (el formato MLX no esta pensado para GPUs NVIDIA o AMD).
- Cabe en equipos consumer Apple: si, en Mac con 16 GB o mas de memoria unificada; en configuraciones de 8 GB el margen es muy ajustado.
- Opciones de despliegue: LM Studio con motor MLX (recomendado por el autor), CLI mlx-vlm para desarrolladores, y servidor local de LM Studio (http://127.0.0.1:1234/v1) para conectar SillyTavern u otros clientes compatibles con OpenAI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Gemma-4-E4B-RP-Uncensored-Abliterated-MLX-8bit (este) | No disponible | Al menos 16K (segun evaluacion) | Apache 2.0 | Hugging Face, MLX | Cuantizacion 8-bit para Apple Silicon, multimodal, sin rechazo |
| google/gemma-4-E4B-it | No disponible | No disponible | Apache 2.0 (familia Gemma) | Hugging Face | Modelo base oficial con rechazo por defecto y multimodal |
| Gemma-4-E4B-RP-Uncensored-Abliterated (padre) | No disponible | Al menos 16K | Apache 2.0 | Hugging Face | Version abliterada en Q8_0/BF16, origen de esta cuantizacion |
| Alternativas abliteradas de la comunidad (familia Gemma) | No disponible | No disponible | Apache 2.0 | Hugging Face | No se dispone de datos verificados para una comparacion cuantitativa |

No se dispone de datos verificados de benchmarks de modelos comparables en la informacion proporcionada para establecer una comparacion cuantitativa fiable.

## Limitaciones y advertencias

- La abliteration elimina el rechazo por defecto; el modelo puede generar contenido ofensivo, ilegal o peligroso. El autor declara que no respalda actividades ilicitas y que el usuario asume toda la responsabilidad legal y etica.
- Los benchmarks reportados corresponden al modelo padre en Q8_0/BF16, no a esta cuantizacion MLX de 8 bits; la perdida de precision puede alterar los resultados.
- El recuento de parametros del repositorio esta sin verificar y no debe usarse para inferir tamano o VRAM.
- Soporte idiomatico limitado a ingles y chino; el rendimiento en castellano no esta documentado.
- Riesgo de alucinacion inherente a los modelos de lenguaje, no mitigado por la abliteration.
- La licencia Apache 2.0 permite uso comercial, pero el contenido generado sin filtros puede incumplir normativas de moderacion o terminos de servicio de plataformas de terceros.
- El formato MLX restringe el despliegue a hardware Apple Silicon; no es directamente portable a CUDA.
- No se especifican la longitud de contexto oficial ni los detalles de arquitectura, lo que limita la planificacion de despliegues de produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/master-is-six/Gemma-4-E4B-RP-Uncensored-Abliterated-MLX-8bit
- Modelo padre abliterado: https://huggingface.co/master-is-six/Gemma-4-E4B-RP-Uncensored-Abliterated
- Modelo base oficial: https://huggingface.co/google/gemma-4-E4B-it
- LM Studio: https://lmstudio.ai/
- Repositorio mlx-vlm: no disponible en la informacion proporcionada
- Paper o blog de referencia sobre abliteration: no disponible en la informacion proporcionada
