# ayaankranthi/Gemma-telugu-GGUF

## Resumen

Gemma-telugu-GGUF es una conversión al formato GGUF de un modelo de la familia Gemma, publicada por el usuario ayaankranthi en Hugging Face. Según los nombres de fichero de la model card, el modelo base sería una variante "gemma-4-E4B-it", presumiblemente un ajuste fino orientado al telugu (idioma dravídico hablado en India) a partir de un checkpoint instruct de Gemma. La conversión se ha realizado con Unsloth, herramienta habitual para generar cuantizaciones GGUF compatibles con llama.cpp.

El repositorio contiene únicamente dos ficheros: una cuantización Q8_0 y un proyector multimodal (mmproj) en BF16, lo que apunta a un modelo vision-language. El recuento de parámetros en safetensors es de 7.463.013.674 (aproximadamente 7,46 mil millones), dato que no encaja con la nomenclatura "E4B" (que en Gemma 3n designa modelos con 4 000 millones de parámetros efectivos); conviene tratar esa discrepancia con cautela.

La relevancia de esta ficha es limitada: se trata de una publicación de un usuario individual, sin descargas, sin licencia declarada, sin idiomas declarados y sin documentación técnica sobre el ajuste fino al telugu. No hay información sobre datos de entrenamiento, benchmarks ni evaluación de calidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (presumiblemente transformer de la familia Gemma; los tags indican vision-language-model) |
| Parametros totales | 7.463.013.674 (según safetensors del repo) |
| Parametros activos | no disponible (no se confirma que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 y proyector multimodal BF16 (mmproj) |
| Idiomas soportados | no disponible (el nombre sugiere telugu, sin confirmación documental) |
| Licencia | no disponible |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura interna más allá de los tags del repositorio, que etiquetan el modelo como vision-language-model y conversacional. Los nombres de fichero (`gemma-4-E4B-it.BF16-mmproj.gguf` y `gemma-4-E4B-it.Q8_0.gguf`) sugieren un checkpoint instruct de la familia Gemma con capacidad multimodal, pero no se documenta la arquitectura exacta, el número de capas, la dimensión de atención ni el mecanismo de atención utilizado.

Tampoco hay datos sobre el proceso de entrenamiento: no se indica el volumen de tokens, la composición del dataset, si hubo ajuste supervisado, RLHF o DPO, ni qué metodología se empleó para el ajuste al telugu. La única información técnica es que la conversión a GGUF se realizó con Unsloth. No se puede verificar la calidad ni la fidelidad del ajuste lingüístico.

## Capacidades

- Generación de texto conversacional, según el tag "conversational" del repositorio.
- Procesamiento de imágenes: la presencia del fichero `mmproj` y el tag "vision-language-model" indican soporte multimodal, ejecutable con `llama-mtmd-cli`.
- Ejecución local mediante llama.cpp, con soporte del flag `--jinja` para plantillas de chat.
- Compatibilidad con endpoints (tag "endpoints_compatible").
- Capacidad multilingüe orientada al telugu: no verificada documentalmente.
- Tool calling / function calling: no disponible.
- Modo de razonamiento explícito (thinking): no disponible.
- Soporte de audio: no disponible.

## Casos de uso

- Inferencia local de un asistente conversacional en telugu: el modelo puede desplegarse en estaciones de trabajo con llama.cpp y responder en dicho idioma, aunque no hay evaluación pública de la calidad del ajuste.
- Procesamiento de documentos con imágenes en telugu: gracias al proyector multimodal, podría emplearse para extraer o describir contenido de capturas y formularios, siempre con validación humana.
- Prototipado rápido de aplicaciones de visión-lenguaje: el fichero mmproj permite probar pipelines multimodales sin infraestructura de servidor.
- Investigación sobre ajuste fino de modelos Gemma a idiomas de bajos recursos: sirve como punto de partida reproducible en formato GGUF.
- Despliegue en entornos sin GPU de datacenter: la cuantización Q8_0 permite ejecución en hardware de consumo con suficiente memoria.
- Evaluación comparativa de cuantizaciones: útil para medir la degradación de calidad entre BF16 (proyector) y Q8_0 en tareas multimodales.
- Integración en asistentes de escritorio offline: al ser GGUF, puede embeberse en aplicaciones locales sin conexión.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para Q8_0: en torno a 8-9 GB solo para los pesos del modelo (7,46 mil millones de parámetros a ~8,5 bits efectivos), más el proyector multimodal y el contexto.
- VRAM estimada para el proyector mmproj en BF16: varios cientos de MB adicionales, según el tamaño del encoder visual (no documentado).
- GPU recomendadas: RTX 3090, RTX 4090, RTX 4080 (16 GB o más) para Q8_0 con contexto moderado; A100 o H100 para despliegues con contexto largo o batched.
- GPU de consumo: cabe en tarjetas con 12-16 GB si se limita el contexto; en 8 GB no es viable con Q8_0 (haría falta una cuantización menor, no publicada en este repo).
- Opciones de despliegue: llama.cpp (`llama-cli` para texto, `llama-mtmd-cli` para multimodal), y servidores compatibles con GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma-telugu-GGUF (este) | ~7,46 B (según safetensors) | no disponible | Sí (mmproj) | no disponible | Hugging Face, 0 descargas |
| Gemma 3 4B IT (Google) | ~4 B | 128 K (según documentación oficial de Gemma 3) | Sí | Gemma Terms of Use | Amplia |
| Qwen2.5-VL 7B (Alibaba) | ~7 B | 128 K (según documentación oficial) | Sí | Apache 2.0 (según modelo base) | Amplia |
| Llama 3.1 8B Instruct (Meta) | ~8 B | 128 K | No | Llama 3.1 Community License | Amplia |

Nota: los datos de los modelos comparativos provienen de su documentación pública habitual; no se han verificado contra fuentes en esta ficha y pueden variar según la versión. La comparación de rendimiento con este modelo no es posible por ausencia de benchmarks.

## Limitaciones y advertencias

- Licencia no declarada: no se puede confirmar el uso comercial; hay que contactar con el autor o asumir la licencia del modelo Gemma subyacente, que impone restricciones de uso.
- Sin idiomas declarados oficialmente: el soporte de telugu es una inferencia del nombre, no una garantía documentada.
- Discrepancia entre el nombre "E4B" y los 7,46 mil millones de parámetros del safetensors: puede tratarse de un checkpoint distinto al que sugiere la nomenclatura, o de un error de etiquetado.
- Cero descargas y un solo "like": no hay evidencia de uso ni validación por la comunidad.
- Riesgo de alucinación inherente a los modelos generativos, agravado por la ausencia de evaluación publicada.
- Calidad del ajuste al telugu no verificada: posible mezcla de idiomas, errores gramaticales o respuestas en inglés.
- Solo se publica Q8_0: no hay cuantizaciones menores (Q4, Q5) para hardware limitado.
- Repositorio creado y actualizado el mismo día (13 de diciembre de 2026), sin historial de mantenimiento.
- El proyector multimodal en BF16 puede no ser compatible con todas las versiones de llama.cpp; conviene fijar la versión.
- No se documenta la longitud de contexto efectiva tras el ajuste fino.

## Enlaces

- Hugging Face: https://huggingface.co/ayaankranthi/Gemma-telugu-GGUF
- Unsloth (herramienta de conversión): https://github.com/unslothai/unsloth
- llama.cpp (runtime recomendado): https://github.com/ggml-org/llama.cpp
