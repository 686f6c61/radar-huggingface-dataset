# cosense-labs/Reweave-5.5B-Research-Preview

## Resumen

Reweave-5.5B-Research-Preview es un modelo de lenguaje aumentado con memoria desarrollado por Cosense Labs. Su propuesta central es un decodificador de estilo Qwen3-4B al que se intercalan capas de cross-attention que leen de un codificador de memoria causal independiente. Cada peticion puede llevar un texto `memory_layer` que se codifica una sola vez y se atiende durante la generacion, lo que dota al modelo de un canal de memoria persistente y actualizable sin alargar el prompt.

El checkpoint completo ocupa unos 5.495.812.608 parametros en bf16 (11,0 GB en el repositorio) y se distribuye con codigo de modelado y configuracion propio para `transformers` bajo `trust_remote_code`. La arquitectura combina un decodificador de 36 capas con un codificador de memoria de 12 capas que comparte los embeddings de tokens, mas emparejamientos de cross-attention con pesos KV atados entre determinadas capas.

Es relevante ahora porque propone una alternativa estructural al contexto extendido clasico: en lugar de inflar la ventana de atencion con historial, separa la memoria en un codificador que se consulta por cross-attention. Se trata de una research preview, con licencia Apache 2.0, publicada el 31 de diciembre de 2026 y con soporte inicial de servido via un plugin de vLLM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder intercalado con capas de cross-attention y codificador de memoria causal independiente |
| Parametros totales | 5.495.812.608 (aprox. 5,5B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en la model card (checkpoint publicado en bf16) |
| Idiomas soportados | en, zh, ru, pl, es, de, ko |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (bf16) |

Datos adicionales: decodificador de 36 capas, codificador de memoria de 12 capas, tokenizer de Qwen3-4B-Thinking con plantilla de chat propia de Reweave, requisito de `transformers>=5.0` para el codigo de referencia y vLLM 0.34 para el plugin `vllm_reweave`.

## Arquitectura y entrenamiento

El decodificador es una pila intercalada de 36 capas. Las posiciones `[11, 12, 14, 17, 20, 23, 26, 29, 32, 35]` son capas cross-decoder (self-attention, cross-attention y MLP), mientras que el resto son capas estandar de estilo Qwen3. El codificador de memoria (`encoder_block`) tiene 12 capas con atencion causal completa en todas ellas y comparte con el decodificador la tabla de embeddings de tokens. La cross-attention presenta emparejamientos KV atados `(11→12, 14→17, 20→23, 26→29)` que comparten pesos `kv_proj`/`k_norm`, generando K/V identicos para las capas emparejadas.

El comportamiento de atencion se divide en dos grupos: los tokens anteriores al ultimo marcador `<|im_start|>assistant` (Grupo 1) atienden a un contexto de memoria vacio constante, y los tokens a partir de ese marcador, incluidos todos los generados (Grupo 2), atienden al contexto de memoria real. Omitir `memory_layer`, pasar `""` o `None` produce el contexto vacio `<|im_start|>memory_layer\n<|im_end|>`, coherente con el comportamiento de entrenamiento. La plantilla de chat admite `preserve_thinking`, activado por defecto, que conserva el contenido de razonamiento de todos los turnos historicos del asistente.

No se han publicado en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, ni si se emplearon RLHF, DPO u otras etapas de alineacion.

## Capacidades

- Generacion de texto conversacional con plantilla de chat compatible con roles tipo Qwen.
- Canal de memoria persistente mediante `memory_layer`, con soporte de memoria por lote (una entrada por prompt) o memoria compartida.
- Cross-attention sobre un codificador causal que codifica la memoria una sola vez por llamada a `generate()`/`forward()`.
- Modo de razonamiento heredado de Qwen3-4B-Thinking mediante contenido `reasoning_content` y la opcion `preserve_thinking`.
- Multilingue en ingles, chino, ruso, polaco, espanol, aleman y coreano.
- Soporte de tool calling y agentes: no disponible en la informacion proporcionada.
- Capacidades de vision, audio u otras modalidades: no disponible.

## Casos de uso

- Asistente personal con memoria de perfil: el modelo codifica una vez un texto con preferencias del usuario (por ejemplo "User likes tea.") en `memory_layer` y lo atiende en cada turno sin consumir espacio de prompt, lo que permite mantener perfiles actualizables en aplicaciones de chat.
- Atencion al cliente multi-turno: cada conversacion puede llevar su propia memoria con datos de cuenta o historial resumido, pasado como lista de cadenas con una entrada por prompt en un lote; el contexto de memoria no crece con el numero de turnos.
- Sistemas de agentes con memoria de sesion: el modelo puede recibir un resumen de estado del agente en `memory_layer` y actualizarlo entre pasos, evitando reenviar el historial completo en cada invocacion.
- Investigacion en arquitecturas de memoria: el repositorio expone tanto el codigo de referencia en PyTorch como el plugin de vLLM, lo que permite comparar empiricamente el canal de memoria frente a contexto largo clasico en tareas de recuperacion.
- Evaluacion y reproduccion de experimentos: el modelo se publica con datasets de vista previa en Hugging Face y un blog de investigacion asociado, adecuado para reproducir y auditar las afirmaciones de la arquitectura.
- Servido de baja latencia con plugin de vLLM: el plugin `vllm_reweave` anade prefix caching, paging y endpoints HTTP propios que el port de referencia no implementa, pensado para despliegues con concurrencia.
- Traduccion y generacion multilingue: cubre siete idiomas, incluido espanol, con plantilla de chat propia, util para aplicaciones de contenido multilingue.
- Prototipado con razonamiento conservado: la opcion `preserve_thinking` permite mantener el contenido de razonamiento de turnos previos, util para tareas de planificacion en varios pasos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 11 GB solo de pesos, mas memoria del codificador de memoria, KV cache y activaciones. Una cuantizacion a 8 bits o 4 bits reduciria el peso a unos 5,5 GB o 2,8 GB respectivamente, aunque la model card no documenta tipos de cuantizacion soportados.
- GPU recomendadas: no disponibles de forma especifica. Con 5,5B parametros en bf16, el rango habitual seria una GPU de 24 GB o superior para servido con margen; no se confirma en la documentacion.
- Cabeza en GPU de consumo: no disponible en la informacion proporcionada.
- Opciones de despliegue: `transformers>=5.0` con `trust_remote_code=True` para el port de referencia, y vLLM 0.34 con el plugin `vllm_reweave` para servido en produccion.
- Latencia y throughput: no disponibles. La model card advierte de que el port de referencia usa `scaled_dot_product_attention` eager, sin paging, sin prefix caching y sin CUDA graphs, por lo que memorias largas y alta concurrencia son mucho mas lentas que con el plugin de vLLM. No existe cache del codificador entre peticiones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Memoria externa | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Reweave-5.5B-Research-Preview | 5.495.812.608 | no disponible | Si (`memory_layer` via cross-attention) | Apache 2.0 | Hugging Face + plugin vLLM 0.34 |
| Qwen3-4B-Thinking (base del tokenizer y referencia de capas) | no disponible en la informacion | no disponible | No | no disponible en la informacion | no disponible en la informacion |

No se dispone de datos de rendimiento comparativo ni de modelos comparables adicionales en la informacion proporcionada.

## Limitaciones y advertencias

- Es una research preview: la model card la describe como un port de referencia en PyTorch puro, orientado a correccion e inspeccion, no a produccion.
- Sin cache del codificador entre peticiones: la memoria se vuelve a codificar en cada llamada a `generate()` o `forward()`.
- Atencion eager en el port de referencia: sin paging, sin prefix caching ni CUDA graphs; el servido con memoria larga y concurrencia alta es significativamente mas lento que con el plugin de vLLM.
- Requiere `transformers>=5.0` y ejecucion con `trust_remote_code=True`, lo que implica ejecutar codigo ajeno al nucleo de la libreria.
- Las llamadas directas a `forward()` fuera de `generate()` deben envolverse manualmente en `torch.no_grad()` o `torch.inference_mode()`.
- El prefix caching del plugin de vLLM exige un checkpoint en formato HF; la model card queda truncada en ese punto de la explicacion.
- Riesgo de alucinacion y sesgos conocidos: no disponible en la informacion proporcionada.
- Longitud de contexto maxima y comportamiento fuera de los siete idiomas declarados: no disponible.
- Licencia Apache 2.0: permite uso comercial con atribucion, sin restricciones adicionales documentadas. No obstante, al ser una vista previa de investigacion no se documentan garantias de calidad ni soporte.
- El modelo no tiene descargas registradas en el momento de la ficha, lo que limita la evidencia externa de uso.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cosense-labs/Reweave-5.5B-Research-Preview
- Blog de investigacion: https://jonathan-okorie.github.io/posts/a-memory-augmented-llm/
- Datasets de vista previa: https://huggingface.co/datasets/cosense-labs/Reweave-Preview-Datasets
- Codigo y plugin de vLLM: https://github.com/Cosense-Labs/reweave
