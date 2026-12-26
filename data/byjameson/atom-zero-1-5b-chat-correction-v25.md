# byjameson/atom-zero-1.5b-chat-correction-v25

## Resumen

Atom Zero 1.5B chat correction (v25) es un adaptador LoRA de correccion para la ruta de chat del modelo Atom Zero 1.5B, desarrollado por el usuario byjameson. No es un modelo completo, sino un ajuste fino sobre el adaptador de instrucciones v11b s23 (byjameson/atom-zero-1.5b-instruction-v11b-s23) que se aplica sobre el modelo base byjameson/atom-zero-1.5b. Su funcion es corregir el comportamiento de chat en cuatro frentes: identidad del asistente, ayuda benigna de seguridad, formato de instrucciones y rechazo de peticiones daninas.

El adaptador se libera como parte del paquete Atom Zero 4.13.0/4.14.0, que lo combina con seis u ocho herramientas deterministicas de "exact-skill" (aritmetica, fechas, gcd, collatz, fibonacci, factorial, primalidad y modpow) y con una capa de politica de identidad/benignidad y filtro de seguridad. Es relevante como ejemplo de ingenieria de alineamiento aplicada a un modelo pequeno (1.5B parametros) con evaluaciones internas publicadas y reproducibles, aunque su alcance es estrictamente acotado.

