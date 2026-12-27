# Emergent-Knowledge/kestrel-1.5

## Resumen

Kestrel 1.5 es un modelo de lenguaje base en ingles de 98,1 millones de parametros desarrollado desde cero por Emergent Knowledge. Emplea una arquitectura hibrida de atencion-recurrencia con un diseno de bucle que ejecuta dos veces las capas 6 a 17, alcanzando 36 capas efectivas con 24 capas fisicas, lo que aumenta la profundidad de computo sin incrementar el numero de parametros.

El modelo pertenece a la categoria de small language models y se orienta a completado de texto e investigacion, no a conversacion: no ha recibido ajuste por instrucciones. Su relevancia inmediata reside en que combina mecanismos recientes (KDA+ basado en Gated DeltaNet-2, Attention Residuals, tablas de memoria bigrama y trigrama, tokenizador BPE de 8.192 tokens) en un paquete de 393 MB en FP32 que corre en PyTorch puro sobre CPU, CUDA o Apple Silicon sin extensiones nativas.

En la suite publica del Open SLM Leaderboard obtiene 30,46 en el indice de tres componentes, 2,01 puntos por encima de Kestrel 1.1, y un salto de 17,2 puntos en ArithMark-3. Su contexto es de 4.096 tokens y la licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida recurrent-attention (KDA+ y GQA) con bucle de capas; transfomer adaptado |
| Parametros totales | 98.099.890 (embeddings atados) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4.096 tokens |
| Tipos de cuantizacion | no disponible en la informacion proporcionada (pesos en FP32 y safetensors) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers, con custom_code) |
| Ancho oculto | 512 |
| Capas fisicas / efectivas | 24 fisicas, 36 ejecutadas (capas 6 a 17 repetidas una vez) |
| Capas recurrentes | 16 fisicas (24 ejecutadas), KDA+ con 4 cabezas de ancho 128 |
| Capas de atencion | 8 fisicas (12 ejecutadas), 8 cabezas de query y 2 de key/value de ancho 64 |
| Capas feed-forward | SwiGLU con ancho intermedio 1.536 |
| Residuales | Block Attention Residuals en grupos de 3 capas |
| Memoria | Tablas exactas de bigramas (98.304) y trigramas (16.384) de ancho 32 con fallback composicional |
| Tokenizador | ByteLevel BPE de 8.192 tokens |

## Arquitectura y entrenamiento

Kestrel 1.5 es un hibrido recurrent-attention de 24 capas fisicas en el que los bloques centrales (capas 6 a 17) se ejecutan dos veces, lo que da 36 capas efectivas. La segunda pasada incorpora normas de revision dedicadas y consultas de enrutamiento por profundidad. Cada grupo de tres capas fisicas combina dos capas recurrentes KDA+ (derivadas de Gated DeltaNet-2, cuatro cabezas de ancho 128) con una capa de atencion grouped-query (ocho cabezas de query y dos de key/value de ancho 64). Las capas feed-forward usan SwiGLU con ancho intermedio de 1.536, y los residuales emplean Block Attention Residuals en grupos de tres capas. Los embeddings de entrada y salida estan atados.

El modelo incorpora ademas tablas exactas de bigramas (98.304 entradas) y trigramas (16.384 entradas) de ancho 32 con un mecanismo de fallback composicional para aciertos parciales, un rasgo poco habitual en modelos de este tamano. Emergent Knowledge declara que las fuentes de entrenamiento, las mezclas y los detalles de la receta son privados, por lo que no hay datos publicos sobre numero de tokens, composicion del dataset ni si hubo RLHF o DPO. La model card agradece el trabajo abierto de Gated DeltaNet-2, Attention Residuals, Token-Superposition Training y MuonEq, que presumiblemente informaron el diseno del modelo.

## Capacidades

- Completado de texto en ingles: el modelo esta entrenado como base y genera continuaciones a partir de un prefijo.
- Razonamiento aritmetico basico: ArithMark-3 pasa del 45,30% en Kestrel 1.1 al 62,50% en Kestrel 1.5.
- Comprension lectora y sentido comun en tono escolar: ARC-Easy 61,91%, ARC-Challenge 32,25%, HellaSwag 44,35%, PIQA 68,06%.
- Memoria de n-gramas: tablas internas de bigramas y trigramas que mejoran la coherencia local en texto corto.
- Contexto de 4.096 tokens para continuaciones de longitud moderada.
- Sin ajuste por instrucciones: no soporta de forma nativa chat, tool calling ni function calling.
- Sin capacidades de vision, audio ni modo de pensamiento.
- Ejecucion en PyTorch puro sobre CPU, CUDA y Apple Silicon sin extensiones personalizadas.

## Casos de uso

- Investigacion de arquitecturas hibridas: el modelo sirve como referencia reproducible para estudiar el efecto del bucle de capas (36 efectivas frente a 24 fisicas) y de KDA+ frente a atencion tradicional en modelos de menos de 100M de parametros.
- Prototipado educativo y docente: por su tamano y su ejecucion en CPU sin dependencias nativas, es util para demostrar conceptos de modelos de lenguaje, tokenizacion BPE y decodificacion en entornos con recursos limitados.
- Completado de texto en herramientas de escritura asistida en ingles: continuaciones de frases a partir de un prefijo, aprovechando el contexto de 4.096 tokens para parrafos cortos.
- Evaluacion comparativa de small language models: sus resultados publicados en ARC, HellaSwag, PIQA y ArithMark-3 permiten situarlo como linea base en investigaciones sobre destilacion o eficiencia.
- Generacion de texto offline en dispositivos: los 393 MB en FP32 y la ausencia de extensiones facilitan su despliegue en hardware modesto o en entornos de investigacion sin GPU.
- Experimentos de cuantizacion y compresion: el modelo es un candidato para probar tecnicas de cuantizacion sobre residuos hibridos y tablas de memoria n-grama, aunque el autor no publica variantes cuantizadas.
- Tareas de continuacion en pipelines de datos sinteticos: generacion de texto de relleno en ingles para aumentacion de corpus o pruebas de carga de infraestructura.

