# ady0402/Agent-Venus-125BA6B-abliterated-oQ6e-mtp

## Resumen

Agent-Venus-125BA6B-abliterated-oQ6e-mtp es una cuantización mixta de precisión nativa para oMLX del modelo molt416/Agent-Venus-125BA6B-abliterated, que a su vez es una versión "abliterated" (sin comportamiento de rechazo) de inclusionAI/Agent-Venus-125BA6B, un fine-tune orientado a agentes de Qwen/Qwen3.8-Flash-Next. La publica el usuario ady0402 y está pensada para ejecutarse en Apple Silicon mediante la librería oMLX.

El modelo conserva el modelo de lenguaje, la tabla N-gram PLE, el codificador de visión y la cabeza de predicción multi-token (MTP), lo que permite a oMLX usar decodificación especulativa MTP. El repositorio ocupa 151,3 GB (140,9 GiB) en disco, con aproximadamente 6,72 bits por peso de media y 180.000 millones de parámetros lógicos contados desde las cabeceras de los safetensors.

Es relevante ahora porque demuestra una cuantización de un modelo MoE de gran tamaño (con expertos enrutados en 6 bits y tabla PLE en 6 bits con grupo 32) que cabe y funciona en un Mac Studio de 256 GB de memoria unificada, con velocidades de decodificación de 129 tokens por segundo en tareas agénticas y capacidades de visión y razonamiento de varios pasos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) con tabla N-gram PLE, hyper-connections, codificador de visión y cabeza MTP; transformer con expertos enrutados y compartidos (según model card) |
| Parámetros totales | 180.000 millones lógicos (contados desde las cabeceras de los safetensors); el recuento de parámetros del repositorio está sin verificar |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible (las pruebas mencionan prompts de hasta 121K tokens y hasta 131.072 tokens de salida) |
| Tipos de cuantización | oQ nivel 6 mejorado (oQe): affine 6-bit grupo 64 (expertos enrutados), affine 6-bit grupo 32 (tabla PLE N-gram), affine 8-bit grupo 64 (atención, hyper-connections, embeddings, lm_head), affine 8-bit grupo 128 (expertos compartidos), BF16 sin cuantizar (visión, routers, normas, tensores pequeños); ~6,72 bits/peso |
| Idiomas soportados | inglés (en), chino (zh) |
| Licencia | other (qwen-community-1.0) |
| Formato de pesos | MLX (safetensors), cuantización oQe nativa de oMLX |

## Arquitectura y entrenamiento

El modelo base es Qwen3.8-Flash-Next, un transformer con arquitectura MoE que incluye una tabla N-gram PLE (probablemente para embeddings posicionales o de n-gramas), hyper-connections, expertos compartidos y enrutados, un codificador de visión para entrada image-text-to-text y una cabeza de predicción multi-token (MTP) que oMLX aprovecha para decodificación especulativa. Sobre ese modelo, inclusionAI/Agent-Venus-125BA6B aplica un fine-tune orientado a agentes; posteriormente molt416/Agent-Venus-125BA6B-abliterated elimina el comportamiento de rechazo mediante abliteración; y finalmente ady0402 aplica una cuantización mixta con calibración por matriz de importancia.

La cuantización oQe (oMLX 0.8.9) usó calibración con matriz de importancia sobre hasta 1.024 muestras de código y multilingües (`oqe_code_multilingual`, 512 tokens cada una; se procesaron 896). No se aplicó rotación de Hadamard. La calibración activó 75.216 de 75.264 expertos enrutados (99,94%). El reparto de almacenamiento es: 123,31B de pesos en affine 6-bit grupo 64 (93,31 GiB), 51,20B en affine 6-bit grupo 32 para la tabla PLE (41,72 GiB), 4,73B en affine 8-bit grupo 64 (4,68 GiB), 0,24B en affine 8-bit grupo 128 (0,23 GiB) y 0,52B en BF16 sin cuantizar (0,96 GiB), totalizando 180,00B y 140,91 GiB.

## Capacidades

