# lthigh/Tilia-Bractea-3M

## Resumen

Tilia Bractea-3M es un modelo de lenguaje base de 2.821.056 parametros (con embeddings atados) entrenado desde cero por LT Services. Se presenta como el miembro mas pequeno de la familia Tilia, cuyo objetivo declarado es explorar hasta donde pueden llegar unos pocos millones de parametros. No es un modelo derivado ni destilado de otro: el autor indica explicitamente que el preentrenamiento parte de pesos aleatorios, con tokenizador tambien entrenado desde cero.

Arquitectonicamente sigue el diseno de Qwen3 en configuracion reducida: decoder-only con 9 capas, anchura de 128, FFN de 384, atencion GQA con 4 cabezas de consulta y 2 de clave-valor, QK-norm, RoPE y activacion SwiGLU. La longitud de contexto es de 1.024 tokens y el tokenizador es un BPE a nivel de byte con 8.192 entradas de vocabulario.

Su relevancia es fundamentalmente experimental y educativa: sirve como referencia de escala minima para estudiar dinamicas de entrenamiento (optimizador Muon, schedule warmup-stable-decay), para reproducir pipelines de preentrenamiento completos con recursos minimos y como linea base de juguete en evaluaciones. No esta pensado para uso en produccion: es un modelo base sin ajuste por instrucciones ni alineamiento de seguridad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decoder-only transformer, layout Qwen3 (GQA, QK-norm, RoPE, SwiGLU) |
| Parametros totales | 2.821.056 (embeddings atados) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 1.024 tokens |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; el autor indica almacenamiento en fp32 con entrenamiento en fp16 de precision mixta) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |
| Capas / anchura / FFN | 9 / 128 / 384 |
| Cabezas | 4 de consulta, 2 de clave-valor |
| Tokenizador | BPE a nivel de byte, 8.192 tokens, entrenado desde cero |
| Tokens de entrenamiento | 2.870 millones (2,87 B) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de 9 capas con anchura oculta de 128 y capa feed-forward de 384, siguiendo el esquema de Qwen3 en miniatura: atencion con grouped-query attention (4 cabezas de consulta frente a 2 de clave-valor), normalizacion QK, embeddings rotatorios (RoPE) y SwiGLU en la FFN. Los embeddings de entrada y la cabeza de salida estan atados, lo que explica el recuento total de 2,82 M de parametros. El contexto maximo es de 1.024 tokens.

El entrenamiento uso precision mixta fp16 con pesos almacenados en fp32 y un total de 2,87 mil millones de tokens, una ratio de aproximadamente 1.000 tokens por parametro. La optimizacion combina Muon para las matrices y AdamW para el resto de parametros, con un schedule warmup-stable-decay en el que el 27% final de los pasos aplica una decaimiento lineal sobre una porcion reservada de los datos. El corpus combina ClimbMix (mezcla web inglesa de alta calidad agrupada por clusters de NVIDIA), conjuntos educativos filtrados en ingles (FineWeb-Edu, DCLM-Edu, FineWeb-HQ, Cosmopedia v2 y similares) y aritmetica sintetica generada localmente. No se menciona RLHF, DPO ni ninguna fase de ajuste posterior al preentrenamiento.

## Capacidades

- Generacion de texto autoregresiva en ingles a partir de un prompt; el autor advierte que el texto resulta fluido en apariencia pero a menudo incorrecto.
- Razonamiento aritmetico basico, reforzado por el uso de aritmetica sintetica en el corpus de entrenamiento (evaluado con ArithMark-2 y ArithMark-3).
- Continuacion de texto y modelado de lenguaje general sobre dominio web y educativo en ingles.
- No dispone de soporte de tool calling ni function calling.
- No dispone de capacidades de agente ni de razonamiento multi-paso estructurado.
- Multilingue: no; solo ingles.
- Sin modo de razonamiento explicito, sin vision ni audio.
- Al ser un modelo base, no responde a instrucciones de forma fiable ni incorpora formato de chat.

## Casos de uso

- Linea base de investigacion en scaling laws: permite entrenar y evaluar variantes de arquitectura a escala minima con coste despreciable, comparando curvas de perdida frente a configuraciones de 1 M a 10 M de parametros.
- Reproduccion de pipelines de preentrenamiento: sirve para validar de extremo a extremo la cadena de datos (ClimbMix, FineWeb-Edu, DCLM-Edu), tokenizacion y schedule de optimizacion antes de escalar a modelos mayores.
- Docencia y divulgacion: su tamano permite ejecutar el entrenamiento y la inferencia completos en una sola GPU de consumo, lo que lo hace util para explicar transformer decoder-only, GQA y Muon en cursos practicos.
- Pruebas de infraestructura de serving: con 2,82 M de parametros es un candidato para validar despliegues con transformers, text-generation-inference o endpoints compatibles sin consumir recursos de GPU relevantes.
- Estudio de tokenizadores: al incluir un BPE de 8.192 tokens entrenado desde cero, permite analizar el impacto del vocabulario en la calidad de la generacion a escalas muy reducidas.
- Evaluacion de arneses de benchmark: util para comprobar la integracion de lm-evaluation-harness 0.4.12 y de los scripts de ArithMark en un modelo de referencia rapido y determinista en coste.
- Generacion de texto de relleno en pruebas de interfaz: para validar componentes de UI o pipelines de postprocesado que necesitan salida de un modelo de lenguaje real sin requisitos de calidad.

