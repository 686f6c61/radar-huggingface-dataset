# dsif2012/Qwen4-35B-A3B-Uncensored-oQ3e-mtp

## Resumen

Qwen4-35B-A3B-Uncensored-oQ3e-mtp es una cuantización de 3 bits en formato oMLX (oQ3e, cuantización mejorada) del modelo OpenUncensored/Qwen4-35B-A3B-Uncensored, que a su vez es una edición con el comportamiento de rechazo ablacionado (abliterated) del Qwen/Qwen4-35B-A3B original. Lo publica el usuario dsif2012 y está pensado específicamente para ejecutarse en Macs con Apple Silicon mediante la librería oMLX, conservando la cabeza MTP (multi-token prediction) nativa del modelo base.

El modelo es un MoE (mixture of experts) con arquitectura qwen4_moe, 56.823.261.843 parámetros totales almacenados y una ventana de contexto no especificada en la información disponible. El pipeline declarado es image-text-to-text, lo que indica que conserva la torre de visión en BF16. El repo ocupa 30,9 GB en disco, con un promedio de aproximadamente 4,34 bits por peso, y está orientado a Macs de 48 GB o más.

Su relevancia es doble: por un lado, permite ejecutar un modelo de 35B (con expertos activos de 3B) en hardware de consumo Apple Silicon con velocidades de decodificación de 143-160 tokens por segundo; por otro, elimina los rechazos del modelo original, lo que lo hace adecuado para investigación sobre alineación y seguridad, pero también conlleva riesgos importantes de uso indebido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen4_moe (mixture of experts, transformer con torre de visión) |
| Parametros totales | 56.823.261.843 (según safetensors) |
| Parametros activos | 35B-A3B indica aproximadamente 3B activos (no confirmado en la información) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 3 bits oQ3e (oMLX enhanced), group size 64, ~4,34 bits/peso promedio |
| Idiomas soportados | no disponible (el set de calibración es multilingüe con código) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX), librería mlx |
| Tamano en disco | 30,9 GB |
| Cabeza MTP | Incluida (76 tensores preservados) |
| Torre de visión | BF16 (conservada) |
| Tabla n-gram (PLE) | Incluida en los pesos, a 4 bits o más |

## Arquitectura y entrenamiento

El modelo base es un MoE de la familia Qwen4 con 35B de parámetros totales y aproximadamente 3B activos por token (según la nomenclatura A3B). La cuantización se realizó con oMLX v0.8.5 mediante `quantize_oq_streaming` en nivel 3 con la variante oQe (enhanced), que combina redondeo basado en imatrix con refinamiento de error de salida sobre las 40 capas. La calibración usó el conjunto integrado `oqe_code_multilingual` con 1024 muestras de 512 tokens. El proceso completo tardó 9,3 minutos reutilizando una imatrix en caché sobre un Mac Studio M5 Max de 128 GB.

El código personalizado (`*_qwen4.py`, `qwen4_detector.py`, tokenizer y configuración) es byte-idéntico al del Qwen/Qwen4-35B-A3B original, verificado por hashes de git blob. No se incluye el `edit.safetensors` del modelo fuente porque la ablación ya está fusionada en los pesos. La cabeza MTP se preservó con `preserve_mtp=True` (76 tensores), lo que permite decodificación especulativa nativa. La tabla n-gram (PLE) se mantiene en los pesos a 4 bits o más y debe residir en memoria para evitar una penalización de aproximadamente 2,5x en velocidad de decodificación.

## Capacidades

- Generación de texto y razonamiento multilingüe (idiomas exactos no disponibles).
- Generación de código: los benchmarks internos del autor incluyen explicaciones de código Python y desensamblado/pseudo-código (CRC32, RC4, XOR).
- Procesamiento de imagen y texto (pipeline image-text-to-text, torre de visión BF16 conservada).
- Decodificación especulativa mediante cabeza MTP (multi-token prediction), con ganancias de hasta un 25% en velocidad de decodificación.
- Modo thinking (desactivable; las pruebas del autor se hicieron con thinking off).
- Comportamiento sin rechazos (abliterated): responde a solicitudes que el modelo original declina.
- Soporte de tool calling y function calling: no confirmado en la información disponible.
- Soporte de agentes y razonamiento multi-paso: no confirmado en la información disponible.

