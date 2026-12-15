# a-rk-0n/arkon

## Resumen

Arkon es un modelo de lenguaje de 7.200.194.560 parámetros (aproximadamente 7,2B) desarrollado por el autor `a-rk-0n`, distribuido en formato GGUF bajo licencia Apache-2.0. Su rasgo diferencial es que no emplea una arquitectura transformer clásica con atención softmax, sino un motor recurrente determinista de memoria fija basado en dinámicas de estado matricial WKV-7 DPLR (del linaje RWKV), con complejidad de memoria O(1) respecto a la longitud de secuencia y sin caché KV (0 B de KV-cache). Según la model card, mantiene un estado constante de 16,50 MiB independientemente de si el contexto es de 4K, 64K o 1M de tokens.

El modelo se presenta como un "motor estadístico recurrente determinista" con núcleo aritmético entero Q14.18 (sin instrucciones en coma flotante en el núcleo recurrente), lo que permite, según el autor, verificación bit-exacta mediante SHA-256 entre x86_64, ARM64, CUDA y TPU. Incluye módulos de habilidad "Woodbury" de forma cerrada (`.arkplug`) que permiten añadir dominios sin retropropagación, y órganos discretos auxiliares (`Alphabet-ROSA 256`, `HDC/VSA` de 16.384 bits, `ARKENGTB`) para recuperación literal de largo alcance.

