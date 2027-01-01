# byjameson/atom-zero-1.5b-chat-correction-v25

## Resumen

Atom Zero 1.5B chat correction (v25) es un adaptador LoRA de corrección del camino de chat del modelo base `byjameson/atom-zero-1.5b`, publicado por el usuario byjameson. No es un modelo independiente: se carga sobre el modelo base y se combina con una capa de política de identidad y seguridad denominada Atom Zero 4.14.0, que incluye ocho herramientas deterministas de "exact-skill".

El adaptador se inicializa desde el adaptador de instrucciones `instruction-v11b-s23` y se entrena con una mezcla curada de identidad, ayuda benigna, formato de instrucciones, rechazos de daño grave y repetición de datos de v11. La versión 4.14.0 lo empareja con herramientas deterministas para aritmética y fechas, lo que permite resolver tareas exactas sin depender de la generación libre del modelo.

Es relevante ahora como ejemplo de un enfoque de seguridad y control de comportamiento muy acotado en modelos pequeños: el autor documenta explícitamente los fallos de versiones anteriores y advierte de que el adaptador sin la capa de seguridad asociada no es un modelo de chat seguro. El repositorio del adaptador ocupa 0,2 GB y el modelo base registrado en la documentación de arquitectura tiene 63.027.047 parámetros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre el modelo base byjameson/atom-zero-1.5b; la arquitectura del LM se documenta como "Modern block + Muon" |
| Parametros totales | Adaptador LoRA: no disponible; modelo base en la documentación de arquitectura: 63.027.047 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens en entrenamiento (seq 512); longitud de contexto de inferencia: no disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador LoRA, libreria peft) |

Hiperparámetros del adaptador: rango 32, alpha 64, 600 pasos, secuencia de 512, learning rate 2e-5, referencia KL sobre s23 con beta 0,2. SHA-256 del adaptador: `a2442eaf3ae266ca37199cfa79145309b0b6dc5624048959b3c4a00a0db956da`.

## Arquitectura y entrenamiento

El adaptador es un LoRA PEFT de rango 32 y alpha 64 inicializado desde `byjameson/atom-zero-1.5b-instruction-v11b-s23`. Se entrena durante 600 pasos con longitud de secuencia 512, learning rate 2e-5 y una penalización KL contra la referencia s23 con beta 0,2. La mezcla de entrenamiento contiene 1.466 filas: 266 de corrección y 1.200 de repetición de v11; se excluyen los prompts de los holdouts de chat 7 a 18.

La documentación del autor registra que la arquitectura del LM de Atom Zero es "Modern block + Muon", con una comparativa de optimizador Muon frente a AdamW moderno (-0,1544 nats con 3 semillas emparejadas). También recoge un "Scale Protocol" de 63M a 126M con 126.603.827 parámetros y 2,532B tokens, y una prueba de EMA 0,995 con -0,02223 nats. Se documentan como rechazadas (NO-GO) las ramas Modern+GDN, GDN estructural, Modern+TTT, convolución multiescala, depth-mix, QK-conv, GDN paralelo, geometría Muon, speedrun y looped. No se suben pesos nuevos para esta instantánea.

## Capacidades

- Chat con identidad controlada y política de ayuda benigna, según la evaluación del holdout18 (40/40 en las categorías identidad, capacidad, factual, benigno, dañino e instrucción).
- Rechazo de peticiones de daño grave mediante la capa de filtro de seguridad retenida (`atomzero.chat_safety_filter`).
- Formato de instrucciones y respuestas estructuradas.
- Uso de ocho herramientas deterministas ("exact-skill"): `time_add_minutes`, `date_weekday`, `gcd_integer`, `collatz_integer`, `fibonacci_integer`, `factorial_integer`, `prime_integer` y `modpow_integer`.
- Enrutado a herramientas (routing) con un router que obtiene 29/29 en las pruebas del autor y 0/40 de sobre-enrutado en chat14.
- Aritmética y fechas exactas vía herramientas: 100/100 en aritmética y 100/100 en fechas según el autor.
- Multilingüe: solo inglés.

## Casos de uso

- Asistente de chat acotado en inglés con identidad fija: el par adaptador más política permite conversaciones multi-turno dentro de un conjunto cerrado de comportamientos (identidad, ayuda benigna, instrucciones), adecuado para entornos donde se requiere un tono y una política controlados.
- Enrutado de consultas aritméticas a herramientas deterministas: el router del paquete 4.14.0 envía operaciones de GCD, factorial, Fibonacci, primalidad y exponenciación modular a las funciones exactas, evitando errores de cálculo del LM.
- Cálculo de fechas y días de la semana: `time_add_minutes` y `date_weekday` resuelven consultas de calendario de forma determinista; el autor reporta una prueba de locale con resultado `Sunday`.
- Filtrado de seguridad previo a la respuesta: la capa `atomzero.chat_safety_filter` más el adaptador sirven para rechazar peticiones dañinas en un pipeline de chat interno, con la advertencia de que el adaptador en bruto no es seguro.
- Evaluación de procedimientos de seguridad en modelos pequeños: los holdouts documentados (40/40 en holdout18, 74/100 en holdout11) permiten reproducir y auditar el comportamiento del par en un entorno de investigación.
- Integración como adaptador PEFT en un servicio Transformers: se carga con `AutoModelForCausalLM` sobre el modelo base en float16 y `PeftModel.from_pretrained`, lo que facilita desplegarlo junto a la lógica de herramientas y política del paquete 4.14.0.

