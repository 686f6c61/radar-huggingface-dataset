# darrellbest/Qwen3.8-Flash-Next-heretic-Magma-MLX-4bit

## Resumen

Qwen3.8-Flash-Next-heretic-Magma-MLX-4bit es una cuantización comunitaria de 4 bits en formato MLX del modelo trohrbaugh/Qwen3.8-Flash-Next-heretic-2, que a su vez es una versión "abliterada" (decensurada mediante la técnica de abliteration) de Qwen/Qwen3.8-Flash-Next de Alibaba. El autor de esta ficha, darrellbest, no modifica los pesos más allá de la cuantización: se limita a empaquetar los tensores en el layout `qwen4_exp` de mlx-serve y a incluir la tabla n-gram (PLE) completa en BF16 para que el modelo funcione de forma autónoma en Apple Silicon.

El modelo tiene 128.799.735.699 parámetros totales (unos 128,8 mil millones) y un repositorio de 175,5 GB, dominado por la tabla n-gram de 102 GB que se incluye sin cuantizar. La arquitectura es un transformer con mezcla de expertos (MoE) y atención híbrida (atención lineal en parte de las capas), según se deduce de la estructura de tensores descrita en la model card (expertos enrutados, expertos compartidos y proyecciones de salida de atención lineal).

Su relevancia es doble: por un lado, demuestra que es posible ejecutar un modelo de ~129B en un Mac con memoria unificada gracias a la cuantización 4-bit y a una tabla PLE mapeada en memoria desde disco; por otro, es un ejemplo de la corriente de modelos "abliterados" que eliminan los mecanismos de rechazo del modelo original, con las implicaciones éticas y legales que ello conlleva.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE) y atención híbrida (atención lineal en capas superiores), con tabla n-gram (PLE) y cabeza MTP |
| Parámetros totales | 128.799.735.699 (~128,8B) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | 4-bit uniforme, grupo 64, ponderada por imatrix (este repo); tabla n-gram en BF16 (16 bits) o cuantizable a 8/6/4 bits en repo aparte |
| Idiomas soportados | no disponible |
| Licencia | Qwen Community License 1.0 (license_name: qwen-community-1.0) |
| Formato de pesos | safetensors + `ngram_table.bin` (BF16), layout `qwen4_exp` de MLX |

## Arquitectura y entrenamiento

La arquitectura es un transformer con mezcla de expertos (MoE), tal y como revela la estructura de tensores: la model card menciona "expert and shared-expert `down_proj`" en las capas 31-35, lo que confirma la presencia de expertos enrutados y expertos compartidos. Además, las capas 32-47 contienen proyecciones de salida de atención lineal (`out_proj`), lo que indica un esquema de atención híbrida que combina atención estándar con atención lineal en las capas superiores. El modelo incorpora una tabla n-gram (PLE) de 102 GB en BF16 que se mapea en memoria y de la que se leen unas pocas filas por token, y una cabeza MTP (multi-token prediction).

El proceso de "abliteration" aplicado por trohrbaugh mediante Heretic (fork personalizado v1.3.0+custom) modificó exactamente 26 tensores respecto al original: los `down_proj` de expertos y expertos compartidos de las capas 31-35 y las proyecciones de salida de atención (`o_proj` / `out_proj` de atención lineal) de las capas 32-47. El resto de tensores son idénticos byte a byte, incluida la tabla n-gram completa (los 128 shards comparados) y la cabeza MTP. Esta cuantización parte del checkpoint BF16 heretic y aplica cuantización 4-bit con grupo 64 usando una imatrix recalculada específicamente para el modelo heretic.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo original.

## Capacidades

- Generación de texto y razonamiento general, heredadas del modelo base Qwen3.8-Flash-Next.
- Capacidades de codigo y uso en agentes, segun la model card (la cuantizacion esta "calibrada para coding and agent use").
- Tabla n-gram (PLE) que actua como memoria de patrones de secuencia, mapeada en memoria desde disco.
- Cabeza MTP (multi-token prediction) conservada intacta respecto al original.
- Modo "abliterado": responde a solicitudes que el modelo original rechazaria (esto es una capacidad tecnica, no una garantia de calidad).
- Soporte de tool calling / function calling: no disponible (no se menciona en la informacion).
- Capacidades multilingues: no disponible.
- Capacidades de vision o audio: no disponible.

## Casos de uso

