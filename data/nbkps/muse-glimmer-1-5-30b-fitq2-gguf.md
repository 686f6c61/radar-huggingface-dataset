# nbKPS/Muse-Glimmer-1.5-30B-FITQ2-GGUF

## Resumen

Muse-Glimmer-1.5-30B-FITQ2-GGUF es un repositorio de cuantizaciones GGUF en formato propietario FITQ2 del modelo base meta-models/Muse-Glimmer-1.5-30B, publicado por el usuario nbKPS bajo el paraguas del proyecto kith-incubator. No es un modelo entrenado desde cero: son pesos derivados directamente de la revisión 4bc2b4050e6e7ea0d989131dbe55d7eb5b1a72aa del modelo original, sin fine-tuning, ablación ni fusión de adaptadores, de modo que la identidad, el comportamiento de seguridad y la plantilla de chat del modelo base se conservan intactos.

El repositorio ofrece cinco variantes FITQ2 con presupuestos de bits por peso que van de 4,01 bpw (13,01 GiB) hasta 2,15 bpw (6,98 GiB), pensadas para ejecutar un modelo de 30B en tarjetas de 8 GB, 10-12 GB y 24 GB. La propuesta técnica diferencial es la cuantización en Rust con asignación mixta guiada por Hessian, proyecciones de salida de atención fijadas en Q8_0 y un motor de inferencia propio, Annul, escrito en C++20, que promete ejecución nativa en AMD, NVIDIA, Intel y Apple Silicon.

Su relevancia práctica radica en que habilita inferencia local de un modelo de 30B con contexto anunciado de 131.072 tokens en GPUs de consumo, algo que con cuantizaciones clásicas de 4 bits no cabe en una tarjeta de 8-12 GB. La contrapartida es que depende de un motor no estándar (Annul) y de unas convenciones de muestreo específicas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (heredada del modelo base, no se detalla en la información proporcionada) |
| Parametros totales | 8.632.157.696 (según metadatos del Hub del repo); el nombre del modelo indica 30B, discrepancia no aclarada en la model card |
| Parametros activos | No disponible |
| Longitud de contexto | 131.072 tokens (valor usado en los ejemplos de servicio con `--ctx 131072`) |
| Tipos de cuantizacion | FITQ2 v2 (4,01 / 3,07 / 2,74 / 2,15 bpw) y FITQ2 3,03 bpw; Q8_0 en proyecciones de atención y K/V; Q4_0 en embeddings y cabeza para 2,15 bpw; Q4_0 en embeddings/head |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (variantes FITQ2) |

## Arquitectura y entrenamiento

No se detalla la arquitectura del modelo base en la información disponible. La model card únicamente indica que los pesos son cuantizaciones directas de meta-models/Muse-Glimmer-1.5-30B, sin modificación de pesos, y que el proceso de cuantización se realiza íntegramente en Rust mediante la herramienta kith-incubator. Las etiquetas del repositorio citan los artículos arXiv 2406.11235 y 2307.13304 como referencias técnicas.

La innovación destacada es el esquema FITQ2 v2: asignación de bits mixta guiada por Hessian, fijado de proyecciones de salida de atención en Q8_0 (52 capas de atención y 104 proyecciones K/V en la variante de 4,01 bpw) y kernels nativos sin LDS en el motor Annul. En la variante extrema de 2,15 bpw se emplean mosaicos trellis FITQ2 de 1,5 bits junto a embeddings y cabeza en Q4_0. El autor reporta métricas de fidelidad frente al modelo original: 0,01837 de KLD medio y 95,09 % de coincidencia Top-1 para 4,01 bpw; 0,05695 KLD y 90,89 % Top-1 para 3,07 bpw; 0,12307 KLD y 90,15 % Top-1 para 2,74 bpw; 0,19739 KLD y 86,32 % Top-1 para 2,15 bpw.

## Capacidades

