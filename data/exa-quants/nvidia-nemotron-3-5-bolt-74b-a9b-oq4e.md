# exa-quants/NVIDIA-Nemotron-3.5-Bolt-74B-A9B-oQ4e

## Resumen

NVIDIA-Nemotron-3.5-Bolt-74B-A9B-oQ4e es una cuantización de 4 bits del modelo Nemotron 3.5 Bolt 74B-A9B de NVIDIA, publicada por el usuario exa-quants mediante la herramienta oMLX (oQ). El modelo original es un vision-language model de razonamiento orientado a chat, programación y tareas de agente, con arquitectura híbrida Mamba-2/Transformer en configuración MoE: 74.89B parámetros totales, 9B activos y una ventana de contexto de 256K tokens, con entrada de texto, imagen y vídeo.

Esta versión cuantizada reduce el peso en disco a 46.2 GB (43.02 GiB) manteniendo la torre de visión (C-RADIO v4-H) y su proyector en BF16, y aplicando cuantización mixta calibrada con imatrix: solo los expertos enrutados bajan a 4 bits, mientras el resto de componentes se mantienen entre 5 y 8 bits. El resultado es un modelo de 74.89B parámetros con un promedio de 4.93 bits por peso, pensado para ejecutarse en Apple Silicon mediante MLX.

La relevancia de esta ficha radica en que permite ejecutar localmente un modelo de razonamiento multimodal de gran tamaño con una huella de memoria mucho menor que la versión BF16, a costa de una pérdida de precisión controlada y documentada componente a componente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida Mamba-2/Transformer MoE (nemotron_h_omni) |
| Parametros totales | 74.89B |
| Parametros activos | 9B |
| Longitud de contexto | 256K tokens |
| Tipos de cuantizacion | oQ4e: mixta (4 bits en expertos enrutados, 5-8 bits en resto, BF16 en routers, normas, torre de visión y proyector), grupo 64, calibrada con imatrix |
| Idiomas soportados | no disponible |
| Licencia | OpenMDW-1.1 (heredada del modelo original) |
| Formato de pesos | safetensors (MLX), 46.2 GB en disco |

## Arquitectura y entrenamiento

El modelo base es un híbrido Mamba-2/Transformer con arquitectura MoE. Según la model card de la cuantización, el modelo contiene 40 capas con 512 expertos enrutados por capa (66.14B parámetros), 40 capas de mezcladores Mamba-2 (4.39B), un experto compartido (1.76B), proyecciones latentes MoE y atención en 8 capas (0.62B), embeddings y cabeza de salida (1.07B), routers y normas (0.06B), y una torre de visión C-RADIO v4-H con proyector (0.84B). El total asciende a 74.89B parámetros.

La cuantización oQ4e se realizó con oMLX v0.8.6rc2 sobre el release BF16 de NVIDIA (revisión `e09a4ced`), no sobre la versión de 2 bits de 24 GB. El planificador oQ ordena las capas por sensibilidad y mantiene los componentes no críticos en 5-8 bits: expertos enrutados a 4 bits (4.50 bits/peso), mezcladores Mamba-2 a 6 bits con 18 de 80 proyecciones a 8 bits (6.95 bits/peso), experto compartido a 8 bits (8.50 bits/peso), proyecciones latentes y atención a 5-8 bits (6.37 bits/peso), embeddings a 8 bits y cabeza de salida a 6 bits (7.52 bits/peso). La calibración imatrix se hizo con el dataset `oqe_code_multilingual` (128 muestras × 512 tokens).

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo original; la model card remite a la ficha de NVIDIA para esos datos.

## Capacidades

- Generación de texto con modo de razonamiento activado por defecto (etiquetas think); se puede desactivar por petición con `chat_template_kwargs: {enable_thinking: false}`.
- Procesamiento multimodal: entrada de texto, imagen y vídeo (pipeline image-text-to-text), con torre de visión C-RADIO v4-H en BF16.
- Razonamiento multi-paso y tareas de agente, según la descripción del modelo original.
- Programación y generación de código, con calibración de cuantización orientada a código multilingüe.
- Conversación multi-turno con ventana de contexto de 256K tokens.
- Decodificación especulativa compatible mediante el drafter LiLiCorr de NVIDIA en formato MLX (requiere un motor con soporte de LiLiCorr; el modelo no tiene cabeza MTP propia).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.

## Casos de uso

