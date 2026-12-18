# a-rk-on/arkon

## Resumen

Arkon (`Ark-On` / `a-rk-on`, versión `v1.0.7`) es un proyecto de código abierto que combina un motor de inferencia recurrente de memoria fija escrito en Rust y C11 con aritmética de punto fijo `Q14.18` (sin operaciones en coma flotante en `x86_64` y `ARM64`) y una familia de modelos cuantizados en formato GGUF derivados de `BlinkDL/rwkv7-g1`. El repositorio de Hugging Face distribuye los pesos en GGUF con 7.200.194.560 parámetros totales y un tamaño de repo de 14,2 GB, bajo licencia Apache-2.0.

El modelo base es RWKV-7, una arquitectura recurrente (no transformer) que sustituye el mecanismo de atención por una actualización de estado lineal con matrices DPLR (*Diagonal Plus Low-Rank*), lo que permite inferencia con coste de memoria constante respecto a la longitud de secuencia (`0 B/tok` de KV-cache según el autor). Sobre esa base, Arkon añade cuantización de punto fijo, un motor de streaming por capas para ejecutar el modelo de 7,2B en menos de 2 GiB de VRAM, y una capa de memoria direccionable y reversible denominada *Arkon Memory Ark*.

La relevancia del proyecto reside en su enfoque de ingeniería de sistemas: inferencia local con huella de memoria muy reducida, portabilidad a TPU mediante Pallas y Mojo, y una cadena de herramientas de auditoría (`OMRI`) para inspeccionar capas y caché en vivo. Conviene señalar que las publicaciones asociadas son preprints autodepositados en Zenodo, no revisados por pares, y que el autor no reporta resultados de benchmarks estándar de lenguaje en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Recurrente RWKV-7 (base `BlinkDL/rwkv7-g1`), con matrices DPLR y estado de memoria fija |
| Parametros totales | 7.200.194.560 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF; cuantizacion de punto fijo `Q14.18`; se mencionan esquemas de `2.0 bpw` con `RHT+Trellis` y `nf4_fp16` en el ecosistema OMRI |
| Idiomas soportados | en, ru, zh, de, fr, es, pt, it, pl, uk, ja, ko, ar, tr, hi, vi, he |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (libreria `gguf`; repo de 14,2 GB) |

## Arquitectura y entrenamiento

La arquitectura subyacente es RWKV-7, un modelo recurrente con actualización de estado mediante matrices DPLR que sustituye la atención cuadrática por una recurrencia lineal. Esto implica que el coste de memoria durante la generación no crece con la longitud de la secuencia, a diferencia de un transformer con KV-cache. El proyecto Arkon no entrena el modelo base: parte de `BlinkDL/rwkv7-g1` y lo cuantiza y adapta para su motor propio.

El componente diferencial es el motor `arkond`, implementado en Rust y C11 con aritmética de punto fijo `Q14.18` y verificación por `objdump` de ausencia de instrucciones en coma flotante en `x86_64` y `ARM64`. El autor documenta además un motor en Mojo 1.2 (SIMT/SIMD) y una implementación en JAX Mosaic Pallas para TPU con `D ∈ {64, 128}`. Sobre esta base se describen técnicas de streaming por capas para ejecutar los 7,2B en `<= 2,00 GiB` de VRAM, una adaptación `1-Pass Null-Space Woodbury` en `3,50 GiB`, cuantización `2.0 bpw` con `RHT+Trellis`, carga de embeddings sin RAM (`ARKEMB01 0-RAM pread`) y especulación `ROSA-256`. No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO, ya que el proyecto no entrena el modelo base.

## Capacidades

- Generación de texto conversacional (`pipeline_tag: text-generation`, etiqueta `conversational`).
- Soporte multilingüe declarado en 17 idiomas: inglés, ruso, chino, alemán, francés, español, portugués, italiano, polaco, ucraniano, japonés, coreano, árabe, turco, hindi, vietnamita y hebreo.
- Inferencia con memoria fija: el estado recurrente no crece con la longitud de la secuencia, lo que habilita contextos largos con huella de VRAM constante.
- Ejecución en punto fijo `Q14.18` sin coma flotante en CPU `x86_64` y `ARM64`, orientada a entornos con requisitos deterministas.
- Streaming por capas para modelos de 7,2B en menos de 2 GiB de VRAM.
- Memoria direccionable y reversible en cuatro niveles (`L0–L3`) con `crypto-shredding` mediante shards `ARKMEM02`, según la documentación del proyecto.
- Herramientas de auditoría `OMRI` para inspección de capas y de la caché en vivo (`past_key_values`), con informes HTML/SVG.
- No se documenta soporte de tool calling, function calling, visión, audio ni modo de razonamiento explícito con etiquetas think en la información disponible.

## Casos de uso

- Inferencia local en equipos con poca VRAM: el streaming por capas permite ejecutar el modelo de 7,2B en `<= 2,00 GiB` de VRAM, lo que lo hace viable en GPUs de gama media o en portátiles con memoria unificada.
- Despliegue en entornos sin coma flotante: el motor `arkond` en `Q14.18` evita operaciones float en `x86_64` y `ARM64`, útil en sistemas embebidos, plataformas con requisitos de determinismo numérico o auditorías de reproducibilidad bit a bit.
- Procesamiento de secuencias largas con memoria acotada: al ser recurrente, el coste de estado no crece con la longitud, adecuado para flujos de texto continuo o registro de eventos donde un transformer agotaría la KV-cache.
- Servicio multilingüe en 17 idiomas: cubre inglés, ruso, chino, español, alemán, francés, japonés, árabe, hindi y vietnamita, entre otros, para aplicaciones de traducción o atención al cliente en mercados diversos.
- Auditoría e investigación de modelos: el paquete `OMRI` permite inspeccionar capas y caché en vivo de modelos RWKV-7 y de otros modelos, con informes HTML/SVG y pruebas estadísticas (`McNemar`), orientado a equipos que estudian interpretabilidad.
- Ejecución en TPU: la implementación en JAX Mosaic Pallas con `D ∈ {64, 128}` permite desplegar el motor en aceleradores TPU para experimentación.
- Prototipado de cuantización extrema: los esquemas `2.0 bpw` con `RHT+Trellis` y la carga de embeddings sin RAM (`ARKEMB01 0-RAM pread`) sirven para investigar compresión agresiva de pesos con impacto controlado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

