# Beer-Gut-Boomer/Qwen3-32B-Pascal-sm61-GGUF

## Resumen

Qwen3-32B-Pascal-sm61-GGUF es una reconstrucción en GGUF v3 de Qwen/Qwen3-32B, publicada por el usuario Beer-Gut-Boomer bajo la iniciativa "Pascal Factory". Su objetivo no es entrenar un modelo nuevo, sino adaptar los pesos de Qwen3-32B para que se ejecuten de forma eficiente en GPU NVIDIA Pascal (compute capability `sm_61`, como la GTX 1080 Ti o la Tesla P40), eliminando formatos que ese hardware no procesa bien (`BF16`, `F16`, `IQ*`, `Q3_K`, `Q5_K`, `F64`) y usando una calibración `imatrix` acumulada en FP64 seguida de una requantización en una sola pasada.

Los pesos provienen de Qwen3-32B, un transformer denso de 32.762.123.264 parámetros. La ficha del autor no documenta la longitud de contexto ni los idiomas, aunque hereda el comportamiento de la familia Qwen3. La versión se ha afinado con QDoRA (250 pasos con fusión en FP64) antes de la requantización, clasificada por el autor como "Tier-3".

Es relevante porque permite ejecutar un modelo de 32B en hardware Pascal, abundante y barato en segundo mano, que de otro modo queda excluido de los builds GGUF habituales optimizados para Ampere o superior. No obstante, se trata de una publicación comunitaria en fase de pruebas: sin benchmarks completos publicados, 0 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso, arquitectura GGUF `qwen3` (707 tensores) |
| Parametros totales | 32.762.123.264 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF con tensores `Q4_K` / `Q4_1` / `Q6_K` / `Q8_0` + `F32` (norms, routers, SSM); cero `Q5_K`, `Q3_K`, `IQ*`, `BF16`, `F16` y `F64` |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF v3 (dos ficheros: `qwen3-32b-PF-Q4_K_M.gguf` y `qwen3-32b-PF-Q8_0.gguf`) |
| Tamano del repo | 55,2 GB |
| Variantes | `Q4_K_M` de 18,94 GiB y `Q8_0` de 32,43 GiB |
| Hardware objetivo | NVIDIA Pascal, `sm_61` (GTX 10xx, Tesla P40/P100), con soporte `dp4a` |
| Auditoria | `issues=0` en `pf-foundry`, con `SHA256SUMS.txt` y `.audit.json` |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen3-32B, un transformer denso de aproximadamente 32,8 mil millones de parámetros. Sobre esos pesos el autor aplica un pipeline propietario de "Pascal Factory" que combina dos elementos: por un lado, una matriz de importancias (`imatrix`) calculada con acumulación en FP64 sobre los pesos de alta precisión; por otro, un ajuste con adaptadores QDoRA de 250 pasos cuyos pesos se fusionan también en FP64 antes de la cuantización final. El resultado de la fusión se requantiza en una sola pasada a formatos lineales compatibles con `sm_61`.

El ajuste de tipos por tensor está orientado a evitar operaciones lentas o no soportadas en Pascal: se usan `Q4_K`, `Q4_1`, `Q6_K` y `Q8_0` para las matrices lineales, y `F32` para norms, routers y SSM. El fichero nombrado `Q4_K_M` mantiene esa etiqueta únicamente para que el Hub, `llama.cpp` y Ollama detecten la variante de 4 bits; según el autor, el contenido en disco no incluye `Q5_K`. No se documentan datos del entrenamiento original de Qwen3-32B (número de tokens, composición del dataset ni método de alineación) en la información proporcionada, ni el conjunto de calibración empleado para la `imatrix`.

## Capacidades

- Generación de texto conversacional en chat multi-turno (etiqueta `conversational`).
- Razonamiento y matemáticas, con utilidades de resolución de problemas conforme al modelo base Qwen3.
- Generación de código y completado de funciones.
- Modo de razonamiento explícito heredado de Qwen3 (etiquetas think), si el runtime y la plantilla de chat lo activan.
- Compatible con endpoints de proveedores que aceptan GGUF (`endpoints_compatible` en las etiquetas).
- Ejecución en hardware Pascal con instrucciones `dp4a` para acelerar productos de punto de 4 bits.
- Capacidades multilingües y de tool calling: no documentadas en la ficha del autor, aunque proceden del modelo base Qwen3.

## Casos de uso

- Inferencia en servidores Pascal de segunda mano: el modelo permite desplegar un 32B en GPU como la Tesla P40 (24 GB) con la variante `Q4_K_M` de 18,94 GiB, evitando los aspirantes de Ampere o superiores que exigen los builds GGUF convencionales.
- Laboratorios con estaciones de trabajo antiguas: una GTX 1080 Ti permite ejecutar `Q4_K_M` siempre que se acepte una velocidad menor que en GPUs modernas.
- Reproducción y auditoría de cuantizaciones: los ficheros `SHA256SUMS.txt` y `.audit.json` permiten verificar integridad y verificar el conjunto de tipos de tensor (`issues=0`, 707 tensores).
- Evaluación comunitaria de técnicas de cuantización: el autor solicita a los usuarios que ejecuten GSM8K, ARC-C, MMLU-Pro y HumanEval sobre estos pesos para comparar frente a otras builds.
- Prototipado de chat conversacional local: la variante `Q8_0` (32,43 GiB) ofrece mayor fidelidad numérica para experimentos de calidad cuando el sistema tenga más de 32 GB de VRAM o RAM disponible.
- Integración en pipelines de `llama.cpp` / Ollama que requieran un modelo Qwen3 de 32B en formato GGUF con nombres compatibles con la detección automática de cuantización.
- Experimentación con adaptadores QDoRA convertidos a GGUF: el documento de procedencia sirve como referencia para reproducir el flujo `FP64 I-Matrix + QDoRA -> Pascal Requant`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El propio autor indica explícitamente que **no se ha ejecutado la suite completa `N=200`** sobre estos pesos y que la publicación es una "Community Testing Release" para que la comunidad Pascal ejecute GSM8K, ARC-C, MMLU-Pro y HumanEval.

