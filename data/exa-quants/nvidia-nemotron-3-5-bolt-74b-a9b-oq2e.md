# exa-quants/NVIDIA-Nemotron-3.5-Bolt-74B-A9B-oQ2e

## Resumen

NVIDIA-Nemotron-3.5-Bolt-74B-A9B-oQ2e es una cuantización de 2 bits del modelo NVIDIA Nemotron 3.5 Bolt 74B-A9B, publicada por el usuario exa-quants mediante la herramienta oMLX v0.8.6rc2. Se trata de un modelo vision-language de razonamiento orientado a chat, programación y tareas de agente, con una arquitectura híbrida Mamba-2/Transformer con mezcla de expertos (MoE) de 74.890 millones de parámetros totales y 9.000 millones activos por token, y una ventana de contexto de 256.000 tokens.

La cuantización reduce el peso en disco a 27,52 GiB (29,5 GB) frente al modelo BF16 original, manteniendo el torre de visión (C-RADIO v4-H) y su proyector en BF16. Solo los expertos enrutados se reducen a 2 bits; el resto de componentes se mantiene entre 3 y 8 bits según un planificador de sensibilidad calibrado con imatrix. Es relevante porque permite ejecutar un modelo de 74B con capacidades multimodales y de razonamiento en equipos con memoria muy limitada, dentro del ecosistema MLX de Apple Silicon.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Híbrida Mamba-2/Transformer con MoE (nemotron_h_omni) |
| Parámetros totales | 74,89B |
| Parámetros activos | 9B |
| Longitud de contexto | 256K tokens |
| Tipos de cuantización | oQ2e (2 bits en expertos enrutados, 3-8 bits en resto, BF16 en routers, normas, torre de visión y proyector) |
| Idiomas soportados | no disponible |
| Licencia | OpenMDW-1.1 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo base es una arquitectura híbrida que combina 40 capas de mezcladores Mamba-2 con 8 capas de atención Transformer y capas MoE que contienen entre 240 y 496 expertos enrutados por capa (13.824 en total, 9 activos por token). Incluye un experto compartido de 1,76B de parámetros y un torre de visión C-RADIO v4-H con su proyector para entrada de imagen y vídeo. El modelo acepta texto, imagen y vídeo como entrada.

Esta versión oQ2e es una cuantización post-entrenamiento de los pesos BF16 originales de NVIDIA (revisión `e09a4ced`), no una cuantización derivada del build de 24 GB de NVIDIA. El cuantizador oMLX v0.8.6rc2 aplica precisión mixta calibrada con imatrix sobre el dataset `oqe_code_multilingual` (128 muestras × 512 tokens). Los expertos enrutados (66,14B) se cuantizan a 2 bits afines con grupo 64 y ponderación imatrix; los mezcladores Mamba-2 (4,39B) a 6 bits con 23 de 80 proyecciones a 8 bits; el experto compartido a 8 bits; las proyecciones latentes MoE y de atención a 3-8 bits; los embeddings a 8 bits y la cabeza de salida a 5 bits. Los routers, normas, torre de visión y proyector permanecen en BF16.

## Capacidades

- Generación de texto con modo de razonamiento activado por defecto (etiquetas think); se puede desactivar mediante `chat_template_kwargs: {"enable_thinking": false}`.
- Razonamiento multi-paso y tareas de agente.
- Generación y asistencia de código.
- Comprensión de imagen y vídeo (pipeline image-text-to-text).
- Conversación multi-turno con contexto de hasta 256K tokens.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Decodificación especulativa mediante el drafter LiLiCorr de NVIDIA (requiere motor con soporte LiLiCorr; el modelo no tiene cabeza MTP).

## Casos de uso

- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto largo gracias a su ventana de 256K tokens, manteniendo el hilo de la conversación y consultando historial extenso sin truncar.
- Generación de código en producción: su orientación a programación y razonamiento permite integrarlo en pipelines de revisión de código o generación de parches, siempre que el motor soporte el formato MLX.
- Análisis de documentos con imágenes: al aceptar imagen y texto, puede extraer información de capturas, diagramas o documentos escaneados y responder preguntas sobre ellos.
- Procesamiento de vídeo para resumen: la entrada de vídeo permite generar descripciones o extraer eventos de clips cortos en flujos de análisis de contenido.
- Asistentes de agente autónomo: el modo de razonamiento y el contexto largo lo hacen adecuado para tareas de varios pasos donde el agente debe planificar y ejecutar con historial extenso.
- Despliegue en estaciones de trabajo Apple Silicon: al estar en formato MLX y ocupar 27,52 GiB, permite ejecutar un modelo de 74B en equipos con memoria unificada de 32 GB o superior, algo inviable con el BF16 original.
- Investigación en cuantización extrema: sirve como referencia para evaluar el impacto de 2 bits en expertos enrutados frente a cuantizaciones de mayor precisión (oQ4e, oQ6e, oQ8e).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card remite a la ficha de NVIDIA del modelo base para benchmarks, datos de entrenamiento y uso previsto.

