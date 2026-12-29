# emkey1/Dory2.0-4B-Aether-GGUF

## Resumen
Dory2.0-4B-Aether-GGUF es la cuantizacion en 4 bits (formato GGUF, Q4_K_M) del fine-tune emkey1/Dory2.0-4B-Aether, un modelo de 4.116.202.816 parametros derivado de NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16. Lo desarrolla el usuario emkey1 y esta especializado en generar programas en Aether, un lenguaje de programacion pequeno, estaticamente tipado, con bloques de efectos explicitos (`fx { }`), contratos `@pre`/`@post`, registros con metodos, arrays bidimensionales, mapas `Map[Text, T]` y una API integrada de JSON/TOON. El modelo escribe Aether sin guia de lenguaje en el prompt.

El modelo base Dory2.0-4B es un transformer "looped": recorre sus capas intermedias entre una y cuatro veces por token, un parametro seleccionable al arrancar el servidor. Mas iteraciones mejoran la calidad del codigo generado a costa de mayor latencia. El fine-tune se entreno sobre Aether 1.2 (version de lenguaje 2026-12-08-11).

Es relevante porque Aether es un lenguaje nuevo que los modelos generalistas no conocen, y este fine-tune internaliza ese conocimiento en los pesos, permitiendo decodificacion especulativa por repeticion de capas. No obstante, el repositorio exige una compilacion especial del servidor: ni vLLM ni llama.cpp ofrecian soporte oficial para Dory2.0 en el momento de publicar la model card (2026-12-28), por lo que son necesarios los forks indicados por NVIDIA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con repeticion de capas (looped); numero de iteraciones configurable (1 a 4) |
| Parametros totales | 4.116.202.816 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (4 bits, GGUF); existe version 16-bit en emkey1/Dory2.0-4B-Aether |
| Idiomas soportados | ingles (en) |
| Licencia | openmdw-1.1 (etiquetada como "other" en el Hub) |
| Formato de pesos | GGUF (un unico archivo de 2.7 GB) |

## Arquitectura y entrenamiento
El modelo se basa en NVIDIA Dory2.0-4B, un transformer de 4,1 mil millones de parametros cuya caracteristica principal es que ejecuta sus capas centrales entre una y cuatro veces por token. El fine-tune de emkey1 anade conocimiento del lenguaje Aether 1.2 mediante entrenamiento supervisado sobre pares de prompt y programa, incluyendo una segunda etapa de entrenamiento cuya ganancia se valido repitiendo el proceso con otra semilla. No se indica en la informacion disponible si se empleo RLHF, DPO ni la composicion exacta del dataset.

El ajuste se realizo sobre instrucciones disenadas para Aether y usa un esquema de evaluacion con hasta dos rondas de reparacion en las que el modelo recibe el diagnostico del compilador y la salida observada. La cuantizacion a 4 bits (Q4_K_M) no muestra perdidas medibles frente al modelo de 16 bits con cuatro iteraciones: ambos resuelven 88 tareas de 126 en el primer intento, y 104 frente a 100 tras reparacion, dentro del ruido del benchmark.

## Capacidades
- Generacion de programas en Aether 1.2 sin guia de lenguaje en el prompt, con soporte de bloques de efectos `fx { }`, contratos `@pre`/`@post`, registros con metodos, arrays 2-D y mapas `Map[Text, T]`.
- Uso de la API integrada de JSON/TOON del lenguaje, con pruebas especificas de procesamiento de datos TOON.
- Razonamiento iterativo configurable: entre 1 y 4 iteraciones de capas por token; mas iteraciones producen programas mejores y respuestas mas lentas.
- Modo "thinking" opcional, con etiquetas think, que produce menos resultados erroneos pero unos cuatro veces mas errores de compilacion (frecuentemente un `println` fuera de un bloque `fx`).
- Reparacion de codigo en dos rondas a partir del diagnostico del compilador y de la salida observada.
- Generacion de texto conversacional y tareas de algoritmos (16 de 19 resueltos en el primer intento en la suite de algoritmos).
- No se mencionan capacidades de vision, audio, tool calling, function calling ni uso como agente multi-paso.

