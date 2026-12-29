# emkey1/Dory2.0-4B-Aether

## Resumen

Dory2.0-4B-Aether es un fine-tune del modelo Dory2.0-4B de NVIDIA (Nemotron Labs), desarrollado por el usuario emkey1, especializado en la generacion de programas en Aether, un lenguaje de programacion pequeno, estaticamente tipado y con efectos explicitos (`fx { }`), contratos (`@pre` / `@post`), registros con metodos, mapas (`Map[Text, T]`) y una API integrada de JSON/TOON. El modelo parte de una arquitectura "looped": repite las capas intermedias entre una y cuatro veces por cada token, un parametro que se elige al arrancar el servidor. Con 4.116.202.816 parametros en pesos completos, es el miembro mas pequeno de la serie Aether del autor, que incluye tambien variantes sobre Gemma 4 12B y Qwen4 35B-A3B.

La relevancia de este lanzamiento es doble: por un lado, demuestra que un modelo de 4B puede adquirir por fine-tuning un lenguaje nuevo que los modelos generales no conocen; por otro, expone una decision de diseno practico sobre los modelos looped (usar tres o cuatro vueltas en lugar de las dos que sugiere NVIDIA para uso general). El modelo se distribuye en safetensors de 16 bits (8,2 GB) para vLLM y en una version GGUF de 4 bits para llama.cpp. La licencia es OpenMDW 1.1 y el unico idioma declarado es el ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer looped (capas intermedias repetidas 1-4 veces por token) |
| Parametros totales | 4.116.202.816 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BF16/16 bits (repo principal); GGUF 4 bits (repo separado) |
| Idiomas soportados | Ingles (en) |
| Licencia | OpenMDW 1.1 (campo `license: other`, `license_name: openmdw-1.1`) |
| Formato de pesos | safetensors (16 bits) y GGUF (4 bits, repo alterno) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de NVIDIA Dory2.0-4B: un transformer con "looping" en el que las capas centrales se ejecutan entre una y cuatro veces por token. El numero de vueltas se configura al iniciar el servidor de inferencia y supone un compromiso directo entre calidad y latencia: mas vueltas producen programas mejores a costa de respuestas mas lentas. No se ha publicado en la informacion disponible el numero exacto de capas, cabezas de atencion ni el tamano del vocabulario.

El fine-tuning se realizo sobre Aether 1.2 (identificador de lenguaje 2026-12-08-11) con prompts que no incluyen guia de lenguaje. La card describe un entrenamiento en dos fases, siendo la segunda repetida con otra semilla para verificar que la mejora no se debia a azar. No se especifica el numero de tokens de entrenamiento ni la composicion del dataset. Tampoco se indica si se empleo RLHF, DPO o solo SFT.

## Capacidades

- Generacion de programas en Aether 1.2 sin guia en el prompt: efectos explicitos, contratos, registros, arrays 2D, mapas y API JSON/TOON.
- Razonamiento iterativo en bucle: la configuracion de tres o cuatro vueltas mejora de forma medible frente a una o dos.
- Reparacion de codigo ante diagnosticos del compilador: hasta dos rondas de reparacion viendo la salida del compilador y la salida observada.
- Modo pensamiento (etiquetas think) opcional: no recomendado por defecto; a cuatro vueltas con pensamiento activado redujo los aciertos en primera iteracion (782 frente a 858 sobre 1.022 tareas frescas) y consumio diez veces mas tokens, aunque tras reparacion alcanzo 113 aciertos frente a 103 en el benchmark de 126 tareas.
- Generacion de texto y conversaciones en ingles.
- Alta fidelidad al formato de prompt de entrenamiento: se observa transferencia involuntaria a Aether cuando se pide Python en ese mismo formato.

## Casos de uso

