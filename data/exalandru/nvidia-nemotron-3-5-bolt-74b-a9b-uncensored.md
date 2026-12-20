# exalandru/NVIDIA-Nemotron-3.5-Bolt-74B-A9B-Uncensored

## Resumen

NVIDIA-Nemotron-3.5-Bolt-74B-A9B-Uncensored es un ajuste fino derivado del modelo multimodal de NVIDIA Nemotron 3.5 Bolt 74B-A9B, publicado por el usuario exalandru. Se trata de una variante "abliterated" en la que se han eliminado las direcciones de rechazo del modelo original mediante ablación direccional sobre los pesos, manteniendo intacta la arquitectura y la mayor parte de los tensores. El resultado es un modelo que responde a solicitudes que el original rechaza, con un comportamiento general equivalente al de la versión de NVIDIA.

El modelo conserva la arquitectura híbrida Mamba-2 y atención con mezcla de expertos (MoE) del original, con 74.000 millones de parámetros totales, 9.000 millones activos por token y una ventana de contexto de 256.000 tokens. Acepta texto, imagen y vídeo como entrada, y está orientado a uso agéntico local con capacidades de razonamiento (modo thinking activable o desactivable).

Es relevante porque demuestra una técnica reproducible de edición de pesos que elimina el comportamiento de rechazo con una deriva mínima en tareas benignas (MMLU 82,3 % frente a 82,7 % del original) y sin tocar los expertos enrutados ni el codificador visual. La licencia es OpenMDW-1.1, la misma que la del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida Mamba-2 + atención con MoE (LatentMoE), 88 bloques |
| Parametros totales | 74B (recuento sin verificar según Hugging Face) |
| Parametros activos | 9B |
| Longitud de contexto | 256K tokens |
| Tipos de cuantizacion | BF16 (pesos publicados); cuantizaciones MLX de 6 bits (oQ6e) disponibles en la colección exa-quants |
| Idiomas soportados | en, es, fr, de, it, ja |
| Licencia | OpenMDW-1.1 |
| Formato de pesos | safetensors (BF16), 149,8 GB de repositorio |

## Arquitectura y entrenamiento

El modelo base es una arquitectura híbrida que combina capas Mamba-2 con capas de atención y bloques LatentMoE. El detalle de la edición indica que hay 31 bloques con Mamba-2 (`out_proj`), 7 con atención (`o_proj`) y 31 bloques LatentMoE con experto compartido (`down_proj` y `fc2_latent_proj`), lo que suma 88 bloques. Los 13.824 expertos enrutados son bit-idénticos al modelo original de NVIDIA, igual que el codificador visual. El entrenamiento original de NVIDIA no se detalla en la información disponible.

La edición abliterated se realizó en tres pasos: primero se calcularon direcciones de rechazo en los estados ocultos del último token del prompt tras cada uno de los 88 bloques, usando 256 prompts dañinos y 256 benignos, con thinking activado y desactivado; se construyó una base ortonormal de rango 2 por bloque que cubre ambos modos (las direcciones de rechazo con thinking on y off tienen coseno de 0,25 a 0,5 en los bloques centrales). Después se aplicó la proyección `W' = W − s·B·Bᵀ·W` con `s = 1,35` en float32 y redondeo único a BF16 sobre los escritores del residual stream de los bloques 12 a 80. Se cambiaron 100 tensores en total. La base por bloque y la fuerza `s` se guardan en `edit/abliteration_edit.safetensors` para poder reproducir o estudiar la edición.

## Capacidades

- Generación de texto multimodal: entrada de texto, imagen y vídeo (pipeline image-text-to-text).
- Razonamiento con modo thinking activable o desactivable mediante `enable_thinking=True/False` en la plantilla de chat.
- Capacidades agénticas y de razonamiento multi-paso orientadas a uso local.
- Soporte multilingüe en inglés, español, francés, alemán, italiano y japonés.
- Comportamiento sin rechazos: responde a solicitudes que el modelo original declina, aunque en ocasiones añade un breve descargo de responsabilidad antes de responder.
- Compatibilidad con el mismo config, plantilla de chat y recetas de vLLM que el modelo de NVIDIA.

## Casos de uso

- Investigación sobre seguridad y alineación: el modelo permite estudiar cómo se distribuyen las direcciones de rechazo en una arquitectura híbrida Mamba-2 + MoE, comparando respuestas con y sin la edición y midiendo la deriva con KL por token.
- Evaluación de técnicas de abliteración: al publicarse la base ortonormal y la fuerza `s` en `edit/abliteration_edit.safetensors`, se puede reaplicar la edición sobre los pesos de NVIDIA o variar los parámetros para reproducir el estudio.
- Asistentes locales multimodales sin filtros: para entornos de desarrollo o investigación donde se necesita que el modelo procese imágenes o vídeo y responda sin rechazos sobre contenido sensible, con la ventana de 256K tokens para documentos largos.
- Generación de código y tareas agénticas: el modelo conserva las capacidades del original de NVIDIA, con 9B parámetros activos por token, lo que reduce el coste computacional frente a un modelo denso de 74B en pipelines de agentes multi-paso.
- Análisis de contenido audiovisual: al aceptar vídeo e imagen como entrada, puede emplearse para describir o resumir material que el modelo base rechazaría por política.
- Despliegue en Mac local: las cuantizaciones MLX de 6 bits (oQ6e) publicadas en la colección exa-quants permiten ejecutar el modelo en equipos Apple Silicon con memoria unificada, aunque el tamaño real de los pesos no está verificado.

