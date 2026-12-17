# DictionLabs/s1-mini-GGUF

## Resumen

S1-mini es un modelo de normalización de texto para salidas de reconocimiento automático del habla (ASR), desarrollado por Superwhisper y distribuido en formato GGUF por DictionLabs como espejo no modificado de la build Q4_K_M original. Su función es transformar una transcripción cruda de ASR en texto escrito limpio: elimina muletillas, resuelve arranques falsos y autocorrecciones, aplica puntuación y mayúsculas, y convierte números, fechas, horas, divisas y direcciones de correo habladas a su forma escrita.

El modelo parte de una base Qwen3-0.6B (arquitectura `qwen3`, 28 bloques, ventana de contexto de 40.960 tokens) y cuenta con 596,0 millones de parámetros únicos (751,6 millones de elementos tensoriales, ya que `lm_head.weight` duplica el embedding de entrada de 155,6 M). No es un modelo conversacional: ejecuta una única tarea y se controla mediante una línea de control al inicio de la entrada con tres ejes independientes (estilo, estructura y contexto).

Su relevancia práctica radica en que, con cuantización Q4_K_M, ocupa 462 MiB y se ejecuta cómodamente en la CPU de un portátil, alcanzando un 94,8 % de precisión por token en un conjunto de evaluación reservado de 7.519 casos en inglés. Está pensado para integrarse en aplicaciones de dictado y pipelines de post-procesado de ASR que necesiten texto publicable sin depender de un LLM grande.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Qwen3 (28 bloques, 311 tensores) |
| Parametros totales | 596,0 M únicos (751,6 M elementos tensoriales en el Hub) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 40.960 tokens |
| Tipos de cuantizacion | Q4_K_M (recomendada, 462 MB) y F16 (1,4 GB, no incluida en este espejo) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | `s1-mini-license` (campo `license: other`) |
| Formato de pesos | GGUF para llama.cpp, Ollama y LM Studio |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura `qwen3` con 28 bloques y 311 tensores, con plantilla de chat embebida. La build Q4_K_M conserva los tensores más sensibles a la cuantización en Q6_K (29 de 311) y el grueso en Q4_K, mientras que los parámetros de normalización permanecen en F32 en ambas builds. El repositorio de DictionLabs es una copia sin modificar de la release v1 de `superwhisper/s1-mini-GGUF`, con SHA-256 de `s1-mini-q4_k_m.gguf` igual a `3b41ebe2502cbd03e811d5d16b022f5ab551eda58d62597d152f89535003c634`.

La información disponible no detalla el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. La model card sí especifica el formato de entrada exacto con el que fue entrenado: un system prompt fijo y un mensaje de usuario compuesto por una línea de control con los ejes `Styling` (`casual`, `semi-casual`, `semi-formal`, `formal`), `Structure` (`prose`, `lists`) y `Context` (`general`, `email`), seguida de un salto de línea y la transcripción cruda. Las tres dimensiones son independientes y todas las combinaciones fueron entrenadas.

## Capacidades

- Normalización de transcripciones ASR: eliminación de muletillas, resolución de arranques falsos y autocorrecciones al valor final del hablante.
- Puntuación y capitalización adaptadas al registro seleccionado.
- Conversión de números, fechas, horas, divisas y direcciones de correo habladas a forma escrita.
- Truecasing y limpieza de contracciones y apóstrofos según el eje `Styling`.
- Segmentación en listas con viñetas cuando el eje `Structure` es `lists` y hay al menos tres elementos enumerables.
- Formato de correo electrónico (línea de saludo y bloque de despedida) cuando el eje `Context` es `email`.
- Salida de cadena vacía ante entradas compuestas solo de ruido o muletillas, comportamiento válido y no error.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, visión ni audio.
- No es un modelo de chat: no sigue instrucciones generales fuera del formato de control entrenado.

## Casos de uso

