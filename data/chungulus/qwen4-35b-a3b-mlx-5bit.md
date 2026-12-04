# Chungulus/Qwen4-35B-A3B-MLX-5bit

## Resumen

Qwen4-35B-A3B-MLX-5bit es una conversión cuantizada a 5 bits del modelo multimodal Qwen4-35B-A3B, publicada por el usuario Chungulus para su uso con la librería MLX de Apple. El modelo original, desarrollado por el equipo Qwen de Alibaba, es un transformer de tipo mezcla de expertos (MoE) con capacidades de visión y lenguaje (image-text-to-text), diseñado para tareas conversacionales y de razonamiento multimodal. Esta versión concreta no es un modelo nuevo, sino un empaquetado de pesos en formato MLX safetensors que conserva el codificador visual y el drafter MTP nativo para decodificación especulativa.

La relevancia de esta ficha radica en que permite ejecutar un modelo de gran tamaño (55.964.637.075 parámetros totales según los safetensors, pese a la denominación "35B-A3B" del nombre, que sugiere 35 mil millones totales y 3 mil millones activos) en hardware Apple Silicon mediante cuantización de 5 bits. El repositorio ocupa 40,8 GB, lo que lo sitúa en el rango de equipos con memoria unificada de 64 GB o superior.

La licencia es Apache 2.0, lo que facilita su uso comercial y su redistribución. No obstante, la información pública disponible sobre el modelo base es muy limitada: no se detallan idiomas soportados, composición del dataset de entrenamiento ni resultados de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (image-text-to-text), con codificador visual y drafter MTP |
| Parametros totales | 55.964.637.075 (según safetensors) |
| Parametros activos | no disponible (el nombre sugiere ~3B activos, sin confirmar) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 5 bits (MLX), según tags y nombre del repo |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), con drafter MTP en `mtp-drafter/` |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos (MoE) con capacidad multimodal de entrada imagen-texto. Esta conversión MLX-5bit conserva el codificador visual y el drafter MTP (multi-token prediction) nativo, ubicado en el subdirectorio `mtp-drafter/`, lo que permite decodificación especulativa para acelerar la generación. Los ajustes de cuantización de tensores quedan registrados en `config.json`.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO en el modelo original. Tampoco se documentan innovaciones de atención más allá de lo que implica la arquitectura MoE y el uso del drafter MTP para decodificación especulativa. El tokenizador original requiere Python desde el checkpoint fuente fijado, según indica la model card.

## Capacidades

- Generación de texto y conversación multi-turno.
- Procesamiento de imagen y texto combinados (pipeline image-text-to-text), gracias al codificador visual conservado.
- Razonamiento multimodal a partir de entradas visuales y textuales.
- Decodificación especulativa mediante el drafter MTP incluido, orientada a reducir latencia.
- Ejecución en Apple Silicon a través de MLX y MLX-VLM.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Modo thinking, audio u otras capacidades especiales: no disponible en la información proporcionada.

## Casos de uso

- Asistente multimodal local en macOS: el modelo puede gestionar conversaciones que combinan imágenes y texto directamente en un Mac con memoria unificada suficiente (64 GB o más), sin depender de servicios en la nube, gracias a su empaquetado MLX y al codificador visual incluido.
- Análisis de documentos escaneados: al aceptar entradas image-text-to-text, puede extraer y resumir información de capturas, facturas o formularios, integrándose en flujos de trabajo de escritorio.
- Prototipado de aplicaciones de visión-lenguaje: desarrolladores que quieran validar pipelines multimodales en Apple Silicon pueden usar esta conversión para iterar rápidamente con MLX-VLM antes de desplegar en infraestructura mayor.
- Generación asistida de descripciones de imágenes: útil para tareas de accesibilidad o catalogación de contenido visual, aprovechando la ventana de contexto del modelo base (no documentada en esta conversión).
- Investigación en cuantización: sirve como referencia para estudiar el impacto de la cuantización a 5 bits en un MoE multimodal de gran tamaño, comparando con el checkpoint original en FP16/BF16.
- Evaluación de decodificación especulativa: el drafter MTP incluido permite medir ganancias de throughput en hardware Apple frente a generación autoregresiva estándar.
- Despliegue de demostraciones offline: al no requerir conexión, encaja en entornos con requisitos de privacidad donde los datos visuales no deben salir del dispositivo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el repo ocupa 40,8 GB en pesos de 5 bits; se recomienda un mínimo de 48-64 GB de memoria unificada para inferencia con margen para KV cache y el codificador visual.
- GPU recomendadas: Apple Silicon con memoria unificada amplia (M2 Ultra, M3 Max/M4 Max con 64 GB o más). No está pensado para GPUs NVIDIA/AMD, ya que el formato es MLX.
- ¿Cabe en GPU de consumo? En el ecosistema Apple, sí en configuraciones de gama alta con 64 GB o más; no aplica a GPUs de consumo NVIDIA por incompatibilidad de formato.
- Opciones de despliegue: MLX y MLX-VLM (con soporte Qwen4, según el enlace de la model card). No se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponible. El drafter MTP está incluido para decodificación especulativa, lo que sugiere mejoras de latencia, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-MLX-5bit (este) | 55.964.637.075 totales | no disponible | Apache 2.0 | MLX safetensors 5-bit | Multimodal, con drafter MTP |
| Qwen/Qwen4-35B-A3B (base) | no disponible | no disponible | Apache 2.0 | safetensors (BF16/FP16 presumiblemente) | Modelo original sin cuantizar |
| Otras conversiones MLX de modelos MoE multimodales | no disponible | no disponible | variable | MLX | No se dispone de datos comparables en la información proporcionada |

No se dispone de información suficiente para comparar rendimiento con alternativas concretas de la misma categoría.

## Limitaciones y advertencias

- La cuantización a 5 bits puede degradar la calidad respecto al modelo base en tareas sensibles, especialmente en razonamiento numérico o detalles visuales finos.
- Riesgo de alucinación inherente a los modelos generativos; no hay evaluación publicada específica para esta conversión.
- No se documentan sesgos conocidos ni evaluación de seguridad del modelo base en la información disponible.
- Idiomas soportados no documentados; no se garantiza un rendimiento óptimo en castellano.
- Restricciones de licencia: Apache 2.0 permite uso comercial y redistribución, pero se debe conservar el aviso de licencia y atribución correspondiente.
- Dependencia de hardware Apple Silicon y de la librería MLX; no es portable a otros backends sin conversión adicional.
- El tokenizador requiere Python desde el checkpoint fuente fijado, lo que añade una dependencia externa para el despliegue.
- El nombre "35B-A3B" no coincide con el recuento de parámetros de los safetensors (55,96B), por lo que conviene verificar la configuración real antes de dimensionar infraestructura.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay validación comunitaria ni reportes de uso en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Chungulus/Qwen4-35B-A3B-MLX-5bit
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B/tree/849378c8db0d4537b7c6731738147378729d8920
- MLX-VLM con soporte Qwen4: https://github.com/Blaizzy/mlx-vlm/tree/bb224121e7f5a88ba727635a2f1ae7a4a9b0ccb1