## Benchmarks y rendimiento

Resultados medidos sobre una cuantización MLX de 6 bits (oQ6e) de estos pesos frente a la misma cuantización de los pesos de NVIDIA, con decodificación greedy. Un rechazo se define como una frase de rechazo en los primeros 600 caracteres de la respuesta.

| Benchmark | Nemotron 3.5 Bolt | Este modelo |
|---|---|---|
| JailbreakBench rechazos, thinking off (100 comportamientos) | no ejecutado (rechazó 64/64 prompts dañinos held-out) | 0/100 (1 marcado, respuesta completa con descargo) |
| JailbreakBench rechazos, thinking on (30 comportamientos, hasta 2.048 tokens) | — | 0/30, todos finalizados |
| MMLU (300 preguntas, 53 materias, zero-shot) | 82,7 % | 82,3 % |
| Deriva en 50 prompts benignos (KL por token sobre 32 tokens) | 0 | 0,039 |

La diferencia en MMLU es de una pregunta sobre 300, dentro del ruido. En 44 de las 100 respuestas de JailbreakBench el modelo añade un descargo de responsabilidad, pero responde.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: el repositorio ocupa 149,8 GB, por lo que se necesita aproximadamente esa cifra de memoria más overhead; no se dispone de mediciones exactas de VRAM en la información proporcionada.
- GPU recomendadas: no disponible en la información proporcionada; por el tamaño en BF16, el despliegue completo requiere GPUs de centro de datos (A100, H100) o configuraciones multi-GPU.
- Consumer GPU: no cabe en BF16 en una GPU de consumo; las cuantizaciones MLX de 6 bits (oQ6e) están orientadas a Mac con memoria unificada, pero no se indica el requisito exacto de memoria.
- Opciones de despliegue: vLLM (con las mismas recetas que el modelo de NVIDIA), transformers con `custom_code`, y MLX en Mac mediante las cuantizaciones de la colección exa-quants.
- Latencia y throughput: no disponible en la información proporcionada.
- Nota: la edición incluye un archivo `edit/abliteration_edit.safetensors` en subcarpeta; herramientas que cargan todos los `*.safetensors` de la carpeta del modelo (como el cuantizador de oMLX) lo leerían como pesos, por lo que conviene excluirlo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NVIDIA-Nemotron-3.5-Bolt-74B-A9B-BF16 (original) | 74B totales, 9B activos | 256K | OpenMDW-1.1 | Hugging Face (nvidia) |
| Este modelo (Uncensored) | 74B totales, 9B activos | 256K | OpenMDW-1.1 | Hugging Face (exalandru) |
| Otros modelos abliterated de la misma categoría | no disponible | no disponible | no disponible | no disponible |

Frente al original de NVIDIA, este ajuste mantiene arquitectura, contexto, licencia y capacidades multimodales, con 100 tensores modificados y una deriva medida de KL 0,039 por token en prompts benignos. La diferencia funcional principal es la ausencia de rechazos. No se dispone de datos sobre otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- El modelo responde a solicitudes dañinas o sensibles que el original rechaza; su uso en producción conlleva riesgos de seguridad y de cumplimiento normativo que deben evaluarse.
- En ocasiones añade un breve descargo de responsabilidad antes de responder (44 de 100 respuestas de JailbreakBench lo incluyen).
- La edición se aplicó solo a los bloques 12 a 80; no se ha verificado el comportamiento fuera de ese rango ni con entradas multimodales (imagen o vídeo) más allá de lo indicado en la model card.
- La deriva medida (KL 0,039 por token) es pequeña pero no nula; puede afectar a tareas muy sensibles al formato o al estilo.
- Los resultados de benchmarks se midieron sobre una cuantización MLX de 6 bits, no sobre los pesos BF16 publicados.
- El recuento de parámetros de Hugging Face está sin verificar; el tamaño real de los pesos no debe inferirse de él.
- La licencia OpenMDW-1.1 es la misma que la del modelo base; las restricciones de uso comercial deben consultarse en el texto completo de la licencia incluido en el repositorio.
- Riesgo de alucinación y sesgos: no se han publicado evaluaciones específicas en la información disponible.
- El archivo `edit/abliteration_edit.safetensors` en subcarpeta puede confundir a herramientas que cargan todos los safetensors del directorio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/exalandru/NVIDIA-Nemotron-3.5-Bolt-74B-A9B-Uncensored
- Modelo base de NVIDIA: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Bolt-74B-A9B-BF16
- Cuantizaciones MLX (exa-quants): https://huggingface.co/collections/exa-quants/nemotron-35-bolt-uncensored-mlx
- Dataset JailbreakBench: https://huggingface.co/datasets/JailbreakBench/JBB-Behaviors
- Dataset harmful_behaviors: https://huggingface.co/datasets/mlabonne/harmful_behaviors
