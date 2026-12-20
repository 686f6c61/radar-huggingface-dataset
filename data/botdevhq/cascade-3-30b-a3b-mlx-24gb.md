# botdevhq/Cascade-3-30B-A3B-MLX-24GB

## Resumen

Cascade-3 30B-A3B es un modelo de razonamiento de NVIDIA Labs con arquitectura híbrida Mamba-MoE-Attention, con aproximadamente 31,6B de parámetros totales y unos 3B activos por token. Esta ficha concreta es una conversión comunitaria a formato MLX realizada por botdevhq, pensada para ejecutarse en Macs con Apple Silicon dentro de un presupuesto de memoria de 24 GB. No es una publicación oficial de NVIDIA.

La conversión reduce los pesos originales en BF16 (58,84 GiB) a pesos afines MLX de 15,06 GiB, lo que permite servir el modelo íntegramente en RAM en equipos de consumo con GPU unificada. El modelo base está orientado a razonamiento, uso de herramientas y generación de código, con modo de pensamiento activado por defecto y una ventana de contexto admitida de 64K tokens bajo el límite de memoria de 18 GiB.

Su relevancia práctica radica en que demuestra que un modelo MoE híbrido de ~30B puede ejecutarse en hardware de consumo Apple con velocidades de decodificación de 61-64 tok/s y lectura de prompts de 538-623 tok/s, manteniendo capacidades de razonamiento y tool calling compatibles con la API de OpenAI y con clientes como Claude Code.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida: 52 capas (23 Mamba, 23 MoE, 6 atención); transformer híbrido con Mamba |
| Parametros totales | ~31,6B (aprox.) |
| Parametros activos | ~3B (6 expertos activos de 128 por capa MoE) |
| Longitud de contexto | 64K tokens admitidos (32K configurado en las pruebas; 64K admitido bajo límite de 18 GiB) |
| Tipos de cuantizacion | Pesos afines MLX cuantizados (15,06 GiB); el autor menciona también una conversión all-8-bit propia de 31,25 GiB como referencia |
| Idiomas soportados | Inglés (en) |
| Licencia | openmdw-1.1 (etiquetada como "other" en HF) |
| Formato de pesos | MLX safetensors (librería mlx) |
| Modelo base | nvidia/Nemotron-Labs-Cascade-3-30B-A3B (revisión 69f8b672dd1512d2c3025183798d2276ef400c52) |
| Tamaño del repo | 16,2 GB |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El modelo base es un transformer híbrido de 52 capas que combina 23 capas Mamba (modelo de espacio de estados), 23 capas de mezcla de expertos (MoE) y 6 capas de atención clásica. Cada capa MoE dispone de 128 expertos enrutados, de los cuales se activan 6 por token, lo que da lugar a ~31,6B de parámetros totales con ~3B activos. Esta combinación busca reducir el coste de inferencia respecto a un transformer denso equivalente, manteniendo capacidad de razonamiento.

La model card de esta conversión no detalla el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base. Tampoco se documentan innovaciones específicas de entrenamiento más allá de la propia arquitectura híbrida Mamba-MoE. El autor sí indica que el modelo base usa un chat template de NVIDIA con modo de pensamiento activado por defecto, y que con el pensamiento desactivado el rendimiento en tareas de razonamiento cae notablemente.

## Capacidades

- Generación de texto conversacional en inglés.
- Razonamiento con modo de pensamiento (thinking) activado por defecto; el autor advierte que desactivarlo degrada el rendimiento en razonamiento.
- Generación de código: en la batería de 12 tareas del autor, 6/6 en coding en la mejor semilla.
- Uso de herramientas (tool calling / function calling): 3/3 en la mejor semilla; soporta tool calls en streaming.
- Razonamiento multi-paso dentro del modo thinking.
- Compatibilidad con la API de OpenAI (`/v1/chat/completions`) y con la API de Anthropic (`/v1/messages`, `/v1/messages/count_tokens`).
- Capacidad de manejar prompts largos (hasta 64K tokens admitidos; pruebas con hechos plantados en prompts de 4.303, 33.914 y 61.907 tokens).
- Capacidad multilingüe limitada: solo inglés declarado.
- Visión: la model card menciona `--no-vision` en las pruebas, pero no se documentan capacidades de visión en esta conversión; se considera no disponible.

