# 132ewefsrfs/Qwen4-35B-A3B-Uncensored-oQ4e-mtp

## Resumen

Qwen4-35B-A3B-Uncensored-oQ4e-mtp es una compilación cuantizada en 4 bits para MLX del modelo OpenUncensored/Qwen4-35B-A3B-Uncensored, a su vez una edición del Qwen4-35B-A3B original con el comportamiento de rechazo (refusal) suprimido mediante una ablación sobre los pesos. El modelo es un transformer con arquitectura MoE (mixture of experts) de 35.000 millones de parámetros totales y 3.000 millones activos, y el autor del repo lo distribuye bajo licencia Apache 2.0. La particularidad de esta compilación es que conserva la cabeza MTP (multi-token prediction) nativa, lo que permite decodificación especulativa en Apple Silicon.

El paquete ha sido generado con oMLX v0.8.5 en nivel oQ4e, con cuantización mixta y una tabla n-gram (PLE) incluida en los pesos. El resultado ocupa 35,2 GB en disco y unos 34 GB de memoria mientras sirve, y el autor reporta 175 tok/s de decodificación con MTP activo en un Mac Studio M5 Max de 128 GB. La relevancia de esta ficha radica en que es una de las pocas combinaciones disponibles con las tres características simultáneas: cuantización MLX de 4 bits, versión sin filtros de contenido y soporte de decodificación especulativa.

El modelo procesa tanto texto como imágenes (pipeline image-text-to-text) y está pensado para ejecutarse en local con oMLX, aunque el autor advierte que no lo ha probado con mlx-lm ni mlx-vlm estándar.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture of experts) |
| Parámetros totales | 35.000 millones (según nombre del repo) |
| Parámetros activos | 3.000 millones (según nombre del repo) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | 4 bits con cuantización mixta (oQ4e, nivel 4, group size 64, media ponderada ≈4,96 bits/peso) |
| Idiomas soportados | No disponible (el set de calibración se denomina `oqe_code_multilingual`) |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (7 shards), más tabla n-gram (PLE) incluida |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Qwen4 MoE con código personalizado (`*_qwen4.py`, `qwen4_detector.py`) idéntico byte a byte al del Qwen/Qwen4-35B-A3B oficial. Se trata de un transformer con expertos activados de forma dispersa: de los aproximadamente 35.000 millones de parámetros, solo unos 3.000 millones participan en cada paso de inferencia. El modelo base ha sido editado por OpenUncensored mediante una ablación que elimina la conducta de rechazo (ficheros `edit.safetensors` / `edit.pt` que ya vienen fusionados en los pesos y no se distribuyen aparte).

La cuantización la ha realizado el autor del repo con oMLX v0.8.5 (`quantize_oq_streaming`, `preserve_mtp=True`), usando un imatrix oQe de 1024 muestras de 512 tokens con el conjunto `oqe_code_multilingual` y un paso posterior de refinado del error de salida en las 40 capas del modelo. El resultado son 753 overrides por capa y la cabeza MTP intacta con 76 tensores, lo que habilita la decodificación especulativa nativa. La cuantización tardó 8,9 minutos en Mac Studio M5 Max, con el imatrix en caché (unos 15 minutos adicionales la primera vez). No hay datos sobre el entrenamiento original del modelo base, el corpus empleado, la presencia de RLHF/DPO ni técnicas de alineación adicionales.

## Capacidades

- Generación de texto en inglés y, presumiblemente, multilingüe (el repo no detalla la lista de idiomas soportados).
- Procesamiento de imágenes junto al texto (pipeline `image-text-to-text`), por lo que admite entradas multimodales imagen + prompt.
- Codificación y matemáticas: el conjunto de calibración se llama `oqe_code_multilingual`, lo que sugiere buen rendimiento en tareas de código.
- Decodificación especulativa mediante cabeza MTP nativa activable desde los ajustes de oMLX.
- Modo de razonamiento ("thinking"), que el autor desactiva en sus benchmarks, pero que el modelo soporta.
- Comportamiento sin filtros de contenido: no rechaza peticiones que el modelo original declinaría.
- El autor no documenta soporte explícito de tool calling, function calling ni uso como agente multi-paso en el material disponible; conviene verificarlo contra la model card del modelo base.

