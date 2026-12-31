# nbKPS/Muse-Glimmer-1.5-30B-GGUF

## Resumen

Muse-Glimmer-1.5-30B-GGUF es un repositorio de cuantizaciones GGUF del modelo base `meta-models/Muse-Glimmer-1.5-30B`, publicado por el usuario nbKPS. Incluye cinco variantes nativas en formato `FITQ2` generadas con la herramienta `kith-incubator` (Rust) y pensadas para servirse con el motor `Annul` (C++20), que cubren desde 13,01 GiB (4,01 bpw, calidad casi BF16) hasta 6,98 GiB (2,15 bpw, apta para una GPU de 8 GB). El objetivo es permitir la ejecución de un modelo de 30B de la clase en GPUs de consumo, algo inviable en BF16.

El modelo resuelve el problema de desplegar modelos grandes en hardware limitado manteniendo un equilibrio entre divergencia KL y tamaño. La versión `2.15 bpw` cabe en una RTX 3070 de 8 GB con `--embed-offload host` (7,22 GiB en GPU), y las variantes de 2,74 y 3,07 bpw encajan en tarjetas de 10–12 GB con caché KV cuantizada de 4 bits. El repositorio se actualizó el 29 de diciembre de 2026 y acumula 3.338 descargas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (detalle completo no disponible en la información proporcionada) |
| Parametros totales | 30B según el nombre del modelo; metadatos del Hub indican 8.632.157.696 pesos en el checkpoint |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | Hasta 131.072 tokens en los ejemplos de servicio con Annul |
| Tipos de cuantizacion | GGUF `FITQ2` v2 (4,01 / 3,07 / 2,74 / 2,15 bpw) y una versión original de 3,03 bpw; proyecciones de atención `Q8_0`, embeddings/head `Q4_0` en la variante 2,15 bpw |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors del modelo base no incluidos en este repo) |

## Arquitectura y entrenamiento

La model card describe el repositorio como cuantizaciones puras de los pesos originales (`meta-models/Muse-Glimmer-1.5-30B`, revisión `4bc2b4050e6e7ea0d989131dbe55d7eb5b1a72aa`), sin ajuste fino, ablación ni mezcla de adaptadores. Las cuantizaciones emplean asignación mixta de bits guiada por Hessian, proyecciones de salida de atención fijadas en `Q8_0` (52 capas) y 104 proyecciones K/V en `Q8_0` para las variantes mayores. La variante extrema de 2,15 bpw usa tiles trellis `FITQ2` de 1,5 bits más embeddings/head en `Q4_0`, con 16 salidas de atención en `Q8_0`.

No se documentan en la información proporcionada detalles sobre el dataset de entrenamiento, número de tokens, RLHF/DPO u otros datos del entrenamiento del modelo base. El repositorio referencia dos papers de arXiv (`2406.11235` y `2307.13304`) como etiquetas, aunque no se especifica su relación exacta con el método. La cuantización se realizó íntegramente en Rust con `kith-incubator`. Se menciona además una variante hermana con borrador especulativo `DFlash-2` (836 MiB, 2,63 bpw) para decodificación especulativa sin pérdida en tarjetas de 12 GB.

## Capacidades

- Generación de texto en inglés con plantilla de chat preservada del modelo base.
- Conversación multi-turno con contexto declarado de hasta 131.072 tokens (configurable en el servidor Annul).
- Capacidades de razonamiento, ciencia, SWE y agentes: la variante 2,15 bpw obtiene 889/904 en una suite interna de 904 preguntas con 100 % en Ciencia, SWE y Agentic según el autor.
- Uso con decodificación especulativa (variante DFlash-2 hermana).
- Sampling obligatorio según la model card: `temperature=1.0`, `top_p=0.95`, `top_k=64`; se advierte contra la decodificación greedy en 2,15 bpw.
- No se documenta soporte de tool calling, visión, audio ni function calling en la información disponible.

## Casos de uso

- Ejecución local en GPU de 8 GB: la variante `FITQ2 2.15 bpw` (6,98 GiB) con `--embed-offload host` ocupa 7,22 GiB de VRAM y permite correr un modelo de 30B en una RTX 3070 sin GPU dedicada extra.
- Servidor dedicado en GPU de 12 GB: la variante `FITQ2 3.07 bpw` (9,95 GiB) cabe en una RTX 3080 12 GB o RTX 4070 dejando espacio para caché KV en 4 bits, útil para atender peticiones concurrentes con `--slots 4`.
- Despliegue con decodificación especulativa: combinar `2.74 bpw` o `3.07 bpw` con el borrador DFlash-2 (836 MiB) reduce latencia por token en GPUs Ampere/Ada de 12 GB.
- Investigación y evaluación de cuantizaciones: las métricas publicadas (KLD, Top-1, ΔPPL) permiten comparar el impacto de cada nivel de bpw antes de asignar hardware de producción.
- Prototipado de agentes y razonamiento en estación local: la suite interna reporta 100 % en tareas de agentes y SWE en la variante 2,15 bpw, suficiente para pruebas de integración sin infraestructura cloud.
- Generación de texto conversacional en inglés dentro de herramientas internas: la licencia Apache 2.0 y el formato GGUF permiten integrarlo con endpoints compatibles (tag `endpoints_compatible`) y servidores propios como Annul.

