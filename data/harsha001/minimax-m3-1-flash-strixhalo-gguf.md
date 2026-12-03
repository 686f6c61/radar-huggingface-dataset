# Harsha001/MiniMax-M3.1-Flash-StrixHalo-GGUF

## Resumen

MiniMax-M3.1-Flash-StrixHalo-GGUF es una compilación cuantizada y podada del modelo MiniMax-M3.1-Flash, publicada por el usuario Harsha001 (repositorio ROCmFPX) con el objetivo explícito de que quepa en una única máquina AMD Ryzen AI Max+ 395 con 128 GB de memoria unificada. El modelo original es un transformer MoE de MiniMax con 313.211.018.421 parámetros totales; las versiones de Unsloth más pequeñas (UD-IQ1_M, 129,4 GB y UD-IQ2_XXS, 135 GB) seguían sin caber en el presupuesto de memoria de un Strix Halo, por lo que este autor elimina los expertos enrutados menos utilizados de cada capa MoE en lugar de recuantizar los tensores.

El resultado son dos builds de aproximadamente 96,6-96,8 GB (unos 90 GiB): `UD-IQ1_M-E93` (93 de 128 expertos por capa, recomendado) y `UD-IQ2_XXS-E89` (89 de 128 expertos). Cada build ocupa tres ficheros GGUF y deja margen para un contexto de 64K (unos 8 GB de caché KV) dentro de un presupuesto de GPU de ~100 GiB. Es una release de prueba comunitaria: verificada en CPU y en una NVIDIA GB10 con CUDA, pero todavía no ejecutada en hardware Strix Halo real.

La relevancia actual es doble: por un lado, demuestra una técnica de poda de expertos (REAP) aplicada a un modelo MoE de gran tamaño para llevarlo a hardware de consumo profesional; por otro, expone con transparencia el coste de calidad de esa poda (perplejidad de 61,96 frente a 52,02 del fichero sin podar). Es texto únicamente: no incluye el proyector de visión ni el modelo draft especulativo del original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos); detalles de capas y atención no disponibles |
| Parametros totales | 313.211.018.421 (modelo base, safetensors) |
| Parametros activos | no disponible |
| Longitud de contexto | 65.536 tokens (64K) en la configuración recomendada con `-c 65536` |
| Tipos de cuantizacion | GGUF de bajo bit (1-2 bits): UD-IQ1_M y UD-IQ2_XXS de Unsloth, con poda de expertos; no se recuantiza |
| Idiomas soportados | no disponible (la model card no los detalla) |
| Licencia | MiniMax Community License (licencia "other", nombre `minimax-community`) |
| Formato de pesos | GGUF (3 ficheros por build) |

Otros datos: tamaño del repositorio 193,4 GB (suma de ambos builds; solo se descarga uno), ~96,6 GB para `UD-IQ1_M-E93` y ~96,8 GB para `UD-IQ2_XXS-E89`, creado el 2026-10-27 y actualizado el 2026-11-29, 3.191 descargas.

## Arquitectura y entrenamiento

El modelo base es un transformer con arquitectura de mezcla de expertos (MoE) de MiniMax, con 313.211 millones de parámetros totales. La model card de esta compilación no detalla el número de capas, la dimensión oculta, el número de expertos activos por token ni la composición del dataset de entrenamiento original; tampoco indica si hubo RLHF, DPO u otras fases de alineamiento. Lo que sí se documenta es el proceso de derivación: se parte de los ficheros GGUF de Unsloth (`unsloth/MiniMax-M3.1-Flash-GGUF`) y se eliminan los expertos enrutados menos usados de cada capa MoE, junto con sus filas de router. Ningún tensor conservado se recuantiza: son los de Unsloth byte a byte.

La selección de expertos se hizo con la puntuación REAP (peso del router multiplicado por el tamaño de salida del experto, promediado sobre los tokens que llegan a ese experto), medida sobre 98.304 tokens de texto y código mezclados. Como no hay copia en precisión completa en el lado del autor, las puntuaciones se midieron sobre el fichero UD-IQ2_XXS de Unsloth. El build de 93 expertos conserva el 88,1% del peso de enrutamiento y el de 89 expertos el 86,0%; las listas de expertos conservados están en el directorio `keep/`. El modelo es de tipo "thinking": genera cadenas de razonamiento, por lo que requiere un presupuesto de tokens de salida generoso.

