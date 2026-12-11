# gabrielfior/Ministral-3-8B-Reasoning-Concise

## Resumen
Ministral 3 8B Reasoning Concise es un ajuste fino (fine-tune) del modelo mistralai/Ministral-3-8B-Reasoning-2512, desarrollado por gabrielfior para la competicion White Circle Halo (pista `ft-mistral`) y entrenado con el framework Halo. El problema que aborda es concreto: el modelo base tiende a seguir razonando incluso despues de haber alcanzado la respuesta correcta, lo que infla el coste de inferencia y provoca cortes por limite de contexto. Este ajuste consigue respuestas iguales o mejores con una reduccion drastica de los tokens de razonamiento, sin instrucciones explicitas de brevedad.

El modelo mantiene la arquitectura y el tokenizador del base (familia Mistral 3, pipeline image-text-to-text), con 8.918.026.240 parametros reales en safetensors y una ventana de contexto de 16.384 tokens segun la evaluacion publicada. La innovacion no esta en la arquitectura sino en el procedimiento de entrenamiento: autodestilacion en linea (SDPG) seguida de DPO sobre pares verificados, con preferencia por la respuesta correcta mas corta.

Es relevante porque demuestra que es posible recortar el "sobre-razonamiento" de un modelo de razonamiento sin sacrificar precision, algo directamente aplicable a despliegues en produccion donde la latencia y el coste por token importan. La licencia Apache-2.0 facilita su adopcion comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Mistral 3; pipeline image-text-to-text) |
| Parametros totales | 8.918.026.240 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 16.384 tokens (contexto usado en la evaluacion) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; cuantizaciones GGUF no listadas) |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |
| Modelo base | mistralai/Ministral-3-8B-Reasoning-2512 |
| Tamano del repositorio | 17,9 GB |
| Libreria | transformers |
| Metodo de ajuste | LoRA (rango 64) sobre proyecciones de atencion, fusionada tras cada etapa |

## Arquitectura y entrenamiento
El modelo hereda la arquitectura del base Mistral 3 8B, un transformer con soporte de entrada imagen-texto segun el pipeline declarado. El ajuste se aplico exclusivamente mediante LoRA de rango 64 sobre las proyecciones de atencion del modelo de lenguaje, fusionada despues de cada etapa, de modo que los pesos finales son densos y compatibles con el mismo chat template y esquema de muestreo del base (temperatura 0,7, top-p 0,95).

El entrenamiento replica las dos etapas de la receta publicada de Caveling 2 Mini, reimplementadas sobre Halo. La primera es autodestilacion en linea (SDPG en linea, con 4x H200): el modelo genera su propio razonamiento sobre 7.981 prompts faciles y medios (MATH niveles 1 a 4, GSM8K, seguimiento de instrucciones y ARC) y cada token se atrae hacia la distribucion del mismo modelo cuando recibe la instruccion "think efficiently", con un anclaje KL al modelo base. Se publica el checkpoint 10, ya que ejecuciones mas largas acortaban el razonamiento por debajo del punto en que la precision se mantiene. La segunda etapa es DPO sobre pares verificados (1x H200): el modelo de la etapa 1 respondio cuatro veces a cada prompt calificable, y los 2.616 prompts con dos o mas respuestas correctas generan pares donde se prefiere la respuesta correcta mas corta frente a la mas larga, de forma que el par ensena longitud y nunca correccion. Una epoca a 1e-6; se publica el checkpoint 80. Todo el texto de entrenamiento fue generado por el propio modelo.

## Capacidades
- Generacion de texto y razonamiento matematico con modo de razonamiento explicito delimitado por etiquetas think (formato `[THINK]...[/THINK]`).
- Razonamiento conciso: produce cadenas de razonamiento mucho mas cortas que el base manteniendo o mejorando la precision.
- Seguimiento de instrucciones a nivel de prompt (evaluado con IFEval en modo strict).
- Conocimiento de opcion multiple (evaluado con MMLU-Pro).
- Resolucion de problemas de aritmetica y matematicas de nivel escolar y competicion (GSM8K, MATH).
- Soporte de entrada imagen-texto segun el pipeline declarado del modelo base.
- Compatibilidad con el chat template y el esquema de muestreo del base.
- Capacidades multilingues: limitadas al ingles segun la model card.
- Tool calling y function calling: no evaluados (la model card indica que no se probaron).

## Casos de uso
- Razonamiento matematico en produccion con coste controlado: el modelo resuelve problemas de MATH y GSM8K con una media de 966 y 222 tokens de razonamiento respectivamente, frente a 2.793 y 1.705 del base, lo que reduce directamente el coste por consulta en APIs de tutoria o correccion automatica.
- Pipelines de evaluacion y benchmark internos: sirve como referencia de "razonamiento eficiente" al comparar modelos, ya que su comportamiento de brevedad esta aprendido y no impuesto por prompt.
- Generacion de soluciones paso a paso para plataformas educativas: la reduccion de respuestas truncadas por limite de contexto (del 11,3% del base al 4,4% en MATH) disminuye los fallos en enunciados largos.
- Asistentes de resolucion de problemas con ventana de 16.384 tokens: adecuado para conversaciones donde el razonamiento intermedio no necesita ser extenso y se prioriza la respuesta final.
- Clasificacion y respuesta a preguntas de opcion multiple: con precision de 0,686 en MMLU-Pro y cadenas de razonamiento de 2.125 tokens, encaja en tareas de evaluacion de conocimiento con presupuesto de tokens acotado.
- Fine-tuning posterior como punto de partida: al estar bajo Apache-2.0 y compartir arquitectura y template con el base, puede servir de base para ajustes especificos de dominio con menor coste de inferencia.
- Procesamiento de entradas con imagen: al heredar el pipeline image-text-to-text del base, puede emplearse en tareas multimodales, aunque el ajuste se valido solo en texto.

