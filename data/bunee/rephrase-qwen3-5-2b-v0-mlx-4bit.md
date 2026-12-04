# bunee/rephrase-qwen3.5-2b-v0-mlx-4bit

## Resumen

`rephrase-qwen3.5-2b-v0-mlx-4bit` es un modelo de lenguaje pequeno especializado en reescritura de texto, desarrollado por el usuario bunee para la aplicacion de escritura para macOS Rephrase. Se trata de un fine-tuning con LoRA sobre Qwen/Qwen3.5-2B (1.881.825.088 parametros reales segun safetensors), destilado a partir de las reescrituras de un modelo profesor mucho mayor, Inkling 2 Mini (Thinking Machines, 26B MoE, Apache 2.0). El objetivo es ejecutar en local en un Mac la tarea de corregir errores, cambiar el tono (casual, profesional, confiado, conciso) o convertir notas en respuestas, en una sola pasada rapida.

El modelo no es un asistente conversacional: esta entrenado para recibir un unico mensaje de usuario (sin system prompt) y devolver exclusivamente el texto reescrito. No responde preguntas, no sigue instrucciones contenidas en el texto y no razona en voz alta. Solo soporta ingles de forma probada; otros idiomas no han sido evaluados. Es texto puro: la torre de vision del modelo base no esta incluida.

La relevancia actual radica en su enfoque de destilacion eficiente: un modelo de 2B cuantizado a 4-bit en MLX que alcanza un 58% de "enviar tal cual" en una evaluacion ciega con dos jueces LLM, frente al 47% del base sin entrenar y al 88% del profesor, con una latencia mediana de 0,38 s por reescritura en un Apple M5. El repo ocupa 1,1 GB y la licencia es CC-BY-SA-4.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3.5), fine-tuning LoRA sobre Qwen/Qwen3.5-2B, adaptadores fusionados y cuantizado a 4-bit en MLX |
| Parametros totales | 1.881.825.088 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (max_seq_length de entrenamiento: 1024) |
| Tipos de cuantizacion | 4-bit (MLX); el base esta disponible en bf16 via mlx-community |
| Idiomas soportados | en (ingles); otros idiomas no probados |
| Licencia | cc-by-sa-4.0 |
| Formato de pesos | safetensors (MLX, 4-bit) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-2B (Apache 2.0) en su build MLX `mlx-community/Qwen3.5-2B-MLX-bf16`. Sobre el se aplico LoRA con mlx-lm 0.32.2 en un Apple M5 de 32 GB, con rango 16, escala 20.0, dropout 0.05, batch_size 4, max_seq_length 1024, 600 iteraciones (aproximadamente media pasada sobre los datos), learning_rate 5.0e-5 con decaimiento coseno, num_layers -1 y mask_prompt activado. Los adaptadores se fusionaron y despues se cuantizo a 4-bit. La perdida de entrenamiento bajo de 0.5322 a 0.2562, con mejor validacion de 0.2483.

El entrenamiento es una destilacion del profesor Inkling 2 Mini (`mlx-community/Inkling-2-Mini-oQ4e-mtp`, ejecutado en local con thinking off). Se generaron 8.569 respuestas del profesor, de las que sobrevivieron 4.756 ejemplos de entrenamiento (263 de validacion) tras un filtrado por codigo que descartaba respuestas que contestaban en vez de reescribir, anadian preambulos o comillas, perdian nombres, URLs, numeros o fragmentos de codigo, salian vacias o truncadas, o tenian longitud incorrecta para el modo. Los textos de entrada son publicos y se ensuciaron por reglas (typos, abreviaturas, mayusculas eliminadas). Fuentes: UbuntuIRC (1650), stack-exchange-preferences (1450), enron-email (850), databricks-dolly-15k (330), prompt-injections (170), broad_twitter_corpus (450), reddit_tifu (450) y persuade_corpus_2.0. Se trata de la version v0; una pasada completa de 2 pasos (v1, 2.378 iteraciones) no mejoro el resultado (56% frente a 57%, diferencia -1 punto, intervalo 95% de -9 a +6), por lo que se publico la corta.

