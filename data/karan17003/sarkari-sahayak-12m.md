# Karan17003/sarkari-sahayak-12m

## Resumen

Sarkari Sahayak 12M es un modelo de lenguaje pequeno (SLM) de tipo decoder-only construido desde cero por el autor independiente Karan17003, disenado especificamente como asistente de preguntas y respuestas sobre planes y esquemas del Gobierno de Maharashtra. Con 12,01 millones de parametros, 6 capas, 6 cabezas de atencion y una ventana de contexto de solo 256 tokens, el modelo prioriza un consumo de recursos extremadamente bajo (menos de 100 MB de VRAM en inferencia) frente a cualquier otra consideracion de escala.

La relevancia del modelo es acotada pero clara: demuestra que es posible entrenar un SLM de dominio muy especifico con un vocabulario comprimido (3.287 tokens frente a los 50.257 de GPT-2) y weight tying completo entre embeddings y cabeza de clasificacion, obteniendo un checkpoint que cabe en una Raspberry Pi o en un movil. La model card reporta una perdida de validacion de 0,278 y una perplejidad de 1,32, cifras que solo tienen sentido en un corpus de entrenamiento muy cerrado y repetitivo.

No obstante, conviene ser prudente: el repositorio no contiene pesos en formato estandar (safetensors o GGUF) sino un unico checkpoint `sarkari_sahayak.pt`, no hay resultados de benchmarks publicos independientes y el F1 del 92,55 % que declara el autor mide solapamiento de palabras contra fuentes oficiales, no calidad de razonamiento. Se trata, por tanto, de una prueba de concepto de dominio, no de un modelo de proposito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal decoder-only custom |
| Parametros totales | 12.008.064 (12,01 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 256 tokens (`block_size`) |
| Tipos de cuantizacion | no disponible (checkpoint PyTorch en FP32; el autor no publica variantes cuantizadas) |
| Idiomas soportados | en (ingles; el dominio es administrativo de Maharashtra) |
| Licencia | MIT |
| Formato de pesos | `.pt` (checkpoint PyTorch con `state_dict` y mapeo de tokenizer) |

Otros datos tecnicos declarados: `n_layer` = 6, `n_head` = 6, dimension por cabeza = 64, `n_embd` = 384, vocabulario de 3.287 tokens, weight tying entre embedding y `lm_head`.

## Arquitectura y entrenamiento

El modelo sigue una arquitectura transformer causal clasica de tipo nanoGPT: seis bloques decoder con atencion multi-cabeza (6 cabezas de 64 dimensiones, 384 de embedding), sin mecanismos de atencion lineal, MoE ni capas hibridas. La innovacion principal es de eficiencia: el vocabulario se comprime dinamicamente desde los 50.257 tokens de GPT-2 hasta 3.287, lo que reduce drasticamente el coste de la capa de embedding y de la `lm_head`; ademas, se aplica weight tying completo entre ambas matrices. El resultado es un modelo de 12 M de parametros entrenable en CPU o en una GPU de consumo.

El entrenamiento se ha realizado sobre un corpus de documentos gubernamentales y esquemas regionales de Maharashtra, segun declara el autor, aunque no se especifica el numero de tokens, la composicion exacta del dataset ni si hubo fases de RLHF o DPO. Las cifras reportadas (perdida de entrenamiento 0,0294, perdida de validacion 0,278, perplejidad 1,3204) indican un ajuste muy fuerte sobre un corpus pequeno y homogeneo, lo que sugiere riesgo de sobreajuste y baja generalizacion fuera del dominio. El tokenizer se reconstruye en tiempo de inferencia mediante `tiktoken` (encoding GPT-2) y una tabla de mapeo `small_to_gpt2` incluida en el checkpoint.

## Capacidades

- Generacion de texto condicionada por prompt dentro del dominio de esquemas gubernamentales de Maharashtra.
- Respuesta a preguntas factuales sobre planes y ayudas administrativas (regional QA), segun la etiqueta `regional-qa` del repositorio.
- Generacion autoregresiva token a token con contexto maximo de 256 tokens.
- Inferencia en CPU, Raspberry Pi y sistemas edge con menos de 100 MB de VRAM.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta modo thinking ni etiquetas think.
- No se documenta vision, audio ni capacidades multimodales.
- Capacidad multilingue limitada al ingles segun la etiqueta `language: en`; no se declara soporte de marathi ni hindi.

## Casos de uso

- Demo educativa de SLM desde cero: util para cursos y talleres donde se quiera mostrar el ciclo completo (tokenizer, entrenamiento, checkpoint, inferencia) con un modelo que entrena y ejecuta en hardware modesto.
- Asistente offline en kiosco o dispositivo edge: al ocupar menos de 100 MB y funcionar en CPU, puede desplegarse en una Raspberry Pi para responder consultas frecuentes sobre esquemas locales sin conexion a internet.
- Base para fine-tuning de dominio: el checkpoint y el mapeo de tokenizer sirven como punto de partida para adaptar el modelo a otro conjunto cerrado de documentos administrativos (por ejemplo, otro estado o pais) con un corpus de decenas de miles de tokens.
- Prototipado rapido de pipelines de QA: permite validar la infraestructura de retrieval + generacion antes de invertir en un modelo mayor, gracias a su baja latencia y a la simplicidad del checkpoint.
- Investigacion sobre compresion de vocabulario: el modelo es un caso practico para estudiar el impacto de reducir el vocabulario de GPT-2 de 50k a 3.287 tokens en calidad y tamano del modelo.
- Filtro o clasificador ligero de consultas: reutilizando la cabeza de lenguaje para puntuar la probabilidad de respuestas candidatas en un sistema de FAQ gubernamental, aunque con la limitacion de los 256 tokens de contexto.
- Pruebas de concepto en entornos con restricciones de privacidad: al ejecutarse integramente en local, evita enviar consultas ciudadanas a servicios en la nube.

## Benchmarks y rendimiento

La model card no publica resultados sobre benchmarks estandar (MMLU, HumanEval, GSM8K, etc.). Solo se reportan metricas internas de entrenamiento y validacion:

| Metrica | Valor declarado |
|---|---|
| Perdida de entrenamiento (mejor) | 0,0294 |
| Perdida de validacion | 0,2780 |
| Perplejidad de validacion | 1,3204 |
| F1 generativo medio | 92,55 % (solapamiento a nivel de palabra contra fuentes oficiales) |
| Huella de VRAM en inferencia | < 100 MB |

No se han publicado resultados de benchmarks estandar en la informacion disponible. Las metricas anteriores no son comparables con MMLU, HumanEval ni GSM8K, y el F1 declarado mide solapamiento lexico, no correccion factual ni razonamiento.

## Requisitos de hardware

- VRAM estimada en inferencia: menos de 100 MB segun el autor; en FP32 los 12 M de parametros ocupan aproximadamente 48 MB, mas el estado del optimizador y el vocabulario mapeado.
- GPU recomendadas: cualquier GPU con CUDA, incluidas GTX 1050, RTX 3050 o superiores; el modelo no necesita GPU dedicada.
- Cabe holgadamente en cualquier GPU de consumo, en CPU moderna y en dispositivos tipo Raspberry Pi 4/5.
- Opciones de despliegue: el autor solo documenta inferencia con PyTorch y `tiktoken` cargando el checkpoint `.pt`. No hay soporte nativo para vLLM, llama.cpp, Ollama ni TGI, ya que no se publican pesos en safetensors ni GGUF.
- Latencia y throughput: no disponibles; por el tamano del modelo se espera latencia de milisegundos en CPU, pero no hay mediciones publicadas.
- Almacenamiento: el repositorio ocupa 0,0 GB segun Hugging Face, coherente con un checkpoint de decenas de MB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Sarkari Sahayak 12M | 12,01 M | 256 | MIT | `.pt` | SLM de dominio, sin benchmarks publicos |
| GPT-2 small | 124 M | 1.024 | MIT | safetensors, GGUF | Modelo generalista, 10x mas grande, soporte amplio en llama.cpp/Ollama |
| TinyLlama 1.1B | 1.100 M | 2.048 | Apache 2.0 | safetensors, GGUF | Casi 100x mas grande, mucho mas capable en tareas generales |
| DistilGPT-2 | 82 M | 1.024 | MIT | safetensors | Destilado de GPT-2, generalista, ampliamente soportado |

La comparacion es asimetrica: Sarkari Sahayak 12M no compite en capacidad general con ninguno de estos modelos, sino en coste de despliegue y especializacion. Frente a GPT-2 small o DistilGPT-2 pierde en generalidad y contexto, pero gana en tamano y en ajuste al dominio administrativo concreto para el que fue entrenado. No se dispone de comparaciones directas de rendimiento en benchmarks con alternativas de dominio similar.

## Limitaciones y advertencias

- Contexto muy limitado: 256 tokens impiden conversaciones multi-turno largas o documentos extensos; cada consulta debe caber practicamente en un parrafo.
- Sobreajuste probable: la perplejidad de validacion de 1,32 y la perdida de entrenamiento de 0,029 sugieren un corpus pequeno y muy repetitivo; la generalizacion fuera del dominio es dudosa.
- Riesgo alto de alucinacion fuera del dominio: al ser un modelo de 12 M entrenado sobre un corpus cerrado, puede generar texto plausible pero incorrecto sobre cualquier otro tema.
- Sesgos: no se documenta ninguna evaluacion de sesgos; el corpus de origen son documentos administrativos, con el sesgo de cobertura y redaccion que estos puedan tener.
- Idioma: solo se declara ingles; no hay evidencia de soporte de marathi, hindi ni otras lenguas regionales, a pesar de que el dominio es Maharashtra.
- Licencia MIT: permite uso comercial y modificacion, pero el autor no ofrece garantias sobre la exactitud de la informacion administrativa generada; no debe usarse como fuente oficial.
- Formato no estandar: no hay pesos en safetensors ni GGUF, lo que complica el despliegue en ecosistemas como llama.cpp, Ollama o vLLM.
- Sin benchmarks publicos independientes: las metricas reportadas son internas y el F1 mide solapamiento lexico, no correccion.
- Repositorio practicamente vacio en cuanto a actividad: 0 descargas y 0 likes en el momento de la consulta; no hay comunidad ni mantenimiento demostrado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Karan17003/sarkari-sahayak-12m
- Checkpoint de pesos: https://huggingface.co/Karan17003/sarkari-sahayak-12m/resolve/main/sarkari_sahayak.pt
- Perfil del autor: https://huggingface.co/Karan17003
- Repositorio de referencia de la arquitectura (nanoGPT): https://github.com/karpathy/nanoGPT
- Tokenizer empleado (tiktoken): https://github.com/openai/tiktoken
