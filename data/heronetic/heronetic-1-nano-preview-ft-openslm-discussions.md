# Heronetic/heronetic-1-nano-preview-ft-openslm-discussions

## Resumen

Heronetic 1 Nano Preview · Leaderboard discussion generator es un ajuste fino completo (*full fine-tune*) del modelo base Heronetic/heronetic-1-nano-preview, desarrollado por Heronetic. El problema que resuelve es la generacion automatica de hilos de discusion con el formato y el estilo de las publicaciones de la tabla de clasificacion (leaderboard) de modelos de lenguaje pequenos: produce titulo, descripcion inicial y respuestas de seguimiento, incluidas las etiquetas de campo, a partir de un unico token BOS.

El checkpoint contiene 218.550.636 parametros en pesos safetensors y ocupa 0,9 GB en el repositorio del Hub. Se distribuye con codigo Python personalizado (`custom_code`), por lo que su carga en `transformers` exige `trust_remote_code=True`. El entrenamiento se realizo sobre SLM-Records/AxiomicLabs-Leaderboard-Discussions (393 discusiones y 1.796 respuestas), con un objetivo causal estandar de siguiente token.

Su relevancia es acotada pero practica: sirve como generador de datos sinteticos de discusiones, borradores de envios de ejemplo y simulaciones de hilos para investigacion sobre evaluacion y comportamiento de modelos pequenos, todo con un modelo de 218 millones de parametros desplegable en una GPU de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (decoder-only) con codigo personalizado (`heroneticlm`); detalles internos no disponibles |
| Parametros totales | 218.550.636 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible; el entrenamiento uso ventanas de hasta 2.048 tokens con solapamiento de 256 en hilos largos |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se documenta GGUF ni cuantizacion) |
| Idiomas soportados | no disponibles (el dataset de entrenamiento es en ingles) |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Modelo base | Heronetic/heronetic-1-nano-preview (revision e8428cb108) |
| Libreria | transformers |
| Tamano del repositorio | 0,9 GB |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El modelo parte de Heronetic/heronetic-1-nano-preview y aplica un ajuste fino completo con objetivo causal de siguiente token sobre titulo, descripcion y respuestas. No se documenta la arquitectura interna del modelo base mas alla de su identificador de libreria (`heroneticlm`) y del uso de `AutoModelForCausalLM`, por lo que los detalles de atencion, normalizacion o posicionamiento no estan disponibles.

El corpus de entrenamiento es el split de entrenamiento de SLM-Records/AxiomicLabs-Leaderboard-Discussions: 393 discusiones con 1.796 respuestas. Los comentarios visibles y no vacios se agruparon por ID de discusion y se ordenaron por indice de evento; cada titulo va seguido de la publicacion inicial y de las respuestas. Los eventos de commit y de estado se excluyeron y, si faltaba la publicacion inicial, la descripcion quedaba vacia. Los 23 hilos de mas de 2.048 tokens se dividieron con 256 tokens de solapamiento y solo los tokens nuevos contribuyeron a la perdida en cada continuacion, resultando en 441 ventanas y 275.937 tokens objetivo por epoca.

La configuracion del ajuste fue: 2 epocas, tasa de aprendizaje base constante de 3e-04, MuonEq-R con normalizacion por filas, cinco pasos de Newton-Schulz y escalado por tamano de matriz para los pesos lineales internos, AdamW para el resto de parametros (incluidas embeddings y cabeza de salida), weight decay de 0,01, recorte de gradiente por norma global 1,0, precision mixta FP16 con escalado dinamico de perdida y pesos maestros en FP32, GPU Tesla T4, tamano de lote de 1 por pasada con hasta 4 ventanas por actualizacion de optimizador y semilla 42. Revisiones exactas usadas: base e8428cb108 y dataset 596ba3fa5e.

## Capacidades

- Generacion de hilos completos de discusion con formato estructurado: titulo, descripcion y comentarios sucesivos con las etiquetas `Title:`, `Description:` y `Comment:`.
- Generacion autoregresiva desde un unico token BOS hasta el token EOS, sin necesidad de prompt de texto.
- Redaccion de publicaciones iniciales de envio de ejemplo para tablas de clasificacion de modelos pequenos.
- Simulacion de respuestas y conversaciones multi-turno dentro de un mismo hilo generado.
- Soporte de decodificacion con muestreo configurable (temperatura y top-p documentados en el ejemplo oficial: 0,8 y 0,92) y supresion de tokens especiales e identificadores fuera de rango.
- No consta soporte de tool calling, function calling, modo de razonamiento, vision, audio ni capacidades de agente.

## Casos de uso

