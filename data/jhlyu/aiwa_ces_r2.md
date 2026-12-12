# jhlyu/aiwa_ces_r2

## Resumen
Aiwa CES r2 es un ajuste fino por LoRA del modelo Qwen3.6-35B-A3B, desarrollado por el usuario jhlyu, destinado al robot humanoide bípedo Aiwa de SF Motors presentado en el CES de Las Vegas. El repositorio contiene el adaptador LoRA (rango 16, 1 época, 3.983 filas) fusionado con el modelo base y cuantizado a INT4 en pesos con activaciones de 16 bits, listo para servirse con vLLM. No es un modelo de chat general: está entrenado con un único system prompt largo de aproximadamente 9.700 tokens que codifica las reglas de comportamiento del robot, información sobre los coches AITO M5-M9, datos propios del robot y bancos de adivinanzas y chistes.

El modelo resuelve un problema muy concreto: dotar al robot de una capa conversacional bilingüe (inglés y chino) que genere respuestas con un formato de etiquetas estructuradas que el runtime del robot interpreta como expresiones faciales, acciones físicas y activación de la cámara. La versión r2 introduce etiquetas de respuesta en inglés (`[face:happy][action:dance]`) en lugar de las chinas de r1, lo que eleva la tasa de respuestas en inglés ante comandos cortos en inglés de 36/90 a 89-90/90.

La relevancia de esta ficha es doble: por un lado, documenta un caso de uso de robótica social con un modelo MoE de 35B parámetros cuantizado a INT4 (21 GB) desplegable en vLLM; por otro, ilustra un patrón de ajuste fino muy específico con formato de salida controlado y conocimiento acotado al dominio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Qwen3.6-35B-A3B) con capas de atención lineal |
| Parametros totales | 35B (aproximado, según nombre del modelo base) |
| Parametros activos | A3B (aproximadamente 3B activos, según nombre del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT4 W4A16 (grupos de 128, formato compressed-tensors, RTN data-free con llm-compressor) |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (compressed-tensors para vLLM; LoRA adapter separado) |

## Arquitectura y entrenamiento
El modelo base es Qwen3.6-35B-A3B, un transformer con arquitectura Mixture of Experts que activa aproximadamente 3B parámetros por token e incorpora capas de atención lineal. Sobre él se aplicó un LoRA de rango 16 durante 1 época con 3.983 filas de entrenamiento, cada una revisada manualmente según la model card. El adaptador se fusionó con el modelo base y se cuantizó a INT4 W4A16 con grupos de 128 mediante llm-compressor en modo data-free (RTN). En la cuantización, la atención, los expertos compartidos y todos los expertos enrutados quedan en 4 bits, mientras que las puertas del router, las capas de atención lineal, la torre de visión y la cabeza de salida permanecen en bf16.

El entrenamiento se realizó con un system prompt fijo de aproximadamente 9.700 tokens que incluye las reglas de Aiwa, información de los coches AITO, datos propios del robot y bancos de adivinanzas y chistes. La conversación completa se mantiene en contexto en cada turno. La innovación principal de r2 es el cambio a etiquetas de respuesta en inglés, que evita que el modelo derive al chino tras comandos cortos en inglés, junto con filas de entrenamiento dirigidas para casos concretos (invitaciones a ver a Brio, preguntas sobre la cámara, preguntas sobre los coches, consultas sobre Seres y rechazos). No se especifica el uso de RLHF o DPO en la información disponible.

## Capacidades
- Generación de texto conversacional bilingüe (inglés y chino) con formato de etiquetas estructuradas: una etiqueta facial, como máximo una etiqueta de acción y el texto en el idioma del visitante.
- Control de expresiones faciales y acciones físicas del robot mediante etiquetas como `[face:happy]`, `[action:wave]`, `[action:dance]`, `[action:handshake]`, `[action:stop]`, `[action:volume_up]`.
- Activación de la cámara mediante la etiqueta `[action:look]`, que inicia el paso de visión del robot.
- Presentación del stand: el propio robot, el perro robot Brio, las manos diestras SF DEXA y los coches AITO.
- Narración de adivinanzas (48), chistes, historias y acertijos (75 en total), y recitación de poemas Tang y Song.
- Conversación multi-turno con memoria basada en la ventana de contexto completa.
- Rechazo controlado de temas de política, meteorología, noticias y medicina.
- Respuestas restringidas a SF Motors ante preguntas sobre Seres u otras empresas.
- No soporta tool calling general ni function calling; el mecanismo de acciones es el sistema de etiquetas propio.
- No se documenta soporte de agentes multi-paso ni modo de razonamiento extendido (etiquetas think desactivadas vía `enable_thinking: False`).

## Casos de uso
- Recepción y atención al visitante en ferias y eventos: el modelo gestiona conversaciones multi-turno bilingües en un stand, presentando productos y respondiendo preguntas dentro de un dominio acotado, gracias al system prompt que codifica el conocimiento del stand.
- Animación y entretenimiento interactivo: narra adivinanzas, chistes, historias y poemas con una semilla por conversación que fija el orden de los bancos, evitando que el modelo repita siempre los primeros elementos.
- Control de expresiones y acciones del robot: cada respuesta incluye etiquetas que el runtime traduce a movimientos físicos (saludar, bailar, estrechar la mano, ajustar volumen), lo que permite una capa de comportamiento expresivo sin lógica adicional.
- Activación de percepción visual bajo demanda: la etiqueta `[action:look]` permite que el robot decida cuándo mirar con su cámara, integrándose con el paso de visión descrito en `look_example.txt`.
- Demostración de robótica social en investigación: sirve como ejemplo reproducible de ajuste fino con formato de salida controlado y conocimiento de dominio, útil para estudiar el equilibrio entre fluidez conversacional y restricciones de comportamiento.
- Despliegue en producción con vLLM: el formato compressed-tensors INT4 W4A16 y el script `serve_vllm.sh` permiten servir el modelo como `aiwa_ces_r2` con caché de prefijo reutilizada entre turnos, reduciendo latencia en conversaciones largas.
- Filtrado y derivación de consultas fuera de dominio: el modelo declina temas sensibles y deriva a personal presencial las especificaciones de coches no incluidas en el prompt, lo que reduce el riesgo de respuestas inventadas en un entorno de atención al público.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible. El repositorio incluye `eval_results.json` y `check_model.py` con 24 líneas fijas de visitante probadas tres veces contra un modelo servido, pero no se proporcionan cifras de MMLU, HumanEval, GSM8K ni comparaciones numéricas con otros modelos. El único dato de evaluación mencionado es la tasa de respuestas en inglés ante comandos cortos en inglés: 89-90 de 90 en r2 frente a 36 de 90 en r1.

## Requisitos de hardware
- VRAM estimada para inferencia: aproximadamente 21 GB para los pesos INT4 W4A16 del repositorio `vllm_w4a16/`, más memoria adicional para el contexto (el system prompt solo ocupa unos 9.700 tokens) y el KV cache.
- GPU recomendadas: A100 (40 GB o 80 GB), H100, L40S o cualquier GPU con al menos 24 GB de VRAM para el modelo cuantizado.
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB) y RTX 3090 (24 GB) con margen ajustado; en GPUs de 16 GB no cabe el modelo cuantizado completo.
- Opciones de despliegue: vLLM es la vía documentada y soportada mediante `serve_vllm.sh` y el formato compressed-tensors; el adaptador LoRA puede usarse con el modelo base en bf16 (aproximadamente 70 GB) si se dispone de hardware suficiente.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| aiwa_ces_r2 (este) | 35B totales, ~3B activos | no disponible | apache-2.0 | safetensors INT4 W4A16 + LoRA | Ajuste fino de dominio para robot social, bilingüe en/zh |
| Qwen3.6-35B-A3B (base) | 35B totales, ~3B activos | no disponible | apache-2.0 | safetensors bf16 | Modelo generalista MoE; el ajuste añade formato de etiquetas y conocimiento del stand |
| aiwa_ces_r1 (versión previa) | 35B totales, ~3B activos | no disponible | apache-2.0 | no disponible | Etiquetas en chino; 36/90 respuestas en inglés ante comandos cortos en inglés frente a 89-90/90 de r2 |

