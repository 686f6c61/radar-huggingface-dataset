# kyunle/Agent-Venus-35BA3B-NVFP4-DQ8-Basalt

## Resumen
Agent-Venus-35BA3B-NVFP4-DQ8-Basalt es un pack cuantizado en formato basalt del modelo inclusiónAI/Agent-Venus-35BA3B, un fine-tune orientado a agentes del Mixture-of-Experts Qwen/Qwen4-35B-A3B. Lo publica el usuario kyunle y está pensado para servirse exclusivamente con el motor de inferencia basalt, que consume un único archivo `.basalt` de 42,57 GiB en lugar de los 141 shards BF16 del checkpoint original (unos 105,8 GiB). La cuantización convierte los expertos enrutados a NVFP4 y mantiene las proyecciones densas y compartidas, así como la tabla PLE de n-gramas, en Q8_0. El interés práctico radica en la reducción de huella (más de un 55% respecto al BF16) manteniendo el contexto de 262.144 tokens, KV en int8 y la torre de visión activa, lo que permite desplegar un modelo MoE multimodal con modo razonamiento de alta intensidad en un host de una sola GPU RTX 5090. El autor valida el pack con una suite mínima de 2/2 pruebas bloqueantes (ida y vuelta de chat y de llamada a herramienta en JSON) más 2/2 pruebas informativas (sondeo de esfuerzo de razonamiento y vigilancia de degeneración).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen4 MoE (`qwen4_moe`, `Qwen4MoeForConditionalGeneration`), multimodal con torre de visión y MTP |
| Parametros totales | 35B (denominación del modelo base; no se desglosa el recuento exacto en la información disponible) |
| Parametros activos | 3B (sufijo A3B del modelo base) |
| Longitud de contexto | 131.072-262.144 tokens (262.144 configurados en la validación del motor) |
| Tipos de cuantizacion | NVFP4 para expertos enrutados; Q8_0 para proyecciones densas y compartidas y para la tabla PLE de n-gramas; KV cache int8 en el ejemplo de servicio |
| Idiomas soportados | no disponible |
| Licencia | MIT (coincide con el checkpoint upstream) |
| Formato de pesos | `.basalt` (archivo único de 45.713.142.075 bytes, 42,57 GiB, SHA-256 `3a411ee3c9edf9486e4dbc01665342cc2b0db447e4bd7397afae0678591cdfb3`) |

## Arquitectura y entrenamiento
El modelo subyacente es un Mixture-of-Experts de la familia Qwen4, concretamente `Qwen4-35B-A3B` como base y `qwen4_moe` como arquitectura declarada en el checkpoint de origen. Es multimodal: el estado de origen incluye torre de visión, y el pack basalt conserva las secciones `vision/mmproj` y `vision/text_vocab`. También incorpora un módulo MTP (multi-token prediction), empaquetado en secciones propias (`mtp/dense`, `mtp/experts`, `mtp/draft_vocab`), que habilita decodificación especulativa o predictiva dentro del motor. Hay además una tabla PLE de n-gramas cuantizada a Q8_0, sección `hc8` y metadatos (`meta`), además de tokenizador completo (`merges.txt`, `token_type.json`, `tokenizer.json`, `vocab.json`).

El pack no documenta el proceso de entrenamiento del modelo base: en la información disponible no constan el número de tokens, la composición del dataset, ni si se empleó RLHF, DPO u otro ajuste por preferencias. Lo que sí se documenta es el proceso de cuantización: conversión desde los 141 shards `model-*.safetensors` BF16 (113.646.871.661 bytes, ~105,8 GiB) del checkpoint `inclusionAI/Agent-Venus-35BA3B` en la revisión `b462b7c093d38d35e2fb877cf90a160667fc4a34`, mediante `convert.py` de la imagen de motor basalt, con las opciones `--dense-q8-0`, `--ple-q q8_0` y 6 workers. Todos los shards de origen se verificaron por hash contra los oids LFS de Hugging Face antes de la conversión, y el pack se construyó el 28 de diciembre de 2026 en un host con RTX 5090. El resultado contiene 17 secciones.

