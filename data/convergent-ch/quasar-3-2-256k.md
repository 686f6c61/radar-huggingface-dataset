# Convergent-ch/Quasar-3.2-256K

## Resumen

Quasar 3.2-256K es un modelo de lenguaje conversacional en ingles desarrollado por Convergent-ch, un experimento de chat entrenado desde cero con tan solo 254.400 parametros. Se presenta como uno de los modelos de chat mas pequenos existentes: su version GGUF ocupa 572 KB. Deriva del modelo base Pico-1 mediante un ajuste fino completo sobre el mix de datos conversacionales de la familia Quasar 3.2.

El modelo emplea una arquitectura decoder de estilo Llama con solo 3 capas, tamano oculto de 64, 2 cabezas de atencion y 2 cabezas KV, activacion SwiGLU de 128 y embeddings de entrada y salida compartidos. Su ventana de contexto es de 512 tokens y su vocabulario de 2.048 tokens, heredado de Pico-1.

Su relevancia no es practica sino demostrativa: sirve para estudiar los minimos tecnicos necesarios para sostener una conversacion muy corta, medir el efecto de un ajuste fino sobre un modelo minusculo y experimentar con tecnicas de entrenamiento y cuantizacion en entornos de recursos extremadamente limitados. El autor advierte explicitamente que no debe esperarse conocimiento factual ni respuestas correctas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decoder estilo Llama (3 capas, hidden size 64, 2 cabezas / 2 cabezas KV, SwiGLU 128, RoPE) |
| Parametros totales | 254.400 (embeddings de entrada y salida compartidos) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | GGUF F16 (572 KB); safetensors en bf16 |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bf16), GGUF (F16) |

## Arquitectura y entrenamiento

Quasar 3.2-256K es un transformer decoder de estilo Llama reducido a su minima expresion: 3 capas, dimension oculta de 64, 2 cabezas de atencion con 2 cabezas KV (atencion multi-head clasica con igual numero de cabezas de query y clave/valor), capa feed-forward SwiGLU de 128 unidades, embeddings de entrada y salida atados y codificacion posicional rotatoria (RoPE). El vocabulario es de 2.048 tokens, el mismo tokenizer que Pico-1.

El entrenamiento parte de Pico-1. Los datos de chat de Quasar 3.2 (conversaciones, instrucciones, matematicas paso a paso, codigo y ejemplos de busqueda web empleados en Quasar 3.2 Max) se decodificaron a texto y se re-tokenizaron con el tokenizer propio del modelo. Los chats de identidad se reescribieron con el nombre, tamano y capacidades de este modelo. Se actualizaron todos los pesos con la perdida calculada unicamente sobre las respuestas del modelo, conservando solo conversaciones cortas por el tamano del modelo. El ajuste fino completo consto de 1.268 pasos y 17,6 millones de tokens, con una perdida de validacion que bajo de 4,94 a 2,40 sobre los nuevos datos.

## Capacidades

- Generacion de texto conversacional en ingles para intercambios muy breves (promedio de 18 palabras por respuesta).
- Mantenimiento de identidad: responde correctamente sobre si mismo en 6 de 6 comprobaciones del test del autor.
- Seguimiento basico de instrucciones con restricciones verificables (5 de 30 comprobaciones superadas).
- Tareas elementales de edicion de texto (3 de 15 comprobaciones).
- Ausencia total de conocimiento factual y de resolucion de problemas matematicos (0 de 36 y 0 de 24 respectivamente).
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento agentico.
- No dispone de modo de razonamiento (thinking), vision ni audio.
- Multilingue: no, solo ingles.

## Casos de uso

- Demostracion educativa de arquitectura de transformers: permite mostrar en un aula o tutorial el funcionamiento completo de un decoder Llama con solo 3 capas y 254.400 parametros, inspeccionando pesos y activaciones sin necesidad de hardware especializado.
- Prueba de pipelines de inferencia: sirve como modelo de humo para validar integraciones con transformers, llama.cpp u Ollama antes de desplegar modelos mayores, gracias a su tamano de 572 KB en GGUF.
- Investigacion sobre ajuste fino a muy baja escala: su historial de entrenamiento (1.268 pasos, 17,6 millones de tokens, perdida de 4,94 a 2,40) es un caso de referencia para estudiar como responde un modelo minusculo al ajuste completo de pesos.
- Experimentos de tokenizacion: al compartir tokenizer con Pico-1 y usar un vocabulario de 2.048 tokens, permite analizar el impacto del vocabulario en modelos de capacidad extrema reducida.
- Evaluacion de metodologias de test: el conjunto de 60 prompts y 111 comprobaciones del autor, con deteccion de bucles y comprobaciones automaticas, puede reutilizarse como banco de pruebas para modelos pequenos.
- Pruebas de cuantizacion y formatos: su tamano permite generar y comparar variantes GGUF y safetensors de forma casi instantanea, util para validar herramientas de conversion y empaquetado.
- Chat de identidad controlada: en entornos de demostracion donde solo se requiere que el modelo se presente y mantenga un rol definido, cumple las 6 de 6 comprobaciones de identidad del test del autor.

