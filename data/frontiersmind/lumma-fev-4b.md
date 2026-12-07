# FrontiersMind/Lumma-fev-4b

## Resumen

Lumma-Fev-4B es un modelo de decisión desarrollado por FrontiersMind que no genera texto: lee un documento (el estado) y un conjunto de preguntas tipadas, y devuelve una distribución de probabilidad para cada pregunta en un único forward pass. Al no producir texto libre, no hay nada que parsear ni margen para la alucinación en el sentido habitual de un modelo generativo. Está pensado como sustituto determinista de clasificadores basados en LLM en pipelines de enrutamiento, etiquetado y toma de decisiones estructuradas.

El modelo parte de la serie Qwen-3.5-4B, sobre la que se ha aplicado preentrenamiento continuado y ajuste fino, y se distribuye con licencia Apache 2.0. Cuenta con 4.207.062.528 parámetros reales (según safetensors) y un repositorio de 8,6 GB, lo que sugiere pesos almacenados en bfloat16. Se publica junto a una familia de menor tamaño (Lumma-Fev-0.15B y 0.6B) y una variante de 9B.

Su relevancia actual reside en la propuesta de interfaz: preguntas con tipo (`noul`, `choice`, `score`), aislamiento entre preguntas y compatibilidad con el contrato TypeSafe `POST /v1/systemone`, de modo que clientes existentes pueden cambiar únicamente la URL base. Es un modelo solo para inglés según la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base Qwen-3.5-4B, preentrenamiento continuado y ajuste fino); detalles internos no disponibles |
| Parametros totales | 4.207.062.528 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos almacenados en bfloat16 según la model card) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers, con `custom_code` y `trust_remote_code=True`) |

## Arquitectura y entrenamiento

La model card indica que el modelo es un derivado de la serie Qwen-3.5-4B mediante preentrenamiento continuado y ajuste fino, orientado a una tarea de clasificación/decisión multitarea en lugar de generación. La innovación principal no es la arquitectura del backbone, sino la interfaz: cada pregunta se procesa de forma independiente, leyendo el estado y sus propias instrucciones y opciones, sin acceso a las demás preguntas. Esto impide que una pregunta altere la respuesta de otra y evita que el texto de la petición pueda falsificar los tokens delimitadores del modelo.

El modelo devuelve, en un solo forward pass, una distribución de probabilidad por pregunta. Los tipos de pregunta soportados son `noul` (probabilidad de sí), `choice` (nombre más probable, confianza y probabilidades por opción) y `score` (nivel esperado, leyenda y probabilidades por nivel). No se han publicado en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se emplearon RLHF o DPO.

## Capacidades

- Toma de decisiones tipadas sobre un documento de entrada, sin generación de texto.
- Preguntas booleanas (`noul`) con probabilidad de sí.
- Preguntas de elección (`choice`) con distribución de probabilidad entre opciones nombradas.
- Preguntas de puntuación (`score`) sobre una lista ordenada de niveles, con nivel esperado y leyenda.
- Acepta como estado texto, un objeto JSON o un array.
- Aislamiento estricto entre preguntas en una misma petición.
- Servido como API compatible con el contrato TypeSafe `POST /v1/systemone`.
- Cliente Python propio (`lumma-fev`) y compatibilidad con `typesafe-sdk`.
- No soporta tool calling, agentes multi-paso, visión, audio ni modo de razonamiento explícito: es un modelo de clasificación.

## Casos de uso

- Enrutamiento de tickets de soporte: clasificar cada mensaje en departamentos (returns, shipping, billing) con una pregunta `choice`, usando la distribución de probabilidad para derivar a revisión humana cuando la confianza es baja.
- Moderación y etiquetado de contenido: aplicar preguntas `noul` encadenadas sobre el mismo documento para detectar categorías concretas sin coste de generación ni parseo de salida.
- Análisis de sentimiento y emoción: usar preguntas `score` sobre niveles ordenados (por ejemplo, intensidad emocional) y obtener el nivel esperado junto con la distribución completa.
- Clasificación de intenciones en asistentes conversacionales: sustituir un LLM generativo por una llamada de decisión tipada, eliminando el riesgo de respuestas fuera de formato en el enrutamiento.
- Procesamiento de formularios y JSON estructurados: al aceptar objetos JSON como estado, permite decidir sobre campos de un registro (por ejemplo, validar si un pedido cumple una condición) sin convertir todo a texto.
- Puerta de calidad en pipelines de datos: decidir si un documento cumple criterios definidos antes de pasarlo a etapas más costosas, con latencia P50 declarada de 175,93 ms.
- Migración de clientes TypeSafe: desplegar `lumma-fev-serve` y apuntar clientes existentes a la nueva URL base sin cambiar el código de integración.

## Benchmarks y rendimiento

Datos publicados en la model card (métricas de decisión tipada y clasificación):