| Benchmark | Qwen3-32B-Pascal-sm61 | Notas del autor |
|---|---|---|
| GSM8K | no disponible | Pendiente de la comunidad (`N=200`) |
| ARC-C | no disponible | Pendiente de la comunidad (`N=200`) |
| MMLU-Pro | no disponible | Pendiente de la comunidad (`N=200`) |
| HumanEval | no disponible | Pendiente de la comunidad (`N=200`) |

Tampoco se facilitan mediciones de latencia o throughput para esta build.

## Requisitos de hardware

- VRAM estimada para inferencia (sin KV cache): ~18,94 GiB para `Q4_K_M` y ~32,43 GiB para `Q8_0`. Añadir KV cache según longitud de contexto, no documentada.
- GPUs recomendadas por potencia de cálculo: A100, H100, RTX 4090 (donde el modelo funcionará sin las optimizaciones específicas de Pascal, ya que el formato de tensores es GGUF estándar).
- GPUs objetivo del autor (`sm_61`): GTX 1060 6 GB, GTX 1070/1080/1080 Ti (8/11 GB, insuficientes para 18,94 GiB en su totalidad si no se usa offload a RAM), Tesla P40 (24 GB, cabe `Q4_K_M` completo), Tesla P100 (12/16 GB, insuficiente para la build completa). No hay confirmación de variantes más pequeñas en la información proporcionada.
- Cabe en GPU de consumo: sí, `Q4_K_M` cabe en GPU con al menos 20 GB disponibles como la Tesla P40; en GTX 1080 Ti (11 GB) requeriría repartir capas entre GPU y RAM o usar cuantizaciones adicionales no publicadas en este repo.
- Opciones de despliegue: `llama.cpp`, Ollama y otros runtimes compatibles con GGUF v3; los nombres de fichero están elegidos para que Hub, Ollama y `llama.cpp` detecten automáticamente la cuantización.
- Latencia y throughput estimados: no disponible. Dependerá de la GPU Pascal usada y del número de capas descargadas a RAM.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-32B-Pascal-sm61-GGUF | 32,8B | no disponible | GGUF v3 orientado a `sm_61` | Apache 2.0 | 0 descargas (al consultar) |
| Qwen/Qwen3-32B (original) | 32,8B | no disponible en esta ficha | safetensors | Apache 2.0 | Ampliamente disponible |
| Qwen3-32B GGUF (builds estándar de terceros) | 32,8B | no disponible en esta ficha | GGUF para Ampere/Metal | Apache 2.0 | Ampliamente disponible |

La diferencia clave frente a otras builds GGUF de Qwen3-32B es el conjunto de técnicas: `imatrix` en FP64, fusión QDoRA en FP64 y una requantización de una sola pasada con exclusión de `Q5_K` y `BF16/F16`, orientada a evitar operaciones problemáticas en `sm_61`. Las cuantizaciones estándar de terceros usan `Q4_K_M` con mezcla de `Q5_K` y otras variantes que pueden resultar más lentas o problemáticas en Pascal. No se dispone de datos de rendimiento comparativos para cuantificar la mejora.

## Limitaciones y advertencias

- Build comunitaria en fase de pruebas: no hay benchmarks publicados (N=200 pendiente) ni medidos de latencia o throughput; no se recomienda en producción sin validación previa.
- El autor indica explícitamente que la versión está pensada para testers con hardware Pascal; no está confirmado su comportamiento en Ampere, Ada o Hopper.
- El ajuste con QDoRA de 250 pasos es muy corto y podría introducir pequeñas derivas respecto al base; no se documenta el conjunto de datos usado ni efectos sobre capacidades específicas (tool calling, multilingüe, matemáticas).
- Los nombres de fichero usan la etiqueta `Q4_K_M` por compatibilidad, aunque el contenido no es un `Q4_K_M` estándar; herramientas que asuman una mezcla estándar de tipos podrían no predecir el tamaño o rendimiento esperados.
- No se documenta la longitud de contexto efectiva tras la cuantización; la inferencia con ventanas largas depende del KV cache y del runtime.
- La licencia Apache 2.0 heredada permite uso comercial, pero el usuario debe verificar la licencia del modelo base `Qwen/Qwen3-32B` y las condiciones del Hub.
- Riesgo de alucinación y sesgos propios de un modelo de 32B cuantizado a 4 bits; sin datos de evaluación no es posible cuantificar el impacto de la cuantización en la tasa de alucinaciones.
- Idiomas soportados: no disponibles en la información del Hub; no verificar idiomas distintos del inglés y el chino del base Qwen3 antes de su uso en producción.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no existe trazabilidad comunitaria de uso ni de incidencias.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Beer-Gut-Boomer/Qwen3-32B-Pascal-sm61-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-32B
- Colección completa de Pascal Factory: https://huggingface.co/Beer-Gut-Boomer/pascal-sm-61-tuned-llm-and-engine-suite-6b201cb3437f5c528d392120
- Guía visual de la arquitectura `sm_61`: https://beer-gut-boomer-pascal-sm61-architecture-guide.static.hf.space/index.html
- Repositorio de verificación de integridad: `SHA256SUMS.txt` y `.audit.json` dentro del repositorio de Hugging Face