## Benchmarks y rendimiento

El autor publica los resultados de su test de chat propio: 60 prompts escritos a mano (conversacion cotidiana, empatia, conocimiento, instrucciones con restriccion verificable, problemas verbales, redaccion, edicion, identidad y consejo), cada uno respondido tres veces con las semillas 7, 1 y 2. 37 prompts tienen comprobacion automatica, con 111 comprobaciones en total. Se considera bucle cuando una secuencia de 6 palabras aparece al menos tres veces en una misma respuesta.

| Metrica | Pico-1 | Quasar 3.2-256K |
|---|---:|---:|
| Comprobaciones superadas (de 111) | 2 | 14 |
| Respuestas con bucles (de 180) | 10 | 0 |
| Conocimiento | 0/36 | 0/36 |
| Problemas verbales | 0/24 | 0/24 |
| Instrucciones | 2/30 | 5/30 |
| Edicion | 0/15 | 3/15 |
| Identidad | 0/6 | 6/6 |
| Palabras medias por respuesta | 41 | 18 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 MB en bf16 (254.400 parametros) y aproximadamente 572 KB en GGUF F16; cabe en cualquier GPU, CPU o incluso en entornos embebidos.
- GPU recomendadas: cualquier GPU, incluida una GTX 1050 o integradas; tambien es viable en CPU pura.
- Cabe en GPU de consumo: si, en todas, sin restricciones practicas de memoria.
- Opciones de despliegue: transformers (AutoModelForCausalLM), llama.cpp, Ollama (mediante el Modelfile incluido con temperature 0.2, top_k 20, repeat_penalty 1.1 y num_ctx 512) y text-generation-inference segun los tags del repositorio.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por el tamano del modelo, la latencia sera dominada por el overhead del runtime y no por el computo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Quasar 3.2-256K | 254.400 | 512 tokens | Apache 2.0 | Hugging Face (safetensors y GGUF) |
| Pico-1 (modelo base) | no disponible | no disponible | no disponible | Hugging Face |
| Quasar 3.2 Max 800M | 800 millones (segun nombre) | no disponible | no disponible | Hugging Face |

No se dispone de datos de benchmarks comparables entre estos modelos mas alla del test de chat del autor, que situa a Quasar 3.2-256K con 14 comprobaciones superadas frente a 2 de Pico-1. No se conocen otros modelos publicos de tamano y proposito equivalentes en la informacion disponible.

## Limitaciones y advertencias

- Ausencia total de conocimiento: no responde preguntas factuales ni resuelve matematicas (0 de 36 y 0 de 24 en el test del autor).
- Solo ingles y respuestas muy cortas; no admite conversaciones largas ni contexto extenso (512 tokens).
- Al preguntarle por si mismo, a veces declara tener "800 millones" de parametros cuando en realidad tiene unos 254 mil.
- Riesgo de alucinacion y de respuestas sin sentido fuera de los patrones conversacionales aprendidos; el autor lo describe como demostracion, no como modelo de uso real.
- No soporta tool calling, agentes ni razonamiento multi-paso, lo que limita su integracion en pipelines de produccion.
- Licencia Apache 2.0 permite uso comercial, pero los datos de entrenamiento provienen del mix de chat de Quasar 3.2, cuyas fuentes se listan en la model card de Quasar 3.2 Max y se usan bajo sus propias licencias; conviene revisarlas antes de un uso comercial.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, sin validacion externa de su comportamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Convergent-ch/Quasar-3.2-256K
- Modelo base Pico-1: https://huggingface.co/Convergent-ch/Pico-1
- Quasar 3.2 Max 800M (origen de los datos de chat): https://huggingface.co/Convergent-ch/Quasar-3.2-Max-800M
