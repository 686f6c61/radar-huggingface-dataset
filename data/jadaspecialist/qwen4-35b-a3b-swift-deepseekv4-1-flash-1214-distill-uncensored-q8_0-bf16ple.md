# jadaspecialist/Qwen4-35B-A3B-Swift-DeepSeekV4.1-FLASH-1214-Distill-Uncensored-Q8_0-BF16PLE

## Resumen

`Qwen4-35B-A3B-Swift-DeepSeekV4.1-FLASH-1214-Distill-Uncensored-Q8_0-BF16PLE` es un ajuste fino (LoRA fusionado) del modelo base `ukisai/Swift-Qwen4-35B-A3B`, publicado por el usuario `jadaspecialist` con licencia Apache 2.0. Se trata de un transformer con arquitectura MoE (Mixture of Experts) derivado de la familia Qwen4, distribuido en un único GGUF de 72,91 GiB con expertos cuantizados en Q8_0 y Per-Layer Embeddings en BF16.

El objetivo del ajuste es la destilación de trazas agénticas y de razonamiento procedentes de un profesor DeepSeek-V4.1-Flash-1214, sobre un conjunto de 1.583 soluciones que superaron comprobaciones automáticas de ejecución. El autor lo orienta a tareas de codificación, resolución de problemas y agentes multietapa, con una orientación denominada «uncensored» que relaja las restricciones de rechazo del modelo base. Es relevante porque ejemplifica un flujo de trabajo reproducible de destilación de trazas verificadas por ejecución en un MoE abierto con licencia permisiva.

No obstante, la propia model card incluye una corrección importante: el ajuste v4 no supera de forma estadísticamente significativa al modelo base `ukisai/Swift-Qwen4-35B-A3B` en las pruebas realizadas, y los GGUF publicados en el repositorio corresponden a la versión v3, no a v4, por lo que el rendimiento puede diferir de las tablas del README.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE híbrido: 30 capas con Gated DeltaNet (atención lineal) y 10 capas de atención completa |
| Parámetros totales | 35B (según la nomenclatura del modelo; recuento no verificado por el autor) |
| Parámetros activos | 3B (según la nomenclatura del modelo; recuento no verificado) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | Q8_0 para expertos MoE, BF16 para Per-Layer Embeddings (PLE) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (también se incluyen adaptadores LoRA en `adapters/swift_max_v4`) |

## Arquitectura y entrenamiento

El modelo parte de `ukisai/Swift-Qwen4-35B-A3B`, un MoE de arquitectura híbrida que combina 30 capas Gated DeltaNet (atención lineal, con `in_proj_qkv`, `in_proj_z` y `out_proj`) con 10 capas de atención completa (`q/k/v/o_proj`), más expertos MoE con enrutamiento compartido y routed (`gate/up/down_proj`). El ajuste LoRA emplea `r=32`, `alpha=64` y rsLoRA, y aplica la actualización a todas las 40 capas, incluyendo los expertos compartidos y enrutados. La base Gradiente DeltaNet reduce el coste de cómputo del contexto largo, mientras que las capas de atención completa preservan la capacidad de recuperación fina.

El entrenamiento se realizó sobre `jadaspecialist/DeepSeek-V4.1-Flash-Agentic-Reasoning-Traces`, un dataset de 1.583 trazas generadas por el profesor DeepSeek-V4.1-Flash-1214 que pasaron comprobaciones automáticas de ejecución. La versión v4 del adaptador se entrenó con 732 problemas verificados extraídos de artículos de investigación más 963 respuestas correctas del propio modelo Swift. La model card también describe un modelo base «Swift» que, según el autor, reduce entre un 48 % y un 54 % los tokens de «overthinking» de Qwen4 base. No se documentan detalles sobre composición lingüística del dataset, uso de RLHF/DPO ni esquemas de decodificación especulativa.

## Capacidades

- Generación de texto conversacional y razonamiento de un solo turno y multiturno.
- Resolución de problemas de codificación en Python (HumanEval).
- Razonamiento de nivel graduado en ciencia (GPQA-Diamond) y matemáticas de olimpiada (AIME 2026).
- Tareas agénticas: el autor reporta 46 tareas propias que combinan codificación, uso de herramientas y seguridad ofensiva/defensiva.
- Uso de herramientas (tool calling): la model card reporta tasas de error de herramienta del 0,42 % en 46 tareas (frente al 1,21 % del modelo base).
- Generación de parches de código seguro (secure coding patching) y auditorías de seguridad en modo lectura (`bughunt`).
- Modo de razonamiento ampliado: el autor reporta un modo de «thinking» implícito con etiquetas think, que consume entre 4.000 y 6.300 tokens medios por respuesta en tareas difíciles.
- Capacidad multilingüe limitada: solo se declara inglés.
- Orientación «uncensored»: el autor indica que se eliminan determinadas restricciones de rechazo; no se detalla el método.

