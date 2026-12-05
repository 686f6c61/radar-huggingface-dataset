# kingjones777/Tiel-Coder-35B-A3B-ROCmFP4-STRIX_LEAN-GGUF

## Resumen

Tiel-Coder-35B-A3B-ROCmFP4-STRIX_LEAN-GGUF es una cuantización GGUF de 17,46 GiB del fine-tune Tiel-Coder-35B-A3B, orientada específicamente a la GPU integrada AMD Radeon 8060S del Ryzen AI Max+ 395 ("Strix Halo", gfx1151). El autor de esta requantización es kingjones777, mientras que el fine-tune original y la conversión GGUF proceden de peculiar-ragdoll, y el modelo base subyacente es ornith-ai/Ornith-1.5-35B-A3B. El modelo está pensado para codificación agéntica local sobre hardware AMD con memoria unificada, sin VRAM discreta.

La relevancia de esta publicación no está en el modelo en sí, sino en el formato: introduce los tipos de tensor ROCmFP4 (TYPE_101, 4,251 bits por peso) que requieren un fork específico de llama.cpp (ROCmFPX) y no funcionan con el llama.cpp upstream. El autor documenta de forma explícita que la cuantización se aplicó sobre un GGUF Q8_K_XL ya cuantizado, no sobre pesos BF16, lo que implica una pérdida adicional de precisión.

Con 34.660.610.688 parámetros totales y una arquitectura MoE de activación dispersa (A3B, aproximadamente 3 mil millones de parámetros activos), el modelo declara soporte para hasta 262.144 tokens de contexto y dispone de una torre de visión (mmproj) en el repositorio de origen. La licencia es Apache 2.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE tipo transformer (soporte `qwen35moe` en el runtime ROCmFPX) |
| Parámetros totales | 34.660.610.688 (34,66 mil millones) |
| Parámetros activos | aproximadamente 3 mil millones (designación A3B) |
| Longitud de contexto | hasta 262.144 tokens (según model card; 32.768 en el ejemplo de llama-server y 131.072 en el ejemplo de Super Roc) |
| Tipos de cuantización | GGUF con tipos ROCmFP4: expertos MoE en TYPE_101 (4,251 bpw), atención mitad TYPE_100 y mitad TYPE_101, token_embd en Q5_K, output.weight en Q6_K, normas y sesgos en F32; `general.file_type` = 106 (`Q4_0_ROCMFP4_STRIX_LEAN`) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (17,46 GiB; repositorio de 18,7 GB) |

## Arquitectura y entrenamiento

El modelo base es Ornith-1.5-35B-A3B, una arquitectura de mezcla de expertos con aproximadamente 34,66 mil millones de parámetros totales y unos 3 mil millones activos por token. El runtime empleado identifica la arquitectura como `qwen35moe`, lo que sugiere una familia derivada de Qwen. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron fases de RLHF o DPO en el modelo base ni en el fine-tune Tiel-Coder.

La innovación técnica de esta publicación es el formato de pesos. Los expertos MoE se almacenan con el tipo de tensor ROCmFP4 (TYPE_101) a 4,251 bits por peso, mientras que la cabeza de salida (`output.weight`) se mantiene explícitamente en Q6_K porque cada token muestreado pasa por ella y su error impacta directamente en el argmax. El autor advierte que una comprobación laxa del nombre del tensor puede confundir `output.weight` con `attn_output.weight` y dar un falso positivo de cabeza en 4 bits. La construcción se realizó con `--allow-requantize` a partir del `UD-Q8_K_XL` (35,81 GiB) de peculiar-ragdoll, es decir, cuantización sobre cuantización, un proceso más lossy que cuantizar desde BF16 o F32.

## Capacidades

- Generación de texto conversacional y finalización de código, con especial orientación a codificación agéntica.
- Modo de razonamiento ("thinking") configurable: desactivado por defecto en el comando de Super Roc, activable por petición mediante `chat_template_kwargs.enable_thinking`.
- Soporte de tool calling y function calling: las mediciones reportadas indican 7/8 en llamadas requeridas y 7/8 en modo automático.
- Soporte de plantillas Jinja (`--jinja` en llama-server), necesario para el formateo correcto de herramientas y turnos.
- Capacidades multimodales: existe una torre de visión (`mmproj`) en el repositorio de origen, aunque este GGUF concreto es solo de texto.
- Capacidad multilingüe: no disponible (no se documentan idiomas).
- Caché de prompt eficiente: 6.962 de 6.986 tokens reutilizados en el segundo turno según la medición de Super Roc.
- Compatibilidad con endpoints: la etiqueta `endpoints_compatible` indica que puede servirse mediante API compatible con OpenAI.