## Casos de uso

- **Investigación sobre alineación y censura**: útil para estudiar empíricamente cómo se comporta un modelo sin ablación frente a uno con filtros activos, comparando tasas de rechazo y sesgos de contenido en tareas controladas.
- **Extracción de información multimodal**: al aceptar pares imagen + texto, puede emplearse para describir capturas, transcribir paneles o resumir documentos escaneados en un flujo local sin enviar datos a un servidor externo.
- **Asistencia de código en local en Apple Silicon**: con 3.000 millones de parámetros activos y 175 tok/s con MTP, es viable como copiloto local para completar código o explicar fragmentos en editores, gracias a la ventana de contexto (no disponible, pero presumiblemente amplia por herencia del Qwen4).
- **Generación de ficción y escritura creativa sin restricciones de contenido**: pensado para autores que necesitan tramas oscuras o temas controvertidos que el modelo original rechazaría, ejecutando el modelo en un Mac de 64 GB o más.
- **Prototipado privado de agentes conversacionales**: al ejecutarse en local vía oMLX, evita enviar conversaciones a terceros; los casos multirronda se benefician de la cuantización de 4 bits y de la velocidad de decodificación medida.
- **Evaluación interna de riesgos**: somete el modelo a baterías de prompts maliciosos para calibrar los filtros que separen un despliegue propio del modelo base, tal como el autor advierte que debe hacerse antes de exponerlo a usuarios finales.
- **Benchmarking de decodificación especulativa**: la combinación MTP + oQ4e es un banco de pruebas ideal para medir cuánta aceleración aporta el speculative decoding frente a la decodificación estándar en Mac Studio (el autor reporta 139 → 175 tok/s en oQ4e).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Los únicos datos publicados son internos del autor (test de 9 casos, 9/9 y 0 rechazos) y las cifras de throughput:

| Build | Ablación | Disco | Memoria | Decode MTP off → on | Mac sugerido |
|---|---|---|---:|---:|---|
| Uncensored-oQ3e-mtp | OpenUncensored | 30,9 GB | ≈30 GB | 143 → 160 tok/s | 48 GB+ |
| Uncensored-oQ4e-mtp (este repo) | OpenUncensored | 35,2 GB | 34 GB | 139 → 175 tok/s | 64 GB+ |
| Uncensored-oQ5e-mtp | OpenUncensored | 41,9 GB | ≈41 GB | 129 → 156 tok/s | 64 GB+ |
| Heretic-oQ4e-mtp | Heretic | 35,2 GB | ≈34 GB | 134 → 174 tok/s | 64 GB+ |
| Heretic-oQ6e-mtp | Heretic | 48,5 GB | 47 GB | 122 → 151 tok/s | 96 GB+ |

Medido en Mac Studio M5 Max 128 GB, oMLX v0.8.5 con kernels nativos, una petición a la vez, contexto corto y thinking desactivado.

## Requisitos de hardware

- **VRAM / memoria**: 34 GB medidos en servicio con tabla n-gram residente para el build oQ4e; contextos largos requieren más por la caché KV.
- **Mac recomendado**: 64 GB o más, dado que macOS limita por defecto la memoria GPU al 75 % de la RAM (64 GB → ≈48 GB utilizables). El límite puede elevarse con `sudo sysctl iogpu.wired_limit_mb=...`, pero con riesgo.
- **GPU NVIDIA / CUDA**: no aplicable a este build; es MLX y solo funciona en Apple Silicon.
- **Aceleración**: requiere compilar los kernels nativos de oMLX (`make kernels`, con Metal Toolchain de Xcode) para activar la ruta "Lightning MTP".
- **Opciones de despliegue**: oMLX v0.8.5 (el autor solo ha probado esta). Es necesario activar "Trust Remote Code" (el tokenizador y el render de chat ejecutan Python del repo) y activar "MTP" en los ajustes. No se ha verificado con mlx-lm ni mlx-vlm.
- **Memoria guard de oMLX**: si se fija por debajo de lo que necesita el build, la tabla n-gram se mueve a SSD y la decodificación se vuelve unas 2,5 veces más lenta. Conviene dejar varios GB de margen.

