# Chungulus/Qwen4-35B-A3B-MLX-5bit-Group32

## Resumen

Qwen4-35B-A3B-MLX-5bit-Group32 es una conversión cuantizada del modelo multimodal Qwen/Qwen4-35B-A3B, publicada por el usuario Chungulus. Se trata de una versión en formato MLX (el framework de Apple para ejecución en silicio unificado) con cuantización de 5 bits y agrupación de 32, pensada para ejecutarse en equipos Mac con chip Apple Silicon. El paquete conserva el codificador visual del modelo original y el borrador MTP nativo (multi-token prediction) incluido en el directorio `mtp-drafter/`.

El modelo base es un MoE (mixture of experts) de la familia Qwen4, con pipeline image-text-to-text, lo que indica capacidades multimodales de entrada (imagen y texto) y salida de texto. El nombre "35B-A3B" sugiere aproximadamente 35 mil millones de parámetros totales con unos 3 mil millones activos por token, aunque el recuento real de safetensors asciende a 55.964.637.075 parámetros, cifra que debe interpretarse con cautela al incluir posiblemente el codificador visual y el borrador MTP.

La relevancia de esta ficha es doble: por un lado, documenta una conversión MLX de un modelo multimodal MoE de gran tamaño, lo que permite inferencia local en hardware Apple; por otro, advierte de que se trata de un artefacto con cero descargas y cero likes, publicado en diciembre de 2026, sin benchmarks ni documentación adicional más allá de la model card mínima. La información disponible es escasa y muchos datos técnicos deben marcarse como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer multimodal (qwen4_moe) con codificador visual y borrador MTP |
| Parametros totales | 55.964.637.075 (segun safetensors; el nombre indica 35B-A3B) |
| Parametros activos | aproximadamente 3B (segun nomenclatura A3B; no confirmado en la model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 5 bits, group size 32 (MLX) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), con config.json de cuantizacion |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo base. Por la nomenclatura y los tags se deduce una arquitectura MoE con atención transformer estándar, un codificador visual para entrada de imágenes y un módulo MTP (multi-token prediction) que actúa como drafter para decodificación especulativa. El paquete cuantizado conserva el codificador visual y el borrador MTP en `mtp-drafter/`, y los parámetros de cuantización quedan registrados en `config.json`.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si hubo RLHF, DPO u otras etapas de alineamiento. Tampoco se documentan innovaciones técnicas del modelo base más allá de la mencionada decodificación especulativa vía MTP. La conversión a MLX 5-bit grupo 32 es una optimización de despliegue, no un reentrenamiento: los pesos son una cuantización del checkpoint original Qwen/Qwen4-35B-A3B.

## Capacidades

- Generación de texto conversacional y respuesta a instrucciones, según el pipeline image-text-to-text y los tags conversational.
- Entrada multimodal de imágenes y texto (image-text-to-text), con codificador visual conservado en el paquete.
- Decodificación especulativa mediante el borrador MTP incluido en `mtp-drafter/`.
- Ejecución en Apple Silicon mediante MLX y la librería mlx-vlm con soporte Qwen4.
- Capacidades de tool calling, agentes, matemáticas o código: no documentadas en la información disponible.
- Capacidades multilingües: no disponibles; la model card no lista idiomas.
- Modo thinking, audio u otras capacidades especiales: no disponibles.

## Casos de uso

