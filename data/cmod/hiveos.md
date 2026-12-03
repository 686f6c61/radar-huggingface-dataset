# cmod/HiveOS

## Resumen

HiveOS es una colección de modelos de lenguaje distribuida como repositorio único en Hugging Face bajo el identificador `cmod/HiveOS`. No se trata de un modelo único, sino de un conjunto de seis variantes publicadas en carpetas independientes, todas derivadas de pesos BF16 originales de terceros (Google Gemma 4 y la familia Qwen 3.5/3.8 de Alibaba Cloud) y sometidas a un proceso de "decensurado" mediante una edición ARA de estilo Heretic con un término de preservación de texto, fusionada posteriormente en los pesos y cuantizada con llama.cpp.

El modelo base más destacado del conjunto, `molerat-27B`, deriva de Qwen3.8-27B y se ofrece en cortes Q4_K_XL y Q3_K_XL con soporte de visión. El dato de parámetros totales registrado en safetensors asciende a 26.090.566.656, coherente con la variante de 27B. La colección incluye además `bullfrog-26B` (Gemma 4 MoE con unos 4B activos), `zebrafish-9B`, `minnow-4B`, `baby-molerat-27B` y un corte de investigación `molerat-27B-research` que no ha sido decensurado.

La relevancia actual de esta colección reside en su enfoque práctico: empaquetar modelos decensurados en formato GGUF listos para ejecutarse en llama.cpp sobre hardware de consumo (tarjetas de 8, 16 y 24 GB), con cuantizaciones por tensor mezcladas y matrices de importancia. La licencia declarada es Apache 2.0, si bien el contenido se marca explícitamente como no apto para menores.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (variantes densas y MoE según el modelo); `bullfrog-26B` es MoE |
| Parámetros totales | 26.090.566.656 (dato safetensors); varía por carpeta: 27B (`molerat`), 26B (`bullfrog`), 9B (`zebrafish`), 4B (`minnow`) |
| Parámetros activos | ~4B en `bullfrog-26B` (MoE); no aplica en el resto |
| Longitud de contexto | No disponible (la model card indica "context not yet measured" para `baby-molerat-27B`) |
| Tipos de cuantización | Q4_K_XL, Q3_K_XL, Q5_0, Q8_0, cortes propios con error feedback y mezcla por tensor |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (librería `gguf`, compatible con llama.cpp) |

## Arquitectura y entrenamiento

La colección no entrena modelos desde cero: parte de los pesos BF16 originales de los modelos base (Qwen3.8-27B, Qwen3.5-9B, Qwen3.5-4B y Gemma 4 26B-A4B-it) y aplica una edición de tipo ARA (ablación de direcciones de rechazo) con un término de preservación de texto, al estilo de Heretic. Esa edición se fusiona en los pesos BF16 y después se convierte y cuantiza con llama.cpp. En los cortes de 27B se emplean mezclas por tensor e importance matrix de Unsloth, según créditos de la propia model card. Los proyectores de visión y los drafters se redistribuyen sin modificar.

La arquitectura subyacente es de transformer: densa en las variantes Qwen y MoE en `bullfrog-26B` (Gemma 4, con aproximadamente 4B de parámetros activos). `bullfrog-26B` incorpora además un drafter MTP (multi-token prediction) para decodificación especulativa. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO, ya que el proceso descrito es exclusivamente de edición y cuantización sobre pesos preexistentes.

## Capacidades

- Generación de texto conversacional multi-turno en formato GGUF.
- Razonamiento y código heredados de los modelos base Qwen 3.5/3.8 y Gemma 4.
- Capacidades de visión en varias variantes (`molerat-27B`, `bullfrog-26B`, `zebrafish-9B`, `minnow-4B`, con proyector incluido).
- Pipeline declarado `image-text-to-text`, lo que confirma entrada de imagen y texto.
- Comportamiento decensurado: escribe contenido adulto y violento cuando se le solicita (salvo `molerat-27B-research`, que es el modelo original sin decensurar).
- Compatibilidad con endpoints (`endpoints_compatible`) y con cualquier programa basado en llama.cpp.
- Decodificación especulativa mediante drafter MTP en `bullfrog-26B`.
- No se documentan de forma explícita tool calling, function calling ni modo thinking en la información disponible.

## Casos de uso

