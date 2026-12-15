# Dissuade3/DeepSeek-V4.1-Flash-1214-A4NX-2.2bpw

## Resumen

DeepSeek-V4.1-Flash-1214-A4NX-2.2bpw es una cuantización de tipo EXL3 a 2,2 bits por peso del modelo base `deepseek-ai/DeepSeek-V4.1-Flash-1214`, publicada por el usuario Dissuade3. El modelo base es un transformer de arquitectura Mixture-of-Experts (MoE) multimodal con entrada de texto e imagen, y esta versión cuantizada conserva el modelo completo: entrada de texto e imagen, las tres capas MTP (multi-token prediction) usadas para decodificación especulativa y la ventana de contexto completa.

La relevancia de esta ficha radica en que no es un checkpoint de propósito general: está diseñada específicamente para servirse en tres tarjetas NVIDIA CMP 170HX, empleando el codebook A4NX para los expertos enrutados, que solo puede decodificar una build modificada de vLLM mantenida por AlexBrandes. El repositorio ocupa 166,8 GB e incluye una copia INT8 de las matrices densas.

La licencia es MIT, la misma que la del modelo base, y el formato de pesos es safetensors con cuantización EXL3. Los idiomas soportados no están declarados en los metadatos del Hub.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Mixture-of-Experts) multimodal, con capas MTP y proyecciones Engram |
| Parametros totales | 79.239.695.570 (según metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (la model card indica que se conserva el contexto completo del base) |
| Tipos de cuantizacion | EXL3 a 2,2 bpw promedio; expertos enrutados en A4NX (2,0-2,5 bpw); matrices densas en EXL3 6 bits o INT8; vision tower y embeddings en BF16 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (EXL3), con archivo adicional `int8/dense.safetensors` en formato `dsv41-dense-w8-v1` |
| Tamano del repositorio | 166,8 GB |
| Libreria de inferencia | vLLM (build específica para CMP 170HX) |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE multimodal de DeepSeek con capacidad de procesar texto e imágenes. Esta versión cuantizada emplea EXL3 (exllamav3) con un esquema de cuantización mixta por capas: los expertos enrutados de las capas 0-6 y 36-39 se cuantizan a 2,5 bits por peso con codebook A4NX, mientras que los expertos enrutados de las capas 7-35 y de las tres capas MTP se cuantizan a 2,0 bits por peso con el mismo codebook. La atención (incluidos el compresor y el indexador), los expertos compartidos, las proyecciones Engram, las matrices restantes de las capas MTP y la LM head se almacenan con codebook `mul1` a 6 bits, con una copia INT8 alternativa en `int8/dense.safetensors` (8,1 GB). La vision tower y los embeddings de tokens permanecen en BF16.

La conversión se realizó con exllamav3 1.6.6 y la rama `a4nx` del fork de AlexBrandes (commit `6cfd44b2`), usando la receta de tensores de la release 1017. La calibración empleó 256 filas de 2.048 tokens. Se verificó que los 192.481 nombres, dtypes y formas de tensores coinciden con la release 1017, así como los 1.991 tensores del archivo INT8. Las tablas Engram (shards 47-48 del repositorio original) no se incluyen y se leen en tiempo de ejecución desde el repositorio base en la revisión `8108c1f477ea07125394e8be834696f6f9b13cfe`.

## Capacidades

- Generación de texto e imagen a texto (pipeline `image-text-to-text`).
- Razonamiento y conversación multi-turno (etiqueta `conversational`).
- Decodificación especulativa mediante tres capas MTP (multi-token prediction) conservadas en el checkpoint.
- Soporte de tool calling y manejo de resultados de herramientas, gestionado por la plantilla de chat (que difiere de la release 1017 en el tratamiento de tool-result y content-block).
- Capacidades multilingües: no disponibles en los metadatos.
- Arquitectura MoE con expertos compartidos y enrutados, más proyecciones Engram.
- Modo de razonamiento con etiquetas think: no disponible en la información proporcionada.

## Casos de uso

- Inferencia multimodal en hardware de bajo coste: el checkpoint está optimizado para servirse en tres NVIDIA CMP 170HX, lo que permite desplegar un modelo MoE de ~79.000 millones de parámetros en GPUs de minería reacondicionadas con 166,8 GB de pesos totales repartidos entre las tres tarjetas.
- Investigación en cuantización extrema: sirve como referencia reproducible de cuantización EXL3 a 2,2 bpw con codebook A4NX, útil para estudiar el impacto de la cuantización mixta por capas (2,0-2,5 bpw en expertos, 6 bits en densas) en la calidad de un MoE grande.
- Despliegue de agentes con decodificación especulativa: las tres capas MTP conservadas permiten acelerar la generación en entornos de vLLM donde la latencia por token es crítica.
- Procesamiento de documentos con imágenes: al conservar la vision tower en BF16, el modelo puede realizar tareas de image-text-to-text (descripción, extracción de información, VQA) sin degradación de la torre visual.
- Evaluación comparativa de recetas de cuantización: la coincidencia exacta de nombres, dtypes y formas con la release 1017 facilita comparar ambas cuantizaciones bajo las mismas condiciones de servicio.
- Integración en pipelines de vLLM personalizados: el formato A4NX y la build de AlexBrandes permiten servir el modelo con la misma receta de tres tarjetas y los mismos ajustes de layout descritos en el README del repositorio de serving.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que la precisión "not measured yet" y remite a las cifras de la release 1017 en su propia model card.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 166,8 GB (incluida la copia INT8 de 8,1 GB); el peso efectivo en inferencia se reparte entre tres tarjetas CMP 170HX según la receta de serving.
- GPU recomendadas: tres NVIDIA CMP 170HX, según la model card y la receta de AlexBrandes.
- Compatibilidad con GPU de consumo: no disponible; el formato A4NX solo lo decodifica la build específica de vLLM para CMP 170HX, por lo que no es desplegable en RTX 4090 u otras consumer GPU con el stack estándar.
- Opciones de despliegue: únicamente la build de vLLM de AlexBrandes (`AlexBrandes/cmp170hx-deepseek-v41-flash`). Stock exllamav3, TabbyAPI y vLLM upstream no pueden cargar este checkpoint.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-A4NX-2.2bpw (este) | 79.239.695.570 | no disponible | EXL3 2,2 bpw, A4NX | MIT | Hugging Face, requiere vLLM CMP 170HX |
| DeepSeek-V4.1-Flash-1017-A4NX-2.2bpw | no disponible | no disponible | EXL3 2,2 bpw, A4NX | MIT | Hugging Face, misma receta de serving |
| DeepSeek-V4.1-Flash-1214 (base) | no disponible | no disponible | FP8/BF16 original | MIT | Hugging Face |

## Limitaciones y advertencias

- El checkpoint solo es cargable con la build de vLLM de AlexBrandes para CMP 170HX; exllamav3 estándar, TabbyAPI y vLLM upstream no lo soportan.
- Las tablas Engram no están incluidas en el repositorio y deben descargarse del repositorio base en la revisión `8108c1f477ea07125394e8be834696f6f9b13cfe`; sin ellas el modelo no funciona correctamente.
- La precisión no ha sido medida; no hay datos de benchmarks para esta cuantización concreta.
- La cuantización a 2,0-2,5 bpw en los expertos enrutados implica una degradación de calidad no cuantificada frente al modelo base.
- Los idiomas soportados no están declarados en los metadatos.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que no ha sido validado por la comunidad.
- La plantilla de chat difiere de la release 1017 en el tratamiento de tool-result y content-block, lo que puede afectar a la integración con frameworks de agentes.
- Licencia MIT: permite uso comercial sin restricciones adicionales, pero el modelo base y la receta de serving tienen sus propios créditos y condiciones (AlexBrandes, turboderp).

## Enlaces

- Hugging Face: https://huggingface.co/Dissuade3/DeepSeek-V4.1-Flash-1214-A4NX-2.2bpw
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Release 1017 de referencia: https://huggingface.co/codebrandes/DeepSeek-V4.1-Flash-1017-A4NX-2.2bpw
- Receta de serving (vLLM CMP 170HX): https://github.com/AlexBrandes/cmp170hx-deepseek-v41-flash
- Especificación del formato A4NX: https://github.com/AlexBrandes/exllamav3/blob/6cfd44b2fca93bf5420f416a0c05e3563af2f4a0/doc/a4nx.md
- Fork de exllamav3 con rama a4nx: https://github.com/AlexBrandes/exllamav3/tree/6cfd44b2fca93bf5420f416a0c05e3563af2f4a0
- exllamav3 (turboderp): https://github.com/turboderp-org/exllamav3