## Casos de uso

- Investigación sobre alineación y seguridad: el modelo permite estudiar el comportamiento de un modelo con los rechazos eliminados y compararlo con el original, útil para analizar qué información se filtra tras la ablación.
- Evaluación de cuantización extrema en Apple Silicon: sirve como caso de estudio de cómo la cuantización a 3 bits afecta a la aceptación del draft en MTP y a la calidad en tareas de código y razonamiento.
- Inferencia local en Mac de 48 GB: permite ejecutar un MoE de 35B en un equipo de consumo con decodificación de ~143-160 tok/s, adecuado para prototipado y experimentación sin GPU dedicada.
- Generación de código en local: los benchmarks internos incluyen Python y explicaciones de desensamblado, por lo que puede usarse para asistencia de programación en entornos aislados donde no se quiere enviar código a la nube.
- Procesamiento de documentos con imagen: al conservar la torre de visión, puede emplearse para tareas de image-text-to-text como descripción de capturas o extracción de información de figuras.
- Experimentación con decodificación especulativa: la cabeza MTP preservada permite medir el impacto de la cuantización en la tasa de aceptación del draft, útil para quienes investigan técnicas de aceleración.
- Despliegue en pipelines de investigación con salvaguardas propias: el autor advierte explícitamente de que no debe desplegarse para usuarios finales sin controles adicionales, pero puede integrarse en entornos controlados de investigación.

## Benchmarks y rendimiento

El autor publica mediciones de velocidad de decodificación en un Mac Studio M5 Max de 128 GB con oMLX v0.8.5, kernels nativos, una petición a la vez, contextos cortos y thinking desactivado (3 prompts × 2 ejecuciones, `max_tokens` 1024, temperatura 0,2):

| Configuracion | Explicacion en chino | Codigo Python | Ensayo en chino | Mediana |
|---|---|---|---|---|
| MTP off | 142-143 tok/s | 143 tok/s | 143 tok/s | 142,9 tok/s |
| MTP on (Lightning MTP) | 97 / 178 tok/s | 177-198 tok/s | 127-144 tok/s | 160,3 tok/s |

El autor indica que el modelo superó su conjunto interno de 9 casos de tarea (9/9, 0 rechazos), que incluye tres explicaciones de desensamblado o pseudo-código (CRC32, RC4, XOR) y otras tareas no detalladas en la información disponible.

Comparativa de builds del mismo autor (misma máquina y metodología):