## Casos de uso

- Asistente de código local en Mac: el modelo puede servir como backend de Claude Code, Cursor o Cline mediante la API compatible con `/v1/messages` y `/v1/chat/completions`, ejecutándose íntegramente en RAM sin depender de la nube.
- Razonamiento con contexto largo en local: con 64K tokens admitidos y 538-623 tok/s de lectura de prompt, es adecuado para analizar documentos extensos o bases de código completas en un Mac de 24 GB.
- Automatización con tool calling: soporta function calling y streaming de tool calls, por lo que puede integrarse en pipelines de agentes que invocan APIs externas o ejecutan comandos.
- Atención al cliente o chat multi-turno en inglés: la ventana de 64K permite mantener conversaciones largas con historial extenso, aunque el modelo decodifica una sola petición a la vez en mlx-serve.
- Evaluación e investigación de arquitecturas híbridas Mamba-MoE: útil para investigadores que quieran experimentar con un MoE híbrido de ~30B en hardware de consumo sin necesidad de GPUs de datacenter.
- Prototipado de agentes multi-paso: el modo thinking activado por defecto y las puntuaciones de 9/12 a 11/12 en la batería del autor lo hacen viable para tareas de razonamiento estructurado, siempre que se le dé margen de tokens suficiente.
- Servidor local compatible con OpenAI para aplicaciones existentes: al exponer `http://127.0.0.1:8080/v1`, cualquier cliente que use la API de OpenAI puede apuntar al modelo sin cambios de código.

## Benchmarks y rendimiento

Los datos disponibles provienen de la batería propia del autor (12 tareas) y de mediciones de velocidad, no de benchmarks estándar como MMLU o HumanEval. No se han publicado resultados de benchmarks estándar en la información disponible.

| Prueba (M4 Pro, límite GPU 18 GiB) | Resultado |
|---|---|
| Batería de 12 tareas, semillas 17 / 29 / 43 | 9/12 / 11/12 / 9/12 |
| Coding / reasoning / tools, mejor semilla (29) | 6/6 / 2/3 / 3/3 |
| Decodificación mediana durante las tareas | 61,3 - 62,1 tok/s |
| Decodificación, una petición (Python / raw / chat / reasoning) | 64,1 / 62,3 / 63,5 / 63,9 tok/s |
| Dos peticiones simultáneas (total) | 61,6 tok/s |
| Lectura de prompt, 4.303 tokens | 622,7 tok/s (6,9 s) |
| Lectura de prompt, 33.914 tokens | 537,5 tok/s (63,1 s) |
| Lectura de prompt, 61.907 tokens (límite 24 GiB) | 479,3 tok/s |
| Tiempo de arranque | 5,4 s |
| Peso de pesos en preflight | 15,06 GB |
| Pico de memoria wired del sistema (32K) | 19,41 GiB |
| Pico de memoria wired del sistema (64K) | 18,86 GiB |
| Swapouts / errores de Metal | 0 / 0 |
| Suite de bordes de API | 37 pass, 0 fail, 1 warning |
| Tokens de control filtrados | 0 |
| Divergencia KL media frente a conversión all-8-bit propia | 0,143 (81,3% acuerdo top-1) |

Nota del autor: el tier de 24 GB está emulado sobre un Mac mini M4 Pro de 64 GB con `--gpu-ceiling-gib 18`; no se ha probado en un Mac físico de 24 GB.

## Requisitos de hardware