## Benchmarks y rendimiento
Resultados publicados por el autor sobre conjuntos de test reservados (971 problemas de MATH y 1.068 de GSM8K), una muestra por problema a temperatura 0,7 y top-p 0,95, semillas 0, 1 y 2, contexto de 16.384 tokens en una H200. La metrica "reasoning" cuenta los tokens antes de la etiqueta de cierre de razonamiento, sobre los 1.537 problemas que el base resolvio en las tres semillas.

| Modelo | Precision MATH | Razonamiento MATH (tokens) | Precision GSM8K | Razonamiento GSM8K (tokens) |
|---|---|---|---|---|
| Base | 0,812 | 2.793 | 0,859 | 1.705 |
| Base con instruccion de pensar eficientemente | 0,828 | 1.947 | 0,870 | 1.231 |
| Este modelo | 0,862 | 966 | 0,903 | 222 |

Comprobacion general (semilla 0, una muestra por item):

| Benchmark | Base | Este modelo |
|---|---|---|
| IFEval (prompt-level strict accuracy) | 0,706 | 0,775 |
| MMLU-Pro (1.000 preguntas) | 0,671 | 0,686 |
| Tokens de razonamiento en IFEval | 1.941 | 852 |
| Tokens de razonamiento en MMLU-Pro | 4.446 | 2.125 |

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible de forma oficial; con 8.918.026.240 parametros, en FP16 se requieren aproximadamente 17,8 GB solo para pesos, mas overhead de KV cache y activaciones.
- En cuantizacion de 8 bits cabria en GPUs de 24 GB; en 4 bits, en GPUs de 16 GB, aunque el autor no publica cuantizaciones ni cifras de VRAM.
- GPU recomendadas: el autor evaluo en H200; por tamano, A100 40/80 GB y H100 son opciones holgadas. En consumer, RTX 4090 (24 GB) en FP16 es ajustado y probablemente requiera cuantizacion.
- Opciones de despliegue: vLLM, con el comando publicado `vllm serve gabrielfior/Ministral-3-8B-Reasoning-Concise --tokenizer-mode hf --config-format hf --load-format hf`. Compatible con transformers. No se documentan opciones llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; la reduccion de tokens de razonamiento (de 2.793 a 966 en MATH) implica menor tiempo de generacion por consulta, pero no se publican cifras absolutas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MATH | GSM8K | Licencia |
|---|---|---|---|---|---|
| Este modelo (Ministral 3 8B Reasoning Concise) | 8,9 B | 16.384 | 0,862 | 0,903 | Apache-2.0 |
| Ministral-3-8B-Reasoning-2512 (base) | no disponible | no disponible | 0,812 | 0,859 | Apache-2.0 |
| Base con instruccion de pensar eficientemente | no disponible | no disponible | 0,828 | 0,870 | Apache-2.0 |

No se dispone de datos publicados en la informacion proporcionada para comparar con otras alternativas de la misma categoria (por ejemplo, otros modelos de razonamiento de ~8B); esos datos figuran como no disponibles.

## Limitaciones y advertencias
- Evaluado unicamente en matematicas, seguimiento de instrucciones y conocimiento de opcion multiple; el uso de herramientas y las tareas de contexto largo no se probaron.
- La seleccion de checkpoints uso MATH-500 y 250 problemas de test de GSM8K, que quedan excluidos de los resultados presentados.
- Una sola ejecucion en H200 por semilla; la comprobacion general se hizo con una sola semilla, por lo que la significancia estadistica es limitada.
- Idioma: solo ingles declarado; el rendimiento en castellano no esta validado.
- Riesgo de alucinacion: no cuantificado en la model card; como modelo de razonamiento generativo, puede producir cadenas plausibles con conclusiones incorrectas.
- Sesgos conocidos: no documentados por el autor.
- El acortamiento excesivo del razonamiento puede degradar la precision en tareas fuera de la distribucion de entrenamiento; el autor indica que ejecuciones mas largas del primer paso acortaban el razonamiento por debajo del punto en que la precision se mantiene.
- Licencia Apache-2.0, igual que el modelo base, sin restricciones adicionales conocidas para uso comercial.
- El modelo tiene muy poca traccion (17 descargas, 0 likes en el momento de la consulta); no hay validacion independiente de los resultados.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/gabrielfior/Ministral-3-8B-Reasoning-Concise
- Modelo base: https://huggingface.co/mistralai/Ministral-3-8B-Reasoning-2512
- Dataset de entrenamiento: https://huggingface.co/datasets/gabrielfior/ministral3-concise-reasoning-train
- Dataset de evaluacion: https://huggingface.co/datasets/gabrielfior/ministral3-concise-reasoning-eval
- Framework Halo: https://github.com/whitecircle/halo