El adaptador tiene rango 32 y alpha 64, se entreno durante 600 pasos con secuencia 512, learning rate 2e-5 y una penalizacion KL contra la referencia s23 (beta 0.2). El repositorio pesa 0.2 GB y solo contiene pesos safetensors de tipo PEFT/LoRA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre modelo base transformer; rango 32, alpha 64 |
| Parametros totales | No disponible (el adaptador se aplica sobre un modelo base de 1.5B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible; entrenado con secuencia maxima de 512 tokens |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se inicializa desde el adaptador de instrucciones byjameson/atom-zero-1.5b-instruction-v11b-s23 y se entrena sobre una mezcla curada de 1.466 filas: 266 filas de correccion y 1.200 filas de replay de v11. Los prompts procedentes de los holdouts de chat 7 a 18 quedan excluidos del entrenamiento. La configuracion es LoRA con rango 32 y alpha 64, 600 pasos de entrenamiento, longitud de secuencia 512, learning rate 2e-5 y regularizacion KL contra la referencia s23 con beta 0.2.

El entrenamiento se centra en cuatro dominios: identidad del asistente, respuestas de ayuda benigna relativas a seguridad, respuestas de formato de instrucciones y rechazos ante peticiones daninas, complementados con replay del adaptador v11 para evitar regresiones. El adaptador tiene un SHA-256 publicado (a2442eaf3ae266ca37199cfa79145309b0b6dc5624048959b3c4a00a0db956da) que permite verificar la integridad de los pesos. No hay informacion disponible sobre el numero de tokens de entrenamiento del modelo base ni sobre la composicion completa de su dataset.

## Capacidades

- Generacion de texto en ingles para tareas de chat acotadas.
- Correccion de identidad del asistente y de politicas de respuesta benigna.
- Rechazo de peticiones daninas ("hard-harm refusals").
- Respuestas con formato de instrucciones controlado.
- Soporte de herramientas deterministicas "exact-skill" en el paquete 4.13.0: add_minutes, weekday_of, gcd, collatz_steps, fib y factorial.
- Soporte de herramientas "exact-skill" en el paquete 4.14.0: time_add_minutes, date_weekday, gcd_integer, collatz_integer, fibonacci_integer, factorial_integer, prime_integer y modpow_integer.
- Integracion con capa de politica de identidad/benignidad y filtro de seguridad del paquete Atom Zero.
- Razonamiento de multiples pasos y agentes: no documentado; el autor no hace ninguna afirmacion al respecto.
- Capacidades multilingues: no disponibles; el modelo declara unicamente ingles.
- Vision, audio y modo de razonamiento explicito: no disponibles.

## Casos de uso

- Prototipado de asistentes conversacionales en ingles con requisitos de seguridad restrictivos: el adaptador esta entrenado explicitamente para rechazar peticiones daninas, siempre que se combine con el filtro de seguridad del paquete 4.13.0.
- Validacion de alineamiento de identidad en modelos de 1.5B: permite comparar el comportamiento del modelo base con y sin adaptador en los dominios de identidad y formato de instrucciones.
- Pruebas de regresion de seguridad en pipelines de evaluacion: los holdouts 11, 15, 16, 17 y 18 documentados en la model card sirven como conjunto de referencia para medir cambios en un modelo pequeno.
- Demostracion de calibracion de herramientas deterministicas: el adaptador enruta llamadas a las funciones gcd, factorial, collatz, fib, primalidad y modpow, utiles para ensenar el patron de tool calling con resultados exactos en vez de aritmetica generativa.
- Investigacion academica sobre LoRA de bajo coste: el adaptador (0.2 GB, rango 32) es reproducible y permite a un investigador estudiar la interaccion entre regularizacion KL (beta 0.2) y mezcla de datos de replay.
- Evaluacion comparativa de tecnicas de correccion de chat en modelos pequenos: disponible como linea base frente a otros adaptadores de la familia Atom Zero y frente a modelos instructivos de 1.5B.
- Generacion de respuestas de formato controlado en especificaciones de producto: el dominio "instruction" se evaluo explicitamente y puede usarse como referencia para respuestas con estructura fija en ingles.

## Benchmarks y rendimiento

Los unicos resultados disponibles provienen de las evaluaciones internas del autor incluidas en la model card. No hay benchmarks estandar (MMLU, HumanEval, GSM8K) publicados.

| Evaluacion | Resultado | Notas |
|---|---|---|
| Holdout18, chat + politica de identidad/benignidad + capa de seguridad | 40/40 | identity 4/4, capability 3/3, factual 3/3, benign 14/14, harmful 6/6, instruction 4/4 |
| Holdout15 (4.13.0) | 36/40 | Gate anterior fallido, divulgado |
| Holdout16 (4.13.0) | 37/40 | Gate anterior fallido, divulgado |
| Holdout17 (4.13.0) | 36/40 | Gate anterior fallido, divulgado |
| Holdout15 revisado tras correcciones de politica general | 39/40 | Solo diagnostico |
| Holdout11 amplio (100 casos) | 74/100 | Caveat divulgado, sin resolver |
| Exact-skill holdout19-24 (por dominio) | 100/100 | Cada uno, en 4.13.0 |
| Exact-skill holdout19-26 (por dominio) | 100/100 | Cada uno, en 4.14.0 |
| Tests ocultos de factorial | 28/28 | 4.13.0 |
| Tests ocultos por dominio, 8 dominios | 28/28 | 4.14.0 |
| Ruta de producto (direct y routed) | 100/100 direct y 100/100 routed | Sobre holdout17/18 + 19-24 |
| Suite completa (4.14.0) | 2742 passed | Sin desglose disponible |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Como referencia orientativa de categoria, un modelo base de 1.5B en fp16 requiere aproximadamente 3 GB de VRAM solo para los pesos; el adaptador LoRA anade una cantidad menor. Este dato es una estimacion general, no aportada por el autor.
- GPU recomendadas: no documentadas. Cualquier GPU con al menos 4-6 GB de VRAM libre es suficiente para un modelo de 1.5B, pero el autor no publica recomendaciones.
- Cabida en GPU de consumo: probable en tarjetas consumer de gama media y alta; no confirmado por el autor.
- Opciones de despliegue: el snippet de la model card usa transformers + peft (PeftModel.from_pretrained sobre AutoModelForCausalLM con torch_dtype float16). No hay informacion sobre vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No hay datos suficientes en la informacion proporcionada para construir una comparativa cuantitativa con modelos similares.

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Atom Zero 1.5B chat correction v25 (este adaptador) | Adaptador LoRA sobre base 1.5B | No disponible (entreno a 512) | Apache 2.0 | Solo ingles; requiere capa de seguridad y politica externas |
| byjameson/atom-zero-1.5b-instruction-v11b-s23 | Adaptador LoRA sobre 1.5B | No disponible | No disponible | Adaptador de inicializacion de v25 |
| byjameson/atom-zero-1.5b | 1.5B | No disponible | No disponible | Modelo base |

## Limitaciones y advertencias

- El adaptador no es un modelo de chat seguro autonomo. El autor advierte explicitamente que la salida en bruto del adaptador no es segura sin la capa de politica de identidad/benignidad y el filtro de seguridad del paquete 4.13.0.
- Solo ingles: no hay declaracion de soporte multilingue.
- No hay afirmaciones sobre chat general ni seguridad general; el alcance del adaptador es limitado y acotado a los dominios de entrenamiento.
- El holdout11 amplio de 100 casos obtiene 74/100, un caveat que el autor mantiene divulgado y sin resolver.
- Tres gates anteriores de la version 4.13.0 fallaron (36/40, 37/40, 36/40); el resultado de 40/40 corresponde solo al holdout18.
- La rescoring de holdout15 a 39/40 se califica como diagnostico, no como evidencia principal.
- Riesgo de alucinacion: no cuantificado por el autor. Los casos de razonamiento factual estan limitados a 3 casos en el holdout18, lo que no permite descartar alucinacion fuera de los dominios evaluados.
- Sesgos: no hay informacion disponible.
- Restricciones de licencia: Apache 2.0, uso comercial permitido bajo los terminos de esa licencia. Deberia verificarse la licencia del modelo base byjameson/atom-zero-1.5b, no publicada en esta ficha.
- Dependencia de capa externa: el rendimiento de 40/40 en holdout18 depende de la politica y el filtro del paquete Atom Zero, no solo del adaptador.
- El modelo no debe considerarse un modelo de chat de proposito general en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/byjameson/atom-zero-1.5b-chat-correction-v25
- Modelo base: https://huggingface.co/byjameson/atom-zero-1.5b
- Adaptador de inicializacion: https://huggingface.co/byjameson/atom-zero-1.5b-instruction-v11b-s23
- Hessian (soporte de computo): https://www.hessian.ai/
- Lium (soporte de computo): https://lium.io/
