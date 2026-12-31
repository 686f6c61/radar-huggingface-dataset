# Josuegr8909/nexo-cerebros

## Resumen

Nexo Cerebros es un conjunto de dos modelos GGUF afinados específicamente para Nexo, el asistente personal para Android desarrollado por el usuario Josuegr8909. El objetivo es ofrecer inferencia completamente local en el propio teléfono, sin necesidad de servidor ni conexión a la nube: la aplicación Nexo descarga los ficheros desde su sección de descargas y los ejecuta mediante llama.cpp.

El paquete incluye dos «cerebros»: uno ligero de aproximadamente 379 MB derivado de Qwen3-0.6B, pensado para dispositivos con poca memoria o para respuestas muy rápidas, y otro normal de unos 2,4 GB cuantizado en Q4_K_M y derivado de Qwen3-4B-Instruct-2507, que el autor recomienda para el uso diario. Los pesos completos declarados en el Hub son 4.022.468.096 parámetros, correspondientes al cerebro de 4B.

Estos modelos son relevantes porque muestran un caso de uso muy concreto de la IA open source: asistentes móviles en español que corren íntegramente en el dispositivo. El ajuste se ha hecho con LoRA sobre ejemplos en español mexicano, cubriendo órdenes de modos del asistente (mecánico, cocina, GPS, música), conversación en personaje y reglas de honestidad. Es un proyecto personal con cero descargas y cero likes en el momento de la consulta, no un modelo de propósito general.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3); decodificación en llama.cpp, no disponible el detalle de capas |
| Parámetros totales | 4.022.468.096 en los pesos del Hub; el cerebro ligero se basa en Qwen3-0.6B y el normal en Qwen3-4B-Instruct-2507 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | GGUF; Q4_K_M declarado para el cerebro de 4B; cuantización del cerebro ligero no disponible |
| Idiomas soportados | Español (`es`); el ajuste se hizo con español mexicano |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

Los dos cerebros parten de modelos de la familia Qwen3 de Alibaba Cloud. El cerebro ligero se basa en Qwen3-0.6B y el cerebro normal en Qwen3-4B-Instruct-2507, este último cuantizado a Q4_K_M. Ambos se afinan mediante LoRA y se distribuyen en formato GGUF para su ejecución con llama.cpp en Android.

El conjunto de datos de ajuste está formado por ejemplos en español mexicano diseñados para Nexo: órdenes para activar modos del asistente (mecánico, cocina, GPS, música), conversación en personaje, sugerencia de regalos, respuestas con tono cálido y reglas explícitas de honestidad (no afirmar que ve al usuario, no fingir análisis que no puede realizar). El autor informa de que el cerebro normal redujo su pérdida de evaluación de 4,74 a 0,11 durante el ajuste. No se detalla el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO posteriores al ajuste LoRA.

## Capacidades

- Generación de texto conversacional en español mexicano, orientada a un asistente personal.
- Activación de modos específicos del asistente: mecánico, cocina, GPS, música.
- Conversación en personaje y respuestas con tono cálido.
- Reglas de honestidad aprendidas: no inventar que ve al usuario ni simular análisis que no puede hacer.
- Sugerencia de regalos.
- Ejecución local en Android mediante llama.cpp, sin servidor.
- Soporte de tool calling, agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües adicionales al español: no disponibles.
- Visión y audio: no disponibles.

## Casos de uso

