# GW1B/GW-1B-Base

## Resumen

GW-1B-Base es un modelo de lenguaje de 1.151 millones de parametros entrenado desde inicializacion aleatoria por estudiantes de posgrado de la clase de Machine Learning del otono de 2026 en la Universidad George Washington, sobre el cluster Pegasus de la universidad. Es un modelo base: su unica tarea es continuar texto, sin entrenamiento de instrucciones ni de conversacion.

Arquitectura y contexto: transformer decoder-only de estilo Llama con RMSNorm previo a cada subcapa, embeddings posicionales rotatorios (RoPE), MLP SwiGLU, atencion con query agrupada (GQA) y embeddings de entrada y salida compartidos. Tiene 32 bloques, ancho 1.792, 28 cabezas de atencion que comparten 7 cabezas key/value, tamano de cabeza 64 y ancho de MLP de 4.864. La ventana de contexto es de 2.048 tokens y el tokenizador es un SentencePiece BPE de 32.000 piezas entrenado por la propia clase.

Su relevancia es principalmente docente y de investigacion: documenta de forma reproducible un entrenamiento completo (codigo JAX/Flax publico, visualizador 3D de checkpoints, evaluacion con lm-evaluation-harness) y sirve como referencia practica de leyes de escalado, analisis de solapamiento con datos de evaluacion y comportamiento de modelos base de ~1B. Se publica bajo licencia Apache 2.0 y con pesos en safetensors en bfloat16 (2,3 GB).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only estilo Llama (RMSNorm, RoPE, SwiGLU, GQA, embeddings atados) |
| Parametros totales | 1.151.125.248 (1.151,1 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantizacion | No disponible (pesos publicados en bfloat16; no se documentan versiones cuantizadas) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, bfloat16, clase `LlamaForCausalLM` |

Detalles adicionales de configuracion: 32 bloques, dimension de modelo 1.792, 28 cabezas de atencion, 7 cabezas key/value, dimension de cabeza 64, ancho de MLP 4.864. Tokenizador: SentencePiece BPE con 32.000 piezas; `tokenizer.model` es el modelo original y `tokenizer.json` su conversion, que difieren en textos que empiezan por espacio. El tokenizador no anade token de inicio de texto; los documentos se separan con `</s>`. Tamano del repositorio: 2,4 GB.

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de estilo Llama con 32 bloques, RMSNorm antes de cada subcapa, embeddings posicionales rotatorios, MLP SwiGLU, atencion con query agrupada (28 cabezas query para 7 cabezas key/value, dimension de cabeza 64) y embeddings de entrada y salida atados. El tokenizador fue entrenado por la clase: SentencePiece BPE de 32.000 piezas.

Datos y entrenamiento: se uso FineWeb-Edu (licencia ODC-By), aunque la model card deja sin completar los campos sobre que parte del dataset se selecciono, como se filtro y cuantos documentos se incluyeron. Se procesaron 9.999.220.736 tokens en 9.536 pasos de 1.048.576 tokens (512 secuencias de 2.048 tokens). La precision de computo fue bfloat16 con pesos en float32 durante el entrenamiento. El optimizador (nombre, learning rate, weight decay, esquema y warmup) no esta especificado en la informacion disponible. El hardware fueron 8 GPU NVIDIA A100 de 80 GB en el cluster Pegasus de GW; las GPU-horas no estan disponibles. No hubo RLHF, DPO ni ajuste de instrucciones: es un modelo estrictamente base.

Innovaciones y resultados tecnicos destacables: la perdida de validacion final en el split reservado fue de 2,3796 nats por token (perplejidad 10,80). La ley de escalado ajustada por el equipo sobre diez ejecuciones proxy de 50 a 350 millones de parametros predice 2,4051 para este tamano y numero de tokens, un 1,07% por encima de la perdida medida. El equipo evaluo tambien el solapamiento entre preguntas de benchmark y el corpus de entrenamiento (26.700 millones de tokens) mediante busqueda de secuencias compartidas de 13 tokens.

## Capacidades

- Generacion y continuacion de texto en ingles (modelo base, sin ajuste de instrucciones).
- Razonamiento de sentido comun y conocimiento academico basico medido en tareas de eleccion multiple en formato cloze (ARC-Easy, ARC-Challenge, PIQA, SciQ, WinoGrande, LAMBADA).
- Prediccion de la siguiente palabra y puntuacion de continuaciones (util para evaluacion por log-probabilidad).
- Capacidad de puntuacion de opciones en formato cloze; el formato de respuesta por letra (A-D) no funciona.
- Sin soporte de tool calling ni function calling: no se ha entrenado para ello.
- Sin soporte de agentes ni razonamiento multi-paso: no hay entrenamiento de instrucciones ni de razonamiento explicito.
- Capacidades multilingues: solo ingles.
- No dispone de modo de pensamiento (thinking), vision ni audio.
- Ajuste fino: en la prueba de fine-tuning de la clase, 10.156 ejemplos de instrucciones redujeron la perdida en esa tarea (el dato aparece truncado en la model card).

## Casos de uso

- Docencia universitaria y reproduccion de entrenamientos: el codigo JAX/Flax publico permite reproducir o adaptar el entrenamiento en un cluster modesto y comprobar de forma practica el coste de entrenar un modelo de ~1B con ~10.000 millones de tokens.
- Investigacion en leyes de escalado: el resultado final (perdida 2,3796 frente a 2,4051 predicha) sirve como punto de calibracion para validar formulas de escalado ajustadas con modelos de 50 a 350 millones de parametros.
- Estudio de contaminacion de benchmarks: el modelo viene acompanado de un analisis de solapamiento de secuencias de 13 tokens con el corpus; puede usarse para experimentos de deteccion y cuantificacion de fugas en evaluaciones.
- Base para ajuste fino de instrucciones o de dominio: al ser un modelo base con licencia Apache 2.0 y checkpoint de paso 5.500 evaluado, es un punto de partida controlado para experimentos de SFT con conjuntos pequenos de ejemplos.
- Generacion de texto de relleno o demostraciones en aplicaciones de教学的 de PLN: continuar prefijos cortos (hasta 2.048 tokens) para ilustrar el comportamiento de un modelo base frente a modelos ajustados.
- Visualizacion y analisis de checkpoints: el espacio de Hugging Face incluye un visualizador 3D que muestra los pesos en cada checkpoint guardado, util para enseñar como evolucionan los pesos durante el preentrenamiento.
- Experimentos de puntuacion de continuaciones (cloze scoring): uso del modelo para puntuar completaciones en flujos de evaluacion con lm-evaluation-harness mediante el adaptador publicado.

## Benchmarks y rendimiento

Evaluacion zero-shot con lm-evaluation-harness 0.4.13 en el checkpoint del paso 5.500 de 9.536 (5.770 millones de 10.000 millones de tokens), contexto de 2.048 tokens, pesos en float32, formato cloze (cada opcion puntuada como continuacion de la pregunta) y split completo de cada benchmark:

| Benchmark | Metrica | Preguntas | Resultado en paso 5.500 (%) |
|---|---|---|---|
| ARC-Easy | accuracy | 2.376 | 61,5 |
| ARC-Challenge | accuracy normalizada por longitud | 1.172 | 29,4 |
| PIQA | accuracy | 1.838 | 67,6 |
| SciQ | accuracy | 1.000 | 81,9 |
| WinoGrande | accuracy | 1.267 | 53,8 |
| LAMBADA | accuracy | 5.153 | 36,8 |

Otros datos comunicados:

- IFEval (strict accuracy, decoding greedy): 18,7% de los 541 prompts cumplen todas las instrucciones.
- Perdida final en el split reservado: 2,3796 nats por token (perplejidad 10,80).
- Formato con letras A-D y puntuando solo la letra: el modelo responde "C" en el 86% de las preguntas de MMLU, por lo que las puntuaciones en formato con letras no son informativas.
- Solapamiento con el corpus de entrenamiento (secuencias de 13 tokens): 24,7% de las preguntas de SciQ, 2,0% de MMLU y menos del 1% en el resto de benchmarks; la puntuacion de SciQ puede estar inflada.

Nota de trazabilidad: los datos de solapamiento corresponden a un corpus de 26.700 millones de tokens del que se usaron 10.000 millones, por lo que son cotas superiores. No se han publicado resultados comparativos con modelos similares en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: alrededor de 2,3 GB de pesos mas cache KV y activaciones; con contexto de 2.048 tokens y GQA deberia caber comodamente en GPUs de 8 GB.
- GPU recomendadas: el entrenamiento uso 8 x NVIDIA A100 80 GB; para inferencia bastan GPU consumer como RTX 3060/4070 o superiores. Cualquier GPU con al menos 8 GB de memoria es suficiente en bfloat16.
- Cabe en GPU consumer: si, incluidas tarjetas de gama media con 8 GB o mas (en fp32 completo, el doble, ~4,6 GB de pesos).
- Opciones de despliegue: compatible con `transformers` (clase `LlamaForCausalLM`), con `text-generation-inference` segun las etiquetas del repositorio y con endpoints compatibles; no se documentan conversiones a GGUF, vLLM ni Ollama en la informacion disponible.
- Latencia y throughput estimados: no disponibles. No se han publicado mediciones.
- Nota de carga: los pesos estan en 16 bits (2,3 GB); en GPU usar `dtype=torch.bfloat16` (o `torch_dtype` en transformers anteriores a 4.56).
- Almacenamiento: repositorio de 2,4 GB.

## Comparativa con modelos similares

La informacion proporcionada no incluye resultados comparativos frente a otros modelos de tamano similar. Tabla con los datos disponibles y huecos explicitos:

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GW-1B-Base | 1.151,1 M | 2.048 tokens | ARC-Easy 61,5; PIQA 67,6; SciQ 81,9; WinoGrande 53,8; LAMBADA 36,8 (cloze, paso 5.500) | Apache 2.0 | Hugging Face (safetensors, bfloat16) |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Modelo base sin ajuste de instrucciones ni de seguridad: no sigue instrucciones ni mantiene conversaciones; no debe exponerse directamente a usuarios finales.
- Entrenado solo con texto web educativo en ingles; escribe texto fluido que puede ser falso, estar desactualizado o presentar sesgos.
- El formato de eleccion multiple con letras A-D no funciona: el modelo colapsa a una letra preferida ("C" en el 86% de MMLU). Cualquier evaluacion o uso debe hacerse en formato cloze puntuando continuaciones.
- Riesgo de alucinacion elevado por tratarse de un modelo base de 1,15B parametros con ~10.000 millones de tokens vistos.
- Contaminacion probable de evaluacion: hasta el 24,7% de las preguntas de SciQ solapan con el corpus de entrenamiento, por lo que su puntuacion puede estar inflada.
- Ventana de contexto limitada a 2.048 tokens, insuficiente para documentos largos o conversaciones extensas.
- Solo ingles; no hay soporte multilingue documentado.
- Los campos de entrenamiento sobre seleccion/filtrado del dataset y sobre el optimizador estan sin completar en la model card, lo que limita la reproducibilidad exacta.
- Los resultados de benchmarks corresponden al paso 5.500 y no al checkpoint final del entrenamiento.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo no ha pasado ninguna evaluacion de seguridad; el propio autor lo destina a investigacion y docencia.
- Detalle tecnico del tokenizador: no anade token de inicio de texto y `tokenizer.model` y `tokenizer.json` difieren en textos que comienzan por espacio; usar el formato consistente con el entrenamiento (documentos separados por `</s>`).
- En la prueba de fine-tuning con 10.156 ejemplos de instrucciones la informacion de la model card aparece truncada, por lo que no se puede verificar el efecto completo del ajuste.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/GW1B/GW-1B-Base
- Visualizador 3D del entrenamiento: https://huggingface.co/spaces/GW1B/GW-1B-live
- Codigo JAX/Flax de entrenamiento: https://github.com/vorhersager/gw1b-f2026
- Adaptador de evaluacion lm-evaluation-harness: https://github.com/vorhersager/gw1b-f2026/blob/main/gw1b/lm_eval_adapter.py
- Dataset FineWeb-Edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- lm-evaluation-harness: https://github.com/EleutherAI/lm-evaluation-harness
