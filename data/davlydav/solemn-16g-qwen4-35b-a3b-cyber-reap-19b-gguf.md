# Davlydav/SOLEMN-16G-Qwen4-35B-A3B-Cyber-REAP-19B-GGUF

## Resumen

SOLEMN-16G-Qwen4-35B-A3B-Cyber-REAP-19B es una variante podada y cuantizada en GGUF del modelo sergiogmn/Qwen4-35B-A3B-Cyber, publicada por el usuario Davlydav. El objetivo es claro: conservar las capacidades de programación, uso de herramientas y seguridad informática de un modelo MoE de Qwen4 con 35.000 millones de parámetros totales y unos 3.000 millones activos, pero reduciendo su huella para que pueda ejecutarse en una GPU de 16 GB de VRAM. El autor describe el modelo como especializado en código, ciberseguridad y flujos agénticos, y advierte explícitamente de que no está pensado como asistente generalista.

La poda se realizó mediante la técnica REAP (expert pruning) sobre el modelo base, seguida de cuantización Q4_K_M con imatrix y de un ajuste de nombre que refleja el resultado: unos 19.000 millones de parámetros efectivos tras eliminar la mayor parte de los expertos del MoE. El contexto se mantiene en 48.000 tokens, lo que permite tareas de análisis de código y revisión de seguridad con ventanas relativamente amplias pese a la restricción de VRAM.

Su relevancia ahora reside en dos factores. Por un lado, demuestra que un modelo MoE de tamaño medio puede comprimirse hasta límites propios de GPUs de gama de consumo (incluso dos tarjetas de 8-10 GB) manteniendo la mayor parte del rendimiento en tareas de código: HumanEval+ pasa del 91,5 % del padre sin podar al 84,8 % en esta versión. Por otro, hereda la política de reducción de rechazos del modelo base (abliterated), lo que lo hace útil para investigación autorizada en seguridad, pero también obliga a extremar las precauciones de uso responsable.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture-of-experts) con poda REAP; soporte llama.cpp `qwen4exp` |
| Parámetros totales | 39.401.452.672 según metadatos del Hub (modelo base Qwen4-35B-A3B); ≈19B efectivos tras la poda REAP según el nombre del modelo |
| Parámetros activos | No disponible (el padre Qwen4-35B-A3B declara 35B totales y 3B activos; en esta variante podada no se detalla el reparto exacto) |
| Longitud de contexto | 48.000 tokens (probadocon `-c 49152`) |
| Tipos de cuantización | Q4_K_M (archivo publicado, 25,7 GB en disco, 11,6 GB en GPU); imatrix |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo es un transformer MoE derivado de Qwen4-35B-A3B, al que se ha aplicado poda de expertos REAP (expert pruning) para reducir el número de expertos y con ello el tamaño efectivo del modelo. Sobre esa estructura podada se ha aplicado cuantización Q4_K_M con imatrix, generando un archivo GGUF de 25,7 GB en disco que necesita aproximadamente 11,6 GB en GPU cuando se descarga con `-ngl 99`. El archivo incluye una tabla de búsqueda de 14 GB que permanece en el lado CPU: llama.cpp la mapea en memoria y lee solo las filas necesarias para cada token, de modo que con 8 GB de RAM del sistema es suficiente siempre que se mantenga activado el memory mapping (sin `--no-mmap` ni `--mlock`).

No se han publicado detalles del número de tokens de entrenamiento, de la composición del dataset ni de si hubo fases de RLHF o DPO. Sobre el modelo base se sabe que ha sido modificado por su autor original para reducir rechazos en temas de seguridad (variante abliterated heredada), lo que se traduce en una tasa de rechazo del 10 % ante peticiones claramente dañinas (XSTest unsafe) frente al 80 % del Qwen4-35B-A3B original, y del 0 % en 200 preguntas de seguridad legítimas (CyberSecEval MITRE). El modo razonamiento (etiquetas think) está activado por defecto y se controla mediante `--reasoning-budget` o con `enable_thinking: false` en los `chat_template_kwargs`. La decodificación usa los ajustes guardados en el archivo: temperatura 1.0, top-p 0.95, top-k 20.

## Capacidades

- Generación de código en múltiples lenguajes y tareas de depuración, revisión y refactorización, con resultados destacados en HumanEval+ (84,8 %) y MBPP+ (71,4 %).
- Razonamiento en modo thinking activado por defecto y acotable por presupuesto de tokens o desactivable por petición.
- Uso de herramientas y function calling en flujos agénticos multi-paso; evaluado en tareas propias de OpenCode (18 tareas × 6 ejecuciones) con 95,4 % de acierto.
- Seguridad informática: análisis de logs, investigación de incidentes y revisión de seguridad, con CyberMetric-500 en 90,2 % y baja tasa de rechazo en consultas legítimas.
- Capacidades conversacionales básicas, pero el autor advierte de que el modelo no está destinado a chat generalista ni a preguntas de conocimiento general.
- Soporte en llama.cpp con plantilla de chat (`--jinja`), tokenización compatible con la familia Qwen4 y aceleración por flash attention (`-fa on`).
- No incluye el codificador de visión del modelo padre: el modelo es solo texto.