- Asistente personal local en Android: integrado en la app Nexo, atiende conversaciones multi-turno sin enviar datos a la nube, lo que resulta adecuado para usuarios preocupados por la privacidad.
- Automatización de órdenes por modos: el ajuste con órdenes de modos (mecánico, cocina, GPS, música) permite interpretar peticiones del usuario y disparar flujos concretos de la app.
- Teléfonos de gama baja o con poca memoria: el cerebro ligero de aproximadamente 379 MB cabe en dispositivos con presupuesto de memoria reducido y ofrece respuestas rápidas.
- Respuestas rápidas en el día a día: el cerebro normal de 2,4 GB cuantizado en Q4_K_M es la opción recomendada por el autor para uso diario en telefonos con memoria suficiente.
- Sugerencia de regalos y recomendaciones personales: el ajuste incluye ejemplos de esta tarea, con tono cálido y enfocado al usuario.
- Conversación en personaje: útil para asistentes con una personalidad definida, por ejemplo como acompañante o interfaz de marcas y comercios.
- Escenarios con reglas estrictas de veracidad: las reglas de honestidad lo hacen apto para casos en los que no se debe afirmar nada sobre el entorno físico del usuario ni simular acciones no ejecutadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Cerebro ligero (Qwen3-0.6B, GGUF de aproximadamente 379 MB): cabe holgadamente en móviles Android de gama media y baja; la VRAM/RAM necesaria es del orden de unos cientos de megabytes más el overhead de ejecución.
- Cerebro normal (Qwen3-4B-Instruct-2507 en Q4_K_M, aproximadamente 2,4 GB): requiere del orden de 2,5 a 3 GB de RAM libre en el dispositivo; en PC, una GPU consumer con 4 GB o más de VRAM es suficiente para inferencia.
- GPU recomendadas: el caso de uso principal es CPU móvil; en escritorio, cualquier GPU con 4 GB de VRAM como una RTX 3050 o superior puede ejecutar el modelo de 4B en Q4_K_M. Para el cerebro de 0.6B, no se requiere GPU.
- Opciones de despliegue: llama.cpp es el runtime declarado por el autor para Nexo en Android; GGUF también es compatible con Ollama y con llama.cpp en escritorio.
- Latencia y throughput estimados: no disponible. El autor no publica mediciones de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Ajuste | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nexo Cerebros (4B) | 4.022.468.096 | No disponible | LoRA sobre Qwen3-4B para asistente en español | Apache 2.0 | Hugging Face (0 descargas) |
| Qwen3-4B-Instruct-2507 | 4B | No disponible | Base oficial, multilingüe | Apache 2.0 | Hugging Face, ampliamente usada |
| Qwen3-0.6B | 0.6B | No disponible | Base oficial | Apache 2.0 | Hugging Face, ampliamente usada |
| Modelos GGUF para ajustes personales de 4B | Alrededor de 4B | No disponible | Variados, normalmente en inglés | Normalmente Apache 2.0 o similar | Hugging Face |

La comparativa más directa es con los modelos base de Qwen3. Nexo Cerebros no aporta mejoras de arquitectura ni de contexto frente a esos modelos: su valor diferencial está en el ajuste en español mexicano con instrucciones concretas del asistente. Frente a esos modelos base, no hay benchmarks públicos que cuantifiquen el efecto del ajuste.

## Limitaciones y advertencias

- Es un proyecto personal recién publicado: 0 descargas y 0 likes en el momento de la consulta, sin revisión externa ni benchmarks.
- El ajuste se ha hecho con español mexicano; puede haber sesgo hacia variantes y expresiones mexicanas frente al español de España.
- No se dispone de datos de longitud de contexto, cuantizaciones del cerebro ligero ni temperatura de muestreo recomendada.
- Los modelos base son de Alibaba Cloud (Qwen3) por lo que hay que remitirse a sus propios avisos de uso y licencia Apache 2.0 para producción.
- Riesgo de alucinación habitual en modelos de su tamaño; las reglas de honestidad del ajuste no eliminan ese riesgo.
- La información de benchmark disponible se reduce a la pérdida de evaluación del ajuste (de 4,74 a 0,11), que no permite extraer conclusiones sobre el rendimiento en tareas reales.
- No se detalla el uso de RLHF o DPO, ni el tamaño o la procedencia exacta del conjunto de datos de ajuste.

## Enlaces

- Hugging Face: https://huggingface.co/Josuegr8909/nexo-cerebros
- Repositorio de los modelos base: https://huggingface.co/Qwen (recopilación de modelos Qwen3; enlace general no confirmado en la búsqueda)
