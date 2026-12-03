# ciselor59/Olala-v1.0-mini-7A1B-Q5_K_M-v4-GGUF

## Resumen

Olala v1.0 mini 7A1B es un modelo de lenguaje de tipo transformer desarrollado por OVHai LLM (OVH LLM SAS), una filial de OVHcloud. Con 6.775.272.608 parámetros totales (aproximadamente 6,8 mil millones), se distribuye bajo licencia Apache 2.0 y está orientado a generación de texto conversacional con capacidad de razonamiento explícito. El nombre "7A1B" sugiere una arquitectura con aproximadamente 7 mil millones de parámetros totales y 1 mil millones activos, aunque la model card no confirma explícitamente una estructura MoE.

La ficha que nos ocupa corresponde a una cuantización GGUF Q5_K_M publicada por el usuario ciselor59, que modifica únicamente la plantilla de chat del modelo original de OVHcloud manteniendo los pesos byte a byte idénticos. El cambio principal consiste en reducir el esfuerzo de razonamiento por defecto de "medium" a "low" y ajustar la línea de sistema, lo que según el autor reduce la longitud de las respuestas un 24 % y disminuye los bucles de repetición, manteniendo la misma tasa de aciertos en un benchmark interno de 40 preguntas.

La relevancia de esta publicación es doble: por un lado, ofrece una alternativa de despliegue en CPU mediante cuantización de 5,99 GB (frente a los 13,59 GB del bf16 original); por otro, documenta con mediciones reproducibles de perplejidad, divergencia KL y tasa de coincidencia top-1 el impacto de la cuantización. Es importante señalar que requiere el fork de llama.cpp de OVHcloud y no funciona con llama.cpp estándar, LM Studio ni Ollama.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (familia "olala", requiere fork de llama.cpp de OVHcloud) |
| Parámetros totales | 6.775.272.608 |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Q5_K_M (este archivo); existe también una variante de 3,72 GB del mismo autor |
| Idiomas soportados | no disponible (la plantilla de sistema está en inglés; el benchmark interno usa preguntas en francés e inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (5.990.550.944 bytes) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna más allá de la designación "olala" registrada en el fork de llama.cpp de OVHcloud. El nombre del modelo, "7A1B", sugiere una arquitectura con aproximadamente 7 mil millones de parámetros totales y 1 mil millones activos, patrón típico de los modelos Mixture of Experts (MoE), pero la model card no confirma esta estructura ni proporciona detalles sobre el número de expertos, la composición del dataset de entrenamiento o el número de tokens utilizados. Tampoco se documenta si hubo fases de RLHF o DPO.

La innovación técnica destacable de esta publicación concreta no reside en los pesos, sino en la plantilla de chat. Ciselor modifica únicamente el encabezado GGUF: establece el esfuerzo de razonamiento por defecto en "low" (frente a "medium" del original), permite al cliente solicitar "medium" o "high" mediante `--chat-template-kwargs`, y advierte de que el valor "none" provoca bucles. La línea de sistema se reemplaza por una identidad explícita del modelo. Los pesos cuantizados son obra de OVHcloud, no de Ciselor.

## Capacidades

- Generación de texto conversacional multi-turno.
- Razonamiento explícito con niveles de esfuerzo configurables (low, medium, high) mediante etiquetas think.
- Razonamiento matemático básico y resolución de problemas (el benchmark incluye preguntas de lógica y cálculo).
- Generación y evaluación de código a nivel básico (el benchmark incluye una pregunta sobre `len('bonjour')`).
- Capacidad multilingüe parcial: el benchmark interno combina preguntas en francés e inglés, aunque no se documenta la cobertura formal de idiomas.
- Soporte de plantilla de chat con línea de sistema personalizable.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, visión ni audio.

## Casos de uso

- Despliegue en CPU para entornos sin GPU: el archivo Q5_K_M de 5,99 GB funciona con el fork de llama.cpp de OVHcloud en CPU (probado en Intel i7-9750H con 6 hilos), lo que permite servir el modelo en servidores sin acelerador dedicado.
- Asistente conversacional de bajo coste: la reducción del 24 % en tokens generados con la plantilla v4 disminuye el tiempo de espera percibido por el usuario en comparación con la plantilla original, manteniendo la misma tasa de aciertos en el benchmark del autor.
- Evaluación comparativa de cuantizaciones: el repositorio documenta perplejidad (13,91 frente a 13,79 del bf16), divergencia KL (0,0218) y coincidencia top-1 (92,2 %), lo que lo convierte en un caso de estudio útil para investigar el impacto de Q5_K_M en modelos de ~7B.
- Prototipado de razonamiento con esfuerzo variable: la posibilidad de solicitar `reasoning_effort` high o medium permite experimentar con el equilibrio entre profundidad de razonamiento y latencia sin cambiar de modelo.
- Investigación sobre plantillas de chat: la publicación aísla el efecto de la plantilla sobre la longitud de respuesta y los bucles de repetición, sirviendo como referencia metodológica para otros ajustes de plantilla.
- Pruebas de integración con llama.cpp modificado: útil para desarrolladores que necesiten validar el fork de OVHcloud antes de adoptarlo en producción.

## Benchmarks y rendimiento

Benchmark interno del autor (40 preguntas, temperatura 0, una ejecución por pregunta, máximo 2.000 tokens, llama-cli commit `55c22dc`, CPU Intel i7-9750H, 6 hilos, `-fa 1 -nr -ctk q8_0 -ctv q8_0`):

| Configuración | Correctas | Incorrectas | Bucles de repetición | Tokens generados |
|---|---|---|---|---|
| OVHcloud bf16, plantilla original | 34 | 0 | 6 | 27.901 |
| OVHcloud Q5_K_M, plantilla original | 35 | 2 | 3 | 23.196 |
| Q5_K_M v4 (este archivo) | 35 | 3 | 2 | 17.513 |
| Ciselor 3.7G v4 (comparación) | 35 | 2 | 3 | 16.296 |

Métricas de fidelidad frente a bf16 (wikitext-2 test, 16 chunks × 512 tokens, `llama-perplexity`, fork de OVHcloud, CPU):

| Archivo | Tamaño | Perplejidad | KLD vs bf16 | Coincidencia top-1 |
|---|---|---|---|---|
| OVHcloud bf16 (referencia) | 13,59 GB | 13,79 ± 0,62 | — | — |
| Q5_K_M v4 (este archivo) | 5,99 GB | 13,91 ± 0,63 | 0,0218 ± 0,0010 | 92,2 ± 0,4 % |
| Ciselor 3.7G v4 | 3,72 GB | 14,29 ± 0,65 | 0,0587 ± 0,0037 | 88,8 ± 0,5 % |

Velocidad (`llama-bench`, misma CPU, 6 hilos, 5 ejecuciones, 128 tokens): 22,34 ± 0,14 tokens/s (la variante de 3,7 GB alcanza 23,26 ± 0,06 tokens/s).

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: el archivo GGUF ocupa 5,99 GB; en CPU no requiere VRAM. Para carga completa en GPU se necesitarían al menos 6-7 GB de VRAM, aunque OVHcloud advierte de posibles NaN en algunos backends GPU con archivos cuantizados de Olala.
- GPU recomendadas: no disponible para producción; el autor solo ha probado en CPU.
- Cabe en GPU de consumo: probablemente sí en términos de memoria (RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090), pero no validado y con riesgo de NaN según la advertencia de OVHcloud.
- Opciones de despliegue: exclusivamente el fork de llama.cpp de OVHcloud (github.com/OVHai-LLM/llama.cpp). No funciona con llama.cpp estándar, LM Studio, Ollama ni vLLM.
- Comando de referencia: `./build/bin/llama-server -m Olala-v1.0-mini-7A1B-Q5_K_M-v4.gguf -fa 1 -nr`.
- Latencia y throughput: 22,34 tokens/s en CPU Intel i7-9750H con 6 hilos; el autor estima una reducción del 24 % en tiempo de espera por la menor longitud de respuesta (17.513 frente a 23.196 tokens en el benchmark de 40 preguntas).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Despliegue |
|---|---|---|---|---|---|
| Olala v1.0 mini 7A1B Q5_K_M v4 (este) | 6,78 B | no disponible | Apache 2.0 | GGUF Q5_K_M | Solo fork llama.cpp OVHcloud |
| Olala v1.0 mini 7A1B bf16 (original) | 6,78 B | no disponible | Apache 2.0 | GGUF bf16 | Fork llama.cpp OVHcloud |
| Ciselor 3.7G v4 (mismo autor) | no disponible | no disponible | Apache 2.0 | GGUF | Fork llama.cpp OVHcloud |

No se dispone de datos sobre modelos comparables de otros desarrolladores en la información proporcionada.

## Limitaciones y advertencias

- Requiere obligatoriamente el fork de llama.cpp de OVHcloud; los botones de "Use this model" de Hugging Face (llama.cpp, Ollama, vLLM) no funcionan con este archivo.
- OVHcloud advierte de que los archivos cuantizados de Olala pueden producir NaN en algunos backends GPU; el autor solo ha validado en CPU.
- El benchmark interno consta de 40 preguntas con una sola ejecución por pregunta: son indicaciones, no estadísticas robustas.
- Se observan bucles de repetición incluso en bf16 a temperatura 0 (6 bucles en bf16, 2 en esta versión).
- El valor `reasoning_effort: none` provoca bucles según las pruebas del autor.
- Una de las tres respuestas incorrectas (`len('bonjour')` = 6 en lugar de 7) es consecuencia directa del razonamiento más corto de la plantilla v4.
- No se documentan sesgos conocidos, riesgos de alucinación específicos ni cobertura formal de idiomas.
- La licencia Apache 2.0 permite uso comercial, pero debe conservarse el NOTICE original de OVHcloud y citarse el modelo según su model card.
- El autor declara no estar afiliado a OVHcloud.
- El modelo base tiene fecha de creación 2026-12-02 según Hugging Face, lo que sitúa la publicación en un marco temporal futuro respecto a la fecha habitual de referencia.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ciselor59/Olala-v1.0-mini-7A1B-Q5_K_M-v4-GGUF
- Modelo base: https://huggingface.co/OVHaiLLM/Olala-v1.0-mini-7A1B
- Variante de 3,7 GB del mismo autor: https://huggingface.co/ciselor59/Olala-v1.0-mini-7A1B-3.7GB-GGUF
- Fork de llama.cpp de OVHcloud: https://github.com/OVHai-LLM/llama.cpp
- Contacto del autor: contact@ciselor.fr
