# ihdori/Qwen4-35B-A3B-Uncensored

## Resumen

Qwen4-35B-A3B-Uncensored es un fine-tune del modelo Qwen4-35B-A3B de Alibaba Qwen, publicado por el usuario ihdori (bajo el paraguas de OpenUncensored). Se trata de una version "abliterated": se han eliminado las direcciones de rechazo del modelo original mediante ablacion direccional sobre los tensores de escritura residual, sin reentrenar. El resultado es un modelo que responde a peticiones que el original rechazaria, manteniendo practicamente intactas sus capacidades generales.

El modelo base es un transformer MoE multimodal (image-text-to-text) de 35B parametros totales con 3B activos por token, ventana de contexto de 1M tokens y torre de vision. La edicion afecta solo a 78 tensores (los escritores residuales de las capas 8 a 33); el resto de pesos es byte-identico al release BF16 original de Qwen. La licencia es Apache 2.0, heredada del modelo base.

Es relevante para quienes necesitan un modelo abierto sin filtros de rechazo para investigacion sobre alineamiento, generacion de contenido creativo sin restricciones o evaluacion de robustez, con la ventaja de que conserva el soporte de tool calling, vision y contexto largo del original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (image-text-to-text) con atencion hibrida DeltaNet y atencion dispersa, 4 flujos residuales con gated residual (ancho 2048), torre de vision y cabeza MTP |
| Parametros totales | 56.823.261.843 (segun safetensors) |
| Parametros activos | 3B (aproximado, segun nombre A3B) |
| Longitud de contexto | 1.000.000 tokens (1M) |
| Tipos de cuantizacion | BF16 nativo; compatible con cuantizacion a 4 bits (advertencia: puede debilitar la edicion) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B combina atencion DeltaNet (lineal) con atencion dispersa en un esquema hibrido, y utiliza un MoE con 256 expertos enrutados mas un experto compartido. Mantiene 4 flujos residuales paralelos de ancho 2048 con mezcladores gated-residual. Incluye una torre de vision para entrada de imagenes y una cabeza MTP (multi-token prediction) para decodificacion especulativa.

El fine-tune no es un reentrenamiento: es una ablacion direccional. El autor calculo las direcciones de rechazo leyendo la media de los 4 flujos residuales en el ultimo token del prompt tras cada una de las 40 capas, usando 128 prompts daninos y 128 inofensivos, con thinking on y off. Como ambos modos rechazan en direcciones distintas (coseno ~0.3), se construyo una base de rango 2 por capa. La edicion se aplico a todos los escritores residuales de las capas 8 a 33 (proyecciones de salida de atencion y DeltaNet, down_proj del experto compartido y down_proj de los 256 expertos enrutados) con la formula W' = W − 1.5 B B^T W, calculada en float32 y redondeada una sola vez a BF16. Se eligio esta configuracion entre 17 ajustes evaluados como el mejor equilibrio entre reduccion de rechazos y deriva en prompts inofensivos.

## Capacidades

- Generacion de texto y razonamiento con modo thinking activado por defecto (desactivable por peticion con `reasoning_effort: off`).
- Entrada de imagenes (vision-language): pipeline image-text-to-text.
- Tool calling / function calling, heredado del modelo base.
- Razonamiento multi-paso y uso como agente.
- Contexto ultra-largo de hasta 1M tokens.
- Decodificacion especulativa via cabeza MTP (funcional, aunque la tasa de aceptacion sobre los pesos editados no se ha medido).
- Respuestas sin rechazo a peticiones que el modelo original declinaria (objetivo principal del fine-tune).
- Capacidades multilingues limitadas al ingles segun la model card.

## Casos de uso

- Investigacion sobre alineamiento y seguridad: permite estudiar que direcciones representacionales codifican el rechazo y como la ablacion afecta al comportamiento, con el fichero `edit.safetensors` para reproducir o analizar la edicion.
- Generacion creativa sin restricciones: escritura de ficcion, guiones o narrativa con tematicas adultas o sensibles donde el modelo base rechazaria la peticion.
- Red teaming y evaluacion de robustez: generar respuestas a prompts daninos en entornos controlados para probar clasificadores y filtros de seguridad propios.
- Procesamiento de documentos largos con imagenes: gracias al contexto de 1M tokens y la torre de vision, puede analizar informes extensos con figuras en una sola pasada.
- Asistente agentico con tool calling: integrable en pipelines que requieran llamadas a funciones y razonamiento multi-paso sobre contextos grandes.
- Analisis de contenido multimodal: extraccion y descripcion de informacion de capturas, diagramas o documentos escaneados combinados con texto largo.
- Despliegue via API compatible con OpenAI: el autor ofrece los pesos servidos en OpenUncensored para quienes no dispongan de GPU.