## Benchmarks y rendimiento

| Variante | Tamano | Top-1 | KLD | ΔPPL | Notas |
|---|---|---|---|---|---|
| FITQ2 4.01 bpw | 13,01 GiB | 95,09 % | 0,01837 | +0,91 % | Cerca de BF16; KLD 48,6 % menor que FITQ2 3.03 bpw |
| FITQ2 3.07 bpw | 9,95 GiB | 90,89 % | 0,05695 | +2,42 % | KLD 26,3 % menor que EXL3 2.98 bpw (0,0773) |
| FITQ2 2.74 bpw | 8,90 GiB | 90,15 % | 0,12307 | No disponible | 16 salidas de atención Q8_0 + 104 K/V Q8_0 |
| FITQ2 2.15 bpw | 6,98 GiB | 86,32 % | 0,19739 | +0,57 % | 889/904 en suite interna 904 preguntas |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible; las cifras anteriores son métricas internas del autor de cuantización.

## Requisitos de hardware

- VRAM estimada: de 6,98 GiB (2,15 bpw sin offload) a 13,01 GiB (4,01 bpw); la 2,15 bpw con `--embed-offload host` queda en 7,22 GiB de GPU.
- GPU de 8 GB: RTX 3070 o clase equivalente con la variante 2,15 bpw.
- GPU de 10–12 GB: RTX 3080 10 GB o 12 GB, RTX 4070 con variantes 2,74 y 3,07 bpw; combinable con DFlash-2 en 12 GB (~9,72 GiB en total).
- GPU de datacenter: no se especifican requisitos para A100/H100, aunque el motor Annul soporta NVIDIA, AMD, Intel y Apple Silicon según la model card.
- Despliegue: motor propietario `Annul` (C++20, commit `48de491` o posterior) con cubin específico (`muse_sm86.cubin` para Ampere); no se documenta compatibilidad con llama.cpp, vLLM, Ollama o TGI en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-GGUF (FITQ2) | 30B (nombre) | 131.072 | Apache 2.0 | GGUF FITQ2 | Cuantizaciones puras; motor Annul |
| Muse-Glimmer-1.5-30B-EXL3-GGUF | 30B | no disponible | Apache 2.0 | GGUF EXL3 | 2,98 / 2,78 bpw; KLD 0,0773 en 2,98 bpw |
| Muse-Glimmer-1.5-30B-Loomed-FITQ2-GGUF | 30B | no disponible | Apache 2.0 | GGUF FITQ2 | Variante con sidecar Gated Loop |
| Muse-Glimmer-1.5-30B-DFlash2-FITQ2-GGUF | 30B | no disponible | Apache 2.0 | GGUF FITQ2 | Borradores especulativos 3,12 / 2,63 bpw |

La comparación se limita a las variantes de la misma familia; no hay modelos de terceros documentados en la información disponible.

## Limitaciones y advertencias

- Solo inglés: el modelo base y el repo declaran únicamente `en`, sin capacidades multilingües documentadas.
- Riesgo de alucinación inherente a modelos cuantizados agresivamente: la variante 2,15 bpw presenta KLD 0,19739 y Top-1 86,32 %, con posible degradación en tareas abiertas.
- En 2,15 bpw, la decodificación greedy (`temperature=0.0`) puede provocar repeticiones en prompts cortos; es obligatorio usar los parámetros de sampling por defecto.
- Dependencia de un motor no estándar (`Annul`, commit `48de491` o posterior) y kernels específicos; no es compatible con llama.cpp/vLLM/Ollama según la información.
- Las métricas de rendimiento (KLD, Top-1, suite 904) son internas del autor y no se han validado externamente.
- La licencia Apache 2.0 permite uso comercial, pero al ser cuantizaciones sin ajuste fino, heredan el comportamiento y las advertencias del modelo base, no descritas en este repositorio.
- El tamaño del repo (74,3 GB) incluye múltiples variantes; conviene descargar solo el archivo GGUF necesario.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/nbKPS/Muse-Glimmer-1.5-30B-GGUF
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Variante EXL3: https://huggingface.co/nbKPS/Muse-Glimmer-1.5-30B-EXL3-GGUF
- Variante Loomed FITQ2: https://huggingface.co/nbKPS/Muse-Glimmer-1.5-30B-Loomed-FITQ2-GGUF
- Variante DFlash-2: https://huggingface.co/nbKPS/Muse-Glimmer-1.5-30B-DFlash2-FITQ2-GGUF
- Herramienta de cuantización kith-incubator: https://github.com/Kith-Precision-Services/kith-incubator
- Motor de inferencia Annul: https://github.com/Kith-Precision-Services/annul
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Paper arXiv (etiqueta): https://arxiv.org/abs/2406.11235
- Paper arXiv (etiqueta): https://arxiv.org/abs/2307.13304