- Generación de texto y razonamiento en inglés y chino, con modo de pensamiento activable (thinking on en las pruebas de razonamiento).
- Comprensión de imágenes y texto (pipeline image-text-to-text) gracias al codificador de visión conservado.
- Razonamiento agéntico multi-paso: resuelve tareas de ingeniería inversa con herramientas en un arnés de código (captura de banderas de tres niveles, con éxito en 3/3 con DeepSeek Harness).
- Ingeniería inversa estática: análisis de ensamblador arm64, JavaScript, Swift, Objective-C y máquinas virtuales; 103/114 respuestas correctas (90,4%) en un conjunto privado de 16 tareas.
- Decodificación especulativa MTP integrada para acelerar la generación en oMLX.
- Modelo sin censura (abliterated/uncensored): no aplica rechazos de seguridad.
- Soporte de tool calling y agentes en arneses de código compatibles (DeepSeek Harness, OpenCode, Claude Code, Codex).
- Capacidad de instalar paquetes desde internet cuando el arnés lo permite (instaló Z3 en un caso).

## Casos de uso

- Ingeniería inversa de software y análisis binario: el modelo demostró resolver retos de ingeniería inversa de iOS (codificación personalizada, AES y máquina virtual) trabajando de forma autónoma en un arnés de código con 45 minutos por nivel; es adecuado por su rendimiento en ensamblador arm64 y Swift/Objective-C.
- Auditoría de seguridad y análisis estático de código: con 90,4% de acierto en preguntas estáticas sobre ensamblador, JavaScript, Swift, Objective-C y trazas de llamadas en prompts de hasta 121K tokens, sirve para revisar código obfuscado y aritmética ofuscada.
- Asistente de desarrollo en local en Apple Silicon: su ventana amplia y su integración con oMLX permiten mantener conversaciones multi-turno con código de ~8,6K tokens y hasta seis peticiones paralelas (146 tok/s agregados), útil para autocompletado y refactorización local sin nube.
- Investigación sobre modelos sin censura: al estar abliterated y cuantizado, permite estudiar el comportamiento sin rechazo en entornos controlados, siempre con las advertencias de uso responsable.
- Automatización de tareas agénticas con visión: su soporte image-text-to-text permite procesar capturas de pantalla, diagramas o interfaces junto con código en flujos de depuración.
- Análisis de trazas de ejecución: razona sobre trazas de llamadas de hasta 121K tokens y puede integrarse en pipelines de diagnóstico de fallos en aplicaciones móviles.
- Evaluación de cuantizaciones mixtas MoE: sirve como referencia para comparar calidad y velocidad de técnicas oQe con MTP frente a pesos BF16 en investigación de compresión.

## Benchmarks y rendimiento

Pruebas agénticas de ingeniería inversa de iOS (conjunto privado de tres niveles, 45 minutos por nivel, MTP activado, dos peticiones concurrentes):

| Arnés | Nivel 1 | Nivel 2 | Nivel 3 | Resueltos |
|---|---|---|---|---|
| DeepSeek Harness | resuelto, 11,3 min | resuelto, 4,0 min | resuelto, 37,5 min | 3 / 3 |
| OpenCode | resuelto, 11,3 min | resuelto, 3,9 min | tiempo agotado dos veces | 2 / 3 |
| Claude Code | resuelto, 17,2 min | resuelto, 15,9 min | tiempo agotado | 2 / 3 |
| Codex | respuesta incorrecta (2 de 27 caracteres) | resuelto, 4,7 min | tiempo agotado | 1 / 3 |

Notas: cada celda es una ejecución salvo OpenCode nivel 3, repetida por un bloqueo de permisos de macOS; las diferencias pequeñas se consideran ruido. Qwen3.8 Flash-Next (uncensored oQ6e-mtp, temperature 0,3) también resolvió 3/3 en DeepSeek Harness en 55 minutos, frente a 53 minutos aquí.

Preguntas estáticas de ingeniería inversa (16 tareas, 114 respuestas):

| Métrica | Valor |
|---|---|
| Puntuación total | 103 / 114 (90,4%) |
| Swift, Objective-C, máquina virtual, aritmética ofuscada | todas correctas |
| Trazas manuales paso a paso | 65% |
| Aritmética manual | 78% |
| Estabilidad de temperatura (0,6 vs 1,0) | 75/81 vs 74/81 (ruido) |

Rendimiento en peticiones paralelas (cada petición ~8,6K tokens de código):

| Peticiones paralelas | Throughput total | Velocidad por petición | Tiempo medio al primer token |
|---|---|---|---|
| 1 | 106 tok/s | 144 tok/s | 1,9 s |
| 2 | 122 tok/s | 83 tok/s | 3,3 s |
| 4 | 135 tok/s | 49 tok/s | 6,3 s |
| 6 | 146 tok/s | 36 tok/s | 9,3 s |

