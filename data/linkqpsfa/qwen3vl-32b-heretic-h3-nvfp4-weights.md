# linkqpsfa/qwen3vl-32b-heretic-h3-nvfp4-weights

## Resumen

El modelo `qwen3vl-32b-heretic-h3-nvfp4-weights` es un artefacto de pesos publicado por el usuario `linkqpsfa` en Hugging Face, derivado de la familia Qwen3-VL de 32.000 millones de parámetros y empaquetado en formato NVFP4 (FP4 con escalado de bloque, optimizado para GPUs Blackwell). Por los metadatos disponibles (tag `minimax-h3`, librería `minimax-h3`, tag `comfyui`, `text-encoder`), el repositorio está pensado como codificador de texto para un pipeline de ComfyUI asociado a un supuesto sistema "minimax-h3", no como un modelo de chat autónomo.

El sufijo "heretic" indica que se trata de un fine-tune orientado a eliminar el alineamiento de seguridad del modelo base (abliteration o técnicas similares), y el tag `not-for-all-anchored`-equivalente `not-for-all-audiences` confirma que el autor lo clasifica como contenido no apto para todas las audiencias. No hay model card descriptiva, ni datos de entrenamiento, ni benchmarks publicados en la información disponible.

Es relevante ahora únicamente como pieza técnica para quien quiera reproducir un pipeline concreto en ComfyUI sobre hardware Blackwell: no hay evidencia de calidad, procedencia del fine-tune ni validación del proceso NVFP4. El repositorio tiene 0 descargas y 0 likes, y el acceso está restringido (gated), lo que obliga a aceptar condiciones en Hugging Face antes de descargar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (derivado de Qwen3-VL, presumiblemente transformer con vision-language; sin confirmar) |
| Parametros totales | 32.000 millones (por el nombre del repositorio; no confirmado en model card) |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (formato principal del repo); no se documentan otras variantes |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | NVFP4 (pesos cuantizados a 4 bits con escalado; repo de 15,7 GB) |

## Arquitectura y entrenamiento

No hay información sobre la arquitectura interna en la información proporcionada. El nombre sugiere una base Qwen3-VL de 32B (modelo vision-language de Alibaba con encoder visual y decoder transformer), sobre la que se habría aplicado un proceso de "abliteration" o fine-tune "heretic" para reducir los rechazos del alineamiento, y posteriormente una cuantización a NVFP4. Ninguno de estos pasos está documentado en el repositorio: no se especifican tokens de entrenamiento, composición del dataset, ni si hubo RLHF, DPO o fine-tune supervisado.

La innovación técnica declarada es el formato NVFP4, un esquema de cuantización de 4 bits con escala por bloque (block scaling) y escala global FP32, diseñado para las unidades tensor de las GPUs NVIDIA Blackwell (serie RTX 50 y B200). Este formato reduce el peso a ~4 bits por parámetro, lo que explica el tamaño de 15,7 GB del repo para un modelo de 32B. No hay información sobre calibración, capas excluidas de la cuantización ni métricas de degradación.

## Capacidades

- No hay model card que documente capacidades; las que se listan a continuación son inferencias a partir del nombre y los tags, no hechos verificados.
- Posible generación de texto y razonamiento multilingüe, heredado de la base Qwen3-VL (sin confirmar en este repo).
- Posible capacidad vision-language (procesamiento de imagen y texto) si el fine-tune no la ha eliminado.
- Uso previsto como text encoder dentro de un pipeline de ComfyUI (tag `text-encoder`, tag `comfyui`).
- Compatibilidad con el stack `minimax-h3` (librería declarada en los metadatos).
- Tool calling / function calling: no disponible.
- Modo thinking o razonamiento explícito: no disponible.
- Capacidades de agente multi-paso: no disponible.

## Casos de uso

