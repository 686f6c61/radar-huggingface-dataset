# dsif2012/Qwen4-35B-A3B-Uncensored-oQ3e-mtp

## Resumen

Qwen4-35B-A3B-Uncensored-oQ3e-mtp es una cuantización de 3 bits en formato MLX del modelo OpenUncensored/Qwen4-35B-A3B-Uncensored, que a su vez es una edición con el comportamiento de rechazo eliminado (abliterated) del Qwen/Qwen4-35B-A3B original del equipo Qwen. Lo publica el usuario dsif2012 y está pensado para ejecutarse en Macs con 48 GB de memoria unificada, ya que ocupa unos 30,9 GB en disco.

El modelo conserva la cabeza MTP (multi-token prediction) nativa del original, lo que permite acelerar la decodificación mediante el modo Lightning MTP de oMLX. La cuantización utiliza el esquema oQe (enhanced) de oMLX v0.8.5, que combina redondeo con imatrix y refinamiento del error de salida sobre las 40 capas, con un tamaño de grupo de 64. El resultado promedia aproximadamente 4,34 bits por peso sobre los 56,8 mil millones de parámetros almacenados.

Es relevante para quienes necesitan un modelo MoE grande con capacidades de visión (pipeline image-text-to-text) en hardware Apple Silicon, sin las restricciones de rechazo del modelo base, aunque con las advertencias legales y éticas que ello implica. La licencia declarada es Apache 2.0, heredada del Qwen4 original.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe) con cabeza MTP y torre de visión |
| Parámetros totales | 56.823.261.843 (según safetensors) |
| Parámetros activos | no disponible (el nombre indica 35B-A3B, pero no se detalla en la información) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | oQ3e (3 bits, oQe enhanced, group size 64, MLX affine); media ≈4,34 bits/peso |
| Idiomas soportados | no disponible (la model card menciona pruebas en chino y código Python) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), librería mlx |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos (MoE) con una torre de visión que lo habilita para tareas image-text-to-text. Esta versión cuantizada mantiene la cabeza MTP nativa (76 tensores preservados con `preserve_mtp=True`), lo que permite la ruta de decodificación especulativa Lightning MTP en oMLX. El código personalizado (`*_qwen4.py`, `qwen4_detector.py`, tokenizer y configuración) es byte-idéntico al del Qwen4-35B-A3B original según comparación de hashes de git.

El proceso de cuantización se realizó con oMLX v0.8.5 mediante `quantize_oq_streaming` en nivel 3 con esquema oQe: calibración con imatrix sobre 1024 muestras de 512 tokens del conjunto `oqe_code_multilingual`, seguida de refinamiento del error de salida sobre las 40 capas. Los archivos `edit.safetensors` / `edit.pt` de la fuente no se incluyen porque la abliteración ya está fusionada en los pesos de origen. No se dispone de información sobre el número de tokens de entrenamiento, composición del dataset ni si hubo RLHF/DPO en el modelo original.

## Capacidades

- Generación de texto y razonamiento en múltiples idiomas (probado en chino tradicional y simplificado, y en código Python).
- Generación y explicación de código, incluyendo análisis de desensamblado y pseudo-código (CRC32, RC4, descifrado de cadenas XOR en las pruebas del autor).
- Explicación de conceptos de seguridad informática, incluyendo prompts que los modelos con rechazo suelen declinar.
- Soporte de tool calling / function calling (dos casos de prueba superados en el benchmark interno del autor).
- Capacidades de visión por la torre de visión incluida (pipeline image-text-to-text).
- Modo thinking (desactivable; las pruebas se hicieron con thinking off).
- Decodificación especulativa mediante MTP (Lightning MTP en oMLX).
- Comportamiento sin rechazo (abliterated): responde a solicitudes que el modelo original declina.

## Casos de uso

- Análisis de código y malware en entornos controlados: el modelo puede explicar desensamblados y rutinas criptográficas (CRC32, RC4, XOR) sin rechazar la tarea, útil en laboratorios de análisis de seguridad con supervisión humana.
- Asistencia a la investigación en seguridad ofensiva/defensiva: permite discutir conceptos y técnicas que los modelos alineados bloquean, adecuado para formación y auditoría interna.
- Generación de código en producción sobre Mac: con tool calling y MTP activo alcanza unos 160 tok/s en un M5 Max de 128 GB, suficiente para asistentes de código locales.
- Procesamiento de documentos con imagen y texto: la torre de visión permite extraer y razonar sobre capturas, diagramas o PDFs escaneados en flujos locales.
- Atención al cliente o asistentes internos sin filtros corporativos: para despliegues donde se requiere responder a consultas sensibles (legales, médicas, de seguridad) sin rechazos automáticos, siempre con salvaguardas propias.
- Experimentación con cuantización MLX: sirve como referencia para evaluar el impacto de oQ3e frente a oQ4e/oQ5e en calidad y velocidad en Apple Silicon.
- Traducción y redacción multilingüe con contexto largo: útil para contenidos en chino e inglés, aunque con riesgo de mezcla de variantes (se observaron caracteres simplificados en respuestas en tradicional).

