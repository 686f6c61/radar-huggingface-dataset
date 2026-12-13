# indrazor/Qwen4-35B-A3B-abliterated-NInfer

## Resumen

Qwen4-35B-A3B-abliterated-NInfer es un artefacto nativo de NInfer v3, derivado del modelo abliterado `orcarouter/Qwen4-35B-A3B-abliterated`, que a su vez parte de `Qwen/Qwen4-35B-A3B`. Se trata de un modelo de mezcla de expertos (MoE) de 35.000 millones de parámetros totales con unos 3.000 millones activos por token, atención híbrida lineal y dispersa, cabeza MTP integrada y una tabla de embeddings n-gram de 20.000 millones de parámetros. El autor del artefacto es `indrazor`, y su propósito es empaquetar el modelo abliterado en el formato propietario NInfer para ejecutarlo en una única Tesla V100 de 32 GB (arquitectura `sm_70`), mediante el port `NInfer-volta`.

La relevancia de esta ficha radica en dos factores. Primero, el modelo base incorpora la eliminación de rechazos (abliteration) mediante proyección de un subespacio de rechazo tridimensional estimado a partir de las activaciones del propio modelo, sin reentrenamiento. Segundo, el artefacto demuestra una conversión de precisión mixta (nvfp4, fp8_e4m3fn, nf4, q4/q5/q6, q8) optimizada para hardware Volta, que carece de tensor cores FP4/FP8, manteniendo un inventario de tensores byte a byte idéntico al de la conversión estándar de Qwen4.