## Capacidades
- Generación de texto y conversación multi-turno con ventana de hasta 262.144 tokens.
- Modo de razonamiento configurable: el motor expone un parámetro `reasoning-effort` con valor recomendado `xhigh`, probado con un sondeo específico.
- Llamada a herramientas mediante JSON: se valida en la suite de humo del pack un round-trip completo de tool-call JSON.
- Uso como agente: por nombre del modelo (`Agent-Venus`) y por los tags `agent` y `moe`, está orientado a tareas agénticas; la validación informativa cubre además un tratamiento de vigilancia de degeneración.
- Multimodalidad: la torre de visión está presente en el pack (`vision/mmproj`, `vision/text_vocab`) y el ejemplo de servicio la activa con `vision: "dynamic"`.
- Decodificación predictiva con MTP: los módulos `mtp/*` permiten predicción multi-token dentro del motor.
- Control de gramática: el ejemplo de despliegue activa `grammar: true`.
- Multilingüismo: no disponible (los idiomas soportados no están declarados en la tarjeta ni en los tags).

## Casos de uso
- Asistente agéntico con sesiones largas: con 262.144 tokens de contexto y KV en int8, el modelo puede mantener memoria de trabajo extensa entre llamadas a herramientas en una tarea de varios pasos, algo que el autor valida con el round-trip de llamada a herramienta en JSON.
- Automatización de flujos con herramientas: el soporte de tool calling en JSON permite conectarlo a esquemas de funciones y activar gramática (`grammar: true`) para forzar salidas estructuradas en pipelines de automatización.
- Agente multimodal sobre imagen: la torre de visión presente en el pack permite describir, interpretar o clasificar imágenes dentro de flujos agénticos (procesamiento de capturas, tickets, documentos escaneados), con resolución dinámica al configurar `vision: "dynamic"`.
- Razonamiento de alta intensidad por lotes: con `reasoning-effort: "xhigh"` y `max-running: 1`, encaja en trabajos offline donde la profundidad de razonamiento prima sobre la concurrencia (auditoría de código, resolución de incidencias complejas).
- Documentación técnica sobre corpus extensos: con 131.072-262.144 tokens, es adecuado para preguntas sobre repositorios, manuales o contratos enteros sin fragmentación agresiva.
- Inferencia optimizada en una sola GPU: el pack NVFP4/Q8_0 reduce la huella desde 105,8 GiB BF16 a 42,57 GiB, lo que permite servir un MoE de 35B (3B activos) en una RTX 5090 con KV int8.
- Decodificación acelerada de respuestas largas: los módulos MTP empaquetados permiten ejecutar predicción especulativa dentro de basalt para reducir pasos de decodificación en generaciones largas.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La única validación documentada es la suite de humo del pack en el motor basalt con contexto 262.144, KV int8 y visión activada: 2/2 pruebas bloqueantes superadas (round-trip de chat y round-trip de llamada a herramienta en JSON) y 2/2 pruebas informativas (sondeo de esfuerzo de razonamiento y vigilancia de degeneración).

## Requisitos de hardware
- VRAM para los pesos: 42,57 GiB en el formato NVFP4/Q8_0 empaquetado; a esta cifra hay que sumar la caché KV en int8 y el búfer de activaciones para el contexto elegido.
- Host de construcción y validación: una RTX 5090, según la tarjeta (`Built: 2026-12-28 on behemoth (RTX 5090 host)`).
- GPU de referencia: RTX 5090 (32 GB de VRAM) es la plataforma citada por el autor; para contextos muy grandes hay que ajustar mediante `fit-max-tokens: true`. No hay datos de compatibilidad con A100, H100 ni otras GPU en la información disponible.
- Opciones de despliegue: exclusivamente el motor basalt, que carga el archivo único `.basalt`; el ejemplo de configuración usa `alias`, `model`, `kv: "int8"`, `max-context: 262144`, `max-running: 1`, `grammar: true`, `fit-max-tokens: true`, `vision: "dynamic"` y `reasoning-effort: "xhigh"`. No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI.
- Concurrencia: el ejemplo configura `max-running: 1`, de modo que el servicio documentado es de una sola petición simultánea.
- Latencia y throughput: no disponibles; la tarjeta solo confirma la disponibilidad de MTP para decodificación predictiva, sin cifras medidas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion / formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kyunle/Agent-Venus-35BA3B-NVFP4-DQ8-Basalt | 35B totales, 3B activos (MoE) | hasta 262.144 | NVFP4 expertos + Q8_0 densas; basalt | MIT | Hugging Face, 1.011 descargas, 2 likes |
| inclusionAI/Agent-Venus-35BA3B (origen) | 35B totales, 3B activos (MoE) | no disponible | 141 shards BF16 (105,8 GiB) | MIT | Hugging Face (revisión `b462b7c0...`) |
| Qwen/Qwen4-35B-A3B (base) | 35B totales, 3B activos (MoE) | no disponible | no disponible | no disponible | Hugging Face |

