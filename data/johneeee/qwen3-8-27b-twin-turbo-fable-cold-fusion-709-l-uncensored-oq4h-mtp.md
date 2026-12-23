# Johneeee/Qwen3.8-27B-TWIN-TURBO-Fable-Cold-Fusion-709-L-Uncensored-oQ4h-mtp

## Resumen

Qwen3.8-27B-TWIN-TURBO-Fable-Cold-Fusion-709-L-Uncensored-oQ4h-mtp es un checkpoint cuantizado de un modelo de lenguaje multimodal de aproximadamente 27,8 mil millones de parametros logicos, publicado por el usuario Johneeee en Hugging Face. El modelo procede de la familia Qwen3.5 (etiqueta `qwen3_5`) y ha sido sometido a una cuantizacion mixta de precision mediante la herramienta oQ (oMLX v0.8.8), con un promedio efectivo de 5,045 bits por peso.

La ficha destaca por su enfoque en el despliegue eficiente en Apple Silicon: los pesos estan en formato MLX con cuantizacion trellis y affine en 4, 5 y 6 bits, y el repositorio ocupa 17,5 GB en disco. Incluye componentes de vision (0,461B de parametros) y una cabeza MTP (multi-token prediction, 0,425B) que habilita decodificacion especulativa. El sufijo "Uncensored" indica que el autor ha aplicado algun tipo de ajuste para reducir los rechazos del modelo base, aunque no se documenta el procedimiento.

Es relevante ahora porque combina un modelo de ~27B con cuantizacion agresiva (media de 5 bits) y soporte de decodificacion especulativa nativa, lo que reduce los requisitos de memoria frente a un checkpoint BF16 (que ocuparia unos 55 GB) sin renunciar a la ventana de contexto ni a las capacidades multimodales del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal con cabeza MTP (multi-token prediction); familia Qwen3.5 (`qwen3_5`) |
| Parametros totales | 27,781B logicos (26,896B lenguaje + 0,461B vision + 0,425B MTP) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Mixta: affine 4/5/6-bit (grupo 64) y trellis 4/5/6-bit (row scale), mas capas en BF16; media efectiva 5,045 bits/peso |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | MLX safetensors (libreria `mlx`), 17,5 GB en repositorio (16,316 GiB de tensores) |

## Arquitectura y entrenamiento

El checkpoint es una cuantizacion del modelo base Qwen3.5 de ~27B, no un entrenamiento nuevo. La arquitectura es un transformer multimodal con tres componentes diferenciados: el modelo de lenguaje (26,896B de parametros logicos, 15,150 GiB en almacenamiento), un codificador de vision (0,461B, 0,858 GiB) y una cabeza MTP (0,425B, 0,307 GiB) que permite predecir varios tokens por paso y acelerar la generacion mediante decodificacion especulativa.

La cuantizacion, realizada con oQ (oMLX v0.8.8), distribuye los pesos de forma no uniforme: el 60,3% de los pesos logicos (16,756B) usa trellis 5-bit con escala por fila, el 26,3% (7,309B) trellis 4-bit, y solo el 1,857% (0,516B) permanece en BF16. Las capas mas sensibles se mantienen en mayor precision (affine 5 y 6 bits) mientras que el grueso se comprime a 4-5 bits trellis, lo que explica la media de 5,045 bits/peso. No se documentan datos de entrenamiento, numero de tokens, composicion del dataset ni si hubo RLHF o DPO; tampoco se detalla el procedimiento de "uncensoring" aplicado.

## Capacidades

- Generacion de texto y razonamiento en el modelo base Qwen3.5 (capacidades heredadas, no verificadas en esta ficha).
- Procesamiento de imagen mediante el codificador de vision incluido (0,461B de parametros).
- Decodificacion especulativa mediante la cabeza MTP, que acelera la inferencia autoregresiva.
- Generacion de codigo y matematicas: capacidades esperables del modelo base, no documentadas en la model card.
- Soporte de tool calling y function calling: no documentado en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingues: no documentadas (idiomas no disponibles).
- Modo "uncensored": el autor indica que el modelo ha sido modificado para reducir rechazos, sin especificar metodo ni alcance.

## Casos de uso

