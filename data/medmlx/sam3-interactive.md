# MedMLX/sam3-interactive

## Resumen
MedMLX/sam3-interactive es un repositorio de pesos en formato MLX (Apple Silicon) para la cabeza interactiva de prompts de SAM 3, el modelo de segmentación Segment Anything de Meta AI. No es un modelo nuevo: contiene el prompt encoder, el mask decoder y el tensor `no_mem_embed` extraídos de `sam3.pt`, renombrados y adaptados a la disposición de canales propia de MLX, sin reentrenamiento. El objetivo es habilitar segmentación interactiva al estilo de SAM 1 (prompts de punto, caja y máscara) sobre Apple Silicon dentro del proyecto sam3-mlx, complementando los pesos de imagen de mlx-community/sam3-image, que carecen de esta cabeza interactiva.

Se trata de un componente médico especializado por el contexto del repositorio (imágenes abdominales y otros estudios médicos), aunque la model card advierte que la precisión de SAM 3 en imágenes médicas no está establecida y que su uso es solo para investigación y educación. El tamaño declarado en los metadatos del Hub es de 4.221.841 parámetros, correspondientes únicamente a esta cabeza de prompts.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cabeza interactiva de SAM 3: prompt encoder + mask decoder + `no_mem_embed`, inferida con MLX (channels-last) |
| Parametros totales | 4.221.841 (solo la cabeza interactiva; no incluye el backbone de imagen) |
| Parametros activos | no disponible |
| Longitud de contexto | no aplica (modelo de visión para segmentación) |
| Tipos de cuantizacion | no disponible; pesos en float32 nativo |
| Idiomas soportados | no aplica |
| Licencia | SAM License (`other`) |
| Formato de pesos | safetensors (MLX, float32) |

## Arquitectura y entrenamiento
El repositorio empaqueta la cabeza interactiva de SAM 3 (encoder de prompts, decoder de máscaras e `no_mem_embed` del tracker) extraída de `sam3.pt` del commit `3c879f39826c281e95690f02c7821c4de09afae7` de facebook/sam3. Los tensores se renombran a `inst_interactive_predictor.model.*` y los kernels de convolución se convierten a la disposición channels-last de MLX. No hay entrenamiento ni ajuste fino: es una conversión de formato de pesos.

La validación documentada por el autor comprueba igualdad numérica tensor a tensor contra `sam3.pt`. En tres imágenes médicas con prompts de punto, caja y combinados, la cabeza MLX y el SAM 3 original de PyTorch (commit `2814fa6`) produjeron los mismos IoU predichos, logits de baja resolución con diferencia inferior a 3e-4 y máscaras que difieren como máximo en un píxel. Se trata de una comprobación de conversión, no de una validación clínica.

## Capacidades
- Segmentación guiada por prompts de punto, caja delimitadora y máscara (interfaz interactiva estilo SAM 1).
- Generación de múltiples máscaras candidatas con puntuaciones de IoU predichas.
- Integración con el pipeline `mask-generation` del Hub.
- Ejecución local en Apple Silicon mediante MLX.
- No incluye el backbone de imagen ni la cabeza de grounding: para ello se usan los pesos de mlx-community/sam3-image.
- Sin capacidades de texto, código, razonamiento, tool calling ni multilingüismo.

## Casos de uso
- Segmentación interactiva de órganos en TC abdominal: el usuario facilita un punto o una caja sobre el hígado o el riñón y la cabeza devuelve máscaras candidatas, como en el ejemplo de la model card.
- Anotación asistida de datasets médicos: acelerar la creación de máscaras de referencia para entrenamiento o validación con prompts mínimos revisados por un humano.
- Prototipado de herramientas de imagen médica en portátiles Mac: ejecutar segmentación localmente sin depender de un servidor GPU externo gracias a los pesos MLX.
- Integración en pipelines de investigación on-device: uso junto al proyecto sam3-mlx para experimentos con modelos de imagen médica en Apple Silicon.
- Preprocesado de regiones de interés para estudios cuantitativos: obtener máscaras iniciales de tumores o estructuras que después se revisan y refinan manualmente.
- Demostraciones y docencia: ejemplos didácticos de segmentación interactiva con prompts en entornos de escritorio.
- Todos los casos exigen revisión humana; la segmentación no está validada clínicamente.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La única métrica documentada es la verificación de conversión (IoU predicho idéntico, logits dentro de 3e-4, máscaras con diferencia máxima de un píxel frente a SAM 3 en PyTorch).

## Requisitos de hardware
- VRAM estimada: no disponible; la cabeza interactiva tiene 4,2 M de parámetros en float32 y requiere además el backbone de imagen de SAM 3, que domina el consumo de memoria.
- GPU recomendadas: Apple Silicon (M1/M2/M3/M4) con MLX; no se documentan requisitos para CUDA.
- Cabeza interactiva: peso despreciable en memoria; el requisito real depende del modelo de imagen mlx-community/sam3-image.
- Despliegue: librería `sam3-mlx >= 0.5.1`, instalable con `uv`; la cabeza se descarga automáticamente al construir el modelo con `enable_inst_interactivity=True`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros (cabeza / base) | Contexto / tarea | Licencia | Disponibilidad |
|---|---|---|---|---|
| MedMLX/sam3-interactive | 4,2 M (solo cabeza interactiva) | Segmentación interactiva con prompts | SAM License | Hugging Face (MLX) |
| mlx-community/sam3-image | no disponible | Pesos de imagen SAM 3 para MLX, sin cabeza interactiva | SAM License | Hugging Face (MLX) |
| facebook/sam3 | no disponible | Modelo original de Segment Anything 3 | SAM License | Hugging Face / GitHub |
| SAM 1 (Facebook) | no disponible | Segmentación interactiva clásica punto/caja | Apache 2.0 (disponible en repositorios originales) | Múltiples repositorios |

## Limitaciones y advertencias
- No es un modelo reentrenado: los resultados dependen enteramente de SAM 3.
- La precisión en imágenes médicas no está establecida; uso solo para investigación y educación.
- Las salidas exigen revisión humana antes de cualquier aplicación clínica.
- La licencia SAM exige acreditar a SAM en publicaciones y puede restringir usos comerciales.
- Sesgos: heredados del modelo base SAM 3; no se detallan en el repositorio.
- No dispone de capacidades de texto ni multilingües; no aplica un contexto de longitud.
- Repositorio con pocas descargas y sin validación clínica publicada; madurez limitada.
- Requiere combinar con los pesos de imagen (mlx-community/sam3-image) para funcionar.

## Enlaces
- Hugging Face: https://huggingface.co/MedMLX/sam3-interactive
- Página del modelo MedMLX: https://medmlx.org/models/sam3-mlx/
- Guía MedMLX: https://medmlx.org/get-started/
- GitHub sam3-mlx: https://github.com/MedMLX/sam3-mlx
- Pesos de imagen para MLX: https://huggingface.co/mlx-community/sam3-image
- Modelo original facebook/sam3: https://huggingface.co/facebook/sam3
- Repositorio original SAM 3: https://github.com/facebookresearch/sam3
- Paper MedMLX: https://www.medrxiv.org/content/10.64898/2026.10.28.26366762v1
- DOI: https://doi.org/10.64898/2026.10.28.26366762
