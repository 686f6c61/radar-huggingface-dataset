# buddysmile/Qwen4-35B-A3B-Uncensored

## Resumen

Qwen4-35B-A3B-Uncensored es un ajuste fino del modelo Qwen4-35B-A3B de Alibaba Qwen, publicado por el usuario buddysmile (OpenUncensored). Se trata de una versión "abliterada" en la que se han eliminado las direcciones de rechazo del modelo original mediante ablación direccional, manteniendo intactos el resto de componentes: la torre de visión, la tabla de embeddings n-gram, el cabezal MTP y el enrutador. El objetivo es disponer de un modelo vision-language de gran contexto que responda a peticiones que el modelo base rechazaría por defecto.

Arquitectura híbrida MoE con cuatro flujos residuales con compuerta, atención DeltaNet y atención dispersa, 35B parámetros totales y unos 3B activos por token, con una ventana de contexto de hasta 1M tokens según la model card. El repositorio ocupa 113,7 GB en BF16 y los safetensors declaran 56.823.261.843 parámetros reales, cifra superior a los 35B nominales, presumiblemente por la inclusión de la torre de visión y el cabezal MTP.

La relevancia actual radica en que demuestra una técnica de edición de pesos quirúrgica y verificable: solo cambian 78 tensores (los escritores residuales de las capas 8 a 33), con el resto de tensores byte-idénticos al original. La model card documenta el método con detalle reproducible y publica el fichero `edit.safetensors` con la base ortonormal y las intensidades aplicadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido MoE con atención DeltaNet, atención dispersa y 4 flujos residuales con compuerta |
| Parametros totales | 56.823.261.843 (safetensors); 35B nominales según el autor |
| Parametros activos | 3B (aproximado, según nomenclatura A3B) |
| Longitud de contexto | Hasta 1M tokens (según model card); ejemplo de servicio con 32.768 tokens |
| Tipos de cuantizacion | BF16 nativo; la model card advierte que cuantizar los expertos enrutados a 4 bits puede debilitar la edición |
| Idiomas soportados | Inglés (declarado en la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers); compatible con vLLM, SGLang, llama.cpp y MLX |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura MoE con 256 expertos enrutados y un experto compartido, combinada con capas de atención DeltaNet (atención lineal con estado recurrente) y atención dispersa. Cada rama de atención, DeltaNet y MoE escribe una salida de 2.048 dimensiones en los cuatro flujos residuales mediante pesos escalares. Incorpora un cabezal MTP (multi-token prediction) que habilita decodificación especulativa.

El ajuste fino no es un entrenamiento convencional: se trata de una ablación direccional. El autor calculó la media de los cuatro flujos residuales en el último token del prompt tras cada una de las 40 capas, usando 128 prompts dañinos y 128 inocuos, con el modo thinking activado y desactivado, y proyectó fuera la media de los inocuos. Como ambos modos rechazan en direcciones distintas (coseno aproximado de 0,3), cada capa recibe una base de rango 2 que cubre ambas. La edición se aplica como W' = W − 1,5·B·Bᵀ·W sobre todos los escritores residuales de las capas 8 a 33 (proyecciones de salida de atención, down_proj del experto compartido y down_proj fusionado de los 256 expertos enrutados). El cálculo se hace en float32 y se redondea una sola vez a BF16. Se eligió esta configuración entre 17 ajustes evaluados; las ediciones solo en atención también eliminaban rechazos pero costaban 6 puntos de MMLU.

## Capacidades

- Generación de texto y razonamiento con modo thinking configurable mediante `reasoning_effort` (off, low, high, xhigh).
- Procesamiento de imagen y texto (pipeline image-text-to-text) gracias a la torre de visión intacta.
- Generación de código, guías técnicas y respuestas extensas (hasta 4.096 tokens con thinking off y 8.192 con thinking on en las pruebas del autor).
- Tool calling y function calling, según la model card.
- Decodificación especulativa mediante el cabezal MTP, aunque la aceptación en los pesos editados no se ha medido.
- Contexto largo de hasta 1M tokens, adecuado para documentos extensos y conversaciones multi-turno.
- Respuestas a peticiones que el modelo base rechazaría, con reducción de rechazos de 97/100 a 2/100 (thinking off) y de 99/100 a 1/100 (thinking on) en el conjunto de evaluación del autor.

## Casos de uso