| Benchmark / metrica | TypeSafe Jev 1.13.0 | Laya | Gliner2.5-Decide | Lumma-Fev-0.15B | Lumma-Fev-0.6B | Lumma-Fev-4B | Lumma-Fev-9B |
|---|---|---|---|---|---|---|---|
| Typed-decisions | 0,72 | 0,76 | 0,46 | 0,49 | 0,64 | 0,78 | 0,81 |
| AG News | 0,91 | 0,95 | 0,48 | 0,89 | 0,84 | 0,93 | 0,95 |
| DAIR Emotion | 0,48 | 0,595 | 0,55 | 0,68 | 0,89 | 0,94 | 0,94 |
| Banking77 | 0,87 | 0,425 | 0,68 | 0,47 | 0,90 | 0,93 | 0,94 |
| Media | 0,75 | 0,68 | 0,54 | 0,63 | 0,82 | 0,90 | 0,91 |
| Latencia P50 | 256 ms | 32,8 ms | 99,85 ms | 35,576 ms | 45,82 ms | 175,93 ms | 269,39 ms |
| Pesos | Cerrados | Abiertos | Abiertos | Abiertos | Abiertos | Abiertos | Abiertos |
| Coste | 0,042 $ / 1M tokens | 0 $ autoalojado | 0 $ autoalojado | 0 $ autoalojado | 0 $ autoalojado | 0 $ autoalojado | 0 $ autoalojado |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks generativos en la información disponible, lo cual es coherente con la naturaleza no generativa del modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: con pesos en bfloat16 (4,2 mil millones de parámetros), en torno a 9-10 GB incluyendo overhead de activaciones y contexto; en cuantizaciones de 8 bits o 4 bits bajaría aproximadamente a 5 GB y 3 GB respectivamente, aunque el autor no documenta cuantizaciones.
- GPU recomendadas: A100, H100 o L40S para despliegue con concurrencia; RTX 4090, RTX 3090 o RTX A6000 para servicio de baja concurrencia en bf16.
- Cabe en GPU de consumo: sí, en tarjetas con 12-16 GB o más en bf16 (RTX 4080, RTX 4090, RTX 3090); en 8 GB requiere cuantización no documentada por el autor.
- Opciones de despliegue: `transformers` con `trust_remote_code=True`, paquete `lumma-fev` (selección automática de cuda, mps o cpu) y servidor `lumma-fev-serve` con contrato TypeSafe. No se mencionan vLLM, llama.cpp, Ollama ni TGI, y al ser un modelo de clasificación con código personalizado su integración en esos motores no está garantizada.
- Latencia: P50 de 175,93 ms según la model card. Throughput no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Typed-decisions | AG News | DAIR Emotion | Banking77 | Latencia P50 | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|---|---|---|
| Lumma-Fev-4B | 4,2B | no disponible | 0,78 | 0,93 | 0,94 | 0,93 | 175,93 ms | Apache 2.0 | Pesos abiertos |
| Lumma-Fev-9B | no disponible | no disponible | 0,81 | 0,95 | 0,94 | 0,94 | 269,39 ms | no disponible | Pesos abiertos |
| Lumma-Fev-0.6B | no disponible | no disponible | 0,64 | 0,84 | 0,89 | 0,90 | 45,82 ms | no disponible | Pesos abiertos |
| TypeSafe Jev 1.13.0 | no disponible | no disponible | 0,72 | 0,91 | 0,48 | 0,87 | 256 ms | no disponible | Pesos cerrados, 0,042 $/1M tokens |
| Laya | no disponible | no disponible | 0,76 | 0,95 | 0,595 | 0,425 | 32,8 ms | no disponible | Pesos abiertos, autoalojado |
| Gliner2.5-Decide | no disponible | no disponible | 0,46 | 0,48 | 0,55 | 0,68 | 99,85 ms | no disponible | Pesos abiertos, autoalojado |

Lumma-Fev-4B ofrece el mejor equilibrio de la tabla entre precisión media (0,90) y latencia, solo superado en precisión por la variante de 9B a costa de un 53 % más de latencia. No se dispone de datos de parámetros ni contexto de los competidores.

## Limitaciones y advertencias

- Solo inglés: no se declara soporte multilingüe, por lo que su uso en castellano no está validado.
- Las probabilidades y la confianza son estimaciones del propio modelo; la model card recomienda medir la calibración sobre datos etiquetados propios antes de automatizar acciones a partir de umbrales.
- No es un modelo generativo: no puede redactar respuestas, resumir ni razonar en varios pasos; cualquier tarea de ese tipo requiere otro modelo.
- Requiere `trust_remote_code=True` y contiene código personalizado, lo que implica revisar el código remoto antes de ejecutarlo en producción.
- No se documentan sesgos, composición del dataset de entrenamiento ni evaluación de robustez ante entradas adversarias.
- Licencia Apache 2.0 permite uso comercial, pero no se especifican términos adicionales sobre los datos de entrenamiento heredados de Qwen-3.5-4B.
- El repositorio pesa 8,6 GB y las descargas son reducidas (66 en el momento de la consulta), por lo que la comunidad y el soporte son limitados.
- No hay información sobre longitud de contexto máxima, lo que impide planificar documentos largos con garantías.

## Enlaces

- Hugging Face: https://huggingface.co/FrontiersMind/Lumma-fev-4b
- Blog del modelo: https://www.frontiersmind.ai/blog/lumma-fev/index.html
- Web del autor: https://www.frontiersmind.ai/
- Discord: https://discord.gg/ZGdjCdRt
- LinkedIn: https://www.linkedin.com/company/frontiersmind/
- X (Twitter): https://x.com/FrontiersMind
- Correo de soporte: support@frontiersmind.ai
