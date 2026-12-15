# Harsha001/DeepSeek-V4.1-Flash-1214-Uncensored-1-DGX-StrixHalo-GGUF

## Resumen

DeepSeek-V4.1-Flash-1214-Uncensored-1-DGX-StrixHalo-GGUF es una cuantización agresiva en formato GGUF del modelo DeepSeek-V4.1-Flash-1214 (arquitectura MoE de DeepSeek, con 646.558.342.704 parámetros totales según los metadatos del Hub), previamente sometido a un proceso de abliteración para eliminar rechazos. El repositorio lo publica el usuario Harsha001 y está diseñado específicamente para ejecutarse en un único AMD Ryzen AI Max+ 395 (Strix Halo) con 128 GB de memoria unificada, manteniendo unos 97 GiB en memoria de GPU y dejando una tabla Engram de 110,6 GB en SSD para lectura bajo demanda.

La relevancia de esta ficha radica en que demuestra una técnica de compresión extrema para modelos MoE de gran tamaño: poda de expertos por capa mediante la puntuación REAP (se conservan 312 de 384 expertos en el build principal), cuantización de 1 a 2 bits en los expertos (tipos ROCmIQ1_S y ROCmIQ2_XXS), Q8_0 para todo lo que no son expertos e IQ4_NL para la tabla Engram. El autor advierte explícitamente de que los archivos no se han probado todavía en una GPU real, por lo que no hay datos de calidad ni de velocidad medidos.

El modelo base es MIT y el checkpoint abliterado también es MIT, de modo que la licencia de esta redistribución es MIT. Es un caso de uso muy nicho: inferencia local de un modelo de cientos de miles de millones de parámetros en hardware de consumo con memoria unificada, a costa de una pérdida de calidad no cuantificada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts) transformer, según las etiquetas del repositorio; detalles de capas y atención no disponibles |
| Parametros totales | 646.558.342.704 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | 65.536 tokens en el ejemplo de ejecución del autor (`-c 65536`); contexto máximo nativo del modelo base no disponible |
| Tipos de cuantizacion | IQ1_S y IQ2_XXS en variantes ROCmIQ (ROCmIQ1_S, ROCmIQ2_XXS) para expertos; Q8_0 para el resto de pesos; IQ4_NL para la tabla Engram; matriz de importancia (imatrix) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF, dividido en 2 shards (shard 1: modelo; shard 2: tabla Engram de 110,6 GB) |

## Arquitectura y entrenamiento

El modelo subyacente es DeepSeek-V4.1-Flash-1214, un transformer de tipo Mixture of Experts con 646.558.342.704 parámetros totales. El repositorio no documenta el número de expertos por capa, los parámetros activos por token, la longitud de contexto nativa ni los datos de entrenamiento (tokens, composición del dataset, RLHF/DPO) del modelo original; esa información correspondería a la model card de deepseek-ai/DeepSeek-V4.1-Flash-1214, que no se incluye en la información proporcionada.

Sobre el modelo base se aplicaron dos transformaciones. Primero, una edición de rechazos (abliteration) realizada por Piecrust en 62 proyecciones de salida, sin modificar los expertos. Segundo, una compresión específica para Strix Halo: ranking de expertos por capa con la puntuación REAP (router-weighted expert activation pruning), conservando 312 de 384 expertos en el build `IQ1_S_ROCMIQ-E312` y 331 de 384 en el build dinámico `IQ1_S_ROCMIQ-E331-DYN` (que usa ROCmIQ2_XXS en las primeras y últimas 8 capas y ROCmIQ1_S en el resto). La matriz de importancia se calculó sobre el modelo completo con texto de calibración, agéntico y de código, en GPU. La receta sigue la línea de GSQ-RCO (IST-DASLab) y de los cuantizados dinámicos por capa de Unsloth. El soporte de DeepSeek-V4.1 en llama.cpp proviene del pull request #30817 (Daniel Han), incluido en el fork ROCmFPX.

