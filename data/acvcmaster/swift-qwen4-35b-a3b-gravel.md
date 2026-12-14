# acvcmaster/Swift-Qwen4-35B-A3B-Gravel

## Resumen

Swift-Qwen4-35B-A3B-Gravel es un paquete de inferencia en formato `.gravel` (versión 2) que empaqueta el modelo Swift-Qwen4-35B-A3B de UkisAI, un ajuste fino de Qwen4-35B-A3B orientado a razonamiento eficiente, en su build NVFP4 de TheUnderscore, junto con el drafter DFlash 2 de RadixArk. Lo publica el usuario acvcmaster y está diseñado exclusivamente para el motor de inferencia Gravel, un proyecto experimental escrito con agentes de código de IA.

El modelo subyacente es un transformer MoE con 35.000 millones de parámetros totales y aproximadamente 3.000 millones activos por token, con capacidades de imagen-texto a texto (pipeline `image-text-to-text`), cabeza de predicción multi-token (MTP) y decodificación especulativa mediante DFlash 2. El paquete pesa 47.723.294.720 bytes (44,4 GiB) y su interés principal radica en que comprime un modelo MoE de 35B en un formato que puede ejecutarse con una GPU Blackwell de 12 GB, descargando el resto de expertos a una segunda GPU o a RAM del sistema.

Es relevante ahora porque combina tres tendencias recientes: cuantización NVFP4 para GPUs Blackwell, decodificación especulativa con drafters entrenados y formatos de empaquetado propietarios optimizados para hardware de consumo. No obstante, es un experimento con validación provisional y sin benchmarks publicados sobre el propio paquete.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE con vision encoder, cabeza MTP y drafter DFlash 2 |
| Parámetros totales | 35B (según el nombre del modelo; 10.240 expertos enrutados en 40 capas × 256) |
| Parámetros activos | 3B (según el nombre del modelo, "A3B") |
| Longitud de contexto | no disponible |
| Tipos de cuantización | NVFP4 (códigos NVFP4 con escalas de bloque FP8 E4M3 de 16 valores); tabla N-gram en FP8 E4M3 con escala F32 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.gravel` (versión 2), un único archivo de 44,4 GiB con secciones y checksums XXH64 |

## Arquitectura y entrenamiento

El modelo es un transformer de mezcla de expertos (MoE) con 40 capas y 256 expertos enrutados por capa (10.240 en total), cuantizado en NVFP4 con escalas de bloque FP8 E4M3 de 16 valores. El paquete `.gravel` organiza los tensores en secciones: expertos (16,9 GiB), tabla N-gram (19,1 GiB, FP8 E4M3), tensores densos del decodificador de texto (5,3 GiB), cabeza MTP (1,6 GiB), vision encoder (0,8 GiB) y drafter DFlash 2 (0,7 GiB), más blobs con tokenizer, configuraciones y licencias. Cada sección lleva checksum XXH64.

Los pesos no se han modificado respecto a los checkpoints de origen: cada tensor conserva nombre, dtype, forma y bytes, sin un segundo redondeo. La cuantización NVFP4 de TheUnderscore es data-free: cada escala se fija a partir de los pesos (`amax`) sin datos de calibración, por lo que las escalas de activación (`input_scale`) no están calibradas. El drafter DFlash 2 y la cabeza MTP fueron entrenados sobre el modelo base, no sobre Swift; se afirma que mantienen las respuestas exactas, pero el número de borradores aceptados y la aceleración resultante no se midieron para Swift. No hay información sobre el número de tokens de entrenamiento ni sobre el dataset de Swift-Qwen4-35B-A3B en la información disponible.

## Capacidades

- Generación de texto y razonamiento en modo "thinking", con aproximadamente la mitad de tokens de pensamiento que el modelo base según cifras de sus autores.
- Comprensión de imágenes y texto (pipeline `image-text-to-text`), con un vision encoder heredado sin cambios del modelo base.
- Decodificación especulativa mediante DFlash 2 y cabeza de predicción multi-token (MTP).
- Tabla N-gram de 19,1 GiB en FP8 E4M3, que puede cargarse en RAM con `--ngram-table ram`.
- Ejecución con offloading de expertos: los expertos más usados permanecen en VRAM y el resto van a una segunda GPU o a RAM.
- Servidor con dos APIs y página de chat en `http://127.0.0.1:8080` mediante `gravel serve`.
- Modo chat en terminal mediante `gravel chat`.
- No se documentan capacidades de tool calling, agentes, audio ni multilingüismo en la información disponible.

## Casos de uso