- Generacion de datos sinteticos de discusion: producir hilos etiquetados con formato de tabla de clasificacion para ampliar o previsualizar conjuntos de datos de evaluacion, aprovechando que el modelo genera la estructura completa desde BOS sin plantilla externa.
- Simulacion de hilos de evaluacion en investigacion: crear conversaciones plausibles entre participantes de un leaderboard para estudiar patrones de discusion, sesgos de evaluacion o dinamica de comunidad sin usar datos reales.
- Creacion de borradores de envios de ejemplo: redactar publicaciones iniciales que sirvan de plantilla para nuevos registros en conjuntos de datos de modelos pequenos, reduciendo el trabajo manual de formateo.
- Pruebas de sistemas de moderacion o clasificacion de contenido: usar los hilos generados como entrada controlada para validar pipelines que detectan afirmaciones de puntuaciones, enlaces o nombres inventados.
- Evaluacion de calidad de datos de entrenamiento: comparar estadisticamente los hilos generados por el modelo (longitud, numero de comentarios, vocabulario) con los del dataset original para detectar deriva o sobreajuste.
- Prototipado de interfaces de foro o comunidad: poblar entornos de demostracion con hilos realistas en formato de leaderboard durante desarrollo y pruebas de UI.
- Generacion de ejemplos para documentacion tecnica: ilustrar el formato esperado de un hilo de discusion en guias de contribucion o especificaciones de esquema.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que el cuaderno de entrenamiento no realiza evaluacion sobre conjuntos retenidos (*no held-out evaluation*).

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: aproximadamente 0,5 GB para los pesos (218,5 millones de parametros), mas el coste de la cache KV; con ventanas de hasta 2.048 tokens y generacion de hasta 768 tokens nuevos el consumo adicional sera pequeno, pero no se documentan cifras exactas. El ejemplo oficial usa `use_cache=False`, lo que evita cache KV a cambio de recalcular la atencion.
- GPUs recomendadas: no se especifican; el ajuste fino se ejecuto en una Tesla T4 con precision mixta FP16.
- Cabe sin dificultad en GPUs de consumo de 4 GB o mas por el tamano de pesos; el factor limitante es la longitud de secuencia generada, no el peso del modelo.
- Opciones de despliegue: `transformers` con `trust_remote_code=True` (unico camino documentado). No hay conversion publicada a GGUF, Ollama, vLLM ni TGI.
- Latencia y throughput: no disponibles. No se publican tiempos de generacion ni tokens por segundo.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones completas de modelos comparables en la informacion proporcionada. La comparativa se limita a caracteristicas objetivas frente a alternativas de uso general de tamano cercano, cuyos datos no forman parte de esta informacion.

| Aspecto | Heronetic 1 Nano Preview FT Discussions | Alternativas comparables |
|---|---|---|
| Parametros | 218.550.636 | no disponible |
| Longitud de contexto | no disponible (entrenado con ventanas de 2.048 y solapamiento de 256) | no disponible |
| Tarea especializada | Generacion de hilos de discusion en formato leaderboard | no disponible |
| Licencia | no disponible | no disponible |
| Formato de pesos | safetensors con codigo personalizado | no disponible |

## Limitaciones y advertencias

- Puede inventar puntuaciones, nombres y enlaces, o repetir literalmente texto del entrenamiento; cualquier afirmacion factual de un borrador debe verificarse antes de compartirlo.
- No tiene conexion en tiempo real con ninguna tabla de clasificacion, por lo que no conoce resultados actuales de modelos.
- No se realizo evaluacion sobre conjuntos retenidos durante el entrenamiento, de modo que no existen metricas objetivas de calidad, coherencia ni tasa de alucinacion.
- Las discusiones generadas pueden desviarse de la plantilla documentada, incluso con la supresion de tokens configurada en el ejemplo.
- Requiere ejecutar codigo Python personalizado del repositorio (`custom_code`, `trust_remote_code=True`), lo que implica revisar los archivos antes de cargar el modelo por motivos de seguridad.
- Licencia no disponible: no se autoriza explicitamente ningun uso, por lo que el uso comercial presenta incertidumbre legal y debe aclararse con el autor.
- Idiomas no disponibles en los metadatos; el corpus de entrenamiento esta en ingles, por lo que la calidad en castellano no esta respaldada.
- Volumen de entrenamiento reducido (275.937 tokens objetivo por epoca), lo que favorece el sobreajuste al estilo y vocabulario del dataset original.
- El modelo genera desde BOS con formato fijo; no esta pensado para responder a prompts libres ni para mantener instrucciones arbitrarias.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Heronetic/heronetic-1-nano-preview-ft-openslm-discussions
- Modelo base: https://huggingface.co/Heronetic/heronetic-1-nano-preview
- Revision del modelo base usada en entrenamiento: https://huggingface.co/Heronetic/heronetic-1-nano-preview/tree/e8428cb1080f61c284a2a6b1e0637ee5158214da
- Dataset de entrenamiento: https://huggingface.co/datasets/SLM-Records/AxiomicLabs-Leaderboard-Discussions
- Revision del dataset usada en entrenamiento: https://huggingface.co/datasets/SLM-Records/AxiomicLabs-Leaderboard-Discussions/tree/596ba3fa5e90022e6790c78b53b086eb92b38794
- Perfil del autor: https://huggingface.co/Heronetic
