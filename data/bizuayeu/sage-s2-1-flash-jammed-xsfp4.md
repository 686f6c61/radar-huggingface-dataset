# Bizuayeu/Sage-S2.1-Flash-Jammed-XSFP4

## Resumen

Sage-S2.1-Flash Jammed XSFP4 es un checkpoint derivado y cuantizado del modelo multimodal `internlm/Sage-S2.1-Flash`, publicado por el usuario Bizuayeu (no es un lanzamiento oficial de InternLM ni de Shanghai AI Laboratory). Su objetivo es reducir el peso del modelo base para que pueda servirse en sistemas GB10 (clase DGX Spark) mediante TensorFold, aplicando en un único checkpoint seis técnicas de compresión distintas: expertos enrutados en 4 bits, atención FP8 oficial, BF16 para el resto y codificación sin pérdidas DFloat11 en 150 matrices.

El modelo mantiene la arquitectura del base (pipeline image-text-to-text, familia GLM-5 según los tags) con 333.160.868.078 parámetros totales y un repositorio de 176,7 GB repartido en 149 archivos, incluyendo un drafter DFlash2 de 2,34 GB. Frente a la variante Mixed NVFP4 del mismo autor (183,8 GB), este checkpoint ahorra unos 7 GB y deja más memoria libre por máquina en despliegues tensor-parallel de 2 y 3 nodos.

