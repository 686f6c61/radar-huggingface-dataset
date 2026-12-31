# Asystemoffields/gemma-4-26B-A4B-it-StrataMoE

## Resumen

`Asystemoffields/gemma-4-26B-A4B-it-StrataMoE` es un paquete de pesos cuantizados y optimizados para disco desarrollado por el usuario Asystemoffields, derivado del modelo oficial `google/gemma-4-26B-A4B-it` de Google DeepMind. No se trata de un modelo entrenado desde cero, sino de una redistribución en formato GGUF con una capa de indexación propietaria denominada StrataMoE, pensada para ejecutar un MoE disperso de 26B parámetros (128 expertos enrutados, top-8 activos, ~3.8B parámetros activos) en equipos con 8 GB de RAM y sin GPU dedicada.

El problema que aborda es el thrashing de la página de caché del sistema operativo al hacer `mmap` de un GGUF de ~14.4 GB en máquinas de memoria limitada, que degrada el rendimiento a 1–2 tok/s o congela el escritorio. La solución propuesta descompone cada peso experto `Q4_0` en tres planos de bits progresivos (2b base, +1b, +1b hasta reconstruir el `Q4_0` exacto) sobre bloques NVMe alineados a 4 KiB, con cliques de co-activación `CLIQ0001` y lectura mediante `io_uring` + `O_DIRECT` para evitar contaminar la caché del sistema.

Es relevante ahora porque demuestra una vía práctica de inferencia de un MoE de 26B en hardware de consumo extremo (Ryzen 5 7530U + 8 GiB LPDDR4X + NVMe Gen3) con cifras declaradas de 7.66 tok/s en decodificación y reconstrucción sin pérdida del `Q4_0` original. El repositorio ocupa 14.5 GB y no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (Gemma 4), 30 capas, 128 expertos enrutados, top-8 activos + MLP compartido en paralelo |
| Parametros totales | 26B |
| Parametros activos | 3.8B |
| Longitud de contexto | 262.144 tokens (256K) segun la model card; las guias de ejecucion usan 4.096–8.192 tokens |
| Tipos de cuantizacion | Q4_0 (QAT oficial de Google) reconstruido sin perdida mediante planos de bits 2b + 1b + 1b (MSB-Q4_0) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF v3 (`gemma-4-26B_q4_0-it.spine.gguf`, 1.593 GB) + fichero `.v2.stmoe` propietario (12.866 GB) |
| Vocabulario | 262K tokens |
| Tamano total del repo | 14.5 GB (14,46 GB segun la model card) |
| Libreria / runtime | llama.cpp parcheado con `CPU_STRATAMOE` (StrataMoE) |
| Modelo base | google/gemma-4-26B-A4B-it (QAT `Q4_0`) |

## Arquitectura y entrenamiento

El modelo subyacente, `gemma-4-26B-A4B-it`, es un transformer Mixture-of-Experts de Google DeepMind con 26B parámetros totales y 3.8B activos por token. Consta de 30 capas, 128 expertos enrutados con top-8 activación y un MLP compartido en paralelo, con un vocabulario de 262K tokens y ventana de contexto de 256K. La variante `-it` implica ajuste para instrucciones y conversación. No se dispone de datos sobre el número de tokens de entrenamiento, composición del dataset ni uso de RLHF/DPO; esos detalles corresponden a la publicación oficial de Google, no a esta ficha.

La innovación técnica de este repositorio no está en el entrenamiento sino en la capa de almacenamiento e inferencia: StrataMoE descompone cada peso experto `Q4_0` (nibble `[b3 b2 b1 b0]`) en tres planos progresivos sobre bloques NVMe de 4 KiB, sin duplicación en disco (0,0% de sobrecoste). El plano `Base(2b)` almacena la escala FP16 y los bits `b3`/`b2` (10 B por bloque) y se cachea en Pool A; `P1(1b)` añade `b1` (4 B) en Pool B; `P0(1b)` añade `b0` (4 B) y reconstruye el `Q4_0` exacto con error máximo inferior a 1e-6. La lectura usa `io_uring` + `O_DIRECT` para no ensuciar la caché de página, se apoya en un `BitplaneCache` dual-pool "suffix-first" con un gobernador elástico de memoria del sistema, y en `BitAudit`, un mecanismo de verificación de margen de logits que revierte automáticamente a precisión completa ante tokens ambiguos. Las cliques `CLIQ0001` colocan en NVMe contigüo los expertos que co-activan con frecuencia.