## Casos de uso

- Atención al cliente automatizada: su naturaleza conversacional y el formato GGUF permiten servirlo en infraestructura reducida (por ejemplo, AMD Strix Halo) con velocidad local de 68,9–105 tok/s, lo que resulta adecuado para despliegues en el borde.
- Generación de código en producción: al soportar tool calling con una tasa declarada de error del 0,42 % en 46 tareas, puede integrarse en pipelines que invocan herramientas de pruebas o linters, con la salvedad de que la variable de contexto disponible no está documentada.
- Revisión de seguridad y auditorías de solo lectura: las tareas `bughunt` del autor indican que el modelo es capaz de analizar repositorios y localizar problemas; el caso se apoya en los resultados publicados de 2/6 en v3, aún modestos.
- Parcheo de código seguro: utilizable en revisión de código automatizada en CI/CD, aunque con la advertencia de que los resultados se basan en las métricas del propio autor.
- Razonamiento científico de nivel graduado: útil en asistentes para investigadores que quieran explorar soluciones a problemas de GPQA o AIME, si bien el modelo obtiene 80,6–81,5 % en GPQA y 77–81 % en AIME, lo que exige verificación humana.
- Agentes de múltiples pasos: la combinación de tool calling y razonamiento extendido lo hace apto para pipelines donde el modelo propone comandos y herramientas; los resultados v3 muestran 18/34 tareas resueltas, por lo que se recomienda su uso como asistente y no como ejecutor autónomo.
- Inferencia local en hardware de consumo con memoria unificada: 72,91 GiB en GGUF Q8_0 encaja en equipos como AMD Strix Halo (memoria unificada alta), con velocidades documentadas de 68,9–105 tok/s y prefill de 2.080 tok/s.
- Destilación y ajuste posterior: el repositorio incluye adaptadores `swift_max_v4`, útiles como punto de partida para experimentos propios bajo licencia Apache 2.0.

## Benchmarks y rendimiento

Resultados publicados por el autor en la model card (evaluados en un AMD MI300X con vLLM, precisión de 16 bits, mismas peticiones y límites de tokens, diciembre de 2026):

| Prueba | Swift (modelo de partida) | Adaptador v3 | Adaptador v4 |
|---|---:|---:|---:|
| 46 tareas propias (una ejecución) | 22 | 20 | 21 |
| HumanEval (tres ejecuciones) | 95,9 % | 93,9 % | 96,5 % |
| GPQA-Diamond (tres ejecuciones) | 81,5 % | 76,3 % | 80,6 % |
| AIME 2026 (tres ejecuciones) | 76,7 % | 81,1 % | 77,8 % |

Otras métricas declaradas en el README para la versión v3 y su comparación con Qwen4 base (`base_pipe`), cuyo diseño experimental no se detalla:

| Métrica | Qwen4 base | Swift-Max v3 | Variación |
|---|---:|---:|---:|
| HumanEval (164 tareas, pass@1) | 97,0 % (8 bits) / 91–92 % (4 bits) | 161/164 (98,17 %) | +1,2 pp frente a 8 bits |
| GPQA-Diamond (198 tareas, pass@1) | — | 161/198 (81,31 %) | — |
| AIME 2026 (30 tareas, pass@1) | — | 24/30 (80,00 %) | — |
| Codificación, agentes y seguridad (34 repos) | 9/34 (26,5 %) | 18/34 (52,9 %) | 2,00× |
| Suite completa de 46 tareas | 11/46 (23,9 %) | 20/46 (43,5 %) | 1,82× |
| Parcheo de código seguro (6 repos) | 1/6 (16,7 %) | 4/6 (66,7 %) | 4,00× |
| Auditorías de seguridad `bughunt` | 0/6 (0,0 %) | 2/6 (33,3 %) | primeros aciertos |
| Finalizaciones limpias (`finished`) | 8/46 (17,4 %) | 21/46 (45,7 %) | 2,63× |
| Tokens medios de salida (34 tareas de código) | 16,63 ktok | 12,65 ktok | -24 % |
| Tasa de error de herramienta (44/46 tareas) | 1,21 % | 0,42 % | -65 % |
| Velocidad local (AMD Strix Halo, DFlash2) | ~69–87 tok/s | 68,9–105 tok/s (155 agregado con 4 agentes) | prefill 2.080 tok/s |

Advertencia del autor: los archivos GGUF del repositorio corresponden a la versión v3, no a v4, e incluyen un pequeño adaptador de estilo; una ejecución publicada del Q8 obtuvo 81,3 % en GPQA.

## Requisitos de hardware