El autor menciona verificaciones internas: `5/5` gates binarios de CI en `PASS` sobre 4 modelos KV, y un `100,0%` de auditoría DPLR de RWKV-7 en una Tesla T4, según `benchmarks/results/omri_v1_0_6_t4_verification_report.json`. No se reportan cifras de MMLU, HumanEval, GSM8K ni perplejidad en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: el autor documenta streaming por capas del modelo de 7,2B en `<= 2,00 GiB` de VRAM y una adaptación `1-Pass Null-Space Woodbury` en `3,50 GiB`. Para cuantizaciones GGUF convencionales de un modelo de 7,2B, el requisito dependerá del nivel de cuantización elegido (no se detallan niveles concretos en la información disponible).
- GPU recomendadas: no se especifican modelos concretos más allá de la verificación en una Tesla T4.
- Cabe en GPU de consumo: sí, según el diseño de streaming por capas (`<= 2,00 GiB`), lo que lo sitúa al alcance de GPUs de gama media; no se detallan modelos concretos.
- Opciones de despliegue: el formato es GGUF, compatible con llama.cpp y Ollama; el proyecto distribuye además el motor propio `arkond` (crates.io y PyPI), y se mencionan implementaciones en Mojo y JAX Pallas para TPU. No se documenta compatibilidad con vLLM o TGI en la información disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Arquitectura | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Arkon (`a-rk-on/arkon`) | 7,2B | No disponible | Recurrente RWKV-7 | Apache-2.0 | GGUF en Hugging Face; motor `arkond` |
| BlinkDL/rwkv7-g1 (base) | No disponible | No disponible | Recurrente RWKV-7 | No disponible | Hugging Face |
| Modelos transformer de ~7B (referencia genérica) | ~7B | Variable | Transformer con atención | Variable | Amplia |

La comparación directa con alternativas concretas no está disponible en la información proporcionada. El único punto de referencia explícito es el modelo base `BlinkDL/rwkv7-g1`, del que Arkon deriva por cuantización y adaptación al motor propio. Frente a un transformer de tamaño similar, la diferencia estructural es el coste de memoria constante respecto a la longitud de secuencia, a cambio de una arquitectura menos extendida en el ecosistema de herramientas.

## Limitaciones y advertencias

- Las publicaciones asociadas (OMRI, OMRI-KV, Tri-Engine Architecture, Memory Ark, Streaming) son preprints autodepositados en Zenodo, sometidos a auditoría automática cruzada con 11 modelos, pero no revisados por pares en revista o conferencia académica.
- No hay resultados de benchmarks estándar de lenguaje publicados en la información disponible, por lo que la calidad del modelo en tareas de razonamiento, código o matemáticas no está verificada de forma independiente.
- El modelo es una cuantización de un modelo base de terceros; los sesgos y el riesgo de alucinación heredan del modelo `BlinkDL/rwkv7-g1`, sobre el que no se aportan datos.
- La longitud de contexto no está documentada, lo que dificulta planificar cargas de trabajo con ventanas largas.
- La licencia Apache-2.0 permite uso comercial, pero el proyecto incluye componentes con dependencias propias (`arkond`, `omri`) cuyas licencias deben verificarse por separado.
- El ecosistema RWKV-7 tiene menos soporte en herramientas de producción (servidores de inferencia, cuantización, fine-tuning) que los transformers equivalentes.
- El repositorio tiene 0 likes y 3570 descargas en el momento de la consulta, lo que indica una adopción limitada y poca validación comunitaria.
- Las afirmaciones sobre memoria reversible con `crypto-shredding` y memoria direccionable `L0–L3` provienen de la documentación del autor y no cuentan con validación independiente.

## Enlaces

- Hugging Face: https://huggingface.co/a-rk-on/arkon
- Modelo base: https://huggingface.co/BlinkDL/rwkv7-g1
- Web del proyecto: https://a-rk-on.github.io
- Mirror: https://a-rk-0n.github.io
- Repositorio GitHub: https://github.com/a-rk-on/arkon
- CI: https://github.com/a-rk-on/arkon/actions/workflows/ci.yml
- crates.io (`arkond`): https://crates.io/crates/arkond
- PyPI (`arkond`): https://pypi.org/project/arkond/
- DOI concepto Arkon: https://doi.org/10.5281/zenodo.25245857
- DOI versión Arkon v1.0.7: https://doi.org/10.5281/zenodo.25380558
- DOI concepto OMRI: https://doi.org/10.5281/zenodo.25320884
- DOI versión OMRI v1.0.7: https://doi.org/10.5281/zenodo.25330409
- Preprint OMRI (capas): https://doi.org/10.5281/zenodo.25321036
- Preprint OMRI-KV: https://doi.org/10.5281/zenodo.25321394
- Preprint Tri-Engine Architecture: https://doi.org/10.5281/zenodo.25367892
- Preprint Memory Ark & Epistemic Gate: https://doi.org/10.5281/zenodo.25373011
- Preprint Sub-2GiB Streaming & LookAtMyQuant: https://doi.org/10.5281/zenodo.25380821
- arXiv referenciado en tags: https://arxiv.org/abs/2503.14456
