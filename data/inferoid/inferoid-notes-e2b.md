# Inferoid/inferoid-notes-e2b

## Resumen

inferoid-notes-e2b es un ajuste fino del modelo Gemma 4 E2B de Google, desarrollado por Inferoid y especializado en la generación automática de actas de reunión a partir de transcripciones. El modelo toma una transcripción de una llamada (con errores típicos de reconocimiento de voz) y devuelve un JSON estructurado con título, resumen, puntos clave, decisiones, tareas con responsable y fecha límite, y preguntas abiertas. Su propuesta de valor es la privacidad: toda la inferencia ocurre en local, en un Mac, sin que el contenido salga del dispositivo.

Técnicamente es un modelo de aproximadamente 4.630 millones de parámetros, cuantizado a 4 bits en formato MLX (unos 2,5 GB en disco), pensado para equipos Apple Silicon con 8 GB de memoria unificada o más. Se distribuye bajo licencia Apache 2.0 y solo declara inglés como idioma soportado. Es relevante ahora porque demuestra que una tarea de extracción estructurada y semánticamente exigente puede resolverse en hardware de consumo con una latencia de decenas de segundos por llamada, sin depender de la nube.

El modelo forma parte de una familia más amplia: el autor también publica inferoid-notes-e4b, una variante mayor orientada a Macs con 16 GB o más, que según los datos de la model card reduce a la mitad el número de errores a costa de duplicar el tiempo de inferencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Gemma 4 E2B); no se detalla la variante exacta |
| Parametros totales | 4.628.569.379 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits (formato MLX); no se documentan otras |
| Idiomas soportados | ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato MLX (libreria mlx) |

## Arquitectura y entrenamiento

El modelo parte de google/gemma-4-E2B-it, la variante instruida de la familia Gemma 4 E2B, y se ha ajustado específicamente para la tarea de generación de actas de reunión. No se especifica en la información disponible ni el número de tokens de entrenamiento, ni la composición del dataset, ni si se emplearon técnicas de RLHF o DPO adicionales sobre el ajuste fino. La única información de evaluación disponible indica que el ajuste se validó sobre 23 llamadas de negocio sintéticas, con transcripciones escritas que imitan errores de reconocimiento de voz y entre 35 y 70 minutos de habla cada una.

La innovación principal no es arquitectónica sino de producto: el modelo está empaquetado en formato MLX de 4 bits para ejecución en Apple Silicon, con un prompt de sistema específico que fuerza una salida JSON estructurada (título, resumen, puntos clave, decisiones, tareas con responsable y fecha, y preguntas abiertas). La model card indica que debe enviarse el prompt crudo de Gemma 4 sin el token de razonamiento, es decir, con las etiquetas de turno del formato de chat pero omitiendo el token de pensamiento. El prompt de sistema exacto está publicado en el fichero Engine.swift del repositorio de la aplicación.

## Capacidades

- Generación de actas de reunión estructuradas en JSON a partir de transcripciones en inglés.
- Extracción de resumen, puntos clave, decisiones, tareas con responsable y fecha límite, y preguntas abiertas.
- Tolerancia a errores de reconocimiento de voz en la transcripción de entrada.
- Procesamiento de llamadas largas: el conjunto de evaluación incluye conversaciones de 35 a 70 minutos de habla.
- Generación de texto conversacional (pipeline text-generation), heredada del modelo base.
- Ejecución completamente local en Apple Silicon mediante MLX, sin llamadas a servicios externos.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Actas automáticas de reuniones de equipo: el modelo recibe la transcripción de una llamada y devuelve un JSON con resumen, decisiones y tareas, que la aplicación puede renderizar directamente. Es adecuado porque la salida está estructurada y el tiempo de inferencia (unos 17 segundos de mediana por llamada en un M4 de 24 GB) es compatible con un flujo de trabajo tras la reunión.
- Entornos con requisitos estrictos de privacidad: despachos legales, consultoría o departamentos de recursos humanos que no pueden enviar transcripciones a la nube. Al ejecutarse en local, el contenido de la llamada no sale del Mac.
- Extracción de tareas y responsables para herramientas de gestión de proyectos: el campo de tareas con propietario y fecha límite permite alimentar un sistema de seguimiento (Jira, Linear, Notion) tras una revisión humana.
- Resumen de reuniones de cliente para equipos comerciales: el modelo genera puntos clave y decisiones que pueden incorporarse a un CRM o a un correo de seguimiento.
- Documentación de reuniones de investigación o discovery: las preguntas abiertas extraídas sirven como base para la siguiente iteración de entrevistas o para un backlog de producto.
- Procesamiento por lotes de transcripciones en un Mac de sobremesa: con 17 segundos de mediana por llamada, un Mac con 8 GB o más puede procesar un día completo de reuniones en pocos minutos sin infraestructura adicional.
- Prototipado de pipelines de actas sin coste de API: al ser Apache 2.0 y ejecutarse en local, sirve para validar la calidad de la extracción antes de invertir en un modelo mayor o en un servicio en la nube.