- El repositorio ocupa 965,1 GB, aunque el GGUF principal (Q8_0 + BF16 PLE) se indica en 72,91 GiB en la model card; el resto es corpus de adaptadores y ficheros auxiliares.
- VRAM/RAM estimada para el GGUF Q8_0: entorno a 73 GiB de memoria gravable al cargarlo en memoria; en una GPU discreta con 80 GB (A100 80GB o H100 80GB) cabría con margen estrecho, y no cabe en GPUs de consumo de 24 GB (RTX 4090) ni en 48 GB sin cuantización adicional.
- Compatibilidad recomendada: AMD MI300X (validado con vLLM), GPU con 80 GB o más de VRAM, o equipos con memoria unificada amplia como AMD Strix Halo (velocidad documentada de 68,9–105 tok/s y prefill de 2.080 tok/s con DFlash2).
- Opciones de despliegue: vLLM (validado en MI300X), llama.cpp y Ollama para GGUF; también endpoints compatibles (etiqueta `endpoints_compatible`).
- Latencia y throughput: el autor reporta 68,9–105 tok/s en local y 155 tok/s agregados con 4 agentes, además de un prefill de 2.080 tok/s. En MI300X no se publican cifras de throughput.
- Si se quisiera usar en una RTX 4090 de 24 GB o similar, habría que recurrir a cuantizaciones más agresivas (Q4_K_M o inferiores) no publicadas en este repositorio, con la consiguiente pérdida de calidad.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento destacado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (Qwen4-35B-A3B-Swift-DeepSeekV4.1-FLASH-1214-Distill-Uncensored-Q8_0-BF16PLE) | 35B totales / 3B activos (no verificado) | No disponible | HumanEval 96,5 % (v4), GPQA 80,6 %, AIME 77,8 % | Apache 2.0 | Hugging Face, 142.351 descargas, 45 likes |
| Base Qwen4 (`base_pipe`) | 35B totales / 3B activos | No disponible | HumanEval 97,0 % en 8 bits, 91–92 % en 4 bits | No disponible en la información | No disponible |
| `ukisai/Swift-Qwen4-35B-A3B` | 35B totales / 3B activos | No disponible | HumanEval 95,9 %, GPQA 81,5 %, AIME 76,7 % | No disponible en la información | Hugging Face |

Nota: los datos de rendimiento de los tres modelos proceden de evaluaciones del mismo autor y no son directamente comparables entre cuantizaciones.

## Limitaciones y advertencias

- El autor reconoce que el adaptador v4 no supera al modelo base Swift en las pruebas realizadas; las diferencias están dentro del margen de aleatoriedad estadística.
- Los archivos GGUF publicados en el repositorio corresponden a la versión v3, no a v4; las métricas de v4 no deben asumirse para el Q8 disponible.
- El repositorio ocupa 965,1 GB, lo que complica su descarga y almacenamiento en entornos domésticos; debe seleccionarse el GGUF específico.
- El modelo solo declara inglés; no se garantiza calidad en castellano ni en otros idiomas.
- La orientación «uncensored» puede aumentar el riesgo de respuestas inapropiadas o dañinas, y reduce la utilidad en entornos regulados.
- Riesgo de alucinación presente como en cualquier LLM; la model card no documenta estudios de alucinación.
- Los benchmarks provienen de una evaluación única del autor con muestras pequeñas (una ejecución en 46 tareas, tres ejecuciones en HumanEval/GPQA/AIME), sin intervalos de confianza publicados.
- La tasa de éxito en tareas agénticas y de seguridad es de 18/34 y 2–4/6, por lo que no se recomienda su uso autónomo en producción sin supervisión.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base `ukisai/Swift-Qwen4-35B-A3B` no tiene licencia documentada en la información disponible; conviene verificarla antes de uso comercial.
- El número de parámetros (35B totales, 3B activos) no está verificado y proviene de la nomenclatura del modelo.

## Enlaces

- [Hugging Face: jadaspecialist/Qwen4-35B-A3B-Swift-DeepSeekV4.1-FLASH-1214-Distill-Uncensored-Q8_0-BF16PLE](https://huggingface.co/jadaspecialist/Qwen4-35B-A3B-Swift-DeepSeekV4.1-FLASH-1214-Distill-Uncensored-Q8_0-BF16PLE)
- [Modelo base: ukisai/Swift-Qwen4-35B-A3B](https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B)
- [Dataset: jadaspecialist/DeepSeek-V4.1-Flash-Agentic-Reasoning-Traces](https://huggingface.co/datasets/jadaspecialist/DeepSeek-V4.1-Flash-Agentic-Reasoning-Traces)
- [Blog interactivo del autor](https://jadaspecialistblog.vercel.app)
- [Entrada del blog sobre v4](https://jadaspecialistblog.vercel.app/v4/)
- [Repositorio GitHub con scripts y configuraciones](https://github.com/dufleuvecontact-cmd/qwen4-swift-max-v3)
