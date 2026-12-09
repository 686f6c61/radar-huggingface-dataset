# moeshawky/qmd-query-expansion-LFM3-1.7B

## Resumen

QMD Query Expansion — LFM3 1.7B es un modelo especializado en expansion de consultas para motores de recuperacion hibrida de estilo QMD. Desarrollado por el usuario moeshawky, parte del checkpoint base LiquidAI/LFM3-1.7B y se distribuye como un checkpoint fusionado en FP16, listo para ejecutarse sin necesidad de aplicar adaptadores PEFT. Su funcion no es conversacional: transforma una consulta de busqueda en tres tipos de reformulacion complementarias (terminos lexicos para BM25, variantes en lenguaje natural para busqueda vectorial y un pasaje hipotetico para HyDE).

El modelo esta afinado especificamente para colecciones privadas de conocimiento en psicologia, ciencia del comportamiento e ingenieria social, aunque tambien se presenta como valido para cargas generales de expansion de consultas. Con 1.728.801.536 parametros y una arquitectura Lfm3ForCausalLM (hibrida de convolucion y atencion), se posiciona como un componente ligero de recuperacion que se ejecuta antes de las fases de recuperacion de candidatos y reranking.

Su relevancia actual radica en que cubre una necesidad concreta dentro de pipelines RAG: la generacion automatica de multiples formulaciones de una misma consulta para aumentar el recall de la recuperacion. Al ser un modelo pequeno (1,7 B) y con licencia "other" heredada del modelo base, resulta atractivo para despliegues con recursos limitados, siempre que se respeten las condiciones de la licencia original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Lfm3ForCausalLM (LFM3 hibrida de convolucion / atencion) |
| Parametros totales | 1.728.801.536 (1,73 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (la configuracion de despliegue sugiere max-model-len de 4096) |
| Tipos de cuantizacion | FP16 en el checkpoint publicado; no se documentan otras cuantizaciones oficiales |
| Idiomas soportados | en (ingles) |
| Licencia | other (heredada de LiquidAI/LFM3-1.7B) |
| Formato de pesos | safetensors (model.safetensors, float16) |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura LFM3 de LiquidAI, una variante hibrida que combina capas de convolucion con mecanismos de atencion. Segun la model card, cuenta con 24 capas, un tamano oculto de 2048, 16 cabezas de atencion y 4 cabezas KV, con un vocabulario de 128.000 tokens. El checkpoint publicado es el resultado de fusionar un adaptador LoRA (r=16, alpha=32) sobre el modelo base; el adaptador original se conserva por separado en la etiqueta `original-adapter` y la rama `adapter`, pero no es necesario para ejecutar este checkpoint.

No se detalla en la informacion disponible el volumen de tokens de entrenamiento, la composicion exacta del dataset ni si se emplearon tecnicas de RLHF o DPO. El ajuste se orienta a la tarea de expansion de consultas con un contrato de salida estricto basado en etiquetas de canal (`lex:`, `vec:`, `hyde:`). La plantilla de chat desactiva por defecto el modo de razonamiento (`enable_thinking=false`), de modo que el prompt de generacion termina con un par de etiquetas think vacias y el texto generado comienza directamente con la expansion etiquetada; si se activa explicitamente, se recupera el comportamiento de razonamiento.

## Capacidades

- Generacion de reformulaciones de consultas en tres canales: terminos lexicos cortos para busqueda de texto completo (BM25), variantes en lenguaje natural para busqueda vectorial y un pasaje hipotetico para recuperacion HyDE.
- Salida estructurada por lineas con etiquetas de canal (`lex:`, `vec:`, `hyde:`), consumible directamente por el parser de QMD.
- Soporte de consultas estructuradas con campos como `intent:`, `lex:` y `vec:` para guiar la expansion.
- Capacidad de razonamiento opcional mediante la activacion de `enable_thinking=true`.
- Especializacion en dominio de psicologia, ciencia del comportamiento e ingenieria social.
- No es un asistente conversacional ni un modelo de instrucciones generales; tampoco es un modelo de embeddings ni un reranker.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible como capacidad disenada.
- Capacidades multilingues: limitadas al ingles segun la etiqueta de idioma.
- Capacidades especiales: modo de razonamiento opcional y contrato de expansion QMD.

## Casos de uso

- Recuperacion aumentada en bases de conocimiento de psicologia: el modelo genera variantes lexicas y vectoriales de una consulta sobre, por ejemplo, metodos de codificacion de expresiones faciales, ampliando las rutas de recuperacion en colecciones privadas del dominio.
- Busqueda hibrida en pipelines QMD: se integra como backend HTTP de generacion y alimenta los canales BM25, vectorial y HyDE con las lineas `lex:`, `vec:` y `hyde:` parseadas por QMD.
- Mejora de recall en RAG corporativo: al producir un pasaje hipotetico (HyDE) y reformulaciones en lenguaje natural, aumenta la probabilidad de recuperar documentos relevantes que no coinciden lexicalmente con la consulta original.
- Investigacion en ciencias del comportamiento: permite a investigadores formular consultas sobre tecnicas de ingenieria social o sesgos conductuales y obtener multiples formulaciones para explorar literatura y documentacion interna.
- Despliegue ligero en infraestructura modesta: con 1,73 B de parametros en FP16 y soporte en vLLM 0.34 o superior, puede servirse en una unica GPU para equipos que necesitan expansion de consultas sin grandes costes de inferencia.
- Evaluacion de sistemas de recuperacion: sirve como componente controlado para experimentar con estrategias de expansion de consultas y medir su impacto en metricas de recuperacion antes del reranking.
- Ajuste posterior y experimentacion: el adaptador LoRA original conservado en la rama `adapter` permite reutilizar el ajuste como punto de partida para otros dominios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: aproximadamente 3,5 GB solo para los pesos (1,73 B x 2 bytes), mas memoria para KV cache y activaciones; un presupuesto realista de 6-8 GB es suficiente para contextos moderados.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para FP16; A100, H100 o L40S para despliegues de mayor concurrencia.
- Cabe en GPU de consumo: si, en tarjetas como RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4080 y RTX 4090.
- Opciones de despliegue: vLLM 0.34 o superior (recomendado, con `--dtype float16 --max-model-len 4096`), transformers con `trust_remote_code=True`, y endpoint HTTP de generacion de QMD.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.
- Nota: el modelo requiere `trust_remote_code=True` en transformers porque el repositorio incluye los ficheros de configuracion y modelado de LFM3.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| qmd-query-expansion-LFM3-1.7B | 1,73 B | no disponible (despliegue a 4096) | other | Expansion de consultas QMD especializada en psicologia y ciencias del comportamiento |
| LiquidAI/LFM3-1.7B (modelo base) | 1,73 B | no disponible | other | Modelo base general de LiquidAI, sin ajuste de expansion |
| Modelos de expansion de consultas genericos | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la informacion proporcionada |

No se dispone de datos de benchmarks que permitan una comparacion cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- No es un asistente conversacional ni un modelo de instrucciones generales; usarlo fuera del contrato de expansion QMD producira resultados no fiables.
- No es un modelo de embeddings ni un reranker; su funcion es exclusivamente la generacion de reformulaciones.
- Idioma limitado al ingles; el rendimiento en castellano u otros idiomas no esta garantizado.
- Riesgo de alucinacion en el pasaje HyDE: el modelo puede generar contenido plausible pero no respaldado por la coleccion documental.
- Especializacion de dominio: el ajuste se realizo sobre colecciones de psicologia, ciencia del comportamiento e ingenieria social; el rendimiento en otros dominios puede degradarse.
- Licencia "other" heredada de LiquidAI/LFM3-1.7B: es imprescindible revisar las condiciones del modelo base antes de cualquier uso comercial.
- El checkpoint requiere `trust_remote_code=True`, lo que implica ejecutar codigo del repositorio; conviene auditar los ficheros antes de desplegarlo en produccion.
- La plantilla de chat desactiva el razonamiento por defecto; activar `enable_thinking=true` cambia el formato de salida y puede romper el parser de QMD si no se gestiona adecuadamente.
- El modelo tiene un numero muy bajo de descargas (70) y ningun "like", lo que sugiere una validacion comunitaria escasa.
- No se documentan tecnicas de mitigacion de sesgos; al estar entrenado sobre conocimiento de ingenieria social, puede reproducir sesgos presentes en esos materiales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/moeshawky/qmd-query-expansion-LFM3-1.7B
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B
- Rama del adaptador LoRA: https://huggingface.co/moeshawky/qmd-query-expansion-LFM3-1.7B/tree/adapter
- Etiqueta del adaptador original: https://huggingface.co/moeshawky/qmd-query-expansion-LFM3-1.7B/tree/original-adapter
- Repositorio de vLLM (soporte LFM3 desde 0.34): https://github.com/vllm-project/vllm