Frente al checkpoint de origen, el pack basalt reduce el tamaño en disco de 113.646.871.661 bytes a 45.713.142.075 bytes (-59,8%) e incorpora KV en int8 y configuración de servicio en un solo archivo, a cambio de perder compatibilidad con motores de inferencia distintos de basalt. El modelo base `Qwen/Qwen4-35B-A3B` no está documentado en la información disponible más allá de su uso como referencia arquitectónica.

## Limitaciones y advertencias
- Sesgos: no se documentan; al heredar el checkpoint `inclusionAI/Agent-Venus-35BA3B`, los sesgos del modelo base y de los datos de entrenamiento no están caracterizados en la tarjeta.
- Alucinación: el pack no publica mediciones de fiabilidad ni evalúa alucinación; solo consta una prueba informativa de vigilancia de degeneración.
- Idioma: los idiomas soportados figuran como no disponibles, así que el rendimiento en castellano no está verificado.
- Licencia: MIT aplicada al pack, igual que al checkpoint de origen; el autor remite a la tarjeta del modelo fuente para los términos subyacentes.
- Restricción de motor: el archivo `.basalt` está empaquetado para el motor basalt mediante su imagen `basalt:local`; no se indica compatibilidad con ecosistemas como llama.cpp, vLLM o transformers, por lo que integrarlo en un stack distinto exige reconvertir a partir del BF16 original.
- Validación limitada: solo 4 pruebas de humo, 2 bloqueantes y 2 informativas, sin datos de calidad en tareas (no hay MMLU, HumanEval, GSM8K ni comparativas).
- Efectos de la cuantización: expertos en NVFP4 y proyecciones densas y PLE en Q8_0 implican pérdida de precisión respecto al BF16; no se documenta cuantificación de la torre de visión más allá del empaquetado de `vision/mmproj`.
- Configuración conservadora: el servicio de ejemplo fija `max-running: 1`, con el impacto en throughput que conlleva.
- Contexto de 262.144: aunque la configuración lo declara, la memoria KV en int8 a esa longitud consume VRAM adicional no cuantificada en la tarjeta.
- Reputación y soporte: el repositorio tiene 2 likes y 1.011 descargas, publicado un repositorio derivado de un usuario individual, no del equipo de inclusiónAI; el mantenimiento y la actualización no están garantizados.

## Enlaces
- Repositorio del pack en Hugging Face: https://huggingface.co/kyunle/Agent-Venus-35BA3B-NVFP4-DQ8-Basalt
- Modelo base en Hugging Face: https://huggingface.co/inclusionAI/Agent-Venus-35BA3B
- Modelo Qwen de referencia: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Revisión del checkpoint de origen: `b462b7c093d38d35e2fb877cf90a160667fc4a34` (https://huggingface.co/inclusionAI/Agent-Venus-35BA3B/tree/b462b7c093d38d35e2fb877cf90a160667fc4a34)
- Imagen del motor de conversión: `basalt:local`, digest `sha256:561b2033e90c0bd2b48cfa83a75d95fdfb0f7a63bc4f7bd653b8d4ba3c9a0a9b`
- Paper, blog y demo: no disponibles.
