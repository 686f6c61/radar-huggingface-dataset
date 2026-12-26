# Convergent-ch/Quasar-3.2-461K

## Resumen

Quasar 3.2-461K es un modelo de chat en ingles de 460.608 parametros entrenado desde cero por Convergent, un laboratorio independiente con sede en Suiza. Es una version ajustada de Pico 1.2 sobre el mismo esquema de datos conversacionales que el resto de la familia Quasar 3.2, y su objetivo declarado es demostrar el minimo de capacidad necesario para sostener una conversacion muy corta en local.

El modelo emplea una arquitectura decoder estilo Llama con 6 capas, dimension oculta de 64, 2 cabezas de atencion (con 2 KV heads), activaciones SwiGLU de dimension 200, embeddings de entrada y salida atados y RoPE. Dispone de un vocabulario diminuto de 2.048 tokens y una ventana de contexto de 512 tokens. El archivo GGUF en F16 ocupa 987 KB, lo que permite ejecutarlo en CPU y en dispositivos sin GPU.

Su relevancia practica es limitada pero ilustrativa: sirve como referencia de lo que un modelo sub-millonario puede y no puede hacer, y como banco de pruebas para pipelines de despliegue en local (Ollama, llama.cpp, Transformers) con huella de memoria practicamente nula. Segun las pruebas del propio autor, aprueba 13 de 111 comprobaciones automaticas y mejora notablemente la tendencia a entrar en bucles respecto a Pico 1.2 (1 respuesta con bucles de 180 frente a 5), aunque no tiene conocimiento factual alguno.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decoder estilo Llama: 6 capas, hidden size 64, 2 cabezas / 2 KV heads, SwiGLU de dimension 200, RoPE |
| Parametros totales | 460.608 (460,6 K); embeddings de entrada y salida atados |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | GGUF en F16 (987 KB); el repo incluye `model.safetensors` en bf16; el README solo documenta F16 para GGUF |
| Vocabulario | 2.048 tokens (mismo tokenizador que Pico-1.2) |
| Idiomas soportados | Ingles unicamente (`language: en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bf16) y GGUF (F16) |
| Fecha de publicacion | 2026-12-08 |
| Modelo base | Convergent-ch/Pico-1.2 |

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder denso de 6 capas y dimension 64, con atencion multi-cabeza de 2 cabezas y 2 KV heads, activaciones SwiGLU con dimension intermedia 200, RoPE y los embeddings de entrada y salida atados. El tokenizador tiene 2.048 tokens y se reutiliza el de Pico-1.2, lo que limita el coste de adaptacion de datos. La ventana de contexto es de 512 tokens, suficiente solo para turnos muy cortos.

El ajuste parte de Pico 1.2 y se realiza sobre el mix de chat de Quasar 3.2 (las mismas conversaciones, instrucciones, matematicas paso a paso, codigo y ejemplos de busqueda web usados para Quasar 3.2 Max 800M), decodificado de vuelta a texto y re-tokenizado con el tokenizador del modelo. Las conversaciones de identidad se reescriben con el nombre, tamano y capacidades de este modelo. Se actualizan todos los pesos con la perdida calculada unicamente sobre las respuestas del modelo, conservando solo las conversaciones cortas en este tamano. El entrenamiento consta de 1.268 pasos y 17,6 millones de tokens; la perdida de validacion sobre los nuevos datos baja de 4,14 a 2,18. No se documenta uso de RLHF ni DPO.

## Capacidades

- Generacion de texto conversacional en ingles, con respuestas muy cortas (media de 23 palabras segun la evaluacion del autor).
- Mantenimiento de conversaciones de muy pocos turnos dentro de una ventana de 512 tokens.
- Identidad configurada explicitamente: responde correctamente a preguntas sobre quien es (6 de 6 comprobaciones en la prueba del autor).
- Capacidad limitada de seguir instrucciones con restriccion comprobable (4 de 30 comprobaciones) y de edicion basica de texto (3 de 15).
- No dispone de conocimiento factual: 0 de 36 en la categoria de conocimiento de la prueba.
- No resuelve problemas matematicos: 0 de 24 en problemas de palabras.
- Sin soporte documentado de tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo de razonamiento explicito (etiquetas think).

## Casos de uso

- Pruebas de despliegue en local: sirve para validar de extremo a extremo un pipeline con Ollama, llama.cpp o Transformers sobre un modelo de menos de 1 MB, verificando plantilla de chat, muestreo (`temperature 0.2`, `top_k 20`, `repeat_penalty 1.1`, `num_ctx 512`) y formato GGUF antes de pasar a modelos mayores.
- Demostraciones educativas de entrenamiento e inferencia: su tamano permite entrenar y analizar el modelo completo en CPU, ilustrando conceptos de tokenizacion, atencion, perdida sobre respuestas y validacion en un caso reproducible.
- Chat de identidad y pruebas de personalidad conversacional: util como banco de pruebas para medir consistencia de identidad y deteccion de bucles con la prueba de 60 prompts del autor (111 comprobaciones automaticas).
- Emulacion de asistente conversacional de juguete en dispositivos embebidos o entornos sin GPU, donde el requisito es una huella de memoria practicamente nula y no se requiere precision factual.
- Investigacion realista sobre alucinacion: al no tener conocimiento factual, se usa como control negativo para comparar metricas de veracidad frente a modelos mayores.
- Experimentos de destilacion y tokenizacion: su vocabulario de 2.048 tokens y su procedimiento de re-tokenizacion del mix de Quasar 3.2 permiten estudiar el efecto del tokenizador en modelos sub-millonarios.
- Validacion de servidores compatibles con la API de OpenAI y text-generation-inference: los tags `endpoints_compatible` y `text-generation-inference` permiten usarlo como cliente minimo para verificar integraciones de despliegue.

## Benchmarks y rendimiento

Prueba de chat propia del autor: 60 prompts hechos a mano (conversacion cotidiana, empatia, conocimiento, instrucciones con restriccion comprobable, problemas de palabras, redaccion, edicion, identidad y consejo), cada uno respondido tres veces (semillas 7, 1 y 2). 37 prompts tienen comprobacion automatica, con 111 comprobaciones en total. Se considera bucle cuando una secuencia de 6 palabras aparece al menos tres veces en una misma respuesta.

| Metrica | Pico-1.2 | Quasar 3.2-461K |
|---|---:|---:|
| Comprobaciones superadas (de 111) | 12 | 13 |
| Respuestas con bucles (de 180) | 5 | 1 |
| Conocimiento | 0/36 | 0/36 |
| Problemas de palabras | 6/24 | 0/24 |
| Instrucciones | 6/30 | 4/30 |
| Edicion | 0/15 | 3/15 |
| Identidad | 0/6 | 6/6 |
| Media de palabras por respuesta | 39 | 23 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Tampoco se han publicado comparaciones frente a modelos de la misma categoria en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: practicamente nula; el GGUF F16 pesa 987 KB y el checkpoint en bf16 ronda 1 MB, por lo que cabe en memoria de CPU o en cualquier GPU.
- GPU recomendadas: innecesarias; funciona en CPU sin aceleracion. Cualquier GPU consumer (por ejemplo RTX 4090) o integrada lo ejecuta sin limitacion de memoria.
- Cabe en consumer GPU: si, en cualquier GPU consumer e incluso en telefonos, Raspberry Pi y otros dispositivos embebidos.
- Opciones de despliegue: Ollama (`ollama create quasar-3.2-461k -f Modelfile`), llama.cpp (tag `llama-cpp`), Transformers (`AutoModelForCausalLM` y `AutoTokenizer`), text-generation-inference y endpoints compatibles con la API de OpenAI segun los tags del repositorio.
- Parametros de muestreo recomendados en el Modelfile: `temperature 0.2`, `top_k 20`, `repeat_penalty 1.1`, `num_ctx 512`.
- Latencia y throughput: no disponibles. Dado el tamano, se espera latencia muy baja en CPU, pero no hay medidas publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idioma principal | Licencia | Resultado en prueba del autor |
|---|---|---:|---|---|---|
| Quasar 3.2-461K | 460.608 | 512 | Ingles | Apache 2.0 | 13/111 comprobaciones; 1/180 respuestas con bucles |
| Pico-1.2 | No disponible en la informacion (modelo base) | No disponible | Ingles | No disponible | 12/111 comprobaciones; 5/180 respuestas con bucles |
| Quasar 3.2 Max 800M | 800 M (segun el nombre) | No disponible | No disponible | No disponible | No disponible |

No se dispone en la informacion proporcionada de datos de modelos comparables de otros laboratorios en la misma franja de parametros; la comparativa se limita a los modelos de la propia familia Quasar/Pico.

## Limitaciones y advertencias

- No tiene conocimiento: no responde preguntas factuales ni resuelve matematicas (0/36 en conocimiento y 0/24 en problemas de palabras en la prueba del autor).
- Solo ingles; cualquier otro idioma queda fuera del ambito declarado.
- Contexto de 512 tokens y respuestas muy cortas (23 palabras de media), lo que impide conversaciones largas o documentos extensos.
- Riesgo de alucinacion y de incoherencia alto: el propio autor advierte de que no se esperen hechos ni respuestas correctas.
- Riesgo residual de bucles (1 de 180 respuestas en la evaluacion), mitigado parcialmente con `repeat_penalty 1.1`.
- Licencia Apache 2.0 permite uso comercial, pero el modelo carece de utilidad real en produccion para tareas de conocimiento.
- Los datos de entrenamiento provienen del mix de Quasar 3.2 y cada fuente se usa bajo su propia licencia; el detalle se recoge en la ficha de Quasar 3.2 Max, por lo que conviene revisar esa composicion antes de usos derivados.
- El tokenizador de 2.048 tokens limita severamente la cobertura lingueistica y la eficiencia de codificacion fuera de frases muy simples.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Convergent-ch/Quasar-3.2-461K
- Modelo base Pico 1.2: https://huggingface.co/Convergent-ch/Pico-1.2
- Quasar 3.2 Max 800M (fuentes del mix de datos): https://huggingface.co/Convergent-ch/Quasar-3.2-Max-800M
- Sobre el laboratorio: https://convergent-web.vercel.app/about
- Ficha del modelo: https://convergent-web.vercel.app/models/quasar-3-2-461k
- Ejecucion local: https://convergent-web.vercel.app/run-locally
- Catalogo de modelos: https://convergent-web.vercel.app/models