## Casos de uso

- Asistente de codificación local en estación de trabajo Strix Halo: el modelo cabe íntegramente en los 128 GB de memoria unificada del Ryzen AI Max+ 395 con 18 GiB de GTT residente, permitiendo un asistente de código sin conexión a servicios externos y con contexto de hasta 131.072 tokens en la configuración medida.
- Agente de refactorización multi-archivo: con 262.144 tokens de contexto declarados y soporte de tool calling, puede mantener en contexto varios ficheros de un repositorio y emitir llamadas a herramientas de lectura y escritura dentro de un bucle agéntico.
- Automatización de tareas de CI/CD en hardware AMD: sirviendo el modelo con llama-server o Super Roc en una API compatible con OpenAI, se puede integrar en pipelines para generar parches, revisiones de código o mensajes de commit, evitando costes de API externa.
- Prototipado de agentes con razonamiento explícito: el modo thinking activable por petición permite alternar entre respuestas rápidas y cadenas de razonamiento más largas según la complejidad de la tarea, útil para evaluación comparativa de estrategias agénticas.
- Evaluación de cuantizaciones de bajo bit en MoE: este repositorio sirve como referencia práctica para medir el impacto de ROCmFP4 sobre un Q8 en tareas de código, con métricas de velocidad publicadas y una advertencia explícita sobre la pérdida de fidelidad.
- Despliegue en entornos con restricciones de memoria: con 17,46 GiB frente a 35,81 GiB del Q8 de origen, permite ejecutar un MoE de 35B en equipos con memoria unificada limitada, a costa de la precisión adicional perdida en la requantización.
- Servicio de chat con caché de prompt: la reutilización de 6.962 de 6.986 tokens en el segundo turno lo hace adecuado para conversaciones multi-turno con documentos largos fijos como prefijo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible. El autor indica explícitamente que la calidad no fue evaluada. Sí se publican métricas de rendimiento de inferencia medidas en un Ryzen AI Max+ 395 con 128 GB, ROCm 7.2.4 y gfx1151:

| Métrica | Este build (ROCmFP4) | UD-Q8_K_XL de origen |
|---|---|---|
| Tamaño | 17,46 GiB | 35,81 GiB |
| GTT residente | 18,0 GiB | 36,9 GiB |
| Procesamiento de prompt | 1156 tok/s | 794 tok/s |
| Generación | 58,75 tok/s | 46,5 tok/s |

Medición con llama.cpp: prompt fijo de 4.000 tokens, `cache_prompt: false`, primera ejecución descartada como calentamiento, mediana de 4 muestras estabilizadas. Mediciones adicionales con Super Roc 0.20.0, una petición a la vez, 2026-11-23:

| Métrica | Valor |
|---|---|
| Tiempo de carga | 2 s |
| Prompt tok/s (p1k) | 1825,7 |
| Prompt tok/s (p8k) | 1898,6 |
| Generación tok/s (p1k) | 73,72 |
| Generación tok/s (p8k) | 67,46 |
| Generación de código tok/s | 74,0 (media de 2 prompts) |
| Tool calls (requeridas / automáticas) | 7/8 / 7/8 |
| Caché de prompt turno 2 | 6962 / 6986 tokens |
| Contexto cargado | 131.072 tokens |
| Drafter | desactivado |

## Requisitos de hardware