Es relevante ahora porque propone una alternativa a la escalabilidad lineal de la caché KV en contextos largos, con un runtime nativo pequeño (`arkond`, Rust + C11) y despliegue vía Ollama. No obstante, el repositorio registra 0 descargas y 0 likes en el momento de la consulta, y el autor publica explícitamente hipótesis falsadas y rechaza cualquier claim de "IA" o "AGI".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Recurrente pura WKV-7 DPLR (linaje RWKV), estado matricial fijo, sin atención softmax ni KV-cache |
| Parametros totales | 7.200.194.560 (aproximadamente 7,2B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (el autor indica memoria constante O(1) independiente de la longitud; no especifica ventana máxima) |
| Tipos de cuantizacion | GGUF; la model card menciona `Q4_K_M` como referencia de rendimiento y cuantización `Q14.18` en el núcleo entero del runtime `arkond` |
| Idiomas soportados | 17: en, ru, zh, de, fr, es, pt, it, pl, uk, ja, ko, ar, tr, hi, vi, he |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (tamaño del repo: 4,6 GB) |

## Arquitectura y entrenamiento

Arkon se basa en un 100% de dinámicas recurrentes WKV-7 DPLR (diagonal plus low-rank), del linaje de los modelos RWKV. El estado del modelo es una matriz de tamaño fijo (16,50 MiB según la model card) que se actualiza token a token, de modo que el consumo de memoria no crece con la longitud de la secuencia y no existe caché KV. El núcleo recurrente opera en aritmética entera Q14.18 con cero instrucciones en coma flotante, lo que según el autor garantiza resultados bit-exactos verificables por SHA-256 entre arquitecturas (x86_64, ARM64, CUDA, TPU).

Como complemento a la capacidad finita del estado matricial, el sistema incorpora órganos discretos de 0 B de VRAM: `Alphabet-ROSA 256` para recuperación literal e identificadores (con KL = 0,0 según el autor), `HDC/VSA` de 16.384 bits para memoria asociativa, y `ARKENGTB`. También incluye módulos de habilidad en forma cerrada vía identidad de Woodbury (`.arkplug`, de aproximadamente 24 MiB), que permiten añadir dominios sin entrenamiento por gradiente (338 ms en 1 núcleo de CPU o 2,08 s en TPU según la model card), con intercambio por `mmap` en torno a 1 µs. El estado se puede bifurcar y revertir transaccionalmente (`SAVEPOINT`, clonación de 16,50 MiB en 154 µs).

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. La model card tampoco detalla el proceso de entrenamiento del modelo base.

## Capacidades

- Generación de texto conversacional (pipeline `text-generation`, etiqueta `conversational`).
- Razonamiento de siguiente token mediante distribuciones de probabilidad calculadas por ecuaciones de estado matricial de tamaño fijo.
- Soporte multilingüe en 17 idiomas (en, ru, zh, de, fr, es, pt, it, pl, uk, ja, ko, ar, tr, hi, vi, he).
- Recuperación literal de largo alcance e identificadores mediante `Alphabet-ROSA 256` (15–38 µs, KL = 0,0 según el autor) y memoria asociativa `HDC/VSA` de 16.384 bits (1,6 µs).
- Memoria constante O(1): el coste por token no degrada con la longitud del contexto (el autor afirma 35–36 tok/s para el 7,2B Q4_K_M en Tesla T4, igual en el token 100 que en el 1.000.000+).
- Módulos de habilidad de dominio en forma cerrada (`.arkplug`) con intercambio en caliente por `mmap`.
- Bifurcación de estado y rollback transaccional (`SAVEPOINT`, `.arkdb`).
- Parada de seguridad por reflejo hardware (`STOP`) mediante ROM subcortical de 11,16 KiB (`ARKROM01`), con latencia de 1 tick (36–107 µs) incluso si la corteza está congelada.
- Verificación determinista bit-exacta (`arkond --self-test`, SHA-256, 0 bits divergentes de 16.777.216 según el autor).
- No se menciona soporte explícito de tool calling, function calling, agentes multi-paso, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Procesamiento de flujos de texto sin límite de longitud: el modelo mantiene 16,50 MiB de estado constante independientemente de la longitud, lo que permite procesar streams continuos (logs, transcripciones, telemetría) sin agotar VRAM ni degradar el throughput por crecimiento de KV-cache.
- Despliegue en hardware con memoria muy limitada: con un runtime nativo de aproximadamente 650 KiB (`arkond`, Rust + C11 sin crates externos) y pesos GGUF de 4,6 GB, es adecuado para entornos edge o dispositivos con poca RAM donde un transformer 7B con contexto largo resultaría inviable.
- Recuperación exacta de identificadores y literales en documentos largos: los órganos `Alphabet-ROSA 256` y `HDC/VSA` permiten localizar cadenas exactas (IDs, hashes, referencias) sin escanear una caché KV, útil en extracción de datos estructurados y auditoría de documentos.
- Aplicaciones que requieren reproducibilidad bit-exacta: el núcleo entero Q14.18 y la verificación SHA-256 entre ISA permiten resultados idénticos en x86_64, ARM64, GPU y TPU, relevante en entornos regulados, auditoría o pipelines de validación deterministas.
- Personalización de dominio sin GPU: los módulos `.arkplug` de forma cerrada (Woodbury) permiten añadir una habilidad de dominio de 24 MiB en 338 ms en una CPU de un núcleo, sin retropropagación, lo que facilita adaptaciones rápidas en producción.
- Experimentación con bifurcación de estado: la clonación y rollback de estado en 154 µs permite explorar múltiples ramas de generación o deshacer tokens (`Sherman-Morrison un-read`, 8,88 ms) en aplicaciones de búsqueda o simulación conversacional.
- Atención al cliente multi-turno con contexto extenso: el modelo conversacional puede mantener diálogos largos con memoria fija, aunque la ausencia de datos de benchmarks y de ventana de contexto declarada limita su uso en producción sin evaluación previa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye métricas de MMLU, HumanEval, GSM8K ni similares. Únicamente se citan cifras internas del autor: 35–36 tok/s para el 7,2B Q4_K_M en Tesla T4, latencias de órganos auxiliares (15–38 µs para ROSA 256, 1,6 µs para VSA), tiempos de intercambio de módulos (338 ms en CPU, 2,08 s en TPU) y verificación bit-exacta (0 bits divergentes de 16.777.216).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. El repo GGUF ocupa 4,6 GB, lo que sugiere que la cuantización Q4_K_M ronda ese tamaño en disco y en memoria; el estado recurrente añade 16,50 MiB constantes.
- GPU recomendadas: el autor cita Tesla T4 como referencia de rendimiento (35–36 tok/s con Q4_K_M). No se especifican otras GPU.
- Cabe en GPU consumer: no confirmado explícitamente, pero un GGUF de 4,6 GB es compatible en principio con GPU consumer de 8 GB o más; no hay datos del autor que lo confirmen.
- Opciones de despliegue: Ollama (`ollama run a-rk-on/arkon`), runtime nativo `arkond` (`cargo install arkond`, Rust + C11), motor Python (`pip install arkond`, `pip install a-rk-on-engine`, `pip install pyarkon`) y JAX Pallas para TPU.
- Latencia y throughput: 35–36 tok/s para 7,2B Q4_K_M en Tesla T4 según el autor; latencia de decodificación constante O(1) respecto a la longitud de contexto.
- Verificación: `arkond --self-test` ejecuta comprobación SHA-256 en menos de 0,1 ms.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Memoria por contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Arkon (a-rk-0n) | 7,2B | No disponible (O(1) en memoria) | 16,50 MiB constantes, 0 B KV-cache | Apache-2.0 | GGUF en Hugging Face, Ollama, `arkond` |
| Transformer 7B–8B (Softmax GQA) | 7B–8B | Variable según implementación | Lineal O(n): ~256 MiB a 4K, ~4 GiB a 64K, ~64 GiB a 1M (BF16) | Variable | Amplia |
| Híbrido SSM + Attention 7B–9B (Mamba-2 + GQA) | 7B–9B | Variable | Lineal O(n) en capas de atención retenidas: ~64 MiB a 4K, ~1 GiB a 64K, ~16 GiB a 1M | Variable | Amplia |
| RWKV (linaje base de Arkon) | Variable | Variable | O(1) en estado recurrente | Variable | Amplia |

La comparativa se basa en la tabla incluida en la propia model card del autor; no se dispone de benchmarks independientes que permitan comparar calidad de generación con los modelos alternativos.

## Limitaciones y advertencias

- Capacidad finita del estado: el autor reconoce que el estado matricial de 16,50 MiB tiene una capacidad Shannon finita para ruido aleatorio, que se compensa parcialmente con órganos discretos (`ROSA 256`, `VSA`, `ARKENGTB`); la recuperación de información arbitraria no literal puede degradarse.
- Sin benchmarks públicos: no hay resultados de MMLU, HumanEval, GSM8K ni evaluaciones independientes; el rendimiento en tareas de razonamiento, código o matemáticas no está verificado.
- Longitud de contexto no declarada: aunque la memoria es constante, no se especifica la ventana máxima efectiva ni la calidad de recuperación a larga distancia más allá de las afirmaciones del autor.
- Repositorio sin tracción: 0 descargas y 0 likes en Hugging Face en el momento de la consulta; no hay evidencia de uso en producción ni de validación por la comunidad.
- Claims no verificados por terceros: las cifras de bit-exactitud, latencias y capacidades de recuperación provienen únicamente de la model card del autor.
- Hipótesis falsadas publicadas: el autor documenta que la alineación Procrustes ortogonal entre capas intermedias (L13..L24) degradó la precisión (86,86% a 86,38%) y fue excluida; otras hipótesis rechazadas no se detallan en la información disponible.
- Restricciones de licencia: Apache-2.0 permite uso comercial con atribución y sin garantías; el autor no impone restricciones adicionales conocidas.
- Caveat de producción: el modelo se autodefine como motor estadístico sin agencia ni consciencia; no debe presentarse como "IA" o "AGI" según el propio autor, y su idoneidad para tareas críticas requiere evaluación propia.
- Idiomas: 17 idiomas declarados, pero sin datos de calidad por idioma; el español está incluido en la lista.

## Enlaces

- Hugging Face (repo principal): https://huggingface.co/a-rk-0n/arkon
- Hugging Face (espejo): https://huggingface.co/a-rk-on/arkon
- Sitio oficial: https://a-rk-on.github.io
- Espejo GitLab Pages: https://a-rk-on.gitlab.io
- Espejo `0·n`: https://a-rk-0n.github.io
- GitHub: https://github.com/a-rk-on/arkon
- GitLab: https://gitlab.com/a-rk-on/arkon
- GitHub (espejo): https://github.com/a-rk-0n/arkon
- ORCID del autor: https://orcid.org/0009-0004-8539-6661
