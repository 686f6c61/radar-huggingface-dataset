# afsozer/Prosa-12B-MLX-8bit

## Resumen

Prosa-12B-MLX-8bit es una cuantización de 8 bits en formato MLX del modelo Prosa-12B, desarrollado por el usuario afsozer. Se trata de un modelo de generación de texto especializado en la reescritura natural del turco (lo que el autor denomina "unslop": eliminar clichés y muletillas típicas de la generación automática), con aplicaciones específicas en textos legales y correo electrónico. El modelo base deriva de la familia Gemma-4 (tag `gemma4_unified`), con 11.907.350.272 parámetros totales y una ventana de contexto de 262.144 tokens, según se desprende de la referencia a la tabla `embed_tokens` en la model card.

Esta versión está pensada exclusivamente para Apple Silicon, mediante las librerías `mlx-lm` y `oMLX`. El autor ha eliminado las torres de visión y audio del modelo base, dejando un modelo solo de texto que ocupa aproximadamente 12 GB en disco con una cuantización de 8.500 bits por peso y `group_size=64`. La decisión de usar 8 bits en lugar de 4 bits uniformes responde a un problema concreto: la tabla `embed_tokens` de 262K tokens está atada a `lm_head` (1.010 millones de parámetros) y la cuantización a 4 bits introduce ruido en los logits de los sufijos turcos, rompiendo las terminaciones de caso y los acrónimos.

La relevancia actual del modelo reside en su especialización vertical: no compite en capacidades generales, sino en la calidad de reescritura en turco para dominios concretos (legal y correo), con un rendimiento medido en el benchmark propio TR-SlopBench v2 que supera al modelo base en formato BF16 en varias métricas, a costa de un tamaño mucho menor y ejecución en hardware de consumo Apple.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Gemma-4 (tag `gemma4_unified`), solo texto (torres de visión y audio eliminadas) |
| Parametros totales | 11.907.350.272 (11,9 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 262.144 tokens (según referencia a `embed_tokens` en la model card) |
| Tipos de cuantizacion | 8 bits MLX, 8.500 bits/peso, `group_size=64` |
| Idiomas soportados | Turco (tr) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), repositorio de 12,7 GB |

## Arquitectura y entrenamiento

El modelo es una cuantización del Prosa-12B original, que a su vez se basa en la arquitectura Gemma-4 de Google (identificada en los tags como `gemma4_unified`). La model card de esta versión no detalla el proceso de entrenamiento del modelo base: no se especifica el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO. Para esos detalles, el autor remite a la model card principal de `afsozer/Prosa-12B`.

La innovación técnica destacable de esta versión concreta es la decisión de cuantizar a 8 bits en lugar de 4 bits. El autor argumenta que la tabla de embeddings de 262K tokens está atada a la cabeza de salida (`lm_head`, 1.010 millones de parámetros) y que una cuantización uniforme a 4 bits introduce ruido en los logits de morfología turca, lo que degrada las terminaciones de caso y los acrónimos. Con 8 bits, el autor afirma que se eliminan esos artefactos y se iguala la calidad del modelo en BF16 en el benchmark TR-SlopBench v2. Además, se han eliminado las torres de visión y audio del modelo base, dejando un modelo exclusivamente de texto.

## Capacidades

- Generación de texto en turco con especialización en reescritura natural ("unslop"): elimina clichés, muletillas y fórmulas vacías típicas de la generación automática.
- Reescritura con preservación de hechos: mantiene números, fechas, abreviaturas y significado original, según el prompt de sistema recomendado por el autor.
- Redacción y reescritura de correo electrónico profesional en turco.
- Redacción y reescritura de textos legales en turco (referencias a expedientes, juzgados, plazos y cantidades).
- Generación conversacional multi-turno (pipeline `text-generation`, tag `conversational`).
- Modo de razonamiento desactivable mediante `chat_template_kwargs` con `enable_thinking: false` (etiquetas think en la plantilla de chat).
- No dispone de visión ni audio: las torres correspondientes fueron eliminadas en esta build.
- No se documenta soporte de tool calling ni de function calling en la información disponible.

## Casos de uso

- Reescritura de comunicaciones legales: el modelo puede tomar un borrador de notificación o escrito judicial en turco y reescribirlo preservando números de expediente, fechas y cantidades monetarias, gracias a su entrenamiento específico en dominio legal y a su métrica de "Clean Control" y "Fact Recall" en TR-SlopBench v2.
- Limpieza de correos electrónicos corporativos: se usa con un prompt de sistema que indica "eres un editor de turco natural" para eliminar fórmulas vacías ("Umarım harika bir hafta geçiriyorsunuzdur") manteniendo la información operativa (fechas de audiencia, importes).
- Normalización de textos generados por otros modelos: al estar especializado en "unslop", encaja como etapa de postprocesado en pipelines que generan texto en turco con modelos generales y necesitan un registro más natural.
- Asistencia a despachos jurídicos en Turquía: reescritura de comunicaciones a clientes y documentos internos con terminología legal consistente, ejecutándose en local en un Mac con Apple Silicon.
- Edición de boletines y comunicaciones internas: reescritura de borradores para eliminar muletillas y mejorar la naturalidad sin alterar cifras ni hechos.
- Despliegue local en estaciones de trabajo Apple: al ocupar 12 GB y ejecutarse con `mlx-lm` u `oMLX`, permite inferencia privada sin conexión en un Mac con 32 GB de memoria unificada, adecuado para entornos con requisitos de confidencialidad.
- Servicio OpenAI-compatible interno: `oMLX` expone `/v1/chat/completions`, lo que permite integrar el modelo en herramientas existentes que hablan el protocolo de OpenAI sin cambiar el cliente.