| Build | Disco | Memoria sirviendo | Decode MTP off → on | Mac sugerido |
|---|---:|---:|---:|---|
| oQ3e-mtp (este) | 30,9 GB | ≈30 GB (est.) | 143 → 160 tok/s | 48 GB+ |
| oQ4e-mtp | 35,2 GB | 34 GB (medido) | 139 → 175 tok/s | 64 GB+ |
| oQ5e-mtp | 41,9 GB | ≈41 GB (est.) | 129 → 156 tok/s | 64 GB+ |
| Heretic-oQ4e-mtp | 35,2 GB | ≈34 GB (est.) | 134 → 174 tok/s | 64 GB+ |
| Heretic-oQ6e-mtp | 48,5 GB | 47 GB (medido) | 122 → 151 tok/s | 96 GB+ |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada: aproximadamente 30 GB de huella del proceso oMLX con la tabla n-gram residente en contextos cortos; los contextos largos requieren memoria adicional para la caché KV.
- Mac recomendado: 48 GB o más (asumiendo el límite por defecto de macOS del ~75% de la RAM, unos 36 GB utilizables en un Mac de 48 GB). Se puede elevar el límite con `sudo sysctl iogpu.wired_limit_mb=...` bajo responsabilidad del usuario.
- GPU dedicadas: no disponible; el modelo está empaquetado para MLX y no se ha probado en CUDA.
- Cabe en GPU de consumo: no aplicable en el sentido tradicional; cabe en Macs de 48 GB o más con Apple Silicon.
- Opciones de despliegue: oMLX v0.8.5 con kernels nativos (compilados con `make kernels`, requiere Metal Toolchain de Xcode). No se ha probado con mlx-lm ni mlx-vlm estándar.
- Latencia y throughput: 142,9 tok/s con MTP off y 160,3 tok/s con MTP on en M5 Max de 128 GB. Si el guardián de memoria de oMLX mueve la tabla n-gram a SSD, la decodificación se ralentiza unas 2,5 veces.
- Nota del autor: con MTP activado, oQ3e es más lento que oQ4e porque la aceptación del draft cae al reducir precisión; oQ4e es la opción equilibrada y oQ3e solo si es el que cabe.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-oQ3e-mtp (este) | 56,8B totales, ~3B activos | no disponible | apache-2.0 | Hugging Face, MLX | 3 bits oQ3e, MTP incluido, 30,9 GB |
| Qwen4-35B-A3B-Uncensored-oQ4e-mtp | 56,8B totales, ~3B activos | no disponible | apache-2.0 | Hugging Face, MLX | 4 bits, 35,2 GB, 175 tok/s con MTP, recomendado por el autor |
| Qwen4-35B-A3B-Uncensored (BF16) | 56,8B totales, ~3B activos | no disponible | apache-2.0 | Hugging Face | 113,6 GB, sin cuantizar, requiere hardware de gama alta |
| Qwen4-35B-A3B (original) | 56,8B totales, ~3B activos | no disponible | apache-2.0 | Hugging Face | Modelo base con rechazos intactos |

## Limitaciones y advertencias

- El modelo tiene eliminado el comportamiento de rechazo: responderá a solicitudes que el modelo original declina. El autor advierte de que el usuario es responsable del uso y del cumplimiento legal y de la licencia de Qwen.
- No debe desplegarse para usuarios finales sin salvaguardas propias; requiere controles adicionales en producción.
- Riesgo elevado de generar contenido dañino, ilegal o sesgado al no existir filtros de rechazo.
- La cuantización a 3 bits puede degradar la calidad en tareas complejas; el propio autor señala que la aceptación del draft MTP cae con la precisión y que oQ4e es mejor opción si cabe en memoria.
- Solo se ha probado con oMLX v0.8.5; no hay garantías con mlx-lm, mlx-vlm u otros runtimes.
- Requiere activar Trust Remote Code porque el tokenizer y el renderizado de chat ejecutan código Python incluido en el repo.
- Si la tabla n-gram se descarga a SSD por falta de memoria, la velocidad cae aproximadamente 2,5 veces.
- Idiomas soportados y longitud de contexto no están documentados en la información disponible.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se han publicado evaluaciones de fidelidad factual.
- La licencia apache-2.0 se hereda del modelo base Qwen, pero el uso comercial de una versión sin rechazos puede tener implicaciones legales y de reputación que deben evaluarse.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dsif2012/Qwen4-35B-A3B-Uncensored-oQ3e-mtp
- Modelo base (sin cuantizar): https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Modelo original de Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Licencia de Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
- Build oQ4e del mismo autor: https://huggingface.co/dsif2012/Qwen4-35B-A3B-Uncensored-oQ4e-mtp
- Build oQ5e del mismo autor: https://huggingface.co/dsif2012/Qwen4-35B-A3B-Uncensored-oQ5e-mtp
- Build Heretic oQ4e: https://huggingface.co/dsif2012/Qwen4-35B-A3B-Heretic-oQ4e-mtp
- Build Heretic oQ6e: https://huggingface.co/dsif2012/Qwen4-35B-A3B-Heretic-oQ6e-mtp
