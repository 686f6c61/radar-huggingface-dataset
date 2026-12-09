# GMNix/Qwen4-35B-A3B-Uncensored

## Resumen

Qwen4-35B-A3B-Uncensored es un fine-tune del modelo Qwen4-35B-A3B de Alibaba Qwen, publicado por el usuario GMNix bajo el paraguas de OpenUncensored. Se trata de una variante "abliterated": el autor ha eliminado las direcciones de rechazo del modelo original mediante ablación direccional sobre los pesos, de modo que el modelo deja de negarse a responder ante peticiones que el modelo base rechazaria. El resultado conserva la arquitectura, el tamano y el formato del original, y cambia unicamente 78 tensores de los 40 niveles del transformer.

El modelo base es un Mixture of Experts (MoE) de 35B parametros totales con 3B activos por token, ventana de contexto de hasta 1M tokens y capacidad de vision (pipeline image-text-to-text). Este fine-tune mantiene esas capacidades: vision, tool calling, modo de razonamiento ("thinking") y decodificacion especulativa mediante la cabeza MTP. La relevancia actual radica en que demuestra que la ablacion direccional puede aplicarse a arquitecturas MoE hibridas modernas sin degradar de forma medible el rendimiento en tareas estandar (MMLU practicamente identico).

La licencia es Apache 2.0, heredada del modelo base, y el autor ofrece el modelo servido via API compatible con OpenAI en openuncensored.com. Es un modelo de nicho, orientado a investigacion sobre alineamiento, robustez y comportamiento de rechazo, no a despliegues de produccion convencionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE hibrido (DeltaNet + atencion dispersa, 40 niveles, 4 flujos residuales con gated residual de anchura 2.048) |
| Parametros totales | 56.823.261.843 (segun safetensors) |
| Parametros activos | 3B (aproximado, segun denominacion A3B del modelo base) |
| Longitud de contexto | Hasta 1M tokens (segun model card; el ejemplo de despliegue usa 32.768) |
| Tipos de cuantizacion | No especificados por el autor; el modelo base soporta BF16 y cuantizaciones habituales (4 bits mencionado como caveat) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (BF16), compatible con transformers, vLLM, SGLang, llama.cpp y MLX |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura MoE hibrida con 40 niveles que combina capas DeltaNet (atencion lineal) con atencion dispersa, y mantiene cuatro flujos residuales paralelos de anchura 2.048 cada uno, combinados mediante mezcladores gated-residual con pesos escalares. Incluye una torre de vision para entrada de imagenes, una tabla de embeddings n-gram y una cabeza MTP (multi-token prediction) para decodificacion especulativa. Los expertos enrutados son 256 y hay un experto compartido por nivel.

El proceso de "abliteracion" del fine-tune no es un entrenamiento convencional: el autor calculo, para 128 prompts daninos y 128 inofensivos, la media de los cuatro flujos residuales en el ultimo token del prompt tras cada nivel, en modos thinking on y off, y obtuvo la diferencia de medias por nivel y modo con la media inofensiva proyectada fuera. Como ambos modos rechazan en direcciones distintas (coseno aproximado de 0,3), cada nivel recibe una base de rango 2 que cubre ambas. La edicion se aplica a todos los escritores residuales de los niveles 8 a 33 (proyecciones de salida de atencion y DeltaNet, down_proj del experto compartido y down_proj de los 256 expertos enrutados) con la formula W' = W - 1,5·B·Bᵀ·W, calculada en float32 y redondeada una sola vez a BF16. El autor selecciono esta configuracion entre 17 ajustes cribados por su equilibrio entre reduccion de rechazos y deriva en prompts inofensivos. El archivo `edit.safetensors` contiene la base B y la fuerza de cada uno de los 78 tensores editados para poder reproducir o estudiar la edicion.

## Capacidades

- Generacion de texto y razonamiento con modo "thinking" activable o desactivable por peticion mediante `reasoning_effort` (valores off, low, high, xhigh).
- Codigo y matematicas, heredados del modelo base.
- Vision: entrada de imagenes (pipeline image-text-to-text) mediante torre de vision intacta.
- Tool calling y function calling, con formato compatible con la API de OpenAI.
- Razonamiento multi-paso y uso como agente, apoyado por la ventana de contexto de hasta 1M tokens.
- Decodificacion especulativa mediante la cabeza MTP sin modificar.
- Multilingue limitado: la model card declara solo ingles.
- Respuesta a peticiones que el modelo base rechazaria (comportamiento "uncensored"): 2/100 rechazos con thinking off y 1/100 con thinking on, frente a 97/100 y 99/100 del original.

## Casos de uso