## Benchmarks y rendimiento

Resultados publicados por el autor en TR-SlopBench v2 (72 tareas, medidos en Apple M5 con 32 GB):

| Modelo | Runtime | Tamano / velocidad | slop_v2 | General | Email | Legal | Clean Control | Fact Recall | Hard-Pass | Copy (>0.45) | Extra# / Loop / Fake Sig | Format |
|---|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---|---:|
| google/gemma-4-12B-it (zero-shot) | BF16 | ~24 GB | 8,08 | 19,02 | 0,41 | 8,70 | 0,00 | 99,36 % (311/313) | 52/60 | 6 | 0 / 0 / 0 | 12/12 |
| afsozer/Prosa-12B | BF16 | ~24 GB | 2,59 | 5,70 | 0,42 | 2,89 | 0,00 | 98,40 % (308/313) | 54/60 | 1 | 0 / 0 / 0 | 12/12 |
| afsozer/Prosa-12B-MLX-8bit | M5 oMLX | 12 GB / 8,4 tok/s | 2,42 | 5,16 | 0,52 | 2,73 | 0,00 | 98,08 % (307/313) | 52/60 | 1 | 0 / 0 / 0 | 12/12 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. El benchmark TR-SlopBench v2 es propio del autor y mide calidad de reescritura en turco, no capacidades generales de razonamiento o código.

## Requisitos de hardware

- VRAM/memoria unificada estimada: aproximadamente 12 GB para los pesos en 8 bits, más overhead de contexto y runtime.
- Hardware objetivo: Apple Silicon. El autor reporta mediciones en un Apple M5 con 32 GB de memoria unificada.
- GPU NVIDIA: no se documenta soporte; el formato es MLX, específico de Apple Silicon. No cabe esperar ejecución directa en A100, H100 o RTX 4090 sin conversión a otro formato (no disponible en la información).
- GPU de consumo Apple: sí cabe en Mac con 16 GB o más de memoria unificada, aunque el autor ha validado con 32 GB.
- Opciones de despliegue: `mlx-lm` (CLI `mlx_lm.generate`) y `oMLX` (API compatible con OpenAI en `/v1/chat/completions`).
- Rendimiento medido: 8,4 tokens/s en Apple M5 con 32 GB según la model card.
- Ajustes recomendados: `temperature=0.50`, `top_p=0.90`, `presence_penalty=0.0`, `enable_thinking=false`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| afsozer/Prosa-12B-MLX-8bit | 11,9 B | 262.144 | Apache 2.0 | MLX safetensors 8 bits | Solo texto, solo turco, 12 GB, 8,4 tok/s en M5 |
| afsozer/Prosa-12B | 11,9 B (estimado) | 262.144 | Apache 2.0 | BF16 (~24 GB) | Modelo base sin cuantizar; mejor Fact Recall (98,40 % vs 98,08 %) y Hard-Pass (54/60 vs 52/60) |
| google/gemma-4-12B-it | 12 B (aproximado) | no disponible | no disponible en la información | BF16 | Modelo generalista zero-shot; mucho peor en slop_v2 (8,08 vs 2,42) pero mejor en General (19,02 vs 5,16) |

No se dispone de información sobre otros modelos comparables especializados en reescritura de turco en la documentación proporcionada.

## Limitaciones y advertencias

- Especialización estrecha: el modelo está entrenado y evaluado para reescritura en turco (legal y correo). Su rendimiento en otras tareas generales es bajo (General 5,16 frente a 19,02 del Gemma-4 zero-shot), por lo que no debe usarse como modelo de propósito general.
- Monolingüe: solo soporta turco (idioma declarado: tr). No se garantiza calidad en otros idiomas.
- Solo texto: las torres de visión y audio fueron eliminadas en esta build; no procesa imágenes ni audio.
- Riesgo de alucinación: aunque el autor reporta Fact Recall del 98,08 % en su benchmark, existe un 1,92 % de fallos en la preservación de hechos, lo que en dominio legal o financiero requiere revisión humana.
- Sin datos de sesgos: la model card no documenta evaluación de sesgos ni de seguridad.
- Dependencia de hardware: el formato MLX limita su uso a Apple Silicon; no es desplegable directamente en infraestructura NVIDIA sin conversión.
- Licencia Apache 2.0: permite uso comercial, pero el autor no documenta garantías ni soporte; el modelo tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validación por la comunidad.
- El benchmark TR-SlopBench v2 es propio del autor, con 72 tareas; no es un estándar independiente y los resultados deben interpretarse con cautela.
- Fecha de creación del repositorio: 2026-12-11, según los metadatos de Hugging Face.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/afsozer/Prosa-12B-MLX-8bit
- Modelo base: https://huggingface.co/afsozer/Prosa-12B
- Modelo de referencia Gemma-4: https://huggingface.co/google/gemma-4-12B-it (referenciado en la tabla de evaluación)
- Librería MLX: no disponible enlace directo en la información
- oMLX: no disponible enlace directo en la información
