# dayoon/streamembed

## Resumen

StreamEmbed es un conjunto de adaptadores LoRA para busqueda y recuperacion sobre el historial de pantalla del usuario: permite localizar capturas de pantalla concretas describiendo con lenguaje natural lo que se vio en ellas. Lo desarrolla el usuario dayoon y se publica bajo licencia Apache 2.0 en el repositorio `dayoon/streamembed`. No es un modelo fundacional, sino un paquete de adaptadores que se montan sobre modelos base de terceros (Qwen3-VL-Embedding, SigLIP2 y VultronRetriever) fijados a commits concretos.

El repositorio contiene cinco variantes: `qwen3-vl-2b` (por defecto, 2B parametros), `qwen3-vl-8b` (8B), `siglip2-so400m` (1,1B), `vultron-0.8b` (0,8B) y `siglip2-base` (0,4B). Solo las dos variantes Qwen3-VL estan soportadas por la libreria `streamembed`; las tres restantes se publican como pesos para uso con codigo propio. Cada carpeta incluye dos LoRA de rango 32 y alpha 32 aplicados a las capas de atencion de los codificadores de imagen y de texto.

La relevancia del proyecto esta en el caso de uso: indexar y consultar capturas de pantalla personales mediante busqueda semantica multimodal, un escenario que los embeddings genericos de imagen-texto no cubren bien porque las capturas contienen texto pequeno, interfaces densas y elementos repetidos entre frames. El adaptador `frame_adapter` esta disenado especificamente para que los vectores de capturas parciales (con bloques repetidos omitidos) se mantengan proximos a los de la captura completa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptadores LoRA (rango 32, alpha 32) sobre codificadores de imagen y texto de modelos base multimodales (Qwen3-VL-Embedding, SigLIP2, VultronRetriever) |
| Parametros totales | Depende del modelo base: 2B (qwen3-vl-2b), 8B (qwen3-vl-8b), 1,1B (siglip2-so400m), 0,8B (vultron-0.8b), 0,4B (siglip2-base) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (los LoRA se publican en float32) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (state dicts PEFT LoRA en float32: `query_lora.safetensors` y `frame_adapter.safetensors`) |

## Arquitectura y entrenamiento

StreamEmbed no entrena un modelo desde cero: entrena dos adaptadores LoRA por variante sobre los codificadores de imagen y de texto (o del modelo de lenguaje, segun la familia) del modelo base correspondiente. El primero, `query_lora.safetensors`, es el adaptador de recuperacion y codifica tanto las consultas en lenguaje natural como las capturas completas. El segundo, `frame_adapter.safetensors` codifica capturas cuando se omiten bloques repetidos y se reutilizan los que no cambian entre frames, de forma que esos vectores parciales quedan cerca de los vectores de captura completa y el indice sigue siendo coherente.

Los adaptadores SigLIP2 se entrenaron con entradas NaFlex de como maximo 1024 parches (parametro `max_num_patches` en `models.json`). Cada modelo base esta fijado a un commit concreto para garantizar la compatibilidad de los pesos: `9f2f7e7` para Qwen3-VL-Embedding-2B, `2c45655` para Qwen3-VL-Embedding-8B, `cc24074` para SigLIP2-so400m, `6f6b675` para VultronRetrieverFlash-Qwen3.5-0.8B y `b53b807` para SigLIP2-base. No se detallan en la informacion disponible el volumen de datos de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO.

## Capacidades

- Recuperacion de capturas de pantalla a partir de una descripcion textual ("la pagina de busqueda de vuelos con tarifas a Denver").
- Codificacion conjunta de imagen y texto en un espacio vectorial comun, heredada del modelo base multimodal.
- Indexacion de directorios completos de capturas y consulta sobre el indice resultante.
- Manejo de capturas parciales o con bloques repetidos mediante el adaptador `frame_adapter`, que mantiene la coherencia vectorial con las capturas completas.
- Visualizacion de resultados a traves de la funcion `visualize_results` de la libreria.
- Compatibilidad con PEFT: los adaptadores se pueden cargar manualmente sobre un modelo base con `LoraConfig` y `set_peft_model_state_dict`.
- Capacidades multimodales adicionales (generacion de texto, codigo, tool calling, agentes) no disponibles: los adaptadores solo cubren la tarea de embedding y recuperacion.

## Casos de uso

