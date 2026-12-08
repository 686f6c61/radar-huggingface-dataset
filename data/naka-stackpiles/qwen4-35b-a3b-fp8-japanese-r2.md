# naka-stackpiles/Qwen4-35B-A3B-FP8-Japanese-r2

## Resumen

Qwen4-35B-A3B-FP8-Japanese-r2 es una modificación comunitaria del checkpoint FP8 oficial de Qwen, publicada por el usuario naka-stackpiles. El objetivo concreto es reducir la mezcla involuntaria de otros idiomas en la generación de texto en japonés, un fenómeno en el que el modelo base intercala palabras o fragmentos en lenguas extranjeras dentro de frases japonesas. No es un modelo nuevo entrenado desde cero, sino un ajuste quirúrgico sobre los pesos del modelo base.

La modificación se limita a la proyección de salida (`lm_head.weight`): se aplican correcciones directas sobre 173.714 filas de esa matriz, estimadas a partir de la dirección que separa el contexto japonés de otros idiomas y con intensidades de corrección por carácter y fragmento léxico. No se emplean adaptadores ni filtros en tiempo de generación. El resto de los 33 shards de pesos son idénticos al checkpoint oficial.

El modelo hereda la arquitectura MoE del base (nombre comercial 35B-A3B, con pesos totales reales de 56.823.261.843 parámetros según safetensors) y capacidades multimodales de tipo image-text-to-text. Su relevancia es acotada pero práctica: para equipos que despliegan Qwen4 en flujos de trabajo en japonés y observan contaminación lingüística, esta variante ofrece una mitigación medida empíricamente (de 14/28 a 2/28 respuestas con mezcla clara en una revisión reducida).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE (qwen4_moe), transformer con mezcla de expertos |
| Parámetros totales | 56.823.261.843 (dato real de safetensors) |
| Parámetros activos | no disponible (la nomenclatura comercial "35B-A3B" sugiere ~35B totales y ~3B activos, pero no se confirma en la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | FP8 (checkpoint ya cuantizado); `lm_head.weight` almacenado en BF16 |
| Idiomas soportados | ja (japonés); el base soporta otros idiomas, pero esta variante solo declara y evalúa japonés |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (33 shards) |
| Pipeline | image-text-to-text |
| Librería | transformers |
| Tamaño del repo | 60,2 GB |
| Modelo base | Qwen/Qwen4-35B-A3B-FP8 (revisión 7e689cc8aa1658cac9c3186dacd502852f312385) |

## Arquitectura y entrenamiento

El modelo es una mezcla de expertos (MoE) de la familia Qwen4, distribuida en formato FP8. La intervención de naka-stackpiles no implica reentrenamiento: parte del checkpoint oficial y modifica únicamente el tensor `lm_head.weight` del shard `model-00032-of-00033.safetensors`. La corrección se calcula estimando una dirección en el espacio de representaciones que separa el contexto japonés del de otras lenguas, y aplicando después una intensidad de corrección dependiente de cada carácter o fragmento léxico sobre las 173.714 filas de la proyección de salida. El tensor resultante se almacena en BF16.

No hay datos disponibles sobre el número de tokens de entrenamiento del modelo base, la composición del dataset, ni sobre si se aplicaron fases de RLHF o DPO. Tampoco se documentan innovaciones de decodificación especulativa más allá de la mención a MTP (multi-token prediction) en las pruebas de evaluación, que parece ser una capacidad heredada del base. El SHA-256 del shard modificado es `b28c77101b98711d0ef0e59673757ef8242ae65ff33af4b211c3167d36034e5c`; el del shard original es `7ad456cde15e2595153a58985c5fc7adc7173f0d848b1b80d83d8cb65d4c82b7`.

## Capacidades

- Generación de texto en japonés con menor tasa de mezcla de otros idiomas que el checkpoint oficial, según la evaluación del autor.
- Procesamiento image-text-to-text: acepta entradas de imagen y texto (pipeline declarado), aunque el autor no mide diferencias frente al base en esta modalidad.
- Razonamiento y respuesta a preguntas de conocimiento general (evaluado con MMLU-Pro y GPQA-Diamond).
- Razonamiento matemático y resolución de problemas aritméticos (evaluado con GSM8K).
- Soporte de modo de razonamiento configurable: el autor reporta ajustes `none` y `xhigh`, lo que indica niveles de esfuerzo de razonamiento.
- Decodificación con MTP (multi-token prediction) disponible, usada en las pruebas del autor.
- Herencia de las capacidades del base Qwen4 (código, tool calling, agentes) no verificadas específicamente en esta variante.

## Casos de uso

- Redacción de correos y comunicaciones internas en japonés: el modelo reduce la aparición de palabras extranjeras no deseadas en textos corporativos, un problema que el autor cuantifica en 14/28 respuestas del base frente a 2/28 de esta variante. Adecuado para plantillas de email y avisos internos donde la pureza lingüística importa.
- Generación de documentación y textos explicativos en japonés: para manuales, guías y notas técnicas donde la mezcla de idiomas rompe la coherencia. El autor advierte que conviene verificar la conservación de citas y nombres propios.
- Atención al cliente en japonés: respuestas multi-turno con menor riesgo de deriva lingüística, útil en chatbots de soporte donde el tono y la lengua deben mantenerse estables.
- Localización de contenido hacia japonés: como motor de generación en pipelines de traducción o adaptación, con revisión humana para citas y terminología técnica.
- Evaluación de modelos para investigación en multilingüismo: sirve como caso de estudio de mitigación de contaminación lingüística mediante edición de la proyección de salida, sin reentrenamiento.
- Despliegue en infraestructura con FP8: al ser un checkpoint FP8 completo, encaja en servidores con aceleradores que soportan FP8 (el autor lo validó con SGLang sobre DGX Spark), reduciendo requisitos de memoria frente a versiones BF16.
- Asistentes con entrada de imagen en japonés: al heredar el pipeline image-text-to-text, puede usarse en tareas de descripción o análisis de imágenes con salida en japonés, aunque esta capacidad no está evaluada específicamente.

## Benchmarks y rendimiento

Los datos provienen de la evaluación del autor (Kurogane Bench, DGX Spark, MTP activado, temperatura 1.0, una petición concurrente). La tabla muestra aciertos / preguntas puntuadas. No hay comparativa del oficial en las mismas 84 preguntas con `xhigh`.

| Prueba | Oficial FP8, `none` (2 ejecuciones) | r2, `none` | r2, `xhigh` |
|---|---:|---:|---:|
| MMLU-Pro | 14/20, 14/20 | 16/20 | 16/20 |
| GPQA-Diamond | 14/20, 12/20 | 16/20 | 17/19 (1 tiempo agotado) |
| GSM8K | 20/20, 20/20 | 20/20 | 20/20 |
| Puntuación ponderada de las 3 pruebas públicas | 73,0 %, 68,5 % | 82,0 % | no determinada |
| Pruebas propias en japonés (24) | 5/24, 5/24 | 4/24 | 17/24 |

Mezcla de idiomas en respuestas japonesas (revisión manual del autor):

| Revisión | Oficial FP8 | r2 |
|---|---:|---:|
| 14 tareas, 2 respuestas cada una (28 respuestas) | 14/28 (50,0 %) | 2/28 (7,1 %) |
| 8 respuestas nuevas adicionales | no medida | 0/8 |
| 6 tareas, 5 respuestas cada una, MTP activado | no medida | 2/30 (6,7 %) |

El autor advierte que son observaciones de un conjunto reducido de tareas, con una sola ejecución por configuración en r2, y que no permiten concluir una mejora de rendimiento general atribuible al cambio de pesos. En las pruebas en japonés con `xhigh`, r2 pasó de 4/24 a 17/24, pero no hay valor comparable del oficial.

## Requisitos de hardware

- VRAM estimada: el repo ocupa 60,2 GB en safetensors FP8; la inferencia requiere al menos esa cantidad más overhead de activaciones y caché KV, por lo que se recomienda un acelerador con 80 GB o más para contexto largo.
- GPU recomendadas: H100 (80 GB), A100 80 GB, y aceleradores con soporte FP8 nativo. El autor validó en DGX Spark con SGLang.
- GPU de consumo: no cabe en RTX 4090 (24 GB) sin cuantización adicional a 4 bits, no documentada por el autor.
- Opciones de despliegue: SGLang (validado por el autor), transformers; vLLM, llama.cpp, Ollama y TGI no están confirmados en la información disponible.
- Latencia y throughput: no disponibles. El autor reporta un tiempo de espera de red de 60 minutos que agotó una pregunta de GPQA en tres intentos, pero no ofrece cifras de rendimiento.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Qwen4-35B-A3B-FP8-Japanese-r2 | 56,8 B totales (activos no disponibles) | no disponible | Apache 2.0 | Variante comunitaria con corrección de `lm_head` para japonés |
| Qwen/Qwen4-35B-A3B-FP8 | 56,8 B totales (activos no disponibles) | no disponible | Apache 2.0 | Base oficial; mayor mezcla de idiomas en japonés según el autor (14/28 frente a 2/28) |
| Otras variantes comunitarias de Qwen4 en japonés | no disponible | no disponible | no disponible | No se dispone de información sobre alternativas comparables |

## Limitaciones y advertencias

- La evaluación se basa en un conjunto reducido de tareas (14 tareas, 28 respuestas en la comparación principal) y en una sola ejecución por configuración en r2; los resultados no son concluyentes sobre el rendimiento general.
- Persisten casos de mezcla de idiomas: el autor documenta fragmentos como «おWARDED出し» y «土を確認してから Water» en pruebas con MTP activado.
- No se ha medido la diferencia frente al base en fluidez en otros idiomas, reproducción literal de nombres propios o código, ni en rendimiento con entrada de imagen o uso de herramientas.
- Riesgo de alucinación: no evaluado específicamente; se hereda el comportamiento del modelo base.
- En pruebas con citas, 7 respuestas de control conservaron las cadenas especificadas, pero solo 5 de las respuestas cumplieron la instrucción completa con recuentos.
- La licencia Apache 2.0 permite uso comercial, pero el modelo deriva de Qwen y se debe respetar la licencia y la model card oficiales, incluidas en el repo.
- El modelo solo declara japonés como idioma soportado; su uso en otros idiomas no está validado.
- La modificación afecta a un único tensor; cualquier cambio en el checkpoint base o en la revisión invalida las correcciones aplicadas.

## Enlaces

- Hugging Face: https://huggingface.co/naka-stackpiles/Qwen4-35B-A3B-FP8-Japanese-r2
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- Revisión concreta del base: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8/tree/7e689cc8aa1658cac9c3186dacd502852f312385
- Model card oficial incluida en el repo: README.upstream.md
- Licencia Apache 2.0 incluida en el repo: LICENSE
