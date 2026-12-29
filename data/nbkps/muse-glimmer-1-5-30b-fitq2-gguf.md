# nbKPS/Muse-Glimmer-1.5-30B-FITQ2-GGUF

## Resumen

Muse-Glimmer-1.5-30B-FITQ2-GGUF es un repositorio de cuantizaciones GGUF en formato FITQ2 del modelo base meta-models/Muse-Glimmer-1.5-30B, publicado por el usuario nbKPS. El repositorio reúne cinco variantes de cuantización con presupuestos de bits que van de 4,01 bpw (13,01 GiB) a 2,15 bpw (6,98 GiB), todas generadas con la herramienta kith-incubator en Rust y pensadas para servirse con el motor Annul (C++20) sobre GPU AMD, NVIDIA, Intel y Apple Silicon.

El objetivo del proyecto es reducir el peso de un modelo de 30B nominales hasta hacerlo caber en tarjetas de gama de consumo, desde 12 GB (variante de 3,07 bpw) hasta una GPU de 8 GB (variante de 2,15 bpw con descarga de embeddings a RAM del host). Los metadatos del Hub declaran 8.632.157.696 parámetros en los pesos y un tamaño total de repositorio de 74,3 GB, coherente con la inclusión de cinco ficheros GGUF de distinto tamaño.

Es relevante ahora porque demuestra cuantización de precisión mixta guiada por Hessiano con proyecciones de atención fijadas en Q8_0 y kernels nativos sin LDS, además de integrarse con decodificación especulativa DFlash-2 en un repositorio hermano. La licencia es Apache 2.0 y el único idioma declarado es inglés. La model card no detalla arquitectura interna, longitud de contexto del modelo base ni composición del dataset de entrenamiento; la longitud de contexto mencionada (131072) aparece únicamente como parámetro de servicio del motor Annul.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base de texto; la model card no describe la arquitectura) |
| Parametros totales | 8.632.157.696 (según metadatos del Hub); el nombre comercial indica 30B |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible en la model card; la orden de ejemplo del motor Annul usa --ctx 131072 |
| Tipos de cuantizacion | FITQ2 v2 en 4,01 / 3,07 / 2,74 / 2,15 bpw; tile trellis de 1,5 bits en la variante de 2,15 bpw; embeddings y head en Q4_0 en esa misma variante; proyecciones de salida de atención y K/V fijadas en Q8_0 (52 salidas y 104 proyecciones K/V en la variante de 4,01 bpw) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors no disponible) |

## Arquitectura y entrenamiento

La model card no documenta la arquitectura del modelo base Muse-Glimmer-1.5-30B ni el proceso de entrenamiento: no hay información sobre tipo de transformer, número de capas, dimensión oculta, datos de preentrenamiento, número de tokens, composición del corpus ni uso de RLHF o DPO. Tampoco se indica si el modelo base emplea mecanismos híbridos o atención lineal.

Lo que sí se detalla es el procedimiento de cuantización. Las variantes FITQ2 v2 se construyen con asignación de bits mixta guiada por Hessiano y con proyecciones de salida de atención fijadas en Q8_0, usando kernels Annul nativos sin LDS. Los pesos son "pure stock": el autor afirma que no hay fine-tuning, ablación ni fusión de adaptadores, y que se preservan la identidad, el comportamiento de seguridad y la plantilla de chat del modelo base (revisión 4bc2b4050e6e7ea0d989131dbe55d7eb5b1a72aa). La variante de 2,15 bpw emplea además tiles trellis FITQ2 de 1,5 bits y embeddings/head en Q4_0. El repositorio incluye lazos a dos papers en los tags (arXiv:2406.11235 y arXiv:2307.13304) sin detallar su relación con el método.

## Capacidades

- Generación de texto conversacional y continuaciones multiusuario, con plantilla de chat stock del modelo base.
- Razonamiento, ciencia, ingeniería de software y tareas de agente según la suite interna de 904 preguntas citada por el autor (100 % en Science, SWE y Agentic para la variante de 2,15 bpw; 889/904 en modo estricto y 890/904 normalizado en formato).
- Descodificación especulativa mediante el repositorio hermano DFlash-2 (draft de 836 MiB, 2,63 bpw), descrita como especulativa exacta y sin pérdida.
- Servicio multiusuario con slots y contexto elástico en el motor Annul (--slots 4, --ctx 131072 en el ejemplo).
- Cuantización de KV cache en 4 bits (TurboQuant tq4, con mezcla swa-f16 y full-k=tq8 en el ejemplo).
- No se documentan capacidades de visión, audio, tool calling explícito ni modos de razonamiento con etiquetas think.

