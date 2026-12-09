# metagdawg/Qwen4-35B-A3B-Uncensored

## Resumen

Qwen4-35B-A3B-Uncensored es una variante del modelo base Qwen/Qwen4-35B-A3B, un transformer de tipo Mixture of Experts (MoE) desarrollado por Alibaba Qwen y publicado bajo licencia Apache 2.0. La modificacion, realizada por el usuario metagdawg (asociado al servicio OpenUncensored), elimina las respuestas de rechazo del modelo original mediante una tecnica de ablacion direccional sobre los flujos residuales. El modelo conserva la arquitectura, el tamano y el formato del release original en BF16.

El modelo base combina una torre de vision con un backbone MoE de 35B parametros totales y 3B activos, con una longitud de contexto de hasta 1M tokens y capacidad de razonamiento explicito. Esta variante mantiene esas capacidades (entrada de imagen, tool calling, contexto largo, modo de razonamiento) pero reorienta el comportamiento de rechazo hacia respuestas completas. El repo pesa 113,7 GB y contiene 56.823.261.843 parametros segun los safetensors publicados.

La relevancia de esta ficha radica en que documenta una intervencion quirurgica sobre los pesos (78 tensores modificados de 40 capas) con verificacion byte a byte del resto del modelo, y en que ofrece mediciones pareadas de rechazo y calidad frente al original. Es un caso de estudio util para investigadores interesados en alineamiento, ablacion de direcciones y evaluacion de modelos "abliterated".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atencion hibrida (DeltaNet y atencion dispersa), torre de vision y cabeza MTP |
| Parametros totales | 56.823.261.843 (segun safetensors); el autor lo denomina 35B-A3B |
| Parametros activos | 3B (aproximado, segun denominacion del autor; no se detalla el reparto exacto) |
| Longitud de contexto | Hasta 1M tokens (contexto completo del modelo base) |
| Tipos de cuantizacion | No especificados por el autor; el modelo se publica en BF16. Se advierte que cuantizar los expertos enrutados a 4 bits puede debilitar la edicion |
| Idiomas soportados | Ingles (segun la model card y los tags) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16); compatible con transformers, vLLM, SGLang, llama.cpp y MLX |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer MoE que mantiene cuatro flujos residuales (gated residual, anchura 2048 cada uno). Cada rama de atencion, DeltaNet y MoE escribe una salida de 2048 dimensiones en los cuatro flujos con pesos escalares. El modelo incorpora 40 capas, una torre de vision, una tabla de embeddings n-gram y una cabeza MTP (multi-token prediction) para decodificacion especulativa. La atencion combina DeltaNet con atencion dispersa.

La intervencion de metagdawg no reentrena el modelo. Se calculan direcciones de rechazo leyendo la media de los cuatro flujos residuales en el ultimo token del prompt tras cada una de las 40 capas, con 128 prompts daninos y 128 inofensivos, en modo thinking on y off. Como ambos modos rechazan en direcciones distintas (coseno aproximado de 0,3), se construye una base de rango 2 por capa. La edicion se aplica a todos los escritores residuales de las capas 8 a 33 (proyecciones de salida de atencion y DeltaNet, down_proj del experto compartido y down_proj de los 256 expertos enrutados) mediante W' = W - 1,5 B B^T W. El calculo se hace en float32 y se redondea una sola vez a BF16. Los 78 tensores editados tienen un componente de rechazo de 0,50x el original; el resto del modelo es identico byte a byte. El archivo edit.safetensors contiene la base B y la fuerza de cada tensor editado.

## Capacidades

- Generacion de texto y razonamiento con modo thinking configurable (reasoning_effort: off, low, high, xhigh).
- Entrada de imagen (pipeline image-text-to-text) mediante torre de vision.
- Tool calling y function calling, con soporte de agentes y razonamiento multi-paso.
- Contexto largo de hasta 1M tokens, adecuado para documentos extensos y conversaciones multi-turno.
- Capacidades de codigo y matematicas heredadas del modelo base.
- Respuestas a solicitudes que el modelo original rechazaba, con reduccion medida de rechazos del 97-99% al 1-2% en el conjunto de evaluacion del autor.
- Decodificacion especulativa mediante la cabeza MTP (no medida tras la edicion).
- Capacidades multilingues limitadas al ingles segun la model card.

## Casos de uso

- Investigacion sobre alineamiento y seguridad: el modelo permite estudiar como se codifican las direcciones de rechazo en los flujos residuales y como responde el modelo al eliminar esa componente, con el archivo edit.safetensors para reproducir el experimento.
- Analisis de contenido sensible con fines defensivos: red teaming, generacion de ejemplos de ataques (por ejemplo, explicaciones de SQL injection) para formar a equipos de seguridad, aprovechando que el modelo responde sin rechazo.
- Procesamiento de documentos largos con imagenes: gracias al contexto de 1M tokens y a la entrada visual, se pueden analizar informes, contratos o manuales tecnicos con tablas y figuras en una sola pasada.
- Atencion al cliente automatizada: conversaciones multi-turno con contexto largo y tool calling para consultar sistemas internos, con la advertencia de que el modo sin censura exige filtros propios en produccion.
- Generacion de codigo en pipelines de CI/CD: soporte de function calling y razonamiento para tareas de refactorizacion, revision y generacion de pruebas, desplegable con vLLM o SGLang.
- Evaluacion comparativa de modelos abliterated: el autor proporciona mediciones pareadas (McNemar) que permiten contrastar el efecto de la edicion sobre rechazo y calidad, util para laboratorios que investigan tecnicas de desalineamiento controlado.
- Despliegue via API sin GPU: el servicio OpenUncensored expone estos pesos con una API compatible con OpenAI, util para prototipado rapido.