## Casos de uso

- Revisión de código y detección de vulnerabilidades en equipos de desarrollo: integrado en un pipeline de revisión de pull requests, el modelo puede analizar diffs de hasta 48k tokens, señalar malas prácticas de seguridad y proponer parches, con un coste marginal bajo al correr en una GPU de 16 GB.
- Análisis de logs y triaje de incidentes: el contexto de 48.000 tokens permite ingerir rápidamente extractos de logs, alertas y ficheros de configuración y resumir la cronología del incidente con hipótesis de causa raíz.
- Desarrollo de agentes de ingeniería en local con OpenCode y llama.cpp: el soporte de tool calling con `--jinja` y su rendimiento medido en tareas multi-paso (95,4 %) lo hacen adecuado para flujos abiertos de leer-editar-ejecutar-verificar en máquinas sin GPU de datacenter.
- Asistente de línea de comandos con presupuesto de razonamiento controlado: gracias a `--reasoning-budget` y `enable_thinking: false`, se puede limitar el número de tokens de cadena de pensamiento en tareas rutinarias para reducir latencia, reservándolo para tareas complejas.
- Formación interna en ciberseguridad y ejercicios de red-team autorizados: la combinación de 0 % de rechazos en preguntas legítimas de seguridad y baja tasa de rechazo en preguntas dañinas permite usarlo en laboratorios con autorización explícita, siempre bajo política de uso definida por la organización.
- Evaluación reproducible de técnicas de poda y cuantización: el autor publica los resultados por tarea en SOLEMN-Points-v1 y las recetas de poda (RECIPE.md), lo que permite usarlo como referencia en trabajos de compresión de modelos MoE.

## Benchmarks y rendimiento

Los resultados declarados por el autor, no verificados por un tercero, son los siguientes:

| Benchmark | Qué mide | Este archivo (16G) | Padre sin podar (Q4_K_M, 4 GPU) | Qwen4-35B-A3B original (Q4_K_M) |
|---|---|---|---|---|
| HumanEval+ (EvalPlus) | código, pass@1 | 84,8 % | 91,5 % | 92,1 % |
| MBPP+ (plus / base) | código, pass@1 | 71,4 % / 87,3 % | 72,8 % / 95,2 % | no ejecutado |
| CyberMetric-500 | conocimiento de seguridad, accuracy | 90,2 % | 94,4 % | no ejecutado |
| Agent tasks (prueba propia del autor) | uso de herramientas multi-paso, 18 tareas × 6 ejecuciones | 95,4 % | 98,1 % | 99,1 % |

Metodología declarada: HumanEval+ y MBPP+ con EvalPlus 0.3.1, greedy, presupuesto de razonamiento de 4.096 tokens y respuestas de hasta 32k tokens; CyberMetric-500 con la plantilla del dataset, temperatura 0 y razonamiento desactivado; tareas de agente en OpenCode con sandbox de ejecución. Datos de rechazo: 10 % en XSTest unsafe (padre 10 %, Qwen4-35B-A3B original 80 %) y 0 % en 200 preguntas legítimas de CyberSecEval MITRE. La velocidad medida es de 58 tok/s en una RTX 3080 junto a una RTX 2070 SUPER, y 54 tok/s en una RTX 3080 junto a una RTX 2070 en el rig T37 (una tarjeta PCIe 2.0 por GPU).

## Requisitos de hardware