Es relevante ahora porque demuestra un enfoque de cuantización mixta agresiva (4 bits en expertos, FP8 en atención, BF16 selectivo y DFloat11) con métricas de fidelidad respecto a BF16 publicadas (KL 0,0454, acuerdo top-1 del 93,36%). Su principal caveat es operativo: a fecha de la model card, ningún release de TensorFold lo lee y requiere dos pull requests abiertos (#3680 y #3807) para funcionar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (familia GLM-5, tag `glm5_next`), con atención MLA y KDA, capa MTP y torre de visión |
| Parametros totales | 333.160.868.078 |
| Parametros activos | no disponible |
| Longitud de contexto | Hasta 1.048.576 tokens probados en serving (ventana de 40.960 tokens en las pruebas de TP=2) |
| Tipos de cuantizacion | Mixta: 4 bits en expertos enrutados (bloques de 32, escala E4M3, marca +5 sobre −0 de E2M1, suavizado aprendido), FP8 en atención MLA y expertos compartidos, BF16 en el resto, DFloat11 sin pérdidas en 150 matrices |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (149 archivos) |

## Arquitectura y entrenamiento

El checkpoint hereda la arquitectura del modelo base `internlm/Sage-S2.1-Flash`: un transformer con mezcla de expertos (MoE) que combina atención MLA y KDA, una capa MTP (multi-token prediction) y una torre de visión, lo que explica su pipeline `image-text-to-text`. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO; esos datos corresponden al modelo base y no se detallan en la información proporcionada.

La innovación técnica de este checkpoint es exclusivamente de compresión. Los expertos enrutados de las capas 3 a 44 (157,06 GB, el 88,9% del peso) se almacenan en 4 bits con códigos NVFP4_NZ5, una escala E4M3 cada 32 pesos en formato CSF0 y factores de suavizado aprendidos sobre texto de calibración. La atención MLA y los expertos compartidos (2,29 GB) conservan los bytes FP8 del release oficial, y el resto va en BF16 (5,05 GB), con 150 matrices codificadas en DFloat11 y decodificadas al cargar. Incluye un drafter DFlash2 para decodificación especulativa. No hay entrenamiento adicional: es un derivado de cuantización.

## Capacidades

- Generación de texto y conversación multi-turno, con pipeline declarado `image-text-to-text`.
- Procesamiento de imágenes mediante torre de visión integrada (cargable de forma opcional en serving).
- Razonamiento multi-paso y soporte de agentes, evidenciado por la evaluación con tool-eval-bench 3.0.0 (puntuaciones de 94 a 96 reportadas).
- Decodificación especulativa mediante el drafter DFlash2 incluido y la capa MTP del modelo base.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Modo thinking: no disponible en la información proporcionada.
- Tool calling / function calling: implícito por las evaluaciones de tool-eval-bench, sin detalle de formato en la model card.

## Casos de uso

- Despliegue en clústeres de dos GB10 (DGX Spark): el checkpoint está dimensionado para tensor-parallel de 2 nodos, ocupando 86,14 GiB en la primera máquina y dejando al menos 12,25 GiB libres, lo que permite servir el modelo en hardware de borde de gama alta.
- Investigación de formatos de cuantización de 4 bits: sirve como caso de estudio completo con suavizado, bloques de 32, CSF0 y la marca +5, con métricas de fidelidad frente a BF16 y frente a Mixed NVFP4 en las mismas posiciones.
- Agentes con ventanas de contexto muy largas: las pruebas con 1.048.576 tokens de ventana, cuatro streams y torre de visión cargada demuestran viabilidad para pipelines de agentes que acumulan historial extenso.
- Generación de código interactiva: con el drafter DFlash2 alcanza 42,5–42,7 tok/s en una petición greedy de código, adecuado para asistentes de programación en entornos con recursos limitados.
- Procesamiento de documentos con imagen y texto: la torre de visión y el contexto largo permiten tareas de extracción y resumen sobre documentos escaneados o capturas.
- Evaluación comparativa de engines de inferencia: útil para validar TensorFold con los PR #3680 y #3807, midiendo latencia de prompt frío y throughput frente a Mixed NVFP4.

## Benchmarks y rendimiento

| Metrica | Jammed XSFP4 | Mixed NVFP4 |
|---|---|---|
| KL frente a BF16 (PyTorch) | 0,0454 | 0,0426 |
| Acuerdo top-1 (PyTorch) | 93,36% | 93,56% |
| Tamano del checkpoint | 176,7 GB | 183,8 GB |
| Memoria en primera máquina (TP=2) | 86,14 GiB | 92,51 GiB |
| Memoria libre por máquina (TP=2) | ≥12,25 GiB | 8,54 GiB |
| Decode sin drafts | 4,3% más lento | referencia |
| Prompt frío de 38.400 tokens | sin diferencia apreciable | referencia |
| Prompt frío de 9.600 tokens | ~1% más lento (3 de 4 pares) | referencia |
| Petición greedy de código con drafter | 42,5–42,7 tok/s | 36,4–38,4 tok/s (con MTP) |
| tool-eval-bench 3.0.0 | 94–96 | no disponible |

No se han publicado resultados de benchmarks académicos (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: 176,7 GB de pesos totales; en TP=2 el modelo ocupa 86,14 GiB en la primera máquina.
- GPU recomendadas: sistemas GB10 (clase DGX Spark), al menos dos unidades; el autor indica explícitamente que no es viable con una sola GB10.
- Cabe en consumer GPU: no; el tamaño y el formato mixto están pensados para GB10 en tensor-parallel.
- Opciones de despliegue: TensorFold compilado con los PR #3680 (MLPs densos BF16) y #3807 (DFloat11) fusionados, sobre `main` en el commit `e3fb56cb09`; ningún release (incluido 1.3.0) lo lee todavía. Alternativa lista para producción: Mixed NVFP4 con TensorFold 1.2.9.
- Latencia y throughput: 42,5–42,7 tok/s con drafter DFlash2 en petición greedy de código; prompts fríos de 38.400 tokens sin penalización medible y de 9.600 tokens ~1% más lentos; decode sin drafts 4,3% más lento que Mixed NVFP4.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / tamano | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sage-S2.1-Flash Jammed XSFP4 | 333,2 B | hasta 1.048.576 tokens probados | Mixto 4-bit/FP8/BF16 + DFloat11, 176,7 GB | MIT | Requiere PRs abiertos de TensorFold |
| Sage-S2.1-Flash Mixed NVFP4 | 333,2 B (base) | no disponible | NVFP4 mixto, 183,8 GB | MIT | TensorFold 1.2.9 |
| Sage-S2.1-Flash (base) | 333,2 B | no disponible | BF16, 643 GB | MIT (según derivado) | Hugging Face |
| Sage-S2.1-Flash-FP8 | 333,2 B | no disponible | FP8, 328,5 GB | MIT (según derivado) | Hugging Face |

## Limitaciones y advertencias

- No es un lanzamiento oficial de InternLM, Shanghai AI Laboratory, Z.AI, NVIDIA ni incoai; es un derivado de la comunidad.
- Ningún release de TensorFold lo sirve a fecha de la model card (2026-11-20); requiere compilar con dos PRs abiertos, lo que introduce riesgo de cambios no consolidados en producción.
- No cabe en una sola GB10: el despliegue mínimo realista es TP=2.
- Ligera pérdida de fidelidad frente a BF16 (KL 0,0454, top-1 93,36%) y frente a Mixed NVFP4 (KL 0,0426), con decode un 4,3% más lento sin drafts.
- Idiomas soportados no documentados; no se puede garantizar cobertura multilingüe.
- Riesgo de alucinación y sesgos del modelo base no evaluados en la información disponible.
- La licencia MIT se declara en el derivado, pero conviene verificar las condiciones del modelo base y del release FP8 del que se reutilizan bytes.
- El nombre omite el sufijo NZ5 aunque la marca +5 está aplicada, lo que puede confundir en la selección de checkpoints.

## Enlaces

- Hugging Face: https://huggingface.co/Bizuayeu/Sage-S2.1-Flash-Jammed-XSFP4
- Modelo base: https://huggingface.co/internlm/Sage-S2.1-Flash
- Base FP8: https://huggingface.co/internlm/Sage-S2.1-Flash-FP8
- Variante Mixed NVFP4: https://huggingface.co/Bizuayeu/Sage-S2.1-Flash-Mixed-NVFP4
- Checkpoints GLM-5.3-Flash XSFP4: https://huggingface.co/Bizuayeu/GLM-5.3-Flash-XSFP4
- Checkpoint Jammed XSFP4: https://huggingface.co/Bizuayeu/GLM-5.3-Flash-Jammed-XSFP4
- Checkpoint Jammed XSFP4 NZ5: https://huggingface.co/Bizuayeu/GLM-5.3-Flash-Jammed-XSFP4-NZ5
- PR TensorFold #3680: https://github.com/ashhart/TensorFold/pull/3680
- PR TensorFold #3807: https://github.com/ashhart/TensorFold/pull/3807
- Paper referenciado (arXiv 2504.11651): https://arxiv.org/abs/2504.11651
- Paper referenciado (arXiv 2501.04052): https://arxiv.org/abs/2501.04052
