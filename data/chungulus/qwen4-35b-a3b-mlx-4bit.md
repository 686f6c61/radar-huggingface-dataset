# Chungulus/Qwen4-35B-A3B-MLX-4bit

## Resumen

Qwen4-35B-A3B-MLX-4bit es una conversión cuantizada a 4 bits en formato MLX del modelo multimodal Qwen/Qwen4-35B-A3B, desarrollada por el usuario Chungulus. Se trata de un empaquetado orientado a la inferencia en hardware Apple Silicon mediante la librería MLX y la herramienta MLX-VLM, que permite ejecutar un modelo de mezcla de expertos (MoE) con capacidades de visión y lenguaje directamente en equipos con memoria unificada. El paquete conserva el codificador visual del modelo original e incluye el drafter MTP (multi-token prediction) nativo en el directorio `mtp-drafter/`, lo que habilita decodificación especulativa.

El modelo base Qwen4-35B-A3B pertenece a la familia Qwen4 y emplea una arquitectura MoE con activación dispersa (la nomenclatura A3B sugiere aproximadamente 3 mil millones de parámetros activos por token). El checkpoint cuantizado declara 55.964.637.075 parámetros totales según los safetensors, un dato que no coincide con la etiqueta comercial de 35B del nombre, por lo que conviene tratarlo con cautela. El repositorio ocupa 33,9 GB y se distribuye bajo licencia Apache 2.0.

La relevancia de esta ficha radica en que ejemplifica el patrón de publicación de conversiones comunitarias de modelos grandes a formatos locales eficientes. El pipeline declarado es image-text-to-text, de modo que cubre tanto generación de texto como comprensión de imágenes. No obstante, la información publicada por el autor es mínima: no hay detalles sobre el dataset de cuantización, ni benchmarks, ni idiomas soportados más allá de los del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) transformer, con codificador visual; modelo base Qwen4-35B-A3B |
| Parametros totales | 55.964.637.075 (segun safetensors); el nombre comercial indica 35B |
| Parametros activos | no disponible (la nomenclatura A3B sugiere ~3B activos, sin confirmacion oficial) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits en formato MLX; ajustes de cuantizacion registrados en `config.json` |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), con drafter MTP incluido en `mtp-drafter/` |
| Libreria de inferencia | mlx, MLX-VLM |
| Tamano del repositorio | 33,9 GB |
| Pipeline | image-text-to-text |
| Fecha de publicacion | 2026-12-04 |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con capacidades multimodales, ya que el pipeline image-text-to-text implica un codificador visual acoplado al decodificador de lenguaje. La conversión MLX-4bit mantiene ese codificador visual y añade un drafter MTP nativo, un componente de predicción multi-token que actúa como modelo auxiliar para decodificación especulativa y puede acelerar la generación al proponer varios tokens por paso.

No se dispone de información sobre el proceso de entrenamiento del modelo base en la documentación proporcionada: se desconoce el número de tokens, la composición del dataset, si hubo fases de RLHF o DPO, y las innovaciones de atención o decodificación más allá del MTP. Tampoco se documenta el procedimiento de cuantización aplicado por Chungulus (calibración, granularidad de grupos, tratamiento de capas sensibles), más allá de que los parámetros quedan registrados en `config.json`. Cualquier afirmación sobre estos extremos sería especulativa.

## Capacidades

- Generación de texto conversacional multi-turno, según el tag `conversational` y el pipeline declarado.
- Comprensión de imágenes y texto combinados (image-text-to-text): el codificador visual se conserva en el paquete cuantizado.
- Decodificación especulativa mediante el drafter MTP incluido en `mtp-drafter/`, orientada a reducir latencia en Apple Silicon.
- Ejecución local en hardware Apple mediante MLX y MLX-VLM.
- Capacidades de razonamiento, código y matemáticas: no documentadas explícitamente en la información disponible, aunque plausibles por herencia del modelo base.
- Soporte de tool calling y function calling: no disponible en la documentación del repositorio.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles (el campo de idiomas no está relleno).

## Casos de uso