En una ejecución agéntica de 53 minutos con MTP activado se midió una media de 129 tok/s. No hay benchmarks estándar (MMLU, HumanEval, GSM8K) publicados en la información disponible.

## Requisitos de hardware

- VRAM/memoria: ~151 GiB de memoria unificada cableada tras cargar el modelo (unos 9 GiB antes de cargar); hasta ~157 GiB con seis peticiones paralelas. El peso en disco es de 151,3 GB (140,9 GiB).
- GPU/equipo recomendado: Mac Studio con M5 Ultra y 256 GB de memoria unificada (entorno probado). No cabe en GPU de consumo ni en GPU de datacenter con menos de ~160 GB de memoria; no hay datos de ejecución en GPU NVIDIA en la información disponible.
- Opciones de despliegue: oMLX v0.8.9 o superior (probado con límite de memoria de 212 GiB). No se mencionan vLLM, llama.cpp, Ollama ni TGI; el formato MLX no es directamente compatible con GGUF.
- Latencia y throughput: 144 tok/s por petición con una sola petición, 36 tok/s por petición con seis (146 tok/s agregados); tiempo al primer token entre 1,9 s y 9,3 s según concurrencia. En ejecución agéntica de 53 minutos, 129 tok/s de media.
- Muestreo recomendado: temperature 1,0, top_p 0,95, top_k 20.
- Requisito de software: oMLX v0.8.9; versiones anteriores no fueron probadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Agent-Venus-125BA6B-abliterated-oQ6e-mtp (este) | 180B lógicos, ~6,72 bits/peso | no disponible | 3/3 en CTF iOS con DeepSeek Harness; 90,4% en 114 respuestas estáticas | qwen-community-1.0 | Hugging Face, formato MLX |
| Qwen3.8-Flash-Next (uncensored oQ6e-mtp) | no disponible | no disponible | 3/3 en CTF iOS con DeepSeek Harness en 55 min | no disponible | Hugging Face |
| inclusionAI/Agent-Venus-125BA6B | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| molt416/Agent-Venus-125BA6B-abliterated | no disponible | no disponible | no disponible | no disponible | Hugging Face |

No hay datos de benchmarks comparativos con MMLU, HumanEval o GSM8K en la información proporcionada.

## Limitaciones y advertencias

- Modelo sin censura: los pesos fuente fueron abliterados para eliminar el comportamiento de rechazo y esta cuantización no añade entrenamiento de seguridad; puede generar contenido dañino o inapropiado.
- Riesgo de alucinación: no se han publicado evaluaciones de fidelidad; en razonamiento aritmético manual y trazas paso a paso rinde por debajo (65% y 78%), por lo que se recomienda darle herramientas de código.
- Idiomas: solo inglés y chino; no hay soporte documentado de español.
- Contexto: no se especifica la longitud de contexto oficial; las pruebas usan prompts de hasta 121K tokens y hasta 131.072 tokens de salida.
- Licencia qwen-community-1.0: conviene revisar sus términos antes de uso comercial; la model card la etiqueta como "other" y no detalla restricciones.
- Hardware: requiere una cantidad de memoria unificada cercana a 160 GiB; no es viable en GPU de consumo habitual. Solo probado en Apple Silicon con oMLX 0.8.9.
- Repositorio grande (151,3 GB) y con 0 descargas y 0 likes en el momento de la consulta; es una cuantización reciente (creada el 28 de diciembre de 2026).
- Las pruebas agénticas son de una ejecución por celda en la mayoría de los casos, por lo que las diferencias pequeñas no son significativas.
- El recuento de parámetros del repositorio está sin verificar; los datos de 180B proceden de las cabeceras de los safetensors.

## Enlaces

- Hugging Face: https://huggingface.co/ady0402/Agent-Venus-125BA6B-abliterated-oQ6e-mtp
- Modelo base: https://huggingface.co/molt416/Agent-Venus-125BA6B-abliterated
- Modelo origen (Agent-Venus): https://huggingface.co/inclusionAI/Agent-Venus-125BA6B
- Modelo origen (Qwen3.8-Flash-Next): https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Herramienta oMLX: https://github.com/jundot/omlx
