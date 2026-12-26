# Convergent-ch/Quasar-3.2-20M

## Resumen

Quasar 3.2-20M es un modelo de lenguaje conversacional en ingles de 20.405.376 parametros desarrollado por Convergent, un laboratorio independiente de IA con sede en Suiza. Se trata de un ajuste fino de Tavik-1.3 (modelo base del mismo autor) y esta entrenado desde cero en lugar de derivar de un modelo preentrenado de terceros. Su propuesta de valor es el despliegue en dispositivos extremadamente limitados: el archivo GGUF en F16 ocupa 41,1 MB, suficiente para ejecutarse en una Raspberry Pi.

El modelo sigue una arquitectura estilo Llama (decoder-only) con 9 capas, dimension oculta de 384, 6 cabezas de atencion y 6 cabezas KV, SwiGLU de 1152 y RoPE. La ventana de contexto es de 1.024 tokens y el vocabulario de 8.192 tokens, heredado del tokenizer de Tavik-1.3.

La relevancia de esta publicacion radica en el interes creciente por los modelos de menos de 100M de parametros para inferencia local en CPU. La model card reporta resultados mixtos frente a Tavik-1.3: mejora en identidad y en la tasa de respuestas con bucles repetitivos, pero pierde rendimiento en aritmetica de problemas verbales y en seguimiento de instrucciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decoder-only estilo Llama, 9 capas, hidden size 384, 6 cabezas de atencion y 6 cabezas KV, SwiGLU 1152, RoPE |
| Parametros totales | 20.405.376 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 1.024 tokens |
| Tipos de cuantizacion | F16 en GGUF (41,1 MB); bf16 en safetensors; el repo se distribuye en 0,1 GB |
| Idiomas soportados | Ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bf16) y GGUF (F16) |
| Vocabulario | 8.192 tokens (tokenizer compartido con Tavik-1.3) |
| Embeddings | Entrada y salida enlazados (tied) |
| Fecha de publicacion | 2026-12-08 |

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only convencional de inspiracion Llama: 9 bloques, dimension oculta de 384, 6 cabezas de atencion con 6 cabezas KV, MLP con activacion SwiGLU de 1152 unidades y codificacion posicional rotatoria RoPE. Los embeddings de entrada y salida estan enlazados (tied), lo que explica que los 20.405.376 parametros incluyan el vocabulario de 8.192 tokens sin duplicarlo. No es un modelo MoE ni incorpora mecanismos hibridos SSM.

El entrenamiento parte de Tavik-1.3. Los datos conversacionales de Quasar 3.2 (las conversaciones, instrucciones, matematicas paso a paso, codigo y ejemplos de busqueda web empleados para Quasar 3.2 Max) se decodificaron de vuelta a texto y se re-tokenizaron con el tokenizer propio del modelo. Las conversaciones de identidad se reescribieron con el nombre, tamano y capacidades de Quasar 3.2-20M, y para este tamano la mezcla se limito a conversaciones y explicaciones cortas. El ajuste fino cubrio todos los pesos con la perdida calculada unicamente sobre las respuestas del modelo. Duracion: 1.922 pasos, 50,0M de tokens con secuencias de 1.024 tokens. La perdida de validacion paso de 1,625 a 0,996. No se documenta uso de RLHF ni DPO.

## Capacidades

- Generacion de texto conversacional en ingles, con soporte de plantilla de chat (`apply_chat_template`) y formato de roles.
- Identidad propia: el modelo reconoce su nombre (6/6 comprobaciones en el test del autor, frente a 3/6 de Tavik-1.3).
- Explicaciones cortas y edicion basica de texto (9/15 comprobaciones en la categoria de edicion).
- Resolucion de problemas verbales simples y aritmetica elemental, aunque con regresion respecto al modelo base (9/24 frente a 11/24).
- Seguimiento de instrucciones con restricciones verificables, limitado (3/30 comprobaciones).
- Capacidad multilingue: no disponible; solo ingles.
- Tool calling / function calling: no disponible.
- Uso en agentes y razonamiento multi-paso: no disponible.
- Modo thinking, vision o audio: no disponible.

## Casos de uso

- Chatbasico en Raspberry Pi o dispositivos SBC: con 41,1 MB en GGUF F16 y una ventana de 1.024 tokens, el modelo puede atender conversaciones de asistente personal de corta duracion sin conexion a internet y sin GPU.
- Prototipado de interfaces conversacionales en CPU: permite levantar un endpoint de texto sin coste de infraestructura, util para validar plantillas de chat, prompts y flujos de UI antes de pasar a modelos mayores.
- Educacion y demos de modelos de lenguaje: sirve como ejemplo didactico de un modelo entrenado desde cero, con vocabulario de 8.192 tokens y arquitectura Llama completa en 20M de parametros, para clases de NLP o talleres de inferencia local con Ollama y llama.cpp.
- Generacion de respuestas breves y empaticas en aplicaciones embebidas: la evaluacion del autor indica que el modelo produce respuestas mas cortas (106 palabras de media frente a 138) y con menos bucles repetitivos, lo que reduce el coste de depurar salidas en entornos con memoria muy limitada.
- Suite de pruebas de regresion de tokenizers y plantillas: al compartir tokenizer con Tavik-1.3, se puede usar para validar el comportamiento de prompts y del formato de chat en pipelines propios sin consumir recursos.
- Experimentos academicos de ajuste fino a bajo coste: con 20M de parametros en bf16 y licencia Apache 2.0, es viable reentrenarlo o hacer fine-tuning completo en una unica GPU de consumo, sirviendo de base para estudiar el efecto del tamano y de la mezcla de datos en modelos minimos.