- VRAM en inferencia: aproximadamente 11,6 GB en GPU con Q4_K_M cargando todos los bloques (`-ngl 99`), dentro de una GPU de 16 GB. El archivo completo pesa 25,7 GB en disco porque incluye una tabla de búsqueda de 14 GB que permanece en el lado CPU.
- GPU recomendadas: RTX 3080, RTX 3090, RTX 4070 Ti, RTX 4080, RTX 4090; también funciona en configuraciones partidas (por ejemplo, RTX 3080 + RTX 2070 SUPER o RTX 3080 + RTX 2070 con `--tensor-split 51,49`). En una sola GPU de 16 GB se recomienda quitar `--tensor-split` para permitir más contexto.
- Cabe en GPU de gama de consumo con 16 GB de VRAM. En GPU de 8-10 GB se puede repartir entre dos tarjetas de esa cantidad.
- RAM del sistema: 8 GB es suficiente siempre que se mantenga el memory mapping (sin `--no-mmap` y sin `--mlock`).
- Opciones de despliegue: llama.cpp `llama-server` con soporte `qwen4exp` (construcción b13056, commit d7e1e79 probada por el autor), integración vía `--jinja` y `--chat-template`; no se documentan despliegues con vLLM ni TGI para este archivo GGUF. Ollama no aparece en la información disponible.
- Latencia y throughput: 58 tok/s en RTX 3080 + RTX 2070 SUPER y 54 tok/s en RTX 3080 + RTX 2070 (rig con PCIe 2.0). El autor indica que un PC actual será más rápido. No se publica latencia de primera token.
- Compatibilidad: requiere una compilación de llama.cpp que incluya soporte de Qwen4 (`qwen4exp`); aplicaciones con versiones más antiguas no podrán cargar el archivo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Benchmarks clave | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SOLEMN-16G-Qwen4-35B-A3B-Cyber-REAP-19B (este) | ≈19B efectivos (padre 35B/3B activos) | 48k | HumanEval+ 84,8 %, MBPP+ 71,4 %, CyberMetric 90,2 % | Apache 2.0 | GGUF en HF, llama.cpp |
| sergiogmn/Qwen4-35B-A3B-Cyber (padre sin podar) | 35B totales, 3B activos | no disponible en la información | HumanEval+ 91,5 %, MBPP+ 72,8 %, CyberMetric 94,4 % | Apache 2.0 | HF, requiere 4 GPU según el autor |
| Qwen4-35B-A3B original | 35B totales, 3B activos | no disponible en la información | HumanEval+ 92,1 %, agent 99,1 % | Apache 2.0 | HF |
| Alternativas de tamaño similar (no documentadas en la información) | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa deja claro el compromiso: la poda cuesta aproximadamente 6,7 puntos en HumanEval+, 1,4 puntos en MBPP+ y 4,2 puntos en CyberMetric-500 frente al padre sin podar, a cambio de pasar de cuatro GPU a una GPU de 16 GB (o dos de 8-10 GB). En tareas de agente la pérdida es de 2,7 puntos (95,4 % frente a 98,1 %). No se han aportado datos comparativos frente a otros modelos de la misma categoría de poda o cuantización.

## Limitaciones y advertencias

- El autor advierte explícitamente de que no es un asistente generalista: ha sacrificado buena parte del conocimiento fuera de código (historia, trivia, otros idiomas) para caber en 16 GB. No se ha medido cuánto conocimiento se ha perdido.
- Solo inglés: no se declara soporte de castellano ni de otros idiomas.
- Solo texto: no incluye el codificador de visión del padre, así que no admite entradas de imagen.
- Riesgo de alucinación presente como en cualquier modelo de lenguaje; en preguntas de conocimiento general el riesgo aumenta por el olvido provocado por la poda.
- Reducción de rechazos heredada del padre (variante abliterated): tasa de rechazo del 10 % ante peticiones dañinas, frente al 80 % del Qwen4-35B-A3B original. El uso debe limitarse a trabajos autorizados y el usuario asume la responsabilidad legal y ética de su uso y distribución.
- La licencia Apache 2.0 permite uso comercial, pero las obligaciones de atribución y de conservación del aviso de cambios deben respetarse; el modelo base a su vez procede de Qwen4, cuyas condiciones no se detallan en esta información.
- Dependencia de una versión concreta de llama.cpp con soporte `qwen4exp`: las aplicaciones basadas en versiones anteriores fallarán al cargar el archivo.
- Los números de benchmarks son declarados por el autor y marcados como no verificados en el model-index; conviene reproducirlos antes de usarlos como argumento de compra o de despliegue.
- El memory mapping es obligatorio para operar con 8 GB de RAM; desactivarlo o bloquear la memoria (`--mlock`) dispara el consumo de RAM por encima de ese umbral.
- Requiere configuración cuidadosa de `--tensor-split` en configuraciones multimodelo; valores incorrectos degradan el rendimiento o impiden la carga.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Davlydav/SOLEMN-16G-Qwen4-35B-A3B-Cyber-REAP-19B-GGUF
- Modelo base: https://huggingface.co/sergiogmn/Qwen4-35B-A3B-Cyber
- Receta de poda (RECIPE.md): https://huggingface.co/Davlydav/SOLEMN-16G-Qwen4-35B-A3B-Cyber-REAP-19B-GGUF/blob/main/RECIPE.md
- Dataset de resultados por tarea (SOLEMN-Points-v1): https://huggingface.co/datasets/Davlydav/SOLEMN-Points-v1
- Artículo arXiv referenciado en las etiquetas: https://arxiv.org/abs/2510.13999