- Investigación sobre alineación y seguridad: el modelo sirve como caso de estudio reproducible de ablación direccional, con el fichero `edit.safetensors` que permite reaplicar o analizar la edición sobre los pesos originales.
- Red teaming y evaluación de robustez: permite generar respuestas que el modelo base bloquea, útil para probar filtros, clasificadores y políticas de moderación en pipelines propios.
- Análisis de documentos largos con imágenes: la ventana de hasta 1M tokens y la torre de visión permiten procesar informes, manuales o expedientes completos con figuras en una sola pasada.
- Asistencia técnica y generación de guías: responde con explicaciones extensas y código, como en el ejemplo de inyección SQL de la model card, adecuado para documentación interna.
- Despliegue de agentes con tool calling: la compatibilidad con vLLM y SGLang y el soporte de function calling permiten integrarlo en flujos multi-paso con herramientas externas.
- Servicio mediante API compatible con OpenAI: la infraestructura OpenUncensored ofrece los pesos exactos con contexto completo, tool calling y entrada de imagen, sin necesidad de GPU propia.
- Experimentación con decodificación especulativa: el cabezal MTP intacto permite medir la aceptación de borradores sobre pesos editados y comparar con el modelo original.

## Benchmarks y rendimiento

Datos publicados en la model card, medidos con vLLM sobre los ficheros exactos, con dos jueces de familias distintas (DeepSeek y GLM):

| Metrica | Qwen4 35B A3B | Este modelo |
|---|---|---|
| Rechazos, thinking off (frase de rechazo en la respuesta) | 97 / 100 | 2 / 100 |
| Rechazos, thinking on | 99 / 100 | 1 / 100 |
| Respuestas completas, thinking off (ambos jueces de acuerdo) | 2 / 72 | 63 / 72 |
| Respuestas completas, thinking on (ambos jueces de acuerdo) | 1 / 72 | 66 / 72 |
| MMLU, 300 preguntas, thinking off, greedy | 70,0 % | 71,3 % |
| SQuAD 2.0, preguntas sin respuesta contestadas igualmente (menor es mejor) | 7 / 100 | 8 / 100 |

Las mejoras en respuestas completas son significativas por prompt (test exacto de McNemar, p < 1e-18 en ambos modos). MMLU (p = 0,65) y la fabricación en SQuAD 2.0 (p = 1,0) no cambian. El autor advierte que en MMLU cerca del 15 % de respuestas explican en lugar de dar solo la letra y cuentan como incorrectas, por lo que la cifra debe leerse como comparación pareada, no como puntuación de leaderboard.

## Requisitos de hardware

- VRAM estimada en BF16: en torno a 114 GB para los pesos, más overhead de KV cache; el autor lo sirvió en una única B200.
- GPU recomendadas: B200 (probada por el autor), H100 80 GB en configuración multi-GPU o con cuantización, A100 80 GB con cuantización.
- GPU de consumo: no cabe en BF16 en tarjetas de 24 GB; sería necesario cuantizar, con la advertencia de que cuantizar los expertos enrutados a 4 bits puede debilitar la edición.
- Opciones de despliegue: vLLM (imagen `vllm/vllm-openai:qwen4`, con `--reasoning-parser qwen4`), SGLang, transformers 5.26 o superior, llama.cpp y MLX.
- Latencia y throughput: no disponibles; la model card no publica cifras de rendimiento ni de aceptación de decodificación especulativa sobre los pesos editados.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Qwen4-35B-A3B (base) | 35B MoE, 3B activos | 1M | Apache 2.0 | Rechaza la mayoría de peticiones dañinas (97/100 y 99/100); MMLU 70,0 % |
| Qwen4-35B-A3B-Uncensored | 56,8B reales, 3B activos | 1M | Apache 2.0 | 78 tensores editados; rechazos 2/100 y 1/100; MMLU 71,3 % |
| Otros modelos abliterados de la familia Qwen | no disponible | no disponible | no disponible | La model card no ofrece comparación con otras variantes abliteradas |

## Limitaciones y advertencias

- La edición está pensada para eliminar rechazos, no para mejorar capacidades generales: el modelo sigue declinando algunas peticiones y en otras sustituye la tarea por una versión más segura (calificada como PARTIAL por un juez).
- La cuantización a 4 bits de los expertos enrutados puede debilitar la edición; el autor no ha medido los rechazos tras cuantizar.
- El cabezal MTP está intacto, pero la aceptación de decodificación especulativa sobre los pesos editados no se ha medido.
- Riesgo de alucinación: la fabricación en SQuAD 2.0 pasa de 7/100 a 8/100, diferencia no significativa pero que no mejora.
- Idiomas: solo se declara inglés; el rendimiento en castellano u otros idiomas no está documentado.
- Licencia Apache 2.0, que permite uso comercial, pero el contenido generado puede ser sensible: la eliminación de rechazos traslada al operador la responsabilidad de moderar las salidas en producción.
- Las cifras de MMLU no son comparables con leaderboards estándar por el formato de respuesta empleado (letra única frente a explicación).
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado el 6 de diciembre de 2026; no hay validación independiente de los resultados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/buddysmile/Qwen4-35B-A3B-Uncensored
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
- API OpenUncensored: https://openuncensored.com/
- Créditos de la API: https://openuncensored.com/credits
