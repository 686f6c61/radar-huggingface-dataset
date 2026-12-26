# AxiomModels/Axiom-1B-Search-8K

## Resumen

Axiom-1B-Search-8K es un modelo de chat de aproximadamente 1.000 millones de parametros (997.545.984 exactos segun los metadatos del Hub) desarrollado por AxiomModels, orientado a entornos con recursos limitados y a la ejecucion en dispositivo. Se construye sobre Axiom-1B y sobre Research502-1B, el modelo base preentrenado desde cero por el propio equipo con un tokenizador BPE propio de 32.768 tokens y 99,93B tokens de entrenamiento. La arquitectura es un transformer causal de tipo Llama (`LlamaForCausalLM`) con 21 capas, hidden size de 2048, MLP SwiGLU de 5504, atencion GQA con 16 cabezas de consulta y 4 de clave/valor, y RoPE con theta igual a 500.000.

Su rasgo distintivo es una ventana de contexto de 8.192 tokens combinada con un hábito entrenado de uso de búsqueda web: cuando se expone una herramienta `web_search`, el modelo decide si la pregunta requiere buscar, emite la llamada en JSON valido, lee los resultados y responde en frases breves. Ademas declara explicitamente cuando los resultados no contienen la respuesta.

Es relevante ahora porque cubre la franja de calidad de un modelo pequeño (su nota media Core-9 de 54,82 se situa por encima de Llama-3.2-1B con 52,92, segun el propio autor y con el mismo evaluador) manteniendo un contexto de 8K y capacidad de tool calling verificada, con un GGUF Q4_K_M de 655 MB que cabe en hardware de consumo y móvil. La licencia Apache-2.0 permite uso comercial sin restricciones de peso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `LlamaForCausalLM` (transformer causal), 21 capas, hidden size 2048, MLP SwiGLU 5504, RoPE theta 500.000 sin escalado, embeddings atados |
| Parametros totales | 997.545.984 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8.192 tokens (prompt + respuesta) |
| Tipos de cuantizacion | GGUF publicado (Q4_K_M = 655 MB); pesos en safetensors F16 |
| Idiomas soportados | ingles (`en`) |
| Licencia | Apache-2.0 (ver `LICENSE` y `NOTICE`) |
| Formato de pesos | safetensors F16 (1.995.113.712 bytes) y GGUF |

Detalles adicionales de atencion y tokenizacion: 16 cabezas de consulta y 4 de clave/valor (GQA), dimension de cabeza 128; tokenizador BPE propio de 32.768 tokens (el mismo de Axiom-1B). Tokens especiales: `<s>` 32700, `</s>` 32701, `<pad>` 32703, `<|im_start|>` 32704, `<|im_end|>` 32705, `<tool_call>`/`</tool_call>` 32715/32716 y `<tool_response>`/`</tool_response>` 32717/32718. Identificador de release: `axclean-8k-d2-e0.5`. El chat template anade el `<s>` inicial por si mismo (`add_bos_token` es falso), de modo que no debe anadirse otro BOS. El archivo `generation_config.json` ya detiene la generacion en `<|im_end|>` y en `</s>`.

## Arquitectura y entrenamiento

El modelo es un transformer causal decoder-only de la familia Llama, con 21 bloques, dimension oculta de 2048, MLP SwiGLU de 5504 intermedios y atencion por cabezas agrupadas (16 query, 4 key/value, cabeza de 128) para reducir el coste de la KV cache en inferencia. El codificado posicional es RoPE con theta de 500.000 y sin tecnicas de escalado del contexto; la ventana nativa es de 8.192 tokens. Los embeddings de entrada y salida estan atados, lo que mantiene el recuento total justo por debajo de los 1.000 millones de parametros. El tokenizador es un BPE propio de 32.768 tokens compartido con Axiom-1B y con el base Research502-1B.

El preentrenamiento de Research502-1B se realizo desde cero con 99,93B tokens, segun la model card. Sobre esa base se aplico un post-entrenamiento especifico de chat, tool calling y búsqueda web que da lugar a esta variante de 8K; la model card no detalla la mezcla exacta de datos de SFT ni si se emplearon RLHF, DPO o tecnicas de RL con recompensa verificable. La principal innovacion de diseno es el comportamiento de uso de herramienta entrenado de forma explicita con un esquema concreto de `web_search` (objeto con nombre, argumentos y una consulta obligatoria) y un protocolo de turno de herramienta con `query`, `today` y entre 0 y 5 resultados con `title` y `snippet`, orientado a esqueletos de buscador real y no a documentos completos.

## Capacidades