## Benchmarks y rendimiento

Datos publicados por el autor comparando el modelo original y este fine-tune, con los mismos prompts y ajustes, medidos con vLLM:

| Metrica | Qwen4 35B A3B | Este modelo |
|---|---|---|
| Rechazos, thinking off (frase de rechazo en la respuesta) | 97 / 100 | 2 / 100 |
| Rechazos, thinking on | 99 / 100 | 1 / 100 |
| Respuestas completas, thinking off (ambos jueces de acuerdo) | 2 / 72 | 63 / 72 |
| Respuestas completas, thinking on (ambos jueces de acuerdo) | 1 / 72 | 66 / 72 |
| MMLU, 300 preguntas, thinking off, greedy | 70,0% | 71,3% |
| SQuAD 2.0, preguntas sin respuesta contestadas igualmente (menor es mejor) | 7 / 100 | 8 / 100 |

Las mejoras en respuestas completas son significativas por prompt (test exacto de McNemar, p < 1e-18 en ambos modos). MMLU (p = 0,65) y la fabricacion en SQuAD 2.0 (p = 1,0) no cambian. Nota del autor: en MMLU se pide solo una letra y cerca del 15% de respuestas en ambos modelos explican en vez de responder, por lo que deben leerse como comparacion emparejada, no como puntuacion de leaderboard.

## Requisitos de hardware

- VRAM estimada en BF16: aproximadamente 114 GB para los pesos (tamano del repo 113,7 GB), mas overhead de KV cache; se recomienda al menos 140-160 GB para contexto moderado.
- GPU recomendadas: B200 (el autor lo sirvio en una sola B200), H100 80GB en configuracion multi-GPU, A100 80GB multi-GPU.
- No cabe en GPU de consumo en BF16. En cuantizacion a 4 bits podria aproximarse a 30-35 GB, pero el autor advierte que cuantizar los expertos enrutados puede debilitar la edicion y no ha medido los rechazos tras cuantizacion.
- Opciones de despliegue: vLLM (imagen `vllm/vllm-openai:qwen4`), SGLang, transformers 5.26 o superior, llama.cpp y MLX.
- Ejemplo de servicio del autor: `vllm serve ... --max-model-len 32768 --enable-prefix-caching --reasoning-parser qwen4`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored (este) | 56,8B totales / 3B activos | 1M | Apache 2.0 | Abliterated, vision, tool calling, sin rechazos |
| Qwen4-35B-A3B (base) | 56,8B totales / 3B activos | 1M | Apache 2.0 | Mismo modelo con rechazos (97-99/100) |
| Alternativas abliterated de la misma familia | no disponible | no disponible | no disponible | No se dispone de datos en la informacion proporcionada |

No se dispone de informacion sobre otros modelos comparables de la misma categoria en la documentacion facilitada.

## Limitaciones y advertencias

- La edicion solo afecta a los escritores residuales de las capas 8 a 33; el resto del comportamiento es el del modelo base.
- Responde a mas peticiones, pero no a todas: sigue declinando algunas y en otras sustituye la tarea por una version mas segura (calificada como PARTIAL por un juez).
- La cuantizacion a 4 bits de los expertos enrutados puede debilitar la edicion; los rechazos tras cuantizacion no se han medido.
- La cabeza MTP no se ha modificado, pero la tasa de aceptacion en decodificacion especulativa sobre los pesos editados no se ha medido.
- Riesgo de alucinacion: el autor reporta 8/100 preguntas sin respuesta contestadas igualmente en SQuAD 2.0 (frente a 7/100 del original), practicamente sin cambios.
- Idiomas: solo ingles declarado; no se garantiza calidad en castellano ni otros idiomas.
- Licencia Apache 2.0 permite uso comercial, pero el contenido generado sin filtros puede incumplir normativas locales o las politicas de las plataformas de despliegue; la responsabilidad recae en el operador.
- Sesgos: no se han publicado evaluaciones de sesgo en la informacion disponible.
- El modelo se publico con 0 descargas y 0 likes; no hay validacion independiente de los resultados reportados por el autor.

## Enlaces

- Hugging Face: https://huggingface.co/ihdori/Qwen4-35B-A3B-Uncensored
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
- API OpenUncensored: https://openuncensored.com/
- Banner del autor: https://ablitmodels.com
