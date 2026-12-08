# Convergent-ch/Quasar-3.2-11K

## Resumen

Quasar 3.2-11K es un modelo de lenguaje conversacional en ingles desarrollado por Convergent-ch, entrenado desde cero como un experimento de minimizacion extrema: cuenta con tan solo 11.088 parametros (no millones, sino once mil parametros reales) y un fichero GGUF de 30 KB. Es un fine-tune de Pico-1.3-Small orientado a mantener conversaciones muy cortas y demostrar el minimo viable para sostener un dialogo de chat basico.

El modelo emplea una arquitectura decoder estilo Llama con solo 2 capas, hidden size de 16, 2 cabezas de atencion y 2 KV heads, activacion SwiGLU con dimension 40 y embeddings de entrada/salida atados. Su ventana de contexto es de 256 tokens y su vocabulario de solo 320 tokens, heredado del tokenizer de Pico-1.3-Small.

Su relevancia es fundamentalmente didactica y de investigacion: sirve como caso limite para estudiar como se comporta un transformer minimo en tareas de conversacion, que capacidades emergen (identidad, formato de respuesta) y cuales no (conocimiento factual, matematicas). No es un modelo apto para produccion real ni para tareas que requieran precision.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decoder estilo Llama (transformer denso) |
| Parametros totales | 11.088 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 256 tokens |
| Tipos de cuantizacion | F16 (GGUF); pesos en bf16 (safetensors) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bf16), GGUF (F16, 30 KB) |

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder de estilo Llama con 2 capas, hidden size de 16, 2 cabezas de atencion y 2 KV heads, feed-forward SwiGLU de dimension 40 y embeddings de entrada y salida atados (tied). Usa RoPE para codificacion posicional. El vocabulario es de 320 tokens, identico al tokenizer de Pico-1.3-Small. El modelo completo en bf16 ocupa un fichero safetensors y existe una version GGUF en F16 de 30 KB.

El entrenamiento parte de Pico-1.3-Small como punto de inicio. Los datos de chat de Quasar 3.2 (conversaciones, instrucciones, matematicas paso a paso, codigo y ejemplos de busqueda web usados en Quasar 3.2 Max-800M) se decodificaron a texto y se re-tokenizaron con el tokenizer propio de este modelo. Los chats de identidad se reescribieron con el nombre, tamano y capacidades de este modelo. Se actualizaron todos los pesos con la perdida calculada solo sobre las respuestas del modelo, manteniendo unicamente conversaciones cortas para este tamano. El fine-tune completo consto de 1.950 pasos y 11,9 millones de tokens, con una perdida de validacion que bajo de 3,26 a 2,10.

## Capacidades

- Generacion de texto conversacional muy corto en ingles (media de 17 palabras por respuesta).
- Mantenimiento de identidad basico: conoce su nombre y tamano (5 de 6 comprobaciones de identidad superadas).
- Seguimiento de instrucciones simples con restricciones verificables (5 de 30 comprobaciones).
- Edicion basica de texto (1 de 15 comprobaciones).
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento agentico.
- No tiene capacidad de vision, audio ni modo thinking.
- Multilingue: solo ingles.
- No dispone de conocimiento factual ni capacidad de resolver problemas matematicos (0 de 36 en conocimiento y 0 de 24 en problemas de palabras).

## Casos de uso

- Demostracion educativa de transformers minimos: sirve para ilustrar en clase o talleres como funciona un decoder transformer con solo 2 capas y 11.000 parametros, permitiendo inspeccionar todos los pesos y entender el flujo de atencion sin abstracciones.
- Pruebas de infraestructura de despliegue: al ocupar 30 KB en GGUF, es util para validar pipelines de Ollama, llama.cpp o TGI con un modelo que carga instantaneamente, antes de pasar a modelos reales.
- Investigacion sobre emergencia de capacidades: permite estudiar que comportamientos (identidad, formato de chat, coherencia a corto plazo) emergen con un presupuesto de parametros extremadamente bajo y 11,9M tokens de entrenamiento.
- Benchmark de tokenizers reducidos: con un vocabulario de 320 tokens, sirve para experimentar con estrategias de tokenizacion extrema y medir su impacto en la coherencia de respuestas cortas.
- Test de plantillas de chat y sampling: util para verificar que plantillas de chat, temperaturas y parametros de muestreo funcionan correctamente en un modelo cuyo comportamiento es predecible y acotado.
- Generacion de respuestas de relleno en entornos de prueba: en tests de integracion de aplicaciones de chat donde se necesita un modelo que responda algo coherente sin coste computacional ni latencia.

