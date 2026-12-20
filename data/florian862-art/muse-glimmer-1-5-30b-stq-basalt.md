# florian862-art/Muse-Glimmer-1.5-30B-STQ-Basalt

## Resumen

Muse-Glimmer-1.5-30B-STQ-Basalt es una cuantización de tipo STQ (Structured Trellis Quantization) en formato PAIR1 del modelo multimodal denso Muse-Glimmer-1.5-30B de Meta, publicada por el usuario florian862-art. El modelo original es un transformer denso de 30.000 millones de parámetros con capacidades de visión y lenguaje (pipeline image-text-to-text), y esta versión cuantizada lo comprime para que quepa en GPUs de consumo de 12 GB y 16 GB de VRAM, manteniendo el codificador visual ViT-G/14 y el borrador especulativo DFlash-2 del modelo base.

La relevancia de esta ficha radica en que demuestra una técnica de compresión alternativa a las cuantizaciones escalares o por bloques habituales (NVFP4, Q4_K, IQ4). Según la model card, el esquema STQ PAIR1 emplea codificación trellis estructurada sobre teselas de pesos rotadas con Hadamard y asignación adaptativa de bits por capa, lo que permite reducir el uso de VRAM sin degradar tanto la fidelidad respecto a BF16. El autor reporta que la variante de 3,50 bits por peso (atención a 4,00) ocupa 11,93 GiB en la parte de texto y reduce la KLD frente a BF16 en un 28,2 % respecto a la referencia NVFP4 oficial.

