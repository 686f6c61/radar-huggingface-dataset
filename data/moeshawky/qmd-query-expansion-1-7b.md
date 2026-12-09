# moeshawky/qmd-query-expansion-1.7B

## Resumen

QMD Query Expansion — LFM3 1.7B es un modelo especializado en expansion de consultas (query expansion) para pipelines de recuperacion hibrida de estilo QMD. Lo desarrolla el usuario moeshawky y parte de `LiquidAI/LFM3-1.7B`, un modelo base de Liquid AI de 1,73 mil millones de parametros con arquitectura hibrida de convolucion y atencion (LFM3). El checkpoint publicado es un merge en FP16 del adaptador LoRA original (r=16, alpha=32) sobre el modelo base, de modo que se carga directamente sin PEFT.

El problema que resuelve es concreto: dada una consulta de busqueda, genera tres tipos de reformulacion complementaria —terminos lexicos cortos para BM25, variantes en lenguaje natural para busqueda vectorial y un pasaje de documento hipotetico para recuperacion HyDE—, lo que da a la capa de recuperacion varias rutas independientes hacia documentos relevantes. Esta pensado para colecciones privadas de psicologia, ciencias del comportamiento e ingenieria social, aunque tambien cubre cargas generales de expansion de consultas.

Es relevante ahora porque los sistemas RAG y de busqueda hibrida necesitan componentes pequenos y especializados que se ejecuten antes del reranking, con latencia baja y contrato de salida estricto. Con 1,73 B de parametros y un formato de salida por lineas etiquetadas (`lex:`, `vec:`, `hyde:`), encaja como pieza de infraestructura mas que como asistente conversacional. El autor advierte explicitamente de que no es un asistente, ni un modelo de instrucciones generales, ni un modelo de embeddings o reranker.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `Lfm3ForCausalLM` (hibrida de convolucion y atencion, LFM3) |
| Parametros totales | 1.728.801.536 (1,73 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card (el ejemplo de despliegue usa `--max-model-len 4096`) |
| Tipos de cuantizacion | pesos publicados en float16; cuantizaciones adicionales no disponibles |
| Idiomas soportados | ingles (`en`) |
| Licencia | other (licencia personalizada del autor; ver limitaciones) |
| Formato de pesos | safetensors (`model.safetensors` en FP16) |
| Capas | 24 |
| Tamano oculto / cabezas de atencion / cabezas KV | 2048 / 16 / 4 |
| Vocabulario | 128.000 |
| Tamano del repositorio | 3,8 GB |
| Modelo base | LiquidAI/LFM3-1.7B |
| Libreria | transformers (requiere `trust_remote_code`) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura LFM3 de Liquid AI, que combina capas de convolucion con capas de atencion en un transformer hibrido de 24 capas, 2048 dimensiones ocultas y 16 cabezas de atencion con 4 cabezas KV (GQA). El vocabulario es de 128.000 tokens. El checkpoint publicado es el resultado de fusionar un adaptador LoRA (rango 16, alpha 32) sobre el modelo base; el adaptador original se conserva en la etiqueta `original-adapter` y en la rama `adapter`, pero no es necesario para ejecutar el modelo.

No se han publicado en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si hubo fases de RLHF o DPO. La model card indica que el ajuste se orienta a expansion de consultas sobre colecciones de psicologia, ciencias del comportamiento e ingenieria social, y que tambien sirve para cargas generales de QMD. Una peculiaridad tecnica relevante: la plantilla de chat fija `enable_thinking` a `false` por defecto, de modo que el prompt de generacion termina con un par de etiquetas think vacio y la salida empieza directamente con la expansion etiquetada; pasar `enable_thinking=true` restaura el comportamiento de razonamiento.

## Capacidades

- Expansion de consultas en tres canales: terminos lexicos cortos (`lex:`) para busqueda de texto completo BM25, reformulaciones en lenguaje natural (`vec:`) para similitud vectorial y pasajes de documento hipotetico (`hyde:`) para recuperacion HyDE.
- Generacion de multiples variantes por canal en una sola respuesta, una por linea, con etiqueta de canal al inicio.
- Aceptacion de documentos de consulta estructurados (por ejemplo, lineas `intent:`, `lex:` y `vec:` en la entrada) para dirigir la expansion.
- Modo de razonamiento opcional mediante `enable_thinking=true` en la plantilla de chat.
- Integracion con backends HTTP compatibles con la API de generacion de QMD y con vLLM (version 0.34 o superior) o `transformers` con codigo remoto.
- No soporta tool calling, function calling, agentes multi-paso, vision ni audio segun la informacion disponible.
- Capacidad multilingue limitada al ingles.

## Casos de uso

- Busqueda hibrida en bases de conocimiento de psicologia: el modelo transforma una consulta como "annotation of facial expression" en terminos BM25, variantes vectoriales y un pasaje HyDE, alimentando las tres vias de recuperacion de QMD antes del reranking.
- RAG sobre documentacion interna de ciencias del comportamiento: la expansion previa a la recuperacion aumenta el recall cuando el vocabulario del usuario no coincide con el de los documentos, gracias a las reformulaciones `vec:` en lenguaje natural.
- Recuperacion sobre corpus de ingenieria social y analisis de comportamiento: el ajuste especifico del modelo sobre este dominio permite generar formulaciones con terminologia tecnica adecuada que un modelo generico no produciria.
- Componente de infraestructura en pipelines de busqueda empresarial: al ser un modelo de 1,73 B en FP16, puede desplegarse con vLLM detras de un endpoint HTTP y servir la etapa de expansion con latencia baja y sin intervencion humana.
- Enriquecimiento de consultas en motores de busqueda documental: las lineas `lex:` se inyectan directamente en un indice BM25 y las `vec:` en una base vectorial, sin necesidad de postprocesado complejo porque QMD solo consume lineas que empiezan por `lex:`, `vec:` o `hyde:`.
- Generacion de consultas de prueba para evaluacion de sistemas de recuperacion: el modelo produce variantes controladas de una consulta semilla, utiles para construir conjuntos de evaluacion de recall y precision en pipelines QMD.
- Reformulacion guiada por intencion: mediante documentos de consulta estructurados con `intent:` se puede dirigir la expansion hacia un aspecto concreto (por ejemplo, identificar metodos de anotacion frente a herramientas), lo que resulta util en flujos de busqueda por facetas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: aproximadamente 3,5 GB solo para pesos (1,73 B x 2 bytes), mas memoria para el contexto y el cache KV; en la practica, entre 5 y 8 GB con contexto de 4096 tokens.
- GPU recomendadas: A100 o H100 para despliegues con concurrencia alta mediante vLLM; RTX 4090, RTX 3090 o GPUs con 8 GB o mas para inferencia individual.
- Cabe en GPU de consumo: si, en tarjetas con al menos 8 GB de VRAM en FP16; con cuantizacion a 8 bits o 4 bits (no publicada por el autor, pero factible con herramientas estandar) cabria en GPUs de 4 a 6 GB.
- Opciones de despliegue: vLLM 0.34 o superior (`vllm serve` con `--dtype float16 --max-model-len 4096`), `transformers` con `trust_remote_code=True`, y endpoint HTTP de generacion de QMD. El soporte en llama.cpp u Ollama no esta confirmado en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada. El autor recomienda `temperature=0.7`, `max_tokens=600` y `stream=false` para el uso previsto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| QMD Query Expansion — LFM3 1.7B | 1,73 B | no disponible (ejemplo a 4096) | Expansion de consultas QMD (lex/vec/hyde) | other | Hugging Face, 76 descargas |
| LiquidAI/LFM3-1.7B (modelo base) | 1,73 B | no disponible | Modelo generico LFM3 | segun Liquid AI | Hugging Face |
| Modelos de expansion de consultas genericos (p. ej. variantes de 1-3 B ajustadas para QE) | 1-3 B | variable | Expansion de consultas generica | variable | variable |

La comparacion con alternativas especificas de expansion de consultas no esta disponible en la informacion proporcionada; el unico punto de referencia documentado es el modelo base LiquidAI/LFM3-1.7B, del que este checkpoint hereda arquitectura y tamano pero del que difiere por el ajuste LoRA fusionado y el contrato de salida etiquetado.

## Limitaciones y advertencias

- No es un asistente conversacional ni un modelo de instrucciones generales: usarlo fuera del contrato de expansion de consultas producira salidas de baja calidad.
- No es un modelo de embeddings ni un reranker; no debe emplearse para calcular similitudes ni para reordenar candidatos.
- No es un modelo de sintesis de respuestas: no genera respuestas finales a partir de documentos.
- Solo soporta ingles; las consultas en otros idiomas no estan cubiertas por el entrenamiento declarado.
- Riesgo de alucinacion en las lineas `hyde:`: los pasajes hipoteticos son texto generado y pueden contener afirmaciones no respaldadas por el corpus; deben usarse solo como senal de recuperacion, nunca como contenido factico.
- Sesgos potenciales derivados del dominio de entrenamiento (psicologia, ciencias del comportamiento e ingenieria social) y del corpus base de Liquid AI; no se documentan evaluaciones de sesgo.
- La licencia es "other" y no se detallan sus terminos en la informacion disponible; es imprescindible revisar las condiciones antes de un uso comercial.
- Requiere `trust_remote_code=True` en `transformers`, lo que implica ejecutar codigo del repositorio; conviene auditar los archivos de modelado antes de desplegar en produccion.
- El repositorio tiene acceso gestionado en Hugging Face; puede requerir autenticacion previa con `huggingface-cli login`.
- El modelo tiene un unico autor y un volumen bajo de descargas (76) y likes (0); no hay validacion independiente publicada.
- La longitud de contexto no esta declarada en la model card; el ejemplo de despliegue limita a 4096 tokens, por lo que no debe asumirse una ventana mayor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/moeshawky/qmd-query-expansion-1.7B
- Modelo base LiquidAI/LFM3-1.7B: https://huggingface.co/LiquidAI/LFM3-1.7B
- Rama del adaptador LoRA original: https://huggingface.co/moeshawky/qmd-query-expansion-1.7B/tree/adapter
- Etiqueta del adaptador original: https://huggingface.co/moeshawky/qmd-query-expansion-1.7B/tree/original-adapter
