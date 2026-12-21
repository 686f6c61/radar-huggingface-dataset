# EryriLabs/Inkling-2-Mini-Pocket-8GB-GGUF

## Resumen

Inkling-2-Mini Pocket 8GB es una cuantización GGUF de 6,1 GB del modelo Inkling-2-Mini de Thinking Machines, publicada por EryriLabs (proyecto personal de Dwain Barnes) con el objetivo de ejecutar el modelo en tarjetas gráficas de 8 GB de VRAM. Inkling-2-Mini es un transformer de mezcla de expertos (MoE) con arquitectura en bucle ("looped MoE"): reutiliza el mismo apilado de capas en varias pasadas y cada capa dispone de 128 expertos, de los que activa 8 por token. El modelo base tiene 19.953.323.520 parámetros totales según los metadatos del Hub.

La particularidad de esta versión no es una cuantización nueva, sino una poda selectiva de expertos sobre la cuantización 1-bit UD-IQ1_S de Unsloth. EryriLabs midió qué expertos se activaban durante sesiones de agentes de código y eliminó los 32 menos usados de cada capa, dejando 96 expertos por capa con el router ajustado en consecuencia. Los bytes de los expertos conservados son idénticos a los de Unsloth: no hubo reentrenamiento ni recuantización, y el ahorro de 1,6 GB proviene íntegramente de la poda.

Es relevante ahora porque demuestra que es posible reducir un MoE 1-bit hasta 6,1 GB manteniendo calidad cercana en tareas de código (151/164 en HumanEval frente a 156/164 de la versión de 128 expertos) y ejecutarlo en hardware de consumo, con la advertencia de que la poda se optimizó para código y no se ha medido su impacto en otros dominios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE en bucle (looped mixture-of-experts); 128 expertos por capa en el modelo base, 8 activos por token |
| Parametros totales | 19.953.323.520 (metadatos del Hub, modelo base); expertos podados de 128 a 96 por capa en esta cuantización |
| Parametros activos | No disponible (8 expertos activos por token y 96 expertos por capa según la model card, sin cifra de parámetros activos publicada) |
| Longitud de contexto | 4096 tokens en la configuración recomendada; 2048 en la configuración para Jetson Orin Nano Super |
| Tipos de cuantizacion | GGUF 1-bit (UD-IQ1_S de Unsloth con poda a 96 expertos por capa); etiqueta "imatrix" |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base Inkling-2-Mini, de Thinking Machines, es un transformer de mezcla de expertos con capas reutilizadas en bucle: el mismo apilado se ejecuta en más de una pasada, y cada capa contiene 128 expertos de los que se activan 8 por token. El número de pasadas del bucle no se detalla en la información disponible. No se dispone de datos sobre el volumen o composición del corpus de entrenamiento, ni sobre si se aplicaron técnicas de RLHF o DPO.

La cuantización parte del archivo UD-IQ1_S de Unsloth (7,76 GB) y aplica una poda determinista de expertos: se contabilizó el uso de cada experto por capa sobre 300 muestras (614k tokens) de trayectorias de SWE-smith mini-swe-agent, y se eliminaron los 32 expertos menos usados por capa, ajustando el router para reflejar el cambio. Como no existía herramienta para extraer expertos de un GGUF terminado, el autor escribió una que copia los bytes de los expertos conservados sin recuantizar. La innovación adicional es el parámetro `--reasoning-budget` de llama.cpp: sin él, el modelo tiende a razonar hasta agotar los tokens y devolver una respuesta vacía; con el presupuesto fijado a 1024 tokens, se detiene y responde. La model card indica que `--reasoning off` no cumple la misma función.

## Capacidades

- Generación de texto conversacional (etiqueta "conversational" en el Hub).
- Generación de código: es el dominio para el que se optimizó la poda de expertos; la model card reporta 151/164 en HumanEval.
- Razonamiento con presupuesto de tokens controlable mediante `--reasoning-budget` en llama.cpp.
- Uso en sesiones de agentes de código: la selección de expertos se midió sobre trayectorias de mini-swe-agent.
- Compatibilidad con endpoints compatibles (etiqueta `endpoints_compatible`) y con `--jinja` para plantillas de chat.
- Capacidades multilingües: no disponible.
- Visión: la model card indica explícitamente que el modelo es solo texto y que la entrada de imagen no se ha probado.
- Tool calling / function calling: no disponible (no se menciona en la model card).

## Casos de uso

- Autocompletado y generación de código en estaciones de trabajo con GPU de 8 GB: el archivo de 6,1 GB cabe en tarjetas como RTX 3060 Ti, RTX 4060 Ti o RTX 3070, permitiendo un asistente local de código sin depender de la nube.
- Agentes de código en entornos con memoria limitada: el modelo se midió sobre trayectorias de mini-swe-agent y admite plantillas Jinja, por lo que puede integrarse en bucles de agente con contexto de 4096 tokens y presupuesto de razonamiento acotado.
- Inferencia en dispositivos embebidos: en Jetson Orin Nano Super (8 GB compartidos) generó 8,3 tokens/s con todos los layers en GPU y produjo código correcto, aunque la carga solo tuvo éxito aproximadamente una de cada seis veces; sirve para prototipos y demos en robótica o edge computing.
- Servidor local con llama.cpp: el comando de la model card levanta `llama-server` en 127.0.0.1:8080 con `--jinja`, lo que permite exponer una API compatible con OpenAI para herramientas de desarrollo internas.
- Evaluación comparativa de técnicas de poda de MoE: al conservar byte a byte los expertos de Unsloth, el archivo sirve como punto de referencia reproducible para estudiar el impacto de reducir expertos en modelos 1-bit (perplejidad 2,499 frente a 2,438 de Unsloth y 2,356 de la referencia de 5 bits).
- Prototipado de asistentes de programación en entornos aislados o sin conexión, donde el modelo de 6,1 GB se distribuye en un único archivo GGUF y no requiere servicios externos.