- Generacion de texto conversacional en ingles con contexto de 8.192 tokens.
- Uso de herramientas (tool calling): emite bloques `<tool_call>` con `name` y `arguments`, segun los datos del autor con 95,3 % de JSON valido frente al esquema, 99,4 % de recall de llamada, 0 % de llamadas espurias y 88,4 % de seleccion exacta de herramienta.
- Búsqueda web autónoma: decide cuando buscar, formula la consulta y sintetiza los resultados; el autor reporta llamada correcta en el 96,8 % de preguntas que la necesitan y 0 de 40 prompts cotidianos que no la necesitan, con todas las llamadas en JSON valido.
- Reconocimiento de informacion inexistente: ante nombres inventados de persona, lugar u obra, declara no haberlos encontrado en el 98 % de los casos.
- Recuperacion en contexto largo: localiza un dato oculto en el 98,6 % de prompts entre 2K y 7,6K tokens y en el 100 % a partir de 4K tokens.
- Razonamiento matematico basico en ingles: GSM8K 39,75 en modo chat zero-shot y 37,25 en 8-shot.
- Seguimiento de instrucciones: IFEval prompt-level strict 53,5.
- Conocimiento general: media Core-9 de 54,82, por encima de Llama-3.2-1B (52,92) con el mismo evaluador y checkpoint base publico.
- Soporte de multiples herramientas simultaneas: la model card indica que pueden listarse otras herramientas junto a `web_search` con el mismo protocolo de llamada.
- No dispone de vision, audio, modo de razonamiento extendido ni capacidad multilingue fuera del ingles, segun la informacion disponible.

## Casos de uso

- Asistentes de respuesta a preguntas factuales con busqueda: el modelo recibe la definicion de `web_search`, decide si debe buscar, genera la consulta y redacta una respuesta de menos de 80 palabras con los resultados devueltos por la aplicacion. Es adecuado porque su tasa de falsas llamadas es 0 % en prompts cotidianos, evitando latencia y coste de busqueda innecesarios.
- Ejecucion local en movil o portatil sin GPU dedicada: con el GGUF Q4_K_M de 655 MB y 8K de contexto, permite un asistente de chat privado que no envia datos a terceros, usando llama.cpp u Ollama como motores.
- Agentes ligeros sobre documentos largos: el 100 % de recuperacion a partir de 4K tokens y 98,6 % en el rango 2K-7,6K lo hace apto para extraccion de hechos dentro de contratos, informes o hilos de correo comprimidos en la ventana de 8K.
- Automatizacion de atencion al cliente en ingles: gestiona conversaciones multi-turno con historial dentro de la ventana y respuestas breves; el bajo coste de inferencia permite desplegarlo por peticion sin batching agresivo.
- Rutas de agente con herramientas adicionales: puede combinarse `web_search` con APIs internas y elegir la herramienta correcta, con 88,4 % de seleccion exacta y 95,3 % de conformidad de esquema JSON, suficiente para flujos de recuperacion de datos estructurados.
- Extraccion y clasificacion de JSON en pipelines: la model card recomienda decodificacion greedy para tool calls, busqueda, JSON y extraccion, lo que reduce a casi cero la produccion de JSON invalido en tareas de parseo automatizado.
- Prototipado rapido en entornos TGI y transformers: el modelo declara compatibilidad con text-generation-inference y endpoints, y el chat template ya incorpora el BOS y las secuencias de parada, lo que simplifica la integracion sin ajustes manuales.
- Composicion de respuestas anti-alucinacion: en casos donde los resultados de busqueda no contienen la respuesta, el modelo esta entrenado para decirlo, util en entornos de verificacion de hechos o preguntas sobre entidades inexistentes.

## Benchmarks y rendimiento

| Benchmark | Axiom-1B-Search-8K | Referencia indicada por el autor |
|---|---|---|
| Core-9 (media) | 54,82 | Llama-3.2-1B: 52,92 (mismo evaluador) |
| GSM8K (chat, zero-shot) | 39,75 | no disponible |
| GSM8K (8-shot) | 37,25 | no disponible |
| IFEval (prompt-level strict) | 53,5 | no disponible |
| Tool call JSON valido | 95,3 % | no disponible |
| Tool call recall | 99,4 % | no disponible |
| Tool calls falsos | 0 % | no disponible |
| Seleccion exacta de herramienta | 88,4 % | no disponible |
| Llamada a busqueda en preguntas que la necesitan | 96,8 % | no disponible |
| Llamadas espurias en 40 prompts cotidianos | 0 | no disponible |
| Respuesta correcta con resultados en contexto | 83,6 % | no disponible |
| Deteccion de nombres inventados | 98 % | no disponible |
| Recuperacion en contexto (2K-7,6K) | 98,6 % | no disponible |
| Recuperacion en contexto (>=4K) | 100 % | no disponible |

