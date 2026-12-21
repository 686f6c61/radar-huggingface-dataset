# MedMLX/sam3-interactive

## Resumen

MedMLX/sam3-interactive es un repositorio de pesos en formato MLX (safetensors, float32 nativo) que contiene exclusivamente la cabeza interactiva de SAM 3 de Meta AI: el codificador de prompts (point, box y mask), el decodificador de máscaras y el tensor `no_mem_embed` del tracker. Lo publica MedMLX, un proyecto de imagen médica on-device para Apple Silicon, y está pensado para usarse junto a los pesos de imagen de `mlx-community/sam3-image`, que no incluyen esta cabeza interactiva. No es un modelo reentrenado: los tensores provienen de `sam3.pt` de `facebook/sam3` (commit `3c879f39826c281e95690f02c7821c4de09afae7`), renombrados a `inst_interactive_predictor.model.*` y con los kernels de convolución en layout channels-last de MLX.

Su relevancia es de infraestructura más que de investigación: permite segmentación interactiva estilo SAM 1 (puntos, cajas y máscaras como prompt) ejecutada de forma nativa en Apple Silicon mediante la librería `sam3-mlx`, sin depender de PyTorch. El repositorio declara 4.221.841 parámetros en los metadatos del Hub, correspondientes únicamente a esta cabeza, no al modelo SAM 3 completo. La licencia es la SAM License (etiquetada como `other`), con uso declarado solo para investigación y educación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cabeza interactiva de SAM 3: prompt encoder, mask decoder y `no_mem_embed` del tracker; pesos derivados de `facebook/sam3` |
| Parametros totales | 4.221.841 (según metadatos del Hub; solo la cabeza interactiva, no el modelo completo) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible (modelo de visión, no de texto) |
| Tipos de cuantizacion | No disponible; los pesos publicados son float32 nativo de MLX |
| Idiomas soportados | No disponible (no aplica; modelo de segmentación de imagen) |
| Licencia | SAM License (`license: other`, `license_name: sam-license`) |
| Formato de pesos | safetensors en formato MLX, float32, convoluciones en channels-last |

## Arquitectura y entrenamiento

El repositorio no contiene un modelo entrenado de nuevo, sino un repackaging de la cabeza interactiva de SAM 3. Los tensores incluidos corresponden al prompt encoder, al mask decoder y al `no_mem_embed` del tracker extraídos de `sam3.pt`, renombrados a `inst_interactive_predictor.model.*` siguiendo el mismo criterio que el builder de imagen de upstream, y con los kernels de convolución convertidos al layout channels-last de MLX. Los pesos de imagen (el backbone) se distribuyen por separado en `mlx-community/sam3-image`.

No se ha realizado reentrenamiento ni ajuste fino: la model card indica explícitamente que los tensores no han sido reentrenados. La validación publicada es una comprobación de conversión, no una evaluación clínica: cada valor convertido coincide con el tensor correspondiente en `sam3.pt`, y sobre tres imágenes médicas con prompts de punto, caja y combinados, la cabeza MLX y el SAM 3 de PyTorch upstream (commit `2814fa6`) alimentados con las mismas características de imagen produjeron los mismos IoU predichos, logits de baja resolución con diferencias inferiores a 3e-4 y máscaras que difieren como máximo en un píxel.

## Capacidades

- Segmentación interactiva de imágenes con prompts de punto, caja y máscara, al estilo de SAM 1.
- Generación de máscaras de instancia con puntuaciones de confianza (IoU predicho) por máscara.
- Combinación de tipos de prompt (punto + caja) en una misma inferencia.
- Integración con la librería `sam3-mlx` mediante `build_sam3_image_model(enable_inst_interactivity=True)` y `model.predict_inst(...)`.
- Ejecución nativa en Apple Silicon mediante MLX, sin dependencia de PyTorch en inferencia.
- No incluye grounding por texto: para prompts de grounding sin esta cabeza se usa el modelo base `mlx-community/sam3-image` con `medmlx run sam3`.
- No dispone de capacidades de generación de texto, razonamiento, código ni tool calling.

## Casos de uso