## Requisitos de hardware

- VRAM/memoria estimada: 27,52 GiB en disco; se necesita memoria unificada suficiente para cargar los pesos más la caché KV y activaciones, por lo que se recomienda al menos 32 GB de memoria unificada en Apple Silicon.
- GPU recomendadas: equipos Apple Silicon con memoria unificada (MLX no está pensado para CUDA); no disponible información sobre GPUs NVIDIA para este formato.
- Cabe en consumer GPU: no en GPUs consumer convencionales por el formato MLX; en Apple Silicon de 32 GB o más sí es viable.
- Opciones de despliegue: oMLX (aplicación y librería MLX); no disponible para vLLM, llama.cpp, Ollama o TGI en este formato.
- Latencia y throughput: no disponibles en la información proporcionada.
- Decodificación especulativa: requiere un motor con soporte LiLiCorr y el drafter NVIDIA-Nemotron-3.5-Bolt-74B-A9B-24GB-LiLiCorr-MLX.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| NVIDIA-Nemotron-3.5-Bolt-74B-A9B-oQ2e | 74,89B (9B activos) | 256K | OpenMDW-1.1 | MLX safetensors, 2 bits | Hugging Face (exa-quants) |
| NVIDIA-Nemotron-3.5-Bolt-74B-A9B-BF16 | 74,89B (9B activos) | 256K | OpenMDW-1.1 | BF16 | Hugging Face (nvidia) |
| NVIDIA-Nemotron-3.5-Bolt-74B-A9B-oQ4e | 74,89B (9B activos) | 256K | OpenMDW-1.1 | MLX safetensors, 4 bits | Hugging Face (exa-quants) |
| NVIDIA-Nemotron-3.5-Bolt-74B-A9B-oQ8e | 74,89B (9B activos) | 256K | OpenMDW-1.1 | MLX safetensors, 8 bits | Hugging Face (exa-quants) |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- La cuantización a 2 bits en los expertos enrutados puede degradar la calidad frente al BF16 original; la propia model card recomienda usar una precisión superior cuando la memoria lo permita.
- Es una cuantización post-entrenamiento, no QAT; el build de 24 GB de NVIDIA alcanza 2 bits mediante entrenamiento con cuantización, por lo que no son equivalentes.
- El modelo razona por defecto (etiquetas think), lo que incrementa el consumo de tokens y la latencia si no se desactiva explícitamente.
- Licencia OpenMDW-1.1 heredada del modelo original; es necesario revisar sus términos para uso comercial.
- Formato MLX: no es directamente desplegable en infraestructura CUDA sin conversión.
- Riesgo de alucinación inherente a modelos de lenguaje; no se han publicado evaluaciones específicas de esta cuantización.
- Idiomas soportados no disponibles; no se puede garantizar cobertura multilingüe.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validación comunitaria.
- El recuento de parámetros no está verificado según la información de Hugging Face.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/exa-quants/NVIDIA-Nemotron-3.5-Bolt-74B-A9B-oQ2e
- Modelo base BF16: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Bolt-74B-A9B-BF16
- Cuantización oQ8e: https://huggingface.co/exa-quants/NVIDIA-Nemotron-3.5-Bolt-74B-A9B-oQ8e
- Cuantización oQ6e: https://huggingface.co/exa-quants/NVIDIA-Nemotron-3.5-Bolt-74B-A9B-oQ6e
- Cuantización oQ4e: https://huggingface.co/exa-quants/NVIDIA-Nemotron-3.5-Bolt-74B-A9B-oQ4e
- Drafter LiLiCorr MLX: https://huggingface.co/exa-quants/NVIDIA-Nemotron-3.5-Bolt-74B-A9B-24GB-LiLiCorr-MLX
- Herramienta oMLX: https://github.com/jundot/omlx
- Licencia OpenMDW-1.1: https://openmdw.ai/license/1-1/