- Generacion de codigo Aether en pipelines de compilacion: el modelo produce programas que pasan el compilador Aether 1.2 y puede encadenarse con dos rondas de reparacion automatica usando los diagnosticos del compilador.
- Asistencia de programacion en el dominio especifico de Aether: util para desarrolladores que trabajan con el lenguaje en su version 1.2, dado que los modelos generales no lo conocen.
- Procesamiento de datos TOON: la suite hard dedicada a procesamiento de datos TOON alcanza 14 de 14 tras reparacion a cuatro vueltas, lo que lo hace adecuado para tareas de transformacion de estructuras TOON y flujos de memoria.
- Agentes de codigo que requieren correccion por bucle compilador-ejecutor: el ciclo de generacion, compilacion, lectura del diagnostico y regeneracion es el esquema para el que fue disenado y evaluado.
- Evaluacion de modelos looped en investigacion: sirve como banco de pruebas para medir el efecto del numero de vueltas sobre calidad y latencia con un modelo de 4B.
- Despliegue en hardware de consumo: la version GGUF de 4 bits permite ejecutar el modelo en maquinas sin GPUs de datacenter mediante llama.cpp, aunque con el fork requerido.

## Benchmarks y rendimiento

Resultados publicados en la model card con guia desactivada, pensamiento desactivado, temperatura 0, semilla 42, una muestra por tarea y hasta dos rondas de reparacion. Formato: primera iteracion (tras reparacion).

| Suite | Tareas | 1 vuelta | 2 vueltas | 3 vueltas | 4 vueltas |
|---|---:|---:|---:|---:|---:|
| core | 35 | 33 (33) | 32 (34) | 33 (35) | 34 (35) |
| hard: TOON data processing | 14 | 7 (9) | 12 (14) | 12 (13) | 13 (13) |
| hard: other | 5 | 0 (0) | 1 (2) | 4 (4) | 3 (3) |
| algorithms | 19 | 11 (11) | 16 (16) | 17 (17) | 16 (17) |
| **total principal** | **73** | **51 (53)** | **61 (66)** | **66 (69)** | **66 (68)** |
| held-out: surface | 15 | 6 (7) | 8 (11) | 13 (13) | 8 (11) |
| held-out: algorithmic | 14 | 3 (3) | 2 (2) | 5 (6) | 4 (6) |
| held-out: specification | 12 | 1 (1) | 3 (6) | 4 (5) | 4 (6) |
| held-out: TOON / memory streams | 12 | 1 (1) | 4 (5) | 6 (6) | 6 (8) |
| **total held-out** | **53** | **11 (12)** | **17 (24)** | **28 (30)** | **22 (31)** |
| **global** | **126** | **62 (65)** | **78 (90)** | **94 (99)** | **88 (99)** |

Tareas frescas (1.022, primera iteracion, sin guia, 16 bits con vLLM):

| Vueltas | Resueltas de 1.022 |
|---:|---:|
| 1 | 590 (58 %) |
| 2 | 823 (81 %) |
| 3 | 852 (83 %) |
| 4 | 866 (85 %) |

Comparativa con el modelo base sin fine-tunar:

| Modelo | Primera iteracion sin guia | Tras reparacion |
|---|---:|---:|
| Dory2.0-4B original (2 vueltas) | 0 | 22 |
| Dory2.0-4B original con guia de ~14K tokens (4 vueltas) | — | 51 (70) |
| Dory2.0-4B-Aether (4 vueltas) | 88 | 99 |

La diferencia entre tres y cuatro vueltas en tareas frescas es de +1,4 puntos con intervalo de confianza del 95 % de [−0,5; +3,2], no concluyente.

## Requisitos de hardware