## Casos de uso
- Generacion de codigo Aether en pipelines de desarrollo: el modelo produce programas completos con contratos y efectos explicitos, lo que facilita su verificacion posterior con el compilador Aether 1.2.
- Reparacion automatica de errores de compilacion: al recibir el diagnostico del compilador en una segunda ronda, el modelo corrige programas y eleva la tasa de exito de 88 a 104 tareas resueltas sobre 126 en el benchmark principal.
- Procesamiento de datos TOON/JSON: la suite especifica de TOON resuelve 11 de 14 tareas en el primer intento con cuatro iteraciones, adecuado para tareas de transformacion y serializacion de datos en este lenguaje.
- Desarrollo de tareas algoritmicas en Aether: la suite de algoritmos alcanza 16 de 19 tareas en el primer intento, util para generar funciones de manipulacion de arrays y mapas.
- Prototipado en entornos con recursos limitados: el archivo GGUF de 2,7 GB con Q4_K_M permite ejecutar el modelo en hardware de consumo mediante builds de llama.cpp con soporte Dory2.0.
- Evaluacion comparativa de decodificacion por repeticion de capas: el modelo permite medir el efecto del numero de iteraciones (1 a 4) sobre calidad y latencia en una tarea de generacion de codigo concretamente.
- Generacion de codigo con presupuesto de latencia ajustable: con tres iteraciones se obtiene un rendimiento cercano al de cuatro (las pruebas no separan ambos niveles de forma significativa) con menor coste computacional.
- Investigacion sobre transferencia de lenguajes de programacion nuevos a modelos pequenos: el modelo demuestra que un fine-tune de 4B puede internalizar un lenguaje reciente con un vocabulario y una semantica propios.

## Benchmarks y rendimiento
Los resultados se obtienen sin guia en el prompt, con thinking desactivado, temperatura 0, semilla 42, una muestra por tarea y hasta dos rondas de reparacion. La puntuacion indica tareas resueltas en el primer intento (y entre parentesis, resueltas tras reparacion).

| Suite | Tareas | Este archivo, 4 iteraciones | Este archivo, 2 iteraciones | 16 bits GGUF, 4 iteraciones | 16 bits en vLLM, 4 iteraciones |
|---|---:|---:|---:|---:|---:|
| core | 35 | 34 (35) | 32 (35) | 34 (35) | 34 (35) |
| hard: procesamiento de datos TOON | 14 | 11 (13) | 9 (11) | 13 (13) | 13 (13) |
| hard: otros | 5 | 3 (3) | 2 (2) | 3 (3) | 3 (3) |
| algoritmos | 19 | 16 (18) | 13 (14) | 16 (17) | 16 (17) |
| **total principal** | **73** | **64 (69)** | **56 (62)** | **66 (68)** | **66 (68)** |
| held-out: superficie | 15 | 8 (11) | 8 (10) | 8 (11) | 8 (11) |
| held-out: algoritmico | 14 | 5 (7) | 5 (5) | 4 (6) | 4 (6) |
| held-out: especificacion | 12 | 5 (9) | 1 (3) | 4 (6) | 4 (6) |
| held-out: TOON / flujos de memoria | 12 | 6 (8) | 3 (3) | 6 (9) | 6 (8) |
| **total held-out** | **53** | **24 (35)** | **17 (21)** | **22 (32)** | **22 (31)** |
| **total** | **126** | **88 (104)** | **73 (83)** | **88 (100)** | **88 (99)** |

Tareas nuevas (1.022 tareas no vistas en entrenamiento, primer intento, sin guia, pesos 16 bits bajo vLLM):

| Iteraciones | Resueltas de 1.022 |
|---:|---:|
| 1 | 590 (58 %) |
| 2 | 823 (81 %) |
| 3 | 852 (83 %) |
| 4 | 866 (85 %) |

La diferencia entre cuatro y tres iteraciones es de +1,4 puntos con intervalo de confianza del 95 % de [-0,5, +3,2], lo que no permite separarlas. El modelo base de NVIDIA sin entrenar no resuelve ninguna tarea del total principal en el primer intento sin guia y solo 22 tras reparacion.