- Asistente conversacional local en Mac: el paquete MLX-4bit permite ejecutar un modelo multimodal de gran tamaño en memoria unificada de Apple Silicon, útil para prototipos de chat privado sin conexión a servicios en la nube.
- Análisis de documentos con imágenes: al conservar el codificador visual, puede procesar capturas, diagramas o páginas escaneadas junto a preguntas en texto, adecuado para herramientas internas de extracción de información.
- Generación asistida de código en entornos de desarrollo sobre macOS: integrable en editores o scripts mediante MLX-VLM, aprovechando el drafter MTP para reducir la latencia percibida en autocompletado.
- Investigación y evaluación de cuantización: útil como banco de pruebas para medir la degradación de calidad de un MoE multimodal al pasar a 4 bits en MLX frente al checkpoint original.
- Despliegue en estaciones de trabajo Apple para tareas de visión por computador asistida por lenguaje, como descripción de imágenes o respuesta a preguntas visuales (VQA) en pipelines internos.
- Experimentación con decodificación especulativa: el drafter MTP incluido permite estudiar el impacto del speculative decoding en throughput y calidad sobre hardware Apple.
- Educación y demos offline: escenarios donde la privacidad impide enviar imágenes o texto a APIs externas y se requiere un modelo multimodal ejecutándose íntegramente en local.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El repositorio no incluye métricas de MMLU, HumanEval, GSM8K ni evaluaciones multimodales, ni comparaciones con el checkpoint original en precisión completa.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el repositorio pesa 33,9 GB, por lo que se requiere al menos esa cantidad de memoria unificada más overhead de ejecución; en la práctica, un Mac con 48 GB o 64 GB de memoria unificada es el mínimo razonable.
- GPU recomendadas: chips Apple Silicon de gama alta (M2 Max, M2 Ultra, M3 Max, M3 Ultra, M4 Max) por su memoria unificada y soporte MLX. No es compatible de forma nativa con CUDA; para GPU NVIDIA habría que recurrir a otras conversiones del modelo base.
- Cabe en GPU de consumo: no en el sentido tradicional (RTX 4090 con 24 GB no es suficiente para 33,9 GB de pesos); sí en equipos Apple con memoria unificada amplia.
- Opciones de despliegue: MLX y MLX-VLM (comando `python -m mlx_vlm.generate` documentado por el autor). No se documentan opciones para vLLM, llama.cpp, Ollama ni TGI con este formato.
- Latencia y throughput: no disponibles. El drafter MTP está pensado para mejorar la velocidad mediante decodificación especulativa, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-MLX-4bit (este) | 55,96B segun safetensors | no disponible | MLX safetensors 4-bit | Apache 2.0 | Hugging Face, 0 descargas |
| Qwen/Qwen4-35B-A3B (base) | no disponible con precision | no disponible | safetensors originales | Apache 2.0 (segun este repo) | Hugging Face |
| Otras conversiones comunitarias de Qwen4-35B-A3B (GGUF, etc.) | no disponible | no disponible | GGUF / otros | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo entre esta conversión y el checkpoint original ni con alternativas de la misma categoría. La comparación se limita a parámetros, formato y licencia.

## Limitaciones y advertencias

- La cuantización a 4 bits puede degradar la calidad respecto al modelo base, especialmente en tareas de razonamiento numérico, código y percepción visual fina; no se publican evaluaciones que cuantifiquen esa pérdida.
- El número de parámetros declarado en los safetensors (55,96B) no coincide con la etiqueta 35B del nombre; conviene verificar el inventario antes de dimensionar hardware.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado y actualizado con minutos de diferencia: no hay evidencia de validación por la comunidad.
- Solo es ejecutable en el ecosistema MLX (Apple Silicon); no hay pesos GGUF ni compatibilidad con CUDA documentada.
- El autor indica que el tokenizador original requiere Python desde el checkpoint fuente fijado, lo que añade una dependencia externa y posibles problemas de reproducibilidad.
- Se requiere `--trust-remote-code` en el comando de ejemplo, lo que implica ejecutar código del repositorio: riesgo de seguridad a evaluar en producción.
- No se documentan sesgos, idiomas soportados ni comportamiento en contextos largos; el riesgo de alucinación es el habitual en modelos generativos y no está caracterizado para esta conversión.
- Licencia Apache 2.0 permite uso comercial, pero la redistribución debe respetar los términos del modelo base y del código MLX-VLM utilizado.
- La fecha de creación (2026-12-04) y la ausencia de benchmarks hacen recomendable tratar esta conversión como experimental.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Chungulus/Qwen4-35B-A3B-MLX-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B/tree/849378c8db0d4537b7c6731738147378729d8920
- MLX-VLM con soporte Qwen4: https://github.com/Blaizzy/mlx-vlm/tree/bb224121e7f5a88ba727635a2f1ae7a4a9b0ccb1
- Licencia Apache 2.0 (referencia): https://www.apache.org/licenses/LICENSE-2.0
