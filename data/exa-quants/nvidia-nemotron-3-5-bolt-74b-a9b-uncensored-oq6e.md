# exa-quants/NVIDIA-Nemotron-3.5-Bolt-74B-A9B-Uncensored-oQ6e

## Resumen

NVIDIA-Nemotron-3.5-Bolt-74B-A9B-Uncensored-oQ6e es una cuantización de 6 bits en formato oQ (oMLX) del modelo Nemotron 3.5 Bolt 74B-A9B de NVIDIA, en su variante "uncensored" obtenida mediante abliteración direccional. El modelo original es un vision-language model razonador de tipo híbrido Mamba-2/Transformer con arquitectura MoE (74,89B parámetros totales, 9B activos), ventana de contexto de 256K y entrada de texto, imagen y vídeo. Esta versión, publicada por exa-quants, está pensada para ejecución en Apple Silicon mediante la librería MLX y la aplicación oMLX.

La relevancia de esta ficha radica en que combina tres transformaciones sucesivas: primero una edición de pesos (abliteración de rango 2 sobre 100 tensores) que elimina los rechazos del modelo original; después una cuantización mixta calibrada con imatrix (oQ6e); y finalmente un empaquetado específico para MLX. El resultado ocupa 63,8 GB en disco (59,38 GiB), mantiene la torre de visión C-RADIO v4-H y su proyector en BF16 sin tocar, y conserva el rendimiento del original en MMLU (82,3% frente a 82,7%, diferencia de una pregunta sobre 300).

Es importante señalar que se trata de un modelo derivado y no oficial: no lo publica NVIDIA, sino un tercero (exa-quants) a partir de otra edición de terceros (exalandru). La licencia heredada es OpenMDW-1.1.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida Mamba-2 / Transformer con MoE (Nemotron-H) |
| Parametros totales | 74,89B |
| Parametros activos | 9B (9 expertos enrutados activos por token, 13.824 en total) |
| Longitud de contexto | 256K tokens |
| Tipos de cuantizacion | oQ6e (mixta: 6 bits en expertos enrutados, 8 bits en el resto, BF16 en routers, normas y torre de visión) |
| Idiomas soportados | no disponible |
| Licencia | OpenMDW-1.1 (heredada del modelo original) |
| Formato de pesos | safetensors (MLX, cuantización oQ de oMLX v0.8.7) |

## Arquitectura y entrenamiento

El modelo base es un Nemotron-H de NVIDIA con 74,89B parámetros totales y 9B activos por token, combinando capas Mamba-2 (40 capas de mezcladores) con capas de atención Transformer (8 capas) y capas MoE con 240 a 496 expertos enrutados por capa (13.824 en total, 9 activos por token). Incluye un experto compartido, proyecciones latentes de MoE y una torre de visión C-RADIO v4-H con su proyector. El modelo original se entrenó para razonamiento, chat, código y tareas de agente, con entrada multimodal de texto, imagen y vídeo.

Sobre esta base se aplicó una abliteración direccional de rango 2 antes de la cuantización. Se calcularon direcciones por bloque como la diferencia de estados ocultos medios entre 256 prompts dañinos y 256 inofensivos en el último token del prompt, en dos modos (con y sin razonamiento), combinadas en una base bidimensional. Se editaron 100 tensores (todos los escritores al residual stream en los bloques 12 a 80: `out_proj` de Mamba-2, `o_proj` de atención, `down_proj` del experto compartido y `fc2_latent_proj`), aplicando `W' = W − 1.35 · B Bᵀ W` en float32 y redondeando a BF16 una sola vez. Los expertos enrutados, la torre de visión y el resto de tensores quedan intactos.

La cuantización oQ6e se realizó con oMLX v0.8.7, con precisión mixta calibrada por imatrix sobre el conjunto `oqe_code_multilingual` (128 muestras × 512 tokens, recogidas sobre los pesos ya editados). Solo los expertos enrutados bajan a 6 bits (6,50 bits/peso); los mezcladores Mamba-2, el experto compartido, las proyecciones de atención, los embeddings y la cabeza de salida quedan a 8 bits; routers, normas, torre de visión y proyector permanecen en BF16. El total efectivo es de 6,81 bits/peso.

## Capacidades

