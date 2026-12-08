# Convergent-ch/Quasar-3.2-Math-8.1M

## Resumen

Quasar 3.2-Math-8.1M es un modelo de lenguaje de tipo decoder, con arquitectura estilo Llama, desarrollado por Convergent-ch y publicado el 8 de diciembre de 2026. Con 8.114.976 parametros, es un ajuste fino de Pico 1.3-Math, el modelo aritmetico de 8,1 millones de parametros que el mismo autor entreno desde cero. Su proposito no es la generacion de texto general, sino resolver operaciones aritmeticas paso a paso siguiendo un formato de descomposicion explicito: divide los numeros en partes, escribe cada resultado parcial y termina con la linea `Answer: ...`.

La novedad de la version 3.2 es la ampliacion del rango operativo: incorpora sumas de cinco digitos y multiplicaciones de tres digitos por tres digitos, capacidades que la version anterior no resolvia en absoluto (0/20 en ambas pruebas), manteniendo la precision previa en el rango antiguo (419/420, un 99,8 %). El modelo se distribuye en bf16 (safetensors) y en GGUF F16 (16,3 MB), lo que permite ejecutarlo en Ollama o en transformers.

Es relevante como ejemplo de modelo ultracompacto especializado: demuestra que una red de 8 millones de parametros, con un vocabulario de solo 512 tokens y una ventana de 1.024 tokens, puede alcanzar precision casi perfecta en aritmetica de rango acotado cuando se entrena con datos sinteticos generados de forma controlada y se evalua con temperatura 0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decoder estilo Llama (8 capas, hidden size 288, 6 cabezas / 6 KV heads, SwiGLU 768, RoPE) |
| Parametros totales | 8.114.976 (embeddings de entrada y salida atados) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 1.024 tokens |
| Tipos de cuantizacion | bf16 (safetensors); GGUF F16 (16,3 MB) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bf16), GGUF (F16) |
| Vocabulario | 512 tokens (mismo tokenizer que Pico-1.3-Math) |
| Fecha de publicacion | 2026-12-08 |

## Arquitectura y entrenamiento

El modelo es un transformer decoder de estilo Llama con 8 capas, dimension oculta de 288, 6 cabezas de atencion y 6 cabezas KV (atencion multi-cabeza sin comparticion de KV, segun los datos de la model card), capa SwiGLU de 768 y embeddings rotatorios (RoPE). Los embeddings de entrada y salida estan atados, lo que reduce el recuento total a 8.114.976 parametros. El vocabulario es deliberadamente minimo: 512 tokens, heredado del tokenizer de Pico-1.3-Math.

El entrenamiento parte de Pico-1.3-Math y consiste en un ajuste fino de todos los pesos durante 3.221 pasos, con 89,9 millones de tokens y secuencias de 1.024 tokens. Para la version 3.2 se amplio el generador de problemas original a numeros de cinco digitos y a multiplicaciones de tres por tres digitos, generando unos 500.000 problemas nuevos; los problemas de test quedaron excluidos del conjunto de entrenamiento. La model card no detalla el uso de RLHF, DPO ni tecnicas de decodificacion especulativa.

## Capacidades

- Aritmetica paso a paso: suma, resta, multiplicacion, division, parentesis y porcentajes, con descomposicion explicita de cada operacion y linea final `Answer: ...`.
- Sumas de hasta cinco digitos y multiplicaciones de hasta tres digitos por tres digitos con alta fiabilidad segun los tests del autor.
- Problemas verbales cortos, del estilo presente en los datos de entrenamiento.
- Formato conversacional mediante plantilla de chat (`apply_chat_template`).
- Respuesta descriptiva ante preguntas generales: en lugar de intentar responder, devuelve una breve descripcion de lo que el modelo puede hacer.
- No dispone de tool calling, function calling, capacidades de agente, vision, audio ni modo de razonamiento extendido.
- Multilingue: no; solo ingles.

## Casos de uso

