# ahrazzle/Goedel-Prover-V3-D4-E8-8GB-SchmittTrigger-v3.1-mlabs

## Resumen

Goedel-Prover-V3-D4-E8-8GB-SchmittTrigger-v3.1-mlabs es una versión cuantizada en lattice y orientada a hardware modesto del demostrador de teoremas Goedel-Prover-V3, desarrollado originalmente por Princeton PLI y adaptado por Moissanite Labs / Foundation-0 (usuario de Hugging Face `ahrazzle`). Su propósito es ejecutar búsqueda de pruebas en Lean 4 sobre una GPU de consumo con 8 GiB de VRAM, manteniendo pesos comprimidos a 2,5299 bits por parámetro en un archivo `.slqw v4` de 7,9215 GiB más un sidecar de recuperación BF16 de 97,07 MiB.

La novedad frente a la versión padre V3 es el Schmitt Proof-Loop Stabilizer, un filtro de estado entero integrado en el bucle de generación que detecta bucles periódicos exactos de tácticas Lean (por ejemplo `rw [...]` o `simp [...]` repetidos) y penaliza sus continuaciones para evitar desperdiciar el presupuesto de tokens. Según la model card, reduce un 28,57 % los bucles de tácticas rechazados por el compilador (de 21 a 15 sobre 320 intentos) sin modificar Pass@1 (8/80) ni Pass@4 (20/80) sobre 80 teoremas reservados.

Es relevante porque demuestra una vía práctica de llevar demostradores formales de gran tamaño a portátiles con GPU de 8 GiB (probado en una RTX 3080 Laptop con 7,2335 GiB de pico) sin re-cuantizar los pesos y con verificación offline mediante `lean 4.36.0` y `leanchecker --fresh`.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No disponible en detalle; identificada como `qwen3_5` en los tags; transformers con cuantización en lattice (D4/E8) |
| Parámetros totales | No disponible |
| Parámetros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | Lattice packing a 2,5299 bpw (archivo `.slqw v4`), con sidecar de recuperación de rango 16 en BF16 (`lora_k1_recovery.safetensors`) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 (heredada de Princeton PLI) |
| Formato de pesos | `.slqw v4` (formato propietario de Moissanite Quant) + `.safetensors` para el sidecar |

## Arquitectura y entrenamiento

La model card no detalla el número de parámetros ni la composición del dataset de entrenamiento. Indica que el modelo deriva de PrincetonPLI/Goedel-Prover-V3 y de un iteración previa (`ahrazzle/Goedel-Prover-V3-D4-E8-8GB-v3-mlabs`, revisión `ef8dafdd2f8dc7b6ce12b1b98b99c26da94f708c`), y que la cuantización se realiza mediante empaquetado en lattice D4/E8 con 851 tensores de texto y un error de ida y vuelta Voronoi de 0,0. La versión v3.1 mantiene los pesos byte a byte idénticos a la v3, sin re-cuantización.

La innovación principal es el Schmitt Proof-Loop Stabilizer, un mecanismo de inferencia, no de entrenamiento. Detecta sufijos periódicos exactos de periodo 3 a 64 tokens con al menos 12 tokens coincidentes, aplica histéresis de dos umbrales (activación en 8, desactivación por debajo de 4, con contador que sube 2 cuando hay bucle y baja 1 en caso contrario) y, mientras está activo, penaliza hasta 4 tokens de continuación exactos con -10,0 sin bloquear nunca el token de fin de secuencia. Está integrado en el runtime de generación (`*_verify.py`).

## Capacidades

- Generación de pasos de prueba en Lean 4 para enunciados ya formalizados.
- Búsqueda de pruebas con múltiples intentos (evaluado con k = 4).
- Salida conversacional básica en inglés según la etiqueta `conversational`, aunque la propia model card la desaconseja como modelo de chat general.
- Estabilización de bucles de tácticas repetitivas mediante el Schmitt Proof-Loop Stabilizer.
- Verificación offline de pruebas con `lean 4.36.0` y `leanchecker --fresh` con axiomas vacíos (`[]`).
- No se documentan capacidades de tool calling, razonamiento multi-paso general, visión, audio ni multilingüismo.

## Casos de uso

- Búsqueda local de pruebas en Lean 4 sobre portátiles con GPU de 8 GiB: el modelo está ajustado para una RTX 3080 Laptop con 7,2335 GiB de pico, lo que permite experimentar con demostraciones formales sin acceso a clústeres.
- Reproducción de resultados de investigación: la versión v3.1 preserva los pesos de V3 byte a byte y documenta la evaluación sobre 80 teoremas reservados, por lo que sirve para auditar el efecto del estabilizador de bucles de forma aislada.
- Evaluación de técnicas de cuantización en lattice: el archivo `.slqw v4` con 2,5299 bpw y 851 tensores permite comparar metodologías de compresión D4/E8 frente a cuantizaciones estándar.
- Automatización de pipelines de verificación formal: la integración con `leanchecker --fresh` y axiomas vacíos permite filtrar candidatos rechazados antes de pasar pruebas a revisión humana.
- Ahorro de presupuesto de generación en entornos con tokens limitados: el estabilizador reduce bucles de tácticas que consumirían el límite de tokens, útil en scripts batch de búsqueda de pruebas.
- Integración en herramientas de asistente de pruebas Lean: el modelo puede conectarse a un entorno que envíe enunciados formalizados y recoja las tácticas generadas para compilación posterior.