- Despliegue local en estación de trabajo con GPU de 24 GB: `molerat-27B` en Q4_K_XL cabe en una tarjeta de 24 GB según la model card, lo que permite ejecutar un modelo de 27B con visión sin infraestructura en la nube.
- Inferencia en tarjeta de 16 GB: `zebrafish-9B` en Q4_K_XL y `baby-molerat-27B` en Q3_K_XL están pensados para frames de 16 GB (RTX 5080, MacBook Air M4), útiles para prototipado rápido en portátil.
- Equipos con 8 GB de VRAM: `minnow-4B` en Q8_0 y `zebrafish-9B` en Q4_K_XL permiten ejecutar modelos con visión en GPUs de gama de entrada.
- Servidores Mac con memoria unificada: `bullfrog-26B` en Q5_0 está indicado para Mac con 32 GB o más, aprovechando el ancho de banda de memoria unificada para un MoE de ~4B activos.
- Investigación sobre alineación y rechazo: `molerat-27B-research` conserva el comportamiento original y sirve como referencia de control frente a las variantes decensuradas.
- Generación de contenido creativo sin restricciones de rechazo: las variantes decensuradas están orientadas a escritura adulta y violenta, un nicho que los modelos alineados rechazan.
- Integración en pipelines llama.cpp existentes: al ser GGUF estándar, cualquier herramienta compatible (llama.cpp, servidores con API compatible) puede cargarlos sin adaptadores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: unos 16 GB para `molerat-27B` en Q4_K_XL (cabe en 24 GB); `molerat-27B-research` ocupa 13.404 MiB; `baby-molerat-27B` en Q3_K_XL apunta a 16 GB; `bullfrog-26B` en Q5_0 a 24 GB o Mac de 32 GB+; `zebrafish-9B` a 8-16 GB; `minnow-4B` en Q8_0 a 8-16 GB.
- GPU recomendadas: RTX 5080 (16 GB) para `baby-molerat-27B`; tarjetas de 24 GB para `molerat-27B` y `bullfrog-26B`; MacBook Air M4 para `zebrafish-9B` y `minnow-4B`.
- Cabe en GPU de consumo: sí, en RTX 5080 (16 GB), GPUs de 8 GB (`minnow-4B`, `zebrafish-9B`) y Mac con memoria unificada.
- Opciones de despliegue: llama.cpp y cualquier programa basado en él; el repositorio declara compatibilidad con endpoints.
- Latencia y throughput: no disponibles; la model card indica que el ajuste de contexto y las mediciones están pendientes en varias variantes.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| HiveOS `molerat-27B` | 27B (26,09B safetensors) | No disponible | Apache 2.0 | GGUF en HF | Decensurado, visión, Q4_K_XL/Q3_K_XL |
| Qwen3.8-27B (base) | 27B | No disponible | Apache 2.0 | Pesos originales | Modelo alineado de referencia |
| HiveOS `bullfrog-26B` | 26B MoE (~4B activos) | No disponible | Apache 2.0 | GGUF en HF | Deriva de Gemma 4, drafter MTP |
| Gemma 4 26B-A4B-it (base) | 26B MoE (~4B activos) | No disponible | Apache 2.0 | Pesos originales | Modelo alineado de referencia |
| HiveOS `minnow-4B` | 4B | No disponible | Apache 2.0 | GGUF en HF | Versión pequeña para 8-16 GB |

## Limitaciones y advertencias

- Contenido explícito: las variantes decensuradas generan material adulto y violento; no aptas para menores ni para entornos sin moderación.
- Riesgo de alucinación: no se han publicado evaluaciones de fidelidad; al ser derivados editados, el comportamiento puede diferir del modelo base.
- Sesgos: la edición ARA elimina rechazos, lo que puede amplificar respuestas sesgadas o dañinas sin filtro.
- Idiomas: no se especifican; no se garantiza cobertura multilingüe más allá de la del modelo base.
- Contexto: la longitud de contexto no está medida en varias variantes; no debe asumirse la del modelo original.
- Licencia: Apache 2.0 permite uso comercial, pero el contenido decensurado puede incumplir políticas de plataformas y legislación local; el autor no está afiliado a Google ni a Alibaba Cloud.
- Calidad de cuantización: `molerat-27B` y `baby-molerat-27B` son primeros cortes con comprobaciones pendientes; `bullfrog-26B` incluye proyector de visión no probado en alguna variante.
- Repositorio de 104,4 GB: requiere espacio de almacenamiento considerable y descarga selectiva de carpetas.

## Enlaces

- Hugging Face: https://huggingface.co/cmod/HiveOS
- Repositorio del proyecto HiveOS: https://github.com/CharlesMod/hive
- Modelo base Gemma 4: https://huggingface.co/google/gemma-4-26B-A4B-it
- Modelo base Qwen3.8-27B: https://huggingface.co/Qwen/Qwen3.8-27B
- Modelo base Qwen3.5-9B: https://huggingface.co/Qwen/Qwen3.5-9B
- Modelo base Qwen3.5-4B: https://huggingface.co/Qwen/Qwen3.5-4B