- Codificador de texto en pipelines de ComfyUI: el tag `text-encoder` y la librería `minimax-h3` indican que el artefacto está pensado para alimentar un grafo de ComfyUI que consume embeddings de texto; se usaría cargando los pesos NVFP4 en el nodo correspondiente del pipeline.
- Experimentación con cuantización NVFP4 en GPUs Blackwell: sirve como caso de prueba para medir throughput y calidad de un modelo de 32B en 4 bits sobre RTX 50 o B200, comparando contra la versión FP16/BF16.
- Investigación sobre alineamiento y abliteration: el sufijo "heretic" lo hace útil para estudiar cómo cambia el comportamiento de un modelo al eliminar las capas de rechazo, siempre en un entorno controlado y con revisión ética.
- Reproducción de un pipeline concreto de la comunidad: quien tenga el flujo `minimax-h3` documentado en otro sitio puede usar este repo para replicarlo con pesos de 32B en 4 bits.
- Pruebas de integración en ComfyUI sobre hardware consumer de gama alta: los 15,7 GB del repo caben en GPUs de 24 GB o más, lo que permite validar el pipeline sin servidores de datacenter.
- Evaluación de degradación por cuantización agresiva: comparar salidas del NVFP4 frente al Qwen3-VL-32B original para medir la pérdida de calidad en tareas de codificación de texto.
- No se recomienda su uso en producción de cara al usuario final: no hay benchmarks, ni model card, ni garantías de calidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: ~16 GB solo para pesos NVFP4; con overhead de activaciones y KV cache, se recomienda un mínimo de 24 GB.
- GPU recomendadas: NVIDIA Blackwell (RTX 5090, RTX 5080, B200) por el soporte nativo de NVFP4; en arquitecturas anteriores (Ada, Hopper) el formato requerirá desempaquetado o no será utilizable sin conversión.
- Cabe en GPU consumer: sí, en RTX 5090 (32 GB) y potencialmente en RTX 5080 (16 GB) con contexto reducido; en RTX 4090 requeriría conversión a otro formato.
- Opciones de despliegue: ComfyUI (vía la librería `minimax-h3`), y presumiblemente TensorRT-LLM o vLLM con soporte NVFP4; no confirmado.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qwen3vl-32b-heretic-h3-nvfp4-weights | 32B (por nombre) | no disponible | NVFP4 | Apache-2.0 | Gated, 0 descargas |
| Qwen3-VL-32B (base oficial) | 32B | no disponible en esta ficha | safetensors BF16 | Apache-2.0 (según base) | Público en Hugging Face |
| Qwen2.5-VL-32B | 32B | 128k (según versión) | safetensors, GGUF | Apache-2.0 | Público |
| Llama 3.2 Vision 11B | 11B | 128k | safetensors | Llama license | Público |

La comparación con la base oficial Qwen3-VL-32B es la más directa: este repo añade cuantización NVFP4 y un fine-tune "heretic", pero elimina la documentación y no publica métricas. Frente a Qwen2.5-VL-32B, la diferencia principal es el formato de pesos y el alineamiento modificado, no la arquitectura declarada.

## Limitaciones y advertencias

- Ausencia total de model card: no hay información sobre datos de entrenamiento, evaluación ni procedencia del fine-tune.
- El fine-tune "heretic" elimina deliberadamente el alineamiento de seguridad; el modelo puede generar contenido dañino, ofensivo o ilegal sin filtros.
- Tag `not-for-all-audiences`: el autor lo clasifica como no apto para todas las audiencias.
- Riesgo elevado de alucinación y de comportamiento impredecible al no existir evaluación publicada.
- La cuantización NVFP4 puede degradar la calidad respecto al modelo base; no se documenta la pérdida.
- Licencia Apache-2.0 declarada, pero la procedencia del fine-tune y de los pesos base no está verificada; el uso comercial queda bajo responsabilidad del usuario.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face, lo que añade fricción para uso automatizado.
- Sin soporte de idiomas declarado; no se puede garantizar calidad en castellano.
- 0 descargas y 0 likes: sin validación por parte de la comunidad.
- El formato NVFP4 limita el hardware utilizable a GPUs Blackwell o a conversiones manuales.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/linkqpsfa/qwen3vl-32b-heretic-h3-nvfp4-weights
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la información proporcionada.
