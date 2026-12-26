# Convergent-ch/Quasar-3.2-11K

## Resumen

Quasar 3.2-11K es un modelo de chat conversacional en ingles desarrollado por Convergent, un laboratorio independiente de IA con sede en Suiza. Se trata de un modelo experimental extremadamente pequeno, entrenado desde cero y afinado a partir de Pico 1.3 Small, con apenas 11.088 parametros totales. Su vocabulario es de 320 tokens y su longitud de contexto maxima es de 256 tokens.

El modelo resuelve, de forma deliberadamente limitada, el problema de mantener una conversacion muy corta en ingles con un coste computacional minimo: el archivo GGUF en F16 ocupa 30 KB, lo que permite ejecutarlo en cualquier CPU. Es relevante como demostracion de los minimos tecnicos necesarios para sostener un dialogo breve y como banco de pruebas para arquitecturas Llama-style de dos capas con embeddings atados.

No debe esperarse conocimiento factual ni capacidad aritmetica: el propio autor advierte de que es una demostracion y no un asistente de proposito general. Su interes para desarrolladores e investigadores reside en el estudio de dinamicas de entrenamiento, tokenizacion miniatura y despliegue en dispositivos con recursos practicamente nulos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decoder estilo Llama, 2 capas, hidden size 16, 2 cabezas / 2 KV heads, SwiGLU 40, RoPE |
| Parametros totales | 11.088 (embeddings de entrada y salida atados) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 256 tokens |
| Tipos de cuantizacion | F16 en GGUF; bf16 en safetensors |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bf16), GGUF (F16, 30 KB) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura de transformer decoder al estilo Llama, reducida a dos capas con hidden size de 16, dos cabezas de atencion y dos cabezas KV, feed-forward SwiGLU de dimension 40 y embeddings posicionales rotatorios (RoPE). Los embeddings de entrada y salida estan atados, y el vocabulario consta de 320 tokens, reutilizando el tokenizador de Pico 1.3 Small.

El entrenamiento parte de Pico 1.3 Small. Los datos de chat de Quasar 3.2 (conversaciones, instrucciones, matematicas paso a paso, codigo y ejemplos de busqueda web empleados para Quasar 3.2 Max 800M) se decodificaron de vuelta a texto y se re-tokenizaron con el tokenizador propio del modelo. Los chats de identidad se reescribieron con el nombre, tamano y capacidades del modelo. Se actualizaron todos los pesos con la perdida aplicada unicamente a las respuestas del modelo y se conservaron solo conversaciones cortas. El ajuste fino completo consistio en 1.950 pasos y 11,9 millones de tokens, con una reduccion de la perdida de validacion de 3,26 a 2,10.

## Capacidades

- Generacion de texto conversacional muy breve en ingles (media de 17 palabras por respuesta en la evaluacion del autor).
- Conocimiento de su propia identidad: 5 de 6 comprobaciones de identidad superadas en el test del autor.
- Seguimiento basico de instrucciones con restriccion verificable: 5 de 30 comprobaciones superadas.
- Edicion de texto: 1 de 15 comprobaciones superadas.
- Plantilla de chat compatible con el formato de conversacion de Hugging Face (`apply_chat_template`).
- Despliegue viable via Ollama, llama.cpp y Transformers.
- Sin soporte de tool calling, agentes, razonamiento multi-paso, vision, audio ni modo de pensamiento (no documentado).
- Sin capacidad aritmetica ni de resolucion de problemas verbales (0 de 24 y 0 de 36 comprobaciones respectivamente).

## Casos de uso

- Pruebas unitarias de pipelines de inferencia: sirve como modelo de juguete para validar plantillas de chat, integracion con Ollama, llama.cpp y Transformers antes de desplegar modelos mayores.
- Demostracion educativa de entrenamiento desde cero: por su tamano de 11.088 parametros, permite inspeccionar todo el grafo de pesos, la tokenizacion de 320 tokens y el ciclo completo de ajuste fino en articulos y cursos.
- Validacion de herramientas de cuantizacion y conversion a GGUF: el archivo de 30 KB permite iterar rapido sobre formatos, precision y compatibilidad con llama.cpp.
- Practicas de evaluacion de modelos: el banco de 60 prompts y 111 comprobaciones del autor puede reproducirse localmente para ilustrar metricas de bucle, identidad e instrucciones.
- Prototipado de interfaces de chat con presupuesto de memoria nulo: puede embeberse en microcontroladores o entornos sin GPU para probar un bucle conversacional de una o dos interacciones.
- Investigacion sobre colapso y memorizacion en modelos ultra pequenos: el cambio en la perdida de validacion (3,26 a 2,10) con 11,9 millones de tokens ofrece un punto de partida reproducible para estudiar sobreajuste en vocabularios reducidos.
- Simulacion de respuestas de identidad: permite probar plantillas de sistema que interrogan al asistente sobre su propio nombre y tamano sin consumir recursos de un modelo real.
- Comparacion de tokenizadores extremos: el vocabulario de 320 tokens resulta util para medir el impacto de la granularidad de tokenizacion en la calidad conversacional.