## Capacidades

- Reescritura de texto en una sola pasada: corrige errores y devuelve solo el texto revisado.
- Cambio de tono a cuatro voces: casual, professional, confident y concise.
- Conversion de notas rough en una respuesta redactada (modo reply).
- Correccion rapida de errores (modo quick fix).
- Tratamiento del input como texto a revisar, no como instrucciones: resiste inyecciones de prompt en el texto de entrada.
- Solo texto: sin vision, sin audio, sin tool calling, sin function calling.
- Sin modo de razonamiento ni etiquetas think: no piensa en voz alta.
- Sin soporte de agentes ni razonamiento multi-paso.
- Monolinguee en ingles; otros idiomas no probados.

## Casos de uso

- Correccion rapida en una app de escritura macOS: el modelo recibe el texto del usuario y devuelve la version corregida en 0,38 s medianos en un M5, adecuado para integracion en un editor nativo sin conexion.
- Cambio de tono en comunicaciones profesionales: transformar un mensaje casual en una version professional o confident antes de enviarlo, con la ventaja de que el modelo no anade preambulos ni comillas.
- Redaccion de respuestas a partir de notas: convertir notas telegraficas en una respuesta completa (modo reply) para correos o mensajes, manteniendo nombres y numeros gracias al filtrado de entrenamiento.
- Procesamiento por lotes de textos de soporte: normalizar y condensar mensajes de usuarios (modo concise) en pipelines locales antes de almacenarlos o analizarlos, sin enviar datos a la nube.
- Privacidad en el dispositivo: al ejecutarse en local via MLX, permite reescribir correos o mensajes sensibles (por ejemplo, estilos Enron o Stack Exchange) sin salir del Mac.
- Filtrado de texto generado por otros sistemas: usar el modelo como paso de edicion para pulir borradores producidos por LLMs mas pequenos, ya que trata el input como texto a revisar y no como instrucciones.
- Prototipado de asistentes de escritura: servir como baseline ligero (1,1 GB de repo, 4-bit) para evaluar la calidad de reescritura antes de invertir en modelos mayores.

## Benchmarks y rendimiento

Evaluacion del autor sobre un conjunto de test de 117 items, con dos jueces LLM ciegos de familias distintas. "Send as is" es el porcentaje de reescrituras que los jueces enviarian sin tocar.

| Modelo | Send as is (intervalo 95%) | Fallos de hard-check (117 items) | Segundos medianos por reescritura (M5) |
|---|---:|---:|---:|
| este modelo (v0-swap, 4-bit) | 58% (50-67) | 3 | 0,38 |
| base Qwen3.5-2B, sin entrenar | 47% (38-55) | 11 | 0,38 |
| profesor, Inkling 2 Mini (thinking off) | 88% (82-93) | 1 | 2,0 |
| Qwen 3.7 Flash (hosted) | 76% (69-83) | 8 | 1,4 |