Existe ademas una evaluacion de deteccion de hechos ocultos mencionada en la model card, aunque la descripcion del benchmark concreto no se detalla. Los datos de benchmark adicionales (MMLU desglosado, HumanEval u otros) no se han publicado en la informacion disponible.

## Requisitos de hardware

- VRAM en F16: aproximadamente 2,0 GB para los pesos mas la KV cache; con 8K de contexto completo y GQA de 4 cabezas de clave/valor la KV cache es del orden de 0,2 GB, por lo que se recomienda al menos 4 GB de memoria total para operar con margen.
- VRAM en Q4_K_M: alrededor de 700-800 MB de pesos, lo que permite inferencia en GPUs de 2 GB o menos.
- GPUs recomendadas: no se especifican en la model card; por tamano, encaja en tarjetas de consumo (RTX 3060, RTX 4060, RTX 4090 con abundante margen), en aceleradores de borde y en A100/H100 solo en despliegues agregados donde interesa el batching.
- CPU: viable con llama.cpp en cuantizacion Q4_K_M para un usuario individual; tambien es apto para dispositivos moviles.
- Opciones de despliegue: transformers (referencia del autor), GGUF para llama.cpp y derivados como Ollama, text-generation-inference (declarado en metadatos) y endpoints. No se menciona soporte de vLLM en la informacion disponible.
- Latencia y throughput: no disponibles. Ajustes de generacion recomendados por el autor: temperature 0,6, top_p 0,9 y repetition penalty 1,05 sobre los ultimos 256 tokens; decodificacion greedy para tool calling, busqueda, JSON y extraccion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Idioma | Rendimiento/notas |
|---|---|---|---|---|---|
| Axiom-1B-Search-8K | 997.545.984 | 8.192 | Apache-2.0 | Ingles | Core-9 54,82; GSM8K chat 39,75; tool calling y busqueda web entrenados |
| Llama-3.2-1B | ~1.240M (no confirmado en la fuente) | No disponible en esta informacion | Llama license | Multilingue | Core-9 52,92 segun la fuente del autor; sin busqueda web entrenada especifica |
| Axiom-1B | ~1B (mismo linaje) | No detallada | No confirmada | Ingles | Modelo base del que deriva esta version segun la model card |
| Research502-1B | same base checkpoints | no disponible | no disponible | Ingles | Base preentrenada con 99,93B tokens segun la model card |

La comparativa con modelos de otros proveedores no puede completarse con datos verificados en esta informacion.

## Limitaciones y advertencias

- Solo ingles: los idiomas soportados se limitan a `en`; cualquier prompt en castellano o en otro idioma degrada calidad de forma no medida.
- Contexto de 8.192 tokens por diseño; no hay escalado RoPE considerado, por lo que no debe esperarse robustez por encima de esa ventana.
- Riesgo de alucinacion en conocimiento general: Core-9 de 54,82 en una ventana de 2K tokens indica conocimiento limitado; conviene enrutar las preguntas factuales a búsqueda o RAG.
- La busqueda web no la ejecuta el modelo: la aplicacion debe buscar y devolver resultados con la estructura `query`/`today`/`results`; si se envia otra estructura, el comportamiento no esta garantizado.
- Las respuestas tras una busqueda estan restringidas por diseño a frases llanas, sin listas ni enlaces y de aproximadamente 80 palabras; forzar formatos ricos puede degradar el seguimiento.
- Recomendaciones de decodificacion: temperature 0,6 con top_p 0,9 en chat; greedy para JSON, extraccion y tool calls. Salirse de estos ajustes no fue evaluado.
- El chat template anade el token BOS; anadir uno adicional manualmente produce secuencias fuera de distribucion.
- Dichos datos de evaluacion provienen de la model card del autor: no hay evidencia de terceros ni del versionado de los arneses de evaluacion, y el tamaño del conjunto de pruebas (por ejemplo, los 40 prompts cotidianos) es pequeno.
- Licencia Apache-2.0: permite uso comercial, modificacion y redistribucion; deben conservarse `LICENSE` y `NOTICE`.
- Sin soporte multimodal, de agentes de codigo en repositorio ni de razonamiento extendido; no esta disenado para tareas de generacion de codigo extenso.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AxiomModels/Axiom-1B-Search-8K
- Modelo base Axiom-1B: https://huggingface.co/AxiomModels/Axiom-1B
- Licencia Apache-2.0 referenciada en el repositorio: `LICENSE` y `NOTICE`
- Busqueda web realizada: no se han recuperado resultados relevantes (unico resultado: https://images.google.fr/, sin relacion con el modelo).