- VRAM/memoria: 18,0 GiB de GTT residente medidos en Strix Halo; el fichero ocupa 17,46 GiB. No hay VRAM discreta: la GPU integrada Radeon 8060S direcciona memoria del sistema a través de la apertura GTT.
- GPU objetivo: AMD Ryzen AI Max+ 395 con iGPU Radeon 8060S (gfx1151). El formato ROCmFP4 requiere un runtime con soporte de estos tipos de tensor.
- GPU discretas: no se han publicado mediciones en A100, H100 ni RTX 4090. El autor advierte explícitamente de que no se deben comparar estos números con los de una GPU discreta, dado que el ancho de banda medido en Strix Halo es de aproximadamente 215 GB/s.
- Runtime obligatorio: fork ROCmFPX de llama.cpp (commit d3ca537), compilado con `-DGGML_HIP=ON -DGPU_TARGETS=gfx1151`. El llama.cpp upstream no carga estos ficheros porque carece de los tipos ROCmFP4.
- Opciones de despliegue: llama-server del fork ROCmFPX, el motor Super Roc (con soporte de Lemonade mediante `lemonade config set llamacpp.rocm_bin=/opt/superroc/lemonade`) y la integración con Lemonade para la descarga del modelo.
- Latencia y throughput: 1156 tok/s de procesamiento de prompt y 58,75 tok/s de generación con llama.cpp; 1825-1898 tok/s de prompt y 67-74 tok/s de generación con Super Roc.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (Tiel-Coder-35B-A3B ROCmFP4 STRIX_LEAN) | 34,66B totales, ~3B activos | hasta 262.144 | GGUF ROCmFP4, 17,46 GiB | Apache 2.0 | Hugging Face, requiere fork ROCmFPX |
| peculiar-ragdoll/Tiel-Coder-35B-A3B-GGUF (UD-Q8_K_XL) | 34,66B totales, ~3B activos | no disponible en la información | GGUF Q8, 35,81 GiB | Apache 2.0 (heredada) | Hugging Face, llama.cpp estándar |
| ornith-ai/Ornith-1.5-35B-A3B | 34,66B totales, ~3B activos | no disponible en la información | pesos originales (no especificado) | no disponible en la información | Hugging Face |

No se dispone de datos de benchmarks de calidad para establecer una comparación de rendimiento frente a alternativas de la misma categoría.

## Limitaciones y advertencias

- Requantización sobre cuantización: los pesos se generaron con `--allow-requantize` a partir de un GGUF Q8_K_XL, no desde BF16/F32. La pérdida de fidelidad es mayor que la de un Q4 construido desde precisión completa, y el autor lo señala como advertencia explícita.
- Dependencia de un fork no estándar: solo funciona con el fork ROCmFPX de llama.cpp en el commit d3ca537. El llama.cpp upstream falla al cargar los tipos ROCmFP4, lo que complica el mantenimiento y la portabilidad.
- Específico de hardware: todas las mediciones y la optimización están orientadas a gfx1151 (Ryzen AI Max+ 395). No hay datos de funcionamiento en otras GPU AMD ni en NVIDIA.
- Calidad no evaluada: no se han publicado benchmarks de MMLU, HumanEval, GSM8K ni similares. No hay evidencia cuantitativa del impacto de la cuantización en tareas de código.
- Idiomas no documentados: no se especifica qué idiomas soporta el modelo, lo que impide garantizar un rendimiento aceptable en castellano.
- Riesgo de alucinación: no evaluado en la información disponible; aplicable el riesgo habitual de los modelos de código y agentes con tool calling.
- Sesgos: no documentados en la información disponible.
- Tool calling imperfecto: las mediciones reportan 7/8 en llamadas requeridas y automáticas, es decir, aproximadamente un 12,5 % de fallos en la batería de prueba, lo que exige validación y reintentos en producción.
- Contexto: aunque se declaran 262.144 tokens, las configuraciones medidas usan 32.768 y 131.072; el rendimiento y la estabilidad más allá de 131.072 no están verificados.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base y del fine-tune de origen antes de desplegar en producción.
- Repositorio con 294 descargas y 0 likes: ecosistema muy reducido, sin validación comunitaria amplia.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/kingjones777/Tiel-Coder-35B-A3B-ROCmFP4-STRIX_LEAN-GGUF
- Fine-tune y GGUF de origen: https://huggingface.co/peculiar-ragdoll/Tiel-Coder-35B-A3B-GGUF
- Modelo base: https://huggingface.co/ornith-ai/Ornith-1.5-35B-A3B
- Fork ROCmFPX de llama.cpp: https://github.com/charlie12345/ROCmFPX
- llama.cpp upstream: https://github.com/ggml-org/llama.cpp
- Motor Super Roc: https://github.com/kingjones30/superroc
