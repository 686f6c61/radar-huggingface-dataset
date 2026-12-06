# mr-andrey-isachenko/Tenet-Qwen3.6-16B-A3B-Compact-Terse-Unslop-v4-GGUF

## Resumen

Tenet-Qwen3.6-16B-A3B-Compact-Terse-Unslop-v4-GGUF es una versión compactada y cuantizada del modelo multimodal Qwen/Qwen3.6-35B-A3B, publicada por el desarrollador independiente mr-andrey-isachenko bajo licencia Apache 2.0. El autor aplica una técnica propia de poda de expertos denominada Streaming REAP/HOPE, que reduce los 256 expertos enrutados por capa a 96 en las 40 capas del backbone más el módulo NextN MTP, pasando de 35,95B a 15,30B parámetros totales (una reducción del 57,44%) manteniendo 8 expertos activos por token (unos 3B parámetros activos). El resultado se distribuye en formato GGUF para llama.cpp, Ollama y LM Studio, con soporte de visión mediante un proyector multimodal independiente.

El modelo está pensado para ejecutarse íntegramente en GPUs de consumo de 12–16 GB y en Macs con Apple Silicon de 16 GB, sin necesidad de offload por PCIe, gracias a sus dos cuantizaciones publicadas: Q4_K_M (8,57 GiB) e IQ3_M (6,38 GiB). Incorpora además un ajuste de estilo denominado Terse-Unslop v4, orientado a reducir la verbosidad y el tono excesivamente prolijo en las trazas de razonamiento, y una matriz de importancia (imatrix) calibrada con datos de AppSec, AST de Python y diffs unificados.

La relevancia actual del modelo reside en su enfoque: demuestra que es posible recortar agresivamente un MoE grande preservando el enrutamiento y los pesos compartidos, y publicar el resultado con herramientas de reproducción (tenet-lab) y un informe por capas (compact_report.json). Se trata, no obstante, de un modelo derivado de un autor individual, sin benchmarks publicados en la información disponible y con cero descargas en el momento de la consulta.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE híbrido (atención lineal GatedDeltaNet + self_attn) con módulo NextN MTP; poda REAP/HOPE sobre el modelo base Qwen3.6-35B-A3B |
| Parámetros totales | 15,30B (14.855.840.896 según safetensors); reducción del 57,44% desde 35,95B |
| Parámetros activos | ~3B por token (top-8 expertos enrutados activos) |
| Longitud de contexto | no disponible (el ejemplo de arranque usa -c 16384, pero no se especifica el máximo soportado) |
| Tipos de cuantización | CKA-Q4_K_M (8,57 GiB) y CKA-IQ3_M (6,38 GiB); expertos compartidos fijados en Q8_0, routers en F32; proyector de visión en F16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), más mmproj-model-f16.gguf para visión e imatrix.dat |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.6-35B-A3B, un MoE con 256 expertos enrutados por capa y 8 activos por token. La intervención principal es una compactación de expertos en streaming: para cada experto se calcula una puntuación Router-Weighted Expert Activation Norm (REAP) regularizada con una penalización de diversidad coseno por pares (HOPE, lambda = 0,15) que evita seleccionar expertos redundantes. El proceso se aplica a 41 bloques MoE (40 capas del backbone más mtp.0 del drafter NextN), conservando intactos los pesos de shared_expert, GatedDeltaNet (linear_attn), self_attn y visual. Los routers se mantienen en F32 y los expertos compartidos en Q8_0 para minimizar la degradación.

Sobre el modelo compactado se aplica un ajuste de estilo en dos fases ("Tri-Anchor Phase-Segmented Lancet") orientado a concisión en las trazas de razonamiento (etiquetas think) y a eliminar texto de relleno. La verificación de ortogonalidad de subespacio reporta una fuga máxima de 4,22e-09 (umbral < 1e-5), lo que sugiere que el ajuste no sobrescribe el conocimiento previo de forma apreciable. La cuantización usa una imatrix calibrada con datos específicos de seguridad de aplicaciones, AST de Python y diffs unificados. No se detallan en la información disponible el número de tokens de entrenamiento del modelo base ni la composición completa de su dataset, ni si hubo RLHF o DPO en el modelo original.

## Capacidades

- Generación de texto y razonamiento con modo de pensamiento (etiquetas think), ajustado para trazas concisas.
- Generación y edición de código, con calibración específica para Python, análisis AST y diffs unificados.
- Visión e image-text-to-text: procesa capturas de pantalla y diagramas de arquitectura mediante mmproj-model-f16.gguf.
- Decodificación especulativa nativa mediante el drafter NextN MTP incluido en el modelo.
- Tareas de seguridad de aplicaciones (AppSec): triaje de vulnerabilidades y generación de parches, reforzado opcionalmente con el LoRA AppSec-Pro v4.
- Compatibilidad con endpoints estilo OpenAI (tag endpoints_compatible) para integración en pipelines existentes.
- Capacidades multilingües: no disponible (no se especifica cobertura de idiomas).
- Soporte de tool calling y function calling: no disponible en la información proporcionada.