No se dispone de datos de benchmarks que permitan comparar el rendimiento de este modelo con alternativas de la misma categoría.

## Limitaciones y advertencias
- No es un modelo de chat general: fue entrenado con un system prompt único de aproximadamente 9.700 tokens y un formato de respuesta específico; usarlo fuera de ese contexto produce resultados degradados.
- El formato de salida es rígido: exactamente una etiqueta facial primero, como máximo una etiqueta de acción después y el texto en el idioma del visitante, sin otras etiquetas ni emoji.
- Riesgo de alucinación en temas fuera del prompt: las especificaciones de los coches no incluidas (autonomía, 0-100, carga, colores, pruebas de conducción) deben derivarse al personal presencial.
- Restricción deliberada de temas: política, meteorología, noticias y medicina se declinan; las preguntas sobre Seres u otras empresas se redirigen a SF Motors.
- Idiomas limitados a inglés y chino; no se documenta soporte de otros idiomas.
- Longitud de contexto no especificada, lo que dificulta planificar conversaciones largas más allá del system prompt.
- El modelo está cuantizado a INT4 con método RTN data-free, lo que puede introducir pérdida de precisión frente al adaptador LoRA sobre el base en bf16.
- La gestión de la conversación requiere mantener las respuestas previas de Aiwa con sus etiquetas en inglés y convertir solo lo que va al robot con `tag_map.to_zh()`; almacenar la conversación en formato del robot exige revertir con `tag_map.to_en()` antes de la siguiente llamada.
- La licencia apache-2.0 permite uso comercial, pero el modelo base Qwen3.6-35B-A3B debe verificarse por separado para confirmar compatibilidad.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria independiente.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/jhlyu/aiwa_ces_r2
- Versión previa r1: https://huggingface.co/jhlyu/aiwa_ces_r1
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información proporcionada.
