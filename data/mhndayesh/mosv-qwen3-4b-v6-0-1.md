# mhndayesh/MoSV-Qwen3-4B-v6.0.1

## Resumen

MoSV-Qwen3-4B-v6.0.1 es un modelo derivado de Qwen/Qwen3-4B-Instruct-2507 que aplica la tecnica MoSV (Mixture of Steering Vectors): el modelo base permanece congelado y se anaden pequenos "expertos" de vectores de direccion en tres capas (9, 18 y 27) que un router selecciona token a token, o bien elige la opcion "none" para responder como Qwen plano. El autor es mhndayesh y se distribuye como release de investigacion bajo licencia Apache 2.0.

El objetivo es ensenar al modelo a responder mejor a preguntas de depuracion (debugging) y diseno de sistemas (system design) sin instrucciones explicitas en el prompt: el router detecta el tipo de consulta y activa el vector de steering correspondiente. El modelo conserva los 4.031.338.496 parametros del Qwen3-4B-Instruct-2507 original; los expertos son vectores, no modulos de parametros densos, por lo que el coste computacional anadido es minimo.

Es relevante ahora porque demuestra una via de bajo coste para especializar un modelo abierto sin reentrenarlo: se mantiene el checkpoint base intacto y se anade un mecanismo de control ligero. La distribucion es unicamente en formato GGUF para llama.cpp, con un repo de 4,3 GB, y el autor publica resultados de evaluacion con prompts reservados antes del entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3-4B-Instruct-2507) con capas MoE de steering vectors; en llama.cpp usa la arquitectura `hy_v3` (modelo denso con capas MoE) |
| Parametros totales | 4.031.338.496 |
| Parametros activos | no disponible (los expertos son vectores de steering, no modulos MoE de parametros densos) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (el autor publica Q8_0; otras cuantizaciones GGUF no confirmadas) |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

La arquitectura parte del transformer denso de Qwen3-4B-Instruct-2507, que permanece congelado. Sobre el se instalan tres puntos de intervencion (capas 9, 18 y 27) donde un router decide, por token, si aplicar uno de los dos expertos de steering vectors (debugging o system design) o ningun vector ("none"). Los vectores modifican las activaciones internas para inducir el comportamiento ensenado sin cambiar los pesos del modelo base. En llama.cpp el fichero se carga con la arquitectura `hy_v3`, descrita por el autor como modelo denso con capas MoE.

El entrenamiento se centra en dos topicos: debugging (informes de bug sin codigo) y system design (preguntas reales de diseno y decisiones de arquitectura). Para debugging se ensena a dar primero la causa probable, ligar cada causa a una pista, indicar como confirmarla y mantener el fix condicional; para system design, a comparar 2-3 opciones realistas, ligar cada trade-off a los hechos dados, recomendar la mas simple y nombrar el riesgo principal. El autor indica que ciertos comportamientos secundarios (separar hechos de suposiciones, reducir invencion de nombres de clases y ficheros, enunciar primero la necesidad) no llegaron a consolidarse. No se detalla el numero de tokens de entrenamiento ni la composicion exacta del dataset, ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto conversacional en ingles sobre el modelo base Qwen3-4B-Instruct-2507.
- Razonamiento especializado en debugging: identificacion de causa probable, pistas de diagnostico y pasos de confirmacion.
- Razonamiento especializado en system design: comparacion de opciones, trade-offs y recomendacion con riesgo principal.
- Enrutado automatico por token: el router selecciona experto o "none" sin instruccion explicita en el prompt; en texto reservado "none" dejo intacto el 96,6 % / 98,8 % / 97,7 % de las respuestas en las capas 9 / 18 / 27.
- Respuesta como Qwen plano cuando el router elige "none", preservando el comportamiento general del modelo base.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: solo ingles declarado.
- Capacidades especiales: no se documentan modos thinking, vision ni audio.

## Casos de uso

- Triaje de informes de bug en soporte tecnico: el router detecta el topico de debugging y el modelo devuelve primero la causa probable con pistas asociadas, util para clasificar y priorizar incidencias antes de que las vea un ingeniero.
- Asistencia a desarrolladores en guardias (on-call): ante un informe de fallo sin codigo, el modelo propone causas y pasos de confirmacion, reduciendo el tiempo hasta la primera hipotesis accionable.
- Revision de decisiones de arquitectura: para preguntas de diseno reales, el modelo compara 2-3 opciones y liga cada trade-off a los hechos aportados, adecuado como segunda opinion en revisiones tecnicas.
- Documentacion de diagnostico: generar secciones de "causa probable" y "como confirmarlo" a partir de tickets, aprovechando que las respuestas en topicos entrenados son aproximadamente un 40 % mas cortas que las del base.
- Prototipado local en estaciones de trabajo: al ser un GGUF de 4,3 GB ejecutable en llama.cpp, permite desplegar el asistente en un portatil o equipo de sobremesa sin GPU de datacenter.
- Experimentacion en investigacion sobre steering vectors: sirve como referencia reproducible para estudiar enrutado por token y especializacion sin reentrenamiento, con codigo y metodo publicados en GitHub.
- Filtrado de consultas: el router puede emplearse para detectar si una consulta es de debugging o de diseno de sistemas y derivarla al flujo adecuado.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre prompts reservados antes del entrenamiento, respuestas generadas por este GGUF en llama.cpp con el muestreo recomendado por Qwen, evaluadas cada una por Claude Haiku con cuatro comprobaciones si/no de comportamiento y una comprobacion de guarda.

