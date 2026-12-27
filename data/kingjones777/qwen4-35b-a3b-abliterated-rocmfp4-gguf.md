# kingjones777/Qwen4-35B-A3B-abliterated-ROCmFP4-GGUF

## Resumen

Qwen4-35B-A3B-abliterated-ROCmFP4-GGUF es una cuantización en formato GGUF del modelo abliterado Qwen4-35B-A3B, publicada por el usuario kingjones777. El modelo base, Qwen/Qwen4-35B-A3B, es un transformer de arquitectura Mixture-of-Experts (MoE) desarrollado por el equipo Qwen, con una variante "abliterated" que elimina o reduce significativamente la alineación de seguridad del modelo original. Esta versión concreta emplea una cuantización mixta ROCmFP4 (4 y 5 bits) optimizada para GPUs AMD, especialmente el chip Strix Halo (Ryzen AI Max+ 395, gfx1151), aunque también ofrece una build de vista previa para otras arquitecturas RDNA 3, 3.5 y 4.

La relevancia de esta ficha radica en que combina tres aspectos poco habituales: un modelo MoE de gran tamaño cuantizado a ~5 bits por peso (34,5 GB), una optimización específica para hardware AMD con memoria unificada, y una versión sin alineación de seguridad orientada a investigación en interpretabilidad y red teaming. El modelo soporta visión, tool calling y decodificación especulativa mediante MTP (multi-token prediction). Con 18.252 descargas y 4 likes en el momento de la consulta, es un artefacto de nicho pero activo dentro de la comunidad de usuarios de Ryzen AI Max.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) con capas recurrentes, MTP y soporte de visión |
| Parametros totales | 35B (denominación del modelo base; recuento sin verificar) |
| Parametros activos | 3B (denominación A3B del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Mixta: ROCmFP4 (4,25–4,5 bits), Q5_1, Q6_K, Q8_0, Q5_K, FP32; media de 4,97 bits por peso |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (con archivo overlay Q8_0 y proyector multimodal mmproj BF16) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura Mixture-of-Experts con 35.000 millones de parámetros totales y aproximadamente 3.000 millones activos por token (denominación A3B). Incluye capas recurrentes, routers que seleccionan expertos, expertos compartidos y un cabezal de predicción multi-token (MTP) que permite decodificación especulativa. La variante abliterated fue publicada por orcarouter como dos archivos GGUF de tipos mixtos sin pesos en precisión completa; según la model card, la abliteración consiste en una operación exacta que proyecta fuera un subespacio tridimensional del flujo residual de 2.048 dimensiones, idéntico en todas las capas.

La cuantización de kingjones777 no es una recuantización directa: el autor comparó cada tensor del archivo `Mix-33G` del publicador con los pesos oficiales BF16 para reconstruir la operación de abliteración y aplicar después ROCmFP4. El formato ROCmFP4 almacena 4,25 bits por peso con una escala por cada 32 pesos, o 4,5 bits con dos escalas por cada 32 pesos. Los expertos, la atención y las capas recurrentes usan ROCmFP4 (17,90 GB); el embedding de entrada usa Q5_1 (15,36 GB); el cabezal de salida Q6_K (0,42 GB); y routers, normas y escalas permanecen en FP32 (0,11 GB). No se dispone de datos sobre el dataset de entrenamiento, número de tokens, ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto autoregresiva con arquitectura MoE de activación dispersa.
- Razonamiento multi-paso y cadenas de pensamiento (el modelo base Qwen4 incluye modo de razonamiento según la nomenclatura de la familia).
- Soporte de tool calling y function calling, indicado en los tags del repositorio.
- Capacidades de visión mediante el proyector multimodal `mmproj-Qwen4-35B-A3B-BF16.gguf` (0,9 GB, BF16).
- Decodificación especulativa mediante cabezal MTP integrado y drafter externo.
- Capacidades multilingües: no disponible (los idiomas no están declarados).
- Modo "uncensored": alineación de seguridad sustancialmente reducida por abliteración, con cumplimiento de solicitudes que el modelo original rechazaría.

## Casos de uso

- Investigación en interpretabilidad y mecanismos de rechazo: el modelo permite estudiar cómo se comporta un MoE de 35B cuando se elimina un subespacio concreto del flujo residual, comparando respuestas con la versión original.
- Red teaming y evaluación de robustez: útil para generar solicitudes adversarias y medir la eficacia de filtros de moderación propios antes de desplegar sistemas de producción.
- Inferencia local en Ryzen AI Max+ 395: con 128 GiB de memoria unificada y Super ROC 0.22.1 se alcanzan 2.808 tok/s de procesamiento de prompt y 91,9 tok/s de generación, lo que permite uso interactivo en un equipo de escritorio sin GPU dedicada.
- Asistente de código con tool calling en entornos AMD: el soporte de function calling y la ventana de contexto (no disponible) permiten integrarlo en pipelines de CI/CD o editores locales, aunque la falta de datos de benchmarks de código limita la evaluación previa.
- Procesamiento de documentos con visión: el proyector mmproj BF16 habilita tareas de descripción de imágenes y extracción de información visual en local, útil para flujos de digitalización en máquinas Strix Halo.
- Despliegue en clústeres AMD con RDNA 3/3.5/4: la build de vista previa de Super ROC permite probar el modelo en GPUs como RX 7900 o RX 9000, manteniendo capas en memoria del sistema si la VRAM es insuficiente.
- Comparación de cuantizaciones: el repositorio incluye un archivo overlay Q8_0 para expertos compartidos, útil para medir el impacto de la precisión en la calidad de salida frente al archivo principal.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks académicos (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La model card sí incluye mediciones de velocidad de inferencia realizadas el 2026-12-05 en un Ryzen AI Max+ 395 (gfx1151, 128 GiB) con Super ROC 0.22.1, prompt de 3.231 tokens, temperatura 0 y caché fría:

| Configuración | Procesamiento de prompt | Generación |
|---|---:|---:|
| Este archivo + overlay, Super ROC 0.22.1, drafter MTP | 2.808 tok/s | 91,9 tok/s |
| `Mix-33G` del publicador, llama.cpp Vulkan, MTP, 2 tokens draft | 931 tok/s | 72,2 tok/s |
| `Mix-33G` del publicador, llama.cpp ROCm, MTP, 2 tokens draft | 1.122 tok/s | 68,3 tok/s |
| Valores del publicador re-codificados, Super ROC 0.22.1, MTP | 2.151 tok/s | 87,3 tok/s |
| Qwen4 regular (no abliterated) ROCmFP4 + overlay, Super ROC 0.22.1, MTP | 2.822 tok/s | 98,6 tok/s |

La tasa de aceptación del drafter MTP fue del 67,3 % en la petición de referencia (64,9–68,4 % en el conjunto de comprobación), frente al 66,3–67,8 % del modelo regular. En nueve prompts adicionales con 256 tokens generados y temperatura 0, este archivo promedió 90,6 y 90,9 tok/s, y el regular 89,0 y 89,3 tok/s. Sin drafter, ambos archivos rinden a la misma velocidad según el benchmark sintético citado.

## Requisitos de hardware

- VRAM o memoria unificada estimada: el archivo principal ocupa 34,5 GB en disco (media de 4,97 bits por peso), más 0,16 GB del overlay Q8_0 y 0,9 GB del proyector mmproj BF16. Se recomienda al menos 36–40 GB de memoria total para inferencia con margen para caché KV.
- GPU recomendadas: Ryzen AI Max+ 395 (gfx1151, Strix Halo) con 128 GiB de memoria unificada, plataforma para la que está optimizado Super ROC. Build de vista previa para RDNA 3 (gfx1100, gfx1101, gfx1102, gfx1103), RDNA 3.5 (gfx1150, gfx1152) y RDNA 4 (gfx1200, gfx1201); sin velocidades publicadas para esas chips.
- ¿Cabe en GPU de consumo? No en GPUs con 16–24 GB de VRAM; solo en configuraciones con memoria unificada amplia (Strix Halo) o mediante descarga parcial de capas a memoria del sistema, a costa de menor velocidad.
- Opciones de despliegue: Super ROC 0.22.1 (motor principal con soporte nativo de ROCmFP4 y MTP), llama.cpp (builds ROCm y Vulkan, aunque la model card indica que Hugging Face no reconoce aún los tipos de tensor ROCmFP4), y cualquier runtime GGUF compatible con ficheros mixtos.
- Latencia y throughput: en Strix Halo con Super ROC 0.22.1 y drafter MTP, 2.808 tok/s de procesamiento de prompt y 91,9 tok/s de generación sobre un prompt de 3.231 tokens. En llama.cpp sobre la misma máquina, 931–1.122 tok/s de prompt y 68–72 tok/s de generación.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento medido | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-abliterated-ROCmFP4-GGUF (este) | 35B totales / 3B activos | no disponible | 2.808 tok/s prompt, 91,9 tok/s gen (Strix Halo) | Apache 2.0 | GGUF en HF |
| Qwen4-35B-A3B-abliterated-GGUF (orcarouter, `Mix-33G`) | 35B totales / 3B activos | no disponible | 931–1.122 tok/s prompt, 68–72 tok/s gen (llama.cpp) | Apache 2.0 | GGUF en HF |
| Qwen4-35B-A3B regular ROCmFP4 + overlay | 35B totales / 3B activos | no disponible | 2.822 tok/s prompt, 98,6 tok/s gen (Strix Halo) | Apache 2.0 | GGUF |
| Qwen/Qwen4-35B-A3B (BF16 oficial) | 35B totales / 3B activos | no disponible | no disponible en esta información | Apache 2.0 | Pesos completos en HF |

## Limitaciones y advertencias

- Alineación de seguridad sustancialmente reducida: el modelo es abliterated y cumplirá solicitudes dañinas, éticas o ilegales que el original rechazaría. Requiere capas propias de moderación antes de cualquier despliegue.
- No se ha medido el comportamiento de rechazo de este archivo concreto; las cifras del publicador corresponden a su modelo en precisión completa.
- Riesgo de alucinación: no hay datos de evaluación de fidelidad ni de benchmarks de razonamiento en la información disponible.
- Idiomas soportados no declarados; no se puede garantizar calidad multilingüe fuera del inglés o chino.
- Longitud de contexto no disponible en la ficha; la model card solo menciona un prompt de 3.231 tokens usado en pruebas de velocidad.
- Licencia Apache 2.0 heredada del modelo base: permite uso comercial siempre que se cumplan las obligaciones de atribución, aunque el comportamiento del modelo puede incumplir normativas sectoriales.
- El formato ROCmFP4 no es reconocido por Hugging Face, por lo que las etiquetas de precisión del repositorio pueden mostrar un valor distinto al real (4,97 bits por peso).
- El rendimiento en GPUs AMD distintas de Strix Halo no está medido; las build de vista previa (RDNA 3, 3.5, 4) no tienen cifras publicadas.
- Cuando la memoria de la GPU es inferior al tamaño del modelo, las capas se descargan a memoria del sistema con la consiguiente pérdida de velocidad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/kingjones777/Qwen4-35B-A3B-abliterated-ROCmFP4-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Modelo abliterated del publicador: https://huggingface.co/orcarouter/Qwen4-35B-A3B-abliterated-GGUF
- Super ROC (motor de inferencia): https://github.com/kingjones30/superroc
- Build de vista previa AMD: https://github.com/kingjones30/superroc/releases/tag/amd-preview-1
- Incidencia para reportar resultados en otras GPUs AMD: https://github.com/kingjones30/superroc/issues/4