- Inferencia local en Apple Silicon: el formato MLX y la cuantizacion mixta de ~5 bits permiten ejecutar un modelo de ~27B en Macs con memoria unificada de 32 GB o superior, algo inviable con el checkpoint BF16 original (~55 GB).
- Asistentes multimodales de escritorio: el codificador de vision integrado permite tareas de descripcion de imagenes, extraccion de texto (OCR) y preguntas sobre capturas o documentos escaneados en local.
- Generacion de codigo asistida en IDE: un modelo de ~27B con contexto presumiblemente amplio puede integrarse en extensiones de editor para autocompletado y refactorizacion, aprovechando la decodificacion especulativa MTP para reducir latencia.
- Prototipado de agentes conversacionales: la ventana de contexto del modelo base Qwen3.5 permite mantener conversaciones multi-turno largas; el checkpoint sirve para pruebas de concepto en local sin coste de API.
- Investigacion sobre cuantizacion: el repositorio documenta de forma exhaustiva la distribucion de bits por componente (tablas de bit distribution), lo que lo convierte en un caso de estudio reproducible para evaluar el impacto de trellis vs. affine en calidad y memoria.
- Despliegue en entornos con restricciones de privacidad: al ejecutarse en local con MLX, los datos no salen del dispositivo, adecuado para analisis de documentos confidenciales o datos personales.
- Evaluacion de modelos "uncensored": util para investigadores que estudian el efecto de ajustes de seguridad sobre la tasa de rechazo y la calidad en tareas sensibles, siempre con las advertencias de la seccion de limitaciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada para inferencia: el checkpoint ocupa 16,316 GiB de tensores (17,5 GB en repositorio). Con overhead de runtime MLX (KV cache, buffers), se estima un minimo practico de 20-24 GB de memoria unificada o VRAM, dependiendo de la longitud de contexto.
- GPU recomendadas: Apple Silicon con memoria unificada (M2/M3/M4 Pro, Max y Ultra de 32 GB o mas); en el ecosistema MLX el backend es Metal, no CUDA.
- Cabe en GPU consumer: si, en Macs con 32 GB o mas de memoria unificada. En GPUs NVIDIA consumer (RTX 4090 de 24 GB) requeriria conversion a otro formato (GGUF o safetensors estandar) y no es el formato publicado.
- Opciones de despliegue: MLX (libreria nativa del checkpoint), mlx-lm y oMLX. Para otros entornos seria necesaria conversion a GGUF (llama.cpp, Ollama) o a safetensors para vLLM/TGI, no documentada por el autor.
- Latencia y throughput estimados: no disponibles. La cabeza MTP sugiere aceleracion por decodificacion especulativa, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-27B-TWIN-TURBO-...-oQ4h-mtp (este) | 27,781B logicos | no disponible | MLX safetensors, cuantizacion mixta ~5,045 bits | no disponible | Hugging Face, 0 descargas |
| Qwen3.5-27B (base, referencia) | ~27B | no disponible | safetensors BF16 | no disponible | no verificado en esta busqueda |
| Checkpoints GGUF Q4_K_M de modelos ~27B | ~27B | variable | GGUF | segun modelo base | amplia en Hugging Face |

No se dispone de datos de rendimiento comparado (benchmarks) para establecer diferencias de calidad frente al modelo base ni frente a otras cuantizaciones. La ventaja diferencial de este checkpoint es el formato MLX con trellis y la cabeza MTP; su desventaja es la ausencia de licencia e idiomas declarados y el escaso respaldo comunitario (0 descargas, 0 likes).

## Limitaciones y advertencias

- Licencia no disponible: sin licencia explicita no se puede asumir permiso de uso comercial; hay que consultar la licencia del modelo base Qwen3.5 antes de cualquier despliegue en produccion.
- Idiomas no declarados: no se especifica que idiomas soporta; el comportamiento en castellano no esta verificado.
- Contexto desconocido: no se publica la longitud de contexto, dato critico para planificar aplicaciones multi-turno o de documentos largos.
- Riesgo de alucinacion: inherente a los modelos de lenguaje de este tamano; no hay evaluaciones publicadas que lo cuantifiquen.
- Cuantizacion agresiva: una media de 5,045 bits/peso, con un 26,3% de los pesos en trellis 4-bit, puede degradar tareas sensibles a precision (matematicas, codigo, razonamiento largo) respecto al BF16 original; no se aportan mediciones de la perdida.
- Modelo "uncensored": la reduccion de rechazos aumenta el riesgo de generar contenido danino o inapropiado; requiere filtros adicionales en produccion y revision de politicas de uso.
- Repositorio sin traccion: 0 descargas y 0 likes, creado y actualizado el mismo dia (23 de diciembre de 2026); no hay validacion comunitaria ni issues que confirmen que el checkpoint carga y funciona correctamente.
- Compatibilidad limitada: el formato MLX restringe el despliegue a Apple Silicon; usarlo en Linux/CUDA exige conversion no documentada.
- Parametros sin verificar: el propio autor advierte que el recuento de parametros no esta verificado, por lo que las cifras de tamano deben tomarse como orientativas.

## Enlaces

- Hugging Face: https://huggingface.co/Johneeee/Qwen3.8-27B-TWIN-TURBO-Fable-Cold-Fusion-709-L-Uncensored-oQ4h-mtp
- Repositorio de oQ / oMLX: https://github.com/jundot/omlx