- Asistencia de programación local en Apple Silicon: el modelo puede generar y revisar código con 256K tokens de contexto, ejecutándose en MLX con 43 GiB de pesos, adecuado para entornos de desarrollo sin GPU dedicada.
- Análisis de documentos e imágenes: al conservar la torre de visión en BF16, puede describir y razonar sobre capturas, diagramas o páginas escaneadas en flujos de extracción de información.
- Agentes autónomos de múltiples pasos: su modo de razonamiento por defecto y su contexto de 256K permiten mantener el estado de tareas largas con historial extenso.
- Chat multimodal de atención al cliente: conversaciones multi-turno con entrada de imagen y vídeo, útil para soporte técnico que requiera interpretar capturas del usuario.
- Resumen y análisis de vídeo: el pipeline image-text-to-text admite vídeo como entrada, lo que permite generar resúmenes o responder preguntas sobre clips.
- Evaluación de modelos en investigación: al ser una cuantización documentada componente a componente, sirve para estudiar el impacto de la precisión mixta en modelos MoE híbridos Mamba-2/Transformer.
- Despliegue en portátiles con memoria unificada: con 46.2 GB en disco, cabe en equipos Apple Silicon de gama alta (por ejemplo, configuraciones de 64 GB o más), aunque la VRAM efectiva depende del motor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card de esta cuantización remite a la ficha de NVIDIA para los benchmarks del modelo original.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: aproximadamente 43 GiB de pesos en disco (46.2 GB); con overhead de contexto KV y activaciones, se recomienda al menos 48-64 GB de memoria unificada o VRAM.
- GPU recomendadas: no disponible en la información proporcionada; el formato es MLX, orientado a Apple Silicon (M-series con memoria unificada).
- Cabe en consumer GPU: no disponible; el tamaño de 43 GiB excede la VRAM de GPUs de consumo típicas (RTX 4090 con 24 GB), por lo que requiere memoria unificada de Apple Silicon o GPUs de datacenter.
- Opciones de despliegue: oMLX (app y librería MLX); el drafter LiLiCorr requiere un motor con soporte específico. No se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| NVIDIA-Nemotron-3.5-Bolt-74B-A9B-oQ4e (este) | 74.89B totales / 9B activos | 256K | MLX safetensors, 4.93 bits/peso | OpenMDW-1.1 | Cuantización mixta oQ4e, 43.02 GiB |
| NVIDIA-Nemotron-3.5-Bolt-74B-A9B-oQ6e | 74.89B totales / 9B activos | 256K | MLX safetensors | OpenMDW-1.1 | Mayor precisión, mismo autor |
| NVIDIA-Nemotron-3.5-Bolt-74B-A9B-oQ8e | 74.89B totales / 9B activos | 256K | MLX safetensors | OpenMDW-1.1 | Mayor precisión, mismo autor |
| NVIDIA-Nemotron-3.5-Bolt-74B-A9B-BF16 | 74.89B totales / 9B activos | 256K | BF16 | OpenMDW-1.1 | Modelo base sin cuantizar |
| NVIDIA-Nemotron-3.5-Bolt-74B-A9B-24GB (2 bits) | no disponible | 256K | no disponible | OpenMDW-1.1 | Versión de 2 bits de NVIDIA, no usada como base |

## Limitaciones y advertencias

- La cuantización a 4 bits en expertos enrutados introduce pérdida de precisión frente al BF16; el impacto exacto en benchmarks no está documentado en la información disponible.
- El modelo razona por defecto (etiquetas think), lo que aumenta latencia y consumo de tokens; debe desactivarse explícitamente si no se desea.
- No hay datos sobre sesgos conocidos ni sobre el riesgo de alucinación específico de esta cuantización.
- Idiomas soportados: no disponible; la calibración usó un dataset multilingüe de código, pero no se garantiza cobertura lingüística.
- Licencia OpenMDW-1.1: es necesario revisar sus términos para uso comercial; la model card indica que el texto de la licencia está incluido en el repositorio.
- El formato MLX limita el despliegue a entornos Apple Silicon; no es directamente portable a ecosistemas CUDA sin reconversión.
- La decodificación especulativa requiere un motor con soporte de LiLiCorr y el drafter correspondiente; el modelo no incluye cabeza MTP.
- El recuento de parámetros no está verificado y no debe usarse para inferir el tamaño de pesos o la VRAM.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/exa-quants/NVIDIA-Nemotron-3.5-Bolt-74B-A9B-oQ4e
- Modelo base BF16: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Bolt-74B-A9B-BF16
- Cuantización oQ8e: https://huggingface.co/exa-quants/NVIDIA-Nemotron-3.5-Bolt-74B-A9B-oQ8e
- Cuantización oQ6e: https://huggingface.co/exa-quants/NVIDIA-Nemotron-3.5-Bolt-74B-A9B-oQ6e
- Drafter LiLiCorr en MLX: https://huggingface.co/exa-quants/NVIDIA-Nemotron-3.5-Bolt-74B-A9B-24GB-LiLiCorr-MLX
- Repositorio oMLX: https://github.com/jundot/omlx
- Licencia OpenMDW-1.1: https://openmdw.ai/license/1-1/