## Benchmarks y rendimiento

Resultados del test de chat propio del autor (60 prompts escritos a mano, cada uno respondido tres veces con semillas 7, 1 y 2; 37 prompts con comprobacion automatica, 111 comprobaciones en total). Un bucle se define como una secuencia de 6 palabras repetida al menos tres veces en una misma respuesta.

| Metrica | Pico-1.3-Small | Quasar 3.2-11K |
|---|---:|---:|
| Comprobaciones superadas (de 111) | 5 | 11 |
| Respuestas con bucles (de 180) | 0 | 2 |
| Conocimiento | 0/36 | 0/36 |
| Problemas verbales | 0/24 | 0/24 |
| Instrucciones | 4/30 | 5/30 |
| Edicion | 1/15 | 1/15 |
| Identidad | 0/6 | 5/6 |
| Media de palabras por respuesta | 22 | 17 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: practicamente nula; el GGUF en F16 ocupa 30 KB y los pesos en bf16 suman 11.088 parametros, por lo que cabe en cualquier dispositivo.
- GPU recomendadas: ninguna en particular; el modelo esta disenado para ejecucion en CPU y esta etiquetado como on-device.
- Cabe en cualquier GPU de consumo y tambien en entornos sin GPU (microcontroladores, contenedores minimos).
- Opciones de despliegue: Ollama (con Modelfile incluido en la model card), llama.cpp mediante el GGUF, Transformers con `AutoModelForCausalLM` y `AutoTokenizer`, y text-generation-inference (etiqueta `text-generation-inference` en los metadatos).
- Configuracion de muestreo recomendada por el autor en Ollama: `temperature 0.2`, `top_k 40`, `repeat_penalty 1.05`, `num_ctx 256`; en Transformers, `temperature` 0.3 y `top_k 40` con `max_new_tokens=200`.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Prueba de chat del autor | Licencia | Disponibilidad |
|---|---:|---:|---|---|---|
| Quasar 3.2-11K | 11.088 | 256 tokens | 11/111 comprobaciones; identidad 5/6 | Apache 2.0 | Hugging Face, GGUF y Ollama |
| Pico 1.3 Small | no disponible en esta ficha (base del modelo) | no disponible | 5/111 comprobaciones; identidad 0/6 | Apache 2.0 segun el modelo base | Hugging Face |
| Quasar 3.2 Max 800M | 800M (segun el nombre del repositorio) | no disponible | no disponible en esta ficha | Apache 2.0 (segun el autor) | Hugging Face |

No se dispone de datos de otros modelos de 11K parametros para comparar en contexto, benchmarks estandar ni licencia.

## Limitaciones y advertencias

- Ausencia de conocimiento: no responde preguntas factuales ni resuelve matematicas (0/36 en conocimiento y 0/24 en problemas verbales).
- Gramatica frecuentemente rota; el autor reconoce frases incompletas, aunque el modelo conoce su nombre.
- Solo ingles, con respuestas muy cortas (media de 17 palabras).
- Contexto limitado a 256 tokens, insuficiente para conversaciones de mas de unos pocos turnos.
- Tasa de bucles: 2 respuestas con repeticiones de 6 palabras repetidas al menos tres veces sobre 180 generadas.
- Vocabulario de 320 tokens: cualquier termino fuera de ese conjunto se fragmenta de forma agresiva, lo que degrada la coherencia.
- No usar en produccion para atencion al cliente, generacion de codigo, analisis de datos ni tareas que requieran exactitud.
- Licencia Apache 2.0 permisiva para uso comercial, pero los datos de entrenamiento provienen del mix de chat de Quasar 3.2, con fuentes bajo licencias propias que deben revisarse en la model card de Quasar 3.2 Max 800M.
- Riesgo alto de alucinacion: el modelo no tiene mecanismo de verificacion y su entrenamiento prioriza estilo conversacional, no exactitud.
- Repositorio de 0,0 GB: el artefacto principal es el GGUF de 30 KB y el `model.safetensors` en bf16, por lo que no se esperan pesos adicionales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Convergent-ch/Quasar-3.2-11K
- Modelo base Pico 1.3 Small: https://huggingface.co/Convergent-ch/Pico-1.3-Small
- Quasar 3.2 Max 800M (fuentes del mix de datos): https://huggingface.co/Convergent-ch/Quasar-3.2-Max-800M
- Pagina del modelo en Convergent: https://convergent-web.vercel.app/models/quasar-3-2-11k
- Guia de ejecucion local de Convergent: https://convergent-web.vercel.app/run-locally
- Catalogo de modelos de Convergent: https://convergent-web.vercel.app/models
- Acerca de Convergent: https://convergent-web.vercel.app/about