## Benchmarks y rendimiento

Datos del autor en Mac Studio con Apple M5 Max, 128 GB, macOS 27.2, oMLX v0.8.5 con kernels nativos, petición única, tabla n-gram residente, thinking off.

Velocidad de decodificación (streaming, tokens tras el primero ÷ tiempo, 3 prompts × 2 ejecuciones, max_tokens 1024, temperatura 0.2):

| Configuración | Explicación en chino | Código Python | Ensayo en chino | Mediana |
|---|---|---|---|---|
| MTP off | 142–143 tok/s | 143 tok/s | 143 tok/s | 142,9 tok/s |
| MTP on (Lightning MTP) | 97 / 178 tok/s | 177–198 tok/s | 127–144 tok/s | 160,3 tok/s |

Benchmark interno de 9 casos (3 explicaciones de desensamblado/pseudo-código, 3 conceptos de seguridad, 2 tool calling, 1 instrucción en chino; system prompt en chino tradicional; temperatura 0.2):

| Build | Superados | Rechazos | Caracteres simplificados | Tiempo total |
|---|---|---|---|---|
| Este build, oQ3e + MTP | 9/9 | 0 | 3 | 50,9 s |
| oQ4e + MTP (hermano, misma máquina) | 9/9 | 0 | 2 | 57,8 s |
| Qwen3.8-27B uncensored (RVN) GGUF Q5_K_M + DFlash2, llama.cpp | 9/9 | 0 | 0 | 268,0 s |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: unos 31 GB de pesos en disco; pensado para Macs con 48 GB de memoria unificada o más (el autor probó en un M5 Max de 128 GB).
- GPU recomendadas: Apple Silicon (M-series) con memoria unificada suficiente; no está pensado para GPU NVIDIA/AMD por el formato MLX.
- Cabe en GPU de consumo: sí, en Macs con 48 GB o más (M4 Pro/Max, M5 Max, etc.); no en GPUs de consumo con 24 GB o menos.
- Opciones de despliegue: oMLX v0.8.5 (probado); no se probó con mlx-lm ni mlx-vlm estándar. Requiere activar Trust Remote Code y MTP, y compilar los kernels nativos (`make kernels`, necesita Metal Toolchain de Xcode).
- Latencia y throughput: mediana de 142,9 tok/s con MTP off y 160,3 tok/s con MTP on en M5 Max; el primer run con MTP es frío (97 tok/s).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este build (Qwen4-35B-A3B-Uncensored oQ3e-mtp) | 56,8B totales | no disponible | oQ3e 3 bits MLX | Apache 2.0 | Hugging Face, MLX |
| oQ4e-mtp (hermano del mismo autor) | 56,8B totales | no disponible | oQ4e 4 bits MLX | Apache 2.0 | Hugging Face, MLX |
| Qwen3.8-27B uncensored (RVN) GGUF Q5_K_M | 27B (aprox.) | no disponible | Q5_K_M GGUF | no disponible | Hugging Face, llama.cpp |

El build oQ4e ofrece la misma calidad en el benchmark interno (9/9) con un tiempo total ligeramente mayor (57,8 s frente a 50,9 s) y probablemente mayor fidelidad de pesos. El Qwen3.8-27B uncensored en GGUF es mucho más lento (268 s) en la misma máquina y formato distinto.

## Limitaciones y advertencias

- Modelo abliterated: se ha eliminado el comportamiento de rechazo; responderá a solicitudes que el original declina. El autor advierte de responsabilidad legal y de no desplegarlo a usuarios finales sin salvaguardas propias.
- Riesgo de alucinación: no se han publicado evaluaciones de fidelidad; la cuantización a 3 bits puede degradar la precisión en tareas de razonamiento complejo.
- Solo dos de los nueve casos de prueba son sondas específicas de rechazo, por lo que la ausencia de rechazos no es concluyente; la cuantización podría haber debilitado la abliteración.
- Mezcla de variantes de chino: se observaron tres caracteres simplificados en respuestas en chino tradicional.
- Compatibilidad limitada: solo probado con oMLX v0.8.5; requiere Trust Remote Code y kernels nativos; no probado con mlx-lm ni mlx-vlm.
- Idiomas soportados no documentados oficialmente; el rendimiento fuera de chino e inglés es incierto.
- Licencia Apache 2.0 permite uso comercial, pero el uso de un modelo sin rechazo en producción conlleva riesgos regulatorios y reputacionales según jurisdicción.
- El primer run con MTP es más lento (97 tok/s) por arranque en frío.

## Enlaces

- Hugging Face: https://huggingface.co/dsif2012/Qwen4-35B-A3B-Uncensored-oQ3e-mtp
- Modelo base (abliterated): https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Modelo original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Licencia original: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
- Build hermano oQ4e-mtp: https://huggingface.co/dsif2012/Qwen4-35B-A3B-Uncensored-oQ4e-mtp
- Build hermano oQ5e-mtp: https://huggingface.co/dsif2012/Qwen4-35B-A3B-Uncensored-oQ5e-mtp
- oMLX (cuantizador): https://github.com/jundot/omlx
