# MM908765490/Qwen4-35B-A3B-Uncensored-MLX-5bit

## Resumen

Qwen4-35B-A3B-Uncensored-MLX-5bit es una conversión cuantizada a 5 bits en formato MLX del modelo OpenUncensored/Qwen4-35B-A3B-Uncensored, una variante sin censura de la familia Qwen4 con arquitectura Mixture of Experts (MoE). El modelo lo publica el usuario MM908765490 en Hugging Face y está pensado para ejecutarse sobre Apple Silicon mediante la librería MLX y MLX-VLM, lo que lo convierte en una opción práctica para inferencia local multimodal en equipos Mac con memoria unificada.

El modelo conserva el codificador de visión del checkpoint original y mantiene el pipeline image-text-to-text, por lo que acepta tanto texto como imágenes como entrada. La nomenclatura "35B-A3B" indica aproximadamente 35 mil millones de parámetros activos por token sobre un total que, según los pesos safetensors publicados, asciende a 55.964.637.075 parámetros (unos 56B). El repo ocupa 40,8 GB.

La relevancia de esta ficha radica en que combina tres características poco habituales en un mismo paquete: cuantización de 5 bits para reducir huella de memoria, soporte de visión y un drafter MTP (multi-token prediction) incluido de forma nativa para decodificación especulativa. La licencia es Apache 2.0, lo que facilita su uso comercial, aunque la naturaleza "uncensored" del modelo base implica consideraciones de seguridad importantes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe) con codificador de visión y drafter MTP |
| Parametros totales | 55.964.637.075 (aprox. 56B) |
| Parametros activos | Aproximadamente 35B por token (según nomenclatura A3B, no verificado en la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 5 bits (MLX); el repo solo publica la variante de 5 bits |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), librería mlx |

## Arquitectura y entrenamiento

El modelo es una conversión cuantizada, no un entrenamiento propio. Parte de OpenUncensored/Qwen4-35B-A3B-Uncensored, un checkpoint de la familia Qwen4 con arquitectura MoE identificada en los tags como `qwen4_moe`. La conversión a 5 bits se realizó con MLX, y los parámetros de cuantización de cada tensor quedan registrados en `config.json`. El paquete incluye el codificador de visión del modelo original y un subdirectorio `mtp-drafter/` con el drafter de predicción multi-token nativo, que habilita decodificación especulativa para acelerar la generación.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO en el modelo base. El autor de la conversión indica que el tokenizer original usa Python del checkpoint fuente fijado y que el inventario de parámetros y las sumas de verificación de los ficheros subidos fueron verificados. La etiqueta "Uncensored" sugiere que el modelo base ha sido ajustado para reducir los rechazos de contenido, pero no se documenta la metodología en la información disponible.

## Capacidades

- Generación de texto conversacional multi-turno.
- Procesamiento de imagen y texto combinados (pipeline image-text-to-text), gracias al codificador de visión conservado.
- Decodificación especulativa mediante el drafter MTP incluido en `mtp-drafter/`.
- Razonamiento y generación de código: capacidades esperables de la familia Qwen4, aunque no se detallan en la model card.
- Respuestas con menor tasa de rechazo que un modelo alineado convencional, por su naturaleza "uncensored".
- Ejecución local en Apple Silicon mediante MLX y MLX-VLM.
- Soporte de tool calling y uso como agente: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Inferencia local multimodal en Mac: usar MLX-VLM para cargar el modelo y procesar pares imagen-texto en un equipo con memoria unificada suficiente, aprovechando la cuantización de 5 bits para reducir la huella frente al checkpoint original.
- Asistente de escritorio sin conexión: desplegar el modelo con `mlx_vlm.generate` para tareas de redacción, resumen y respuesta a preguntas sobre documentos e imágenes sin enviar datos a la nube.
- Prototipado de aplicaciones de visión-lenguaje: emplear el codificador de visión para describir imágenes, responder preguntas sobre capturas o extraer información de gráficos en un entorno de desarrollo local.
- Investigación sobre alineación y seguridad: estudiar el comportamiento de una variante sin censura frente a su equivalente alineado, comparando tasas de rechazo y contenido generado en entornos controlados.
- Generación asistida con baja latencia: activar el drafter MTP para decodificación especulativa en tareas de generación larga donde la velocidad por token es crítica.
- Experimentación con cuantización: analizar el impacto de la cuantización a 5 bits en calidad y rendimiento comparándolo con el checkpoint de precisión completa, usando los ajustes registrados en `config.json`.
- Evaluación de pipelines MoE: medir el comportamiento de un MoE de ~56B totales con ~35B activos en hardware de consumo Apple, como referencia para decisiones de despliegue.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el repo pesa 40,8 GB en 5 bits, por lo que se necesita al menos esa cantidad de memoria más margen para el contexto y el codificador de visión; en la práctica, un equipo con 48 GB o más de memoria unificada es el mínimo realista.
- GPU recomendadas: Apple Silicon con memoria unificada amplia (M2 Ultra, M3 Max de gama alta, M4 Max o superiores). No está pensado para GPU NVIDIA por su formato MLX.
- ¿Cabe en GPU de consumo? Sí, en equipos Apple con memoria unificada suficiente; no es compatible directamente con RTX 4090 ni otras GPU CUDA sin reconversión.
- Opciones de despliegue: MLX y MLX-VLM con soporte de Qwen4 (rama indicada en la model card); llama.cpp, vLLM, Ollama y TGI no son compatibles con este paquete MLX sin conversión previa.
- Latencia y throughput: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-MLX-5bit | ~56B totales, ~35B activos | no disponible | MLX safetensors 5 bits | Apache 2.0 | Hugging Face |
| OpenUncensored/Qwen4-35B-A3B-Uncensored | ~56B totales, ~35B activos | no disponible | safetensors (precisión original) | Apache 2.0 (según base) | Hugging Face |
| Modelos Qwen4 estándar (alineados) | ~56B totales, ~35B activos | no disponible | safetensors, GGUF según variante | Apache 2.0 habitualmente | Hugging Face |

La comparación de rendimiento con alternativas no está disponible porque no se publican benchmarks en la información proporcionada.

## Limitaciones y advertencias

- Modelo "uncensored": puede generar contenido sensible, ofensivo o inapropiado; no es adecuado para aplicaciones de cara al público sin capas de moderación adicionales.
- Riesgo de alucinación: inherente a los modelos de lenguaje; no se documenta ninguna mitigación específica.
- Idiomas soportados y longitud de contexto: no disponibles, lo que dificulta planificar despliegues multilingües o de contexto largo.
- Solo formato MLX: no se puede ejecutar directamente en GPU NVIDIA ni en la mayoría de stacks de servidor; requiere Apple Silicon.
- Dependencia de una rama concreta de MLX-VLM con soporte de Qwen4; versiones distintas pueden fallar.
- El tokenizer requiere Python del checkpoint fuente fijado, lo que añade complejidad de reproducción.
- Sin descargas ni likes en el momento de la consulta: no hay evidencia de validación por parte de la comunidad.
- Aunque la licencia es Apache 2.0, conviene revisar las condiciones del modelo base y las implicaciones legales del uso de contenido sin censura en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MM908765490/Qwen4-35B-A3B-Uncensored-MLX-5bit
- Modelo base: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored/tree/5b438b32b6332ddaafd8ce9a61ff52c86c2dfcff
- MLX-VLM con soporte de Qwen4: https://github.com/Blaizzy/mlx-vlm/tree/bb224121e7f5a88ba727635a2f1ae7a4a9b0ccb1