## Comparativa con modelos similares

| Modelo | Compilación | Params | Disco | MTP | Licencia | Disponibilidad |
|---|---|---|---:|---|---|---|
| Uncensored-oQ3e-mtp | OpenUncensored | 35B/3B | 30,9 GB | Sí | Apache 2.0 | HF (dsif2012) |
| **Uncensored-oQ4e-mtp (este)** | OpenUncensored | 35B/3B | 35,2 GB | Sí | Apache 2.0 | HF (132ewefsrfs) |
| Uncensored-oQ5e-mtp | OpenUncensored | 35B/3B | 41,9 GB | Sí | Apache 2.0 | HF (dsif2012) |
| Heretic-oQ4e-mtp | Heretic | 35B/3B | 35,2 GB | Sí | Apache 2.0 | HF (dsif2012) |
| Heretic-oQ6e-mtp | Heretic | 35B/3B | 48,5 GB | Sí | Apache 2.0 | HF (dsif2012) |
| Qwen4-35B-A3B (stock) | Original | 35B/3B | n/a | Sí | Apache 2.0 | HF (Qwen) |

Las cinco compilaciones equivalentes proceden del mismo pipeline y difieren solo en el nivel de cuantización o en la ablación aplicada (OpenUncensored vs. Heretic). La versión stock es la referencia con filtros de contenido intactos.

## Limitaciones y advertencias

- **Filtros de contenido eliminados**: el modelo responde a peticiones que el original rechazaba. El autor advierte explícitamente que no debe desplegarse a usuarios finales sin salvaguardas propias.
- **Cumplimiento legal**: aunque la licencia es Apache 2.0, el modelo hereda las condiciones del Qwen4 original; el uso está sujeto a la legislación aplicable y a la licencia de Qwen.
- **Riesgo de alucinación y de contenido sensible**: la edición de ablación puede degradar la coherencia en dominios delicados o aumentar la producción de contenido inseguro.
- **Idiomas no documentados**: la ficha del repo no confirma la lista de idiomas soportados; solo se infiere del nombre del conjunto de calibración (`oqe_code_multilingual`) que el autor calibró con contenido multilingüe.
- **Contexto no especificado**: la longitud de contexto efectiva no está documentada en el repo ni en la información disponible.
- **Dependencia de código remoto**: el repositorio incluye Python ejecutable (`*_qwen4.py`, `qwen4_detector.py`) que el tokenizador y el render de chat deben cargar; requiere activar Trust Remote Code.
- **Solo Apple Silicon**: es un build MLX; no se ha probado en CUDA ni en mlx-lm o mlx-vlm estándar. El autor solo valida oMLX v0.8.5.
- **Memoria justa**: con 34 GB de footprint en servicio, va muy apretado en máquinas de 48 GB; en 64 GB hay margen razonable.
- **Repo con muy pocas señales**: 0 descargas y 0 likes a 28 de diciembre de 2026; no hay validación comunitaria independiente del build.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/132ewefsrfs/Qwen4-35B-A3B-Uncensored-oQ4e-mtp
- Modelo base (sin cuantizar): https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Modelo original Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Licencia Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
- Cuantizador oMLX: https://github.com/jundot/omlx
- Compilación hermana oQ3e: https://huggingface.co/dsif2012/Qwen4-35B-A3B-Uncensored-oQ3e-mtp
- Compilación hermana oQ5e: https://huggingface.co/dsif2012/Qwen4-35B-A3B-Uncensored-oQ5e-mtp
- Compilación Heretic oQ4e: https://huggingface.co/dsif2012/Qwen4-35B-A3B-Heretic-oQ4e-mtp
- Compilación Heretic oQ6e: https://huggingface.co/dsif2012/Qwen4-35B-A3B-Heretic-oQ6e-mtp