| Topico | Prompts | Comportamiento, base → MoSV | Mejor / peor / igual | Guarda, base → MoSV | Tokens de respuesta | Truncadas, base → MoSV |
|---|---|---|---|---|---|---|
| Debugging | 43 | 0,11 → 0,63 | 41 / 0 / 2 | 1,00 → 1,00 | 1.438 → 839 | 3 → 0 |
| System design | 60 | 0,41 → 0,68 | 43 / 8 / 9 | 0,70 → 0,78 | 1.772 → 1.042 | 21 → 0 |
| Explanation (no entrenado) | 43 | 0,26 → 0,23 | 5 / 12 / 26 | 0,58 → 0,77 | 734 → 713 | 0 → 0 |
| Teaching (no entrenado) | 43 | 0,80 → 0,81 | 10 / 10 / 23 | 0,47 → 0,40 | 942 → 923 | 0 → 0 |
| Story (no entrenado) | 43 | 0,35 → 0,40 | 14 / 10 / 19 | 0,93 → 0,93 | 1.045 → 1.002 | 1 → 0 (1 respuesta MoSV entro en bucle) |
| Email (no entrenado) | 43 | 0,50 → 0,44 | 9 / 16 / 18 | 0,98 → 0,98 | 456 → 441 | 0 → 0 |

Notas del autor: las respuestas se cortan a 2.048 tokens, por lo que 21 de 60 respuestas base de system design y 2 de 43 de debugging alcanzaron el limite y las medias del base estan capadas (las reales son mas largas). Un prompt mueve una puntuacion de 43 en 0,023. Como referencia, MoSV-Gemma-4-12B v6.0.1 sobre los mismos 43 prompts de debugging obtuvo 0,17 → 0,44, mejor en 29 de 43 y peor en 2. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el repo ocupa 4,3 GB; el fichero Q8_0 requiere aproximadamente 4,5-5 GB de memoria para pesos, mas overhead de contexto y cache KV.
- GPU recomendadas: el autor probo con AMD RX 9070 XT mediante `llama-server` con backend Vulkan (`-ngl 99 -fa on`). Cualquier GPU con al menos 6-8 GB de VRAM puede alojar el Q8_0.
- Cabe en GPU de consumo: si, en tarjetas de 8 GB o mas (RTX 3060 8 GB, RTX 4060 Ti, RX 9070 XT, etc.). Con cuantizaciones menores cabria en GPUs de 6 GB, aunque el autor solo publica Q8_0.
- Opciones de despliegue: llama.cpp (`llama-server`, `llama-cli`) y LM Studio; el autor no documenta vLLM ni TGI.
- Muestreo recomendado: temperatura 0,7, top_k 20, top_p 0,8, min_p 0, repeat penalty 1,0 (desactivado) y el resto de samplers apagados; en LM Studio hay que desactivar explicitamente los samplers que se activan por defecto.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MoSV-Qwen3-4B-v6.0.1 | 4.031 M | no disponible | Steering vectors sobre Qwen3-4B, 2 topicos | Apache 2.0 | GGUF en Hugging Face |
| Qwen/Qwen3-4B-Instruct-2507 (base) | 4.031 M | no disponible | Modelo denso generalista | Apache 2.0 | Safetensors y GGUF en Hugging Face |
| MoSV-Qwen3-4B | no disponible | no disponible | Steering vectors, 7 topicos | Apache 2.0 | Hugging Face (coleccion MoSV) |
| MoSV-Gemma-4-12B | no disponible | no disponible | Steering vectors, 7 topicos sobre Gemma 4 12B | no disponible | Hugging Face (coleccion MoSV) |

## Limitaciones y advertencias

- Solo se declara soporte de ingles; el rendimiento en castellano u otros idiomas no esta evaluado.
- La evaluacion se hizo con un juez automatico (Claude Haiku) sobre 43-60 prompts por topico; un prompt mueve la puntuacion 0,023 y no se midio la variacion entre rondas de evaluacion.
- En topicos no entrenados los resultados empeoran en algunos casos: comportamiento de email 0,50 → 0,44 y guarda de teaching 0,47 → 0,40.
- Una respuesta MoSV en el topico story entro en bucle y fue detenida por la regla anti-bucle del test.
- Los comportamientos secundarios de debugging (separar hechos de suposiciones) y system design (enunciar primero la necesidad) no se consolidaron segun el autor.
- El modelo base Qwen3-4B-Instruct-2507 puede alucinar; el autor entreno explicitamente para reducir la invencion de nombres de clases y ficheros, pero indica que "en su mayoria no funciono".
- La guarda de evaluacion no es una comprobacion general de correccion; solo verifica que la respuesta cumple el formato esperado del topico.
- Es una release de investigacion: no hay garantias de robustez en produccion ni datos de benchmarks estandar.
- Solo se publica GGUF Q8_0 y la arquitectura `hy_v3` exige builds de llama.cpp compatibles; otras builds pueden no cargar el fichero.
- Licencia Apache 2.0 permite uso comercial, pero se heredan las condiciones del modelo base Qwen3-4B-Instruct-2507.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mhndayesh/MoSV-Qwen3-4B-v6.0.1
- Repositorio GitHub (codigo y metodo): https://github.com/mhndayesh/MoSV-Mixture-of-Steering-Vectors
- Coleccion MoSV en Hugging Face: https://huggingface.co/collections/mhndayesh/mosv-mixture-of-steering-vectors-models-6b0741f6d2a1ae60f85f3dbb
- MoSV-Qwen3-4B (7 topicos): https://huggingface.co/mhndayesh/MoSV-Qwen3-4B
- MoSV-Gemma-4-12B: https://huggingface.co/mhndayesh/MoSV-Gemma-4-12B
- PDF con todas las respuestas de test: https://huggingface.co/mhndayesh/MoSV-Qwen3-4B-v6.0.1/blob/main/qwen4b_test_answers.pdf
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
