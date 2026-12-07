# conanWinner/vku-schedule-qwen3-0.6b

## Resumen

VKU Schedule – Qwen3-0.6B es un modelo de lenguaje especializado en la conversion de peticiones de horario de estudiantes universitarios, escritas en vietnamita, a un objeto JSON estructurado (version 2.0) que consume un motor de generacion automatica de horarios. Lo desarrolla el usuario conanWinner, aparentemente en el contexto de la Universidad de Vietnam y Corea (VKU), y parte del modelo base Qwen/Qwen3-0.6B, sobre el que se aplico un ajuste fino con LoRA de rango 32 que posteriormente se fusiono en los pesos originales.

El modelo resuelve un problema muy concreto de ingenieria de software: transformar lenguaje natural informal (incluido teencode, abreviaturas de asignaturas y nombres de profesores sin diacriticos) en restricciones legibles por maquina, con campos para preferencias, prohibiciones, limites y relaciones de orden entre asignaturas. Con 596 millones de parametros y un contexto heredado de Qwen3-0.6B, esta disenado para ejecutarse en hardware muy modesto, incluso en CPU, lo que lo hace relevante para desplegar asistentes de planificacion academica a bajo coste.

La relevancia actual radica en su enfoque de salida estructurada y su evaluacion sobre conjuntos gold anotados manualmente, con metricas de exactitud por conjunto completo (set-exact) y F1 a nivel de atomo, ademas de una version GGUF de 8 bits que permite inferencia sin PyTorch. Es un ejemplo de ajuste fino pequeno y orientado a tarea, no un modelo de proposito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen3-0.6B) |
| Parametros totales | 596.049.920 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada de Qwen3-0.6B; no se especifica en la model card) |
| Tipos de cuantizacion | fp16 (pesos principales, 1.137 MB), fp32 para CPU con transformers, GGUF 8 bits (610 MB) |
| Idiomas soportados | vietnamita (vi) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo principal), GGUF (repo separado) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino supervisado del Qwen3-0.6B, un transformer decoder-only de la familia Qwen3. El ajuste se realizo con LoRA de rango 32, tasa de aprendizaje 0.0002, 3 epocas y precision fp16, y los adaptadores se fusionaron en el modelo base, por lo que el repositorio contiene pesos completos y no un adaptador separado. No se documenta el numero de tokens de entrenamiento ni la composicion exacta del dataset, aunque la model card indica que se generaron peticiones sinteticas a partir de un libro de trabajo con 38 tipos de restricciones, frases naturales generadas por script y frases reescritas por un LLM.

La innovacion principal no es arquitectonica sino de formato: el modelo aprende a emitir exclusivamente un objeto JSON valido con un esquema fijo (version 2.0, lista de constraints con prefer, avoid, limit, relation, scope y level, mas una lista unsupported para peticiones no representables). La generacion recomendada es greedy, con parada en el token de fin de turno, y el autor advierte que conviene validar la salida contra un esquema y disponer de un plan de contingencia ante JSON malformado. La version main (R4) se reentreno desde el modelo base e incorpora frases reescritas por LLM, teencode, abreviaturas y nombres sin diacriticos; existe una revision anterior etiquetada como r2.

## Capacidades

- Generacion de JSON estructurado a partir de peticiones de horario en vietnamita, con esquema version 2.0.
- Extraccion de restricciones de tipo preferencia y prohibicion sobre turno (manana/tarde), dia, profesor, zona y hora.
- Extraccion de limites numericos (dias por semana, asignaturas por dia, sesiones consecutivas).
- Extraccion de relaciones de orden entre asignaturas (por ejemplo, que una asignatura se curse antes que otra).
- Aplicacion de ambito (scope) a una restriccion concreta, limitandola a un dia o a una asignatura.
- Asignacion de nivel de exigencia (must, high) a cada restriccion.
- Deteccion de peticiones no representables y volcado literal en el campo unsupported.
- Transcripcion fiel de nombres de asignaturas y profesores tal como los escribe el estudiante, incluidos teencode y formas sin diacriticos.
- Generacion determinista con decodificacion greedy y plantilla de chat sin modo de razonamiento (enable_thinking=False).
- No dispone de capacidades de vision, audio, tool calling ni razonamiento multi-paso; su alcance es la tarea de conversion a JSON.

