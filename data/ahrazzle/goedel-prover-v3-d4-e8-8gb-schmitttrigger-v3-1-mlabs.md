# ahrazzle/Goedel-Prover-V3-D4-E8-8GB-SchmittTrigger-v3.1-mlabs

## Resumen

SiliGoedel-V3.1 es un modelo especializado en demostración automática de teoremas en Lean 4, derivado de PrincetonPLI/Goedel-Prover-V3 y publicado por Moissanite Labs (usuario ahrazzle). Su objetivo es ejecutar búsqueda de pruebas Lean 4 en GPU de consumo con 8 GiB de VRAM, mediante una pila de cuantización propia (SiliQuant) basada en retículos D4/E8 que comprime los pesos a 2,5299 bits por peso. El repositorio ocupa 8,6 GB e incluye un archivo de pesos `.slqw v4` de 7,9215 GiB y un sidecar de recuperación BF16 de 97,07 MiB.

La novedad de la versión 3.1 respecto a SiliGoedel-V3 es un filtro de estado entero en el bucle de generación denominado Schmitt Proof-Loop Stabilizer, que detecta sufijos periódicos exactos (periodo de 3 a 64 tokens con al menos 12 tokens coincidentes) y penaliza continuaciones repetitivas con histéresis de dos umbrales. Los pesos son idénticos byte a byte a los de V3, sin recuantización. Según la model card, el filtro reduce un 28,57 % los bucles de tácticas rechazados por el compilador (de 21 a 15 sobre 320 intentos) sin alterar Pass@1 (8/80) ni Pass@4 (20/80) en 80 teoremas Lean 4 reservados.

Es relevante porque demuestra que un prover de teoremas de tamaño considerable puede caber en una GPU de portátil (RTX 3080 Laptop, 7,2335 GiB de pico) con un formato de pesos no estándar y un kernel CUDA propio, a costa de requerir la librería `libsili_vertical.so` y la librería `custom-cuda` en lugar de los runners habituales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de Goedel-Prover-V3; detalles finos no disponibles) |
| Parametros totales | no disponible (el archivo contiene 851 tensores de texto) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Empaquetado en retículos D4/E8 a 2,5299 bits por peso (formato `.slqw v4`) más sidecar de recuperación rank-16 en BF16 |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 (heredada de PrincetonPLI/Goedel-Prover-V3) |
| Formato de pesos | `.slqw v4` (archivo `siligoedel_v3.slqw`, 7,9215 GiB) + `lora_k1_recovery.safetensors` (97,07 MiB) |

## Arquitectura y entrenamiento

El modelo desciende de PrincetonPLI/Goedel-Prover-V3, un prover de teoremas para Lean 4, y de la versión intermedia ahrazzle/SiliGoedel-V3. La model card no detalla la arquitectura interna ni el proceso de entrenamiento (número de tokens, composición del dataset, uso de RLHF o DPO), por lo que esos datos no están disponibles. Lo que sí se documenta es la pila de compresión: los pesos se empaquetan en retículos D4 y E8 con un error de ida y vuelta de Voronoi de 0,0, y se complementan con un sidecar de recuperación de rango 16 en BF16.

La innovación de la versión 3.1 es el Schmitt Proof-Loop Stabilizer, un filtro de estado entero integrado en el runtime de generación (`verify_siligoedel_v3_1.py`). Detecta repeticiones exactas con periodo de 3 a 64 tokens que coincidan durante al menos 12 tokens, de modo que las pruebas Lean legítimas que reutilizan `rw`, `simp` y nombres de binder no se ven afectadas. Usa histéresis de dos umbrales: un contador sube 2 mientras el bucle persiste y baja 1 en caso contrario, activándose en 8 y desactivándose solo por debajo de 4. Mientras está activo penaliza como máximo 4 tokens de continuación exacta con un valor de 10,0, nunca bloquea el token de fin de secuencia y se limpia por completo cuando el bucle se rompe.

## Capacidades

- Generación de pasos de prueba en Lean 4 para enunciados ya formalizados.
- Búsqueda de pruebas con múltiples intentos (Pass@k) y evaluación offline mediante `lean 4.36.0` y `leanchecker --fresh` con axiomas vacíos.
- Detección y mitigación de bucles de tácticas repetitivas mediante el Schmitt Proof-Loop Stabilizer.
- Ejecución en GPU CUDA con 8 GiB de VRAM y kernel propio (`libsili_vertical.so`).
- No es un modelo de chat general: no está pensado para conversación abierta ni para tareas fuera de la demostración formal.
- Soporte de tool calling, agentes, visión, audio o modo de razonamiento explícito: no disponible.

## Casos de uso