## Benchmarks y rendimiento

Los datos publicados en la model card provienen de 23 llamadas de negocio sintéticas de prueba (retenidas), evaluadas por modelos independientes (juez: GPT-6.1 Sol). No son grabaciones de reuniones reales.

| Modelo | Cobertura | Errores por llamada | Utilidad (1-10) | Tiempo mediano por llamada (M4 de 24 GB) |
|---|---|---|---|---|
| inferoid-notes-e2b (22 llamadas) | 94,8 % | 6,1 | 7,0 | 17 s |
| inferoid-notes-e4b | 96,7 % | 3,0 | 7,9 | 40 s |
| Claude Opus 5.5 (nube) | 98,9 % | 3,2 | 8,8 | nube |

Los errores se definen como afirmaciones de las actas que la llamada no respalda: responsable incorrecto, pregunta inventada o una cautela presentada como hecho. No se han publicado resultados en benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada: unos 2,5 GB de pesos en 4 bits; con overhead de ejecución, la model card indica que funciona en Macs con 8 GB de memoria unificada o más.
- Hardware recomendado: Apple Silicon (M1 o posterior). La medición de latencia publicada corresponde a un M4 con 24 GB.
- Cabe en equipos de consumo: sí, en Macs de 8 GB en adelante; no está pensado para GPU NVIDIA ni para CUDA.
- Despliegue: mlx-lm (`mlx_lm.server --model Inferoid/inferoid-notes-e2b --port 8090`) o la aplicación Inferoid (`uv tool install git+https://github.com/inferoid/inferoid` y `inferoid add notes`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia: mediana de 17 segundos por llamada de 35 a 70 minutos de habla en un M4 de 24 GB. No se publica throughput en tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cobertura / errores por llamada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| inferoid-notes-e2b | 4.630 M | no disponible | 94,8 % / 6,1 | Apache 2.0 | Hugging Face, MLX |
| inferoid-notes-e4b | no disponible | no disponible | 96,7 % / 3,0 | no disponible en la informacion | Hugging Face (familia Inferoid) |
| Claude Opus 5.5 | no disponible | no disponible | 98,9 % / 3,2 | propietaria | API en la nube |

La comparación se limita a los tres sistemas evaluados en la model card. No se dispone de datos para comparar con otros modelos locales de actas de reunión.

## Limitaciones y advertencias

- Solo soporta inglés; no se ha validado para transcripciones en castellano u otros idiomas.
- La evaluación se hizo sobre llamadas sintéticas, no sobre reuniones reales; el rendimiento en producción puede diferir, especialmente con acentos, ruido o solapamiento de hablantes.
- Tasa de errores relevante: 6,1 afirmaciones no respaldadas por llamada de media, incluyendo responsables incorrectos y preguntas inventadas. Requiere revisión humana antes de usar las actas como registro oficial.
- Riesgo de alucinación inherente a la tarea: el modelo puede presentar una cautela como hecho o atribuir una tarea a la persona equivocada.
- No se documenta la longitud de contexto; con llamadas de hasta 70 minutos de habla, transcripciones muy largas podrían superar la ventana y truncarse.
- Diseñado exclusivamente para Apple Silicon y el runtime MLX; no hay pesos GGUF ni soporte CUDA documentado, lo que limita su despliegue en servidores Linux con GPU.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base (Gemma 4 E2B) puede tener condiciones adicionales que conviene verificar antes de redistribuirlo.
- El modelo está optimizado para una única tarea (actas de reunión); no es un asistente generalista ni soporta tool calling.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Inferoid/inferoid-notes-e2b
- Repositorio de la aplicación Inferoid: https://github.com/inferoid/inferoid
- Prompt de sistema usado por la app (Engine.swift): https://github.com/inferoid/inferoid/blob/main/apps/notes/Sources/InferoidNotes/Engine.swift
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
