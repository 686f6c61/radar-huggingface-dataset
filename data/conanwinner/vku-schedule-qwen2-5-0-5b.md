# conanWinner/vku-schedule-qwen2.5-0.5b

## Resumen

VKU Schedule – Qwen2.5-0.5B es un ajuste fino del modelo Qwen/Qwen2.5-0.5B-Instruct desarrollado por el usuario conanWinner. Su funcion es convertir peticiones de horario de estudiantes, escritas en vietnamita, en objetos JSON estructurados (version 2.0) que alimentan un motor de generacion automatica de horarios academicos. El modelo resuelve el problema de traduccion de lenguaje natural a restricciones formales de planificacion en el contexto de la universidad VKU.

Tecnicamente es un transformer decoder-only de 494 millones de parametros, ajustado mediante LoRA con rango 32 fusionado en el modelo base, tasa de aprendizaje de 0,0002, tres epocas y precision fp16. El entrenamiento parte de Qwen2.5-0.5B-Instruct, un modelo ya alineado para instrucciones, lo que reduce el coste de adaptacion al dominio.

Su relevancia actual radica en que demuestra que un modelo de menos de 500 millones de parametros, ejecutable en una GPU de consumo de 4 GB o incluso en CPU mediante GGUF de 8 bits, puede alcanzar un 76 por ciento de exactitud de conjunto en el test gold para una tarea de extraccion estructurada muy concreta. La licencia Apache 2.0 facilita su reutilizacion comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen2) |
| Parametros totales | 494.032.768 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada de Qwen2.5-0.5B-Instruct) |
| Tipos de cuantizacion | fp16 (942 MB), fp32, GGUF 8 bits (506 MB, repositorio separado) |
| Idiomas soportados | vietnamita (vi) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors; GGUF en repositorio aparte |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de la familia Qwen2, con 494 millones de parametros, derivado de Qwen/Qwen2.5-0.5B-Instruct. El ajuste se realizo con LoRA de rango 32, tasa de aprendizaje 0,0002, tres epocas y precision fp16, y los pesos LoRA se fusionaron en el modelo base para producir un checkpoint unico en safetensors.

Los datos de entrenamiento son frases sinteticas de peticiones de horario generadas por script a partir de un libro de trabajo con 38 tipos de restricciones, complementadas con frases reescritas por un LLM. La version main (R4) anade frases con teencode, abreviaturas de asignaturas y nombres sin diacriticos. El conjunto de datos de entrenamiento no se publica. Las frases gold de test no se usaron para generar datos de entrenamiento. No se documenta el uso de RLHF o DPO en esta fase; la alineacion proviene del modelo base.

La innovacion tecnica principal no esta en la arquitectura sino en la definicion de un esquema JSON v2 con campos prefer, avoid, limit, relation, scope, level y unsupported, y en la restriccion de decodificacion greedy que se detiene en el token de fin de turno. El modelo devuelve un unico objeto JSON sin markdown ni explicaciones.

## Capacidades

- Generacion de JSON estructurado a partir de peticiones de horario en vietnamita, con esquema version 2.0.
- Extraccion de restricciones de preferencia y evitacion sobre sesion (manana, tarde), dia, profesor, zona y hora.
- Extraccion de limites numericos: numero de dias, asignaturas por dia, sesiones consecutivas.
- Extraccion de relaciones de orden entre asignaturas (por ejemplo, antes de).
- Aplicacion de ambito (scope) a una restriccion concreta, limitada a un dia o a una asignatura.
- Niveles de prioridad de restriccion: must y high.
- Volcado literal en unsupported de peticiones que no se pueden representar en el esquema.
- Transcripcion fiel de nombres de asignaturas y profesores tal como los escribe el estudiante, incluidos teencode y nombres sin diacriticos.
- No soporta tool calling, function calling, agentes multi-paso, vision, audio ni modo de razonamiento explicito. La plantilla de chat admite el parametro enable_thinking=False, pero no se documenta un modo thinking funcional.

## Casos de uso

- Conversion de peticiones de horario en produccion: el modelo recibe la frase del estudiante y devuelve el JSON v2 que consume el motor de planificacion; con 2,0 s por frase en una GTX 1650 es viable en un flujo interactivo de baja concurrencia.
- Preprocesado por lotes de encuestas de preferencias: procesar cientos de peticiones recogidas en formularios y convertirlas en restricciones estructuradas antes de ejecutar el optimizador de horarios.
- Despliegue en servidores sin GPU: la version GGUF de 8 bits (506 MB) procesa una frase en 3,6 s en CPU de seis hilos, adecuada para un backend modesto o para pruebas de integracion.
- Normalizacion de entradas ruidosas: al transcribir literalmente nombres con teencode o sin diacriticos, el modelo permite que la capa de aplicacion resuelva despues el nombre canonico contra el catalogo de asignaturas y profesores.
- Deteccion de peticiones no soportadas: el campo unsupported permite al sistema pedir aclaracion al usuario en lugar de descartar la restriccion silenciosamente.
- Prototipado rapido de asistentes academicos: al caber en 4 GB de VRAM y tener licencia Apache 2.0, sirve para validar un asistente de matricula antes de invertir en modelos mayores.
- Evaluacion comparativa interna: al compartir datos y receta con otros cuatro modelos del mismo proyecto (Qwen3-0.6B, Qwen2.5-1.5B, Qwen3.5-0.8B, ViT5-base), permite medir el coste-beneficio de escalar el tamano en esta tarea.