- Post-procesado en aplicaciones de dictado: el modelo recibe la transcripción cruda del ASR junto con la línea de control y devuelve texto listo para pegar en un editor, con puntuación y números escritos; su tamaño de 462 MiB permite ejecutarlo en la CPU del portátil del usuario sin GPU.
- Limpieza de notas de voz para correo: con `Context: email`, el modelo genera saludo y despedida y aplica el registro formal, útil en clientes de correo que transcriben mensajes dictados.
- Generación de actas y resúmenes estructurados: con `Structure: lists`, convierte enumeraciones habladas (tareas, puntos de una reunión) en listas con viñetas cuando detecta al menos tres elementos.
- Transcripción de entrevistas y periodismo: con `Styling: semi-formal` o `formal`, elimina muletillas y autocorrecciones manteniendo el contenido, reduciendo el trabajo de edición posterior.
- Pipelines de subtitulado y transcripción masiva: al ser un GGUF compatible con llama.cpp, puede desplegarse en servidores sin GPU para normalizar lotes de transcripciones antes de publicarlas.
- Integración en herramientas de accesibilidad: aplicaciones de escritura por voz que necesitan texto legible y con formato correcto en tiempo real, aprovechando la baja latencia de un modelo de 0,6 B en CPU.
- Normalización de comandos y formularios dictados: convierte fechas, horas, importes y correos hablados a formato escrito, facilitando el rellenado de campos estructurados a partir de voz.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto |
|---|---|---|
| Precisión por token | 94,8 % | 7.519 casos en inglés (conjunto reservado) |
| Tamano de la build Q4_K_M | 462 MiB | — |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB en Q4_K_M (462 MiB de pesos más overhead de contexto); aproximadamente 1,5-2 GB en F16.
- GPU recomendadas: no requiere GPU; funciona en CPU de portátil. Cualquier GPU consumer (GTX 1060 o superior, RTX 3060, RTX 4090) lo ejecuta con holgura.
- Cabe en cualquier GPU consumer y en CPU sin aceleración.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y cualquier runtime basado en llama.cpp; también es compatible con endpoints por el tag `endpoints_compatible`.
- Latencia y throughput: no disponibles en la información proporcionada; la model card solo indica que se ejecuta cómodamente en la CPU de un portátil.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| S1-mini (este repo) | 596,0 M únicos | 40.960 tokens | Normalización de ASR | `s1-mini-license` | GGUF en HF |
| Qwen3-0.6B | ~0,6 B | 40.960 tokens (familia Qwen3) | LLM generalista | Apache 2.0 (familia Qwen3) | HF, múltiples formatos |
| Modelos de puntuación ASR dedicados (p. ej. basados en BERT) | no disponible | no disponible | Puntuación y truecasing | no disponible | no disponible |

La comparación con Qwen3-0.6B es directa porque S1-mini deriva de esa base: Qwen3-0.6B es un modelo generalista con licencia Apache 2.0, mientras que S1-mini está especializado en normalización de transcripciones y sujeto a una licencia propia. No se dispone de datos de benchmarks comparativos entre ambos en la información proporcionada.

## Limitaciones y advertencias

- Solo cubre inglés; no hay soporte multilingüe.
- No es un modelo de chat ni sigue instrucciones generales: fuera del formato de control entrenado puede alucinar o producir salidas corruptas.
- El system prompt y la línea de control son obligatorios y deben enviarse literalmente; omitir uno, cambiar el texto del system prompt o usar valores fuera de los conjuntos entrenados degrada la salida.
- Una salida vacía ante entradas de solo ruido o muletillas es el comportamiento correcto, no un fallo.
- La licencia `s1-mini-license` (campo `license: other`) debe revisarse antes de uso comercial o de redistribución en aplicaciones de dictado propias.
- Este repositorio es un espejo de la build Q4_K_M; no incluye la build F16.
- El recuento de parámetros del Hub (0,8 B) duplica el embedding por `tie_word_embeddings`; el dato real de parámetros únicos es 596,0 M.
- No se dispone de información sobre sesgos, tasa de alucinación medida ni datos de entrenamiento.

## Enlaces

- Repositorio GGUF (espejo): https://huggingface.co/DictionLabs/s1-mini-GGUF
- Repositorio original GGUF: https://huggingface.co/superwhisper/s1-mini-GGUF
- Repositorio BF16 con documentación completa: https://huggingface.co/superwhisper/s1-mini
- Release v1: https://huggingface.co/superwhisper/s1-mini-GGUF/tree/v1
- Web de Superwhisper: https://superwhisper.com
- Discord de Superwhisper: https://discord.gg/tF98XvJNvB