## Requisitos de hardware
- VRAM estimada: el archivo GGUF Q4_K_M ocupa 2,7 GB, por lo que la inferencia con la cuantizacion 4 bits requiere aproximadamente 3,5 GB de memoria considerando la cache KV (el contexto no esta publicado).
- GPU recomendadas: cualquiera con al menos 4 GB de VRAM para la version 4 bits; el modelo de 16 bits (emkey1/Dory2.0-4B-Aether) requiere en torno a 8-9 GB.
- Cabe en GPU de consumo: si, en tarjetas con 4 GB o mas (por ejemplo, RTX 3060, RTX 4060 y superiores) con la cuantizacion Q4_K_M.
- Opciones de despliegue: llama.cpp con la build con soporte Dory2.0 (usada en Apple Silicon en los benchmarks) y vLLM con el fork indicado por NVIDIA para los pesos de 16 bits; no se menciona compatibilidad con Ollama ni TGI.
- Latencia y throughput: no disponibles de forma explicita; la model card indica que el modo thinking consume diez veces mas tokens que el modo sin thinking y que el numero de iteraciones escala el coste de forma aproximadamente lineal.
- Entorno de referencia del benchmark: llama.cpp sobre Apple Silicon (columnas 1-3) y vLLM sobre GPU NVIDIA (columna 4).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en el benchmark Aether (126 tareas) | Licencia | Disponibilidad |
|---|---:|---|---|---|---|
| emkey1/Dory2.0-4B-Aether-GGUF (4 bits, 4 iteraciones) | 4,12 B | no disponible | 88 (104) | openmdw-1.1 | Hub: GGUF 2,7 GB |
| emkey1/Dory2.0-4B-Aether (16 bits, 4 iteraciones) | 4,12 B | no disponible | 88 (100) en llama.cpp; 88 (99) en vLLM | openmdw-1.1 | Hub: pesos completos |
| NVIDIA Nemotron-Labs-Dory2.0-4B-BF16 (base sin entrenar) | 4,12 B | no disponible | 0 de 73 en primer intento; 22 de 126 tras reparacion (2 iteraciones) | openmdw-1.1 | Hub: BF16 |
| emkey1/Gemma-4-12B-Aether-GGUF | 12 B (aprox., segun nombre) | no disponible | no disponible | no disponible | Hub: GGUF |
| emkey1/Qwen4-35B-A3B-Aether-GGUF | 35 B totales / 3 B activos (segun nombre) | no disponible | no disponible | no disponible | Hub: GGUF |

## Limitaciones y advertencias
- Especializacion estrecha: el modelo es un especialista en Aether; si se le pide Python con el formato de sus prompts de entrenamiento, suele responder en Aether. Para usos generales se recomienda el modelo base de NVIDIA.
- Soporte de servidor limitado: requiere una build modificada de llama.cpp o el fork de vLLM indicado por NVIDIA; no funcionaba en lanzamientos oficiales en el momento de publicar la model card (2026-12-28).
- Rendimiento inferior con dos iteraciones: la configuracion sugerida por NVIDIA (dos iteraciones) resuelve notablemente menos tareas (73 frente a 88 en primer intento); se recomienda usar tres o cuatro.
- Modo thinking: con thinking activado el primer intento resuelve menos tareas (782 frente a 858 sobre 1.022) y consume diez veces mas tokens; solo compensa si se permite reparacion y se puede esperar.
- Idiomas: solo ingles; no se garantiza calidad en castellano ni en otros idiomas.
- Riesgo de alucinacion en APIs: al tratarse de un lenguaje nuevo, el modelo puede generar construcciones proximas a Aether pero invalidas, especialmente en suites held-out (por ejemplo, especificacion: 5 de 12 en primer intento).
- Licencia openmdw-1.1: conviene revisar sus terminos antes de uso comercial; la model card la etiqueta como "other".
- Longitud de contexto no publicada: no debe asumirse una ventana larga para tareas de contexto extenso.
- Sesgos: no se ha publicado informacion sobre sesgos del modelo base ni del fine-tune.

## Enlaces
- Hub (este repositorio, GGUF 4 bits): https://huggingface.co/emkey1/Dory2.0-4B-Aether-GGUF
- Repositorio con pesos completos 16 bits: https://huggingface.co/emkey1/Dory2.0-4B-Aether
- Modelo base de NVIDIA (BF16): https://huggingface.co/nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16
- Repositorio del lenguaje Aether: https://github.com/emkey1/aether
- Licencia openmdw-1.1: https://openmdw.ai/license/1-1/
- Otros fine-tunes de la serie: https://huggingface.co/emkey1/Gemma-4-12B-Aether-GGUF y https://huggingface.co/emkey1/Qwen4-35B-A3B-Aether-GGUF