- Verificacion aritmetica en pipelines de datos: usar el modelo como comprobador barato de operaciones basicas (sumas, restas, productos de hasta tres digitos) dentro de procesos ETL, dado su tamano minimo y su precision del 99,8 % en el rango antiguo.
- Generacion de cadenas de razonamiento aritmetico para destilacion: producir trazas paso a paso que sirvan como datos de entrenamiento para modelos mayores o para estudiar como internaliza la aritmetica una red pequena.
- Educacion y demostracion de metodologia: mostrar a estudiantes el procedimiento de descomposicion de una multiplicacion linea a linea, ya que el modelo escribe cada resultado parcial antes de la respuesta final.
- Despliegue en dispositivos con recursos minimos: con 16,3 MB en GGUF F16, cabe en cualquier entorno con Ollama o llama.cpp, incluidos sistemas embebidos y navegadores, para calculo aritmetico local sin conexion.
- Pruebas de regresion de infraestructura de inferencia: su reducido tamano y su salida determinista con temperatura 0 lo hacen util como caso de prueba reproducible en pipelines de CI/CD de servidores de inferencia (vLLM, TGI, Ollama).
- Investigacion sobre tokenizacion extrema: con un vocabulario de 512 tokens, sirve como banco de pruebas para estudiar el efecto de vocabularios minimos en tareas numericas y en la longitud de las secuencias generadas.
- Filtrado de problemas aritmeticos en conjuntos de datos: detectar y corregir respuestas erroneas en bancos de ejercicios de primaria o secundaria dentro del rango soportado.

## Benchmarks y rendimiento

Resultados publicados en la model card del autor:

| Test | Pico 1.3-Math | Quasar 3.2-Math |
|---|---:|---:|
| Suma de 5 digitos (20 problemas) | 0/20 | 20/20 |
| Multiplicacion 3 x 3 digitos (20 problemas) | 0/20 | 20/20 |
| Rango antiguo, 420 problemas (numero final correcto) | 419/420 (99,8 %) | 419/420 (99,8 %) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en bf16 (8,1 M de parametros, aproximadamente 16 MB de pesos); en GGUF F16 ocupa 16,3 MB en disco.
- GPU recomendadas: cualquier GPU, incluida una GTX 1050 o una iGPU moderna; tambien funciona en CPU sin problema.
- Cabe en GPU de consumo: si, en todas las GPU de consumo actuales y en la mayoria de sistemas integrados.
- Opciones de despliegue: Ollama (la model card incluye un Modelfile con `temperature 0`, `repeat_penalty 1.0` y `num_ctx 1024`), llama.cpp con el GGUF, transformers con safetensors, y text-generation-inference segun los tags del repositorio.
- Latencia y throughput: no disponibles en la informacion proporcionada; por el tamano del modelo, se espera una latencia muy baja, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia |
|---|---:|---:|---|---|
| Quasar 3.2-Math-8.1M | 8,1 M | 1.024 | Aritmetica paso a paso | Apache 2.0 |
| Pico 1.3-Math | 8,1 M (aproximado, no confirmado) | No disponible | Aritmetica paso a paso (version anterior) | No disponible |
| Quasar 3.2-Max-800M | 800 M (aproximado, segun el nombre) | No disponible | Modelo general de chat de Convergent | No disponible |

No se dispone de datos de benchmarks de los modelos comparables en la informacion proporcionada, por lo que la comparacion se limita a parametros, contexto y licencia. No hay alternativas de terceros documentadas en la informacion disponible.

## Limitaciones y advertencias

- Solo aritmetica: cubre suma, resta, multiplicacion, division, parentesis, porcentajes y problemas verbales cortos del estilo de sus datos de entrenamiento; los problemas verbales libres suelen fallar.
- Rango acotado: los numeros de mas de cinco digitos y las multiplicaciones superiores a tres por tres digitos no son fiables.
- Ante preguntas generales no responde: devuelve una breve descripcion de sus capacidades, lo que puede confundir en integraciones que esperen respuestas abiertas.
- Requiere temperatura 0 para un comportamiento correcto; el muestreo aleatorio degrada la precision.
- Las respuestas son largas: una multiplicacion de 3 x 3 digitos ocupa unas 40 lineas, por lo que hay que reservar suficientes tokens de generacion (la model card usa `max_new_tokens=600`).
- Ventana de contexto de solo 1.024 tokens, insuficiente para conversaciones largas o documentos.
- Solo ingles; no se ha validado su comportamiento en castellano ni en otros idiomas.
- Riesgo de alucinacion en operaciones fuera del rango o del formato entrenado; no debe usarse como calculadora de proposito general sin verificacion.
- Licencia Apache 2.0 permite uso comercial, pero los datos de entrenamiento provienen del mix de chat Quasar 3.2 y cada fuente se rige por su propia licencia, segun la model card.
- Modelo con 0 descargas y 0 likes en el momento de la consulta: sin validacion independiente por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Convergent-ch/Quasar-3.2-Math-8.1M
- Modelo base Pico 1.3-Math: https://huggingface.co/Convergent-ch/Pico-1.3-Math
- Model card de Quasar 3.2 Max (fuentes de datos): https://huggingface.co/Convergent-ch/Quasar-3.2-Max-800M