## Capacidades

- Generación de texto conversacional en formato GGUF (`pipeline_tag: text-generation`, etiqueta `conversational`).
- Razonamiento y código: la matriz de importancia se calibró con texto agéntico y de código, lo que sugiere uso previsto en tareas de programación y agentes, aunque no hay evaluación publicada.
- Respuestas sin rechazos: el checkpoint base está abliterado; el autor no ha medido la tasa de rechazos en estos builds y remite a la model card de Piecrust.
- Compatibilidad con endpoints: la etiqueta `endpoints_compatible` indica que puede servirse mediante una API compatible con OpenAI a través de `llama-server`.
- Capacidades multilingües: no disponibles (el repositorio no declara idiomas).
- Tool calling, modo thinking, visión o audio: no disponibles en la información proporcionada.

## Casos de uso

- Inferencia local de un MoE de gran tamaño en un equipo único: el caso principal es ejecutar un modelo de 646.000 millones de parámetros totales en un Ryzen AI Max+ 395 con 128 GB de memoria unificada, reservando unos 97 GiB a la GPU y dejando la tabla Engram en NVMe. Es adecuado porque la poda REAP y la cuantización de 1-2 bits reducen el modelo lo suficiente para caber en ese presupuesto de memoria.
- Experimentación en investigación sobre cuantización extrema: el repositorio sirve para reproducir y comparar recetas de cuantización (ROCmIQ frente a GSQ-RCO y cuantización dinámica por capa) en un modelo MoE grande, con listas de expertos conservados (`keep_reap_*.json`) para auditar el proceso.
- Evaluación de abliteración: permite estudiar el efecto de eliminar rechazos en 62 proyecciones de salida sobre un modelo MoE grande, comparando respuestas con el modelo base MIT original.
- Servidor de chat compatible con OpenAI: con `llama-server --jinja -c 65536` se expone una API conversacional de 65.536 tokens de contexto para pruebas de integración con clientes existentes.
- Desarrollo de kernels y formatos ROCmIQ: el fork ROCmFPX y los tipos ROCmIQ están pensados para GPU vía Vulkan, por lo que el repositorio es un banco de pruebas para validar esos kernels en hardware AMD Strix Halo.
- Pruebas de rendimiento en memoria unificada: el autor pide a la comunidad resultados de `llama-bench` (pp512 / tg128) para medir latencia y throughput reales de un MoE de este tamaño con pesos en SSD y GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor indica explícitamente que los archivos no se han probado en una GPU y que las cifras de calidad y velocidad se añadirán más adelante.

## Requisitos de hardware

- VRAM estimada: unos 97,3 GiB en memoria de GPU para el build `IQ1_S_ROCMIQ-E312` y aproximadamente 97,3 GiB para `IQ1_S_ROCMIQ-E331-DYN`; la tabla Engram de 110,6 GB permanece en SSD y se lee bajo demanda.
- Hardware objetivo: un único AMD Ryzen AI Max+ 395 (Strix Halo) con 128 GB de memoria unificada. Es imprescindible configurar unos 100 GiB de memoria gráfica (ajuste de memoria gráfica máxima en BIOS o AMD Software en Windows, o elevar el límite GTT en Linux).
- Almacenamiento: NVMe rápido obligatorio, porque la tabla Engram se lee desde disco; el tamaño del repositorio es de 329,5 GB.
- GPU recomendadas: no hay recomendaciones para A100, H100 ni RTX 4090 en la información disponible; el diseño está orientado a GPU integrada AMD con Vulkan.
- Opciones de despliegue: fork ROCmFPX de llama.cpp (compilado con `-DGGML_VULKAN=ON`), ejecutando `llama-server` con `-ngl 99 -lm mmap -c 65536 --jinja`. La opción `-lm mmap` es obligatoria para evitar que la tabla Engram se cargue entera en RAM.
- Latencia y throughput: no disponibles; el autor solicita mediciones de `llama-bench` pp512 y tg128 a la comunidad.

