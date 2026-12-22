# addddd123123112312/Brotik132M-C2R-LITE-GGUF

## Resumen

Brotik132M-C2R-LITE-GGUF es una distribucion en formato GGUF (cuantizacion Q8_0) de BrotikLM, un modelo de lenguaje ruso de arquitectura propia y muy reducida (~132 millones de parametros) publicado por el usuario addddd123123112312. El modelo esta disenado para generacion de texto en ruso con soporte de tool calling y razonamiento estructurado mediante etiquetas think, y se distribuye junto a su tokenizador y al codigo fuente de la arquitectura y el motor en el repositorio brotik-open-code.

La relevancia de esta ficha es acotada: se trata de un modelo experimental de autor independiente, con cero descargas y cero likes en el momento de la consulta, orientado a inferencia ultrarrapida y enrutamiento de herramientas en lugar de razonamiento complejo. Su interes tecnico reside en la combinacion de un tamano minimo (135,2 MB en Q8_0), una ventana de contexto de 4096 tokens y un esquema de separacion de registros (estilo conversacional frente a modo tecnico) que el autor reporta como validado en su propia evaluacion interna.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BrotikLM (transformer con RMSNorm, RoPE con rope_theta=100000, GQA y SwiGLU) |
| Parametros totales | ~132M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4096 tokens (max_seq_len) |
| Tipos de cuantizacion | Q8_0 (GGUF); no se documentan otras variantes |
| Idiomas soportados | Ruso (ru) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); tokenizer.json y tokenizer_config.json incluidos |

## Arquitectura y entrenamiento

BrotikLM es un transformer de arquitectura propia con normalizacion RMSNorm, codificacion posicional rotatoria RoPE con rope_theta=100000, atencion con query grouping (GQA) y capa feed-forward SwiGLU. El vocabulario declarado es de 24K tokens y la longitud maxima de secuencia es de 4096 tokens. La revision publicada corresponde a la build interna v2_mat_anchored (etiquetada como v4 en la model card) y el archivo Q8_0 ocupa 135,2 MB.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF, DPO u otras tecnicas de alineacion, ni sobre innovaciones como decodificacion especulativa. La unica innovacion declarada por el autor es la separacion de registros: un estilo conversacional con lenguaje coloquial (incluido lenguaje malsonante) restringido estrictamente al system prompt STYLE_SYS, con una fuga del 0 % declarada hacia los modos SYS_SMART y SYS_TOOLS. El codigo de la arquitectura y del motor se publica en el repositorio addddd123123112312/brotik-open-code.

## Capacidades

- Generacion de texto en ruso con estilos diferenciados por system prompt (conversacional frente a tecnico).
- Razonamiento estructurado mediante etiquetas think, con el formato declarado "think Ц|Ф|И" (etiquetas think).
- Tool calling mediante etiquetas tool_call, con las herramientas web_search, fetch_url, calc y get_time.
- Enrutamiento de herramientas y respuestas de baja latencia, orientado a modelos de 132M.
- Capacidad de contexto largo dentro de los 4096 tokens, con una prueba interna declarada de long_ctx_3k.
- No se documentan capacidades de vision, audio, codigo especializado ni multilingues fuera del ruso.

## Casos de uso

- Enrutamiento de herramientas en un asistente local: el modelo decide que herramienta invocar (web_search, fetch_url, calc, get_time) y emite la etiqueta tool_call correspondiente, con un coste de inferencia minimo de 135 MB en disco.
- Clasificacion y enrutado de intenciones en pipelines de agentes: por su tamano reducido puede actuar como primera etapa que decide si una consulta requiere razonamiento adicional o una llamada a herramienta antes de delegar en un modelo mayor.
- Asistente conversacional en ruso para entornos con recursos limitados: la separacion entre STYLE_SYS y SYS_SMART permite alternar entre registro coloquial y tecnico sin cambiar de modelo.
- Prototipado de agentes multi-paso con etiquetas think: el esquema de estructura de razonamiento permite inspeccionar y depurar la traza intermedia en aplicaciones de investigacion.
- Inferencia en GPU de gama baja o equipos antiguos: el autor reporta ~170,5 tok/s en una GTX 1050 Ti con llama.cpp CUDA, lo que lo hace viable en hardware de consumo modesto.
- Experimentacion con arquitecturas propias: al publicarse el codigo de arquitectura y motor en brotik-open-code, sirve como banco de pruebas reproducible para estudiar transformers pequenos con GQA y RoPE.
- Tareas de calculo y consulta de hora: las herramientas calc y get_time cubren consultas deterministas sin necesidad de un modelo mayor.

## Benchmarks y rendimiento

El autor publica una evaluacion interna propia (v4, T=0, GGUF Q8_0), sin comparacion con modelos de referencia externos:

| Prueba | Resultado |
|---|---|
| STYLE | 18/18 |
| ANTI-REF | 8/8 |
| TOOLS | 11/12 |
| COG (estricto) | 14/18 (incluye long_ctx_3k = 73915) |
| KYaM (estructura de etiquetas think) | 18/18 |
| UNSEEN | 11/14 |
| Velocidad en GTX 1050 Ti (llama.cpp CUDA) | ~170,5 tok/s |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el archivo Q8_0 pesa 135,2 MB, por lo que la inferencia cabe en menos de 1 GB de VRAM incluyendo cache KV para 4096 tokens.
- GPU recomendadas: cualquier GPU con CUDA y al menos 1 GB de VRAM; el autor reporta medidas en una GTX 1050 Ti.
- Compatible con GPU de consumo: si, practicamente cualquier GPU consumer moderna o de generaciones antiguas.
- Opciones de despliegue: llama.cpp (llama-server con -c 4096 -ngl 99), y por extension cualquier runtime compatible con GGUF.
- Latencia y throughput: ~170,5 tok/s en GTX 1050 Ti con llama.cpp CUDA; no se documentan medidas en CPU ni en otras GPU.

## Comparativa con modelos similares

No se han publicado comparativas en la informacion disponible. El autor indica unicamente que el modelo es inferior a modelos de 0.6B o superiores en razonamiento complejo y hechos poco frecuentes. No se dispone de datos de contexto, licencia ni rendimiento de alternativas comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Tamano muy reducido (132M): el propio autor advierte que rinde peor que modelos de 0.6B o mayores en razonamiento complejo y conocimiento de hechos poco frecuentes.
- Riesgo de alucinacion elevado en conocimiento factual y tareas de razonamiento largo, inherente a un modelo de 132M con vocabulario de 24K.
- Soporte unicamente en ruso; no se documenta capacidad multilingue.
- Contexto limitado a 4096 tokens.
- Registro coloquial con lenguaje malsonante: la build conserva lenguaje malsonante natural en el modo STYLE_SYS; debe revisarse el system prompt antes de desplegar en produccion.
- Evaluacion exclusivamente interna del autor, con pruebas de pocos items (8 a 18 casos por categoria) y sin terceros independientes; los resultados no son comparables con benchmarks estandar.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso en produccion ni de mantenimiento continuado.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar los terminos del repositorio de codigo brotik-open-code, no incluidos en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/addddd123123112312/Brotik132M-C2R-LITE-GGUF
- Codigo de arquitectura y motor: https://huggingface.co/addddd123123112312/brotik-open-code