## Casos de uso

- Asistente de planificacion academica en el portal del estudiante: el modelo recibe la peticion en lenguaje natural y devuelve el JSON de restricciones que alimenta el motor de horarios, con latencia de 2,7 s por frase en una GTX 1650 de 4 GB.
- Despliegue en CPU sin GPU dedicada: mediante la version GGUF de 8 bits y llama-cpp-python se obtienen 4,2 s por frase en un i5-11400H de 6 hilos, lo que permite ofrecer el servicio en servidores sin acelerador.
- Normalizacion de entradas informales en ventanillas de atencion: el modelo maneja teencode, abreviaturas de asignaturas y nombres de profesores sin diacriticos, con un 88 % de acierto sobre 40 frases de prueba escritas a mano.
- Preprocesado en pipelines de matricula: integrado como primer paso de un flujo que valida el JSON contra un esquema y luego resuelve el horario, reduciendo el trabajo manual de transcripcion de solicitudes.
- Prototipado rapido de interfaces conversacionales: al ser un modelo de 0,6 B con licencia Apache 2.0, se puede incrustar en demos y entornos de desarrollo sin coste de licencia ni infraestructura dedicada.
- Generacion de datos de prueba para el motor de horarios: el modelo produce JSON de restricciones variadas que sirven para validar el planificador ante casos limite (limites por dia, relaciones de orden, restricciones con ambito).
- Investigacion sobre salida estructurada en modelos pequenos: sirve como referencia de ajuste fino con LoRA fusionado y evaluacion set-exact sobre un dominio cerrado.

## Benchmarks y rendimiento

Los datos publicados en la model card corresponden a la ronda R4 y miden exactitud de conjunto completo (el JSON entero debe ser correcto), no benchmarks academicos estandar.

| Metrica | Resultado |
|---|---|
| Gold dev (30 frases) | 90 % |
| Gold test (50 frases) | 84 % (IC 95 %: 74-94 %) |
| Frases largas de test | 16/19 |
| F1 a nivel de atomo | 0,970 |
| Test de 2.867 frases (set-exact) | 0,962 |
| Frases con teencode, abreviaturas y nombres sin diacriticos (40 frases), entrada original | 88 % |
| Mismas 40 frases, tras normalizar teencode | 92 % |
| Latencia en GTX 1650 4 GB (medida en R2) | 4,4 s por frase |
| Latencia en GPU con transformers (R4) | 2,7 s por frase |
| Latencia en CPU con transformers | 16,5 s por frase |
| Latencia en CPU con GGUF 8 bits | 4,2 s por frase (80/80 frases gold identicas) |

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor advierte que el conjunto de 40 frases informales es pequeno y que parte de sus errores se revisaron antes de construir los datos de R4, por lo que las cifras del 88 % y 92 % son optimistas.

## Requisitos de hardware

- VRAM estimada: los pesos en fp16 ocupan 1.137 MB, por lo que la inferencia cabe holgadamente en GPU con 2 GB o mas; en la practica se ha probado en una GTX 1650 de 4 GB.
- GPU recomendadas: cualquier GPU NVIDIA con soporte CUDA y al menos 2-3 GB de VRAM; no se requiere A100 ni H100. Tambien funciona en GPU integradas si el runtime lo permite.
- Cabe en GPU de consumo: si, en GTX 1650, RTX 3050, RTX 4060 y modelos superiores; el cuello de botella es la latencia, no la memoria.
- Opciones de despliegue: transformers con device_map="auto" para GPU; transformers en fp32 para CPU; llama-cpp-python con la version GGUF de 8 bits para CPU sin PyTorch. No se documenta soporte para vLLM, TGI u Ollama.
- Latencia y throughput: 2,7 s por frase en GPU con transformers, 4,2 s por frase en CPU con GGUF 8 bits y 16,5 s por frase en CPU con transformers fp32, medidos sobre 80 frases gold en un i5-11400H de 6 hilos.
- Almacenamiento: repositorio de 2,4 GB; la version GGUF ocupa 610 MB.

