# ahrazzle/SiliGoedel-V3.1

## Resumen

SiliGoedel-V3.1 es un modelo especializado en demostración automática de teoremas en Lean 4, desarrollado por Moissanite Labs / Foundation-0 (usuario ahrazzle) como una actualización directa de SiliGoedel-V3, que a su vez deriva del Goedel-Prover-V3 de Princeton. El modelo genera pasos de demostración para enunciados matemáticos ya formalizados en Lean 4 y está diseñado para ejecutarse en GPUs de consumo con 8 GiB de memoria, lo que lo hace accesible para búsqueda de pruebas local en hardware modesto.

La innovación principal de esta versión es el Schmitt Proof-Loop Stabilizer, un filtro de estado entero integrado en el bucle de generación que detecta sufijos periódicos exactos (periodo de 3 a 64 tokens con al menos 12 tokens coincidentes) y penaliza continuaciones repetitivas cuando el modelo queda atrapado en bucles de tácticas como `rw [...]` o `simp [...]`. Los pesos se mantienen byte a byte idénticos a los de V3, con una compresión de 2,5299 bits por peso mediante empaquetado en retículos D4/E8 y un sidecar de recuperación en BF16 de rango 16.

El modelo no es un asistente conversacional general: solo demuestra enunciados previamente formalizados en Lean 4, requiere GPU CUDA y el kernel `libsili_vertical.so` incluido, y su licencia Apache 2.0 se hereda del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Goedel-Prover-V3) con cuantizacion en reticulos D4/E8 |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Empaquetado en reticulos (lattice packing) a 2,5299 bits por peso; sidecar de recuperacion BF16 de rango 16 |
| Idiomas soportados | Ingles |
| Licencia | Apache 2.0 (heredada de PrincetonPLI/Goedel-Prover-V3) |
| Formato de pesos | Archivo `.slqw v4` (7,9215 GiB, 851 tensores de texto) mas sidecar `lora_k1_recovery.safetensors` (97,07 MiB) |

## Arquitectura y entrenamiento

El modelo parte de Goedel-Prover-V3 de Princeton y aplica una pila de cuantizacion propia denominada SiliQuant, que empaqueta los pesos en retículos D4 y E8 con un error de redondeo Voronoi de 0,0. El contenedor `.slqw v4` contiene 851 tensores de texto a 2,5299 bits por peso, acompañado de un sidecar de recuperación en BF16 de rango 16 para corregir la pérdida de precisión. Los pesos son byte a byte idénticos a los de SiliGoedel-V3, sin recuantización.

La novedad técnica de V3.1 es el Schmitt Proof-Loop Stabilizer, un filtro de estado entero con histéresis de dos umbrales: un contador sube 2 mientras persiste un bucle y baja 1 en caso contrario, activándose en 8 y desactivándose por debajo de 4. Cuando está activo, penaliza como máximo 4 tokens de continuación exacta con un valor de 10,0, nunca bloquea el token de fin de secuencia y se limpia por completo al romperse el bucle. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de pasos de demostración en Lean 4 para enunciados matemáticos formalizados.
- Búsqueda de pruebas con múltiples intentos (Pass@1 y Pass@4 evaluados).
- Estabilización de bucles de tácticas mediante el Schmitt Proof-Loop Stabilizer.
- Ejecución en GPUs de consumo con 8 GiB de VRAM (7,2335 GiB pico medidos en RTX 3080 Laptop).
- Integración con el verificador `lean 4.36.0` y `leanchecker --fresh` con axiomas estrictos vacíos.
- No soporta tool calling, function calling, agentes multi-paso, visión, audio ni modo de razonamiento explícito según la información disponible.
- Capacidad multilingüe limitada al inglés.

## Casos de uso

- Búsqueda local de pruebas en Lean 4: un investigador puede ejecutar el modelo en un portátil con RTX 3080 para generar candidatos de demostración sobre teoremas formalizados, verificándolos después con `leanchecker --fresh` sin depender de servicios en la nube.
- Integración en pipelines de verificación formal: el modelo puede insertarse en un flujo de CI que reciba enunciados Lean 4 y genere tácticas candidatas, usando el filtro Schmitt para reducir tokens desperdiciados en bucles.
- Evaluación comparativa de cuantización: al mantener pesos idénticos a V3, sirve como banco de pruebas para medir el impacto de filtros de generación sobre la tasa de bucles rechazados por el compilador (reducción del 28,57% reportada).
- Generación de candidatos para Pass@k: con 4 intentos por teorema, el modelo alcanza 20/80 en el conjunto de evaluación, útil para sistemas que combinan varios candidatos y seleccionan el que verifica.
- Docencia e investigación en demostración automática: permite experimentar con modelos de prueba de teoremas en hardware asequible sin necesidad de clústeres.
- Prototipado de asistentes de formalización: como generador de borradores de tácticas que un humano revisa y corrige antes de enviar a Lean.