- Generación de texto conversacional en inglés con plantilla de chat heredada del modelo base.
- Razonamiento multi-paso y resolución de problemas: el autor reporta 100 % de acierto en las categorías Science, SWE y Agentic de su suite interna de 904 preguntas para la variante de 2,15 bpw.
- Capacidad agéntica y de uso de herramientas, inferida del resultado "Agentic" en la suite interna citada; no se detalla el protocolo de function calling.
- Contexto largo anunciado de 131.072 tokens con caché KV elástica en 4 bits (TurboQuant) en el motor Annul.
- Decodificación especulativa sin pérdida: el repositorio hermano DFlash-2 (836 MiB, 2,63 bpw) actúa como borrador para acelerar la generación.
- No se mencionan capacidades de visión, audio ni modos de "thinking" explícitos.

## Casos de uso

- Asistencia de código en local: las métricas reportadas de SWE (100 % en la suite interna) indican aptitud para tareas de programación; el modelo puede servirse con la API compatible de endpoints (`endpoints_compatible` en los tags) en un 12 GB para autocompletado y revisión de código.
- Atención al cliente en inglés: la plantilla de chat del modelo base se conserva y el contexto de 131.072 tokens permite conversaciones multi-turno con historial extenso sin truncar.
- Agentes autónomos en entornos con recursos limitados: el resultado reportado en la categoría Agentic y el soporte de decodificación especulativa permiten encadenar llamadas a herramientas dentro de una investigación de 12 GB.
- Análisis de documentos largos: el contexto de 131k tokens y la caché KV elástica permiten resumir y consultar informes extensos íntegros sin RAG.
- Despliegue en estaciones de trabajo de desarrollador: la variante de 2,15 bpw con `--embed-offload host` encaja en 7,22 GiB de VRAM más RAM del sistema, lo que permite probar un 30B en un portátil con RTX 3070.
- Inferencia en servidor con varias réplicas: el ejemplo de servicio usa `--slots 4`, y el motor Annul expone un mínimo de cuatro ranuras concurrentes sobre una misma GPU.
- Evaluación comparativa de cuantizaciones: las cinco variantes con KLD y Top-1 reportados sirven para estudiar la curva degradación/compresión de cuantizaciones de 2 y 4 bits.

## Benchmarks y rendimiento

| Variante | Tamaño | KLD medio | Top-1 | ΔPPL |
|---|---|---|---|---|
| FITQ2 4,01 bpw | 13,01 GiB | 0,01837 | 95,09 % | +0,91 % |
| FITQ2 3,07 bpw | 9,95 GiB | 0,05695 | 90,89 % | +2,42 % |
| FITQ2 2,74 bpw | 8,90 GiB | 0,12307 | 90,15 % | no disponible |
| FITQ2 2,15 bpw | 6,98 GiB | 0,19739 | 86,32 % | +0,57 % |
| EXL3 2,98 bpw (repo hermano) | no disponible | 0,0773 | no disponible | no disponible |