## Benchmarks y rendimiento

Resultados zero-shot en FP32 sobre la suite del Open SLM Leaderboard (mismas particiones y reglas de puntuacion que las versiones anteriores de Kestrel):

| Benchmark | Kestrel | Kestrel 1.1 | Kestrel 1.5 |
|---|---:|---:|---:|
| ARC-Easy | 56,86% | 57,79% | 61,91% |
| ARC-Challenge | 28,67% | 28,75% | 32,25% |
| HellaSwag | 41,93% | 43,40% | 44,35% |
| PIQA | 66,54% | 68,23% | 68,06% |
| ArithMark-3 | 42,00% | 45,30% | 62,50% |
| Intelligence Index (3-bench) | 26,45 | 28,45 | 30,46 |

Notas de metodologia de la model card: ARC-Easy, ARC-Challenge, HellaSwag y PIQA se puntuaron por log-verosimilitud de continuacion normalizada por longitud en caracteres; ArithMark-3, con las prompts oficiales normalizadas por numero de tokens de continuacion. El indice promedia tres puntuaciones ajustadas por azar de HellaSwag, PIQA y ARC, combinando ARC-Easy y ARC-Challenge con peso igual. El equipo del leaderboard retiene ArithMark-4, de modo que una puntuacion oficial que lo incluya puede diferir. No hay datos de MMLU, HumanEval ni GSM8K.

## Requisitos de hardware

- VRAM estimada: aproximadamente 393 MB en FP32 (98.099.890 parametros), segun el propio autor; en FP16 rondaria los 200 MB, aunque no se ofrecen pesos en ese formato.
- Cabe en cualquier GPU de consumo: incluso una RTX 2060 de 6 GB o tarjetas integradas recientes tienen margen sobrado; tambien corre en CPU y Apple Silicon.
- GPU recomendadas: no se necesita GPU dedicada; para lotes grandes o entrenamiento y ajuste fino, una RTX 4090 o A100 dejan margen de memoria amplio, aunque el cuello de botella sera el computo de las capas recurrentes y el bucle, no la memoria.
- Opciones de despliegue: transformers con `AutoModelForCausalLM` y `trust_remote_code=True`; el modelo corre en PyTorch puro sin extensiones personalizadas. No hay informacion sobre soporte en vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Arquitectura | Licencia | Disponibilidad |
|---|---:|---:|---|---|---|
| Kestrel 1.5 | 98,10M | 4.096 | Hibrida recurrent-attention con bucle | Apache 2.0 | Hugging Face, transformers |
| Kestrel 1.1 | no disponible (ligeramente superior a 98,1M) | no disponible | no disponible | Apache 2.0 | Hugging Face (referenciado en la model card) |
| Kestrel (v1) | no disponible | no disponible | no disponible | Apache 2.0 | Hugging Face (referenciado en la model card) |

Dentro de la serie Kestrel, la 1.5 ofrece 2,01 puntos mas de Intelligence Index que la 1.1 y 4,01 mas que la version original, con un incremento especialmente marcado en ArithMark-3 (+17,2 puntos frente a 1.1). No se han proporcionado datos de modelos comparables de terceros de tamano similar en la informacion disponible.

## Limitaciones y advertencias

- Modelo base sin ajuste por instrucciones: no debe usarse como asistente conversacional ni para seguir ordenes directas.
- Riesgo de alucinacion: el propio autor advierte que el texto generado puede contener errores factuales.
- Solo ingles: aunque la licencia y la arquitectura permiten reutilizacion, el modelo solo esta entrenado en ingles.
- Contexto limitado a 4.096 tokens: no es adecuado para documentos largos ni conversaciones multi-turno extensas.
- Receta de entrenamiento privada: sin datos de tokens, mezcla ni alineamiento, lo que dificulta auditar sesgos y comportamiento.
- Requiere `trust_remote_code=True` por tener codigo de arquitectura personalizado; el autor recomienda revisar el codigo del modelo antes de habilitarlo.
- Licencia Apache 2.0: permite uso comercial, modificacion y redistribucion, pero sin garantias y con obligacion de conservar avisos de licencia y atribucion.
- Puntuaciones del leaderboard parciales: el indice publicado no incluye ArithMark-4, retenido por el equipo del leaderboard, por lo que las cifras oficiales pueden variar.
- Sin datos publicados de cuantizacion: no hay pesos GGUF ni variantes cuantizadas oficiales.

## Enlaces

- Hugging Face: https://huggingface.co/Emergent-Knowledge/kestrel-1.5
- Kestrel 1.1 (modelo anterior): https://huggingface.co/Emergent-Knowledge/kestrel-1.1
- Open SLM Leaderboard: https://huggingface.co/spaces/AxiomicLabs/Open_SLM_Leaderboard
- Gated DeltaNet-2 (paper): https://arxiv.org/abs/2605.22791
- Attention Residuals (paper): https://arxiv.org/abs/2603.15031
- Token-Superposition Training (paper): https://arxiv.org/abs/2605.06546
- MuonEq (paper): https://arxiv.org/abs/2603.28254
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