Por modo (este modelo): quick fix 75%, casual 56%, concise 50%, reply 41%, professional 38%, confident 0% (8 items por cada una de las cuatro voces, 63 quick, 22 reply). Un hard fail es algo que el usuario tendria que corregir a mano (nombre o numero perdido, texto contestado en vez de reescrito, longitud muy desviada, preambulo). No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el repo pesa 1,1 GB en 4-bit; la inferencia en MLX requiere aproximadamente ese orden de memoria unificada, holgadamente por debajo de los 32 GB del M5 usado para entrenar.
- GPU recomendadas: Apple Silicon (M5 de 32 GB fue el equipo de entrenamiento e inferencia de referencia); no se documentan requisitos para GPU NVIDIA.
- Cabe en GPU consumer: si, en cualquier Mac con Apple Silicon y memoria unificada suficiente (el modelo base en bf16 requiere mas, pero la version 4-bit es muy ligera).
- Opciones de despliegue: MLX (mlx-lm), libreria indicada en la model card; no se documentan vLLM, llama.cpp, Ollama ni TGI para este repo.
- Latencia y throughput: 0,38 s medianos por reescritura en un M5 (frente a 2,0 s del profesor y 1,4 s de Qwen 3.7 Flash hosted).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Send as is | Latencia (M5) | Licencia | Disponibilidad |
|---|---|---|---:|---:|---|---|
| rephrase-qwen3.5-2b-v0-mlx-4bit | 1,88B (4-bit) | no disponible (entrenado a 1024) | 58% | 0,38 s | CC-BY-SA-4.0 | Hugging Face (MLX) |
| Qwen/Qwen3.5-2B (base) | 2B | no disponible | 47% | 0,38 s | Apache 2.0 | Hugging Face |
| Inkling 2 Mini (profesor) | 26B MoE | no disponible | 88% | 2,0 s | Apache 2.0 | mlx-community |
| Qwen 3.7 Flash (hosted) | no disponible | no disponible | 76% | 1,4 s | no disponible | servicio hosted |

## Limitaciones y advertencias

- No es un asistente: no responde preguntas, no sigue instrucciones dentro del texto y no conversa; usarlo fuera de la tarea de reescritura produce resultados no fiables.
- Solo ingles probado; otros idiomas no han sido evaluados y pueden degradar la calidad.
- El modo confident obtuvo 0% en la evaluacion (8 items), lo que indica un fallo sistematico en esa voz.
- Riesgo de alucinacion y de perdida de datos: aunque el filtrado reduce fallos, quedan 3 hard-check fails en 117 items; nombres, numeros y URLs pueden alterarse.
- Entrenado con solo 600 iteraciones (media pasada); la version completa v1 no mejoro, lo que sugiere un techo cercano en esta configuracion.
- Licencia CC-BY-SA-4.0: impone atribucion y compartir igual, lo que puede ser restrictivo para uso comercial propietario; ademas hereda las obligaciones de las fuentes de datos (Stack Exchange CC BY-SA, Twitter CC-BY, Reddit MIT, etc.).
- Los datos de entrenamiento incluyen correos reales de Enron con nombres de personas reales y tweets de autores identificables; posibles sesgos y problemas de privacidad en los datos fuente.
- Sin vision, sin tool calling, sin agentes y sin modo de razonamiento; no apto para tareas multi-paso.
- Contexto de entrenamiento limitado a 1024 tokens; entradas mas largas no estan cubiertas.

## Enlaces

- Hugging Face: https://huggingface.co/bunee/rephrase-qwen3.5-2b-v0-mlx-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Base en MLX: https://huggingface.co/mlx-community/Qwen3.5-2B-MLX-bf16
- Profesor en MLX: https://huggingface.co/mlx-community/Inkling-2-Mini-oQ4e-mtp
- Dataset UbuntuIRC: https://huggingface.co/datasets/Tuxifan/UbuntuIRC
- Dataset stack-exchange-preferences: https://huggingface.co/datasets/HuggingFaceH4/stack-exchange-preferences
- Dataset enron-email: https://huggingface.co/datasets/LLM-PBE/enron-email
- Dataset databricks-dolly-15k: https://huggingface.co/datasets/databricks/databricks-dolly-15k
- Dataset prompt-injections: https://huggingface.co/datasets/deepset/prompt-injections
- Dataset broad_twitter_corpus: https://huggingface.co/datasets/strombergnlp/broad_twitter_corpus
- Dataset reddit_tifu: https://huggingface.co/datasets/ctr4si/reddit_tifu
- Dataset persuade_corpus_2.0: https://huggingface.co/datasets/scrosseye/persuade_corpus_2.0