- Segmentación asistida en radiología de investigación: cargar una TC abdominal y obtener máscaras de hígado o riñón a partir de un punto o una caja, como muestra el ejemplo de la model card; adecuado para prototipos de anotación porque la cabeza reproduce el comportamiento de SAM 3 upstream con diferencias de como máximo un píxel.
- Herramientas de anotación semiautomática en portátiles Mac: al ejecutarse en MLX sobre Apple Silicon, permite a un anotador refinar máscaras con clics sucesivos sin enviar imágenes médicas a la nube.
- Preetiquetado de datasets de imagen médica: generar máscaras iniciales con prompts de caja para revisión humana posterior, reduciendo el tiempo de etiquetado en pipelines de investigación.
- Evaluación comparativa de segmentadores: usar la cabeza como referencia MLX frente a la implementación PyTorch de SAM 3 con las mismas características de imagen, aprovechando la validación de equivalencia publicada.
- Docencia y formación en segmentación: demostrar el flujo prompt-máscara de SAM en un entorno Python ligero (`uv pip install "sam3-mlx>=0.5.0"`) sin GPU NVIDIA.
- Integración en aplicaciones de escritorio para Mac: incorporar segmentación interactiva en visores DICOM o herramientas de imagen con inferencia local, dado el formato MLX nativo y la ausencia de dependencias de PyTorch.
- Prototipado de investigación en imagen no médica: cualquier tarea de segmentación interactiva sobre imagen natural puede beneficiarse de la misma cabeza, aunque la model card está orientada a imagen médica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La única métrica reportada es la validación de conversión descrita en la model card: equivalencia de IoU predichos, logits de baja resolución con diferencias inferiores a 3e-4 y máscaras con diferencia máxima de un píxel frente a PyTorch SAM 3 (commit `2814fa6`) sobre tres imágenes médicas. La model card advierte que esto es una comprobación de conversión y no una validación clínica.

## Requisitos de hardware

- VRAM/unified memory: no disponible de forma explícita; los pesos de esta cabeza suman 4.221.841 parámetros en float32 (aproximadamente 17 MB), pero el consumo real depende del backbone de imagen de `mlx-community/sam3-image`, cuyos requisitos no se detallan en la información proporcionada.
- GPU recomendadas: Apple Silicon exclusivamente (el repositorio está etiquetado `apple-silicon` y usa MLX); no se indica compatibilidad con A100, H100 ni RTX 4090.
- Cabe en consumer GPU: sí en equipos Apple Silicon con memoria unificada, sujeto al tamaño del backbone de imagen; no se especifican modelos concretos de chip (M1, M2, M3, M4).
- Opciones de despliegue: librería `sam3-mlx` (>=0.5.0) con Python 3.13 mediante `uv`; también la CLI `medmlx run sam3` para el modelo base. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MedMLX/sam3-interactive | 4.221.841 (solo cabeza interactiva) | No aplica | safetensors MLX float32 | SAM License | Hugging Face, 105 descargas |
| mlx-community/sam3-image | No disponible | No aplica | MLX | No disponible | Hugging Face (complementario, sin cabeza interactiva) |
| facebook/sam3 (original) | No disponible | No aplica | PyTorch (`sam3.pt`) | SAM License | Hugging Face y GitHub de Meta |

La comparativa relevante es de empaquetado, no de rendimiento: `MedMLX/sam3-interactive` aporta la cabeza interactiva que falta en `mlx-community/sam3-image`, y se comporta de forma equivalente al SAM 3 original de Meta en la validación de conversión publicada. No hay datos de benchmarks que permitan comparar precisión con otros segmentadores.

## Limitaciones y advertencias

- No es un modelo completo: sin los pesos de imagen de `mlx-community/sam3-image` no puede ejecutar segmentación.
- La precisión de SAM 3 en imágenes médicas no está establecida; la model card lo declara explícitamente.
- Uso declarado solo para investigación y educación; las salidas requieren revisión humana.
- La licencia SAM License exige reconocimiento de SAM en publicaciones que usen los pesos; es una licencia derivada de SAM Materials, no una licencia open source estándar.
- No afiliado a Meta; los pesos son una derivación de los materiales de SAM.
- La validación se limita a tres imágenes médicas y a una comprobación de equivalencia numérica, no a una evaluación clínica ni a un conjunto de test amplio.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no aplica en el sentido de generación de texto, pero sí existe riesgo de máscaras incorrectas o incompletas que requieren revisión humana.
- Restricción de plataforma: MLX está orientado a Apple Silicon; no hay soporte documentado para CUDA ni ROCm.
- El repositorio tiene 0 likes y 105 descargas, con tamaño de repo reportado de 0.0 GB en los metadatos, lo que sugiere un proyecto reciente y poco validado por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/MedMLX/sam3-interactive
- Archivos del repositorio: https://huggingface.co/MedMLX/sam3-interactive/tree/main
- Página del modelo en MedMLX: https://medmlx.org/models/sam3-mlx/
- Guía de inicio de MedMLX: https://medmlx.org/get-started/
- GitHub de sam3-mlx: https://github.com/MedMLX/sam3-mlx
- Paper de MedMLX (medRxiv): https://www.medrxiv.org/content/10.64898/2026.10.28.26366762v1
- DOI del paper: https://doi.org/10.64898/2026.10.28.26366762
- Modelo base en Hugging Face: https://huggingface.co/facebook/sam3
- Pesos originales (revisión concreta): https://huggingface.co/facebook/sam3/tree/3c879f39826c281e95690f02c7821c4de09afae7
- Repositorio original de SAM 3: https://github.com/facebookresearch/sam3
- Pesos de imagen complementarios en MLX: https://huggingface.co/mlx-community/sam3-image