- VRAM/RAM estimada: pesos de 15,06 GiB; pico de memoria wired del sistema de 19,41 GiB con contexto de 32K y 18,86 GiB con 64K bajo límite de 18 GiB.
- GPU recomendadas: Apple Silicon con GPU unificada; las mediciones se hicieron en un Mac mini M4 Pro de 64 GB.
- Cabe en GPU de consumo: sí, en Macs con Apple Silicon y al menos 24 GB de memoria unificada (tier objetivo), aunque el autor no lo ha verificado en un Mac físico de 24 GB.
- Opciones de despliegue: `botdev-local` 0.2.2 o superior, que descarga el runtime `botdevhq/mlx-serve` v26.12.4-botdev.11 y sirve en `http://127.0.0.1:8080/v1`. Compatible con clientes que hablan la API de OpenAI y de Anthropic (Claude Code, Cursor, Cline, Open WebUI, pi).
- Latencia y throughput: 61-64 tok/s de decodificación con una petición; 538-623 tok/s de lectura de prompt; una sola petición concurrente real (las peticiones adicionales comparten los ~62 tok/s).
- Requisitos de sistema: macOS 26.2 o superior; no requiere brew, Xcode ni Python para la instalación rápida.

## Comparativa con modelos similares

No se dispone de datos de benchmarks estándar del modelo base ni de alternativas en la información proporcionada, por lo que la comparación se limita a características estructurales.

| Modelo | Parámetros totales / activos | Contexto | Licencia | Formato / disponibilidad |
|---|---|---|---|---|
| Cascade-3 30B-A3B (esta conversión MLX) | ~31,6B / ~3B | 64K admitidos | openmdw-1.1 | MLX safetensors, 15,06 GiB |
| nvidia/Nemotron-Labs-Cascade-3-30B-A3B (base) | ~31,6B / ~3B | no disponible en la información | no disponible en la información | BF16, 58,84 GiB |
| Conversión all-8-bit del autor | ~31,6B / ~3B | no disponible | openmdw-1.1 | 31,25 GiB |
| Otras alternativas MoE de ~30B | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Solo soporta inglés; no hay capacidades multilingües declaradas.
- Riesgo de alucinación no cuantificado; el autor reporta fallos concretos en su batería: respuestas en formato JSON donde se pedía un array, strings donde se pedían enteros, tool calls incompletos y agotamiento del límite de tokens antes de devolver código.
- El modo thinking está activado por defecto y es necesario para el rendimiento en razonamiento; con thinking desactivado el modelo puntúa mucho peor.
- Con decodificación greedy (`temperature: 0`) y límite de 4.096 tokens, la batería bajó a 9/12 de forma consistente; se recomienda el muestreo por defecto (`temperature: 1.0`, `top_p: 0.95`) y dar margen de tokens.
- Concurrencia limitada: el modelo híbrido Mamba-MoE decodifica una petición a la vez en mlx-serve; las peticiones concurrentes comparten el mismo throughput de ~62 tok/s.
- Las mediciones se hicieron en un Mac de 64 GB con límite emulado de 18 GiB, no en un Mac físico de 24 GB; el autor lo califica como evidencia, no como prueba.
- La licencia openmdw-1.1 debe revisarse antes de uso comercial; la model card la etiqueta como "other" en Hugging Face.
- No es una publicación oficial de NVIDIA ni está afiliada o respaldada por NVIDIA.
- La evaluación de calidad frente a precisión completa no está disponible; la comparación KL de 0,143 es frente a una conversión cuantizada propia, no frente al modelo BF16 original.
- Un warning conocido en la suite de bordes: en modo streaming, la salida cortada por una secuencia de parada conserva un espacio final que la respuesta JSON recorta.
- No se documentan capacidades de visión en esta conversión; las pruebas se ejecutaron con `--no-vision`.

## Enlaces

- Hugging Face: https://huggingface.co/botdevhq/Cascade-3-30B-A3B-MLX-24GB
- Modelo base: https://huggingface.co/nvidia/Nemotron-Labs-Cascade-3-30B-A3B
- Guía de instalación y selección por tamaño de Mac: https://bot.dev/local
- Configuración de clientes (pi, Claude Code, Cursor, Cline, Open WebUI): https://bot.dev/local#connect
- Runtime mlx-serve: https://github.com/botdevhq/mlx-serve