## Benchmarks y rendimiento

| Métrica | Valor | Contexto |
|---|---|---|
| Pass@1 | 8/80 | Igual que V3 |
| Pass@4 | 20/80 | Igual que V3 |
| Bucles de tácticas rechazados por el compilador | 15/320 (antes 21/320) | Reducción del 28,57 % |
| Intervenciones falsas | 0/30 | Sobre pruebas que pasan |
| Tokens por segundo (RTX 3080 Laptop) | 5,11 – 5,45 tok/s | Inferencia local |
| Tokens por segundo (A100) | 112,82 tok/s | GPU de centro de datos |
| Pico de VRAM (RTX 3080 Laptop) | 7,2335 GiB | 8 GiB de memoria disponible |

La evaluación se realizó sobre 80 teoremas Lean 4 reservados, con k = 4 y 320 candidatos por brazo, con RNG acoplado por secuencia y calificación offline con `lean 4.36.0` + `leanchecker --fresh`.

## Requisitos de hardware

- VRAM estimada: 7,2335 GiB de pico medidos en una RTX 3080 Laptop; el archivo de pesos ocupa 7,9215 GiB y el sidecar 97,07 MiB.
- GPU recomendadas: RTX 3080 Laptop para uso local; A100 para alto rendimiento (112,82 tok/s).
- Compatibilidad con GPU de consumo: sí, en GPUs con al menos 8 GiB de VRAM (el propio modelo está etiquetado como `8gb-vram`).
- Requiere CUDA: el repositorio usa la librería `custom-cuda`, con runtime C11/CUDA incluido, por lo que no funciona sin GPU CUDA.
- Opciones de despliegue: el formato `.slqw v4` es propietario de Moissanite Quant; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 5,11–5,45 tok/s en RTX 3080 Laptop y 112,82 tok/s en A100.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Goedel-Prover-V3-D4-E8-8GB-SchmittTrigger-v3.1-mlabs | No disponible | No disponible | Pass@1 8/80, Pass@4 20/80 | Apache 2.0 | Hugging Face |
| PrincetonPLI/Goedel-Prover-V3 | No disponible en esta ficha | No disponible | Base del anterior | Apache 2.0 | Hugging Face |
| ahrazzle/Goedel-Prover-V3-D4-E8-8GB-v3-mlabs | No disponible | No disponible | Pass@1 8/80, Pass@4 20/80; 21/320 bucles | Apache 2.0 | Hugging Face |

La comparativa se limita a la familia Goedel-Prover-V3 porque la model card solo ofrece datos frente a la versión padre V3; no se dispone de cifras de otros demostradores Lean 4 en la información proporcionada.

## Limitaciones y advertencias

- Es un modelo especializado en Lean 4 y no un modelo de chat general; la propia model card lo desaconseja para conversación abierta.
- Solo demuestra enunciados ya formalizados en Lean 4; no formaliza matemáticas en lenguaje natural.
- Solo soporta inglés.
- El estabilizador no mejora la calidad de las pruebas en los 80 teoremas evaluados: ahorra tokens y bucles pero no convierte fallos en aciertos.
- Requiere GPU CUDA con al menos 8 GiB; el formato `.slqw v4` y el runtime `custom-cuda` son propietarios de Moissanite Labs, lo que dificulta su integración con herramientas estándar.
- Es una iteración de investigación; la propia card indica que está superada por o diferenciada de las versiones de consumo principales.
- La licencia Apache 2.0 se hereda de Princeton PLI; conviene revisar el repositorio original para condiciones adicionales de atribución.
- No se documentan sesgos, tasa de alucinación ni comportamiento fuera de Lean 4, por lo que no hay datos para evaluar riesgos en producción más allá de las pruebas formales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ahrazzle/Goedel-Prover-V3-D4-E8-8GB-SchmittTrigger-v3.1-mlabs
- Versión padre V3: https://huggingface.co/ahrazzle/Goedel-Prover-V3-D4-E8-8GB-v3-mlabs
- Colección Flagship: https://huggingface.co/collections/ahrazzle/best-in-class-standard-stack-6b060e6988afd65942cd7768
- Repositorio Moissanite Quant: https://github.com/Moissanite-Labs/quant
- Licencia original Goedel-Prover-V3: https://github.com/princeton-pli/Goedel-Prover-V3/blob/main/LICENSE
- Modelo base: https://huggingface.co/PrincetonPLI/Goedel-Prover-V3