## Casos de uso

- Despliegue local en GPU de 8 GB: la variante de 2,15 bpw (6,98 GiB) con --embed-offload host reduce el peso en VRAM a 7,22 GiB, lo que permite servir un modelo de 30B nominales en una RTX 3070 o clase 8 GB con KV cache de 4 bits.
- Servicio en tarjeta de 12 GB: la variante de 3,07 bpw (9,95 GiB) deja margen para KV cache TurboQuant de 4 bits en una RTX 3080 12 GB o RTX 4070, manteniendo 0,05695 de KLD frente al modelo stock.
- Inferencia casi sin pérdida en estación de trabajo: la variante de 4,01 bpw (13,01 GiB) con 0,01837 de KLD y 95,09 % de coincidencia Top-1 sustituye al modelo base cuando se dispone de 16 GB o más de VRAM.
- Aceleración con decodificación especulativa: emparejar la variante de 2,74 bpw (8,90 GiB) con el draft DFlash-2 de 836 MiB suma unos 9,72 GiB de pesos y mantiene el conjunto dentro de una sola GPU de 12 GB, reduciendo la latencia de generación.
- Despliegue conversacional multiusuario: el ejemplo de Annul configura 4 slots con contexto de 131072 tokens y KV elástico, adecuado para un chat interno con atención al cliente o asistencia técnica en inglés.
- Pruebas de despliegue en entornos sin CUDA NVIDIA: el motor Annul declara soporte nativo en AMD, NVIDIA, Intel y Apple Silicon, lo que facilita evaluar el modelo en flotas heterogéneas.
- Integración en pipelines de agentes: la variante de 2,15 bpw reporta 100 % en la categoría Agentic de la suite interna del autor, por lo que sirve para prototipar flujos de agente de varios pasos en hardware limitado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. El autor aporta métricas de fidelidad de la cuantización frente al modelo stock y resultados de una suite interna de 904 preguntas:

| Variante | Tamano | KLD medio | Coincidencia Top-1 | Delta PPL | Notas |
|---|---|---|---|---|---|
| FITQ2 v2 4,01 bpw | 13,01 GiB | 0,01837 | 95,09 % | +0,91 % | Deriva de logits 0,0165; 48,6 % menos KLD que FITQ2 3,03 bpw; 52 salidas de atención y 104 K/V en Q8_0 |
| FITQ2 v2 3,07 bpw | 9,95 GiB | 0,05695 | 90,89 % | +2,42 % | 26,3 % menos KLD que EXL3 2,98 bpw (0,0773) |
| FITQ2 v2 2,74 bpw | 8,90 GiB | 0,12307 | 90,15 % | no disponible | 16 salidas de atención fijadas en Q8_0 y 104 K/V en Q8_0 |
| FITQ2 v2 2,15 bpw | 6,98 GiB | 0,19739 | 86,32 % | +0,57 % | 889/904 estricto y 890/904 normalizado; 100 % en Science, SWE y Agentic |

## Requisitos de hardware