## Benchmarks y rendimiento

Los unicos datos disponibles provienen del test de chat propio de Convergent: 60 prompts escritos a mano (conversacion cotidiana, empatia, conocimiento, instrucciones con restriccion verificable, problemas de palabras, escritura, edicion, identidad y consejo), cada uno respondido tres veces con semillas 7, 1 y 2. 37 prompts tienen comprobacion automatica, con 111 comprobaciones en total.

| Metrica | Pico-1.3-Small | Quasar 3.2-11K |
|---|---:|---:|
| Comprobaciones superadas (de 111) | 5 | 11 |
| Respuestas con bucles (de 180) | 0 | 2 |
| Conocimiento | 0/36 | 0/36 |
| Problemas de palabras | 0/24 | 0/24 |
| Instrucciones | 4/30 | 5/30 |
| Edicion | 1/15 | 1/15 |
| Identidad | 0/6 | 5/6 |
| Media de palabras por respuesta | 22 | 17 |

No se han publicado resultados en benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 MB en cualquier cuantizacion; el fichero GGUF F16 ocupa 30 KB y los pesos bf16 son practicamente despreciables.
- GPU recomendadas: cualquier GPU, incluida una iGPU o incluso CPU pura; no requiere acelerador dedicado.
- Cabe en cualquier GPU consumer, desde una GTX 1050 hasta una RTX 4090, y en Raspberry Pi o microcontroladores con suficiente RAM.
- Opciones de despliegue: Ollama (con Modelfile incluido), llama.cpp, transformers, text-generation-inference (TGI) y endpoints compatibles.
- Latencia y throughput: no disponibles de forma oficial; por el tamano del modelo, la latencia sera practicamente la del overhead del runtime (milisegundos) y el throughput estara limitado por el tokenizer y el bucle de generacion, no por el calculo.
- Parametros de sampling recomendados por el autor: temperature 0.2, top_k 40, repeat_penalty 1.05, num_ctx 256.

## Comparativa con modelos similares

No existen modelos comparables directos en el ecosistema open source con 11.088 parametros y contexto de 256 tokens. Se compara con su modelo base y con el modelo de la misma familia de mayor tamano:

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---:|---:|---|---|
| Quasar 3.2-11K | 11.088 | 256 | Apache 2.0 | Objeto de esta ficha; 11/111 comprobaciones |
| Pico-1.3-Small | no disponible | no disponible | no disponible | Modelo base; 5/111 comprobaciones |
| Quasar 3.2 Max-800M | ~800M | no disponible | no disponible | Mismo mix de datos de chat, mayor capacidad |

Frente a modelos conversacionales de uso general (por ejemplo, variantes pequenas de Llama o Qwen en el rango de 0,5B a 1B), Quasar 3.2-11K no es competitivo en ninguna tarea practica: carece de conocimiento, matematicas y coherencia gramatical. Su unico valor comparativo es como referencia de minimo absoluto.

## Limitaciones y advertencias

- Sin conocimiento: no responde preguntas factuales ni resuelve matematicas (0/36 y 0/24 en el test del autor).
- Gramatica deficiente: las frases suelen estar rotas; solo acierta su nombre y tamano de forma fiable.
- Solo ingles y respuestas muy cortas; el contexto maximo es de 256 tokens.
- Riesgo de bucles: 2 de 180 respuestas presentaron secuencias de 6 palabras repetidas al menos tres veces.
- Riesgo alto de alucinacion en cualquier consulta que requiera informacion verificable.
- Vocabulario de 320 tokens: cualquier texto fuera de ese conjunto se fragmentara de forma agresiva, degradando la coherencia.
- Licencia Apache 2.0 permite uso comercial, pero el modelo no es funcionalmente apto para produccion; usarlo en un producto real seria enganoso para el usuario final.
- Los datos de entrenamiento provienen del mix Quasar 3.2, cuyas fuentes se listan en la model card de Quasar 3.2 Max-800M, cada una bajo su propia licencia; conviene revisarlas antes de un uso comercial.
- No soporta tool calling, agentes, vision ni audio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Convergent-ch/Quasar-3.2-11K
- Modelo base Pico-1.3-Small: https://huggingface.co/Convergent-ch/Pico-1.3-Small
- Quasar 3.2 Max-800M (origen del mix de datos): https://huggingface.co/Convergent-ch/Quasar-3.2-Max-800M