El modelo es multimodal (pipeline `image-text-to-text`), conversacional, con licencia Apache 2.0 heredada del modelo base, y está pensado para despliegue en servidor con NInfer-volta, no para inferencia estándar en bibliotecas como Transformers o vLLM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atención híbrida lineal y dispersa, cabeza MTP y tabla de embeddings n-gram (PLE) |
| Parametros totales | 35B (aproximado, según nombre del modelo) |
| Parametros activos | ~3B por token (MoE) |
| Longitud de contexto | Hasta 184.320 tokens en la configuración medida (pool KV de ~802.816 tokens FP8) |
| Tipos de cuantizacion | nvfp4 (expertos enrutados), fp8_e4m3fn (lineales, embedding, cabeza), nf4_g16 (tabla PLE), q8_g32 (DFlash2 drafter), q4/q5/q6_g64 (encoder de visión), bf16/fp32/int32 (normas, routers, controles) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.ninfer` propietario de NInfer v3 (dividido en dos ficheros: 32.000.000.000 bytes + 2.205.638.660 bytes) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con aproximadamente 35.000 millones de parámetros totales y unos 3.000 millones activos por token. Incorpora atención híbrida (lineal y dispersa), una cabeza MTP (multi-token prediction) integrada y una tabla de embeddings n-gram de 20.000 millones de parámetros (PLE, paged lookup embeddings) con 10 millones de filas. La variante abliterada elimina la alineación de seguridad proyectando fuera de los pesos un subespacio de rechazo tridimensional estimado a partir de las activaciones del propio modelo; afecta a las salidas de atención y atención lineal, a las proyecciones de salida de expertos enrutados y compartidos, a la proyección de valor del embedding n-gram, al embedding de tokens y a la cabeza MTP. No se entrenó nada y la torre de visión (ViT de 27 capas) queda intacta.

La conversión a NInfer utiliza la receta `qwen4_35b_a3b_a16`, que produce pesos codificados idénticos a la receta estándar `qwen4_35b_a3b`; la única diferencia es el permiso de activación de los expertos enrutados (`A16Only` en lugar de `AllowA4`), ya que la V100 no dispone de tensor cores FP4/FP8 y la ruta W4A4 resulta inalcanzable. El artefacto contiene 1.361 objetos, 1.354 tensores, 7 recursos y 1.663 bindings, con un histograma de formatos idéntico al de la conversión estándar de Qwen4. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF/DPO en la información proporcionada.

## Capacidades

- Generación de texto conversacional multi-turno con contexto largo (hasta 184.320 tokens en la configuración medida).
- Procesamiento multimodal de imagen y vídeo mediante el encoder ViT de 27 capas (pipeline `image-text-to-text`).
- Razonamiento y generación de código y matemáticas (capacidades heredadas del modelo base Qwen4-35B-A3B, sin datos de benchmarks en la información disponible).
- Decodificación especulativa mediante el drafter DFlash2 de 5 capas con ventana deslizante (`W=2048`) y `K=7` tokens de borrador.
- Predicción multi-token (MTP) integrada en la arquitectura.
- Uso de tabla de embeddings n-gram paginada en host (PLE) para ampliar la capacidad del modelo sin ocupar VRAM.
- Capacidades multilingües: no disponible en la información proporcionada.
- Tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.

## Casos de uso

- Despliegue de inferencia en hardware Volta legacy: el artefacto permite ejecutar un MoE de 35B en una única Tesla V100 de 32 GB, con pesos residentes de 20,0 GiB y tabla PLE de 10,7 GiB en RAM host, lo que resulta adecuado para organizaciones con parques de V100 existentes que no pueden migrar a Ampere o Hopper.
- Servicio conversacional multi-turno con contexto largo: con 184.320 tokens de contexto y hasta 4,36 contextos completos simultáneos en el pool KV de 802.816 tokens FP8, el modelo puede gestionar conversaciones extensas o documentos largos sin truncamiento.
- Procesamiento de imágenes y vídeo en pipelines de análisis: la torre de visión intacta y el presupuesto de memoria de 1 GiB permiten tareas de descripción, extracción de información o moderación visual dentro del mismo servidor.
- Generación de contenido sin restricciones de rechazo para investigación sobre alineación: el modelo abliterado reduce la tasa de rechazo ante prompts dañinos del 91,9% al 7,2%, lo que lo hace útil para estudiar comportamiento de modelos sin capas de rechazo, siempre con moderación externa.
- Servicio de inferencia concurrente de baja latencia: con 337 tok/s agregados en 3 flujos concurrentes y 162-178 tok/s en decodificación individual, es adecuado para endpoints de chat o generación de texto en producción con moderación de concurrencia.
- Integración en pipelines de CI/CD para generación de código: aunque no se documenta tool calling, el modelo puede servir como generador de parches o documentación dentro de flujos automatizados, con la salvedad de que la licencia Apache 2.0 permite uso comercial.
- Evaluación comparativa de cuantizaciones en hardware antiguo: el artefacto sirve como referencia para medir el impacto de nvfp4/fp8/nf4 en un V100 frente a conversiones estándar, dado que el inventario de tensores es idéntico.

## Benchmarks y rendimiento

Rendimiento medido en el host de conversión (V100-32GB única, relojes de fábrica, límite de 180 W, DFlash2 `K=7`, visión activada):

| Carga de trabajo | Resultado |
|---|---|
| Decodificación, 400 tokens generados | 162,4 / 178,8 tok/s (2 ejecuciones, contexto 32K) |
| Decodificación, 400 tokens, vía llama-swap | 166,5 tok/s (contexto 184.320) |
| Decodificación, 3 flujos concurrentes | 105,2 / 120,6 / 111,6 tok/s = 337 tok/s agregados |
| Prefill | 446–808 tok/s |
| Aceptación del borrador DFlash2 | 229–283 / 768 (~30–34%) |
| Pesos residentes | 20,0 GiB |
| Tabla PLE (RAM host) | 10,7 GiB |
| Pool de contexto | 9,99 GiB en dispositivo, ~802.816 tokens KV FP8 |
| Contextos a 184.320 | 4,36 completos |
| Carga en frío hasta listo | 58,9 s |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la información disponible. El autor indica que los benchmarks de capacidad del modelo abliterado se mantienen sin cambios dentro del intervalo de confianza del 95% respecto al modelo base, pero no se aportan cifras.

## Requisitos de hardware

- VRAM estimada: 20,0 GiB de pesos residentes en dispositivo, más 9,99 GiB de pool KV y 1 GiB de presupuesto de visión; total aproximado de 31 GiB, ajustado a una V100 de 32 GB.
- RAM host: 10,7 GiB para la tabla PLE paginada, más overhead del servidor.
- GPU recomendada: Tesla V100 de 32 GB (sm_70). El artefacto está específicamente convertido para Volta; no se documenta compatibilidad con Ampere, Hopper ni GPUs consumer.
- GPU consumer: no disponible; el artefacto no está pensado para GPUs consumer y requiere el runtime NInfer-volta.
- Opciones de despliegue: NInfer-volta (preset `v100-release`), con binario `ninfer-serve` y configuración TOML; compatible con llama-swap para gestión de modelos.
- Latencia y throughput: decodificación de 162-178 tok/s individual, 337 tok/s agregados con 3 flujos, prefill de 446-808 tok/s, carga en frío de 58,9 s. El contexto máximo práctico es de 184.320 tokens (no 305K) porque el pool KV es de 802.816 tokens.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-abliterated-NInfer (este) | 35B totales, ~3B activos | 184.320 tokens (config. medida) | Apache 2.0 | Hugging Face, formato NInfer | Optimizado para V100 sm_70 |
| Qwen4-35B-A3B (stock) | 35B totales, ~3B activos | no disponible | Apache 2.0 | Hugging Face | Modelo base con alineación de seguridad intacta |
| orcarouter/Qwen4-35B-A3B-abliterated | 35B totales, ~3B activos | no disponible | Apache 2.0 | Hugging Face | Versión abliterada en formato estándar, sin conversión NInfer |

No se dispone de datos de benchmarks comparativos ni de otros modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- La abliteración reduce sustancialmente la alineación de seguridad: la tasa de rechazo ante prompts dañinos cae del 91,9% al 7,2%, por lo que el modelo cumplirá muchas peticiones dañinas, poco éticas, ofensivas o ilegales que el modelo estándar rechazaría. Es imprescindible añadir capas propias de seguridad, moderación y prevención de abuso antes de cualquier despliegue.
- El autor declina responsabilidad sobre los usos y las salidas del modelo; el usuario asume toda la responsabilidad.
- Riesgo de alucinación: no cuantificado en la información disponible, pero inherente a los modelos generativos de este tamaño.
- Idiomas soportados no documentados; no se puede garantizar calidad multilingüe.
- El artefacto solo es compatible con el runtime NInfer-volta y la arquitectura sm_70; no se documenta su uso con vLLM, llama.cpp, Ollama, TGI ni Transformers.
- El contexto máximo práctico es de 184.320 tokens, no los 305K que podría sugerir la arquitectura, debido al tamaño del pool KV.
- La licencia Apache 2.0 permite uso comercial, pero las implicaciones legales y éticas del modelo abliterado recaen sobre el desplegador.
- No se han publicado benchmarks de calidad ni datos de sesgos en la información disponible.
- El artefacto se distribuye en dos ficheros que deben mantenerse en el mismo directorio; el loader resuelve el `.part-0001` automáticamente.

## Enlaces

- Hugging Face: https://huggingface.co/indrazor/Qwen4-35B-A3B-abliterated-NInfer
- Modelo base abliterado: https://huggingface.co/orcarouter/Qwen4-35B-A3B-abliterated
- Modelo original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio NInfer-volta: https://github.com/drcain1/ninfer-volta
- Instrucciones de compilación: https://github.com/drcain1/ninfer-volta#build