Los pesos no expertos (cabecera GGUF, tokenizer, embeddings, atención, normas, MLPs compartidos y routers, 598 tensores) son copias byte a byte del GGUF `Q4_0` QAT oficial de Google. Los tensores de expertos enrutados (`blk.*.ffn_*_exps.weight`) se eliminan del `.spine.gguf` y viven exclusivamente en el `.v2.stmoe`.

## Capacidades

- Generación de texto conversacional para modelos ajustados a instrucciones (`-it`).
- Generación de código, con soporte explícito en las pruebas publicadas del autor (generación de 2.311 tokens de código en una interfaz web).
- Razonamiento y matemáticas derivados del modelo base, aunque no hay evaluación desglosada por tarea en la información disponible.
- Modo de razonamiento desactivable mediante el flag `--reasoning off` en `stratamoe serve`.
- Integración con `llama.cpp` parcheado, con API compatible con OpenAI y UI de chat web incorporada en `stratamoe serve`.
- Decodificación especulativa por n-gramas (`ngram-simple`, `m=6`) combinada con `bitaudit`, declarada como token-idéntica al modo `exact`.
- Prompt processing y decodificación en CPU pura (AVX2) sobre Linux con `io_uring`.
- Idiomas: únicamente inglés según los metadatos del repositorio.

## Casos de uso

- Asistente de código en portátiles de 8 GB sin GPU: ejecutar `stratamoe run --preset bitaudit --ctx 8192` permite completar código en local manteniendo el escritorio operativo, con reconstrucción `Q4_0` certificada por margen y rollbacks del 2,2–4,9%.
- Generación de código conversacional en UI web local: `stratamoe serve` expone una API compatible con OpenAI y un chat en la dirección `127.0.0.1:8080`; el autor documenta una generación de un editor HTML funcional de 2.311 tokens a 4,66–5,38 tok/s con swap plano.
- Experimentación con inferencia MoE de 26B en hardware de gama baja: útil para investigadores que quieran medir el impacto de cacheado por planos de bits, cliques de co-activación o lectura `O_DIRECT` sin requerir un servidor con GPU.
- Evaluación de mecanismos de fidelidad en cuantización: `BitAudit` permite caracterizar la pérdida de calidad frente a `exact` y sirve como banco de pruebas para estudiar decodificación sin pérdida en MoE.
- Pipelines de CI/CD offline para generación de documentación o tests unitarios en runners Linux sin GPU, donde el límite de 8 GB de RAM es habitual.
- Laboratorio de docencia y formación: permite demostrar los conceptos de MoE, cuantización Q4_0 y paginación de memoria del sistema en un portátil estándar, con una única dependencia (StrataMoE compilado en unos 2 minutos).

## Benchmarks y rendimiento

Las cifras provienen de pruebas del autor en un Dell Inspiron 14 7435 2-in-1 (AMD Ryzen 5 7530U, 6c/12t Zen 3 AVX2, 8 GiB LPDDR4X con 7,03 GiB usables, sin GPU dedicada, NVMe KIOXIA BG5 Gen3 x4 sin DRAM, Linux). No son comparativas frente a otros modelos.

| Modo / carga de trabajo | Prompt (pp) | Decode (tg) | Lectura NVMe/tok | Fidelidad | Seguridad de RAM |
|---|---:|---:|---:|---|---|
| StrataMoE `adaptive` (`llama-bench`, `tg64`) | 17,73 t/s | 7,66 t/s | 107,4 MiB | 0 expertos omitidos (media 2,5–3,0b) | 0 OOM, 0 MiB de caché de página |
| StrataMoE `bitaudit` + `ngram-simple` (`m=6`) en codificación | — | 7,1–7,3 t/s | — | 100% idéntico en tokens a `exact` | 0 MiB de RAM extra para el drafter |
| StrataMoE `bitaudit` (`M=1`) en codificación | — | 6,5 t/s | ~115 MiB | Sin pérdida certificada por margen (2,2–4,9% de rollbacks) | `GovShrinks=0` |
| StrataMoE `exact` (4-bit sin pérdida) | 17,7 t/s | ~5,4 t/s | — | 100% bit-exacto respecto a `Q4_0` | 0 MiB de caché de página |
| Chat web en vivo (`stratamoe serve`, 2.311 tokens generados) | — | 4,66–5,38 t/s | — | Editor HTML completo en una sola respuesta | Swap plano, sin lag de escritorio |

No se han publicado resultados de benchmarks en la información disponible para MMLU, HumanEval, GSM8K ni otros conjuntos estándar del modelo base.

## Requisitos de hardware