- Inferencia local multimodal en Mac: el paquete MLX 5-bit permite ejecutar un modelo MoE de gran tamaño en equipos Apple Silicon con memoria unificada, útil para prototipado sin GPU dedicada.
- Análisis de imágenes en local: al conservar el codificador visual, puede emplearse para describir imágenes, extraer texto de capturas o responder preguntas sobre diagramas en entornos sin conexión.
- Asistentes conversacionales de escritorio: el tag conversational y el pipeline image-text-to-text lo hacen adecuado para integrarse en aplicaciones de chat nativas de macOS.
- Experimentación con decodificación especulativa: el borrador MTP incluido permite estudiar y medir aceleraciones de decodificación en MLX.
- Evaluación de cuantización: sirve como referencia para comparar calidad de 5 bits grupo 32 frente al checkpoint original en tareas multimodales.
- Docencia e investigación: al ser Apache 2.0 y ejecutable en hardware de consumo Apple, es útil para prácticas de despliegue de modelos MoE multimodales.
- Pipelines de visión por computador con privacidad: procesamiento de imágenes sensible en local sin enviar datos a la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el repo ocupa 44,3 GB, por lo que se requiere al menos esa cantidad de memoria unificada disponible; en la práctica, un Mac con 64 GB o más es el mínimo razonable para cargar el modelo con margen para el contexto y el codificador visual.
- GPU recomendadas: Apple Silicon con memoria unificada amplia (M2 Ultra, M3 Ultra, M4 Max con 64 GB o más). No está pensado para GPUs NVIDIA/AMD, ya que el formato es MLX.
- ¿Cabe en GPU de consumo? Solo en equipos Apple Silicon de gama alta con memoria unificada suficiente; no en GPUs discretas convencionales de 24 GB.
- Opciones de despliegue: MLX y mlx-vlm (rama con soporte Qwen4, commit bb224121e7f5a88ba727635a2f1ae7a4a9b0ccb1); comando de ejemplo `python -m mlx_vlm.generate --model Chungulus/Qwen4-35B-A3B-MLX-5bit-Group32 --trust-remote-code`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Chungulus/Qwen4-35B-A3B-MLX-5bit-Group32 | 55,96B (safetensors) / ~3B activos | no disponible | Apache 2.0 | MLX safetensors 5-bit | Hugging Face, 0 descargas |
| Qwen/Qwen4-35B-A3B (base) | ~35B / ~3B activos | no disponible | Apache 2.0 | safetensors | Hugging Face (modelo original) |
| Alternativas MLX de la familia Qwen | no disponible | no disponible | no disponible | MLX | no disponible |

No se dispone de información suficiente para comparar rendimiento con alternativas de la misma categoría. La comparación se limita al modelo base y a la ausencia de datos de benchmarks.

## Limitaciones y advertencias

- Artefacto con cero descargas y cero likes: no hay evidencia de validación por la comunidad ni de que la conversión MLX sea correcta más allá de la verificación de checksums declarada por el autor.
- Sin benchmarks publicados: no se puede afirmar la calidad de la cuantización 5-bit grupo 32 frente al original.
- Idiomas no especificados: riesgo de comportamiento degradado en castellano u otros idiomas no documentados.
- Longitud de contexto desconocida: no apto para planificación de producción sin medir previamente el contexto efectivo.
- Riesgo de alucinación inherente a modelos generativos; no hay evaluaciones de seguridad ni de sesgos.
- Requiere `--trust-remote-code`: implica ejecutar código del repositorio, con el riesgo de seguridad asociado.
- Dependencia de una rama concreta de mlx-vlm (commit bb224121e7f5a88ba727635a2f1ae7a4a9b0ccb1): posibles incompatibilidades con versiones futuras.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base debe cumplir sus propios términos; verificar la licencia del checkpoint original.
- El recuento de parámetros de safetensors (55,96B) no coincide con la nomenclatura 35B-A3B, lo que sugiere que incluye componentes adicionales (codificador visual, MTP) o que el nombre comercial no refleja el total real.

## Enlaces

- Hugging Face: https://huggingface.co/Chungulus/Qwen4-35B-A3B-MLX-5bit-Group32
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B/tree/849378c8db0d4537b7c6731738147378729d8920
- mlx-vlm (rama con soporte Qwen4): https://github.com/Blaizzy/mlx-vlm/tree/bb224121e7f5a88ba727635a2f1ae7a4a9b0ccb1
- Licencia Apache 2.0: incluida en el repositorio como `LICENSE`