- Inferencia local de un MoE de 35B en hardware de consumo: el paquete permite ejecutar el modelo en una GPU Blackwell de 12 GB (probado en RTX 5070 y RTX 5060 Ti 16 GB) con offloading a RAM o segunda GPU, algo inviable con el checkpoint original en FP16.
- Razonamiento con presupuesto de tokens reducido: Swift responde con aproximadamente la mitad de tokens de pensamiento que el base, lo que reduce latencia y coste en tareas de razonamiento encadenado donde la verbosidad del modo thinking es un cuello de botella.
- Procesamiento de documentos con imágenes: el vision encoder integrado permite tareas image-text-to-text como descripción de capturas, extracción de información de documentos escaneados o preguntas sobre imágenes, aunque sin benchmarks publicados que respalden calidad.
- Servicio de chat local con API compatible: `gravel serve` expone dos APIs y una página de chat en el puerto 8080, adecuado para prototipos de aplicaciones que necesiten un endpoint local sin depender de la nube.
- Evaluación de decodificación especulativa: el paquete incluye DFlash 2 y MTP, útil para experimentar con drafters y medir la tasa de aceptación en un entorno controlado, aunque la aceleración para Swift no está medida.
- Investigación en formatos de empaquetado y cuantización: el formato `.gravel` con checksums XXH64 por sección y comparación contra una referencia CPU sirve para estudiar fidelidad de cuantización NVFP4 data-free en MoE.
- Despliegue en entornos con RAM abundante y SSD: con `--ngram-table ram` se libera la dependencia de un SSD rápido, permitiendo ejecutar el modelo en máquinas con 32 GB de RAM y disco convencional.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que no se ejecutó ningún benchmark sobre este paquete y que la calidad del modelo es la de sus fuentes. La única validación numérica es la comparación de fidelidad frente a una implementación de referencia en CPU:

| Prueba | Mismo siguiente token | Divergencia KL media |
|---|---|---|
| Paquete Swift (este) | 549 de 560 | 1,02e-2 |
| Paquete del modelo base | 549 de 560 | 7,6e-3 |

Donde ambos discrepan, el favorito de la referencia lideraba por como máximo 2,1 logits en Swift y 1,6 en el base. Los límites de "suficientemente cercano" no están definidos.

## Requisitos de hardware

- GPU: NVIDIA Blackwell (`sm_120`), 12 GB o más. Probado en RTX 5070 y RTX 5060 Ti 16 GB.
- RAM: aproximadamente 22,5 GB libres (32 GB en total); 20,5 GB adicionales para `--ngram-table ram`.
- CPU: x86-64 con AVX2, FMA y F16C; AVX-VNNI se usa si está presente.
- Disco: SSD con unos 48 GB; con `--ngram-table ram`, cualquier disco sirve.
- Sistema: Linux con driver NVIDIA reciente.
- Motor: Gravel, build que lea el formato de paquete versión 2 (`main` desde el 2026-12-14).
- No es compatible con Transformers, vLLM, SGLang ni llama.cpp; para esos motores hay que usar los repositorios de origen.
- Latencia y throughput: no disponibles; la aceleración de DFlash 2 sobre Swift no se midió.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Compatibilidad |
|---|---|---|---|---|---|
| Swift-Qwen4-35B-A3B-Gravel (este) | 35B totales / 3B activos | no disponible | `.gravel` v2 | Apache 2.0 | Solo Gravel |
| Qwen4-35B-A3B-Gravel (base) | 35B totales / 3B activos | no disponible | `.gravel` v2 | Apache 2.0 | Solo Gravel |
| TheUnderscore/Swift-Qwen4-35B-A3B-NVFP4 | 35B totales / 3B activos | no disponible | safetensors NVFP4 (presumible) | Apache 2.0 | Motores que soporten NVFP4 |
| UkisAI/Swift-Qwen4-35B-A3B | 35B totales / 3B activos | no disponible | no disponible | no disponible | Transformers, vLLM, SGLang, llama.cpp (según la model card) |

La diferencia clave frente al paquete base es el ajuste fino Swift (menos tokens de pensamiento) y el drafter DFlash 2; frente al checkpoint NVFP4 de TheUnderscore, el paquete `.gravel` añade la tabla N-gram, la organización por secciones con checksums y el offloading de expertos para GPUs de 12 GB.

## Limitaciones y advertencias

- Solo Gravel puede leer este archivo; Transformers, vLLM, SGLang y llama.cpp no pueden cargarlo.
- Gravel es un experimento escrito con agentes de código de IA, y el paquete también; la model card lo advierte explícitamente.
- Las ejecuciones de validación son provisionales: la máquina de pruebas producía errores de memoria raros ese día y su RAM no estaba probada; se repetirán.
- La cuantización NVFP4 es data-free (`amax` sin datos de calibración), por lo que las escalas de activación (`input_scale`) no están calibradas; Gravel no las usa hoy, pero una futura ruta de tensor cores FP4 sí lo haría.
- Los drafters (DFlash 2 y MTP) se entrenaron sobre el modelo base, no sobre Swift; la aceleración real no está medida.
- No se ejecutó ningún benchmark sobre el paquete; la calidad es la de sus fuentes.
- Los límites de tolerancia para la validación frente a la referencia CPU no están definidos.
- La licencia Apache 2.0 permite uso comercial, pero el software Gravel y el propio paquete son experimentales y sin garantías de producción.
- No hay información sobre sesgos, idiomas soportados ni longitud de contexto.

## Enlaces

- Hugging Face: https://huggingface.co/acvcmaster/Swift-Qwen4-35B-A3B-Gravel
- Modelo base NVFP4: https://huggingface.co/TheUnderscore/Swift-Qwen4-35B-A3B-NVFP4
- Ajuste fino Swift: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Modelo original Qwen4: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Drafter DFlash 2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- NVFP4 de referencia: https://huggingface.co/RadixArk/Qwen4-35B-A3B-NVFP4
- Paquete Gravel del base: https://huggingface.co/acvcmaster/Qwen4-35B-A3B-Gravel
- Motor Gravel: https://github.com/acvcmaster/gravel
- Formato de paquete: https://github.com/acvcmaster/gravel/blob/main/docs/pack-format.md