- Búsqueda local de pruebas Lean 4 en portátiles: el modelo cabe en 7,2335 GiB de VRAM en una RTX 3080 Laptop, lo que permite iterar sobre teoremas formalizados sin depender de un clúster.
- Integración en pipelines de verificación formal: puede invocarse desde scripts que alimenten enunciados Lean y validen las pruebas generadas con `leanchecker`, descartando las que no compilen.
- Generación de candidatos con Pass@4: con 20/80 de acierto en cuatro intentos, es adecuado para un flujo que lance varias muestras por teorema y seleccione la primera que verifique.
- Reducción de coste en tokens durante búsqueda: el filtro Schmitt evita que el modelo consuma el presupuesto de tokens en ciclos de `rw` o `simp`, lo que abarata las ejecuciones fallidas.
- Evaluación comparativa de cuantización: al mantener los pesos idénticos a V3, sirve como banco de pruebas para medir el efecto de cambios en el runtime de generación sin confundirlo con cambios de pesos.
- Despliegue en entornos con GPU de gama media: con 112,82 tok/s en A100 y 5,11 a 5,45 tok/s en RTX 3080 Laptop, es viable en servidores con A100 para cargas por lotes y en estaciones locales para uso interactivo.
- Investigación sobre formatos de pesos no estándar: el par `.slqw v4` más sidecar BF16 rank-16 es un caso de estudio para quienes exploran cuantización extrema en modelos de razonamiento formal.

## Benchmarks y rendimiento

Evaluación head-to-head frente a ahrazzle/SiliGoedel-V3 sobre 80 teoremas Lean 4 reservados de Pure-`Init`, con k = 4 (320 candidatos por brazo), RNG acoplado por secuencia y calificación offline con `lean 4.36.0` y `leanchecker --fresh` con axiomas `[]`.

| Metrica | SiliGoedel-V3 | SiliGoedel-V3.1 |
|---|---|---|
| Pass@1 | 8/80 | 8/80 |
| Pass@4 | 20/80 | 20/80 |
| Intentos verificados | 30/320 | 30/320 |
| Bucles de tácticas rechazados por el compilador | 21/320 | 15/320 (-28,57 %) |
| Intervenciones falsas positivas | no aplica | 0/30 |
| Violaciones de axiomas | 0 | 0 |
| Tokens por segundo (RTX 3080 Laptop) | no disponible | 5,11 a 5,45 |
| Tokens por segundo (A100) | no disponible | 112,82 |
| VRAM pico (RTX 3080 Laptop) | no disponible | 7,2335 GiB |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: 7,2335 GiB de pico medidos en una RTX 3080 Laptop; el archivo de pesos ocupa 7,9215 GiB más 97,07 MiB de sidecar.
- GPU recomendadas: RTX 3080 Laptop (referencia medida), A100 (112,82 tok/s). No hay datos para otras GPU.
- Cabe en GPU de consumo con al menos 8 GiB de VRAM, siempre que se disponga de CUDA y del kernel `libsili_vertical.so`.
- Opciones de despliegue: runtime propio con librería `custom-cuda` y script `verify_siligoedel_v3_1.py`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 5,11 a 5,45 tok/s en RTX 3080 Laptop; 112,82 tok/s en A100. No se reporta latencia por petición.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Pass@1 (80 teoremas) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SiliGoedel-V3.1 | no disponible | no disponible | 8/80 | Apache 2.0 | Hugging Face, runtime custom-cuda |
| SiliGoedel-V3 | no disponible | no disponible | 8/80 | Apache 2.0 | Hugging Face |
| PrincetonPLI/Goedel-Prover-V3 | no disponible | no disponible | no disponible | Apache 2.0 | Hugging Face |

No se dispone de datos de parámetros, contexto ni rendimiento de los modelos base en la información proporcionada, por lo que la comparativa se limita a los resultados reportados frente a SiliGoedel-V3.

## Limitaciones y advertencias

- No es un modelo de chat general: solo demuestra enunciados ya formalizados en Lean 4.
- El filtro Schmitt reduce bucles de tácticas, pero no mejora la tasa de éxito: Pass@1 y Pass@4 son idénticos a V3 en la evaluación reportada.
- Requiere GPU CUDA y la librería `libsili_vertical.so`; no funciona con los runners estándar de Hugging Face.
- Los pesos están en un formato propietario `.slqw v4` con cuantización a 2,5299 bits por peso, lo que limita la portabilidad y la inspección con herramientas convencionales.
- Solo soporta inglés (`en`), según los metadatos.
- La evaluación se limita a 80 teoremas Pure-`Init`; no hay datos sobre otros dominios matemáticos ni sobre generalización fuera de Lean 4.
- Riesgo de alucinación en pasos de prueba: el propio diseño del filtro asume que el modelo puede entrar en ciclos repetitivos.
- Licencia Apache 2.0 heredada de PrincetonPLI/Goedel-Prover-V3; conviene revisar el enlace de licencia del repositorio base para obligaciones de atribución.
- El repositorio tiene 58 descargas y 0 likes en el momento de la consulta, por lo que el soporte de la comunidad es limitado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ahrazzle/Goedel-Prover-V3-D4-E8-8GB-SchmittTrigger-v3.1-mlabs
- Versión padre SiliGoedel-V3.1: https://huggingface.co/ahrazzle/SiliGoedel-V3.1
- Versión padre SiliGoedel-V3: https://huggingface.co/ahrazzle/SiliGoedel-V3
- Colección Flagship: https://huggingface.co/collections/ahrazzle/best-in-class-standard-stack-6b060e6988afd65942cd7768
- Repositorio SiliQuant: https://github.com/Moissanite-Labs/siliquant
- Licencia Apache 2.0 de Goedel-Prover-V3: https://github.com/princeton-pli/Goedel-Prover-V3/blob/main/LICENSE
- Modelo base PrincetonPLI/Goedel-Prover-V3: https://huggingface.co/PrincetonPLI/Goedel-Prover-V3