## Capacidades

- Generación de texto conversacional con plantilla de chat integrada (compatible con `llama-server --jinja`).
- Razonamiento multi-paso en modo "thinking", con cadenas de razonamiento extensas antes de la respuesta final.
- Resolución de problemas matemáticos de tipo GSM8K con formato de respuesta final explícito.
- Generación y comprensión de código (el corpus de calibración de la poda incluye texto y código fuente).
- Capacidades multilingües: no documentadas en la model card; no disponibles.
- Tool calling / function calling: no documentado en la información disponible.
- Capacidades de agente: no documentadas.
- Visión: no incluida (el proyector de visión del original se excluye y no se probó).
- Decodificación especulativa: no incluida (el modelo draft del original se excluye y no se probó).

## Casos de uso

- Razonamiento matemático y resolución de problemas paso a paso en local: el modelo obtiene 191/200 en las primeras 200 preguntas de GSM8K con decodificación greedy, lo que lo hace adecuado para asistentes de matemáticas que deben funcionar sin conexión en una máquina Strix Halo.
- Asistencia de programación en estación de trabajo única: el corpus de calibración incluye código y el modelo conserva 88,1% del peso de enrutamiento con 93 expertos, por lo que puede emplearse para explicar, revisar y completar código dentro de un presupuesto de ~100 GiB de memoria gráfica.
- Laboratorio de investigación sobre poda de MoE: los ficheros `keep/` y las puntuaciones REAP permiten reproducir y comparar estrategias de poda (93 vs 89 expertos) sobre el mismo modelo base.
- Despliegue en hardware de memoria unificada: con 64K de contexto y ~90 GiB de pesos, encaja en un Ryzen AI Max+ 395 con 128 GB para tareas de conversación de contexto largo, como resumir documentos extensos o mantener diálogos multi-turno.
- Evaluación comparativa de backends (Vulkan, CUDA, CPU): útil para estudiar cómo las diferencias de redondeo entre backends alteran la selección de expertos en modelos MoE podados (coincidencia del token superior del 82-83% entre CUDA y CPU, KL media de 0,20-0,26).
- Prototipado de asistentes conversacionales autoalojados con licencia comunitaria: para uso no comercial es gratuito, lo que permite experimentar con un modelo de 313B parámetros sin coste de licencia.
- Benchmarking de kernels de bajo bit en Vulkan: el autor señala que los kernels de 1-2 bits para expertos aún no están optimizados, por lo que sirve como banco de pruebas para su desarrollo en el fork ROCmFPX.

## Benchmarks y rendimiento

Datos publicados por el autor (no son cifras de Strix Halo; se midieron en una NVIDIA DGX Spark GB10 con CUDA):

| Build | Perplejidad (menor es mejor) | GSM8K (200 primeras preguntas) | Respuestas truncadas | Longitud media de respuesta | Velocidad de prompt pp512 |
|---|---|---|---|---|---|
| UD-IQ1_M-E93 (recomendado) | 61,96 | 191/200 (95,5%) | 0 | 285 tokens | 218 t/s |
| UD-IQ2_XXS-E89 | 62,11 | 191/200 (95,5%) | 2 | 357 tokens | 315 t/s |
| Unsloth UD-IQ1_M sin podar (referencia) | 52,02 | no disponible con el mismo setup | — | — | — |