Nota: la variante de 2,15 bpw obtiene 889/904 en modo estricto y 890/904 normalizado de formato en la suite interna de 904 preguntas del autor, con 100 % en Science, SWE y Agentic. El autor afirma que 3,07 bpw reduce el KLD un 26,3 % frente a EXL3 2,98 bpw. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM de inferencia: de 13,01 GiB de pesos para 4,01 bpw a 6,98 GiB para 2,15 bpw, más caché KV.
- Variante de 4,01 bpw: pensada para GPUs de gama alta de 24 GB o superiores, con las 52 capas de atención y las 104 proyecciones K/V en Q8_0.
- Variante de 3,07 bpw (9,95 GiB): cabe con holgura en una RTX 3080 12 GB o RTX 4070 con caché KV 4-bit.
- Variante de 2,74 bpw (8,90 GiB): cabe en una RTX 3080 de 10 GB; combinada con el borrador DFlash-2 (836 MiB) suma unos 9,72 GiB dentro de una tarjeta de 12 GB.
- Variante de 2,15 bpw (6,98 GiB): con `--embed-offload host` se descargan 1.362,69 MiB de VRAM, dejando 7,22 GiB en GPU y 0,00 MiB de KV en reposo, lo que permite ejecución en una única GPU de 8 GB (RTX 3070).
- Aceleradores soportados: el motor Annul anuncia servicio nativo en AMD, NVIDIA, Intel y Apple Silicon; los ejemplos de la model card usan cubins `sm_86`, `sm_89` y `sm_120`, es decir, Ampere y Ada.
- Opciones de despliegue: el autor solo documenta el servidor `annul_muse_serve` del repositorio Annul (commit 48de491 o posterior) con `--serve`, `--host`, `--port` y `--alias`. Los tags incluyen `endpoints_compatible`; no se documenta soporte en llama.cpp, Ollama, vLLM ni TGI en la información disponible.
- Latencia y throughput: no disponibles; se menciona decodificación especulativa con el borrador DFlash-2 sin cifras concretas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-FITQ2 4,01 bpw | 8.632.157.696 (metadatos) | 131.072 | KLD 0,01837, Top-1 95,09 % | Apache 2.0 | GGUF vía Annul |
| Muse-Glimmer-1.5-30B-EXL3 2,98 bpw (repo hermano) | 8.632.157.696 (según repo principal) | no disponible | KLD 0,0773 | Apache 2.0 | GGUF vía Annul |
| Muse-Glimmer-1.5-30B-Loomed-FITQ2 + sidecar | no disponible | no disponible | no disponible | Apache 2.0 | GGUF vía Annul |
| Muse-Glimmer-1.5-30B-DFlash2 2,63 bpw (borrador) | no disponible | no disponible | no disponible | Apache 2.0 | GGUF vía Annul |

No se dispone de comparación con modelos de otras familias (Llama, Qwen, Mistral, etc.) en la información proporcionada.

## Limitaciones y advertencias

- El modelo solo declara inglés como idioma (`en`); no hay validación multilingüe.
- Riesgo de alucinación inherente al modelo base; las cuantizaciones de 2,15 y 2,74 bpw degradan la fidelidad (86,32 % y 90,15 % de Top-1), por lo que se espera más ruido y deriva en tareas sensibles.
- La model card advierte de que la variante de 2,15 bpw puede entrar en bucles de repetición con prompts cortos si se usa decodificación greedy (`temperature=0.0`); recomienda los valores por defecto de muestreo (`temperature=1.0`, `top_p=0.95`, `top_k=64`).
- Dependencia estricta del motor Annul (commit 48de491 o posterior) y de kernels propios; no es un GGUF estándar en el sentido de interoperabilidad con llama.cpp u otros runners.
- Los datos de rendimiento y de la suite de evaluación son internos del autor y no han sido replicados por terceros; la suite de 904 preguntas no es un benchmark público.
- Existe una discrepancia no resuelta entre el nombre del modelo (30B) y el recuento de parámetros en los metadatos del Hub (8.632.157.696); conviene verificar la cifra real antes de dimensionar infraestructura.
- Licencia Apache 2.0, permisiva para uso comercial, aunque conviene revisar si el modelo base impone condiciones adicionales no recogidas en este repositorio.
- El repositorio rozó el 2026-12-29 y no constan validaciones externas de seguridad o sesgos.
- El tamaño del repo (74,3 GB) incluye probablemente todos los archivos de las cinco variantes; el usuario debe descargar solo la variante que necesite.

## Enlaces

- Hugging Face: https://huggingface.co/nbKPS/Muse-Glimmer-1.5-30B-FITQ2-GGUF
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Repositorio hermano EXL3: https://huggingface.co/nbKPS/Muse-Glimmer-1.5-30B-EXL3-GGUF
- Repositorio hermano Loomed FITQ2: https://huggingface.co/nbKPS/Muse-Glimmer-1.5-30B-Loomed-FITQ2-GGUF
- Repositorio hermano DFlash-2 (borrador especulativo): https://huggingface.co/nbKPS/Muse-Glimmer-1.5-30B-DFlash2-FITQ2-GGUF
- Motor Annul: https://github.com/Kith-Precision-Services/annul
- Herramienta de cuantización kith-incubator: https://github.com/Kith-Precision-Services/kith-incubator
- Referencias arXiv citadas: https://arxiv.org/abs/2406.11235 y https://arxiv.org/abs/2307.13304
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