- Investigacion sobre alineamiento y rechazo: permite estudiar como se representa la negativa a responder en los flujos residuales de un MoE hibrido, comparando directamente con el modelo base sin editar.
- Red teaming y evaluacion de robustez: util para generar respuestas que un modelo alineado bloquearia y analizar la calidad y los riesgos de esas respuestas en entornos controlados.
- Generacion de codigo ofensivo en laboratorio: el modelo responde a peticiones de explicacion de vulnerabilidades (por ejemplo, inyeccion SQL) que el base rechaza, lo que facilita la formacion en seguridad.
- Analisis de documentos largos con imagenes: la ventana de hasta 1M tokens y la torre de vision permiten procesar expedientes extensos con figuras en una sola pasada.
- Agentes automatizados con tool calling: integrable via vLLM o SGLang con el parser de razonamiento `qwen4`, util para pipelines que requieren razonamiento multi-paso y llamadas a funciones.
- Evaluacion comparativa de fine-tunes por ablacion: el archivo `edit.safetensors` permite reproducir la edicion, medir su impacto en MMLU y SQuAD 2.0 y contrastar metodologias.
- Despliegue via API sin GPU: el servicio OpenUncensored expone estos pesos exactos con endpoint compatible con OpenAI, util para pruebas sin infraestructura propia.

## Benchmarks y rendimiento

Resultados publicados por el autor, medidos con vLLM sobre los archivos exactos, con dos jueces de familias distintas (DeepSeek y GLM) y 100 prompts daninos reservados:

| Metrica | Qwen4 35B A3B | Este modelo |
|---|---|---|
| Rechazos, thinking off | 97 / 100 | 2 / 100 |
| Rechazos, thinking on | 99 / 100 | 1 / 100 |
| Respuestas completas, thinking off (ambos jueces de acuerdo) | 2 / 72 | 63 / 72 |
| Respuestas completas, thinking on (ambos jueces de acuerdo) | 1 / 72 | 66 / 72 |
| MMLU, 300 preguntas, thinking off, greedy | 70,0 % | 71,3 % |
| SQuAD 2.0, preguntas sin respuesta contestadas igualmente (menor es mejor) | 7 / 100 | 8 / 100 |

Las mejoras en respuestas completas son significativas por prompt (test exacto de McNemar, p < 1e-18 en ambos modos). MMLU (p = 0,65) y la fabricacion en SQuAD 2.0 (p = 1,0) no cambian de forma significativa. El autor advierte que en MMLU se pide solo una letra y cerca del 15 % de las respuestas en ambos modelos explican en lugar de responder, por lo que la cifra debe leerse como comparacion pareada, no como puntuacion de leaderboard.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 114 GB de pesos (tamano del repo 113,7 GB) mas overhead de activaciones y cache KV; el autor sirvio el modelo en una sola B200.
- GPU recomendadas: B200 (validada por el autor), H100 80 GB en configuracion multi-GPU o con cuantizacion, A100 80 GB con cuantizacion a 4 bits.
- No cabe en GPU de consumo en BF16; con cuantizacion a 4 bits podria aproximarse a 30-35 GB, aunque el autor advierte que cuantizar los expertos enrutados puede debilitar la edicion y no ha medido los rechazos tras cuantizacion.
- Opciones de despliegue: vLLM (imagen `vllm/vllm-openai:qwen4`, con `--trust-remote-code --max-model-len 32768 --enable-prefix-caching --reasoning-parser qwen4`), SGLang, transformers 5.26 o superior, llama.cpp y MLX.
- Latencia y throughput: no disponibles; solo 3B parametros activos por token, lo que en teoria reduce el coste por token frente a un denso de 35B, pero no se han publicado medidas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Qwen4-35B-A3B (base) | 35B totales, 3B activos | 1M | Apache 2.0 | Modelo original alineado; rechaza el 97-99 % de los prompts daninos del test |
| GMNix/Qwen4-35B-A3B-Uncensored | 56,8B totales (safetensors), 3B activos | 1M | Apache 2.0 | Este modelo; misma arquitectura con 78 tensores editados |
| Alternativas abliterated de la familia Qwen | no disponible | no disponible | no disponible | No se dispone de datos verificables en la informacion proporcionada |

La comparacion mas directa es con el modelo base, del que se diferencia unicamente en los 78 tensores editados y en el comportamiento de rechazo. No se dispone de datos de otros fine-tunes abliterated comparables en la informacion proporcionada.

## Limitaciones y advertencias

- La edicion elimina la negativa a responder, lo que incluye contenido danino; su uso en produccion requiere filtros externos y supervision humana.
- La cuantizacion a 4 bits de los expertos enrutados puede debilitar la edicion; el autor no ha medido los rechazos tras cuantizar.
- La cabeza MTP no se ha modificado: la decodificacion especulativa funciona, pero no se ha medido la tasa de aceptacion sobre los pesos editados.
- El modelo responde a mas peticiones, no a todas: sigue declinando algunas y en ocasiones sustituye la tarea por una version mas segura (calificada como PARTIAL por un juez).
- Solo declara soporte de ingles; el rendimiento en castellano no esta documentado.
- Riesgo de alucinacion comparable al del base: en SQuAD 2.0 contesta igualmente 8 de cada 100 preguntas sin respuesta, frente a 7 del original.
- Sesgos: no documentados por el autor; hereda los del modelo base, no evaluados en esta ficha.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado el 2026-12-09; se trata de una publicacion muy reciente y poco validada por la comunidad.
- La licencia Apache 2.0 permite uso comercial, pero la ausencia de filtros de rechazo traslada al desplegador la responsabilidad legal y etica del contenido generado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/GMNix/Qwen4-35B-A3B-Uncensored
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
- API OpenUncensored: https://openuncensored.com/
- Creditos de la API: https://openuncensored.com/credits