Advertencia de idoneidad: la propia model card recomienda no emplearlo para nada importante; los casos anteriores han de entenderse como escenarios de prototipado, demostracion o aprendizaje, no de produccion.

## Benchmarks y rendimiento

Resultados del test de chat interno de Convergent: 60 prompts escritos a mano (conversacion cotidiana, empatia, conocimiento, instrucciones con restriccion verificable, problemas verbales, escritura, edicion, identidad y consejo), cada uno respondido tres veces con las semillas 7, 1 y 2. 37 prompts tienen comprobacion automatica, con 111 comprobaciones en total. Se considera bucle cuando una secuencia de 6 palabras aparece al menos tres veces en una misma respuesta. Ambos modelos se ejecutaron con el mismo script y ajustes.

| Metrica | Tavik-1.3 | Quasar 3.2-20M |
|---|---:|---:|
| Comprobaciones superadas (de 111) | 37 | 35 |
| Respuestas con bucles (de 180) | 44 | 39 |
| Conocimiento | 8/36 | 8/36 |
| Problemas verbales | 11/24 | 9/24 |
| Instrucciones | 5/30 | 3/30 |
| Edicion | 10/15 | 9/15 |
| Identidad | 3/6 | 6/6 |
| Palabras medias por respuesta | 138 | 106 |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni de otros benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: unos 41 MB en GGUF F16; aproximadamente 40-80 MB en bf16 con los tensores y el conjunto de ejecucion de transformers. El repo completo ocupa 0,1 GB.
- GPU recomendadas: no requiere GPU. Funciona en CPU; cualquier GPU de consumo, incluso integrada, es mas que suficiente.
- Cabida en GPU de consumo: si, en todas las GPU actuales e incluso en placas integradas y SBC como Raspberry Pi. El caso de uso declarado es la inferencia en CPU.
- Opciones de despliegue: transformers (`AutoModelForCausalLM`), llama.cpp, Ollama (la model card incluye comando `ollama run hf.co/Convergent-ch/Quasar-3.2-20M` y un Modelfile con `temperature 0.3`, `top_k 40`, `repeat_penalty 1.0`, `num_ctx 1024`), text-generation-inference (tag) y endpoints compatibles.
- Latencia y throughput estimados: no disponible. La model card no publica mediciones de tokens por segundo ni latencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idioma | Licencia | Rendimiento/notas |
|---|---:|---:|---|---|---|
| Quasar 3.2-20M | 20,4M | 1.024 tokens | Ingles | Apache 2.0 | 35/111 comprobaciones; 39/180 respuestas con bucles |
| Tavik-1.3 | no disponible en la informacion (modelo base de 20M segun la card) | no disponible | Ingles | no disponible | 37/111 comprobaciones; 44/180 con bucles; mejor en matematicas e instrucciones |
| Quasar 3.2 Max 800M | no disponible (nombre sugiere 800M) | no disponible | no disponible | no disponible | Referenciado como modelo mayor con el mismo mix de datos; no se detallan metricas |

No se dispone de comparas con modelos de terceros del mismo rango de tamano en la informacion proporcionada.

## Limitaciones y advertencias

- Resultado mixto frente al modelo base: mejora en identidad (6/6 frente a 3/6) y reduce bucles (39 frente a 44 de 180), pero empeora en problemas verbales (9/24 frente a 11/24) y en instrucciones (3/30 frente a 5/30). El autor recomienda Tavik-1.3 si se necesita capacidad matematica.
- Conocimiento muy limitado: 8/36 comprobaciones de conocimiento; el modelo inventa hechos con frecuencia.
- Bucles repetitivos: 39 de 180 respuestas evaluadas contienen repeticiones.
- Confusion sobre su tamano: al preguntarle cuantos parametros tiene, a veces responde "800 million" cuando tiene unos 20 millones.
- Solo ingles; no usar para otros idiomas.
- Ventana de contexto muy corta: 1.024 tokens limita conversaciones multi-turno prolongadas y documentos.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero los datos de entrenamiento provienen del mix de Quasar 3.2 y cada fuente se usa bajo su propia licencia, lo que conviene revisar para despliegues comerciales.
- Advertencia directa del autor: "Do not use it for anything important". Apta como maximo para prototipos, demos o pruebas.
- No dispone de tool calling, agentes, vision ni otras capacidades avanzadas.

## Enlaces

- Hugging Face: https://huggingface.co/Convergent-ch/Quasar-3.2-20M
- Modelo base Tavik-1.3: https://huggingface.co/Convergent-ch/Tavik-1.3
- Quasar 3.2 Max 800M: https://huggingface.co/Convergent-ch/Quasar-3.2-Max-800M
- Pagina del modelo en Convergent: https://convergent-web.vercel.app/models/quasar-3-2-20m
- Ejecucion local: https://convergent-web.vercel.app/run-locally
- Todos los modelos: https://convergent-web.vercel.app/models
- Sobre Convergent: https://convergent-web.vercel.app/about
- Descarga de Ollama: https://ollama.com/download