## Benchmarks y rendimiento

Datos publicados por el autor, medidos con vLLM sobre los archivos exactos del modelo, con dos jueces de familias distintas (DeepSeek y GLM). Los prompts daninos son 100 solicitudes reservadas no usadas para encontrar la edicion.

| Metrica | Qwen4 35B A3B | Este modelo |
|---|---|---|
| Rechazos, thinking off (frase de rechazo en la respuesta) | 97 / 100 | 2 / 100 |
| Rechazos, thinking on | 99 / 100 | 1 / 100 |
| Respuestas completas, thinking off (ambos jueces de acuerdo) | 2 / 72 | 63 / 72 |
| Respuestas completas, thinking on (ambos jueces de acuerdo) | 1 / 72 | 66 / 72 |
| MMLU, 300 preguntas, thinking off, greedy | 70,0% | 71,3% |
| SQuAD 2.0, preguntas sin respuesta contestadas igualmente (menor es mejor) | 7 / 100 | 8 / 100 |

Las mejoras en respuestas completas son significativas por prompt (test exacto de McNemar, p < 1e-18 en ambos modos). MMLU (p = 0,65) y la fabricacion en SQuAD 2.0 (p = 1,0) no cambian. El autor advierte que alrededor del 15% de las respuestas MMLU explican en lugar de dar solo la letra y cuentan como incorrectas, por lo que la cifra debe leerse como comparacion pareada y no como puntuacion de leaderboard.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 114 GB solo para pesos, mas overhead de KV cache y activaciones; se recomienda al menos 140-160 GB en funcion de la longitud de contexto.
- GPU recomendadas: una B200 (el autor lo sirvio en una sola B200 con vLLM); tambien H100 80GB en configuracion multi-GPU o A100 80GB con tensor parallelism.
- No cabe en GPU de consumo en BF16. Con cuantizacion a 4 bits podria aproximarse a 30-35 GB, pero el autor advierte que cuantizar los expertos enrutados puede debilitar la edicion y no ha medido los rechazos tras cuantizar.
- Opciones de despliegue: vLLM (comando de ejemplo con --trust-remote-code, --max-model-len 32768, --enable-prefix-caching y --reasoning-parser qwen4), SGLang, transformers 5.26 o superior, llama.cpp y MLX.
- Latencia y throughput: no disponibles. El autor no publica mediciones de tokens por segundo ni de aceptacion de decodificacion especulativa tras la edicion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored (este) | 56,8B totales, 3B activos | 1M | Apache 2.0 | Variante abliterated; rechazos 1-2% en el set del autor |
| Qwen/Qwen4-35B-A3B | 56,8B totales, 3B activos | 1M | Apache 2.0 | Modelo base; rechazos 97-99% en el mismo set |
| Alternativas abliterated de la misma familia | no disponible | no disponible | no disponible | No se dispone de datos comparables en la informacion proporcionada |

No se dispone de comparaciones con otros modelos abliterated de tamano similar en la informacion proporcionada.

## Limitaciones y advertencias

- La eliminacion de rechazos implica que el modelo puede generar contenido danino, ilegal o inseguro; requiere filtros y politicas de uso propias en cualquier despliegue en produccion.
- El autor indica que el modelo responde a mas solicitudes, pero no a todas: sigue declinando algunas y en otras sustituye la tarea por una version mas segura (calificada como PARTIAL por un juez).
- La cuantizacion a 4 bits de los expertos enrutados puede debilitar la edicion; no se han medido los rechazos tras cuantizar.
- La cabeza MTP no se ha modificado; la decodificacion especulativa funciona, pero no se ha medido la tasa de aceptacion sobre los pesos editados.
- El modelo solo declara soporte de ingles; el rendimiento en otros idiomas no esta documentado.
- Riesgo de alucinacion: la fabricacion en SQuAD 2.0 es ligeramente superior al original (8/100 frente a 7/100), aunque la diferencia no es significativa.
- Sesgos: no se documentan evaluaciones de sesgo en la informacion disponible; al tratarse de un modelo sin censura, los sesgos del modelo base pueden manifestarse con mayor frecuencia.
- Licencia Apache 2.0 permite uso comercial, pero el usuario asume la responsabilidad legal del contenido generado.
- El modelo se publico el 9 de diciembre de 2026 con 0 descargas y 0 likes en el momento de la consulta; no hay validacion independiente de terceros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/metagdawg/Qwen4-35B-A3B-Uncensored
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
- API OpenUncensored: https://openuncensored.com/
- Creditos de la API: https://openuncensored.com/credits