## Benchmarks y rendimiento

Resultados zero-shot de lm-evaluation-harness 0.4.12 con metrica `acc_norm`, segun la model card:

| Benchmark | Resultado |
|---|---|
| HellaSwag | 26,60 |
| ARC-Easy | 31,36 |
| ARC-Challenge | 22,18 |
| PIQA | 54,62 |
| ArithMark-3 | 30,70 |
| ArithMark-2 | 29,16 |

No se han publicado comparaciones con otros modelos en la informacion disponible. A titulo orientativo, los valores de ARC-Challenge y HellaSwag estan proximos al azar para tareas de eleccion multiple de cuatro opciones (25%), lo que es coherente con la escala del modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (unos 11 MB de pesos) mas el coste del contexto y del runtime de PyTorch; cabe holgadamente en cualquier GPU con 4 GB o mas.
- GPU recomendadas: ninguna en particular; funciona en CPU y en cualquier GPU de consumo (GTX 1650, RTX 3060, RTX 4090, A100, H100). El cuello de botella es el overhead del framework, no el modelo.
- Cabe en GPU de consumo: si, en todas las actuales, e incluso en entornos integrados.
- Opciones de despliegue: transformers (via `AutoModelForCausalLM`), text-generation-inference (el repo incluye la etiqueta correspondiente) y endpoints compatibles. No se documenta soporte de GGUF ni de llama.cpp u Ollama en la informacion disponible.
- Latencia y throughput: no disponibles. Con 2,82 M de parametros y contexto de 1.024 tokens, la latencia estara dominada por el overhead de Python y del runtime de inferencia mas que por el computo del modelo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Tilia Bractea-3M | 2,82 M | 1.024 | Apache 2.0 | Entrenado desde cero, solo ingles, base |
| SmolLM-135M (HuggingFace) | 135 M | 2.048 | Apache 2.0 | ~48 veces mas grande; mismo nicho de modelos pequenos entrenados desde cero |
| Pythia-14M (EleutherAI) | 14 M | 2.048 | Apache 2.0 | Suite de investigacion con checkpoints intermedios; ~5 veces mas grande |
| TinyStories-1M (Microsoft) | ~1 M | 512 | MIT (repositorio) | Entrenado sobre corpus sintetico de cuentos; no comparable en dominio general |

No se han publicado resultados de benchmarks comparativos en la informacion disponible; la comparativa se limita a escala, contexto y licencia.

## Limitaciones y advertencias

- Es un modelo base sin ajuste por instrucciones ni alineamiento de seguridad: no sigue instrucciones de forma fiable y puede generar contenido inapropiado.
- El propio autor advierte que a esta escala produce texto fluido en apariencia pero a menudo incorrecto; el riesgo de alucinacion es alto por construccion.
- Contexto muy limitado (1.024 tokens), insuficiente para documentos largos o conversaciones multi-turno extensas.
- Solo ingles; no hay capacidades multilingues declaradas.
- Los resultados en HellaSwag y ARC-Challenge estan proximos al azar, lo que refleja una comprension semantica muy limitada.
- Sesgos: no se documenta ninguna evaluacion de sesgos; al entrenarse sobre web filtrada en ingles, es esperable que herede sesgos de ese corpus, aunque a esta escala el efecto es dificil de caracterizar.
- Licencia Apache 2.0, que permite uso comercial; no obstante, la calidad del modelo hace inviable su uso en produccion real.
- Sin garantias de soporte ni mantenimiento: el repositorio tiene cero descargas y cero likes en el momento de la consulta, y el tamano del repo figura como 0.0 GB.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/lthigh/Tilia-Bractea-3M
- Dataset ArithMark-3.0: https://huggingface.co/datasets/AxiomicLabs/Arithmark-3.0
- Dataset ArithMark-2.0: https://huggingface.co/datasets/AxiomicLabs/Arithmark-2.0
- Dataset nvidia/Nemotron-ClimbMix: https://huggingface.co/datasets/nvidia/Nemotron-ClimbMix
- Dataset HuggingFaceFW/fineweb-edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Dataset HuggingFaceTB/dclm-edu: https://huggingface.co/datasets/HuggingFaceTB/dclm-edu
- Dataset epfml/FineWeb-HQ: https://huggingface.co/datasets/epfml/FineWeb-HQ
- Dataset HuggingFaceTB/smollm-corpus: https://huggingface.co/datasets/HuggingFaceTB/smollm-corpus