- **Ejecución local en Apple Silicon de un modelo de ~129B**: gracias a la cuantización 4-bit y a la tabla PLE mapeada en memoria, es posible ejecutar un modelo de gran tamaño en un Mac con memoria unificada suficiente, manteniendo la tabla en NVMe rápido en lugar de en RAM.
- **Desarrollo y prueba de pipelines de agentes en local**: la model card indica que la cuantización está calibrada para uso en coding y agentes, por lo que sirve para iterar sobre flujos multi-paso sin depender de APIs externas.
- **Investigación sobre abliteration y alineación**: al conservar solo 26 tensores modificados respecto al original, es un caso de estudio controlado para medir el efecto de la abliteration sobre el comportamiento del modelo.
- **Generación de código asistida en entornos sin conectividad**: un modelo de este tamaño en local permite autocompletado y generación de código sin enviar datos a terceros.
- **Prototipado de asistentes conversacionales con memoria de patrones**: la tabla n-gram (PLE) puede aprovecharse para tareas que se beneficien de recuperación de secuencias frecuentes.
- **Evaluación comparativa de cuantizaciones**: el repo ofrece variantes de tabla n-gram a 8, 6 y 4 bits, lo que permite medir el compromiso entre calidad y uso de disco.
- **Despliegue en mlx-serve o magma-mlx**: el layout `qwen4_exp` es compatible con ambas herramientas, lo que facilita montar un servidor de inferencia local.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que la evaluación (puntuaciones KL y de rechazo en Apple Silicon) está pendiente y se añadirá más adelante; remite al repo GGUF para los números medidos de los mismos pesos en llama.cpp.

## Requisitos de hardware

- **Memoria unificada**: el modelo cuantizado a 4 bits ocupa una fracción de los 128,8B parámetros; la tabla n-gram de 102 GB se mapea en memoria desde disco y no consume RAM unificada, pero requiere NVMe rápido.
- **Almacenamiento**: el repo completo ocupa 175,5 GB; es necesario espacio en disco para los safetensors cuantizados más la tabla `ngram_table.bin` de 102 GB.
- **GPU recomendadas**: el formato MLX está pensado para Apple Silicon (chips de la familia M). No se indica compatibilidad con CUDA en esta ficha; la model card menciona que los packs se construyeron en una máquina Linux/CUDA, pero la inferencia aquí es MLX.
- **¿Cabe en GPU de consumo?**: en el ecosistema Apple, requiere un Mac con memoria unificada suficiente para los pesos 4-bit; no se dispone de la cifra exacta de VRAM/RAM necesaria.
- **Opciones de despliegue**: mlx-serve (ddalcu) y magma-mlx (Magma). Ambos leen la tabla BF16; para ahorrar disco se puede sustituir por una tabla cuantizada del repo darrellbest/Qwen3.8-Flash-Next-heretic-Magma-NgramTable.
- **Latencia y throughput**: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-Flash-Next-heretic-Magma-MLX-4bit (este) | ~128,8B | no disponible | 4-bit MLX | Qwen Community 1.0 | Hugging Face, MLX |
| trohrbaugh/Qwen3.8-Flash-Next-heretic-2 (base) | no disponible | no disponible | BF16 | Qwen Community 1.0 | Hugging Face |
| Qwen/Qwen3.8-Flash-Next (original) | no disponible | no disponible | BF16 | Qwen Community 1.0 | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- **Modelo abliterado**: la model card advierte explícitamente de que los modelos abliterados cumplen solicitudes dañinas con mucha más frecuencia que el original; el usuario es responsable del uso.
- **Riesgo de alucinación**: no se han publicado evaluaciones de fidelidad; al ser una cuantización 4-bit de un modelo modificado, el riesgo puede ser mayor que en el original.
- **Licencia restrictiva**: la Qwen Community License 1.0 exige mantener el aviso; los productos con más de 100M de usuarios activos mensuales o 20M USD de ingresos mensuales deben mostrar el nombre del modelo; un negocio de Model-as-a-Service o AI Work Assistant requiere licencia separada de Qwen antes del uso comercial. El texto de `LICENSE` prevalece sobre el resumen de la model card.
- **Sin evaluación en Apple Silicon**: las puntuaciones KL y de rechazo están pendientes; no hay garantía de que la calidad se mantenga respecto al BF16.
- **Requisito de disco y NVMe**: la tabla n-gram de 102 GB debe residir en almacenamiento rápido; en discos lentos el rendimiento se degradará.
- **Idiomas y contexto no documentados**: no se dispone de información sobre cobertura lingüística ni longitud de contexto.
- **No afiliado a Qwen ni a los autores de Heretic**: es una cuantización no oficial de la comunidad.

## Enlaces

- Hugging Face (este repo): https://huggingface.co/darrellbest/Qwen3.8-Flash-Next-heretic-Magma-MLX-4bit
- Modelo base heretic: https://huggingface.co/trohrbaugh/Qwen3.8-Flash-Next-heretic-2
- Modelo original Qwen: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Heretic (herramienta de abliteration): https://github.com/p-e-w/heretic
- mlx-serve (layout MLX): https://github.com/ddalcu/mlx-serve
- Tablas n-gram cuantizadas: https://huggingface.co/darrellbest/Qwen3.8-Flash-Next-heretic-Magma-NgramTable