## Benchmarks y rendimiento

Resultados publicados por el autor para la version R4 (main):

| Metrica | Resultado |
|---|---|
| Gold dev (30 frases) | 87 por ciento |
| Gold test (50 frases) | 76 por ciento (IC 95 por ciento: 64–88) |
| Frases largas de test | 13/19 |
| Atom F1 | 0,962 |
| Test de 2.867 frases (set-exact) | 0,944 |
| Frases con teencode, abreviaturas y nombres sin diacriticos (40 frases) | 82 por ciento directo; 85 por ciento tras normalizar teencode |
| Latencia en GPU (GTX 1650 4 GB) | 2,0 s/frase |
| Latencia en CPU con transformers | no medida para este modelo; referencia Qwen3-0.6B: 16,5 s/frase |
| Latencia en CPU con GGUF 8 bits | 3,6 s/frase; 74/80 frases gold identicas |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks generales en la informacion disponible. Los porcentajes de gold se calculan tras postprocesar el JSON (corte tras el primer objeto y normalizacion de valores) y consideran correcta la coincidencia exacta del conjunto completo.

## Requisitos de hardware

- VRAM estimada: aproximadamente 1 GB en fp16 (pesos de 942 MB) mas el overhead del runtime; alrededor de 2 GB en fp32.
- GPU recomendadas: cualquier GPU NVIDIA con al menos 4 GB de VRAM; el autor valida con una GTX 1650 de 4 GB. Para mayor throughput, A100, H100 o RTX 4090 no aportan ventaja significativa por el tamano reducido del modelo, pero permiten mayor batching.
- Cabe en GPU de consumo: si, en GTX 1650, RTX 3060, RTX 4060 y superiores.
- Opciones de despliegue: transformers con device_map auto (GPU o CPU), llama-cpp-python con el GGUF de 8 bits. No se documenta soporte especifico de vLLM, TGI u Ollama.
- Latencia y throughput: 2,0 s por frase en GTX 1650; 3,6 s por frase en CPU de seis hilos con GGUF; 16,5 s por frase en CPU con transformers segun la referencia del modelo hermano Qwen3-0.6B. El throughput en lote no se documenta.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Resultado en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| vku-schedule-qwen2.5-0.5b (este) | 494 M | no disponible | 76 por ciento gold test; Atom F1 0,962 | Apache 2.0 | Hugging Face, safetensors y GGUF |
| vku-schedule-qwen3-0.6b | no disponible | no disponible | mismos datos y receta; resultado no detallado en la informacion | no disponible | Hugging Face |
| vku-schedule-qwen2.5-1.5b | no disponible | no disponible | mismos datos y receta; resultado no detallado en la informacion | no disponible | Hugging Face |
| vku-schedule-vit5-base | no disponible | no disponible | mismos datos y receta; resultado no detallado en la informacion | no disponible | Hugging Face |

Los cuatro modelos hermanos comparten datos y receta de entrenamiento, por lo que la comparacion directa de rendimiento requiere consultar sus fichas respectivas, no incluidas en la informacion proporcionada.

## Limitaciones y advertencias

- Dominio restringido: solo cubre el contexto de horarios academicos de VKU (asignaturas, zonas, sesiones, franjas). Las frases fuera de ese ambito pueden producir JSON incorrecto.
- El error mas frecuente es omitir restricciones referidas a una asignatura concreta en frases largas, y desacertar en el limite de lo que debe ir en unsupported.
- El conjunto de test gold tiene solo 50 frases, por lo que el intervalo de confianza del 76 por ciento es amplio (64–88) y las cifras deben tomarse con cautela.
- Los resultados sobre frases con teencode y nombres sin diacriticos (82 y 85 por ciento) son optimistas: el conjunto es pequeno y parte de sus errores se revisaron antes de construir los datos de R4.
- El JSON de salida puede ser invalido en casos raros; el autor recomienda validar contra esquema y disponer de un plan de contingencia.
- El modelo no realiza la resolucion de nombres contra el catalogo; esa normalizacion corresponde a la capa de aplicacion.
- Idioma unico: vietnamita. No se documenta soporte de castellano ni de otras lenguas.
- No se documentan sesgos especificos, pero al entrenarse con frases sinteticas y reescritas por LLM puede heredar los sesgos de esos generadores.
- Licencia Apache 2.0: permite uso comercial y modificacion con atribucion; no se documentan restricciones adicionales.
- El repositorio ocupa 2,0 GB, muy por encima del peso de los pesos en fp16 (942 MB), lo que sugiere la presencia de checkpoints o artefactos adicionales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/conanWinner/vku-schedule-qwen2.5-0.5b
- Version GGUF 8 bits: https://huggingface.co/conanWinner/vku-schedule-qwen2.5-0.5b-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Modelo hermano Qwen3-0.6B: https://huggingface.co/conanWinner/vku-schedule-qwen3-0.6b
- Modelo hermano Qwen2.5-1.5B: https://huggingface.co/conanWinner/vku-schedule-qwen2.5-1.5b
- Modelo hermano Qwen3.5-0.8B: https://huggingface.co/conanWinner/vku-schedule-qwen3.5-0.8b
- Modelo hermano ViT5-base: https://huggingface.co/conanWinner/vku-schedule-vit5-base