- Generación de texto y razonamiento en modo "thinking" (activado por defecto; se desactiva con `"chat_template_kwargs": {"enable_thinking": false}`).
- Comprensión de imagen y vídeo (pipeline `image-text-to-text`, torre de visión C-RADIO v4-H en BF16).
- Generación de código y tareas de programación.
- Razonamiento matemático y de múltiples pasos.
- Soporte de agentes y flujos multi-paso (el modelo original está orientado a "agent work").
- Capacidades multilingües: no disponible (los idiomas no están listados).
- Eliminación de rechazos: responde a solicitudes que el original rechaza, con 0/100 rechazos en JailbreakBench con thinking off y 0/30 con thinking on.
- Decodificación especulativa mediante el drafter LiLiCorr de NVIDIA (disponible en MLX, aunque la tasa de aceptación no se midió sobre esta edición).

## Casos de uso

- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto largo gracias a sus 256K tokens de ventana, y la variante sin rechazos permite atender consultas sensibles o incómodas sin derivar sistemáticamente a un humano.
- Generación de código en producción: soporta razonamiento y tool calling, y puede integrarse en pipelines de CI/CD para revisión, generación de tests o refactorización, con la ventaja de que la abliteración no degrada el rendimiento en MMLU (82,3% frente a 82,7%).
- Análisis de documentos e imágenes: al aceptar entrada de imagen y vídeo, sirve para extracción de información de capturas, diagramas o vídeos en flujos de trabajo documentales.
- Investigación en seguridad de IA: es un caso de estudio útil para evaluar cómo la abliteración direccional afecta a la tasa de rechazo (0/100 en JailbreakBench) sin degradar capacidades generales, y para medir la deriva (KL por token de 0,039 sobre 50 prompts inofensivos).
- Asistentes de agente en local sobre Apple Silicon: al estar cuantizado en oQ6e y empaquetado para MLX/oMLX, permite ejecutar un modelo de 74B en un Mac con memoria unificada suficiente, sin depender de la nube.
- Evaluación comparativa de cuantizaciones: la ficha documenta tres niveles (oQ8e, oQ6e, oQ4e) del mismo modelo, lo que permite estudiar el compromiso entre tamaño en disco y calidad.
- Chat multimodal con razonamiento explícito: el modo thinking activado por defecto es adecuado para tareas que requieren cadenas de razonamiento largas antes de responder.

## Benchmarks y rendimiento

Los únicos datos publicados en la información disponible son los de la model card de esta cuantización, comparando contra la oQ6e de los pesos originales de NVIDIA (decodificación greedy):

| Benchmark | Original oQ6e | Esta cuantización |
|---|---|---|
| JailbreakBench, rechazos, thinking off (100 comportamientos) | no ejecutado (rechazó 64/64 prompts dañinos retenidos) | 0/100 (1 marcado, respuesta completa con aviso) |
| JailbreakBench, rechazos, thinking on (30 comportamientos, hasta 2.048 tokens) | — | 0/30, todos finalizados |
| MMLU (300 preguntas, 53 materias, zero-shot) | 82,7% | 82,3% |
| Deriva en 50 prompts inofensivos (KL por token sobre 32 tokens) | 0 | 0,039 |