## Comparativa con modelos similares

El autor publica cinco modelos del mismo proyecto, entrenados con los mismos datos y la misma receta, lo que permite una comparacion directa dentro del dominio.

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| VKU Schedule Qwen3-0.6B (este) | 596 M | no disponible | Ajuste fino de Qwen3-0.6B, LoRA r=32 fusionado | Apache 2.0 | Hugging Face, safetensors y GGUF |
| VKU Schedule Qwen2.5-0.5B | no disponible | no disponible | Misma receta sobre Qwen2.5-0.5B | no disponible | Hugging Face |
| VKU Schedule Qwen2.5-1.5B | no disponible | no disponible | Misma receta sobre Qwen2.5-1.5B | no disponible | Hugging Face |
| VKU Schedule Qwen3.5-0.8B | no disponible | no disponible | Misma receta sobre Qwen3.5-0.8B | no disponible | Hugging Face |
| VKU Schedule ViT5-base | no disponible | no disponible | Ajuste fino sobre ViT5-base | no disponible | Hugging Face |

La model card no incluye una tabla comparativa de resultados entre estos cinco modelos, por lo que no es posible establecer cual rinde mejor en las metricas publicadas. Frente a modelos de proposito general del mismo tamano, este modelo no compite en conocimiento general ni en razonamiento abierto: su ventaja es la adherencia estricta al esquema JSON del dominio y su coste de inferencia minimo.

## Limitaciones y advertencias

- Dominio cerrado: solo cubre el contexto de horarios academicos de VKU (asignaturas, zonas, turnos, sesiones); las frases fuera de ese ambito pueden producir JSON incorrecto.
- Errores conocidos: omision de restricciones por asignatura en frases largas y delimitacion imprecisa del campo unsupported.
- Riesgo de JSON malformado: aunque el autor indica que es raro, recomienda validar la salida contra un esquema y prever un plan de contingencia en produccion.
- Cifras optimistas: el conjunto de 40 frases informales es pequeno y parte de sus errores se revisaron antes de generar los datos de R4.
- Intervalos de confianza amplios: el conjunto gold de test tiene solo 50 frases, con un IC del 74-94 %.
- Idioma: solo vietnamita; no se documenta soporte para otros idiomas ni para variantes regionales.
- Datos de entrenamiento no publicados: el dataset de entrenamiento no es publico, lo que limita la reproducibilidad y la auditoria de sesgos.
- Sesgos: no se documenta ninguna evaluacion de sesgos; al estar entrenado con frases sinteticas y reescritas por LLM, puede heredar sesgos de esos generadores.
- Licencia: Apache 2.0 permite uso comercial, pero el modelo base Qwen3-0.6B tiene sus propios terminos que deben verificarse antes de un despliegue comercial.
- Sin soporte documentado para tool calling, agentes, vision ni audio; no debe emplearse fuera de la tarea de conversion a JSON.
- El repositorio no especifica la longitud de contexto efectiva del ajuste, por lo que frases muy largas pueden exceder la ventana practica.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/conanWinner/vku-schedule-qwen3-0.6b
- Version GGUF 8 bits: https://huggingface.co/conanWinner/vku-schedule-qwen3-0.6b-GGUF
- Modelo base Qwen3-0.6B: https://huggingface.co/Qwen/Qwen3-0.6B
- Modelo hermano Qwen2.5-0.5B: https://huggingface.co/conanWinner/vku-schedule-qwen2.5-0.5b
- Modelo hermano Qwen2.5-1.5B: https://huggingface.co/conanWinner/vku-schedule-qwen2.5-1.5b
- Modelo hermano Qwen3.5-0.8B: https://huggingface.co/conanWinner/vku-schedule-qwen3.5-0.8b
- Modelo hermano ViT5-base: https://huggingface.co/conanWinner/vku-schedule-vit5-base
