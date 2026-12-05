# Climb-Ai/Climb-1.2-Photon-GGUF

## Resumen

Climb 1.2 Photon es un modelo de lenguaje de 752 millones de parámetros (0,8B) especializado en la generación de comandos de shell y en la asistencia para tareas de administración de sistemas Linux. Lo desarrolla Climb-Ai y se distribuye como cuantizaciones GGUF del modelo base `Climb-Ai/Climb-1.2-Photon`. Su propósito es actuar como copiloto de terminal: convertir instrucciones en lenguaje natural en comandos bash ejecutables, parsear logs y ayudar en diagnósticos de sistema.

El modelo parte de la arquitectura híbrida Qwen 3.5, con 24 capas que combinan Gated DeltaNet (atención lineal recurrente) y capas de atención completa. Esa arquitectura está pensada para reducir el coste computacional en contextos largos y para ejecutarse en hardware muy limitado, lo que encaja con su orientación a dispositivos de borde y a la inferencia en navegador mediante WebGPU.

La versión 1.2 corrige los problemas de olvido catastrófico y colapso de modo de revisiones anteriores y eleva la tasa de scripts bash que pasan `bash -n` y `shellcheck` al 94,3%. Es relevante ahora porque demuestra que un modelo sub-1B puede ofrecer una precisión sintáctica alta en una tarea vertical concreta, con un peso de repositorio de 0,5 GB y licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido Qwen 3.5: 24 capas con Gated DeltaNet (atención lineal) y capas de atención completa |
| Parametros totales | 752.393.024 (0,8B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q8_0, Q5_K_M, Q4_K_M, Q3_K_M (GGUF) |
| Idiomas soportados | Inglés y ruso (corpus de entrenamiento bilingüe); instrucciones de responder en el idioma del prompt |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (modelo base en safetensors) |

## Arquitectura y entrenamiento

El modelo se construye sobre la arquitectura híbrida Qwen 3.5, que intercala capas de Gated DeltaNet con atención lineal recurrente y capas de atención completa a lo largo de sus 24 bloques. El ajuste se realizó mediante LoRA sobre los módulos de atención lineal recurrente (`in_proj_qkv`, `in_proj_z`, `in_proj_b`, `in_proj_a`, `out_proj`) y sobre las capas de atención completa, de modo que la adaptación cubre los 24 bloques de la red.

El corpus de entrenamiento es un conjunto bilingüe curado de 60.000 ejemplos: 55.000 comandos de shell verificados procedentes de `F-A-I-L/bash-instruct-55k` y validados con `shellcheck`, 2.500 diálogos humanos en inglés de `HuggingFaceH4/no_robots` (chat, QA abierta y código) y 2.500 diálogos técnicos en ruso de `IlyaGusev/ru_turbo_alpaca`. La model card indica que no hay duplicados sintéticos ni ciclos de repetición de frases. La versión 1.2 se centra en eliminar el olvido catastrófico y el colapso de modo en entradas conversacionales, con un bucle de alucinación sobre información de fecha y hora que queda resuelto según el autor.

## Capacidades

- Generación de comandos bash a partir de lenguaje natural, con un prefijo `??` que fuerza la salida de un comando ejecutable sin markdown ni formato.
- Generación de one-liners y pipelines de shell para tareas de administración de sistemas.
- Parseo y análisis de logs de sistema.
- Diagnóstico de sistemas Linux: I/O, redes, systemd, almacenamiento y contenedores Docker.
- Conversación multi-turno coherente, con una tasa de repetición del 0% en la evaluación interna de 20 diálogos.
- Capacidad bilingüe inglés-ruso, con instrucción explícita de responder en el idioma del prompt.
- Modo de razonamiento con etiquetas think, heredado de la arquitectura Qwen 3.5.
- Soporte de ejecución en navegador mediante WebGPU y WebAssembly con `@wllama/wllama`.
- No se documenta soporte de tool calling ni de function calling en la información disponible.
- No se documenta soporte de visión ni de audio.

## Casos de uso

- Copiloto de terminal para administradores de sistemas: el usuario describe una tarea en lenguaje natural (por ejemplo, buscar ficheros grandes modificados en las últimas 24 horas) y el modelo devuelve el comando bash listo para ejecutar. La precisión sintáctica del 94,3% en `shellcheck` lo hace adecuado para este flujo.
- Generación de one-liners en scripts de automatización: el modelo produce comandos compactos para pipelines de CI/CD o tareas programadas, con una latencia muy baja al tratarse de un modelo de 0,8B.
- Análisis de logs en el propio servidor: al caber en 510 MB en cuantización Q4_K_M, puede desplegarse junto a los servicios monitorizados para resumir o interpretar entradas de log sin depender de una API externa.
- Diagnóstico interactivo de incidencias: el modelo puede mantener una conversación multi-turno para acotar un problema de red, permisos o almacenamiento, dado que la versión 1.2 corrige el colapso de modo en entradas conversacionales.
- Asistente Linux embebido en el navegador: mediante WebGPU y `@wllama/wllama`, se puede ofrecer una demo o herramienta de ayuda de comandos que se ejecuta íntegramente en el cliente, sin infraestructura de servidor.
- Formación y soporte a usuarios noveles: el modelo traduce intenciones en lenguaje natural a comandos seguros y explicables, útil en documentación interactiva o entornos de aprendizaje de administración de sistemas.
- Automatización en dispositivos de borde: la cuantización Q3_K_M (420 MB) permite ejecutar el modelo en hardware con memoria muy limitada para tareas de generación de comandos y consultas técnicas.

## Benchmarks y rendimiento

Evaluación empírica de 100 tareas reales en 10 categorías (I/O, redes, systemd, almacenamiento, DevOps/Docker, parseo, quoting en casos límite, seguridad y QA técnica), con validación de cada script mediante `bash -n` y `shellcheck -s bash`.

| Metrica | Climb 1.1 Photon | Climb 1.2 Photon | Delta |
|---|---|---|---|
| Ejecución bash limpia (`bash -n` + `shellcheck`) | 59/70 (84,3%) | 66/70 (94,3%) | +10,0% |
| Coherencia conversacional (cero repetición) | 14/20 (70,0%) | 20/20 (100,0%) | +30,0% |
| Fallos totales de sintaxis/generación | 15/100 | 12/100 | -20,0% de errores |
| Tasa de colapso de modo/alucinación | Alta (bucles repetitivos) | 0,0% | Resuelto |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia según cuantización: Q8_0 ~850 MB, Q5_K_M ~600 MB, Q4_K_M ~510 MB, Q3_K_M ~420 MB.
- Cabe en cualquier GPU de consumo con al menos 1 GB de memoria libre; también funciona en CPU.
- GPU recomendadas: no se especifican modelos concretos; por tamaño, cualquier GPU consumer (por ejemplo, serie RTX 30/40) o iGPU con suficiente memoria asignada es suficiente. Para despliegues en servidor, A100 o H100 no son necesarias.
- Opciones de despliegue: llama.cpp (`llama-cli`), servidores compatibles con endpoints, y ejecución en navegador mediante WebGPU con `@wllama/wllama`.
- Latencia y throughput: no disponibles de forma numérica; el autor describe el modelo como "ultra-rápido" por su tamaño de 0,8B, pero no publica cifras de tokens por segundo.
- Parámetros de generación sugeridos en la model card: `--temp 0.1` y `-n 64` para generación de comandos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Climb 1.2 Photon | 0,8B | No disponible | Copiloto Linux/bash | Apache 2.0 | GGUF en Hugging Face |
| Qwen 3.5 (base) | Según variante | No disponible | Propósito general | Según variante | Hugging Face |
| Modelos de código sub-1B de propósito general | No disponible | No disponible | Generación de código | Variable | Hugging Face |

No se dispone de datos de benchmarks comparativos con alternativas de la misma categoría en la información proporcionada. La comparación con el modelo base Qwen 3.5 es estructural: Climb 1.2 Photon es un ajuste fino vertical sobre esa arquitectura, no un modelo de propósito general.

## Limitaciones y advertencias

- El modelo está especializado en Linux/bash; su rendimiento en otras tareas de propósito general será limitado en comparación con modelos mayores.
- El corpus de conversación es bilingüe inglés-ruso; el soporte de otros idiomas, incluido el castellano, no está garantizado ni evaluado.
- El benchmark publicado es interno, de 100 tareas y sin comparación con modelos de referencia externos, por lo que debe interpretarse con cautela.
- Riesgo de alucinación en comandos: aunque la tasa de fallo sintáctico es del 12% en la evaluación del autor, un comando sintácticamente válido puede ser semánticamente incorrecto o destructivo. Se recomienda validación y revisión humana antes de ejecutar en producción.
- La alineación de seguridad frente a operaciones destructivas (`rm -rf /`, `dd`, `mkfs`, fork bombs) está planificada para la versión 1.3, no incluida en 1.2.
- La longitud de contexto no está documentada, lo que dificulta planificar su uso en conversaciones o logs muy extensos.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen 3.5 puede tener condiciones adicionales que conviene verificar.
- El repositorio tiene 255 descargas y 0 likes en el momento de la consulta, lo que indica una adopción todavía muy limitada.

## Enlaces

- Modelo GGUF en Hugging Face: https://huggingface.co/Climb-Ai/Climb-1.2-Photon-GGUF
- Modelo base: https://huggingface.co/Climb-Ai/Climb-1.2-Photon
- Demo WebGPU en Hugging Face Spaces: https://huggingface.co/spaces/Climb-Ai/climb-1.1-Photon-webgpu
- Dataset de comandos shell: https://huggingface.co/datasets/F-A-I-L/bash-instruct-55k
- Dataset de diálogos: https://huggingface.co/datasets/HuggingFaceH4/no_robots
- Dataset de diálogos técnicos en ruso: https://huggingface.co/datasets/IlyaGusev/ru_turbo_alpaca
- Runtime WebGPU para llama.cpp: https://github.com/tugot17/wllama