El modelo se distribuye bajo licencia Apache 2.0, con pesos en el formato propio de la librería Basalt, y requiere una versión de Basalt posterior a v0.10.0 (commit 386cf02cf) para cargar los kernels CUDA de STQ PAIR1 para museglimmer.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal (52 capas densas, 260 proyecciones de atención y MLP SwiGLU) con codificador visual ViT-G/14 y borrador especulativo DFlash-2 |
| Parametros totales | 30B (modelo base Muse-Glimmer-1.5-30B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 128K (con caché KV INT8 según la model card) |
| Tipos de cuantizacion | STQ PAIR1 con cuatro niveles: 3,50bpw-Attn4,00 (11,93 GiB texto), 3,00bpw-Attn3,50 (10,47 GiB texto), 2,50bpw-Attn3,00 (9,00 GiB texto) y 2,00bpw-Attn2,50 (7,54 GiB texto) |
| Idiomas soportados | Inglés, alemán y multilingüe |
| Licencia | Apache 2.0 |
| Formato de pesos | Formato de la librería Basalt (STQ Trellis PAIR1); no se indica compatibilidad con GGUF ni safetensors estándar |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de 30B parámetros con 52 capas de transformer que contienen 260 proyecciones (atención y MLP SwiGLU). Esta versión cuantizada no ha sido reentrenada: los pesos se derivan directamente de los pesos BF16 puros de meta-models/Muse-Glimmer-1.5-30B mediante un pipeline de calibración STQ y asignación adaptativa de bits por capa. Se preservan sin modificar los embeddings y la cabeza de salida en NVFP4 (1,41 GiB), las normas centradas en BF16, el codificador visual ViT-G/14 (1,61 GiB, cargado solo con la opción --vision) y el borrador especulativo DFlash-2 (1,74 GiB, activado con --spec 16).

La innovación técnica principal es el esquema STQ PAIR1: en lugar de redondear cada peso de forma independiente como hacen los cuantizadores escalares o por bloques, aplica codificación trellis estructurada sobre teselas de pesos rotadas con transformada de Hadamard, combinada con asignación adaptativa de bits por capa. El autor lo compara con la diferencia entre AV1 y MPEG-2 en vídeo: la asignación adaptativa de bits conserva la fidelidad donde más importa en vez de gastar bits de forma uniforme. No se dispone de información sobre el dataset de entrenamiento del modelo base ni sobre si hubo fases de RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento multimodal (entrada de imagen y texto, salida de texto).
- Comprensión de imágenes mediante el codificador visual ViT-G/14.
- Decodificación especulativa con el borrador DFlash-2 para acelerar la generación.
- Soporte multilingüe, con inglés y alemán explícitamente listados.
- Capacidad de ejecución en una sola GPU de 12 GB o 16 GB según el nivel de cuantización elegido.
- No se documenta en la información disponible soporte de tool calling, function calling, modo de razonamiento extendido ni capacidades de audio.

## Casos de uso

- Inferencia multimodal en estaciones de trabajo con GPU de consumo: el nivel 3,00bpw-Attn3,50 cabe completo en una GPU de 16 GB (DFlash-2, visión y caché KV INT8 de 128K incluidos), lo que permite desplegar un modelo de 30B con visión en hardware de gama alta de consumo sin recurrir a servidores.
- Análisis de documentos e imágenes en local: el codificador ViT-G/14 preservado bit a bit permite tareas de image-text-to-text en entornos con requisitos de privacidad, ejecutando el modelo en una única GPU de 16 GB.
- Evaluación de técnicas de cuantización: investigadores que comparan STQ PAIR1 frente a NVFP4 o cuantizaciones GGUF pueden usar los cuatro niveles publicados para medir el compromiso entre VRAM, KLD frente a BF16 y velocidad de decodificación.
- Prototipado de asistentes multilingües inglés-alemán: los idiomas soportados y la ventana de 128K permiten conversaciones multi-turno con contexto largo en aplicaciones de soporte o traducción asistida.
- Despliegue con decodificación especulativa: en GPUs de 24 GB o configuraciones de 2×16 GB se puede activar DFlash-2 (--spec 16) para acelerar la generación, según los benchmarks del autor con incrementos de hasta el 43 % frente a NVFP4 en configuración dividida.
- Integración en pipelines de la librería Basalt: al requerir Basalt main (commit 386cf02cf), encaja en proyectos que ya usan el motor Basalt con soporte de kernels CUDA y AVX2 para STQ.

## Benchmarks y rendimiento

La model card reporta métricas de fidelidad y velocidad relativas a la referencia NVFP4 oficial, no benchmarks estándar como MMLU o HumanEval:

| Metrica | Resultado reportado |
|---|---|
| KLD frente a BF16 (3,50bpw-Attn4,00) | −28,2 % respecto a NVFP4 |
| Top-1 (3,50bpw-Attn4,00) | 94,27 % |
| Dominios evaluados | 6/6 dominios con mejora |
| VRAM texto (3,50bpw-Attn4,00) | 11,93 GiB (−2,66 GiB frente a NVFP4) |
| Velocidad --spec 0 (3,00bpw, 1×16 GB) | +18 % frente a NVFP4 en 2×16 GB Split |
| Velocidad --spec 16 (3,00bpw) | +3 % a +43 % frente a NVFP4 en 2×16 GB Split |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para la parte de texto: 11,93 GiB (3,50bpw-Attn4,00), 10,47 GiB (3,00bpw-Attn3,50), 9,00 GiB (2,50bpw-Attn3,00) y 7,54 GiB (2,00bpw-Attn2,50).
- Componentes adicionales: embeddings y cabeza NVFP4 1,41 GiB; ViT-G/14 1,61 GiB (solo con --vision); DFlash-2 1,74 GiB (solo con --spec 16).
- GPU recomendadas: el autor menciona NVIDIA Blackwell (SM_120) para los benchmarks de velocidad; los niveles están diseñados para GPUs de 12 GB, 16 GB y 24 GB.
- Configuraciones soportadas: una sola GPU de 16 GB (todos los componentes con 3,00bpw), una sola GPU de 12 GB (2,00bpw-Attn2,50 con DFlash-2, visión y KV de 128K), o 24 GB / 2×16 GB para 3,50bpw con DFlash-2.
- Opciones de despliegue: librería Basalt (main, commit 386cf02cf o posterior); no se indica soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no se publican valores absolutos de tokens por segundo; solo mejoras relativas frente a NVFP4 (+18 % en --spec 0, +3 % a +43 % en --spec 16 con 3,00bpw).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-STQ-Basalt (esta ficha) | 30B denso | 128K | STQ PAIR1 (2,00 a 3,50 bpw) | Apache 2.0 | Hugging Face, requiere Basalt main |
| Muse-Glimmer-1.5-30B (base, Meta) | 30B denso | No disponible | BF16 / NVFP4 | Apache 2.0 | Hugging Face |
| Referencia NVFP4 oficial | 30B denso | No disponible | NVFP4 | Apache 2.0 | Hugging Face |

No se dispone de información sobre otros modelos comparables de la misma categoría en la documentación proporcionada.

## Limitaciones y advertencias

- La cuantización introduce pérdida de fidelidad frente a BF16; el propio autor reporta un Top-1 de 94,27 % en el nivel de mayor calidad (3,50bpw), lo que implica un 5,73 % de divergencia en la predicción de tokens.
- Los niveles de 2,00bpw y 2,50bpw, orientados a GPUs de 12 GB, reducen aún más la precisión; no se publican métricas de KLD para esos niveles.
- Requiere una versión específica de Basalt (main, commit 386cf02cf, posterior a v0.10.0); no es compatible con otros motores de inferencia habituales.
- El formato de pesos es propietario de la librería Basalt, lo que limita la portabilidad frente a GGUF o safetensors.
- Los idiomas documentados son inglés, alemán y multilingüe sin detalle; el rendimiento en otros idiomas no está verificado.
- Riesgo de alucinación inherente a los modelos de lenguaje de 30B; no se documentan evaluaciones de seguridad ni de sesgos.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base de Meta.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validación comunitaria del rendimiento reportado.
- Los benchmarks de velocidad se midieron en hardware Blackwell (SM_120); el rendimiento en otras arquitecturas de GPU no está documentado.

## Enlaces

- Hugging Face: https://huggingface.co/florian862-art/Muse-Glimmer-1.5-30B-STQ-Basalt
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Repositorio Basalt: https://github.com/jesdga95/basalt
- PR #3637 (soporte STQ PAIR1 para museglimmer): https://github.com/jesdga95/basalt/pull/3637
- Commit requerido: https://github.com/jesdga95/basalt/commit/386cf02cf
- PR #1793: https://github.com/jesdga95/basalt/pull/1793
- PR #1887: https://github.com/jesdga95/basalt/pull/1887
- PR #2215: https://github.com/jesdga95/basalt/pull/2215
- PR #2422: https://github.com/jesdga95/basalt/pull/2422
- Contribuciones del autor en Basalt: https://github.com/jesdga95/basalt/pulls?q=is%3Apr+is%3Amerged+author%3Aflorian862-art
- Perfil del autor: https://huggingface.co/florian862-art
- Licencia: https://huggingface.co/florian862-art/Muse-Glimmer-1.5-30B-STQ-Basalt/blob/main/LICENSE
- Ko-fi del autor: https://ko-fi.com/florian862art