- VRAM estimada: aproximadamente 8,2 GB en BF16 para los pesos; el repo GGUF de 4 bits reduce el requisito pero no se especifica el tamano exacto en la informacion disponible.
- GPU recomendadas: NVIDIA A100 o H100 para produccion con vLLM; GPUs de consumo con suficiente VRAM para BF16 (por encima de 10 GB) o cualquier GPU reciente usando GGUF 4 bits.
- Cabe en GPU de consumo: si, siempre en GGUF 4 bits; en 16 bits requiere GPUs consumer de gama alta con 12 GB o mas de VRAM efectiva.
- Opciones de despliegue: vLLM y llama.cpp, ambos mediante forks impulsados por NVIDIA porque ninguna de las dos herramientas habia publicado soporte para Dory2.0 en la fecha de redaccion de la card (2026-12-28). No se menciona Ollama ni TGI.
- Latencia y throughput: no disponibles como cifras absolutas; la card indica que cada vuelta adicional anade coste computacional y que el modo pensamiento multiplico por diez el numero de tokens generados.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Estado de soporte |
|---|---|---|---|---|
| Dory2.0-4B-Aether | 4,12B | No disponible | OpenMDW 1.1 | Requiere forks de vLLM y llama.cpp |
| Dory2.0-4B (NVIDIA, base) | 4,12B | No disponible | No disponible en esta ficha | Requiere los mismos forks |
| Gemma-4-12B-Aether (GGUF) | No disponible | No disponible | No disponible en esta ficha | Variante mayor de la serie Aether |
| Qwen4-35B-A3B-Aether (GGUF) | No disponible | No disponible | No disponible en esta ficha | Variante MoE mayor de la serie Aether |

La comparativa con el modelo base es la mas informativa: sobre el benchmark de 126 tareas, el fine-tune resuelve 88 en primera iteracion frente a 0 del modelo sin entrenar, y 99 tras reparacion frente a 22. El modelo base con una guia de alrededor de 14.000 tokens en el prompt alcanza 51 (70) a cuatro vueltas, por debajo del fine-tune sin guia.

## Limitaciones y advertencias

- Especialista en Aether: cuando se le pide Python en el formato de sus prompts de entrenamiento, responde habitualmente en Aether. La card indica literalmente que ha perdido en gran medida la capacidad de Python en ese formato y recomienda usar el modelo original de NVIDIA para cualquier tarea distinta de Aether.
- Requiere servidores modificados: sin los forks de vLLM o llama.cpp citados por NVIDIA, el modelo no se ejecuta correctamente.
- Configuracion de vueltas: con dos vueltas el rendimiento es claramente inferior al configurado con tres o cuatro; las herramientas de despliegue no fijan esto por defecto.
- Modo pensamiento: activado reduce la tasa de acierto en primera iteracion y multiplica por diez el consumo de tokens; ademas comete cuatro veces mas errores de compilacion, a menudo `println` fuera de bloque `fx`. Solo tiene sentido con reparacion automatica.
- Idiomas: unicamente ingles; no se declara soporte para castellano ni otros idiomas.
- Contexto: no se publica la longitud maxima de ventana, lo que impide planificar tareas largas o evaluar el impacto de prompts extensos.
- Repeticion de entrenamiento no recuperable: la segunda fase se repitio con otra semilla y el modelo publicado es el primero, elegido antes de puntuar el segundo.
- Datos de contexto: el benchmark de tareas frescas esta cerca del estilo de los pares de entrenamiento; el benchmark de 126 tareas es el test mas duro.
- Sesgos: no se han publicado analisis de sesgos ni evaluaciones de seguridad.
- Uso comercial: permitido bajo OpenMDW 1.1, pero conviene revisar los terminos completos de la licencia y las obligaciones que impone sobre modelos derivados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/emkey1/Dory2.0-4B-Aether
- Version GGUF 4 bits: https://huggingface.co/emkey1/Dory2.0-4B-Aether-GGUF
- Fine-tune mayor sobre Gemma 4 12B: https://huggingface.co/emkey1/Gemma-4-12B-Aether-GGUF
- Fine-tune mayor sobre Qwen4 35B-A3B: https://huggingface.co/emkey1/Qwen4-35B-A3B-Aether-GGUF
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16
- Repositorio del lenguaje Aether: https://github.com/emkey1/aether
- Licencia OpenMDW 1.1: https://openmdw.ai/license/1-1/