## Casos de uso

- Auditoría de seguridad de código en local: el modelo, calibrado con datos de AppSec y diffs, puede analizar repositorios y proponer parches no destructivos; la CLI tenet audit permite triaje determinista de dos turnos verificado en sandbox contra un llama-server local.
- Asistencia de programación en equipos con GPU de consumo: con Q4_K_M (8,57 GiB) cabe en una RTX 4070 Ti o superior y permite autocompletado, revisión de diffs y generación de tests sin depender de la nube.
- Análisis de diagramas y capturas: gracias al proyector de visión F16, puede interpretar diagramas de arquitectura o capturas de errores y convertirlos en explicaciones o código.
- Despliegue air-gapped en entornos regulados: al ejecutarse con llama.cpp sin conexión y con pesos abiertos Apache 2.0, encaja en entornos donde no se permite enviar código a APIs externas.
- Prototipado rápido en portátiles: la variante IQ3_M (6,38 GiB) permite ejecutar el modelo en GPUs de 8–12 GB y en Macs de 16 GB, útil para demos y pruebas de concepto.
- Investigación sobre poda de MoE: el informe compact_report.json con keep_indices, reap_scores y router_mass por capa sirve para estudiar el impacto del recorte de expertos en el enrutamiento.
- Generación de parches en pipelines de CI: combinado con el LoRA AppSec-Pro v4, puede integrarse como paso de revisión automatizada que propone correcciones ante hallazgos de seguridad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: 8,57 GiB para Q4_K_M y 6,38 GiB para IQ3_M; añadir 858 MiB si se usa el proyector de visión.
- GPU recomendadas: RTX 4070/4080/4090 (12–16 GB) para Q4_K_M; GPUs de 8–12 GB para IQ3_M; A100/H100 no son necesarias y el modelo está optimizado para consumo.
- Apple Silicon: Macs de 16 GB pueden ejecutar Q4_K_M sin offload.
- Cabe en GPU de consumo: sí, en la gama media-alta indicada; el autor afirma que funciona sin offload por PCIe.
- Opciones de despliegue: llama.cpp (llama-server), Ollama, LM Studio; compatible con endpoints estilo OpenAI.
- Latencia y throughput: no disponible (el autor no publica cifras; el uso de decodificación especulativa MTP debería mejorar el throughput, pero no se cuantifica).

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| Tenet-Qwen3.6-16B-A3B-Compact (este) | 15,30B | ~3B | no disponible | Apache 2.0 | GGUF | MoE podado 256→96 expertos, visión, MTP |
| Qwen/Qwen3.6-35B-A3B (base) | 35,95B | ~3B | no disponible | Apache 2.0 | safetensors y GGUF | Modelo original sin podar; requiere ~22 GiB en 4 bits |
| Tenet-Qwen3.5-4B-Terse-Unslop-v4-LoRA | ~4B | denso | no disponible | no disponible | LoRA | Adaptador ligero del mismo autor para edge |

No se dispone de datos de benchmarks que permitan comparar el rendimiento real frente al modelo base ni frente a alternativas de la misma categoría.

## Limitaciones y advertencias

- La poda de expertos (256→96) puede degradar capacidades del modelo base; no se publican evaluaciones que cuantifiquen la pérdida.
- El ajuste Terse-Unslop modifica el estilo de razonamiento y puede reducir la profundidad de las trazas en tareas complejas.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se documentan medidas específicas de mitigación.
- Cobertura de idiomas no especificada; no se garantiza un rendimiento adecuado en castellano.
- Longitud máxima de contexto no documentada; el ejemplo de arranque usa 16K, pero no se confirma el límite real.
- Modelo derivado de un autor individual con cero descargas y sin validación externa; tratar con cautela en producción.
- Las afirmaciones sobre seguridad (cuatro avisos GHSA verificados) provienen del propio autor y no han sido auditadas de forma independiente.
- La licencia Apache 2.0 del derivado no exime de comprobar las condiciones del modelo base y de los datos de calibración.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mr-andrey-isachenko/Tenet-Qwen3.6-16B-A3B-Compact-Terse-Unslop-v4-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Repositorio tenet-lab: https://github.com/mrAndreyIsachenko/tenet-lab
- DOI Zenodo: https://doi.org/10.5281/zenodo.24845085
- Companion 4B: https://huggingface.co/mr-andrey-isachenko/Tenet-Qwen3.5-4B-Terse-Unslop-v4-LoRA