- Busqueda en el historial de pantalla personal: el usuario indexa sus capturas con `build_index_from_directory` y consulta con descripciones en lenguaje natural, lo que resulta util para recuperar una pagina web, un correo o un documento vistos dias atras.
- Soporte tecnico y depuracion de incidencias: con capturas de pantalla de sesiones de usuario se puede localizar rapidamente el estado de una interfaz descrito por el usuario o por el equipo de soporte.
- Documentacion de procesos: indexar capturas de flujos de trabajo (por ejemplo, pasos de una configuracion) y recuperarlas por descripcion para construir guias internas.
- Analisis de sesiones de QA: localizar frames concretos de una grabacion de pantalla segmentada en capturas, gracias al adaptador `frame_adapter` que preserva la similitud entre frames parciales y completos.
- Investigacion en recuperacion multimodal: usar los adaptadores como punto de partida para experimentar con embeddings de capturas de pantalla y comparar variantes de distinto tamano (0,4B a 8B).
- Integracion en herramientas de escritorio: la libreria `streamembed` permite incorporar busqueda por descripcion en aplicaciones de productividad personal sin entrenar un modelo propio.
- Prototipado con modelos ligeros: las variantes SigLIP2-base (0,4B) y Vultron (0,8B) permiten desplegar la recuperacion en entornos con recursos limitados, aunque requieren codigo propio al no estar integradas en la libreria.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; depende del modelo base. Como referencia orientativa, un modelo de 2B en float16 requiere del orden de 4-5 GB solo para pesos, y uno de 8B del orden de 16 GB, antes de contar el codificador de vision y el estado de activaciones.
- GPU recomendadas: no disponibles en la informacion proporcionada. Para la variante de 8B seria necesario al menos una GPU con 24 GB o mas; para la de 2B, una GPU consumer de gama alta podria ser suficiente.
- Cabe en GPU consumer: probablemente para las variantes de 0,4B, 0,8B y 2B; no confirmado para la de 8B.
- Opciones de despliegue: libreria `streamembed` (soporte nativo para `qwen3-vl-2b` y `qwen3-vl-8b`); carga manual con PEFT y safetensors para el resto de variantes. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Integracion |
|---|---|---|---|---|---|
| StreamEmbed qwen3-vl-2b | 2B | no disponible | Recuperacion de capturas | Apache 2.0 | Libreria streamembed |
| StreamEmbed qwen3-vl-8b | 8B | no disponible | Recuperacion de capturas | Apache 2.0 | Libreria streamembed |
| StreamEmbed siglip2-so400m | 1,1B | no disponible | Recuperacion de capturas | Apache 2.0 | Solo pesos |
| StreamEmbed siglip2-base | 0,4B | no disponible | Recuperacion de capturas | Apache 2.0 | Solo pesos |
| StreamEmbed vultron-0.8b | 0,8B | no disponible | Recuperacion de capturas | Apache 2.0 | Solo pesos |

No se dispone de datos de rendimiento comparativo con alternativas como CLIP, SigLIP2 sin adaptar o Qwen3-VL-Embedding sin adaptar, por lo que la comparativa se limita a parametros, licencia y forma de integracion.

## Limitaciones y advertencias

- Solo las variantes `qwen3-vl-2b` y `qwen3-vl-8b` estan soportadas por la libreria `streamembed`; las variantes SigLIP2 y Vultron se publican como pesos y requieren codigo propio.
- Los adaptadores estan fijados a commits concretos de los modelos base; usar otra revision puede degradar o romper la recuperacion.
- No se especifican los idiomas soportados, por lo que el rendimiento multilingue es incierto.
- No hay benchmarks publicados, de modo que la calidad de la recuperacion no esta cuantificada de forma independiente.
- El modelo esta especializado en capturas de pantalla; no debe esperarse un buen rendimiento en otros dominios de imagen o texto.
- La recuperacion depende de la calidad de las descripciones de consulta y de la indexacion previa; capturas muy degradadas o con poco texto pueden reducir la precision.
- Aunque la licencia es Apache 2.0, el uso comercial debe verificar tambien las licencias de los modelos base (Qwen3-VL-Embedding, SigLIP2, VultronRetriever).
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validacion por parte de la comunidad.
- Riesgo de alucinacion en la descripcion de resultados: la recuperacion devuelve capturas por similitud, no una verificacion factual de su contenido.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/dayoon/streamembed
- Libreria StreamEmbed en PyPI: https://pypi.org/project/streamembed/
- Modelo base Qwen3-VL-Embedding-2B: https://huggingface.co/Qwen/Qwen3-VL-Embedding-2B
- Modelo base Qwen3-VL-Embedding-8B: https://huggingface.co/Qwen/Qwen3-VL-Embedding-8B
- Modelo base SigLIP2-so400m: https://huggingface.co/google/siglip2-so400m-patch16-naflex
- Modelo base SigLIP2-base: https://huggingface.co/google/siglip2-base-patch16-naflex
- Modelo base VultronRetrieverFlash-Qwen3.5-0.8B: https://huggingface.co/vultr/VultronRetrieverFlash-Qwen3.5-0.8B