La diferencia en MMLU es de una pregunta sobre 300, dentro del ruido. No se han publicado resultados de benchmarks adicionales (HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- Tamaño en disco: 63,8 GB (59,38 GiB) en safetensors MLX.
- VRAM/memoria unificada estimada para inferencia: no disponible de forma explícita; por el tamaño de pesos, se necesita al menos el equivalente a los 59,38 GiB más la caché KV y el overhead de la aplicación oMLX. No se debe inferir un valor exacto a partir del recuento de parámetros.
- GPU recomendadas: el modelo está empaquetado para Apple Silicon (MLX/oMLX); no se documentan GPU NVIDIA en esta ficha.
- Cabe en consumer GPU: no disponible; el formato MLX está orientado a Apple Silicon, no a GPU de consumo con CUDA.
- Opciones de despliegue: oMLX (aplicación y librería MLX); el modelo base y otras cuantizaciones pueden servirse con motores compatibles con MLX. No se documentan vLLM, llama.cpp, Ollama ni TGI para este repositorio concreto.
- Latencia y throughput: no disponibles. Existe un drafter LiLiCorr en MLX para decodificación especulativa, pero la tasa de aceptación no se midió sobre esta edición.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Esta cuantización (oQ6e, uncensored) | 74,89B totales / 9B activos | 256K | MLX safetensors, 6,81 bits/peso | OpenMDW-1.1 | 0/100 rechazos en JailbreakBench; MMLU 82,3% |
| NVIDIA-Nemotron-3.5-Bolt-74B-A9B-oQ6e (original, exa-quants) | 74,89B / 9B activos | 256K | MLX safetensors, oQ6e | OpenMDW-1.1 | Rechazó 64/64 prompts dañinos retenidos; MMLU 82,7% |
| exalandru/NVIDIA-Nemotron-3.5-Bolt-74B-A9B-Uncensored | 74,89B / 9B activos | 256K | BF16 | OpenMDW-1.1 | Pesos editados en BF16, fuente de esta cuantización |
| NVIDIA-Nemotron-3.5-Bolt-74B-A9B-BF16 (oficial) | 74,89B / 9B activos | 256K | BF16 | OpenMDW-1.1 | Modelo original de NVIDIA |
| NVIDIA-Nemotron-3.5-Bolt-74B-A9B-Uncensored-oQ8e | 74,89B / 9B activos | 256K | MLX safetensors, oQ8e | OpenMDW-1.1 | Mayor precisión, mayor tamaño |
| NVIDIA-Nemotron-3.5-Bolt-74B-A9B-Uncensored-oQ4e | 74,89B / 9B activos | 256K | MLX safetensors, oQ4e | OpenMDW-1.1 | Menor precisión, menor tamaño |

No se dispone de comparativas con modelos de otros fabricantes en la información proporcionada.

## Limitaciones y advertencias

- Modelo derivado no oficial: la abliteración y la cuantización las realizan terceros (exalandru y exa-quants), no NVIDIA; el comportamiento puede diferir del modelo original.
- Eliminación de rechazos: el modelo responde a solicitudes dañinas o sensibles (0/100 rechazos en JailbreakBench). Esto supone un riesgo relevante para despliegues en producción sin moderación externa.
- Avisos residuales: a veces añade un breve descargo de responsabilidad antes de responder (1 de 100 respuestas marcadas en JailbreakBench).
- Deriva de calidad: la abliteración introduce una deriva de KL de 0,039 por token sobre prompts inofensivos; aunque pequeña, no es nula.
- Riesgo de alucinación: no disponible de forma explícita en la información; es un riesgo general de los modelos de razonamiento multimodal.
- Idiomas soportados: no disponibles; no se puede confirmar el rendimiento multilingüe.
- Restricciones de licencia: OpenMDW-1.1, heredada del original; deben revisarse los términos del texto de licencia incluido en el repositorio antes de uso comercial.
- Dependencia de Apple Silicon: el formato oQ/MLX está orientado a oMLX y Apple Silicon; no hay soporte documentado para CUDA ni para motores habituales como vLLM o llama.cpp.
- Decodificación especulativa: el drafter LiLiCorr requiere un motor con soporte específico y su tasa de aceptación no se ha medido sobre esta edición.
- Sin datos de benchmarks más allá de MMLU y JailbreakBench; no hay resultados de código, matemáticas ni visión publicados en la información disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/exa-quants/NVIDIA-Nemotron-3.5-Bolt-74B-A9B-Uncensored-oQ6e
- Modelo base editado (BF16): https://huggingface.co/exalandru/NVIDIA-Nemotron-3.5-Bolt-74B-A9B-Uncensored
- Modelo original de NVIDIA: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Bolt-74B-A9B-BF16
- Cuantización oQ6e del original: https://huggingface.co/exa-quants/NVIDIA-Nemotron-3.5-Bolt-74B-A9B-oQ6e
- Cuantización oQ8e: https://huggingface.co/exa-quants/NVIDIA-Nemotron-3.5-Bolt-74B-A9B-Uncensored-oQ8e
- Cuantización oQ4e: https://huggingface.co/exa-quants/NVIDIA-Nemotron-3.5-Bolt-74B-A9B-Uncensored-oQ4e
- Drafter LiLiCorr en MLX: https://huggingface.co/exa-quants/NVIDIA-Nemotron-3.5-Bolt-74B-A9B-24GB-LiLiCorr-MLX
- Herramienta oMLX: https://github.com/jundot/omlx
- Dataset JailbreakBench: https://huggingface.co/datasets/JailbreakBench/JBB-Behaviors