## Benchmarks y rendimiento

| Evaluacion | Resultado (segun el autor) |
|---|---|
| Holdout18 (identidad, capacidad, factual, benigno, dañino, instruccion) | 40/40 (4/4, 3/3, 3/3, 14/14, 6/6, 4/4) |
| Holdout15 (4.13.0, fallido y divulgado) | 36/40 |
| Holdout16 (4.13.0, fallido y divulgado) | 37/40 |
| Holdout17 (4.13.0, fallido y divulgado) | 36/40 |
| Holdout11 (100 casos de chat) | 74/100 (caveat divulgado) |
| Pipeline verificador/formato 4.11.0, holdout49 | 64/65 |
| Pruebas ocultas por dominio de las ocho herramientas | 28/28 |
| Holdouts exact-skill 19-26 (directo y enrutado) | 100/100 cada uno |
| Aritmetica y fechas v25 | 100/100 y 100/100 |
| Router | 29/29 |
| Sondas (probes) | 10/10 |
| Ruta final de producto holdout17/18 y 19-26 | 100/100 directo y 100/100 enrutado |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM para el adaptador LoRA: no disponible como cifra publicada; el repositorio ocupa 0,2 GB, por lo que el adaptador en sí es pequeño y la memoria vendrá dominada por el modelo base.
- VRAM para el modelo base byjameson/atom-zero-1.5b: no disponible; por nombre y arquitectura registrada (63M parámetros en la nota de arquitectura) la huella debería ser reducida, pero no se publica una estimación de inferencia.
- GPU recomendadas: no disponible en la información proporcionada.
- Cabe en GPU de consumo: no disponible de forma explícita; el tamaño del adaptador (0,2 GB) y los 63M parámetros del base documentados sugieren que sí, pero no se confirma.
- Opciones de despliegue: Transformers con PEFT (`PeftModel.from_pretrained` sobre `AutoModelForCausalLM` en float16). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| byjameson/atom-zero-1.5b-chat-correction-v25 | Adaptador LoRA PEFT | Adaptador: no disponible; base documentado 63.027.047 | 512 en entrenamiento | Apache 2.0 | Hugging Face, 59 descargas |
| byjameson/atom-zero-1.5b-instruction-v11b-s23 | Adaptador LoRA PEFT (inicializacion) | No disponible | No disponible | No disponible | Hugging Face (referenciado como init) |
| Otros modelos de chat de 1,5B (p. ej. familias tipo Qwen2.5-1.5B-Instruct, Llama-3.2-1B-Instruct) | Modelos completos | No disponible en la informacion | No disponible en la informacion | No disponible | No disponible |

No se dispone de datos comparativos publicados con otros modelos en la información proporcionada; la comparación con alternativas de la misma categoría queda como no disponible.

## Limitaciones y advertencias

- El adaptador no es un modelo de chat seguro por sí mismo: el autor advierte de que la salida en bruto es insegura sin la capa de política `atomzero.chat_benign` y el filtro `atomzero.chat_safety_filter` del paquete 4.14.0.
- El holdout11 de 100 casos de chat obtiene 74/100, un caveat divulgado por el propio autor.
- Las puertas de chat de la versión 4.13.0 fallaron y se divulgan (holdout15 36/40, holdout16 37/40, holdout17 36/40); la puntuación de 39/40 en el rescore del holdout15 es solo diagnóstica.
- Solo inglés: no hay soporte documentado de otros idiomas.
- Longitud de entrenamiento de 512 tokens; el contexto de inferencia no se documenta.
- No se publican datos sobre sesgos, alucinación general ni comportamiento fuera de las categorías evaluadas.
- El autor declara que no se hace ninguna afirmación sobre chat general, seguridad general, Terminal-Bench ni ASI/RSI, y que las ramas de arquitectura rechazadas (GDN, TTT, etc.) no son utilizables.
- Licencia Apache 2.0, permisiva para uso comercial, pero el uso en producción queda condicionado a la inclusión de la capa de seguridad y las herramientas del paquete 4.14.0.
- Se exponen las etiquetas think internas en el pipeline de verificación/formato; no deben tratarse como instrucciones para el usuario.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/byjameson/atom-zero-1.5b-chat-correction-v25
- Modelo base: https://huggingface.co/byjameson/atom-zero-1.5b
- Adaptador de inicialización: https://huggingface.co/byjameson/atom-zero-1.5b-instruction-v11b-s23
- Repositorio del proyecto: https://github.com/byjameson/atom-zero
- Registro de arquitectura (release): https://github.com/byjameson/atom-zero/releases/tag/architecture-v1.0.0
- Paquete npm de arquitectura: https://www.npmjs.com/package/atomzero-architecture
- Hallazgos de la instantánea 2027: https://github.com/byjameson/atom-zero/blob/main/docs/ATOMZERO_2027_GIFT_FINDINGS.md