## Comparativa con modelos similares

| Modelo | Parámetros totales | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-Uncensored-1-DGX-StrixHalo-GGUF (este) | 646.558.342.704 | 65.536 en el ejemplo de ejecución | MIT | GGUF, 2 shards, 329,5 GB de repo | Poda REAP a 312/384 expertos, ROCmIQ 1-2 bits, sin probar en GPU |
| DeepSeek-V4.1-Flash-1214 (base) | 646.558.342.704 | no disponible | MIT | Pesos nativos en Hugging Face | Modelo original de DeepSeek; sin poda ni cuantización extrema |
| Piecrust/DeepSeek-V4.1-Flash-1214-Abliterated | no disponible | no disponible | MIT | Pesos abliterados en Hugging Face | Edición de rechazos en 62 proyecciones de salida, expertos sin cambios |
| DeepSeek-V4.1-Flash-1017-Uncensored-GSQ-RCO-StrixHalo-GGUF | no disponible | no disponible | no disponible | GGUF en Hugging Face | Checkpoint anterior del mismo autor para Strix Halo; receta GSQ-RCO |

No se dispone de datos de rendimiento para ninguna de las alternativas en la información proporcionada, por lo que la comparativa se limita a parámetros, licencia y formato.

## Limitaciones y advertencias

- Los archivos no se han probado en una GPU: no hay mediciones de calidad, latencia ni throughput, y el propio autor lo advierte.
- La cuantización a 1-2 bits en los expertos y la poda de 72 de 384 expertos (o 53 en el build dinámico) implican una degradación de calidad no cuantificada.
- El modelo está abliterado: responde a peticiones que el modelo original rechaza, lo que traslada al usuario la responsabilidad legal y ética del uso.
- La tasa de rechazos de estos builds no se ha medido; el autor remite a la model card de Piecrust.
- La tabla Engram de 110,6 GB debe residir en SSD y leerse bajo demanda; sin `-lm mmap` el runtime intenta cargarla en RAM y no cabe. El rendimiento dependerá de la velocidad del NVMe.
- Requiere configurar unos 100 GiB de memoria gráfica en BIOS, AMD Software o mediante el límite GTT en Linux; en configuraciones por defecto no arrancará.
- Los tipos ROCmIQ están pensados para GPU vía Vulkan; no hay soporte documentado para otras rutas de ejecución.
- No se declaran idiomas soportados ni contexto máximo nativo; el ejemplo usa 65.536 tokens, pero no se confirma que sea el límite del modelo.
- Licencia MIT: permite uso comercial, pero el modelo base y el checkpoint abliterado son de terceros y sus condiciones deben respetarse igualmente.
- El repositorio solo selecciona, cuantiza y reempaqueta pesos; el crédito y la responsabilidad sobre el modelo, la cuantización y la edición de rechazos corresponden a sus autores.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Harsha001/DeepSeek-V4.1-Flash-1214-Uncensored-1-DGX-StrixHalo-GGUF
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Checkpoint abliterado: https://huggingface.co/Piecrust/DeepSeek-V4.1-Flash-1214-Abliterated
- Checkpoint anterior para Strix Halo: https://huggingface.co/Harsha001/DeepSeek-V4.1-Flash-1017-Uncensored-GSQ-RCO-StrixHalo-GGUF
- Fork ROCmFPX de llama.cpp: https://github.com/HarshaVardhan3002/ROCmFPX
- Pull request de soporte DeepSeek-V4.1 en llama.cpp: https://github.com/ggml-org/llama.cpp/pull/30817
- Artículos GSQ-RCO (IST-DASLab): arXiv:2604.18556 y arXiv:2605.00649
- Tab de discusión del repositorio: https://huggingface.co/Harsha001/DeepSeek-V4.1-Flash-1214-Uncensored-1-DGX-StrixHalo-GGUF/discussions