- Memoria principal: el objetivo declarado es un portátil con 8 GB de RAM (7,03 GiB usables), con `--reserve 900` MiB para el sistema operativo.
- GPU: no requerida; las pruebas documentadas se hicieron sin GPU dedicada. No hay datos sobre inferencia con GPU.
- Memoria de video estimada: no disponible.
- Almacenamiento: NVMe Gen3 x4 recomendado; la lectura es de ~107–115 MiB por token en los modos medidos. El paquete completo ocupa 14,5 GB en disco.
- Sistema operativo: Linux x86_64 con AVX2 (el runtime usa `io_uring` y `O_DIRECT`).
- Opciones de despliegue: únicamente StrataMoE, que compila un `llama.cpp` parcheado con `CPU_STRATAMOE`. Un `llama.cpp` estándar no puede cargar el `.spine.gguf` porque los expertos enrutados residen en el `.v2.stmoe`.
- Latencia y rendimiento estimados: 17,73 t/s de prompt processing y 7,66 t/s de decodificación en modo `adaptive`; ~5,4 t/s en modo `exact`; 4,66–5,38 t/s en el chat web en vivo.
- Equipos con 16 GB o más: el autor indica que con `--cache auto` los Pools A y B se expanden automáticamente, aunque el texto de la model card queda truncado en ese punto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Asystemoffields/gemma-4-26B-A4B-it-StrataMoE` | 26B totales / 3,8B activos | 256K | 7,66 t/s decode en CPU de 8 GB (solo autor) | Apache-2.0 | 0 descargas, 0 likes |
| `google/gemma-4-26B-A4B-it` (original, sin cuantizar) | 26B / 3,8B activos | 256K | No disponible en esta ficha | No disponible en esta ficha | Modelo oficial de referencia |
| `google/gemma-4-26B-A4B-it-qat-q4_0-gguf` (QAT Q4_0 oficial) | 26B / 3,8B activos | 256K | El autor reporta ~1–2 t/s en 8 GB por thrashing de `mmap` | Apache-2.0 (segun esta model card) | GGUF oficial de Google |
| Alternativas GGUF de terceros para Gemma 4 26B-A4B-it | No disponible | No disponible | No disponible | No disponible | No identificadas en la informacion disponible |

La comparativa se limita a las tres variantes del mismo modelo porque la información proporcionada no identifica otros MoE de tamaño equivalente con datos medidos.

## Limitaciones y advertencias

- Repositorio sin tracción: 0 descargas y 0 likes en la última actualización, con una ventana de creación y actualización de minutos; no hay evidencia de validación independiente de las cifras.
- Dependencia de un runtime modificado: el modelo no es utilizable con `llama.cpp` estándar, Ollama, vLLM ni TGI; requiere el fork `asystemoffields/stratamoe` y Linux x86_64 con AVX2.
- Solo inglés: el campo `language` declara únicamente `en`; el rendimiento en castellano no está verificado y cabe esperar degradación.
- Licencia: la model card declara Apache-2.0 para este repositorio, pero la licencia y condiciones de uso comercial del modelo base `google/gemma-4-26B-A4B-it` no figuran en la información proporcionada; conviene verificarlas antes de producción.
- Riesgo de alucinación: propio de modelos de 26B ajustados a instrucciones; no hay evaluación publicada de veracidad ni de tasas de alucinación.
- Fidelidad no idéntica a la del modelo original: los modos `adaptive` usan 2,5–3,0 bits de precisión media por peso, y `bitaudit` revierte al 2,2–4,9% de tokens; la igualdad bit-exacta con `Q4_0` solo se garantiza en modo `exact` (o `bitaudit` con rollback).
- Contexto efectivo: aunque el modelo soporta 256K, los ejemplos de ejecución usan 4.096–8.192 tokens; con 8 GB de RAM, contextos largos no están verificados y probablemente excedan la memoria disponible.
- Estado del texto de la model card: la sección final sobre `--cache auto` para portátiles de 16 GB aparece truncada, por lo que no se puede confirmar el comportamiento en esos equipos.
- Fecha del repositorio: los metadatos indican creación y actualización el 2026-12-31, lo que sugiere un artefacto muy reciente y sin historial de mantenimiento.

## Enlaces

- Hugging Face: https://huggingface.co/Asystemoffields/gemma-4-26B-A4B-it-StrataMoE
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Pesos fuente QAT Q4_0 oficiales: https://huggingface.co/google/gemma-4-26B-A4B-it-qat-q4_0-gguf
- Repositorio y código fuente del runtime: https://github.com/asystemoffields/stratamoe