## Benchmarks y rendimiento

| Metrica | SiliGoedel-V3.1 | SiliGoedel-V3 |
|---|---|---|
| Pass@1 (80 teoremas) | 8/80 | 8/80 |
| Pass@4 (80 teoremas) | 20/80 | 20/80 |
| Intentos verificados | 30/320 | 30/320 |
| Bucles de táctica rechazados | 15/320 | 21/320 |
| Reducción de bucles | 28,57% | referencia |
| Intervenciones falsas positivas | 0/30 | no aplica |
| Violaciones de axiomas | 0 | 0 |
| VRAM pico (RTX 3080 Laptop) | 7,2335 GiB | 7,2335 GiB |
| Velocidad (RTX 3080 Laptop) | 5,11 a 5,45 tok/s | no disponible |
| Velocidad (A100) | 112,82 tok/s | no disponible |

Evaluación sobre 80 teoremas Lean 4 Pure-`Init` retenidos, con k=4 y 320 candidatos por brazo, RNG emparejado por secuencia y verificación offline con `lean 4.36.0` y `leanchecker --fresh` con axiomas vacíos estrictos.

## Requisitos de hardware

- VRAM estimada: 7,2335 GiB pico medidos en RTX 3080 Laptop; el archivo de pesos ocupa 7,9215 GiB más 97,07 MiB de sidecar.
- GPU recomendadas: RTX 3080 Laptop (8 GiB) como referencia mínima; A100 para máximo rendimiento (112,82 tok/s).
- Cabe en GPU de consumo con 8 GiB o más; no se reportan pruebas en GPUs de 6 GiB o menos.
- Requiere GPU CUDA y el kernel `libsili_vertical.so` incluido en el repositorio; la librería es `custom-cuda`, por lo que no es compatible con vLLM, llama.cpp, Ollama ni TGI estándar.
- Latencia y throughput: 5,11 a 5,45 tok/s en RTX 3080 Laptop; 112,82 tok/s en A100.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Pass@1 / Pass@4 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SiliGoedel-V3.1 | no disponible | no disponible | 8/80 y 20/80 | Apache 2.0 | Hugging Face |
| SiliGoedel-V3 | no disponible | no disponible | 8/80 y 20/80 | Apache 2.0 | Hugging Face |
| Goedel-Prover-V3 (PrincetonPLI) | no disponible | no disponible | no disponible en esta ficha | Apache 2.0 | Hugging Face |

No se dispone de datos de benchmarks de Goedel-Prover-V3 en la información proporcionada para comparar directamente.

## Limitaciones y advertencias

- No es un modelo conversacional general; solo demuestra enunciados ya formalizados en Lean 4.
- El filtro Schmitt reduce bucles rechazados pero no mejora Pass@1 ni Pass@4 en el conjunto evaluado: no convierte demostraciones fallidas en exitosas.
- Requiere GPU CUDA y el kernel propietario `libsili_vertical.so`; no funciona con runtimes estándar de inferencia.
- Idiomas soportados limitados al inglés.
- La licencia Apache 2.0 se hereda de Goedel-Prover-V3; conviene revisar el enlace de licencia del repositorio base antes de uso comercial.
- Riesgo de alucinación en pasos de táctica no verificables; toda salida debe validarse con `leanchecker`.
- No se dispone de información sobre sesgos, longitud de contexto ni número de parámetros totales.
- El modelo tiene 43 descargas y 0 likes en el momento de la consulta, lo que indica adopción muy limitada y poca validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/ahrazzle/SiliGoedel-V3.1
- Release padre V3: https://huggingface.co/ahrazzle/SiliGoedel-V3
- Colección Flagship: https://huggingface.co/collections/ahrazzle/best-in-class-standard-stack-6b060e6988afd65942cd7768
- Repositorio SiliQuant: https://github.com/Moissanite-Labs/siliquant
- Licencia Apache 2.0 de Goedel-Prover-V3: https://github.com/princeton-pli/Goedel-Prover-V3/blob/main/LICENSE
- Modelo base PrincetonPLI/Goedel-Prover-V3: https://huggingface.co/PrincetonPLI/Goedel-Prover-V3