## Benchmarks y rendimiento

HumanEval (164 problemas, decodificación greedy, máximo 4096 tokens, `--reasoning-budget 1024`, código ejecutado en contenedor aislado):

| Modelo | Tamano | HumanEval |
|---|---|---|
| Unsloth UD-IQ1_S (128 expertos) | 7,76 GB | 156 / 164 |
| Inkling-2-Mini Pocket (96 expertos) | 6,12 GB | 151 / 164 |
| Inkling-2-Mini Pocket (88 expertos) | No disponible | 142 / 164 |

Perplejidad sobre 27k tokens de sesiones de código retenidas, frente a una cuantización de 5 bits del modelo completo:

| Version | Perplejidad | Mismo token top-1 |
|---|---|---|
| Referencia 5 bits | 2,356 | — |
| Unsloth UD-IQ1_S | 2,438 | 93,2 % |
| Pocket, 96 expertos | 2,499 | 91,8 % |

No se han publicado otros resultados de benchmarks (MMLU, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 6,7 GB de memoria de GPU con contexto de 4096 tokens, medido en una RTX 3090 Ti.
- GPU recomendadas: RTX 3090 Ti (medición real, ~50 tokens/s); cualquier GPU con 8 GB dedicados (no probado por el autor); Jetson Orin Nano Super con JetPack 6.2 (L4T R36.4.7) en modo MAXN_SUPER.
- Cabe en GPU de consumo: sí, el objetivo declarado es 8 GB; el autor no lo ha probado en una tarjeta de 8 GB y la cifra procede de la lectura de memoria en la RTX 3090 Ti.
- En Jetson Orin Nano Super: 8,3 tokens/s con todos los layers en GPU, contexto 2048, `-np 1 -b 64 -ub 64`, `--cache-ram 0 --ctx-checkpoints 0` y `GGML_CUDA_DISABLE_GRAPHS=1`; la carga tuvo éxito aproximadamente 1 de cada 6 intentos por falta de memoria en los últimos 200 MB.
- Opciones de despliegue: llama.cpp con build del 21 de noviembre de 2026 o posterior (`llama-server`); compatible con endpoints; no se mencionan vLLM, Ollama ni TGI.
- Ajustes clave de despliegue: `--jinja -ngl 99 -c 4096 -b 256 -ub 256 --reasoning-budget 1024 --temp 1.0 --top-p 1.0 --top-k 0 --min-p 0.0`; el batch pequeño es lo que mantiene la memoria por debajo de 8 GB.
- Latencia y throughput: ~50 tokens/s en RTX 3090 Ti (medición no sistemática según el autor); 8,3 tokens/s en Jetson Orin Nano Super.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini Pocket 8GB (esta ficha) | 19,95B totales, 96 expertos/capa | 4096 | HumanEval 151/164; perplejidad 2,499 | Apache 2.0 | GGUF en Hugging Face |
| Unsloth UD-IQ1_S de Inkling-2-Mini | 19,95B totales, 128 expertos/capa | No disponible | HumanEval 156/164; perplejidad 2,438 | Apache 2.0 | GGUF en Hugging Face |
| Inkling-2-Mini (modelo base) | 19,95B totales | No disponible | No disponible | Apache 2.0 | Hugging Face |

La comparativa se limita a variantes del mismo modelo base, que es la única familia con datos disponibles en la información proporcionada.

## Limitaciones y advertencias

- La poda de expertos se basó en uso sobre tareas de código; el impacto en otros tipos de texto no se ha medido y es probable que sea mayor que en código.
- Es una cuantización de 1 bit con un cuarto de los expertos eliminados: cabe esperar peor rendimiento que las cuantizaciones mayores en tareas difíciles.
- Solo texto; la entrada de imagen no se ha probado.
- Reducir más expertos degrada la calidad: la versión de 88 expertos obtuvo 142/164 en HumanEval frente a 151/164 con 96.
- Sin `--reasoning-budget 1024`, el modelo tiende a razonar hasta agotar los tokens y devolver una respuesta vacía; `--reasoning off` no resuelve el problema.
- En Jetson Orin Nano Super la carga es inestable (aproximadamente 1 de cada 6 intentos) por memoria compartida con el sistema.
- El autor no ha probado el archivo en una tarjeta de 8 GB dedicada; el requisito de 8 GB se infiere de la lectura de memoria en una RTX 3090 Ti.
- Requiere una build de llama.cpp del 21 de noviembre de 2026 o posterior.
- La publicación es un proyecto personal de investigación sin garantías; la model card incluye un descargo de responsabilidad que exime al autor de cualquier responsabilidad por uso, salidas o impacto en el sistema.
- Sesgos conocidos y riesgo de alucinación: no disponible (no se documentan en la información proporcionada).
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero la model card del proyecto personal no ofrece garantías de idoneidad para producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/EryriLabs/Inkling-2-Mini-Pocket-8GB-GGUF
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Cuantización de Unsloth: https://huggingface.co/unsloth/Inkling-2-Mini-GGUF
- Dataset de trayectorias usado para contar expertos: https://huggingface.co/datasets/Kwai-Klear/SWE-smith-mini_swe_agent_plus-trajectories-66k