- VRAM según cuantización: 13,01 GiB (4,01 bpw), 9,95 GiB (3,07 bpw), 8,90 GiB (2,74 bpw) y 6,98 GiB (2,15 bpw). Con --embed-offload host en la variante de 2,15 bpw, el peso en GPU baja a 7,22 GiB al mover 1.362,69 MiB de token_embd a RAM del host.
- GPU recomendadas: RTX 3070 o clase 8 GB para la variante de 2,15 bpw; RTX 3080 10 GB para la de 2,74 bpw; RTX 3080 12 GB o RTX 4070 para la de 3,07 bpw; 16 GB o más para la de 4,01 bpw. El ejemplo de servicio usa cubin para sm_86 y se mencionan también sm_89 y sm_120.
- Cabe en GPU de consumo: sí, desde 8 GB con la variante de 2,15 bpw y descarga de embeddings al host.
- Opciones de despliegue: el repositorio está diseñado para el motor Annul (binario annul_muse_serve con backend CUDA), con soporte declarado en AMD, NVIDIA, Intel y Apple Silicon. No se documenta compatibilidad con llama.cpp, vLLM, Ollama ni TGI.
- Requisito de versión: Annul commit 48de491 o posterior.
- Muestreo recomendado: temperatura 1,0, top_p 0,95 y top_k 64 según generation_config.json; evitar decodificación voraz (temperatura 0) en 2,15 bpw por riesgo de bucles de repetición en prompts cortos.
- Latencia y throughput: no disponible. El autor cita un ahorro de 1.362,69 MiB de VRAM y 0,00 MiB de KV en reposo, pero no cifras de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Tamano | KLD | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-FITQ2 4,01 bpw | 8,63 B (metadatos) | 13,01 GiB | 0,01837 | Apache 2.0 | Hugging Face (nbKPS) |
| Muse-Glimmer-1.5-30B-FITQ2 3,07 bpw | 8,63 B (metadatos) | 9,95 GiB | 0,05695 | Apache 2.0 | Hugging Face (nbKPS) |
| Muse-Glimmer-1.5-30B-EXL3 2,98 bpw | no disponible | no disponible | 0,0773 | no disponible | Hugging Face (nbKPS) |
| Muse-Glimmer-1.5-30B-DFlash2-FITQ2 2,63 bpw | no disponible | 836 MiB (draft) | no disponible | no disponible | Hugging Face (nbKPS) |

No se dispone de datos de comparación con modelos de otros autores en la información proporcionada.

## Limitaciones y advertencias

- Solo inglés declarado; no hay información sobre rendimiento multilingüe.
- La model card no documenta sesgos, tasa de alucinación ni límites de contexto del modelo base.
- La variante de 2,15 bpw exige muestreo no voraz; con temperatura 0 puede entrar en bucles de repetición en prompts cortos.
- El servicio de estas cuantizaciones depende del motor Annul (commit 48de491 o posterior); no se garantiza el funcionamiento en llama.cpp, vLLM, Ollama u otros motores.
- Los tamaños de contexto (131072) y HKV citados corresponden al ejemplo de configuración del motor, no a especificaciones confirmadas del modelo base.
- Licencia Apache 2.0 en el repositorio de cuantizaciones; el modelo base se referencia como meta-models/Muse-Glimmer-1.5-30B, pero no se incluye en la ficha el detalle de su licencia propia ni posibles restricciones de uso comercial más allá del enlace a Apache 2.0.
- El repositorio no documenta la procedencia ni la verificación independiente de las métricas de la suite interna de 904 preguntas; todas las cifras de calidad proceden del autor de la cuantización.
- Existen tags con referencias a dos papers de arXiv cuyo papel en el método no se explica en la model card.

## Enlaces

- [Hugging Face: nbKPS/Muse-Glimmer-1.5-30B-FITQ2-GGUF](https://huggingface.co/nbKPS/Muse-Glimmer-1.5-30B-FITQ2-GGUF)
- [Modelo base: meta-models/Muse-Glimmer-1.5-30B](https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B)
- [Repositorio hermano EXL3](https://huggingface.co/nbKPS/Muse-Glimmer-1.5-30B-EXL3-GGUF)
- [Repositorio hermano Loomed FITQ2](https://huggingface.co/nbKPS/Muse-Glimmer-1.5-30B-Loomed-FITQ2-GGUF)
- [Repositorio hermano DFlash-2](https://huggingface.co/nbKPS/Muse-Glimmer-1.5-30B-DFlash2-FITQ2-GGUF)
- [kith-incubator (herramienta de cuantización en Rust)](https://github.com/Kith-Precision-Services/kith-incubator)
- [Annul (motor de inferencia C++20)](https://github.com/Kith-Precision-Services/annul)
- [Licencia Apache 2.0](https://www.apache.org/licenses/LICENSE-2.0)
- [arXiv:2406.11235](https://arxiv.org/abs/2406.11235)
- [arXiv:2307.13304](https://arxiv.org/abs/2307.13304)