Metodología de perplejidad: 8 fragmentos de 2.048 tokens de texto mixto de Wikipedia en inglés y código fuente, ejecutados en CPU con el mismo texto para todas las filas. Metodología de GSM8K: `llama-server` con plantilla de chat embebida, decodificación greedy, hasta 6.144 tokens de salida, 4 peticiones en paralelo, puntuando la línea "Final answer: <número>". La velocidad de generación (tg128) fue de unos 12,6 t/s en la GB10, pero con otras tareas de CPU en marcha, por lo que debe tomarse como cota inferior. No hay resultados de MMLU, HumanEval ni otros benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/memoria gráfica estimada: ~100 GiB utilizables por la GPU para pesos (~90 GiB) más caché KV de 64K (~8 GB).
- GPU objetivo: una AMD Ryzen AI Max+ 395 (Strix Halo) con 128 GB de memoria unificada. En Windows hay que reservar la mayor memoria gráfica posible en BIOS o AMD Software dejando RAM suficiente al sistema; en Linux hay que elevar el límite GTT.
- GPU de referencia para pruebas: NVIDIA DGX Spark (GB10, CUDA). No se han publicado cifras de Strix Halo.
- No cabe en GPU de consumo convencionales (RTX 4090, 24 GB); requiere hardware de memoria unificada de gran capacidad o múltiples GPU.
- Opciones de despliegue: `llama-server` del fork ROCmFPX compilado con `-DGGML_VULKAN=ON`, con `-ngl 99 -c 65536 --jinja`. También se ha probado con CUDA y CPU. No se documenta compatibilidad con vLLM, TGI u Ollama.
- Latencia y throughput: prompt 218-315 t/s (pp512 en GB10) y generación ~12,6 t/s (tg128, cota inferior). Se espera baja velocidad inicial en Vulkan porque los kernels de expertos de 1-2 bits no están optimizados.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Perplejidad | GSM8K | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| MiniMax-M3.1-Flash-StrixHalo UD-IQ1_M-E93 (este) | 313,2B (podado a 93/128 expertos) | 64K | 61,96 | 191/200 | MiniMax Community | GGUF, ~96,6 GB |
| MiniMax-M3.1-Flash-StrixHalo UD-IQ2_XXS-E89 (este) | 313,2B (podado a 89/128 expertos) | 64K | 62,11 | 191/200 | MiniMax Community | GGUF, ~96,8 GB |
| Unsloth UD-IQ1_M sin podar | 313,2B (128/128 expertos) | no disponible | 52,02 | no disponible | MiniMax Community | GGUF, 129,4 GB |
| Unsloth UD-IQ2_XXS sin podar | 313,2B (128/128 expertos) | no disponible | no disponible | no disponible | MiniMax Community | GGUF, 135 GB |

No se dispone de datos de otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Pérdida de calidad medible por la poda: perplejidad de 61,96 frente a 52,02 del fichero sin podar; el propio autor lo describe como "el precio de caber en 128 GB".
- GSM8K es fácil para un modelo de este tamaño: los 191/200 demuestran que las builds podadas siguen razonando, no que igualen al original en tareas más difíciles.
- Estado de release de prueba comunitaria: no se ha ejecutado en Strix Halo; las cifras son de una GB10 con CUDA y la velocidad de generación es una cota inferior.
- Diferencias entre backends: CUDA y CPU coinciden en el token superior solo el 82-83% de las veces (KL media 0,20-0,26); el router del modelo podado tiene casi empates entre expertos, por lo que no se debe esperar salida idéntica en Vulkan, CUDA y CPU.
- Solo texto: sin visión ni decodificación especulativa; esas partes del original no se incluyen ni se probaron.
- Riesgo de alucinación: no cuantificado en la información disponible, pero es un modelo de lenguaje generativo sin datos de evaluación de veracidad.
- Sesgos: no documentados en la model card.
- Idiomas: no documentados; el corpus de calibración es texto en inglés y código.
- Licencia MiniMax Community: uso no comercial gratuito; el uso comercial tiene condiciones (aviso "Built with MiniMax M3.1-Flash", aviso o autorización escrita de MiniMax según ingresos) y la licencia enumera usos prohibidos. Hay que leer `LICENSE` antes de usar los ficheros.
- Requiere ajustar el límite de memoria gráfica del sistema (BIOS en Windows, GTT en Linux) y cerrar otros programas que usen la GPU.
- Es un modelo "thinking": necesita presupuesto de tokens de salida amplio o las respuestas se truncan.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Harsha001/MiniMax-M3.1-Flash-StrixHalo-GGUF
- Modelo base: https://huggingface.co/MiniMaxAI/MiniMax-M3.1-Flash
- GGUF de Unsloth: https://huggingface.co/unsloth/MiniMax-M3.1-Flash-GGUF
- Repositorio ROCmFPX: https://github.com/HarshaVardhan3002/ROCmFPX
- Página de votación de próximas cuantizaciones: https://harshavardhan3002.github.io/ROCmFPX/
- Licencia: fichero `LICENSE` dentro del repositorio de Hugging Face
